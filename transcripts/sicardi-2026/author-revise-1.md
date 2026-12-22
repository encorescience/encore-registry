# sicardi-2026 · author-revise-1 · run 50909479013

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/sicardi-2026/verifier-1-report.md; ls entries/sicardi-2026 questions/ | head -50
```

```
Mon Dec 21 22:16:13 UTC 2026
**A. Outcomes** (34 claims in the claims file: the notebook tests 12 and treats 22 as blocked)

| claim | my outcome | reason |
|---|---|---|
| fmri-dataset-link | partially_reproduced | Cell 7/15: 2 runs × 400 frames, TR 1.5 s, and the atlas shares the grid origin. But the dataset holds **12 mice (7 F, 5 M)**, not the 13 the criterion requires. I confirmed this from the archive listing: 48 data files plus the licence, descriptor and preview, while the descriptor says "13 (6 male, 7 female)". The alignment check (cell 15) peaks at a shift of −1 voxel on z, not 0. |
| atlas-24-nuclei | reproduced | Cell 17: all 24 Table 1 nuclei are present; 20 have separate L/R labels and 4 are single midline labels (VOLT, MnPO, ME, SuM), which is expected for midline structures. There is an extra ZI label, which is not hypothalamic in Table 1. The label file calls "LA" "lateral_amygdlaloid", while Table 1 has Lateroanterior hypothalamic nucleus. The volume (0.08 mm³ per side) fits the hypothalamic LA. |
| fig8b-excluded-nuclei | partially_reproduced | Cell 19, nearest neighbour: 5 of 6 named nuclei fall below 6 voxels. ME has exactly 6, so by the rule it is kept. Also, 4 of the 18 retained nuclei fall below 6 (SO 5, PMv 5, PMd 3, MnPO 4), so the rule does not reproduce the paper's selection. VMH has 66 voxels and ARH 18. Majority-vote resampling also gives 5 of 6. |
| fc-no-sex-difference | reproduced (weak) | Cell 23: smallest BH p is 0.675 over 5214 pairs, under all four readings. The smallest uncorrected p (0.0025) is the exact floor for 5 vs 7 mice (2/792), so the test could hardly reject. NBS variant M>F p ≈ 0.055–0.064 (does not decide). |
| ica-no-sex-difference | not_reproduced (low confidence) | Cell 41: TFCE FWE p < 0.05 in 3 component-directions (3 M>F, 12 M>F, 21 M>F; smallest p 0.0177). Two caveats. This is a Python substitute for Melodic and dual_regression. And 3 of 60 is exactly the count expected by chance, because the criterion correct
[... 82 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "^#" docs/protocol.md | head -80; wc -l docs/protocol.md
```

```
1:# Protocol for an attempt
43:## Reader
45:### 1. Get the paper
59:### 2. Read the paper's code
69:### 3. Write the claims file
165:### 4. Data from outside the paper's own recordings
173:### 5. Check
186:### 6. Answer questions
199:## Author
215:### 1. Establish what can be tested
374:### 2. Check the data against its description
398:### 3. Write the entry
483:### 4. Lock, check and run
503:### 5. Record the attempt
639:### 6. Hand over for verification
677:## Repeat attempts
743:## Local and remote datasets
766:## Verifier
770:### Round 1: without the author's conclusions
795:### Round 2: with the author's conclusions
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 199,240p docs/protocol.md; sed -n 340,400p docs/protocol.md; sed -n 483,819p docs/protocol.md
```

```
## Author

The workflow puts the paper under `paper/`, as for the reader. Read it to
understand the claims, their data and their figures. The claims file still
decides what is tested: do not change a claim's statement, expected values or
criterion. A method detail the claims file lacks is taken from the paper
(step 6).

**Time.** An author run is stopped five hours after it starts, and whatever
is not recorded by then is lost. The prompt says when the run started and the
time by which to finish. Check the clock (`date -u`) between steps. When that
time comes, stop analysing and finish: record each claim not yet tested as
blocked, `too_large` where the computation is what stopped it, saying how far
it got, then write the attempt record and run the entry's checks. A record
with some claims blocked for time is worth more than a run that is cut off.

### 1. Establish what can be tested

Do this before any analysis.

[... 421 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/sicardi-2026-01.yaml; ls transcripts/sicardi-2026/ executed/sicardi-2026/ 2>&1
```

```
schema_version: 3
id: sicardi-2026-01
datasets:
- archive: ebrains
  id: YWYK-MGF
  version: v1
  doi: 10.25493/YWYK-MGF
  relation: primary
paper: doi:10.64898/2026.01.08.698542
date: 2026-12-21
entry: sicardi-2026
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-5
    protocol: pilot-20
  runner:
[... 383 more lines not kept]
```

**Agent calls Bash**

```bash
ls claims/ | grep sicardi; cat questions/sicardi-2026.yaml 2>&1 | head -50; cat entries/sicardi-2026/entry.yaml; wc -l entries/sicardi-2026/hypo.py; cat executed/sicardi-2026/result.json | head -50
```

```
sicardi-2026.yaml
cat: questions/sicardi-2026.yaml: No such file or directory
schema_version: 1
name: sicardi-2026
type: reproduction
title: Resting-state fMRI of the mouse hypothalamus on the HypoAtlas (Sicardi et al. 2026)
description: Tests the resting-state fMRI findings of Sicardi, Labouré-Santavicca, Prévot, Ciobanu and
  colleagues (2026) on EBRAINS dataset YWYK-MGF, which holds two runs of 12 mice normalized to the
  HypoAtlas. It places the paper's hypothalamic segmentation, merged into the DSURQE atlas, on the
  series, checks which nuclei survive at functional resolution, and tests sex differences, significant
  connections, lateralization and group ICA networks. The paper's ex vivo anatomy, diffusion,
  tractography and MRS data are not public.
license: Apache-2.0
python: "3.13"
notebooks:
- path: reproduce_sicardi_2026.ipynb
  title: Reproducing Sicardi et al. (2026) from EBRAINS:YWYK-MGF
  runtime_minutes: 37
helpers:
- hypo.py
[... 18 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/sicardi-2026; python -c "
import json
nb=json.load(open('reproduce_sicardi_2026.ipynb'))
for i,c in enumerate(nb['cells']):
    src=''.join(c['source'])
    print(i,c['cell_type'],c.get('metadata',{}).get('tags'),repr(src[:150]))
"
```

```
0 markdown None '# Reproducing Sicardi et al. (2026) from EBRAINS:YWYK-MGF\n\nPaper. Sicardi, Labouré-Santavicca, Uszynski, Boumezbeur, Poupon, Vernier, Ciofi, Risold, P'
1 code None 'import os, sys, time, zlib, resource\nos.environ.setdefault("OMP_NUM_THREADS", "2")\nimport numpy as np\nimport pandas as pd\nfrom scipy import stats, ndi'
2 markdown None "## Files and metadata\n\nThe data proxy's file list, the dataset's subjects and runs, and the atlas files."
3 code None 'files, objs = hypo.fmri_files()\nprint(len(objs), "objects in the dataset;", len(files), "BOLD runs, each with a motion table")\nfor o in objs:\n    if n'
4 code None 'merged, hyp40, dsq40, aff40, names = hypo.load_atlas()\nprint("atlas grid", merged.shape, "voxel", np.diag(aff40)[:3], "origin", aff40[:3, 3])\nhv, hc ='
5 markdown None '## Reading the runs\n\nEach run is streamed once (about 130 MB compressed, 680 MB as float64). The helper keeps, per run, the\nvoxels nonzero in every fr'
6 code None 'first = hypo.load_run(files[sorted(files)[0]][0])\nfshape, faff, fzooms = first[0].shape, first[1], first[2]\ndel first\nlabels_func = hypo.resample_labe'
7 code ['sanity'] 'rows = []\nfor k, r in runs.items():\n    m = r["motion"]\n    rows.append(dict(subject=k[0], sex=sex[k[0]], run=k[1], frames=r["shape"][3], TR_s=r["zoom'
8 markdown None 'Checks of the description against the values. The description (archive and data descriptor) says 13\nmice, 6 male and 7 female, two runs of 400 frames '
9 code ['finding-subject-count'] 'n_sub = runtab.subject.nunique()\nprint("subjects in the files:", n_sub, "| described: 13 (6 male, 7 female)")\nprint(runtab.drop_duplicates("subject").'
10 markdown None '### Recordings deposited twice\n\nThe global mean series, the motion tables and the temporal mean images are compared between every pair\nof runs. Two co'
11 code None 'keys = sorted(runs)\nG = np.array([runs[k]["glob"] for k in keys])\nM = np.array([runs[k]["motion"][["mov1", "mov2", "mov3", "rot1", "rot2", 
[... 46 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python -c "
import json
nb=json.load(open('executed/sicardi-2026/reproduce_sicardi_2026.ipynb'))
for i in [15,21,44,45,46,47,51,52,53]:
    c=nb['cells'][i]
    print('=== cell',i)
    for o in c.get('outputs',[]):
        print(''.join(o.get('text','')) if 'text' in o else str(o.get('data',{}).get('text/plain',''))[:3000])
"
```

```
=== cell 15
mean EPI in CSF labels / mean EPI in other atlas labels, by atlas shift (functional voxels):
               -3     -2     -1      0      1      2      3
x           1.087  1.168  1.307  1.419  1.338  1.198  1.113
y (slices)  1.260  1.311  1.354  1.419  1.310  1.211  1.146
z           1.383  1.452  1.464  1.419  1.299  1.202  1.145
shift with the largest ratio per axis: {'x': 0, 'y (slices)': 0, 'z': -1}
HypoAtlas voxels on the functional grid: 807 of which nonzero in every run: 807
voxels nonzero in every run: 68881 | of these outside every atlas label: 36212
subjects: 12 (F 7, M 5); runs per subject: [2] ; frames per run: [400] ; TR: [1.5]

=== cell 21
            paper  nn_in_all_runs  nn_any  majority_in_all_runs  voxels_40um  nn_in_all_runs_kept  nn_any_kept  majority_in_all_runs_kept
nucleus                                                                                                                                  
AHA      retained              46      46                    43         7302                 True         True                       True
ARH      retained              18      18                    18         3315                 True         True                       True
AVPV     excluded               1       1                     1          233                False        False                      False
DMH      retained              33      33                    29         4667                 True         True                       True
LA       retained              11      11                    11         2467                 True         True                       True
LHA      retained             175     175                   177        27811                 True         True                       True
[... 167 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/sicardi-2026; python -c "
import json
nb=json.load(open('reproduce_sicardi_2026.ipynb'))
for i in [1,6,15,24,44]:
    print('=== cell',i); print(''.join(nb['cells'][i]['source']))
"
```

```
=== cell 1
import os, sys, time, zlib, resource
os.environ.setdefault("OMP_NUM_THREADS", "2")
import numpy as np
import pandas as pd
from scipy import stats, ndimage
from scipy.sparse.csgraph import connected_components
import hypo

SUBSET = None  # None runs every subject
PAPER = "sicardi-2026"
def seed(claim):
    return zlib.crc32(f"{PAPER}/{claim}".encode())
t0 = time.time()
pd.set_option("display.width", 200, "display.max_columns", 50, "display.max_rows", 200)
=== cell 6
first = hypo.load_run(files[sorted(files)[0]][0])
fshape, faff, fzooms = first[0].shape, first[1], first[2]
del first
labels_func = hypo.resample_labels(merged, aff40, fshape, faff)
[... 138 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/sicardi-2026; cat hypo.py
```

```
"""Loading and measures for the rs-fMRI of Sicardi et al. (2026) on EBRAINS:YWYK-MGF (v1).

Every file is streamed into memory from the EBRAINS data proxy (docs/archives/ebrains.md); nothing
is written to disk.

Sources of the parameters (the paper is the Nature Communications text under paper/, "Methods"):
- Atlas: the HypoAtlas segmentation (EBRAINS doi:10.25493/2SN7-JH7, v1) merged into the DSURQE
  40 um labels ("Segmentations of the hypothalamic nuclei (HypoAtlas) were integrated into the
  DSURQE MRI atlas", Results, Atlas integration). Both are on the same 40 um grid (checked in the
  notebook). HypoAtlas labels replace DSURQE labels where they overlap: an assumption, as the paper
  does not say how the two were merged; it is the reading that keeps the 24 nuclei whole.
- The non-hypothalamic ROIs are the DSURQE structures Table 1 lists (numbers 101 to 243), matched by
  name; the claims file names this list (fig8a, figs3, fc-subiculum-mpoa).
- Resampling of the atlas to the functional grid by nearest neighbour: the claims file
  (fig8b-excluded-nuclei criterion).
- Exclusion of nuclei with < 6 voxels (left plus right) within the intersection of all subjects'
  masks: Methods, fMRI processing. The intersection is of the voxels nonzero in every run (the
  claims file's reading; the RS2-Net masks are not deposited).
- Smoothing 0.3 mm FWHM, band-pass 0.01-0.1 Hz, linear detrending, six motion parameters and mean
  CSF regressed, edge volumes removed (20 volumes, Methods; or 20 s, Reporting Summary): the claims
[... 353 more lines not kept]
```

**Agent calls Bash**

```bash
cd  free -g; nproc; grep -n "" claims/sicardi-2026.yaml | sed -n 1,400p | grep -v "^\s*$" | head -400
```

```
total        used        free      shared  buff/cache   available
Mem:              15           1          11           0           3          14
Swap:              2           0           2
4
1:# Claims for Sicardi, Labouré-Santavicca, Uszynski, Boumezbeur, Poupon, Vernier, Ciofi, Risold, Prévot
2:# & Ciobanu (2026), "A 17.2T MRI atlas and multiparametric exploration of the mouse hypothalamus reveal
3:# sexual dimorphism and lateralization" (preprint title "An Ultra-High-Resolution 17.2 T MRI Atlas
4:# (HypoAtlas) and Multimodal Pipeline to Study the Mouse Hypothalamus: Sexual Dimorphism and
5:# Lateralization Insights"), doi:10.64898/2026.01.08.698542, tested on EBRAINS:YWYK-MGF.
6:# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-21,
7:# protocol as stated in docs/protocol.md (version pilot-20, Reader).
8:#
9:# Text read. paper/10.64898-2026.01.08.698542.txt. Its header calls it the preprint with its
10:# supplements, but the main text it holds is the Nature Communications "Article in Press" (doi
11:# 10.1038/s41467-026-79208-y, received 8 February 2026, accepted 12 October 2026): Results, Discussion,
12:# Methods, Table 1 and the legends of Figures 1 to 9. Three supplements: supp1, the Supplementary
13:# Material (Supplementary Figures 1 to 3 legends, Tables S1 to S5); supp2, the Nature Portfolio
14:# Reporting Summary; supp3, the Peer Review File with the authors' rebuttals. The figures could not be
15:# viewed (no PDF renderer in this run), so values shown only in figure panels are not recorded. The
16:# Source Data file the legends cite was not supplied.
[... 384 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python -c "
import json
nb=json.load(open('executed/sicardi-2026/reproduce_sicardi_2026.ipynb'))
for i in [3,4,6,7,9,11,13,18,24,26,27,30,31,34,36,38,41,56]:
    c=nb['cells'][i]
    print('=== cell',i)
    for o in c.get('outputs',[]):
        t=''.join(o.get('text','')) if 'text' in o else str(o.get('data',{}).get('text/plain',''))
        print(t[:2500])
"
```

```
=== cell 3
51 objects in the dataset; 24 BOLD runs, each with a motion table
  other file: Licence-CC-BY.pdf 127919
  other file: data-descriptor_dd1321f586d3.pdf 360791
  other file: preview-image_dd1321f586d3.png 37751
                 subject sex from name   runs
 HAMBURGERSfmrirsfemale1             F [3, 4]
 HAMBURGERSfmrirsfemale2             F [3, 4]
 HAMBURGERSfmrirsfemale3             F [3, 4]
 HAMBURGERSfmrirsfemale4             F [3, 4]
HAMBURGERSfmrirsfemale51             F [3, 4]
HAMBURGERSfmrirsfemale52             F [3, 4]
 HAMBURGERSfmrirsfemale6             F [3, 4]
   HAMBURGERSfmrirsmale1             M [3, 4]
   HAMBURGERSfmrirsmale2             M [3, 4]
   HAMBURGERSfmrirsmale3             M [3, 4]
   HAMBURGERSfmrirsmale4             M [3, 4]
   HAMBURGERSfmrirsmale5             M [3, 4]
subjects: 12 females: 7 males: 5

[... 306 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/sicardi-2026; python -c "
import json
nb=json.load(open('reproduce_sicardi_2026.ipynb'))
for i in [0,3,7,9,15,16,21,22,26,28,30,32,34,35,41,42,45,46,47,48,49,50,51,52,53,54,55,57]:
    print('=== cell',i); print(''.join(nb['cells'][i]['source']))
" > $TMPDIR/nbsrc.txt; wc -l $TMPDIR/nbsrc.txt; grep -n SUBSET $TMPDIR/nbsrc.txt
```

```
514 /tmp/claude-1001/nbsrc.txt
46:if SUBSET:
47:    subjects = subjects[:SUBSET // 2] + subjects[-(SUBSET // 2):]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nbsrc.txt"
}
```

```
1	=== cell 0
2	# Reproducing Sicardi et al. (2026) from EBRAINS:YWYK-MGF
3	
4	Paper. Sicardi, Labouré-Santavicca, Uszynski, Boumezbeur, Poupon, Vernier, Ciofi, Risold, Prévot and
5	Ciobanu (2026), "An Ultra-High-Resolution 17.2 T MRI Atlas (HypoAtlas) and Multimodal Pipeline to Study
6	the Mouse Hypothalamus: Sexual Dimorphism and Lateralization Insights", doi:10.64898/2026.01.08.698542.
7	The claims file (`claims/sicardi-2026.yaml`) was written from the text under `paper/`, which holds the
8	Nature Communications Article in Press (doi:10.1038/s41467-026-79208-y) with its Supplementary Material,
9	Reporting Summary and Peer Review File.
10	
11	Dataset. EBRAINS:YWYK-MGF, "17.2 T resting-state fMRI dataset from adult mouse brains normalized to
12	the HypoAtlas", version v1 (doi:10.25493/YWYK-MGF, Knowledge Graph id
13	44a0194f-febb-425a-ae6a-dd1321f586d3), read anonymously through the EBRAINS data proxy. Why this
14	version: the paper cites no version, and v1 is the only published version (DataCite lists one DOI, and
15	the registry's target list gives v1 as the latest); it is the version the paper's Data availability
16	section points to.
17	
18	Other inputs. The HypoAtlas segmentation (EBRAINS doi:10.25493/2SN7-JH7, v1, Knowledge Graph id
19	3162a2f8-54a9-4389-80c0-7fb0097d1db4), deposited by the paper's authors for this paper; and the DSURQE
20	40 um labels into which the paper merged it (Results, Atlas integration), from www.mouseimaging.ca,
[... 495 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/sicardi-2026; cat requirements.in; grep -i -E "^(matplotlib|threadpoolctl|scikit-learn|numpy)" requirements.lock.txt; date -u; ls ../../executed/; which python; python --version
```

```
aiohttp
fsspec
nibabel
numpy
pandas
requests
scikit-learn
scipy
numpy==2.5.5 \
scikit-learn==1.10.0 \
threadpoolctl==3.8.0 \
Mon Dec 21 22:18:04 UTC 2026
sicardi-2026
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python
Python 3.13.18
```

**Agent calls Bash**

```bash
cd  python -c "import nibabel, sklearn, fsspec, scipy; print(sklearn.__version__)"; python -c "import matplotlib" ; sed -n 1,60p tools/entry.py | head -80; grep -n "def cmd_\|def lock\|def run\|venv" tools/entry.py | head -30
```

```
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import nibabel, sklearn, fsspec, scipy; print(sklearn.__version__)
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ModuleNotFoundError: No module named 'nibabel'
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import matplotlib
ModuleNotFoundError: No module named 'matplotlib'
"""Lock, check and run one entry. This is the whole local workflow for a deposit.

    python tools/entry.py lock  entries/<name>   # pin the environment
    python tools/entry.py check entries/<name>   # validate metadata and conventions
    python tools/entry.py check entries/*/       # the same for every entry, in one process
    python tools/entry.py run   entries/<name>   # execute every notebook from a clean environment
    python tools/entry.py all   entries/<name>   # check, then run
    python tools/entry.py handover entries/<name> # the verifier's package, from the executed copies

`lock` compiles the entry's requirements.in (direct dependencies only) into
requirements.lock.txt with every version pinned.
[... 57 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -i 's/^fsspec$/fsspec\nmatplotlib/' entries/sicardi-2026/requirements.in; cat entries/sicardi-2026/requirements.in; python tools/entry.py lock entries/sicardi-2026 2>&1 | tail -5; git diff --stat
```

```
aiohttp
fsspec
matplotlib
nibabel
numpy
pandas
requests
scikit-learn
scipy
wrote sicardi-2026/requirements.lock.txt (Python 3.13, with hashes)
 entries/sicardi-2026/requirements.in       |   1 +
 entries/sicardi-2026/requirements.lock.txt | 440 ++++++++++++++++++++++++++++-
 2 files changed, 439 insertions(+), 2 deletions(-)
```

**Agent calls Bash**

```bash
cd  git diff entries/sicardi-2026/requirements.lock.txt | grep -E "^[-+][a-z].*=="
```

```
+contourpy==1.4.0 \
+cycler==0.12.1 \
+fonttools==4.69.1 \
+kiwisolver==1.5.1 \
+matplotlib==3.11.2 \
+pillow==13.0.0 \
+pyparsing==3.3.4 \
```

**Agent**

Good, only new packages. Now I'll build a dev venv to test changes on a subset.

**Agent calls Bash**

```bash
cd $TMPDIR && uv venv --quiet --python 3.13 devenv && uv pip install --quiet --python devenv/bin/python -r entries/sicardi-2026/requirements.lock.txt ipykernel nbclient nbformat 2>&1 | tail -3; devenv/bin/python -c "import matplotlib, nibabel, sklearn; print('ok')"
```

```
ok
Shell cwd was reset to
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "entries/sicardi-2026/hypo.py",
 "old_string": "def read_runs(files, labels_func, csf_func, log=print):\n    \"\"\"Stream every run once and keep what the analyses need.\n\n    labels_func: merged atlas on the functional grid (3D int); csf_func: 3D bool CSF mask.\n    For each run returns a dict with the header values, the voxels nonzero in every frame,\n    the smoothed series at the atlas voxels (T x V float32, V = voxels with any label), the CSF\n    series of the unsmoothed data, the global mean series, the temporal mean at the atlas voxels,\n    and the motion table.\n    \"\"\"\n    vox = labels_func > 0\n    out = {}\n    for key in sorted(files):\n        bold, mot = files[key]\n        data, aff, zooms = load_run(bold)\n        nonzero = (data != 0).all(axis=-1)\n        csf = data[csf_func & nonzero].mean(axis=0)\n        glob = data[nonzero].mean(axis=0)\n        sm = ndimage.gaussian_filter(data, sigma=smooth_sigma(zooms[:3]) + [0])\n        out[key] = dict(shape=data.shape, zooms=tuple(float(z) for z in zooms), affine=aff,\n                        nonzero=nonzero, ts=sm[vox].T.copy(), csf=csf, glob=glob,\n                        tmean=data[vox].mean(axis=-1), motion=load_motion(mot))",
 "new_string": "def read_runs(files, labels_func, csf_func, extra=None, csf_extra=None, log=print):\n    \"\"\"Stream every run once and keep what the analyses need.\n\n    labels_func: merged atlas on the functional grid (3D int); csf_func: 3D bool CSF mask.\n    For each run returns a dict with the header values, the voxels nonzero in every frame,\n    the smoothed series at the atlas voxels (T x V float32, V = voxels with any label), the CSF\n    series of the unsmoothed data, the global mean series, the temporal mean at the atlas voxels\n    and over the whole grid, and the motion table. extra (3D bool) adds the smoothed series of\n    further voxels (ts_extra) and csf_extra a second CSF series (csf_extra), for an atlas placed\n    with a shift.\n    \"\"\"\n    vox = labels_func > 0\n    out = {}\n    for key in sorted(files):\n        bold, mot = files[key]\n        data, aff, zooms = load_run(bold)\n        nonzero = (data != 0).all(axis=-1)\n        csf = data[csf_func & nonzero].mean(axis=0)\n        glob = data[nonzero].mean(axis=0)\n        sm = ndimage.gaussian_filter(data, sigma=smooth_sigma(zooms[:3]) + [0])\n        out[key] = dict(shape=data.shape, zooms=tuple(float(z) for z in zooms), affine=aff,\n                        nonzero=nonzero, ts=sm[vox].T.copy(), csf=csf, glob=glob,\n                        tmean=data[vox].mean(axis=-1), tmean3d=data.mean(axis=-1),\n                        motion=load_motion(mot))\n        if extra is not None:\n            out[key][\"ts_extra\"] = sm[extra].T.copy()\n        if csf_extra is not None:\n            out[key][\"csf_extra\"] = data[csf_extra & nonzero].mean(axis=0)"
}
```

```
The file entries/sicardi-2026/hypo.py has been updated successfully.
```

**Agent calls Bash**

```bash
cd entries/sicardi-2026; python -c "
import json
nb=json.load(open('reproduce_sicardi_2026.ipynb'))
for i in [5,13,14,20,23,40,43]:
    print('=== cell',i); print(''.join(nb['cells'][i]['source']))
"
```

```
=== cell 5
## Reading the runs

Each run is streamed once (about 130 MB compressed, 680 MB as float64). The helper keeps, per run, the
voxels nonzero in every frame, the smoothed series at the atlas voxels, the CSF and global mean
series, the temporal mean image and the motion table (`hypo.read_runs`).
=== cell 13
iv = np.argwhere(vox)
cent = iv.mean(axis=0)
coords_mm = (iv - cent) * np.array(fzooms[:3])
lags = range(-5, 6)
cc = []
for k in keys:
    fd = hypo.framewise_displacement(runs[k]["motion"], coords_mm)
    runs[k]["fd"] = fd
    dv = np.r_[0, np.sqrt((np.diff(runs[k]["ts"], axis=0) ** 2).mean(axis=1))]  # DVARS of the atlas voxels
    cc.append([stats.spearmanr(fd[5:-5], np.roll(dv, -l)[5:-5])[0] for l in lags])
cc = np.array(cc)
print("median over runs of the Spearman correlation of FD with DVARS shifted by a lag (frames):")
print(pd.Series(np.median(cc, axis=0), index=list(lags)).round(3).to_string())
[... 63 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/dev; cat > $TMPDIR/dev/patch.py <<'EOF'
import nbformat, sys
P = "entries/sicardi-2026/reproduce_sicardi_2026.ipynb"
nb = nbformat.read(P, as_version=4)
C = nb.cells
def src(i): return C[i].source
def rep(i, old, new):
    assert old in C[i].source, (i, old[:60])
    C[i].source = C[i].source.replace(old, new)

# cell 1: matplotlib
rep(1, "import hypo\n", "import matplotlib\nmatplotlib.use(\"Agg\")\nimport matplotlib.pyplot as plt\nfrom threadpoolctl import threadpool_limits\nimport hypo\n")

# cell 5 text
rep(5, "series, the temporal mean image and the motion table (`hypo.read_runs`).",
    "series, the temporal mean image and the motion table (`hypo.read_runs`). It also keeps the smoothed\n"
    "series of the voxels that the atlas covers when it is moved one functional voxel down the z axis, and\n"
    "the CSF series under that move, for the variant that places the atlas so (the alignment check of\n"
    "fmri-dataset-link finds the CSF contrast largest there).")

# cell 6: shifted atlas
rep(6, "runs = hypo.read_runs(files, labels_func, csf_func, log=lambda *a: None)",
    "# the atlas moved by -1 functional voxel along z (np.roll, as in the alignment check of fmri-dataset-link)\n"
    "labels_z = np.roll(labels_func, -1, axis=2); labels_z[:, :, -1] = 0\n"
    "extra_z = (labels_z > 0) & ~(labels_func > 0)\n"
    "csf_z = np.isin(labels_z, csf_ids)\n"
    "runs = hypo.read_runs(files, labels_func, csf_func, extra=extra_z, csf_extra=csf_z, log=lambda *a: None)")

# cell 14 text
rep(14, "three functional voxels along each axis.",
    "three functional voxels along each axis, and along z, where the ratio peaks off zero, in steps of\n"
    "40 um (the atlas grid) by resampling the atlas with a shifted origin. A figure shows the atlas's\n"
    "edges on the mean EPI, unshifted and shifted by -1 voxel on z.")

# cell 15: subvoxel profile and overlay
C[15].source += '''
# z profile in steps of the 40 um atlas grid: atlas shift s (functional voxels) samples the atlas at the
# voxel centre plus s voxels along z, which equals np.roll(labels, -s) for whole voxels
tm3 = np.mean([runs[k]["tmean3d"] for k in keys], axis=0)
zprof = {}
for s in np.round(np.arange(-2.0, 1.01, 0.04 / fzooms[2]), 3):
    f2 = faff.copy(); f2[:3, 3] = faff[:3, 3] + s * faff[:3, 2]
    lab = hypo.resample_labels(merged, aff40, fshape, f2)
    c = np.isin(lab, csf_ids) & comm3
    b = (lab > 0) & ~np.isin(lab, csf_ids) & comm3
    zprof[s] = tm3[c].mean() / tm3[b].mean()
zprof = pd.Series(zprof)
print("\\nCSF / tissue ratio by atlas shift along z in 40 um steps (functional voxels; -1 = 0.173 mm):")
print(zprof.round(3).to_string())
print(f"largest at shift {zprof.idxmax():.2f} voxels ({zprof.idxmax() * fzooms[2]:.3f} mm)")
# figure: atlas edges on the mean EPI, a coronal slice and a sagittal slice through the hypothalamus
hc_ = np.argwhere(hyp_func > 0).mean(axis=0).round().astype(int)
def edges(lab):
    e = np.zeros(lab.shape, bool)
    for ax in range(lab.ndim):
        d = np.diff(lab, axis=ax) != 0
        sl = [slice(None)] * lab.ndim; sl[ax] = slice(1, None)
        e[tuple(sl)] |= d
    return e
fig, axs = plt.subplots(2, 2, figsize=(11, 9))
for row, (lab, title) in enumerate([(labels_func, "atlas as deposited"), (labels_z, "atlas shifted -1 voxel on z")]):
    hyp_l = np.where(np.isin(lab, list(hypo.HYPO)), lab, 0); csf_l = np.isin(lab, csf_ids).astype(int)
    for col, (sl, name) in enumerate([((slice(None), hc_[1], slice(None)), f"slice y = {hc_[1]}"),
                                      ((hc_[0], slice(None), slice(None)), f"x = {hc_[0]}")]):
        ax = axs[row, col]
        ax.imshow(tm3[sl].T, origin="lower", cmap="gray", aspect=(fzooms[2] / (fzooms[0] if col == 0 else fzooms[1])))
        for l_, colr in [(lab[sl] * (lab[sl] < 400), "#ffd400"), (hyp_l[sl], "#ff3030"), (csf_l[sl], "#30a0ff")]:
            e = np.ma.masked_where(~edges(l_), np.ones(l_.shape))
            ax.imshow(e.T, origin="lower", cmap=matplotlib.colors.ListedColormap([colr]), alpha=0.9,
                      aspect=(fzooms[2] / (fzooms[0] if col == 0 else fzooms[1])), interpolation="nearest")
        ax.set_title(f"{title}, {name}"); ax.set_xlabel("x" if col == 0 else "y (slices)"); ax.set_ylabel("z")
fig.suptitle("mean EPI with label edges: DSURQE (yellow), HypoAtlas (red), ventricles (blue)")
fig.tight_layout(); plt.show()
'''

# cell 24: Table 1 matching table
rep(24, 'print("Table 1 regions with no DSURQE label:", missing_other)',
    '''print("Table 1 regions with no DSURQE label:", missing_other)
mt = []
for nm in hypo.TABLE1_OTHER + hypo.CSF_NAMES:
    ids = [v for v, (a, s, g) in names.items() if a == nm and g == "other"]
    for v in ids or [None]:
        mt.append(dict(table1_or_csf=nm, dsurqe_label=v, dsurqe_name=(None if v is None else " ".join(x for x in names[v][:2] if x)),
                       voxels_40um=(0 if v is None else int((dsq40 == v).sum())),
                       voxels_func=(0 if v is None else int((labels_func == v).sum())),
                       voxels_func_in_every_run=(0 if v is None else int(((labels_func == v) & comm3).sum()))))
mt = pd.DataFrame(mt)
print("every Table 1 region (101 to 243) and CSF label with the DSURQE label it matched:")
print(mt.to_string(index=False))''')

# cell 26: power of the sex test
C[26].source += '''
import math
floor = 2 / math.comb(len(subjects), int(males.sum()))
npairs = len(pairs_hh) + len(pairs_ho)
print(f"smallest attainable two-sided exact Mann-Whitney p with {int(males.sum())} and {int((~males).sum())} mice: {floor:.4f}; "
      f"BH over {npairs} pairs gives q < 0.05 at that p only if at least {math.ceil(floor * npairs / 0.05)} pairs reach it")
pmain = np.r_[mw_pairs(ZR[MAIN], pairs_hh)[0], mw_pairs(ZR[MAIN], pairs_ho)[0]]
print(f"pairs at that p in the main reading: {(pmain <= floor + 1e-12).sum()}")'''

# cell 30: one-sample t variant and the nature of reading b
rep(30, '''    if reading == "a":
        p = stats.wilcoxon(v, axis=0).pvalue
    else:''', '''    if reading == "a":
        p = stats.wilcoxon(v, axis=0).pvalue
    elif reading == "t":
        p = stats.ttest_1samp(v, 0, axis=0).pvalue
    else:''')
C[30].source += '''
# reading (b) compares 12 values with 12 tied zeros; scipy then uses the normal approximation with a tie
# correction, so its p values are not exact. A one-sample t test against 0 (a variant, no claims-file
# reading) has no floor on p and shows what a valid parametric one-group test finds.
for setname, hs in [("combined", hyp_comb), ("apart", hyp_sep)]:
    for mat, pr in [("8c", [(a, b) for i, a in enumerate(hs) for b in hs[i + 1:]]), ("8d", [(a, b) for a in hs for b in oth])]:
        m, p, q = onegroup(ZR[MAIN], pr, "t")
        sig[(MAIN, setname, "t", mat)] = pd.DataFrame(dict(a=[x[0] for x in pr], b=[x[1] for x in pr], mean_z=m, p=p, q=q, sig=q < 0.01))
        print(f"[{MAIN}] {setname:8s} one-sample t (variant) {mat}: {(q < 0.01).sum():4d} of {len(pr):4d} pairs at BH p<0.01 ({((q < 0.01) & (m > 0)).sum()} positive)")
d = sig[(MAIN, "combined", "b", "8d")]; vv = np.array([ZR[MAIN][:, ri[a], ri[b]] for a, b in zip(d.a, d.b)])
npos = (vv > 0).sum(axis=1)
print("8d, reading (b), significant pairs by number of the 12 mice with z > 0:", pd.Series(npos[d.sig.to_numpy()]).value_counts().sort_index().to_dict(),
      "| non-significant pairs with 12 of 12 positive:", int(((npos == 12) & ~d.sig.to_numpy()).sum()))'''

# cell 41: fli instability count
C[41].source += '''
fa = np.array([fli(ZR[MAIN], n, "a")[0] for n in FLI])
print(f"main reading (a): mouse-nucleus fLi values with |fLi| > 5: {(np.abs(fa) > 5).sum()} of {fa.size}; "
      f"median |fLi| {np.median(np.abs(fa)):.2f}")'''

# cell 44: determinism and z distribution
rep(44, "        parts.append(hypo.clean(runs[k][\"ts\"][:, ica_mask], conf, runs[k][\"fd\"] > 0.05, 20).astype(np.float32))",
         "        parts.append(hypo.clean(runs[k][\"ts\"][:, ica_mask], conf, runs[k][\"fd\"] > 0.05, 20))")
rep(44, '''def group_ica(sd):
    U, Sv, Vt = randomized_svd(Xcat, 30, random_state=sd)
    ica = FastICA(n_components=30, whiten="unit-variance", random_state=sd, max_iter=2000, tol=1e-3)
    with warnings.catch_warnings(record=True) as w:
        warnings.simplefilter("always")
        S = ica.fit_transform(Vt.T)  # voxels x components''', '''def group_ica(sd):
    # float64 and one BLAS thread: the first run of this notebook, in float32 with threaded BLAS, gave
    # different components on another machine with the same seed
    with threadpool_limits(1):
        U, Sv, Vt = randomized_svd(Xcat, 30, random_state=sd)
        ica = FastICA(n_components=30, whiten="unit-variance", random_state=sd, max_iter=2000, tol=1e-3)
        with warnings.catch_warnings(record=True) as w:
            warnings.simplefilter("always")
            S = ica.fit_transform(Vt.T)  # voxels x components''')
rep(44, '''{(Sv**2).sum() / (Xcat.astype(np.float64)**2).sum():.3f}")''', '''{(Sv**2).sum() / (Xcat**2).sum():.3f}")
# the map values: scaled by their spatial SD, so z > 2 keeps a share fixed mostly by the tails' shape
qs = np.percentile(maps, [0.1, 1, 5, 50, 95, 99, 99.9])
print("map values over all components, percentiles 0.1 1 5 50 95 99 99.9:", qs.round(2))
print(f"share of voxels with z > 2 per component: median {np.median((maps > 2).mean(0)):.3f}, "
      f"range {(maps > 2).mean(0).min():.3f} to {(maps > 2).mean(0).max():.3f} (a Gaussian gives 0.023); "
      f"excess kurtosis median {np.median(stats.kurtosis(maps, axis=0)):.1f}")''')

# cell 46: chance level of the one-voxel rule
C[46].source += '''
# chance level of the criterion's one-voxel rule: (i) the component's suprathreshold voxels placed at random
# among the ICA voxels (hypergeometric); (ii) the component's own suprathreshold map moved by a random
# whole-voxel translation (up to 10 voxels per axis) within the brain, which keeps its spatial clustering
pos3 = np.argwhere(vox)[ica_mask]
inb = np.zeros(fshape[:3], bool); inb[tuple(pos3.T)] = True
lpo3 = np.zeros(fshape[:3], bool); lpo3[tuple(pos3[is_lpo].T)] = True
bf3 = np.zeros(fshape[:3], bool); bf3[tuple(pos3[is_bf].T)] = True
N, nL, nB = len(ica_lab), int(is_lpo.sum()), int(is_bf.sum())
lc = lambda a, b: math.lgamma(a + 1) - math.lgamma(b + 1) - math.lgamma(a - b + 1)
def p_none(k, n):
    return math.exp(lc(N - k, n) - lc(N, n)) if n <= N - k else 0.0
rng_c = np.random.default_rng(seed("fig8a-novel-hypothalamic-components"))
shifts = rng_c.integers(-10, 11, size=(200, 3))
for r in "ab":
    hyper, spat = [], []
    for c in range(30):
        n = int(SUP[r][:, c].sum())
        hyper.append(1 - p_none(nL, n) - p_none(nB, n) + p_none(nL + nB, n))
        v3 = np.zeros(fshape[:3], bool); v3[tuple(pos3[SUP[r][:, c]].T)] = True
        hit = 0
        for sh in shifts:
            m3 = np.roll(v3, tuple(sh), axis=(0, 1, 2)) & inb
            hit += bool((m3 & lpo3).any() and (m3 & bf3).any())
        spat.append(hit / len(shifts))
    print(f"threshold ({r}): chance that a component meets the rule, mean over the 30 components: random voxels "
          f"{np.mean(hyper):.2f}, randomly translated map {np.mean(spat):.2f}; expected number of the 30 by chance "
          f"{np.sum(hyper):.1f} and {np.sum(spat):.1f}")'''

# cell 52: binomial chance and across-component FWE
C[52].source += '''
k_obs = int((drt.p_fwe_tfce < 0.05).sum())
print(f"expected under no sex difference: 60 x 0.05 = 3 component-directions; P(at least {k_obs} of 60) "
      f"= {stats.binom.sf(k_obs - 1, 60, 0.05):.2f} if the 60 tests were independent")
# a variant: family-wise correction over all 30 components and both directions (the maximum TFCE over
# the 60 maps per relabeling); the t maps share one scale, so their TFCE maxima are comparable
null_all = null_tfce.reshape(len(perms), -1).max(axis=1)
drt["p_fwe_tfce_all60"] = [(null_all >= v - 1e-9).mean() for v in drt.tfce_max]
print("corrected over all 60 component-directions: smallest p %.3f; below 0.05: %d"
      % (drt.p_fwe_tfce_all60.min(), int((drt.p_fwe_tfce_all60 < 0.05).sum())))'''

nbformat.write(nb, P)
print("patched", len(C))
EOF
cd  && git stash list | head -2; cp entries/sicardi-2026/reproduce_sicardi_2026.ipynb $TMPDIR/dev/orig.ipynb; $TMPDIR/devenv/bin/python $TMPDIR/dev/patch.py
```

```
patched 58
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/patch2.py <<'EOF'
import nbformat
P = "entries/sicardi-2026/reproduce_sicardi_2026.ipynb"
nb = nbformat.read(P, as_version=4)
C = nb.cells
i = [j for j, c in enumerate(C) if c.source.startswith("## Group ICA and dual regression")][0]
md = nbformat.v4.new_markdown_cell('''## Variant: the atlas one voxel lower on z

The CSF contrast of the alignment check (fmri-dataset-link) is largest with the atlas moved by -1
functional voxel (0.173 mm) along z, not at the deposited placement. The deposited placement stays the
main analysis, as the dataset is described as normalized to the HypoAtlas; this variant repeats the
voxel counts of fig8b-excluded-nuclei and the main-reading FC tests (fc-no-sex-difference,
fig8cd-significant-connections, fc-arh-vmh, fc-subiculum-mpoa, fc-lha-dmh, fli-no-lateralization) with
every label, the CSF mask included, moved so. Same ROIs, cleaning and tests; 20 edge volumes, censored.''')
code = nbformat.v4.new_code_cell('''# fig8b counts with the atlas moved
hyp_z = np.roll(hyp_func, -1, axis=2); hyp_z[:, :, -1] = 0
cz = pd.DataFrame({nm: dict(deposited=int((np.isin(hyp_func, ids) & comm3).sum()), shifted=int((np.isin(hyp_z, ids) & comm3).sum()))
                   for nm in hypo.TABLE1_HYPO for ids in [[v for v, (a, s) in hypo.HYPO.items() if a == nm]]}).T
print(cz.T.to_string())
print(f"shifted: of the paper's six excluded, below 6: {sum(cz.loc[excluded_paper, 'shifted'] < 6)} of 6 "
      f"({[n for n in excluded_paper if cz.loc[n, 'shifted'] >= 6]} at 6 or more); of the 18 retained, at 6 or more: "
      f"{sum(cz.loc[retained_paper, 'shifted'] >= 6)} of 18; retained below 6: {[n for n in retained_paper if cz.loc[n, 'shifted'] < 6]}")

# ROI series with the atlas moved: columns of ts (atlas voxels) and ts_extra (voxels only the moved atlas covers)
col = np.full(labels_func.size, -1)
col[np.flatnonzero(vox)] = np.arange(int(vox.sum()))
col[np.flatnonzero(extra_z)] = int(vox.sum()) + np.arange(int(extra_z.sum()))
roi_vox_z = {}
for name, g, sd, ids in roi_defs:
    if name in ri:
        c_ = col[np.flatnonzero(np.isin(labels_z, ids) & comm3)]
        assert (c_ >= 0).all()
        roi_vox_z[name] = c_
nv = int(vox.sum())
print("ROIs with no voxel after the move:", [n for n in names_roi if len(roi_vox_z[n]) == 0])
def roi_mean_z(k, c_):
    a, b = c_[c_ < nv], c_[c_ >= nv] - nv
    tot = runs[k]["ts"][:, a].sum(axis=1) + runs[k]["ts_extra"][:, b].sum(axis=1)
    return tot / max(1, len(c_)) if len(c_) else np.full(len(tot), np.nan)
roi_ts_z = {k: np.stack([roi_mean_z(k, roi_vox_z[n]) for n in names_roi], axis=1) for k in keys}
Zz = []
for s in subjects:
    parts = []
    for k in [k for k in keys if k[0] == s]:
        conf = np.c_[runs[k]["motion"][mot_cols].to_numpy(), runs[k]["csf_extra"]]
        parts.append(hypo.clean(roi_ts_z[k], conf, runs[k]["fd"] > 0.05, 20))
    Zz.append(hypo.fisher_z(np.concatenate(parts)))
Zz = np.stack(Zz)
print("hypothalamic ROI voxels, deposited -> shifted:", {n: f"{len(roi_vox[n])}->{len(roi_vox_z[n])}" for n in hyp_comb})

# fc-no-sex-difference
p1, _ = mw_pairs(Zz, pairs_hh); p2, _ = mw_pairs(Zz, pairs_ho)
qz = hypo.bh(np.r_[p1, p2])
print(f"fc-no-sex-difference, shifted: smallest BH p over {len(qz)} pairs {np.nanmin(qz):.3f}; significant at 0.05: {(qz < 0.05).sum()}")
# fig8cd and the three pairs
sig_z = {}
for reading in "abt":
    for mat, pr in [("8c", [(a, b) for i, a in enumerate(hyp_comb) for b in hyp_comb[i + 1:]]), ("8d", [(a, b) for a in hyp_comb for b in oth])]:
        m, p, q = onegroup(Zz, pr, reading)
        sig_z[(reading, mat)] = pd.DataFrame(dict(a=[x[0] for x in pr], b=[x[1] for x in pr], mean_z=m, p=p, q=q, sig=q < 0.01))
        print(f"fig8cd, shifted, combined, reading {reading} {mat}: {(q < 0.01).sum()} of {len(pr)} at BH p<0.01")
def prow(reading, a, b, mat="8c"):
    d = sig_z[(reading, mat)]
    return d[((d.a == a) & (d.b == b)) | ((d.a == b) & (d.b == a))].iloc[0]
for reading in "ab":
    r = prow(reading, "ARH", "VMH"); d = sig_z[(reading, "8c")]
    arh = d[(d.a == "ARH") | (d.b == "ARH")]; top = arh.sort_values("mean_z", ascending=False).iloc[0]
    sigz = d[d.sig].mean_z
    print(f"[shifted, {reading}] ARH-VMH mean z {r.mean_z:.3f}, BH p {r.q:.2g}, significant {bool(r.sig)}; ARH's strongest partner "
          f"{top.a if top.b == 'ARH' else top.b}; rank {int((sigz > r.mean_z).sum()) + 1} of {len(sigz)} significant (top quarter: {r.mean_z >= np.percentile(sigz, 75)})")
    for sub_ in ["Subiculum_L", "Subiculum_R"]:
        r = prow(reading, "MPOA", sub_, "8d")
        print(f"[shifted, {reading}] MPOA-{sub_} mean z {r.mean_z:.3f}, BH p {r.q:.2g}, significant {bool(r.sig)}")
    r = prow(reading, "LHA", "DMH")
    print(f"[shifted, {reading}] LHA-DMH mean z {r.mean_z:.3f}, uncorrected p {r.p:.2g}, BH p {r.q:.2g}, significant {bool(r.sig)}")
# fli-no-lateralization
for reading in "ab":
    ps = np.array([ols(fli(Zz, n, reading)[0])[2] for n in FLI])
    print(f"fli, shifted, overall mean ({reading}): smallest BH p intercept {np.nanmin(hypo.bh(ps[:, 0])):.3f}, sex {np.nanmin(hypo.bh(ps[:, 1])):.3f}")''')
code.metadata["tags"] = ["variant-zshift"]
C.insert(i, code); C.insert(i, md)
nbformat.write(nb, P)
print("inserted at", i)
EOF
$TMPDIR/devenv/bin/python $TMPDIR/dev/patch2.py
```

```
inserted at 43
```

**Agent calls Bash**

```bash
cd entries/sicardi-2026 && cat > $TMPDIR/dev/run.py <<'EOF'
import nbformat, sys, time
from nbclient import NotebookClient
nb = nbformat.read("reproduce_sicardi_2026.ipynb", as_version=4)
nb.cells[1].source = nb.cells[1].source.replace("SUBSET = None", "SUBSET = 4")
t = time.time()
c = NotebookClient(nb, timeout=3600, kernel_name="python3", allow_errors=False, resources={"metadata": {"path": "."}})
try:
    c.execute()
finally:
    nbformat.write(nb, sys.argv[1])
    print("time", time.time() - t)
EOF
timeout 3000 $TMPDIR/devenv/bin/python $TMPDIR/dev/run.py $TMPDIR/dev/sub.ipynb 2>&1 | tail -30
```

```
c5152 = [CI[i, j] for i in i51 for j in i52]
print("mean-image correlation between female51 and female52 runs: %s; between-subject pairs above the smallest of these: %d of %d"
      % (np.round(c5152, 4).tolist(), sum(x >= min(c5152) for x in diff), len(diff)))
ident = [(keys[i], keys[j]) for i in range(len(keys)) for j in range(i + 1, len(keys)) if np.array_equal(G[i], G[j])]
print("pairs of runs with identical global series:", ident)
------------------

----- stdout -----
largest correlation of the frame-to-frame change of the global series between two runs: 0.072 (('HAMBURGERSfmrirsfemale2', 4), ('HAMBURGERSfmrirsmale4', 4))
largest correlation of motion tables between two runs: 0.905 (('HAMBURGERSfmrirsfemale1', 3), ('HAMBURGERSfmrirsfemale1', 4))
largest correlation of temporal mean images between two runs: 0.9981 (('HAMBURGERSfmrirsmale4', 3), ('HAMBURGERSfmrirsmale4', 4))
mean-image correlation, runs of one subject: median 0.9968 (range 0.9951 to 0.9981); runs of different subjects: median 0.8781 (range 0.8383 to 0.9269)
------------------

[31m---------------------------------------------------------------------------[39m
[31mValueError[39m                                Traceback (most recent call last)
[36mCell[39m[36m [39m[32mIn[7][39m[32m, line 22[39m
[32m     18[39m i51 = [i [38;5;28;01mfor[39;00m i, k [38;5;28;01min[39;00m enumerate(keys) [38;5;28;01mif[39;00m k[[32m0[39m].endswith([33m"female51"[39m)]
[32m     19[39m i52 = [i [38;5;28;01mfor[39;00m i, k [38;5;28;01min[39;00m enumerate(keys) [38;5;28;01mif[39;00m k[[32m0[39m].endswith([33m"female52"[39m)]
[32m     20[39m c5152 = [CI[i, j] [38;5;28;01mfor[39;00m i [38;5;28;01min[39;00m i51 [38;5;28;01mfor[39;00m j [38;5;28;01min[39;00m i52]
[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'EOF'
import os
p=os.path.expandvars("$TMPDIR/dev/run.py")
s=open(p).read()
s=s.replace('nb.cells[1].source = nb.cells[1].source.replace("SUBSET = None", "SUBSET = 4")',
 'nb.cells[1].source = nb.cells[1].source.replace("SUBSET = None", "SUBSET = 4")\nnb.cells[3].source = nb.cells[3].source.replace("subjects[:SUBSET // 2] + subjects[-(SUBSET // 2):]", "[s for s in subjects if s.endswith((\'female51\', \'female52\', \'male4\', \'male5\')) and \'female4\' not in s]")')
open(p,'w').write(s)
EOF
grep -n female51 $TMPDIR/dev/run.py; timeout 3000 $TMPDIR/devenv/bin/python $TMPDIR/dev/run.py $TMPDIR/dev/sub.ipynb 2>&1 | tail -30
```

```
5:nb.cells[3].source = nb.cells[3].source.replace("subjects[:SUBSET // 2] + subjects[-(SUBSET // 2):]", "[s for s in subjects if s.endswith(('female51', 'female52', 'male4', 'male5')) and 'female4' not in s]")
[32m-> [39m[32m3893[39m r = [30;43mfunc[39;49m[30;43m([39;49m[30;43ma[39;49m[30;43m,[39;49m[30;43m [39;49m[30;43m*[39;49m[30;43m*[39;49m[30;43mkwargs[39;49m[30;43m)[39;49m
[32m   3895[39m [38;5;28;01mif[39;00m out [38;5;129;01mis[39;00m [38;5;129;01mnot[39;00m [38;5;28;01mNone[39;00m:
[32m   3896[39m     [38;5;28;01mreturn[39;00m out

[36mFile [39m[32m/tmp/claude-1001/devenv/lib/python3.13/site-packages/numpy/lib/_function_base_impl.py:4682[39m, in [36m_quantile_ureduce_func[39m[34m(a, q, weights, axis, out, overwrite_input, method, weak_q)[39m
[32m   4680[39m     arr = a.copy()
[32m   4681[39m     wgt = weights
[32m-> [39m[32m4682[39m result = [30;43m_quantile[39;49m[30;43m([39;49m[30;43marr[39;49m[30;43m,[39;49m
[32m   4683[39m [30;43m                   [39;49m[30;43mquantiles[39;49m[30;43m=[39;49m[30;43mq[39;49m[30;43m,[39;49m
[32m   4684[39m [30;43m                   [39;49m[30;43maxis[39;49m[30;43m=[39;49m[30;43maxis[39;49m[30;43m,[39;49m
[32m   4685[39m [30;43m                   [39;49m[30;43mmethod[39;49m[30;43m=[39;49m[30;43mmethod[39;49m[30;43m,[39;49m
[32m   4686[39m [30;43m                   [39;49m[30;43mout[39;49m[30;43m=[39;49m[30;43mout[39;49m[30;43m,[39;49m
[32m   4687[39m [30;43m                   [39;49m[30;43mweights[39;49m[30;43m=[39;49m[30;43mwgt[39;49m[30;43m,[39;49m
[32m   4688[39m [30;43m                   [39;49m[30;43mweak_q[39;49m[30;43m=[39;49m[30;43mweak_q[39;49m[30;43m)[39;49m
[32m   4689[39m [38;5;28;01mreturn[39;00m result

[36mFile [39m[32m/tmp/claude-1001/devenv/lib/python3.13/site-packages/numpy/lib/_function_base_impl.py:4806[39m, in [36m_quantile[39m[34m(arr, quantiles, axis, method,
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; $TMPDIR/devenv/bin/python -c "
import nbformat
nb=nbformat.read('sub.ipynb',as_version=4)
for i,c in enumerate(nb.cells):
    if c.cell_type!='code': continue
    for o in c.get('outputs',[]):
        if o.output_type=='error': print('ERROR cell',i); print(c.source[:300])
        elif i>=14 and o.output_type=='stream': print('--',i); print(o.text[:3000])
"
```

```
<persisted-output>
Output too large (29.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/75245cbf-e73a-4b7f-9e8d-79ad27a7a222/tool-results/bscda2dtv.txt

Preview (first 2KB):
-- 15
mean EPI in CSF labels / mean EPI in other atlas labels, by atlas shift (functional voxels):
               -3     -2     -1      0      1      2      3
x           1.097  1.177  1.316  1.426  1.349  1.217  1.134
y (slices)  1.263  1.312  1.344  1.426  1.320  1.212  1.144
z           1.385  1.453  1.468  1.426  1.308  1.212  1.153
shift with the largest ratio per axis: {'x': 0, 'y (slices)': 0, 'z': -1}
HypoAtlas voxels on the functional grid: 807 of which nonzero in every run: 807
voxels nonzero in every run: 72438 | of these outside every atlas label: 39260
subjects: 4 (F 2, M 2); runs per subject: [2] ; frames per run: [400] ; TR: [1.5]

CSF / tissue ratio by atlas shift along z in 40 um steps (functional voxels; -1 = 0.173 mm):
-2.000    1.212
-1.769    1.236
-1.537    1.252
-1.306    1.264
[... 26 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -B2 -A12 "ERROR" /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/75245cbf-e73a-4b7f-9e8d-79ad27a7a222/tool-results/bscda2dtv.txt | head -40; grep -n -A30 "^-- 24" /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/75245cbf-e73a-4b7f-9e8d-79ad27a7a222/tool-results/bscda2dtv.txt | head -120
```

```
328-fig8cd, shifted, combined, reading t 8d: 0 of 2592 at BH p<0.01
329-
330:ERROR cell 44
331-# fig8b counts with the atlas moved
332-hyp_z = np.roll(hyp_func, -1, axis=2); hyp_z[:, :, -1] = 0
333-cz = pd.DataFrame({nm: dict(deposited=int((np.isin(hyp_func, ids) & comm3).sum()), shifted=int((np.isin(hyp_z, ids) & comm3).sum()))
334-                   for nm in hypo.TABLE1_HYPO for ids in [[v for v, (a, 
84:-- 24
85-Table 1 regions with no DSURQE label: ['ventral tegmental area', 'substantia nigra', 'olfactory peduncle']
86-
87:-- 24
88-every Table 1 region (101 to 243) and CSF label with the DSURQE label it matched:
89-                                     table1_or_csf  dsurqe_label                                          dsurqe_name  voxels_40um  voxels_func  voxels_func_in_every_run
90-                                             CA1Or         305.0                                              CA1Or L        19423          106                       106
91-                                             CA1Or         336.0                                              CA1Or R        17570           96                        96
92-                                              LMol         306.0                                               LMol R        21169          138                       138
93-                                              LMol         307.0                                               LMol L        21591          146                       146
94-                                            CA1Rad         308.0                                             CA1Rad R        23899          148                       148
95-                                            CA1Rad         309.0                                             CA1Rad L        22171          145                       145
96-                                             CA2Py         310.0                                              CA2Py R         1750           13                  
[... 46 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 280,330p /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/75245cbf-e73a-4b7f-9e8d-79ad27a7a222/tool-results/bscda2dtv.txt
```

```
LHA       -0.4329  -1.5520   0.0156   0.0268 -0.4329  0.3863 -0.6706  0.4843       0.250  0.7170  0.7086  0.6250
VMH       -0.2487  -1.1001   1.0629   0.0140 -0.2487  0.6692  0.8205  0.4995       0.625  0.7170  0.7086  0.9375
ARH       -0.4939  -1.2026   0.2291   0.0024 -0.4939  0.2283 -0.6178  0.3955       0.250  0.7170  0.7086  0.6250
DMH        1.1920   0.1263   2.6854   0.0058  1.1920  0.1340  1.2506  0.3276       0.125  0.7170  0.7086  0.6250
PH         0.7834  -0.6358   3.9469   0.0064  0.7834  0.5582 -1.9213  0.4831       1.000  0.7170  0.7086  1.0000
PMv       -0.1985  -1.1543   0.4223   0.0185 -0.1985  0.6646  0.3350  0.7123       0.625  0.7170  0.8904  0.9375
PMd        0.7384  -0.6161   3.5358   0.0042  0.7384  0.5497 -1.6039  0.5196       0.875  0.7170  0.7086  0.9375
MBs       -0.9757  -5.4879   0.9083   0.0071 -0.9757  0.6051  2.6283  0.4990       0.875  0.7170  0.7086  0.9375
[20 vol, censored, (b)] intercepts BH p<0.05: [] (smallest 0.717); sex BH p<0.05: [] (smallest 0.709); Wilcoxon BH p<0.05: [] (smallest 0.625); uncorrected intercept p<0.05: []
[20 vol, uncensored, (a)] intercepts BH p<0.05: [] (smallest 0.775); sex BH p<0.05: [] (smallest 0.831); Wilcoxon BH p<0.05: [] (smallest 0.938); uncorrected intercept p<0.05: []
[20 vol, uncensored, (b)] intercepts BH p<0.05: [] (smallest 0.717); sex BH p<0.05: [] (smallest 0.709); Wilcoxon BH p<0.05: [] (smallest 0.625); uncorrected intercept p<0.05: []

-- 41
[13 vol (20 s), censored, (a)] intercepts BH p<0.05: [] (smallest 0.688); sex BH p<0.05: [] (smallest 0.860); Wilcoxon BH p<0.05: [] (smallest 0.938); uncorrected intercept p<0.05: []
[13 vol (20 s), censored, (b)] intercepts BH p<0.05: [] (smallest 0.627); sex BH p<0.05: [] (smallest 0.744); Wilcoxon BH p<0.05: [] (smallest 0.781); uncorrected intercept p<0.05: []

-- 41
[13 vol (20 s), uncensored, (a)] intercepts BH p<0.05: [] (smallest 0.688); sex BH p<0.05: [] (smallest 0.860); Wilcoxon BH p<0.05: [] (smallest 0.938); uncorrected intercept p<0.
[... 33 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 230,262p /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/75245cbf-e73a-4b7f-9e8d-79ad27a7a222/tool-results/bscda2dtv.txt; grep -n "^-- 3[0-2]" -A12 /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/75245cbf-e73a-4b7f-9e8d-79ad27a7a222/tool-results/bscda2dtv.txt | grep -v "reading [ab] 8" | head -30
```

```
per mouse z, MPOA-Subiculum L and R (main reading):
                              L      R
HAMBURGERSfmrirsfemale51  0.038  0.090
HAMBURGERSfmrirsfemale52  0.141 -0.002
HAMBURGERSfmrirsmale4     0.183  0.065
HAMBURGERSfmrirsmale5    -0.060  0.139

-- 38
[20 vol, censored, a] LHA-DMH mean z -0.011, uncorrected p 0.62, BH p 0.82, significant False
[20 vol, censored, b] LHA-DMH mean z -0.011, uncorrected p 0.28, BH p 0.38, significant False
[20 vol, uncensored, a] LHA-DMH mean z -0.011, uncorrected p 0.62, BH p 0.82, significant False
[20 vol, uncensored, b] LHA-DMH mean z -0.011, uncorrected p 0.28, BH p 0.38, significant False
[13 vol (20 s), censored, a] LHA-DMH mean z -0.022, uncorrected p 0.62, BH p 0.84, significant False
[13 vol (20 s), censored, b] LHA-DMH mean z -0.022, uncorrected p 0.28, BH p 0.4, significant False
[13 vol (20 s), uncensored, a] LHA-DMH mean z -0.022, uncorrected p 0.62, BH p 0.84, significant False
[13 vol (20 s), uncensored, b] LHA-DMH mean z -0.022, uncorrected p 0.28, BH p 0.4, significant False
per mouse z (main reading): [-0.011, 0.052, -0.063, -0.02]

-- 41
[20 vol, censored, overall mean (a)]
[... 38 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/patch3.py <<'EOF'
import nbformat
P = "entries/sicardi-2026/reproduce_sicardi_2026.ipynb"
nb = nbformat.read(P, as_version=4)
C = nb.cells
def find(s): 
    r = [j for j, c in enumerate(C) if s in c.source]; assert len(r) == 1, (s, r); return r[0]
def rep(i, old, new):
    assert old in C[i].source, (i, old[:60]); C[i].source = C[i].source.replace(old, new)
i = find("z profile in steps of the 40 um atlas grid")
rep(i, """# z profile in steps of the 40 um atlas grid: atlas shift s (functional voxels) samples the atlas at the
# voxel centre plus s voxels along z, which equals np.roll(labels, -s) for whole voxels""",
"""# z profile in steps of the 40 um atlas grid: an atlas shift s (functional voxels, the sign of np.roll above)
# samples the atlas at the voxel centre minus s voxels along z""")
rep(i, "for s in np.round(np.arange(-2.0, 1.01, 0.04 / fzooms[2]), 3):\n    f2 = faff.copy(); f2[:3, 3] = faff[:3, 3] + s * faff[:3, 2]",
       "for s in np.round(np.arange(-3.0, 1.01, 0.04 / fzooms[2]), 3):\n    f2 = faff.copy(); f2[:3, 3] = faff[:3, 3] - s * faff[:3, 2]")
rep(i, 'print(f"largest at shift {zprof.idxmax():.2f} voxels ({zprof.idxmax() * fzooms[2]:.3f} mm)")',
       'print(f"largest at shift {zprof.idxmax():.2f} voxels ({zprof.idxmax() * fzooms[2]:.3f} mm); at 0: {zprof.iloc[np.argmin(np.abs(zprof.index))]:.3f}")')
i = find("every Table 1 region (101 to 243)")
rep(i, "mt = pd.DataFrame(mt)", 'mt = pd.DataFrame(mt).astype({"dsurqe_label": "Int64"})')
i = find("# fig8b counts with the atlas moved")
rep(i, "(top quarter: {r.mean_z >= np.percentile(sigz, 75)})", "(top quarter: {len(sigz) > 0 and r.mean_z >= np.percentile(sigz, 75)})")
nbformat.write(nb, P)
EOF
$TMPDIR/devenv/bin/python $TMPDIR/dev/patch3.py && cd entries/sicardi-2026 && timeout 3000 $TMPDIR/devenv/bin/python $TMPDIR/dev/run.py $TMPDIR/dev/sub.ipynb 2>&1 | tail -5; date -u
```

```
[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.
time 1194.2404236793518
Mon Dec 21 22:47:17 UTC 2026
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; $TMPDIR/devenv/bin/python -c "
import nbformat
nb=nbformat.read('sub.ipynb',as_version=4)
for i,c in enumerate(nb.cells):
    if c.cell_type!='code': continue
    if i in (15,) or i>=45:
        print('== cell',i)
        for o in c.get('outputs',[]):
            if o.output_type=='stream': print(o.text[-2500:])
            elif o.output_type=='error': print('ERROR', o.ename, o.evalue)
            else: print(o.output_type, list(o.get('data',{}).keys()))
"
```

```
== cell 15
mean EPI in CSF labels / mean EPI in other atlas labels, by atlas shift (functional voxels):
               -3     -2     -1      0      1      2      3
x           1.097  1.177  1.316  1.426  1.349  1.217  1.134
y (slices)  1.263  1.312  1.344  1.426  1.320  1.212  1.144
z           1.385  1.453  1.468  1.426  1.308  1.212  1.153
shift with the largest ratio per axis: {'x': 0, 'y (slices)': 0, 'z': -1}
HypoAtlas voxels on the functional grid: 807 of which nonzero in every run: 807
voxels nonzero in every run: 72438 | of these outside every atlas label: 39260
subjects: 4 (F 2, M 2); runs per subject: [2] ; frames per run: [400] ; TR: [1.5]


CSF / tissue ratio by atlas shift along z in 40 um steps (functional voxels; -1 = 0.173 mm):
-3.000    1.385
-2.769    1.391
-2.537    1.405
-2.306    1.429
-2.075    1.454
-1.844    1.448
-1.612    1.447
[... 127 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; $TMPDIR/devenv/bin/python -c "
import nbformat,base64
nb=nbformat.read('sub.ipynb',as_version=4)
for o in nb.cells[15].outputs:
    if 'data' in o and 'image/png' in o.data: open('fig.png','wb').write(base64.b64decode(o.data['image/png'])); print('saved')
"
```

```
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd entries/sicardi-2026; $TMPDIR/devenv/bin/python - <<'EOF'
import nbformat
P="reproduce_sicardi_2026.ipynb"
nb=nbformat.read(P,as_version=4)
nb.cells[1].source=nb.cells[1].source.replace('import matplotlib\nmatplotlib.use("Agg")\n','import matplotlib\n')
nbformat.write(nb,P)
print(nb.cells[1].source)
EOF
cat > $TMPDIR/dev/t.py <<'EOF'
import nbformat
from nbclient import NotebookClient
nb = nbformat.v4.new_notebook(); nb.cells=[nbformat.v4.new_code_cell("import matplotlib\nimport matplotlib.pyplot as plt\nplt.plot([1,2]); plt.show()")]
NotebookClient(nb, kernel_name="python3").execute()
print([list(o.get('data',{}).keys()) for o in nb.cells[0].outputs])
EOF
$TMPDIR/devenv/bin/python $TMPDIR/dev/t.py 2>&1 | tail -1
```

```
import os, sys, time, zlib, resource
os.environ.setdefault("OMP_NUM_THREADS", "2")
import numpy as np
import pandas as pd
from scipy import stats, ndimage
from scipy.sparse.csgraph import connected_components
import matplotlib
import matplotlib.pyplot as plt
from threadpoolctl import threadpool_limits
import hypo

SUBSET = None  # None runs every subject
PAPER = "sicardi-2026"
def seed(claim):
    return zlib.crc32(f"{PAPER}/{claim}".encode())
t0 = time.time()
pd.set_option("display.width", 200, "display.max_columns", 50, "display.max_rows", 200)
[['text/plain', 'image/png']]
```

**Agent calls Bash**

```bash
cd  date -u; python tools/entry.py check entries/sicardi-2026 2>&1 | tail -5
```

```
Mon Dec 21 22:47:43 UTC 2026
0 error(s)
```

**Agent**

The edits are in and test cleanly on a 4-mouse subset. Now running the full entry (about 40 min) to get the numbers.

**Agent calls Bash**

```bash
cd  python tools/entry.py all entries/sicardi-2026 2>&1 | tail -15; date -u
```

```
Installed kernelspec registry-sicardi-2026 in executed/sicardi-2026/.venv/share/jupyter/kernels/registry-sicardi-2026
0 error(s)
pass  reproduce_sicardi_2026.ipynb  (2571 s)
Mon Dec 21 23:31:02 UTC 2026
```

**Agent calls Bash**

```bash
cd  python -c "
import json
nb=json.load(open('executed/sicardi-2026/reproduce_sicardi_2026.ipynb'))
for i,c in enumerate(nb['cells']):
    if c['cell_type']!='code': continue
    if i in (15,24,26,30,41,44) or i>=46:
        print('== cell',i)
        for o in c.get('outputs',[]):
            if 'text' in o: 
                t=''.join(o['text'])
                print(t if i not in (24,47,48) else t[-3500:])
            elif o.get('output_type')=='error': print('ERROR')
            else: print(list(o.get('data',{}).keys()))
" > $TMPDIR/out1.txt; wc -l $TMPDIR/out1.txt
```

```
382 /tmp/claude-1001/out1.txt
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/out1.txt"
}
```

```
1	== cell 15
2	mean EPI in CSF labels / mean EPI in other atlas labels, by atlas shift (functional voxels):
3	               -3     -2     -1      0      1      2      3
4	x           1.087  1.168  1.307  1.419  1.338  1.198  1.113
5	y (slices)  1.260  1.311  1.354  1.419  1.310  1.211  1.146
6	z           1.383  1.452  1.464  1.419  1.299  1.202  1.145
7	shift with the largest ratio per axis: {'x': 0, 'y (slices)': 0, 'z': -1}
8	HypoAtlas voxels on the functional grid: 807 of which nonzero in every run: 807
9	voxels nonzero in every run: 68881 | of these outside every atlas label: 36212
10	subjects: 12 (F 7, M 5); runs per subject: [2] ; frames per run: [400] ; TR: [1.5]
11	
12	
13	CSF / tissue ratio by atlas shift along z in 40 um steps (functional voxels; -1 = 0.173 mm):
14	-3.000    1.383
15	-2.769    1.386
16	-2.537    1.401
17	-2.306    1.426
18	-2.075    1.451
19	-1.844    1.445
20	-1.612    1.441
[... 363 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python -c "
import json,base64,os
nb=json.load(open('executed/sicardi-2026/reproduce_sicardi_2026.ipynb'))
for i in (47,48):
    for o in nb['cells'][i]['outputs']:
        if 'text' in o: print(''.join(o['text'])[:1500])
for o in nb['cells'][15]['outputs']:
    if 'data' in o and 'image/png' in o['data']: open(os.environ['TMPDIR']+'/fig.png','wb').write(base64.b64decode(o['data']['image/png']))
"
```

```
{'default mode': 1376, 'hippocampus': 2255, 'hypothalamus': 701, 'lateral cortex': 5980} voxels per group
threshold (a), the four groups: networks found 3 of 4: {'default mode': 16, 'hippocampus': 11, 'lateral cortex': 0}
threshold (a), groups plus other: networks found 2 of 4: {'default mode': 16, 'lateral cortex': 0}
threshold (b), the four groups: networks found 3 of 4: {'default mode': 16, 'hippocampus': 11, 'lateral cortex': 2}
threshold (b), groups plus other: networks found 2 of 4: {'default mode': 16, 'lateral cortex': 2}
           n_sup  default mode  hippocampus  hypothalamus  lateral cortex  other            name      frac
component                                                                                                 
0           1101            13           11             1             926    150  lateral cortex  0.841054
1            715            17            4             3             484    207  lateral cortex  0.676923
2            780             0           14             3             606    157  lateral cortex  0.776923
3            909            76           34             3             490    306  lateral cortex  0.539054
4            697            39           75             1              96    486  lateral cortex  0.137733
5            819             3           55             4             371    386  lateral cortex  0.452991
6            894             2           38             0              97    757  lateral cortex  0.108501
7
DSURQE labels named for the diagonal band: [] -> the basal forebrain is used: [52, 152]
LPO voxels: 86 basal forebrain voxels: 414
threshold (a): components with LPO and basal forebrain voxels: [8, 12, 13, 14, 18, 20, 22, 26]; not one of the four networks: [8, 12, 13, 14, 18, 20, 22, 26]
   component 8: LPO 3, BF 33 voxels, hypothalamic 10 of 904; largest labels: {'amygdala': np.int64(137), 'striatum': np.int64(81), 'corpus callosum': np.int64(64), 'Piriform cortex': np.int64(45), 'basal forebr
[... 7 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd  python -c "
import json
nb=json.load(open('executed/sicardi-2026/reproduce_sicardi_2026.ipynb'))
t=''.join(''.join(o.get('text','')) for o in nb['cells'][24]['outputs'])
print(t[:t.find('ROIs with no voxel')])
" | awk '{print}' | cut -c1-200 | head -170
```

```
Table 1 regions with no DSURQE label: ['ventral tegmental area', 'substantia nigra', 'olfactory peduncle']
every Table 1 region (101 to 243) and CSF label with the DSURQE label it matched:
                                     table1_or_csf  dsurqe_label                                          dsurqe_name  voxels_40um  voxels_func  voxels_func_in_every_run
                                             CA1Or           305                                              CA1Or L        19423          106                       106
                                             CA1Or           336                                              CA1Or R        17570           96                        96
                                              LMol           306                                               LMol R        21169          138                       138
                                              LMol           307                                               LMol L        21591          146                       146
                                            CA1Rad           308                                             CA1Rad R        23899          148                       148
                                            CA1Rad           309                                             CA1Rad L        22171          145                       145
                                             CA2Py           310                                              CA2Py R         1750           13                        13
                                             CA2Py           311                                              CA2Py L         1886            8                         8
                                             CA2Or           312                                              CA2Or R         3752           22                        22
                                             CA2Or           313                                              C
[... 142 more lines not kept]
```

**Agent calls Bash**

```bash
cd  ls paper/; grep -n -E "^\s*(1[0-9]{2}|2[0-4][0-9])\b" paper/*.txt | head -5; grep -n -i "table 1" paper/10.64898-2026.01.08.698542.txt | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  sed -n 200,240p paper/10.64898-2026.01.08.698542.txt | tr '\n' '|' | cut -c1-3000; echo; sed -n 537,600p paper/10.64898-2026.01.08.698542.txt | tr '\n' '|' | cut -c1-5000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  sed -n 205,330p paper/10.64898-2026.01.08.698542.txt | paste -sd'|' | cut -c1-6000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd entries/sicardi-2026; python -c "
import json
nb=json.load(open('reproduce_sicardi_2026.ipynb'))
for i,c in enumerate(nb['cells']):
    if c['cell_type']=='markdown': print(i, repr(''.join(c['source'])[:80]))
"
```

```
0 '# Reproducing Sicardi et al. (2026) from EBRAINS:YWYK-MGF\n\nPaper. Sicardi, Labou'
2 "## Files and metadata\n\nThe data proxy's file list, the dataset's subjects and ru"
5 '## Reading the runs\n\nEach run is streamed once (about 130 MB compressed, 680 MB '
8 'Checks of the description against the values. The description (archive and data '
10 '### Recordings deposited twice\n\nThe global mean series, the motion tables and th'
12 '### Shared clock of the BOLD series and the motion tables\n\nThere is no task, so '
14 "## fmri-dataset-link\n\n> The dataset holds the paper's rs-fMRI, 13 mice with two "
16 '**Result: partially reproduced.** The dataset holds 12 mice (7 named female, 5 m'
17 '## atlas-24-nuclei\n\n> A 40 um isotropic template was built from twelve ex vivo T'
19 '**Result: partially reproduced.** The deposited segmentation holds all 24 nuclei'
20 '## fig8b-excluded-nuclei\n\n> In the rs-fMRI images the ME, SCN, VLPO, VMPO, AVPV '
22 "**Result: partially reproduced.** With the criterion's nearest-neighbour resampl"
23 '## Functional connectivity: ROI series and matrices\n\nROIs: the HypoAtlas nuclei '
25 '## fc-no-sex-difference\n\n> Functional connectivity does not differ between males'
28 '**Result: reproduced.** No pair differs between the 5 males and 7 females after '
29 '## fig8cd-significant-connections\n\n> With the sexes pooled, the hypothalamic nuc'
32 '**Result: reproduced.** Under reading (b) (Mann-Whitney U against zeros), with t'
33 '## fc-arh-vmh, fc-subiculum-mpoa, fc-lha-dmh\n\n> The ARH and VMH, strongly connec'
35 '**Result: reproduced.** The ARH-VMH pair (mean z 0.213) is significant under bot'
37 "**Result: not reproduced.** The MPOA's mean z with the subiculum is 0.041 (left)"
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/sicardi-2026; python -c "
import json
nb=json.load(open('reproduce_sicardi_2026.ipynb'))
for i in [8,19,45]:
    print('==',i); print(''.join(nb['cells'][i]['source']))
"
```

```
== 8
Checks of the description against the values. The description (archive and data descriptor) says 13
mice, 6 male and 7 female, two runs of 400 frames at 1.5 s, normalized to the HypoAtlas. The data
descriptor calls the strain C57BL/6N, the paper C57BL/6J. The motion tables are antsMotionCorr
parameters through RABIES; translations are read as mm and rotations as radians (RABIES convention;
the ranges above, translations below 0.1 mm and rotations below 0.01, are consistent with it).
The functional grid and the atlas grid share their origin; the functional voxels are 0.173 x 0.35 x
0.173 mm, the in-plane resolution and slice thickness of the acquisition (Methods, fMRI acquisitions),
with the slices along the second axis.
== 19
**Result: partially reproduced.** The deposited segmentation holds all 24 nuclei of Table 1, and one
more structure, the zona incerta (labels 444 and 445), so it holds 25 distinct structures, not 24. Of
the 24, 20 have left and right labels and 4 (ME, MnPO, SuM, VOLT) are single midline labels. Labels
424 and 425, which stand in Table 1's place of the LA (lateroanterior hypothalamic nucleus), are named
"lateral_amygdlaloid" in the label file.
== 45
## Group ICA and dual regression (ica-no-sex-difference, fig8a-novel-hypothalamic-components, figs3-known-networks)

The paper ran FSL Melodic (30 components) and FSL dual_regression (Methods, Independent component
analysis). FSL cannot be installed in the entry's pip-locked environment, so a Python substitute is used
[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/patch4.py <<'EOF'
import nbformat
P = "entries/sicardi-2026/reproduce_sicardi_2026.ipynb"
nb = nbformat.read(P, as_version=4)
C = nb.cells
def setmd(start, text):
    r = [j for j, c in enumerate(C) if c.cell_type == "markdown" and c.source.startswith(start)]
    assert len(r) == 1, start; C[r[0]].source = text
def add(start, text):
    r = [j for j, c in enumerate(C) if c.cell_type == "markdown" and c.source.startswith(start)]
    assert len(r) == 1, start; C[r[0]].source += text

add("Checks of the description against the values.", """
The sex of each mouse is read from its file name (female1 to female6, with female51 and female52, and
male1 to male5). Nothing in the files records sex, so whether the missing sixth male is one of the
two mice named female51 and female52 cannot be checked here; the image correlations below show only
that they are two different mice.""")

setmd("**Result: partially reproduced.** The dataset holds 12 mice", """**Result: partially reproduced.** The dataset holds 12 mice (7 named female, 5 male), not 13, each with
two runs of 400 frames at TR 1.5 s on a grid that shares the HypoAtlas origin. The atlas lies on the
series within about one functional voxel. The CSF to tissue contrast of the mean EPI is largest with
no shift along x and the slice axis (1.419), but along z it is largest with the atlas moved by -1
voxel (1.464 against 1.419); in 40 um steps the ratio peaks at -1.15 voxels (-0.20 mm, 1.462) on a
broad plateau from about -2.1 to -0.5 voxels, and is 1.421 at 0. The contrast measure cannot tell an
offset of this size from the shape of the ventricles at this resolution, and moving the atlas by -1
voxel puts parts of the ventral nuclei (ARH, ME, PMv, PMd) outside the voxels nonzero in every run,
which the deposited placement does not (variant below). The deposited placement is kept as the main
analysis, and the variant with the atlas moved is reported for every FC claim. All 807 HypoAtlas
voxels on the functional grid are nonzero in every run. The sex split is neither Table S5's (6 and 6)
nor the archive's (6 male, 7 female).""")

setmd("**Result: partially reproduced.** With the criterion's nearest-neighbour", """**Result: partially reproduced.** With the criterion's nearest-neighbour resampling and the voxels
nonzero in every run, five of the six excluded nuclei have fewer than 6 voxels (AVPV 1, SCN 3, VLPO 4,
VMPO 4, PeVN 5), and the ME has 6. Of the 18 nuclei the paper keeps, 14 have 6 or more; the SO (5), PMv
(5), PMd (3) and MnPO (4) fall below 6, so the rule does not reproduce the paper's selection of kept
nuclei. The VMH keeps 66 voxels and the ARH 18. With the majority-vote resampling the ME also falls
below 6 (4), so all six excluded nuclei fall below 6, but 13 of the 18 kept nuclei reach 6 (the VOLT
falls to 2). With the atlas moved by -1 voxel on z (variant below), all six excluded nuclei fall below
6 (ME 0) and 13 of the 18 kept reach 6 (SO 3, PMv 0, PMd 0, VOLT 4, MnPO 4 below), so the move does
not reproduce the selection either. The intersection of the voxels nonzero in every run removes no
HypoAtlas voxel, so it cannot stand for the susceptibility-driven exclusions the paper's RS2-Net masks
made.""")

setmd("**Result: reproduced.** No pair differs between the 5 males", """**Result: reproduced.** No pair differs between the 5 males and 7 females after Benjamini-Hochberg
correction over all 5214 pairs (528 within the hypothalamus, 4686 with the rest): the smallest corrected
p is 0.675 (MPN_L with ARH_L) in the main reading and at least 0.333 in every reading and network. Of the
uncorrected tests, 280 of 5214 (5.4%) are below 0.05. The largest male-female difference of mean z is
0.18. NBS (a variant) finds no significant component (M>F p 0.055 to 0.064 over the five seeds, F>M
0.20 to 0.21). With the atlas moved by -1 voxel on z, the smallest corrected p is 0.714.

The test has little power here. With 5 males and 7 females the smallest two-sided exact Mann-Whitney p
is 2/792 = 0.0025, and BH over 5214 pairs reaches 0.05 at that p only when at least 264 pairs reach it;
12 do. The paper had 13 mice, and the absence found here is the absence of evidence with 12.""")

setmd("**Result: reproduced.** Under reading (b) (Mann-Whitney U against zeros)", """**Result: reproduced.** Under reading (b) (Mann-Whitney U against zeros), with the nuclei left and
right combined, 59 of 153 nucleus pairs (8c) and 120 of 2556 nucleus by region pairs (8d) are
significant at BH p < 0.01, nearly all positive. Under reading (a) (Wilcoxon signed-rank against 0), 39
of 153 pairs of 8c are significant and none of 8d: with 12 mice the smallest Wilcoxon p is 0.00049,
which BH over 2556 pairs passes at 0.01 only when at least 125 pairs reach it. The edge-cut and
censoring readings change the counts by at most 5.

The 8d half rests on reading (b), which the claims file allows but which is not a valid one-group test:
it compares 12 z values with 12 tied zeros, and scipy's p then comes from a normal approximation with a
tie correction. Of its 120 significant 8d pairs, 36 have z > 0 in all 12 mice, 83 in 11 and one in 1
(a negative connection), so it acts close to a sign count. A one-sample t test against 0 (a variant
outside the claims file, with no floor on p) finds 42 pairs in 8c and 13 in 8d at BH p < 0.01, so
connections with the rest of the brain are found by a valid test too, though far fewer. With the atlas
moved by -1 voxel on z, reading (b) finds 43 and 104, reading (a) 26 and 0, the t test 34 and 10.""")

setmd("**Result: reproduced.** The ARH-VMH pair (mean z 0.213)", """**Result: reproduced.** The ARH-VMH pair (mean z 0.213) is significant under both readings of the test
(BH p 0.0029 and 6e-05), the VMH is the ARH's strongest partner among the retained nuclei, and the pair
ranks 9th of the 39 (a) or 59 (b) significant pairs, inside the top quarter. Every edge-cut and
censoring reading gives the same. The result depends on where the atlas lies: with the atlas moved by
-1 voxel on z, the ARH keeps 6 of its 18 voxels, the ARH-VMH mean z falls to 0.092 and the pair is not
significant (BH p 0.022 under (a), 0.059 under (b)), and the ARH's strongest partner becomes the MBs.""")

setmd("**Result: not reproduced.** The MPOA's mean z with the subiculum", """**Result: not reproduced.** The MPOA's mean z with the subiculum is 0.041 (left) and 0.083 (right), and
neither pair is significant at BH p < 0.01 under any reading; the smallest corrected p is 0.026 (right,
reading b). The right-side z is positive in 10 of 12 mice. With the atlas moved by -1 voxel on z, the
mean z is 0.045 and 0.055 and the smallest corrected p 0.026, not significant either.""")

setmd("**Result: not reproduced.** The LHA-DMH mean z", """**Result: not reproduced.** The LHA-DMH mean z is 0.027 (per mouse -0.063 to 0.143), uncorrected p 0.27
(a) and 0.48 (b), not significant under any reading. With the atlas moved by -1 voxel on z, the mean z
is 0.025 and the corrected p 0.27 (a) and 0.21 (b).""")

setmd("**Result: reproduced.** No intercept and no sex effect of fLi", """**Result: reproduced.** No intercept and no sex effect of fLi is significant after BH correction over
the 15 nuclei, under either overall mean or any edge-cut and censoring reading (smallest corrected p
0.323 for the intercepts and 0.155 for sex). Uncorrected, the PMv intercept is below 0.05 under reading
(a) of the main pipeline. The one-sample Wilcoxon variant finds none (smallest corrected p 0.183). With
the atlas moved by -1 voxel on z, none either (smallest corrected p 0.771 for the intercepts, 0.379 for
sex; the PMv and PMd have no voxel there). The test has little power: the index divides by a mean z
near zero, whose smallest absolute value is 0.0001 (MPN), so fLi reaches 198, and 11 of the 180
mouse-nucleus values exceed 5 in absolute value against a median of 0.60. A few such values inflate the
variance of each OLS fit, so the absence of an effect says little.""")

add("## Group ICA and dual regression", """

The group ICA runs in float64 on one BLAS thread. The first run of this notebook used float32 and
threaded BLAS, and the same seed gave different components on another machine (there, 4 networks were
named under threshold (a) and 4 component-directions passed the dual-regression test; on the first
verification's machine 3 and 3). The ICA is sensitive to such small numerical differences, which is
one more reason to read its outcomes with the seed results below.

On the map scale: dividing each map by its spatial standard deviation makes z > 2 keep a share of
voxels set mostly by the shape of the map's tails (the cell below prints the share and the
percentiles). Melodic's z values divide by a voxelwise residual noise estimate instead, so the two
thresholds are not the same, and the substitute's threshold (a) is close to a fixed top 2 to 5% of each
map.""")

setmd("**Result: reproduced.** Under threshold (a), seven components", """**Result: reproduced.** Under threshold (a), eight components have suprathreshold voxels in both the
LPO and the basal forebrain (standing for the diagonal band, which DSURQE does not label), and none of
them is one of the four network components (8, 12, 13, 14, 18, 20, 22, 26). The most convincing is
component 18: 243 of its 1405 voxels in the basal forebrain and 9 in the LPO, with the piriform cortex,
amygdala and olfactory tubercle; in several others the LPO holds 1 to 3 voxels. Under (b) more
components meet the rule. Every other seed gives at least 4 such components.

The criterion's one-voxel rule is weak. A component's suprathreshold voxels placed at random would meet
it with probability 0.91 on average (27 of 30 components expected), which agrees with the first
verifier's estimate of about 0.9. Moving each component's own map by a random translation, which keeps
its spatial clustering, gives 0.16 (4.7 of 30 expected), so the 8 found are about twice what this
chance level gives. The result says little more than that some components reach the ventral forebrain;
it does not show a component like the one in Figure 8a.""")

setmd("**Result: reproduced.** Under threshold (a), z > 2, the naming rule", """**Result: partially reproduced.** Under threshold (a), z > 2, the naming rule finds three of the four
networks among the 30 components (default mode, component 16; hippocampus, 11; lateral cortex, 0) and
no hypothalamic component; threshold (b) finds the same three. With the other four seeds the count
under (a) is 3, 3, 4 and 3, so one seed of five finds all four. In the first run of this notebook (float32,
another machine) the main seed found four. The rule names most components after the lateral cortex,
the largest group; with voxels outside the four groups counted as a fifth group, only two networks
are found under either threshold.""")

setmd("**Result: not reproduced.** Under the deciding reading, TFCE", """**Result: not reproduced.** Under the deciding reading, TFCE with family-wise correction over voxels
within each component and all 792 relabelings, one component-direction shows a sex difference at
p < 0.05 (component 4, male > female, p 0.023); the voxelwise variant finds one other (component 29,
female > male, p 0.025). With the group ICA redone under the four other seeds (TFCE null from 100
relabelings), 1, 1, 3 and 2 component-directions pass, so every seed gives the same outcome.

This outcome is weak evidence of a sex difference. The criterion fails on any one of 60 tests (30
components, two directions), each corrected only over voxels, as FSL dual_regression reports them, so
about 3 would pass by chance alone; if the tests were independent, at least one would pass with
probability 0.95. Corrected over all 60 component-directions (a variant), the smallest p is 0.756.
The ICA and dual regression are a Python substitute for FSL's, and the comparison has 5 males and 7
females.""")

# variant result cell after the variant code
r = [j for j, c in enumerate(C) if "variant-zshift" in c.metadata.get("tags", [])][0]
C.insert(r + 1, nbformat.v4.new_markdown_cell("""With the atlas moved, the ventral nuclei lose voxels to the edge of the voxels nonzero in every run
(ARH 18 to 6, ME 6 to 0, PMv 5 to 0, PMd 3 to 0, VMH 66 to 52), which the deposited placement does
not do. Of the FC outcomes only fc-arh-vmh would change: the ARH-VMH pair is no longer significant.
fc-no-sex-difference, fig8cd-significant-connections, fc-subiculum-mpoa, fc-lha-dmh and
fli-no-lateralization give the same outcome, and fig8b-excluded-nuclei stays partial."""))

s = [j for j, c in enumerate(C) if c.source.startswith("## Summary")][0]
src = C[s].source
src = src.replace("| figs3-known-networks | reproduced (seed sensitive; Python substitute for Melodic) |",
                  "| figs3-known-networks | partially reproduced (3 of 4 networks; seed sensitive; Python substitute for Melodic) |")
src = src.replace("| fig8a-novel-hypothalamic-components | reproduced (Python substitute for Melodic) |",
                  "| fig8a-novel-hypothalamic-components | reproduced (a weak rule; Python substitute for Melodic) |")
src = src.replace("| fc-no-sex-difference | reproduced |", "| fc-no-sex-difference | reproduced (5 males and 7 females; little power) |")
src = src.replace("| fc-arh-vmh | reproduced |", "| fc-arh-vmh | reproduced (not with the atlas moved one voxel on z) |")
src = src.replace("| ica-no-sex-difference | not reproduced (Python substitute for Melodic and dual regression) |",
                  "| ica-no-sex-difference | not reproduced (1 of 60 tests, at chance level; Python substitute for Melodic and dual regression) |")
src = src.replace("| fig8cd-significant-connections | reproduced (under reading b; reading a gives none for 8d) |",
                  "| fig8cd-significant-connections | reproduced (8d under reading b only; reading a gives none for 8d) |")
src = src.replace("paper has 13.\n", """paper has 13. The atlas alignment is within about one voxel: the CSF contrast peaks with the atlas
0.2 mm lower on z, and with the atlas moved one voxel there, the ARH-VMH connection is no longer
significant while the other outcomes stay. The group ICA moves with small numerical differences (a
float32 run on another machine named four networks where this one names three).
""")
assert "0.2 mm lower" in src
C[s].source = src
nbformat.write(nb, P)
EOF
$TMPDIR/devenv/bin/python $TMPDIR/dev/patch4.py && grep -c "—\|rather" entries/sicardi-2026/reproduce_sicardi_2026.ipynb
```

```
Exit code 1
0
```

**Agent calls Bash**

```bash
date -u; cat entries/sicardi-2026/README.md
```

```
Mon Dec 21 23:32:40 UTC 2026
# Sicardi et al. (2026) from EBRAINS:YWYK-MGF

Tests the resting-state fMRI findings of
[Sicardi et al. (2026)](https://doi.org/10.64898/2026.01.08.698542) on
[EBRAINS:YWYK-MGF](https://doi.org/10.25493/YWYK-MGF) (v1), which holds two runs of 400 frames from each
of 12 mice, motion-corrected and normalized to the paper's HypoAtlas template. The paper's
hypothalamic segmentation ([EBRAINS:2SN7-JH7](https://doi.org/10.25493/2SN7-JH7)) is merged into the
DSURQE atlas, as the paper did, to give the regions. The ex vivo volumes, diffusion, tractography and
MRS of the paper are available from its authors on request and are not tested.

| Claim | Outcome |
|---|---|
| The dataset holds the paper's rs-fMRI (13 mice) and the atlas can be placed on it | Partially reproduced (12 mice) |
| 24 hypothalamic nuclei segmented, left and right apart | Partially reproduced |
| ME, SCN, VLPO, VMPO, AVPV and PeVN too small at fMRI resolution | Partially reproduced |
| No sex difference in functional connectivity | Reproduced |
| Significant connections among the nuclei and with the rest of the brain | Reproduced |
| Strong ARH-VMH functional connectivity | Reproduced |
| Subiculum-MPOA functional connectivity | Not reproduced |
[... 28 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/sicardi-2026; python - <<'EOF'
p="README.md"; s=open(p).read()
s=s.replace("| Group ICA recovers four known networks | Reproduced (seed sensitive) |","| Group ICA recovers four known networks | Partially reproduced (3 of 4; seed sensitive) |")
s=s.replace("EPI image; recordings deposited twice","EPI image (whole-voxel shifts on every axis, 40 um steps along z, and a figure of the label edges on\nthe mean EPI; the contrast peaks with the atlas 0.2 mm lower on z, and a variant moves it one voxel\nthere); recordings deposited twice")
s=s.replace("It takes about 37 minutes","It takes about 43 minutes")
s=s.replace("regression are a Python substitute.","regression are a Python substitute, run in float64 on one BLAS thread because its components moved\nwith small numerical differences between machines.")
open(p,"w").write(s)
p="entry.yaml"; s=open(p).read(); s=s.replace("runtime_minutes: 37","runtime_minutes: 43"); open(p,"w").write(s)
EOF
git diff --stat; cd ../..; python tools/entry.py check entries/sicardi-2026 2>&1 | tail -3
```

```
entries/sicardi-2026/README.md                    |  11 +-
 entries/sicardi-2026/entry.yaml                   |   2 +-
 entries/sicardi-2026/hypo.py                      |  15 +-
 entries/sicardi-2026/reproduce_sicardi_2026.ipynb | 412 +++++++++++++++++---
 entries/sicardi-2026/requirements.in              |   1 +
 entries/sicardi-2026/requirements.lock.txt        | 440 +++++++++++++++++++++-
 6 files changed, 813 insertions(+), 68 deletions(-)
0 error(s)
```

**Agent calls Bash**

```bash
cd  cat questions/README.md | head -60; cat questions/adams-2017.yaml | head -40
```

```
# Questions

`<dandiset>.yaml` holds an attempt's questions to a reader: places where the author or a verifier
believes the claims file misreads the paper (docs/protocol.md, "Author", step 1.6, and "Hand over for
verification"), and the reader's answers ("Reader", step 6), which say whether the claims file was
amended and why. Each question has `claim`, `question`, `passage`, `why` (how the misreading could
change the outcome), and, once answered, `answer` and `answered` (a date). Method details the claims
file lacks are not asked here: the author takes them from the paper, and a detail the paper does not
settle is a question for the paper's authors, recorded in the claim's notes and as a
`methods_unavailable` finding in the attempt. Files from before protocol `pilot-11` also hold
questions about method details, asked under the earlier rule.
# Questions from attempt adams-2017-01 (author revision after verifier round 1, 2026-12-03) about
# the claims file claims/adams-2017.yaml. Each is asked under docs/protocol.md, "Hand over for
# verification", on a point the verifier reported. The attempt applied the criteria as written.
dataset: physionet:tappy
paper: doi:10.1371/journal.pone.0188226
questions:
- claim: fig9-group-b-probabilities
  asked: 2026-12-03
  question: The criterion lets the Welch ANOVA group the Group B subjects by (a) true status or (b)
[... 27 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -h "^dataset:" questions/*.yaml | sort | uniq -c | sort -rn | head -5; grep -l "ebrains" questions/*.yaml | head -3; grep -n "dataset" claims/sicardi-2026.yaml | head -5; ls schemas 2>/dev/null | head
```

```
1 dataset: zenodo:3924718
      1 dataset: physionet:wctecgdb
      1 dataset: physionet:tappy
      1 dataset: physionet:semg
      1 dataset: physionet:patient-level-data-covid-ms
questions/arsenault-2019.yaml
questions/bianchi-2022.yaml
questions/celotto-2020.yaml
36:# EBRAINS:YWYK-MGF ("17.2 T resting-state fMRI dataset from adult mouse brains normalized to the
63:- id: fmri-dataset-link
65:  statement: The dataset holds the paper's rs-fMRI, 13 mice with two runs each of 400 volumes at TR
72:  criterion: Reproduced when the dataset holds 13 mice with two runs of 400 volumes each (or one
107:  - fmri-dataset-link
attempt.schema.json
claims.schema.json
entry.schema.json
paper-match.schema.json
record.schema.json
```

**Agent calls Bash**

```bash
cd  head -8 questions/bianchi-2022.yaml; grep -n -i "dual regression\|dual_regression\|102\b" paper/10.64898-2026.01.08.698542.txt | head; grep -n -i "Independent component analysis" paper/10.64898-2026.01.08.698542.txt | head -3
```

Result: not kept, because it reads the paper's text.

**Agent calls Write**

```json
{
 "file_path": "questions/sicardi-2026.yaml",
 "content": "# Questions from attempt sicardi-2026-01 (author revision after verifier round 1, 2026-12-21) about\n# the claims file claims/sicardi-2026.yaml. Each is asked under docs/protocol.md, \"Hand over for\n# verification\", on a point the verifier reported as a claims-file issue. The attempt applied the\n# criteria as written.\ndataset: ebrains:YWYK-MGF\npaper: doi:10.64898/2026.01.08.698542\nquestions:\n- claim: ica-no-sex-difference\n  asked: 2026-12-21\n  question: The criterion fails the claim when any of the 30 components has a voxel with TFCE\n    family-wise corrected p < 0.05 in either direction, each component corrected only over its own\n    voxels. That is 60 tests at 0.05 with no correction across them, so about 3 pass when there is no\n    sex difference at all. The paper says only that no sex differences were observed with FSL's dual\n    regression. Should the criterion correct across the 60 component-directions (or across the 30\n    components), or state the chance level it accepts?\n  passage: Results, Insights into the functional connectivity of the mouse hypothalamus, paragraph 1,\n    \"No sex differences were observed in the restingstate networks identified by group ICA97 using\n    FSL's dual regression102\"; Methods, Independent component analysis, \"A dual regression analysis\n    was used to examine between-group differences in ICA networks102.\"\n  why: In this attempt 1 of 60 component-directions passes under the deciding reading (component 4,\n    p 0.023), which makes the claim not reproduced, while the chance of at least one pass among 60\n    independent tests is 0.95. Corrected over all 60 component-directions the smallest p is 0.756,\n    which would make it reproduced.\n- claim: fig8a-novel-hypothalamic-components\n  asked: 2026-12-21\n  question: The criterion counts a component as involving the LPO and the diagonal band when its\n    suprathreshold voxels include at least one voxel of each. With about 900 suprathreshold voxels per\n    component, 86 LPO voxels and 414 basal forebrain voxels among 32091, a component placed at random\n    meets this with probability about 0.9. Figure 8a shows a component centred on these regions.\n    Should the rule ask for more, such as a share of the component's voxels or its peak in these\n    regions?\n  passage: Results, Insights into the functional connectivity of the mouse hypothalamus, paragraph 1;\n    Figure 8a legend, \"Independent component analysis highlighting functional components involving\n    the diagonal bands of Broca and the lateral preoptic nucleus, among other regions\".\n  why: The claim is reproduced here with 8 components meeting the rule, but random placement predicts\n    27 of 30 and a randomly translated map 4.7 of 30. A stricter rule could make the outcome depend on\n    whether one component (component 18 here, with 243 basal forebrain and 9 LPO voxels of 1405) is\n    counted, and so could change it.\n"
}
```

```
File created successfully at: questions/sicardi-2026.yaml (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd  python -c "
import json;s=json.load(open('schemas/attempt.schema.json'))
import pprint
d=s.get('\$defs',{}) or s.get('definitions',{})
print(list(d.keys()))
print(json.dumps(s['properties'].get('verifications'),indent=1)[:3000])
"; grep -l "verifications:" attempts/*.yaml | head -3
```

```
[]
{
 "type": "array",
 "items": {
  "type": "object",
  "additionalProperties": false,
  "required": [
   "date",
   "kind",
   "by",
   "results"
  ],
  "properties": {
   "date": {
    "type": "string",
    "format": "date"
   },
   "kind": {
    "enum": [
     "agent",
[... 93 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n -A25 "^verifications:" attempts/bianchi-2022-01.yaml | head -40; head -30 transcripts/sicardi-2026/verifier-1.md | cut -c1-300
```

```
320:verifications:
321-- date: '2026-12-17'
322-  kind: agent
323-  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebooks)
324-  reviewed: Round 1. The executed notebooks of the first run with the conclusion cells and the summaries removed, the
325-    helper modules and the claims file, with the paper; the verifier queried the EBRAINS data proxy and re-ran the
326-    fig8 concentrations itself. Report in transcripts/bianchi-2022/verifier-1-report.md. Cell numbers in the reasons
327-    refer to the handover notebooks. Points without a claim of their own, with the response. B3 (tests on traces treat
328-    5 repeats per cell from 2 animals as independent; the criterion asks for them and the cell-level variants agree),
329-    stated in the notes of fig1-ap-amplitude-unchanged; no change to the method. B4 (the 20 mV/ms onsets were not
330-    checked against eFEL at that setting), the notebook now compares the first AP's onset with eFEL's at
331-    DerivativeThreshold 20 (median difference 0, largest 3.97 mV) and adds an eFEL variant at 20 mV/ms to
332-    fig2b-threshold-increases-with-current, which gives the same outcome. B5 (prominence detection is the author's
333-    choice, justified, with eFEL-default variants), no change. B6 (step_window lands 0.4 ms early on an ideal synthetic
334-    step, exact on the data), stated in its docstring. B7 (1 of 35 files has a spike count that falls with the sweep
335-    index, unnamed), the notebook names it, 170529_3e.ABF, falling from 21 to 20 at the last sweep. B8 (the dbl.py
336-    docstring gives -67.6 mV, the notebook -68.0), corrected. B11 (the claims file's opening comment says the deposited
337-    model uses a 500 ms step; ttt.ses sets 400 ms), asked of a reader in questions/bianchi-2022.yaml. C (what the
338-    verifier could not check), the notebooks now print the eFEL version (5.7.34), the three traces without
339-    AP_amplitude, the file with a falling s
[... 36 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/rec.py <<'EOF'
import yaml
P = "attempts/sicardi-2026-01.yaml"
R = yaml.safe_load(open(P))
O = {o["claim"]: o for o in R["outcomes"]}
SHIFT = ("The atlas placement as deposited is the main analysis. The alignment check's CSF contrast peaks "
         "with the atlas 0.2 mm lower on z (-1.15 functional voxels, ratio 1.462 against 1.421 at 0), so a "
         "variant moves every label, the CSF mask included, by -1 voxel on z and repeats the test.")

o = O["fmri-dataset-link"]
o["notes"] = ("The dataset holds 12 mice, not 13; 7 are named female and 5 male, against 6 and 6 in Table S5 and "
  "6 male and 7 female in the archive's description. Sex is read from the file names; nothing in the files "
  "records it, so whether the missing male is one of the two mice named female51 and female52 cannot be "
  "checked (their images show they are two different mice). Every mouse has two runs (run 03 and run 04) of "
  "400 frames at TR 1.5 s, on one grid of 72 x 54 x 55 voxels of 0.173 x 0.35 x 0.173 mm whose origin is the "
  "HypoAtlas's. The atlas lies on the series within about one voxel. The ratio of the mean EPI in the "
  "ventricles to that in the other atlas labels is largest with no shift along x and the slice axis (1.419); "
  "along z it is largest with the atlas moved by -1 voxel (1.464). In 40 um steps it peaks at -1.15 voxels "
  "(-0.20 mm, 1.462) on a broad plateau from about -2.1 to -0.5 voxels and is 1.421 at 0. Moving the atlas "
  "by -1 voxel puts parts of the ARH, ME, PMv and PMd outside the voxels nonzero in every run, which the "
  "deposited placement does not, so the deposited placement is kept and the move is shown as a variant for "
  "every FC claim. A figure shows the label edges on the mean EPI under both. All 807 HypoAtlas voxels on the "
  "functional grid are nonzero in every run. The dependent claims are tested on the 12 mice; their sex "
  "comparisons have 5 males and 7 females where the paper had 13 mice.")

o = O["fig8b-excluded-nuclei"]
o["notes"] = ("Under the criterion's rule (nearest-neighbour resampling, voxels nonzero in every run, left and "
  "right together), five of the six excluded nuclei have fewer than 6 voxels (AVPV 1, SCN 3, VLPO 4, VMPO 4, "
  "PeVN 5) and the ME has 6. Of the 18 nuclei with connectograms, 14 have 6 or more, and the SO (5), PMv (5), "
  "PMd (3) and MnPO (4) fall below 6, so the rule would also exclude these four, which the paper keeps. The "
  "VMH has 66 voxels and the ARH 18. The counts are the same without the intersection, as every HypoAtlas "
  "voxel on the grid is nonzero in every run; the intersection therefore cannot stand for exclusions the "
  "paper's RS2-Net masks made for susceptibility artifacts. With a majority-vote resampling (a variant), all "
  "six excluded nuclei fall below 6 (ME 4) and 13 of the 18 kept nuclei reach 6 (the VOLT falls to 2). With "
  "the atlas moved by -1 voxel on z (a variant), all six fall below 6 (ME 0) and 13 of the 18 reach 6 (SO 3, "
  "PMv 0, PMd 0, VOLT 4, MnPO 4 below). The criterion's partial clause (five of six) is met; the retained "
  "half of the criterion is not, under any of these.")
o["deviations"].append(SHIFT)

o = O["fc-no-sex-difference"]
o["notes"] = ("With 5 males and 7 females, no ROI pair differs after Benjamini-Hochberg correction over all "
  "5214 pairs (528 among hypothalamic ROIs, left and right apart, and 4686 of a hypothalamic ROI with a "
  "Table 1 region). The smallest corrected p is 0.675 (MPN_L with ARH_L) in the main reading (20 edge "
  "volumes, censored), 0.693 to 0.752 in the other readings, and at least 0.333 within either network alone. "
  "Uncorrected, 280 of 5214 tests (5.4%) are below 0.05. The largest male-female difference of mean z is "
  "0.18 (MnPO with CA1Rad_L) and the median absolute difference 0.031. NBS (t threshold 3.0, 5000 "
  "permutations, a variant) finds no significant component, M>F 24 edges with p 0.055 to 0.064 over the five "
  "seeds and F>M 15 edges with p 0.201 to 0.206. With the atlas moved by -1 voxel on z the smallest corrected "
  "p is 0.714. The test has little power: with 5 and 7 mice the smallest two-sided exact Mann-Whitney p is "
  "2/792 = 0.0025, and BH over 5214 pairs reaches 0.05 at that p only when at least 264 pairs reach it; 12 "
  "do. The absence holds as tested, on fewer mice than the paper's 13.")
o["deviations"].append(SHIFT)

o = O["fig8cd-significant-connections"]
o["notes"] = ("Sexes pooled, nuclei left and right combined (the 18 kept nuclei), BH over each matrix at p < "
  "0.01. Under reading (b), Mann-Whitney U of the 12 z values against 12 zeros, 59 of 153 nucleus pairs (8c, "
  "58 positive) and 120 of 2556 nucleus by region pairs (8d, 119 positive) are significant. Under reading "
  "(a), Wilcoxon signed-rank against 0, 39 of 153 pairs in 8c and none of 8d; with 12 mice the smallest "
  "attainable Wilcoxon p is 0.00049, which BH over 2556 pairs passes at 0.01 only if at least 125 pairs reach "
  "it, so reading (a) cannot detect sparse 8d connections. With the nuclei apart, 71 of 528 and 142 of 4686 "
  "(b), 55 and 0 (a). The edge-cut and censoring readings change these counts by at most 5. The largest mean "
  "z between nuclei is 0.71 (MPOA-MPN). The claim holds under reading (b) and holds for 8c only under reading "
  "(a), so its 8d half rests on reading (b). That reading compares the z values with tied zeros, and its p "
  "values come from a normal approximation with a tie correction; of its 120 significant 8d pairs, 36 have z > "
  "0 in all 12 mice, 83 in 11 and one in 1, so it acts close to a sign count. A one-sample t test against 0 "
  "(a variant outside the claims file) finds 42 pairs in 8c and 13 in 8d, so a valid one-group test also finds "
  "connections with the rest of the brain, far fewer. With the atlas moved by -1 voxel on z, reading (b) finds "
  "43 and 104, reading (a) 26 and 0, the t test 34 and 10.")
o["deviations"].append(SHIFT)

o = O["fc-arh-vmh"]
o["notes"] = ("The ARH-VMH mean z is 0.213, significant under reading (a) (BH p 0.0029) and (b) (BH p 6e-05). "
  "The VMH is the ARH's strongest partner among the kept nuclei (reading a of \"strong\"), and the pair ranks "
  "9th among the 39 (a) or 59 (b) significant pairs, inside the top quarter (reading b). Every edge-cut and "
  "censoring reading gives the same. The result depends on the atlas placement: with the atlas moved by -1 "
  "voxel on z the ARH keeps 6 of its 18 voxels, the ARH-VMH mean z is 0.092, BH p 0.022 (a) and 0.059 (b), "
  "not significant, and the ARH's strongest partner is the MBs. The deposited placement is kept because the "
  "move puts ventral nuclei outside the voxels nonzero in every run, but the outcome is not robust to an "
  "offset of one voxel.")
o["deviations"].append(SHIFT)

o = O["fc-subiculum-mpoa"]
o["notes"] = ("The MPOA's mean z is 0.041 with the left subiculum and 0.083 with the right. Neither pair is "
  "significant at BH p < 0.01 under any reading; the smallest corrected p is 0.026 (right subiculum, reading "
  "b), 0.069 under reading (a). The right-side z is positive in 10 of 12 mice. With the atlas moved by -1 "
  "voxel on z, the mean z is 0.045 and 0.055 and the smallest corrected p 0.026, not significant either.")
o["deviations"].append(SHIFT)

o = O["fc-lha-dmh"]
o["notes"] = ("The LHA-DMH mean z is 0.027 (per mouse -0.063 to 0.143), uncorrected p 0.27 under reading (a) "
  "and 0.48 under (b), BH p 0.40 and 0.55; not significant under any reading. With the atlas moved by -1 "
  "voxel on z, the mean z is 0.025, BH p 0.27 (a) and 0.21 (b).")
o["deviations"].append(SHIFT)

o = O["fli-no-lateralization"]
o["notes"] = ("For the 15 nuclei, OLS of fLi on mean-centred sex finds no intercept and no sex effect at BH p "
  "< 0.05 under either overall mean and every edge-cut and censoring reading. In the main pipeline the "
  "smallest corrected p is 0.323 for the intercepts and 0.940 for sex with overall mean (a), and 0.722 and "
  "0.155 with (b). Uncorrected, only the PMv intercept is below 0.05 (p 0.022, reading a). The one-sample "
  "Wilcoxon variant finds none (smallest corrected p 0.183). With the atlas moved by -1 voxel on z, none "
  "either (smallest corrected p 0.771 for the intercepts and 0.379 for sex; PMv and PMd have no voxel there). "
  "The test has little power: the denominator, a mean z near 0, reaches 0.0001 for one mouse (MPN), where "
  "fLi is 198, and 11 of the 180 mouse-nucleus values exceed 5 in absolute value against a median of 0.60; "
  "such values inflate the variance of each fit, so the absence says little.")
o["deviations"].append(SHIFT)

ICA_DET = ("The group ICA runs in float64 on one BLAS thread. The first run used float32 and threaded BLAS, and "
           "the same seed gave different components on another machine (4 networks named there, 3 on the first "
           "verifier's copy and 3 here), so the ICA outcomes are sensitive to small numerical differences.")
o = O["figs3-known-networks"]
o["outcome"] = "partially_reproduced"
o["notes"] = ("Under threshold (a), z > 2, the naming rule finds three of the four networks among the 30 "
  "components (default mode, component 16 with 575 of 1109 suprathreshold voxels in the cingulate areas; "
  "hippocampus, 11; lateral cortex, 0) and no hypothalamic component; threshold (b) finds the same three. "
  "With the seed plus 1000 to 4000 the count under (a) is 3, 3, 4 and 3, so one seed of five gives the "
  "reproduced outcome. The rule names 21 of 30 components after the lateral cortex, the largest group (5980 "
  "voxels); counting the voxels outside the four groups as a fifth group, two networks are found under "
  "either threshold. The substitute's maps are scaled by their spatial standard deviation, so z > 2 keeps "
  "2.1 to 5.2% of each map's voxels (median 2.8%; a Gaussian gives 2.3%), close to a fixed top share, "
  "unlike Melodic's noise-normalized z.")
o["deviations"].insert(2, ICA_DET)

o = O["fig8a-novel-hypothalamic-components"]
o["notes"] = ("DSURQE has no diagonal band label, so the basal forebrain stands for it, as the criterion says. "
  "Under threshold (a), 8 components have suprathreshold voxels in both the LPO and the basal forebrain, "
  "and none of them is one of the four network components (8, 12, 13, 14, 18, 20, 22, 26). Component 18 has "
  "243 basal forebrain and 9 LPO voxels of 1405, with the piriform cortex, amygdala and olfactory tubercle; "
  "in several others the LPO holds 1 to 3 voxels. Under (b) more components meet the rule. Every other seed "
  "gives at least 4 such components. The criterion's one-voxel rule is met by chance often: a component's "
  "suprathreshold voxels placed at random meet it with probability 0.91 on average (27.3 of 30 expected), "
  "and each component's own map moved by a random translation, which keeps its clustering, meets it with "
  "probability 0.16 (4.7 of 30 expected). The 8 found are about twice the second chance level, and the "
  "result says little about a component like the one in Figure 8a. A reader is asked whether the rule should "
  "ask for more (questions/sicardi-2026.yaml).")

o = O["ica-no-sex-difference"]
o["notes"] = ("Dual regression of the 30 group maps, then per component a two-sample t test of male against "
  "female stage-2 maps, both directions, with family-wise correction over voxels by all 792 relabelings of "
  "the 12 mice. Under TFCE (the deciding reading) one component-direction has a voxel at p < 0.05 (component "
  "4, M>F, p 0.023); the voxelwise maximum-t variant finds one other (component 29, F>M, p 0.025). With the "
  "group ICA redone under the seed plus 1000 to 4000 (TFCE null from 100 relabelings), 1, 1, 3 and 2 "
  "component-directions pass, so the outcome is the same under all five seeds. These are 60 tests each "
  "corrected only over voxels, as FSL dual_regression reports them: about 3 would pass by chance, and at "
  "least one would pass with probability 0.95 if they were independent. Corrected over all 60 "
  "component-directions (a variant), the smallest p is 0.756. The outcome follows the criterion, but the "
  "evidence for a sex difference is at chance level, on 5 males and 7 females; a reader is asked whether the "
  "criterion should correct across components (questions/sicardi-2026.yaml).")
o["deviations"].insert(1, ICA_DET)

# finding 6 update
f = R["findings"][5]
assert f["kind"] == "methods_unavailable"
f["statement"] = f["statement"].replace("Corrected only within components, 4 of 60 component-directions pass here.",
  "Corrected only within components, 1 of 60 component-directions passes here; corrected across all 60, none does.")
assert "1 of 60" in f["statement"]

R["verifications"] = [{
  "date": "2026-12-21",
  "kind": "agent",
  "by": "Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)",
  "reviewed": (
    "Round 1. The executed notebook of the first run with the conclusion cells and the summary removed, the "
    "helper module and the claims file, with the paper; the verifier listed the EBRAINS archives itself. Report "
    "in transcripts/sicardi-2026/verifier-1-report.md; cell numbers in the reasons refer to the handover "
    "notebook. The ICA numbers it saw came from the workflow's run of the notebook, which differed from the "
    "author's first run with the same seed (float32, threaded BLAS); the revision makes the ICA float64 on one "
    "thread and re-runs everything. Points without a claim of their own, with the response. B1 (the CSF "
    "contrast peaks with the atlas shifted -1 voxel on z, not followed up), the notebook now gives the ratio in "
    "40 um steps (peak at -1.15 voxels, -0.20 mm, on a broad plateau), a figure of the label edges on the mean "
    "EPI with and without the shift, and a variant with every label moved -1 voxel on z for fig8b and every FC "
    "claim; only fc-arh-vmh would change (not significant), recorded in its notes. B2 (5 vs 7 mice not carried "
    "into the outcomes), the notes of fc-no-sex-difference, fli-no-lateralization and ica-no-sex-difference now "
    "say so, with the smallest attainable p. B3 (the ICA substitute; z > 2 keeps a fixed share), the notebook "
    "prints the map percentiles and the share above 2 (median 2.8%), and the notes say so; Melodic's own maps "
    "cannot be made in the pip-locked environment. B7 (the intersection removes nothing, so it cannot stand for "
    "RS2-Net exclusions), stated in fig8b's notes. B8 (fLi denominators near zero), the notebook counts the "
    "extreme values (11 of 180 above 5) and the notes comment. B9 (olfactory peduncle, ventral tenia tecta, "
    "TABLE1_OTHER typed by hand), the notebook prints every Table 1 region and CSF label with the DSURQE label it "
    "matched and its voxel counts; the names were checked against Table 1's text, and the numbers 101 to 243 are "
    "not in DSURQE. B10 (censoring has no effect), already stated in the notes. B11 (helper checks passed), no "
    "change. C, the TFCE was not compared with FSL randomise and Melodic's maps were not made, as FSL cannot be "
    "installed in the entry's environment; the sex of female51 and female52 cannot be checked from the files, "
    "now said in the notebook and in fmri-dataset-link's notes."),
  "results": [],
}]
res = R["verifications"][0]["results"]
def add(claim, agrees, outcome, reason, response):
    d = {"claim": claim, "agrees": agrees}
    if outcome: d["outcome"] = outcome
    d["reason"] = reason; d["response"] = response
    res.append(d)
add("fmri-dataset-link", True, "partially_reproduced",
    "Cell 7/15: 2 runs x 400 frames, TR 1.5 s, and the atlas shares the grid origin. But the dataset holds 12 mice "
    "(7 F, 5 M), not the 13 the criterion requires, confirmed from the archive listing (48 data files plus the "
    "licence, descriptor and preview, while the descriptor says 13 (6 male, 7 female)). The alignment check (cell "
    "15) peaks at a shift of -1 voxel on z, not 0.",
    "Outcome kept. The z offset is followed up (40 um profile, figure, and a variant with the atlas moved for "
    "every FC claim), and the notes say why the deposited placement stays the main analysis.")
add("atlas-24-nuclei", False, "reproduced",
    "Cell 17: all 24 Table 1 nuclei are present; 20 have separate L/R labels and 4 are single midline labels "
    "(VOLT, MnPO, ME, SuM), which is expected for midline structures. There is an extra ZI label, which is not "
    "hypothalamic in Table 1. The label file calls LA lateral_amygdlaloid, while Table 1 has Lateroanterior "
    "hypothalamic nucleus; the volume (0.08 mm3 per side) fits the hypothalamic LA.",
    "Outcome kept as partially_reproduced, and the disagreement recorded. The criterion reproduces the claim when "
    "there are 24 nuclei with separate left and right labels, as the claim's statement says; four of the 24 have "
    "one label, so that condition holds for 20, and the segmentation holds a 25th structure. That midline "
    "structures have one label is reasonable anatomy, but it is the criterion's condition that decides.")
add("fig8b-excluded-nuclei", True, "partially_reproduced",
    "Cell 19, nearest neighbour: 5 of 6 named nuclei fall below 6 voxels; ME has exactly 6, so by the rule it is "
    "kept. Also, 4 of the 18 retained nuclei fall below 6 (SO 5, PMv 5, PMd 3, MnPO 4), so the rule does not "
    "reproduce the paper's selection. Majority-vote resampling also gives 5 of 6.",
    "Outcome kept. The atlas-shift variant is added (6 of 6 below 6, 13 of 18 kept at 6 or more), and the notes "
    "say that the intersection removes no HypoAtlas voxel.")
add("fc-no-sex-difference", True, "reproduced",
    "Reproduced (weak). Cell 23: smallest BH p is 0.675 over 5214 pairs, under all four readings. The smallest "
    "uncorrected p (0.0025) is the exact floor for 5 vs 7 mice (2/792), so the test could hardly reject. NBS "
    "variant M>F p about 0.055 to 0.064 (does not decide).",
    "Outcome kept. The notebook now prints the floor and how many pairs would need to reach it (264; 12 do), and "
    "the notes say the absence holds with little power on 5 and 7 mice. The atlas-shift variant gives 0.714.")
add("ica-no-sex-difference", True, "not_reproduced",
    "Not reproduced (low confidence). Cell 41: TFCE FWE p < 0.05 in 3 component-directions (smallest p 0.0177). "
    "This is a Python substitute for Melodic and dual_regression, and 3 of 60 is exactly the count expected by "
    "chance, because the criterion corrects within each component only. Other seeds give 1 to 3 (cell 42).",
    "Outcome kept. After the re-run (float64 ICA) one component-direction passes (p 0.023), and 1, 1, 3 and 2 "
    "under the other seeds. The notebook now prints the chance level (3 expected; P of at least one 0.95) and a "
    "variant corrected over all 60 (smallest p 0.756), and the criterion's per-component correction is asked of a "
    "reader in questions/sicardi-2026.yaml.")
add("fig8a-novel-hypothalamic-components", True, "reproduced",
    "Reproduced (near-vacuous). Cell 37: under z > 2, 6 components outside the four networks contain at least one "
    "LPO voxel and one basal forebrain voxel. Component 29 (piriform, olfactory tubercle, basal forebrain, "
    "accumbens) is the only convincing one. A random 880-voxel map would meet the one-voxel rule about 90% of the "
    "time.",
    "Outcome kept. After the re-run 8 components meet the rule. The notebook now computes the chance level two "
    "ways (random voxels 0.91 per component; a randomly translated map 0.16, 4.7 of 30 expected), the notes "
    "state both, and the one-voxel rule is asked of a reader in questions/sicardi-2026.yaml.")
add("figs3-known-networks", False, "partially_reproduced",
    "Cell 36: 3 of 4 networks found (default mode 15, hippocampus 19, lateral cortex 25), with no hypothalamic "
    "component under either threshold. One of the four other seeds finds all 4 (cell 38).",
    "Outcome changed to partially_reproduced. The record's reproduced came from the author's first run, whose "
    "float32 ICA gave other components than the workflow's run the verifier saw. With the ICA made float64 on one "
    "thread, the re-run finds 3 of 4 under the main seed (no hypothalamic component) and 3, 3, 4 and 3 under the "
    "other seeds, as the verifier found.")
add("fig8cd-significant-connections", True, "reproduced",
    "Cell 26: reading (b), nuclei L/R combined, finds 59 of 153 significant pairs (8c) and 120 of 2556 (8d) at "
    "BH p < 0.01. Reading (a), Wilcoxon, finds 39 for 8c but 0 for 8d, so 8d rests on the "
    "Mann-Whitney-against-zeros reading alone, whose p-values come from a tie-corrected normal approximation and "
    "are not a valid test (B6).",
    "Outcome kept, as the criterion accepts either reading. The notes now say that 8d rests on reading (b) and "
    "how it behaves (close to a sign count), and the notebook adds a one-sample t test against 0 as a variant "
    "outside the claims file (42 pairs in 8c, 13 in 8d) and the atlas-shift variant.")
add("fc-arh-vmh", True, "reproduced",
    "Cell 29: ARH-VMH mean z 0.213, BH p 0.0029 (a) / 6e-5 (b). VMH is ARH's strongest partner, and the pair ranks "
    "9th, inside the top quarter, under all readings.",
    "Outcome kept on the deposited atlas placement. The atlas-shift variant the verifier asked for (B1) makes the "
    "pair not significant (BH p 0.022 and 0.059, mean z 0.092, ARH 6 voxels); the notes say the outcome is not "
    "robust to a one-voxel offset.")
add("fc-subiculum-mpoa", True, "not_reproduced",
    "Cell 30: MPOA-Subiculum_R mean z 0.08, smallest BH p 0.026 (reading b) against the 0.01 threshold. "
    "Subiculum_L has BH p of 0.093 or more. Not significant under any reading.",
    "Outcome kept; the atlas-shift variant gives the same (smallest BH p 0.026).")
add("fc-lha-dmh", True, "not_reproduced",
    "Cell 31: mean z 0.024 to 0.027, uncorrected p of 0.27 or more, never significant.",
    "Outcome kept; the atlas-shift variant gives the same.")
add("fli-no-lateralization", True, "reproduced",
    "Reproduced (weak). Cell 33: no intercept or sex effect reaches BH p < 0.05 under any of the 8 readings "
    "(smallest intercept q 0.323, sex q 0.155). fLi denominators reach 1e-4, giving values up to 198 (MPN), so the "
    "test has little power.",
    "Outcome kept; the notes now state the low power, with the count of extreme values, and the atlas-shift "
    "variant.")
add("fig4-7-wdsc", True, "blocked", "Needs the group tractography, which is not public.", "No change.")
for c in ["fig2b-mpn-volume", "fig2b-volumes-male-larger", "volume-no-other-dimorphism", "fig2c-so-volume-left",
          "fig2d-fa-female-higher", "md-rd-no-difference", "ndi-range", "fig2e-lpo-fa-right", "fig2e-pmv-fa-female",
          "fig2e-mpn-mpoa-fa-male", "fig2f-lpo-odi-male", "noddi-no-sex-difference", "sc-no-sex-difference",
          "fig3bc-sli-right", "fig3de-lha-connections", "arh-vmh-me-structural"]:
    add(c, True, "blocked",
        "Checked the archives: YWYK-MGF holds only BOLD runs and motion tables, 2SN7-JH7 only the segmentation and "
        "its label files, and the BCZD-T18 template repository 3 files, one population-averaged template and no "
        "per-mouse volumes. No part can be tested.", "No change.")
for c in ["fig9c-gaba-male", "fig9c-naa-male", "fig9c-ins-gly-male", "mrs-no-other-differences", "mrs-serine-detected"]:
    add(c, True, "blocked", "No MRS data in any of the deposits.", "No change.")
assert len(res) == len(R["outcomes"]), (len(res), len(R["outcomes"]))
yaml.safe_dump(R, open(P, "w"), sort_keys=False, width=110, allow_unicode=True)
print("ok")
EOF
cd  && cp attempts/sicardi-2026-01.yaml $TMPDIR/dev/rec_orig.yaml && python $TMPDIR/dev/rec.py && python tools/entry.py check entries/sicardi-2026 2>&1 | tail -5
```

```
ok
0 error(s)
```

**Agent calls Bash**

```bash
sed -i 's/The rule names 21 of 30 components/The rule names 24 of 30 components/' attempts/sicardi-2026-01.yaml && grep -c "24 of 30 components" attempts/sicardi-2026-01.yaml; git diff --stat attempts/; grep -n "—\| rather" attempts/sicardi-2026-01.yaml questions/sicardi-2026.yaml entries/sicardi-2026/README.md | head; python -c "
import yaml; yaml.safe_load(open('questions/sicardi-2026.yaml')); print('q ok')"; date -u
```

```
1
 attempts/sicardi-2026-01.yaml | 668 ++++++++++++++++++++++++++++++------------
 1 file changed, 484 insertions(+), 184 deletions(-)
q ok
Mon Dec 21 23:35:09 UTC 2026
```

**Agent calls Bash**

```bash
cd  python tools/entry.py all entries/sicardi-2026 2>&1 | tail -4; date -u
```

```
Installed kernelspec registry-sicardi-2026 in executed/sicardi-2026/.venv/share/jupyter/kernels/registry-sicardi-2026
0 error(s)
pass  reproduce_sicardi_2026.ipynb  (2574 s)
Tue Dec 22 00:18:21 UTC 2026
```

**Agent**

Confirm the final run's numbers match the previous run (ICA and variant outputs):

**Agent calls Bash**

```bash
cd  python -c "
import json
nb=json.load(open('executed/sicardi-2026/reproduce_sicardi_2026.ipynb'))
for i,c in enumerate(nb['cells']):
    if c['cell_type']!='code': continue
    t=''.join(''.join(o.get('text','')) for o in c.get('outputs',[]))
    for key in ['largest at shift','networks found','components with LPO and basal','chance that','components with TFCE','corrected over all 60','P(at least','seed 11943','shifted, a] ARH','fc-no-sex-difference, shifted','pairs at that p','one-sample t (variant) 8d','|fLi| > 5','share of voxels','notebook run time']:
        for line in t.splitlines():
            if key in line: print(i, line[:200])
" | sort -u -k2 | sort -n
```

```
15 largest at shift -1.15 voxels (-0.199 mm); at 0: 1.421
26 pairs at that p in the main reading: 12
30 [20 vol, censored] apart    one-sample t (variant) 8d:    9 of 4686 pairs at BH p<0.01 (9 positive)
30 [20 vol, censored] combined one-sample t (variant) 8d:   13 of 2556 pairs at BH p<0.01 (13 positive)
41 main reading (a): mouse-nucleus fLi values with |fLi| > 5: 11 of 180; median |fLi| 0.60
44 [shifted, a] ARH-VMH mean z 0.092, BH p 0.022, significant False; ARH's strongest partner MBs; rank 23 of 26 significant (top quarter: False)
44 fc-no-sex-difference, shifted: smallest BH p over 5214 pairs 0.714; significant at 0.05: 0
47   FastICA seed 1194360463: 65 iterations, converged: True
47 share of voxels with z > 2 per component: median 0.028, range 0.021 to 0.052 (a Gaussian gives 0.023); excess kurtosis median 1.7
48 threshold (a), groups plus other: networks found 2 of 4: {'default mode': 16, 'lateral cortex': 0}
48 threshold (a), the four groups: networks found 3 of 4: {'default mode': 16, 'hippocampus': 11, 'lateral cortex': 0}
48 threshold (b), groups plus other: networks found 2 of 4: {'default mode': 16, 'lateral cortex': 2}
48 threshold (b), the four groups: networks found 3 of 4: {'default mode': 16, 'hippocampus': 11, 'lateral cortex': 2}
49 threshold (a): chance that a component meets the rule, mean over the 30 components: random voxels 0.91, randomly translated map 0.16; expected number of the 30 by chance 27.3 and 4.7
49 threshold (a): components with LPO and basal forebrain voxels: [8, 12, 13, 14, 18, 20, 22, 26]; not one of the four networks: [8, 12, 13, 14, 18, 20, 22, 26]
49 threshold (b): chance that a component meets the rule, mean over the 30 components: random voxels 0.99, randomly translated map 0.39; expected number of the 30 by chance 29.7 and 11.8
49 threshold (b): components with LPO and basal forebrain voxels: [0, 3, 4, 5, 6, 8, 9, 10, 11, 12, 13, 14, 15, 17, 18, 20, 22, 24, 26, 27, 29]; not one of the four networks: [0, 3, 4, 5, 6, 8
[... 16 more lines not kept]
```

**Agent calls Bash**

```bash
cd  git status --short; python tools/entry.py check entries/sicardi-2026 2>&1 | tail -1
```

```
M attempts/sicardi-2026-01.yaml
 M entries/sicardi-2026/README.md
 M entries/sicardi-2026/entry.yaml
 M entries/sicardi-2026/hypo.py
 M entries/sicardi-2026/reproduce_sicardi_2026.ipynb
 M entries/sicardi-2026/requirements.in
 M entries/sicardi-2026/requirements.lock.txt
?? .bash_profile
?? .bashrc
?? .gitconfig
?? .idea
?? .mcp.json
?? .profile
?? .ripgreprc
?? .vscode
?? .zprofile
?? .zshrc
?? questions/sicardi-2026.yaml
?? scripts
0 error(s)
```

**Agent**

Round 1 is answered and recorded. One outcome changed, and I re-ran the entry twice with `tools/entry.py all`: both runs passed, gave the same numbers, and the checks show 0 errors. Nothing is committed.

**Outcome changed**
- **figs3-known-networks: reproduced → partially_reproduced.** The ICA gave different components with the same seed on different machines. My first run found all 4 networks; the run the verifier saw found 3. I made the ICA more stable (64-bit numbers, a single BLAS thread). Now the main seed finds 3 of 4 (no hypothalamic component), and the other four seeds find 3, 3, 4 and 3. That matches the verifier, and the notes say how unstable the ICA is.

**Outcomes kept, with the new numbers**
- **ica-no-sex-difference** stays not_reproduced: 1 of 60 tests now passes (p 0.023). The notebook now gives the chance level: about 3 would pass by chance, and at least one with probability 0.95. Corrected across all 60, the smallest p is 0.756.
- **fig8a-novel-hypothalamic-components** stays reproduced, with 8 components meeting the rule. The notebook now computes how often chance meets it: 0.91 per component for randomly placed voxels, 0.16 for a randomly moved map.
- **atlas-24-nuclei** stays partially_reproduced; I disagree with the verifier and recorded why. The criterion asks for 24 nuclei with separate left and right labels, and 4 have a single midline label.

**What I added in reply to the report**
- **Atlas alignment (B1):** the CSF contrast, checked in 40 µm steps, peaks with the atlas 0.20 mm lower on z, on a broad plateau. There is now a figure of the atlas edges on the mean EPI, and a variant with every label moved one voxel lower. That move pushes parts of the ARH, ME, PMv and PMd outside the voxels that hold data in every run, so the placement as deposited stays the main analysis.
  - With the atlas moved, ARH-VMH is no longer significant (BH p 0.022 and 0.059). The fc-arh-vmh outcome is kept, but its notes say it does not hold up to a one-voxel offset.
  - Every other outcome is the same under the moved atlas.
- **Statistical power:**
  - With 5 males and 7 females, the smallest possible Mann-Whitney p is 0.0025. Correction over 5214 pairs could only find a difference if 264 pairs reached that value; 12 do. This is now stated for the sex-difference claims.
  - The fLi index is unstable: 11 of 180 values exceed 5. Also stated.
- **Fig 8d:** the notes now say that 8d rests on the "compare with zeros" Mann-Whitney reading, which is not a valid one-group test. A one-sample t test, added as a variant, still finds 13 significant pairs.
- **Other outputs asked for:**
  - a table of every Table 1 region and CSF label with the DSURQE label it matched and its voxel counts;
  - the distribution of the ICA map values;
  - a note that the sex of female51 and female52 can't be checked from the files.
- **Reader questions:** I created `questions/sicardi-2026.yaml` with the verifier's two claims-file issues: the per-component correction in the ICA sex test, and the one-voxel rule in fig8a.
- **Record:** the round is under `verifications` with all 34 claims. I updated the notes and deviations to the new numbers and corrected finding 6 (from 4 of 60 tests passing to 1 of 60). No finding is rated critical, so there was no severity to review.
- **Environment:** I added `matplotlib` to the requirements for the figure and re-locked them. The runtime is now 43 minutes.

**Not done**
- I did not compare the TFCE against FSL randomise or produce Melodic's own maps. FSL can't be installed in the entry's pip-locked environment.
- I checked the hand-typed Table 1 list against Table 1's region names, but not entry by entry against its numbers 101 to 243.

## End of run

59 turns, 123 minutes, $4.59 at API prices, result: success.
