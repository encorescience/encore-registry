# aerts-2018 · author-revise-1 · run 52887301934

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/aerts-2018/verifier-1-report.md; ls -la entries/aerts-2018 transcripts/aerts-2018 paper questions
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0b46e27d-fb75-42d4-877d-1511f079c63e/tool-results/buwmhku7u.txt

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
<persisted-output>
Output too large (36.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0b46e27d-fb75-42d4-877d-1511f079c63e/tool-results/btrgpj2yq.txt

Preview (first 2KB):
Thu Dec 31 02:54:55 UTC 2026
**A. Outcomes** (31 claims: 27 reproduced, 1 partially reproduced, 3 not reproduced, 0 blocked)

"Rule (b)" is the 3.06 Hz rate tuning of the main notebook. "Rule (a)" is the input-current tuning in `seeds_and_tuning.ipynb`. "Seeds" are the five in that notebook.

| Claim | My outcome | Reason |
|---|---|---|
| link-participants | reproduced | 25 patients and 11 controls. No Table 1 ID is missing, there are no sex, age or group mismatches, and group ages and female counts are identical (cell 17). |
| model-fit-mean | reproduced | Mean is 0.264 (SD 0.086), against 0.33 ± 0.09. Seeds give 0.255–0.288 and rule (a) 0.296. It depends on G sitting at its upper limit (B1). |
| model-fit-tracks-sc-fc | reproduced, fragile | r = 0.816, just under the 0.82 limit. Four of five seeds exceed it (0.821–0.835), so they fail for being too strong. Rule (a) gives 0.763. |
| model-fit-no-group-difference | reproduced | p = 0.554, and ≥ 0.386 over the seeds. |
| model-fit-no-lesion-size-effect | reproduced | p = 0.869, n = 36. |
| fig2-optimization-improves-fit | reproduced | p < 1e-16, and D is above A and B in all 9 readings. F is 35–70, against 6.34 in the paper. |
| fig2-individual-beats-average-parameters | not_reproduced | With one J, D−A = 0.156 and D−B = 0.153, both outside tolerance. Only "A: J per region" gives a partial result (D−A = 0.060). Six readings fail and three are partial. |
| fig2-average-sc-as-good | reproduced | Tukey p is 0.57–0.99 in all readings. |
| fig3a-j-tumor-more-variable | reproduced | Levene p = 0.0007, and both patient SDs are larger. It fails with the neuroparc atlas at thresholds 0.25 and 0.1. |
[... 4 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0b46e27d-fb75-42d4-877d-1511f079c63e/tool-results/btrgpj2yq.txt"
}
```

```
1	Thu Dec 31 02:54:55 UTC 2026
2	**A. Outcomes** (31 claims: 27 reproduced, 1 partially reproduced, 3 not reproduced, 0 blocked)
3	
4	"Rule (b)" is the 3.06 Hz rate tuning of the main notebook. "Rule (a)" is the input-current tuning in `seeds_and_tuning.ipynb`. "Seeds" are the five in that notebook.
5	
6	| Claim | My outcome | Reason |
7	|---|---|---|
8	| link-participants | reproduced | 25 patients and 11 controls. No Table 1 ID is missing, there are no sex, age or group mismatches, and group ages and female counts are identical (cell 17). |
9	| model-fit-mean | reproduced | Mean is 0.264 (SD 0.086), against 0.33 ± 0.09. Seeds give 0.255–0.288 and rule (a) 0.296. It depends on G sitting at its upper limit (B1). |
10	| model-fit-tracks-sc-fc | reproduced, fragile | r = 0.816, just under the 0.82 limit. Four of five seeds exceed it (0.821–0.835), so they fail for being too strong. Rule (a) gives 0.763. |
11	| model-fit-no-group-difference | reproduced | p = 0.554, and ≥ 0.386 over the seeds. |
12	| model-fit-no-lesion-size-effect | reproduced | p = 0.869, n = 36. |
13	| fig2-optimization-improves-fit | reproduced | p < 1e-16, and D is above A and B in all 9 readings. F is 35–70, against 6.34 in the paper. |
14	| fig2-individual-beats-average-parameters | not_reproduced | With one J, D−A = 0.156 and D−B = 0.153, both outside tolerance. Only "A: J per region" gives a partial result (D−A = 0.060). Six readings fail and three are partial. |
15	| fig2-average-sc-as-good | reproduced | Tukey p is 0.57–0.99 in all readings. |
16	| fig3a-j-tumor-more-variable | reproduced | Levene p = 0.0007, and both patient SDs are larger. It fails with the neuroparc atlas at thresholds 0.25 and 0.1. |
17	| fig3a-j-tumor-mean-trend | not_reproduced | Means are higher in both patient groups, but p = 0.041, so the criterion fails. This is borderline: one seed, rule (a) (p = 0.096) and TemplateFlow thresholds 0.25 and 0.1 meet it. |
18	| fig3b-j-nontumor-no-difference | reproduced | p = 0.399
[... 508 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0b46e27d-fb75-42d4-877d-1511f079c63e/tool-results/buwmhku7u.txt"
}
```

```
1	# Protocol for an attempt
2	
3	Version: `pilot-20`. Record this version in the attempt's provenance.
4	
5	This is what agents, or people, do to attempt a target and deposit the
6	result. A target is a dataset in a public archive and a paper it names. How
7	each archive's datasets are named, versioned and read is in
8	[archives.md](archives.md); the examples here are from DANDI, the first. It is written from the pilot attempts
9	([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.
10	
11	An attempt has three roles, each a separate run with a separate context:
12	
13	- The **reader** reads the paper and writes the claims file: every finding,
14	  and how each is to be tested, taken from the paper. A second reader checks
15	  it against the paper. Readers never see the dataset's data.
16	- The **author** tests the claims on the dataset. It reads the paper to
17	  understand the claims, but the claims file binds it: it cannot change a
18	  claim's statement, expected values or criterion. A method detail the file
19	  lacks it takes from the paper, citing the passage, and it asks a reader
20	  only when it believes the file misreads the paper.
[... 800 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la entries/aerts-2018 entries/aerts-2018/* transcripts/aerts-2018 paper questions; wc entries/aerts-2018/*; git status --short | head; nproc; free -g; df -h .
```

```
-rw-r--r-- 1 runner runner  4010 Dec 31 02:35 entries/aerts-2018/README.md
-rw-r--r-- 1 runner runner  1031 Dec 31 02:35 entries/aerts-2018/entry.yaml
-rw-r--r-- 1 runner runner 16489 Dec 31 02:35 entries/aerts-2018/judge.py
-rw-r--r-- 1 runner runner 72560 Dec 31 02:35 entries/aerts-2018/reproduce_aerts_2018.ipynb
-rw-r--r-- 1 runner runner    44 Dec 31 02:35 entries/aerts-2018/requirements.in
-rw-r--r-- 1 runner runner 58504 Dec 31 02:35 entries/aerts-2018/requirements.lock.txt
-rw-r--r-- 1 runner runner 10360 Dec 31 02:35 entries/aerts-2018/seeds_and_tuning.ipynb
-rw-r--r-- 1 runner runner 32015 Dec 31 02:35 entries/aerts-2018/tvbtumor.py

entries/aerts-2018:
total 244
drwxr-xr-x   2 runner runner  4096 Dec 31 02:35 .
drwxr-xr-x 750 runner runner 28672 Dec 31 02:35 ..
-rw-r--r--   1 runner runner  4010 Dec 31 02:35 README.md
-rw-r--r--   1 runner runner  1031 Dec 31 02:35 entry.yaml
-rw-r--r--   1 runner runner 16489 Dec 31 02:35 judge.py
-rw-r--r--   1 runner runner 72560 Dec 31 02:35 reproduce_aerts_2018.ipynb
-rw-r--r--   1 runner runner    44 Dec 31 02:35 requirements.in
-rw-r--r--   1 runner runner 58504 Dec 31 02:35 requirements.lock.txt
-rw-r--r--   1 runner runner 10360 Dec 31 02:35 seeds_and_tuning.ipynb
[... 438 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "entries/aerts-2018/tvbtumor.py"
}
```

```
1	"""Load OPENNEURO:ds001226 (BTC_preop) and run the methods of Aerts et al. (2018), eNeuro 5(3).
2	
3	Everything is read into memory from the snapshot named below; nothing is written to disk. "M1" to
4	"M8" and "O1" to "O7" are the method blocks and open details in claims/aerts-2018.yaml, which cite
5	the paper and its code. "The code" is github.com/haerts/The-Virtual-Brain-Tumor-Patient at commit
6	0e720ab. Where neither settles a detail, the docstring says ASSUMPTION or standard choice.
7	"""
8	import gzip
9	import io
10	import json
11	import re
12	import urllib.request
13	import zipfile
14	import zlib
15	from concurrent.futures import ThreadPoolExecutor
16	
17	import nibabel as nib
18	import numba as nb
19	import numpy as np
20	import pandas as pd
[... 638 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "entries/aerts-2018/judge.py"
}
```

```
1	"""The criteria of claims/aerts-2018.yaml as functions. Each returns a table with one row per reading, holding
2	the numbers the criterion needs and the outcome it gives, so that both notebooks judge in the same way."""
3	import itertools
4	
5	import numpy as np
6	import pandas as pd
7	from scipy import stats
8	
9	import tvbtumor as tvb
10	
11	REP, PART, NOT = "reproduced", "partially_reproduced", "not_reproduced"
12	OK = lambda cond, part=False: REP if cond else (PART if part else NOT)
13	
14	
15	class Data:
16	    """What does not depend on the simulator."""
17	
18	    def __init__(self, people, con, tumor, scores, metrics):
19	        self.people, self.con, self.tumor, self.scores, self.metrics = people, con, tumor, scores, metrics
20	        self.patients = people.index[people.group != "CON"]
[... 235 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "entries/aerts-2018/seeds_and_tuning.ipynb"
}
```

```
<cell id="a6f3f9f3"><cell_type>markdown</cell_type># Aerts et al. (2018): five seeds and a second tuning rule

Companion of `reproduce_aerts_2018.ipynb`, on the same snapshot of
[OPENNEURO:ds001226](https://openneuro.org/datasets/ds001226/versions/5.0.1), 5.0.1, pinned for the reason given there.
It repeats the claims that rest on simulations, with the same helper functions and the same criteria, in two ways.

1. Seeds: The simulations under the seed of `model-fit-mean` and that seed plus 1000, 2000, 3000 and 4000. J_i is
   tuned anew under each seed. To fit the time limit, G is explored in steps of 0.12 in place of 0.015, for all five
   seeds alike; these are the values of G at which J_i is tuned.
2. Tuning, reading (a) of O1: J_i tuned by the published algorithm of Deco et al. (2014), on the mean input current in
   windows of 10 s, with G in steps of 0.06.</cell id="a6f3f9f3">
<cell id="ee975a11">import time
import zlib
from concurrent.futures import ThreadPoolExecutor

import numpy as np
import pandas as pd

import judge
import tvbtumor as tvb
[... 68 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/aerts-2018/README.md entries/aerts-2018/entry.yaml; cat transcripts/aerts-2018/author-report.md; ls -R executed 2>/dev/null | head -30; ls attempts/aerts* questions/aerts*; wc attempts/aerts* claims/aerts*
```

```
# Aerts et al. (2018) from OpenNeuro ds001226

Tests the findings of [Aerts et al. (2018)](https://doi.org/10.1523/eneuro.0083-18.2018) on
[OPENNEURO:ds001226](https://openneuro.org/datasets/ds001226/versions/5.0.1), version 5.0.1, which holds the
scans, connectivity matrices, tumor masks and test scores of 25 brain tumor patients and 11 controls. The
matrices are the authors' own; the simulations and all statistics are done anew.

| Claim | Outcome |
|---|---|
| The patients and controls are those of the paper | Reproduced |
| Mean fit of simulated to measured connectivity, r = 0.33 | Reproduced |
| The fit follows the agreement of structural and functional connectivity | Reproduced |
| The fit does not differ between groups | Reproduced |
| The fit does not depend on tumor size | Reproduced |
| Individual optimization improves the fit | Reproduced |
| Individual parameters beat average ones by 0.06 to 0.07 | Not reproduced, on an assumption |
| An average matrix with optimized coupling fits as well | Reproduced |
| Local inhibition J in tumor regions varies more in patients | Reproduced, on an assumption |
| J in tumor regions is higher in patients, as a trend | Not reproduced, on an assumption |
| J outside the tumor does not differ between groups | Reproduced |
[... 167 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/aerts-2018-01.yaml
```

```
<persisted-output>
Output too large (47.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0b46e27d-fb75-42d4-877d-1511f079c63e/tool-results/byiqdyl70.txt

Preview (first 2KB):
schema_version: 3
id: aerts-2018-01
datasets:
- archive: openneuro
  id: ds001226
  version: 5.0.1
  doi: 10.18112/openneuro.ds001226.v5.0.1
  relation: primary
paper: doi:10.1523/eneuro.0083-18.2018
date: 2026-12-30
entry: aerts-2018
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 29 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0b46e27d-fb75-42d4-877d-1511f079c63e/tool-results/byiqdyl70.txt"
}
```

```
1	schema_version: 3
2	id: aerts-2018-01
3	datasets:
4	- archive: openneuro
5	  id: ds001226
6	  version: 5.0.1
7	  doi: 10.18112/openneuro.ds001226.v5.0.1
8	  relation: primary
9	paper: doi:10.1523/eneuro.0083-18.2018
10	date: 2026-12-30
11	entry: aerts-2018
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 707 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/show.py <<'E'
import json,sys
nb=json.load(open(sys.argv[1]))
lo,hi=(int(sys.argv[2]),int(sys.argv[3])) if len(sys.argv)>3 else (0,999)
for i,c in enumerate(nb['cells']):
    if not lo<=i<hi: continue
    print(f"\n=== {i} {c['cell_type']} id={c.get('id')} {c['metadata'].get('tags','')}")
    print(''.join(c['source']))
    for o in c.get('outputs',[]):
        t=o.get('text') or o.get('data',{}).get('text/plain') or o.get('traceback') or ''
        print('--- out'); print(''.join(t))
E
python3 $TMPDIR/show.py executed/aerts-2018/reproduce_aerts_2018.ipynb 0 36 > $TMPDIR/a.txt; python3 $TMPDIR/show.py executed/aerts-2018/reproduce_aerts_2018.ipynb 36 999 > $TMPDIR/b.txt; python3 $TMPDIR/show.py executed/aerts-2018/seeds_and_tuning.ipynb > $TMPDIR/c.txt; wc $TMPDIR/*.txt; cat executed/aerts-2018/result.json | head -40; date -u
```

```
928   6210  75543 /tmp/claude-1001/a.txt
   838   7429  62548 /tmp/claude-1001/b.txt
   399   2970  28748 /tmp/claude-1001/c.txt
  2165  16609 166839 total
{
 "entry": "aerts-2018",
 "python": "3.13",
 "results": [
  {
   "notebook": "reproduce_aerts_2018.ipynb",
   "ok": true,
   "seconds": 1852,
   "error": null
  },
  {
   "notebook": "seeds_and_tuning.ipynb",
   "ok": true,
   "seconds": 2828,
   "error": null
  }
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 29000 $TMPDIR/a.txt
```

```
=== 0 markdown id=91f01097 
# Reproducing Aerts et al. (2018) from OPENNEURO:ds001226

Paper: Aerts H, Schirner M, Jeurissen B, Van Roost D, Achten E, Ritter P, Marinazzo D (2018). Modeling Brain
Dynamics in Brain Tumor Patients Using the Virtual Brain. *eNeuro* 5(3).
[doi:10.1523/eneuro.0083-18.2018](https://doi.org/10.1523/eneuro.0083-18.2018). The claims file was written from
the full text in PubMed Central (PMC6001263) and the paper's code.

Dataset: [OPENNEURO:ds001226](https://openneuro.org/datasets/ds001226/versions/5.0.1), snapshot 5.0.1, DOI
10.18112/openneuro.ds001226.v5.0.1. The paper names the dataset (BTC_preop) and no version. The newest snapshot is
pinned: by its CHANGES file the tumor masks came with 2.0.0 and the connectivity matrices with 3.0.0, and the
snapshots of the paper's time have neither. All files are read into memory from the addresses the snapshot gives.
The checksum of each file read is printed below.

What is used from it: The deposited structural connectivity, region time series, region sizes and tumor masks,
the participants table, and the raw functional and diffusion scans for two covariates. The preprocessing that made
the matrices is not repeated (claims file, "Method blocks").

Outside inputs: The Desikan-Killiany atlas in MNI space, which the Methods use to find the tumor regions of
meningioma patients: the FreeSurfer labels of the MNI152NLin2009cAsym template from TemplateFlow, pinned by
[... 344 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29001 $TMPDIR/a.txt | head -c 29000
```

```
984f8bd4516599b82c141071ab participants.tsv
18fa8e5e638cda8abde8e6d0b08d95fab40166c4 sub-CON01/ses-preop/dwi/sub-CON01_ses-preop_acq-AP_dwi.bval
c78648d7235e9410ae73b62b3eeb31f7 sub-CON01/ses-preop/dwi/sub-CON01_ses-preop_acq-AP_dwi.nii.gz
b640c7f62709e4bdd2577b175d220d61 sub-CON01/ses-preop/func/sub-CON01_ses-preop_task-rest_bold.nii.gz
18fa8e5e638cda8abde8e6d0b08d95fab40166c4 sub-CON02/ses-preop/dwi/sub-CON02_ses-preop_acq-AP_dwi.bval
f5de8d46ec2eda2e5ebe1f47e4172b2c sub-CON02/ses-preop/dwi/sub-CON02_ses-preop_acq-AP_dwi.nii.gz
cdcbba4c4b838df2045262282d770dfa sub-CON02/ses-preop/func/sub-CON02_ses-preop_task-rest_bold.nii.gz
18fa8e5e638cda8abde8e6d0b08d95fab40166c4 sub-CON03/ses-preop/dwi/sub-CON03_ses-preop_acq-AP_dwi.bval
f80c0cb0a93d37773301101bbd4baada sub-CON03/ses-preop/dwi/sub-CON03_ses-preop_acq-AP_dwi.nii.gz
e076fec7438bb3140bb53b4507b97955 sub-CON03/ses-preop/func/sub-CON03_ses-preop_task-rest_bold.nii.gz
18fa8e5e638cda8abde8e6d0b08d95fab40166c4 sub-CON04/ses-preop/dwi/sub-CON04_ses-preop_acq-AP_dwi.bval
fd777ffcfce4debbf009d9ed37531878 sub-CON04/ses-preop/dwi/sub-CON04_ses-preop_acq-AP_dwi.nii.gz
0cec152748282d3d59e4d8cbed8b273e sub-CON04/ses-preop/func/sub-CON04_ses-preop_task-rest_bold.nii.gz
18fa8e5e638cda8abde8e6d0b08d95fab40166c4 sub-CON05/ses-preop/dwi/sub-CON05_ses-preop_acq-AP_dwi.bval
9945fac7cb47920656bb4569023b0a0e sub-CON05/ses-preop/dwi/sub-CON05_ses-preop_acq-AP_dwi.nii.gz
85d63a389da6a2bb9551856cf8c9f24b sub-CON05/ses-preop/func/sub-CON05_ses-preop_task-rest_bold.nii.gz
18fa8e5e638cda8abde8e6d0b08d95fab40166c4 sub-CON06/ses-preop/dwi/sub-CON06_ses-preop_acq-AP_dwi.bval
076a35a9d879410ad8c6920b3b13806d sub-CON06/ses-preop/dwi/sub-CON06_ses-preop_acq-AP_dwi.nii.gz
9f4928dc7ba6fb355abab216d0775809 sub-CON06/ses-preop/func/sub-CON06_ses-preop_task-rest_bold.nii.gz
18fa8e5e638cda8abde8e6d0b08d95fab40166c4 sub-CON07/ses-preop/dwi/sub-CON07_ses-preop_acq-AP_dwi.bval
[... 318 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +58001 $TMPDIR/a.txt
```

```
temporal, rh_parsopercularis, rh_parsorbitalis, rh_parstriangularis, rh_postcentral, rh_precentral, rh_rostralanteriorcingulate, rh_superiortemporal, rh_supramarginal, rh_temporalpole, rh_transversetemporal, rh_insula
PAT17 MEN 0.58 cm3, 1 regions: rh_lateralorbitofrontal
PAT19 MEN 2.64 cm3, 4 regions: rh_lateralorbitofrontal, rh_medialorbitofrontal, rh_rostralmiddlefrontal, rh_frontalpole
PAT20 GLI 15.24 cm3, 4 regions: rh_inferiorparietal, rh_middletemporal, rh_superiorparietal, rh_supramarginal
PAT22 GLI 15.16 cm3, 6 regions: lh_paracentral, lh_superiorfrontal, rh_paracentral, rh_postcentral, rh_precentral, rh_superiorfrontal
PAT23 MEN 89.56 cm3, 16 regions: lh_caudalanteriorcingulate, lh_lateralorbitofrontal, lh_medialorbitofrontal, lh_parstriangularis, lh_rostralanteriorcingulate, lh_rostralmiddlefrontal, lh_superiorfrontal, lh_insula, rh_caudalanteriorcingulate, rh_lateralorbitofrontal, rh_medialorbitofrontal, rh_parstriangularis, rh_rostralanteriorcingulate, rh_rostralmiddlefrontal, rh_superiorfrontal, rh_insula
PAT24 MEN 5.91 cm3, 2 regions: lh_caudalmiddlefrontal, lh_superiorfrontal
PAT25 GLI 18.56 cm3, 9 regions: rh_entorhinal, rh_fusiform, rh_inferiortemporal, rh_lateralorbitofrontal, rh_middletemporal, rh_parahippocampal, rh_superiortemporal, rh_temporalpole, rh_insula
PAT26 GLI 59.21 cm3, 11 regions: rh_bankssts, rh_inferiorparietal, rh_inferiortemporal, rh_middletemporal, rh_parsopercularis, rh_postcentral, rh_precentral, rh_superiortemporal, rh_supramarginal, rh_transversetemporal, rh_insula
PAT27 GLI 13.24 cm3, 4 regions: lh_lateralorbitofrontal, lh_parsorbitalis, lh_parstriangularis, lh_rostralmiddlefrontal
PAT28 GLI 11.49 cm3, 6 regions: lh_caudalmiddlefrontal, lh_paracentral, lh_precentral, lh_superiorfrontal, rh_paracentral, rh_superiorfrontal
PAT29 GLI 36.2 cm3, 5 regions: lh_medialorbitofrontal, lh_rostralanteriorcingulate, lh_rostralmiddlefrontal, lh_superiorfrontal, rh_superiorfrontal
PAT31 GLI 4.24 cm3, 1 regions: lh_superiorfrontal


=== 21
[... 211 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 29000 $TMPDIR/b.txt
```

```
=== 36 code id=74dd0fdc ['claim:fig4b-efficiency-modularity-no-difference']
show("fig4b-efficiency-modularity-no-difference")
--- out
fig4b-efficiency-modularity-no-difference
                                      F_Eglob  p_Eglob    F_Q    p_Q     outcome
reading                                                                         
motion relative; DWI factor b0          0.481    0.622  1.176  0.321  reproduced
motion relative; DWI factor b2800       0.335    0.718  1.241  0.302  reproduced
motion relative; DWI factor left out    0.470    0.629  1.184  0.319  reproduced
motion absolute; DWI factor b0          0.528    0.595  1.468  0.245  reproduced
motion absolute; DWI factor b2800       0.370    0.694  1.442  0.251  reproduced
motion absolute; DWI factor left out    0.519    0.600  1.471  0.244  reproduced
readings: 6 x reproduced | adopted: motion relative; DWI factor b0 -> reproduced


=== 37 markdown id=48cc1449 
**Result: reproduced.** Global efficiency (F = 0.48, p = 0.62) and modularity (F = 1.18, p = 0.32) do not differ between groups. All six readings and all five seeds agree.

=== 38 code id=9c5adb81 ['claim:modular-decomposition-stable']
show("modular-decomposition-stable")
[... 415 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29001 $TMPDIR/b.txt | head -c 29500
```

```
p = 0.20).

=== 72 code id=93005541 ['claim:fig3c-corrected-j-tumor-more-variable']
show("fig3c-corrected-j-tumor-more-variable")
--- out
fig3c-corrected-j-tumor-more-variable
                                            sd CON  sd MEN  sd GLI  levene  p_levene  levene_mean  p_levene_mean     outcome
reading                                                                                                                     
rate; size voxels                            0.032   0.894   0.807   5.146     0.011        8.857      8.336e-04  reproduced
rate; size voxels, variant: with intercept   0.043   0.457   0.348   7.032     0.003        7.471      2.108e-03     variant
rate; size area                              0.032   0.703   0.735   4.902     0.014        7.562      1.980e-03  reproduced
rate; size area, variant: with intercept     0.039   0.353   0.278   7.186     0.003        9.337      6.115e-04     variant
readings: 2 x reproduced | adopted: rate; size voxels -> reproduced


=== 73 markdown id=65e87825 
**Result: reproduced.** The corrected values vary more in patients (SD 0.90 and 0.81, controls 0.03; Levene p = 0.011). Both readings of region size and all twelve definitions of a tumor region agree.

=== 74 code id=5be1b16e ['claim:fig3d-corrected-j-nontumor-higher']
show("fig3d-corrected-j-nontumor-higher")
[... 319 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +58501 $TMPDIR/b.txt; sed -n 60,399p $TMPDIR/c.txt | head -c 24000
```

```
reproduced                               2 x reproduced
                no-working-memory-association     reproduced                               2 x reproduced
               fig2-optimization-improves-fit     reproduced                               9 x reproduced
     fig2-individual-beats-average-parameters not_reproduced 6 x not_reproduced, 3 x partially_reproduced
                      fig2-average-sc-as-good     reproduced                               9 x reproduced
                      tr-simulated-fc-similar     reproduced                               2 x reproduced
outcome
reproduced        27
not_reproduced     3
total 30.7 min


=== 103 markdown id=e0acfc4b 
## Summary

| Claim | Outcome |
|---|---|
| link-participants | Reproduced |
| region-strength-size-correlation | Reproduced |
| tumor-regions-larger | Reproduced |
[... 369 more lines not kept]
```

**Agent**

The verifier disagrees on one outcome (`fig5-g-global-efficiency`) and asks for several checks around the ceiling on G. I'm reading the claims file's rules on tuning before I design those runs.

**Agent calls Bash**

```bash
sed -n 1,235p claims/aerts-2018.yaml
```

```
# Claims for "Modeling Brain Dynamics in Brain Tumor Patients Using the Virtual Brain" (eNeuro,
# 2018), doi:10.1523/eneuro.0083-18.2018 (aerts-2018), whose data are in OPENNEURO:ds001226.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-30,
# protocol as stated in docs/protocol.md (Reader).
#
# Text read. The full text from PubMed Central (PMC6001263, JATS flattened, in
# paper/10.1523-eneuro.0083-18.2018.txt): main text, Methods, Table 1, all figure legends and the
# published review synthesis. No PDF was supplied, so no figure was seen. Two extended data items
# were not supplied. Table 1-1 (a TIF) shows the percentage of voxels of each tumor node that the
# tumor affected; no result is computed from it, as the Methods define tumor nodes in words.
# Extended Data 1 (a ZIP) is the code, which was read from the repositories the paper names.
#
# Code read (called "the code" below).
# - github.com/haerts/The-Virtual-Brain-Tumor-Patient, commit
#   0e720abef9d5f6e8d6b9e6e4d5bcfed0d1e623c7. TVBii_run.sh (simulation settings), PSE.m (model fit,
#   optimal G, median J, region size correction, the four variants of Figure 2), GTA_SC.m (graph
#   metrics), descriptives.R (group tests, covariates), regression_models.R (Figures 5 and 6),
#   SanChecks_ModelFit.R (Figure 2), SanChecks_Ji.R (group tests of J corrected for in-strength or for
#   size; its comment gives the r of 0.80 without saying over what). It holds no data, but comments in the scripts print a few
#   results (the Tukey table of Figure 2, some Kolmogorov-Smirnov tests, r values for Figure 6).
[... 215 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "id: fig5-g-global\|id: fig3e\|id: model-fit-mean\|id: model-fit-tracks\|id: fig2-indiv" claims/aerts-2018.yaml; awk '/id: model-fit-mean/,/id: model-fit-no-group/' claims/aerts-2018.yaml; awk '/id: fig2-individual/,/id: fig3a-j-tumor-more/' claims/aerts-2018.yaml; awk '/id: fig3e/,/id: fig4a/' claims/aerts-2018.yaml;  awk '/id: fig5-g/,/id: j-tumor-not/' claims/aerts-2018.yaml
```

```
165:- id: model-fit-mean
178:- id: model-fit-tracks-sc-fc
250:- id: fig2-individual-beats-average-parameters
430:- id: fig3e-g-no-difference
519:- id: fig5-g-global-efficiency
- id: model-fit-mean
  statement: After tuning, the link-wise correlation between simulated and empirical functional
    connectivity averages 0.33 across subjects (SD 0.09).
  source: Results, Model fit of personalized virtual brain models, paragraph 1
  quote: After tuning the model parameters, the link-wise Pearson correlation between the upper
    triangular part of the simulated and empirical functional connectivity matrices was on average
    0.33 across subjects (SD = 0.09)
  expected:
    quantity: mean over 36 subjects of the highest Pearson r between simulated and empirical FC
    value: 0.33
    tolerance: 0.09
  criterion: The tolerance is the paper's SD. Methods M1 to M3, simulator O1. Reproduced when the
    mean over the 36 subjects is within tolerance. The SD is reported.
- id: model-fit-tracks-sc-fc
  statement: Subjects whose simulated connectivity fits better also have a higher correlation between
[... 138 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,60p tools/entry.py; ls schema* tools | head -60; grep -rln "^verifications:" attempts | head -3; python3 - <<'E'
import json,glob
for f in glob.glob('schema*/*attempt*')+glob.glob('schemas/*attempt*'):
    d=json.load(open(f)); 
    print(f); print(json.dumps(d.get('properties',{}).get('verifications'),indent=1)[:6000])
E
```

```
"""Lock, check and run one entry. This is the whole local workflow for a deposit.

    python tools/entry.py lock  entries/<name>   # pin the environment
    python tools/entry.py check entries/<name>   # validate metadata and conventions
    python tools/entry.py check entries/*/       # the same for every entry, in one process
    python tools/entry.py run   entries/<name>   # execute every notebook from a clean environment
    python tools/entry.py all   entries/<name>   # check, then run
    python tools/entry.py handover entries/<name> # the verifier's package, from the executed copies

`lock` compiles the entry's requirements.in (direct dependencies only) into
requirements.lock.txt with every version pinned.

`check` validates entry.yaml, and the claims and attempt files that mention
the entry, against the schemas, and applies the conventions that keep a result
tied to the data:

- every notebook in the directory is listed in entry.yaml, and exists;
- notebooks are committed without outputs;
- the lock file is present and newer requirements are not left unlocked;
- each notebook, or a helper it imports, names the dataset the entry uses (its identifier and version);
[... 323 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "hash\|stamp\|markdown" tools/entry.py | head -80; lscpu | grep -i "model name\|flags" | cut -c1-900; which uv; ls $TMPDIR
```

```
30:A run that passes leaves a stamp beside the executed copies (.clean-run.json):
31:a hash of everything the run read (`hash` prints it) and of each executed
37:markdown cell that begins "**Result:" and everything from the "## Summary"
68:STAMP = ".clean-run.json"                 # beside the executed copies: what they were made from (entry_hash)
536:    """Pin every package, with its hashes, for the entry's Python version, which entry.yaml then records."""
538:    r = subprocess.run(["uv", "pip", "compile", "--quiet", "--generate-hashes", "--python-version", version,
542:        print(f"wrote {entry_dir.name}/requirements.lock.txt (Python {version}, with hashes)")
596:def file_hash(path: Path) -> str:
597:    import hashlib
598:    return hashlib.sha256(path.read_bytes()).hexdigest()
601:def entry_hash(entry_dir: Path) -> str:
602:    """A hash of everything a run of the entry's notebooks reads from the repository: every file of the entry (its
604:    adds, and RUN_VERSION. Two runs from the same hash execute the same code on the same data versions."""
605:    import hashlib
606:    h = hashlib.sha256(f"run {RUN_VERSION}; harness {' '.join(HARNESS)}; python {python_of(entry_dir)}\n".encode())
611:        h.update(f"{rel.as_posix()}\0{file_hash(path)}\n".encode())
616:    """The stamp of executed copies that a run now would only make again: made from this hash, each copy still as
619:        stamp = json.loads((output_dir / STAMP).read_text())
621:        if stamp["hash"] != entry_hash(entry_dir) or time.time() - stamp["finished"] > REUSE_DAYS * 86400:
623:        if [n["path"] for n in entry["notebooks"]] != [r["notebook"] for r in stamp["results"]]:
[... 27 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '/^verifications:/,$p' attempts/fiorilli-2024-01.yaml | head -90; cat questions/yuan-2025.yaml | head -30
```

```
verifications:
- date: '2026-12-16'
  kind: agent
  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
  reviewed: Round 1. The executed notebook with the conclusion cells and the summary removed, the helper module
    vita.py and the claims file, with the paper's full text. The verifier fetched the archive's file list and small
    documentation files (data descriptor, code/Io.py, load_data.ipynb, sessions_df.csv) and ran the helper functions
    on synthetic inputs. Its report is transcripts/fiorilli-2024/verifier-1-report.md.
  results:
  - claim: unit-counts
    agrees: true
    outcome: not_reproduced
    reason: The archive holds 25 sessions (sessions_df.csv, 25 pickles); the claim needs 27 with tolerance 0. Single
      units under area labels A are 88/129/302/124, with only S1BF in tolerance. Under labels B they are 88/243/188/124,
      with HPC and V2L out (cell 12).
    response: 'No change to the outcome. Problem 3 is answered in the data check: a new cell (finding-tetrode-areas)
      compares the tetrodes with units per rat and area with the data descriptor''s Table 1, and they disagree (finding
      8, added); the sanity cell now lists every unit annotation key (location_notes is not among them) and the
      block''s unit_criteria; rat-16''s 48 left-out units are listed by label and tetrode (24 have hippocampal labels,
      CA1 Ventral 18 and HC_DV 6). The notes say this.'
[... 97 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cat entries/aerts-2018/requirements.in; cd $TMPDIR && uv venv -q --python 3.13 venv && uv pip install -q --python venv/bin/python -r $OLDPWD/entries/aerts-2018/requirements.lock.txt 2>&1 | tail -3
mkdir -p dev && cat > dev/load.py <<'E'
import sys, zlib, pickle, time, os
sys.path.insert(0,'entries/aerts-2018')
import numpy as np, pandas as pd
import judge, tvbtumor as tvb
from concurrent.futures import ThreadPoolExecutor
seed_of = lambda claim: zlib.crc32(f"aerts-2018/{claim}".encode())
P=os.path.join(os.path.dirname(__file__),'data.pkl')
def data():
    if os.path.exists(P): return pickle.load(open(P,'rb'))
    files=tvb.list_files(); people=tvb.participants(files); con=tvb.connectomes(files,people.index)
    masks=tvb.load_masks(files,tvb.mask_files(files)); atlas=tvb.load_atlas(); tumor=tvb.tumor_regions(people,con,masks,atlas)
    move=pd.Series(dict(zip(people.index,ThreadPoolExecutor(3).map(lambda s:tvb.motion(files,s)["relative"],people.index))))
    b0=pd.Series(dict(zip(people.index,ThreadPoolExecutor(8).map(lambda s:tvb.dwi_white_matter_signal(files,s)["b0"],people.index))))
    graph=tvb.graph_metrics(con,people,seed_of("modular-decomposition-stable"))
    metrics={"motion relative; DWI factor b0": tvb.corrected_metrics(people,graph,move,b0.mean()/b0)}
    d=judge.Data(people,con,tumor,tvb.corrected_scores(people),metrics)
    d.masks,d.atlas,d.files=masks,atlas,files
    pickle.dump(d,open(P,'wb')); return d
E
cat > dev/t1.py <<'E'
from load import *
d=data(); seed=seed_of("model-fit-mean"); noise=tvb.noise_table(seed)
import numba; print(numba.config.CPU_NAME, numba.config.CPU_FEATURES)
tvb.simulate(np.eye(68,dtype='f4'),1.0,np.ones(68,'f4'),noise,1,100,10,50)
def one(s):
    t=time.time(); J=tvb.tune(d.con[s]["SC"],noise,seed,"rate")[0]; t1=time.time()-t
    fc,r=tvb.sweep(d.con[s]["SC"],J,noise,seed,d.people["TR"][s]); f=tvb.corr_rows(fc.astype(float),d.con[s]["fcz"]); k=1+f[1:].argmax()
    return s,tvb.GS[k],round(f[k],4),round(float(np.median(J[k])),4),round(t1),round(time.time()-t-t1)
for r in ThreadPoolExecutor(4).map(one,["CON04","CON07","CON09","PAT16"]): print(r)
E
./venv/bin/python dev/t1.py; NUMBA_CPU_NAME=haswell NUMBA_CPU_FEATURES=+avx2,+fma ./venv/bin/python dev/t1.py; date -u
```

```
Thu Dec 31 02:56:44 UTC 2026
matplotlib
nibabel
numba
numpy
pandas
scipy
None None
('CON04', np.float64(2.98), np.float64(0.4277), 1.8077, 18, 78)
('CON07', np.float64(2.65), np.float64(0.2287), 1.8225, 19, 86)
('CON09', np.float64(2.83), np.float64(0.2369), 1.7671, 17, 86)
('PAT16', np.float64(2.89), np.float64(0.3986), 1.7791, 19, 85)
haswell +avx2,+fma
('CON04', np.float64(2.98), np.float64(0.4277), 1.8077, 20, 86)
('CON07', np.float64(2.65), np.float64(0.2287), 1.8225, 21, 93)
('CON09', np.float64(2.845), np.float64(0.2368), 1.7713, 19, 96)
('PAT16', np.float64(2.89), np.float64(0.3986), 1.7791, 21, 96)
Thu Dec 31 03:01:48 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/t2.py <<'E'
from load import *
import numba as nb, sys
d=data(); seed=seed_of("model-fit-mean"); noise=tvb.noise_table(seed); F4=np.float32
tvb.simulate(np.eye(68,dtype='f4'),1.0,np.ones(68,'f4'),noise,1,100,10,50)
Gs=tvb.GS[::8]
def one(s):
    SC=np.ascontiguousarray(d.con[s]["SC"],dtype=F4); J=np.ones(68,F4); out=[]; t0=time.time()
    for G in Gs:
        hist=[]
        for it in range(400):
            r,c,_=tvb.simulate(SC,G,J,noise,seed+it,10_000,1000,0)
            dd=c-125/310+0.026; off=np.abs(dd)>.005; hist.append(off.sum())
            if not off.any(): break
            J=np.where(off,np.maximum(J+np.where(dd>0,F4(.02),F4(-.02)),0),J).astype(F4)
        out.append((round(float(G),2),it+1,int(hist[-1]),int(np.min(hist)),int(np.median(hist[-100:])),round(r.mean(),2),round(r.max(),1)))
        if time.time()-t0>60: break
    return s,out
for s,o in ThreadPoolExecutor(4).map(one,["CON01","PAT05","CON08","PAT29"]):
    print(s,"G,windows,off last,off min,off median last100,mean rate,max rate"); print("\n".join(map(str,o[8:])))
E
cd $TMPDIR && time ./venv/bin/python dev/t2.py; date -u
```

```
CON01 G,windows,off last,off min,off median last100,mean rate,max rate
(0.97, 10, 0, 0, 7, np.float64(3.61), np.float64(4.2))
(1.09, 27, 0, 0, 4, np.float64(3.58), np.float64(4.2))
(1.21, 18, 0, 0, 4, np.float64(3.64), np.float64(4.5))
(1.33, 12, 0, 0, 6, np.float64(3.68), np.float64(4.7))
(1.45, 12, 0, 0, 7, np.float64(3.68), np.float64(4.9))
(1.57, 12, 0, 0, 6, np.float64(3.68), np.float64(5.0))
(1.69, 33, 0, 0, 9, np.float64(3.76), np.float64(5.0))
(1.81, 33, 0, 0, 13, np.float64(3.79), np.float64(5.3))
(1.93, 33, 0, 0, 16, np.float64(3.85), np.float64(5.7))
(2.05, 70, 0, 0, 17, np.float64(3.93), np.float64(5.7))
(2.17, 45, 0, 0, 25, np.float64(4.01), np.float64(6.7))
(2.29, 148, 0, 0, 27, np.float64(3.99), np.float64(6.6))
(2.41, 167, 0, 0, 33, np.float64(4.01), np.float64(6.8))
(2.53, 400, 39, 1, 45, np.float64(3.53), np.float64(4.9))
(2.65, 161, 0, 0, 51, np.float64(3.99), np.float64(7.1))
(2.77, 400, 47, 2, 53, np.float64(3.46), np.float64(5.0))
(2.89, 400, 56, 5, 55, np.float64(3.34), np.float64(5.0))
PAT05 G,windows,off last,off min,off median last100,mean rate,max rate
(0.97, 10, 0, 0, 8, np.float64(3.6), np.float64(4.2))
[... 58 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/t3.py <<'E'
from load import *
import numba as nb
d=data(); seed=seed_of("model-fit-mean"); noise=tvb.noise_table(seed); F4=np.float32
@nb.njit(nogil=True)
def deco(SC,G,J,noise,seed,window,limit):
    H=np.zeros(limit)
    for it in range(limit):
        r,c,_=tvb.simulate(SC,G,J,noise,seed+it,window,1000,0); off=0
        for j in range(68):
            e=c[j]-125/310+0.026
            if abs(e)>.005:
                off+=1; J[j]=max(J[j]+(F4(.02) if e>0 else F4(-.02)),F4(0))
        H[it]=off
        if off==0: break
    return J,it+1,H,r
deco(np.eye(68,dtype='f4'),1.0,np.ones(68,F4),noise,1,2000,1)
def one(a):
    s,G=a; SC=np.ascontiguousarray(d.con[s]["SC"],dtype=F4); t=time.time()
    J,n,H,r=deco(SC,G,(1+.75*G*SC.sum(0)).astype(F4),noise,seed,10_000,4000)
    return s,G,n,int(H[n-1]),int(H[:n].min()),round(r.mean(),2),round(r.max(),2),round(time.time()-t)
jobs=[(s,G) for G in (2.41,2.89) for s in ("CON08","PAT05","PAT29","CON03")]
for r in ThreadPoolExecutor(4).map(one,jobs): print(r)
E
cd $TMPDIR && time ./venv/bin/python dev/t3.py; date -u
```

```
('CON08', 2.41, 3836, 0, 0, np.float64(4.63), np.float64(8.77), 31)
('PAT05', 2.41, 42, 0, 0, np.float64(4.16), np.float64(6.78), 0)
('PAT29', 2.41, 918, 0, 0, np.float64(4.27), np.float64(8.09), 7)
('CON03', 2.41, 918, 0, 0, np.float64(4.09), np.float64(6.97), 7)
('CON08', 2.89, 4000, 66, 1, np.float64(12.22), np.float64(28.78), 31)
('PAT05', 2.89, 2677, 0, 0, np.float64(4.93), np.float64(10.67), 22)
('PAT29', 2.89, 669, 0, 0, np.float64(5.06), np.float64(10.73), 5)
('CON03', 2.89, 3059, 0, 0, np.float64(4.67), np.float64(9.65), 22)

real	0m38.880s
user	2m9.499s
sys	0m0.770s
Thu Dec 31 03:03:18 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd entries/aerts-2018 && python3 - <<'E'
p='tvbtumor.py'; s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
r('def tune(SC, noise, seed, rule="current", Gs=GS):','def tune(SC, noise, seed, rule="current", Gs=GS, nsub=1, limit=10_000):')
r('''increased until the population has this average firing rate", Methods). ASSUMPTION: the 10,000 in
      TVBii_run.sh is read as these 10 s windows, and at most 60 windows are run per G; the notebook reports
      where that did not converge.''','''increased until the population has this average firing rate", Methods). ASSUMPTION: the windows are the 10 s
      of Deco et al. At most `limit` windows are run per G; the default is the 10,000 iterations of
      TVBii_run.sh (M2). At high G hundreds to thousands are needed, since every region has to be within the
      margin in the same window. Returns the windows used and the regions still off target at each G.''')
r('''    rule="rate", O1 (b): the target''','''      Always in steps of 1 ms.
    rule="rate", O1 (b): the target''')
r('''within 0.12 Hz, the best round kept; above G = 1.8, two more rounds as long as the simulations themselves."""''','''within 0.12 Hz, the best round kept; above G = 1.8, two more rounds as long as the simulations themselves.
      When Gs goes beyond the paper's range, J is tuned at each of its values. nsub: Euler steps per ms."""''')
r('return _deco(SC, Gs, noise, seed, 10_000, 60)','return _deco(SC, Gs, noise, seed, 10_000, limit)')
r('grid = np.unique(np.r_[GS[::8], GS[-1]])','grid = np.asarray(Gs) if Gs[-1] > GS[-1] else np.unique(np.r_[GS[::8], GS[-1]])')
r('noise, seed, T_ms, BURN, 0)[0] - 3.0631','noise, seed, T_ms, BURN, 0, nsub)[0] - 3.0631')
r('def sweep(SC, J, noise, seed, TR, Gs=GS, T_ms=None):','def sweep(SC, J, noise, seed, TR, Gs=GS, T_ms=None, nsub=1):')
r('seed, T_ms or DURATION[TR], BURN, TR)\n','seed, T_ms or DURATION[TR], BURN, TR, nsub)\n')
r('def run_model(con, people, seed, rule="rate", step=1, extras=True, pool=4):','def run_model(con, people, seed, rule="rate", step=1, extras=True, pool=4, Gs=None):')
r('''Figure 2 (O4 to O6) and the comparison of repetition times. The seed gives the noise table and the draws."""
    noise, Gs = noise_table(seed), GS[::step]''','''Figure 2 (O4 to O6) and the comparison of repetition times. The seed gives the noise table and the draws.
    Gs: other values of G than every step-th of the paper's."""
    noise, Gs = noise_table(seed), GS[::step] if Gs is None else Gs''')
open(p,'w').write(s)
E
cat > $TMPDIR/dev/t4.py <<'E'
from load import *
import sys
d=data(); seed=seed_of("model-fit-mean"); noise=tvb.noise_table(seed)
tvb.simulate(np.eye(68,dtype='f4'),1.0,np.ones(68,'f4'),noise,1,100,10,50)
Gx=np.round(0.01+0.12*np.arange(51),3)
def one(s):
    t=time.time(); J,off,_=tvb.tune(d.con[s]["SC"],noise,seed,"rate",Gx); a=time.time()-t
    fc,r=tvb.sweep(d.con[s]["SC"],J,noise,seed,d.people["TR"][s],Gx); f=tvb.corr_rows(fc.astype(float),d.con[s]["fcz"])
    return s,a,time.time()-t-a,f,r
def fine(s):
    t=time.time(); G=tvb.GS[:9:8]; J,off,_=tvb.tune(d.con[s]["SC"],noise,seed,"rate",G,nsub=10); return time.time()-t
for s,a,b,f,r in ThreadPoolExecutor(4).map(one,["CON01","PAT05","CON08","PAT29"]):
    print(s,round(a),round(b),"best G",Gx[1+f[1:].argmax()]); print(pd.DataFrame(dict(G=Gx,fit=f,mean=r.mean(1),lo=r.min(1),hi=r.max(1)))[20::3].round(3).to_string(index=False))
E
cd $TMPDIR && time ./venv/bin/python dev/t4.py; date -u
```

```
CON01 65 19 best G 3.49
   G   fit  mean    lo    hi
2.41 0.293 3.055 3.021 3.084
2.77 0.315 3.053 3.017 3.086
3.13 0.358 3.024 2.929 3.087
3.49 0.360 2.843 2.507 3.080
3.85 0.306 2.640 2.167 3.016
4.21 0.302 2.583 2.030 3.029
4.57 0.291 2.502 1.920 3.011
4.93 0.285 2.456 1.857 3.016
5.29 0.291 2.431 1.835 3.020
5.65 0.277 2.373 1.799 3.001
6.01 0.284 2.369 1.832 2.995
PAT05 65 20 best G 5.77
   G   fit  mean    lo    hi
2.41 0.163 3.058 3.023 3.091
2.77 0.163 3.057 3.021 3.097
3.13 0.163 3.045 2.956 3.078
3.49 0.173 2.856 2.532 3.070
3.85 0.182 2.753 2.296 3.044
[... 38 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/aerts-2018 && python3 - <<'E'
p='tvbtumor.py'; s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
r('from scipy import ndimage, stats\n','from scipy import ndimage, optimize, stats\n')
r('''def tumor_regions(people, con,''','''def parcellation_error(centres, atlas):
    """Leave-one-out check of the spline of individual_parcellation: each region center predicted from the 67
    others. Distances in mm for the spline and for an affine fit, one per region."""
    c = np.array([atlas["xyz"][atlas["label"] == k].mean(0) for k in range(68)])
    spline, affine = np.empty(68), np.empty(68)
    for k in range(68):
        rest = np.arange(68) != k
        spline[k] = np.linalg.norm(RBFInterpolator(c[rest], centres[rest], kernel="thin_plate_spline", smoothing=300)(c[[k]])[0] - centres[k])
        A = np.linalg.lstsq(np.c_[c[rest], np.ones(67)], centres[rest], rcond=None)[0]
        affine[k] = np.linalg.norm(np.r_[c[k], 1] @ A - centres[k])
    return spline, affine


def tumor_regions(people, con,''')
s+='''

def censored(y, X, top):
    """Maximum likelihood regression for a y that cannot exceed `top` (Tobit): values at `top` count as "top or
    higher". Coefficients, the p of each by likelihood ratio, and the p of all of them together. A check of
    this attempt, not a method of the paper."""
    y, X = np.asarray(y, float), pd.DataFrame(X).astype(float)
    at = y >= top - 1e-9
    Z = (X - X.mean()) / X.std()

    def fit(cols):
        A = np.c_[np.ones(len(y)), Z[cols].values]

        def loss(q):
            m, s = A @ q[:-1], np.exp(q[-1])
            return -(stats.norm.logpdf(y[~at], m[~at], s).sum() + stats.norm.logsf(top, m[at], s).sum())
        q = np.r_[np.linalg.lstsq(A, y, rcond=None)[0], np.log(y.std())]
        for _ in range(3):
            res = optimize.minimize(loss, q, method="Nelder-Mead", options=dict(maxiter=20000, maxfev=20000, xatol=1e-7, fatol=1e-9))
            q = res.x
        return res.fun, q
    cols = list(X)
    full, q = fit(cols)
    out = pd.DataFrame({"b": q[1:-1] / X.std().values, "p": [stats.chi2.sf(2 * (fit([k for k in cols if k != c])[0] - full), 1) for c in cols]}, index=cols)
    out.attrs.update(n_at_top=int(at.sum()), p_all=stats.chi2.sf(2 * (fit([])[0] - full), len(cols)))
    return out
'''
open(p,'w').write(s)
p='judge.py'; s=open(p).read()
r('''    grid.append(("A: one J", "B: J per region", "C: own TR"))
''','''    grid += [("A: one J", "B: J per region", "C: own TR"), ("A: J per region", "B: J per region", "C: own TR")]
''')
r('''# size in voxels (its pooled r with in-strength is the paper's 0.80), motion''','''# size in voxels (the first reading of O2; area is shown beside it everywhere), motion''')
open(p,'w').write(s)
E
cat > $TMPDIR/dev/t5.py <<'E'
from load import *
import scipy.io as sio, io
d=data(); 
fc=sio.loadmat(io.BytesIO(tvb.read(d.files,"derivatives/TVB/sub-CON01/ses-preop/FC.mat"))); print([k for k in fc]); print(fc["ROI_ID_table"][:3], fc["ROI_ID_table"].shape)
g=pd.Series([2.995,2.995,2.0,2.5,2.995,2.7,1.9,2.995,2.4,2.2]*4); x=pd.DataFrame({"a":np.r_[np.arange(40)%10*-1.0+np.random.default_rng(0).normal(size=40)],"b":np.random.default_rng(1).normal(size=40)})
t=time.time(); print(tvb.censored(g,x,2.995), tvb.censored(g,x,2.995).attrs, time.time()-t)
rng=np.random.default_rng(3); X=pd.DataFrame(rng.normal(size=(4000,2)),columns=["u","v"]); y=np.minimum(1+.5*X.u+rng.normal(size=4000)*.7,1.2); print(tvb.censored(y,X,1.2),"truth .5, 0; OLS",tvb.ols(pd.Series(y),X).b.values)
t=time.time(); e={s:tvb.parcellation_error(d.con[s]["centres"],d.atlas) for s in d.people.index[d.people.group=="GLI"]}; print({k:(round(np.median(a),1),round(a.max(),1),round(np.median(b),1)) for k,(a,b) in e.items()},time.time()-t)
E
cd $TMPDIR && ./venv/bin/python dev/t5.py; date -u
```

```
['__header__', '__version__', '__globals__', 'CON01T1_ROIts', 'CON01T1_ROIts_DK68', 'FC_cc_DK68', 'FC_cc', 'FC_mi', 'ROI_ID_table', 'FC_cc_DK68_deconv', 'TR']
[[ 1.00000000e+00  0.00000000e+00  1.30207000e+05  3.86714780e+06
   0.00000000e+00  9.23701900e+02  2.98312700e+03 -4.45923190e+03
   3.46125859e+04  3.90718164e+04]
 [ 2.00000000e+00  2.00000000e+00  8.80400000e+03  2.61478800e+05
   2.00000000e+00  1.09677539e+04  2.95804980e+03  0.00000000e+00
   2.79570176e+04  2.79570176e+04]
 [ 3.00000000e+00  4.00000000e+00  1.25000000e+02  3.71250000e+03
   4.00000000e+00  1.00753379e+04  1.87548560e+03  4.24063090e+03
   1.52233984e+04  1.09827676e+04]] (112, 10)
          b         p
a  0.099059  0.006555
b -0.065296  0.553438 {'n_at_top': 16, 'p_all': np.float64(0.02448551375188154)} 0.35161542892456055
          b         p
u  0.519922  0.000000
v -0.006345  0.597933 truth .5, 0; OLS [0.30850692 0.00159266]
{'PAT05': (np.float64(4.7), np.float64(16.0), np.float64(4.6)), 'PAT07': (np.float64(4.0), np.float64(10.3), np.float64(4.5)), 'PAT16': (np.float64(4.0), np.float64(13.0), np.float64(4.6)), 'PAT20': (np.float64(4.3), np.float64(9.0), np.float64(3.8)), 'PAT22': (np.float64(4.2), np.float64(12.1), np.float64(3.6)), 'PAT25': (np.float64(4.2), np.float64(11.2), np.float64(4.1)), 'PAT26': (np.float64(4.6), np.float64(11.7), np.float64(5.3)), 'PAT27': (np.float64(4.3), np.float64(14.7), np.float64(4.1)), 'PAT28': (np.float64(4.0), np.float64(10.1), np.float64(4.2)), 'PAT29': (np.float64(4.4), np.float64(13.0), np.float64(5.2)), 'PAT31': (np.float64(4.8), np.float64(9.2), np.float64(4.3))} 0.9457254409790039
Thu Dec 31 03:05:48 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd entries/aerts-2018 && python3 - <<'E'
p='tvbtumor.py'; s=open(p).read()
a='''# ---------------------------------------------------------------- graph metrics and corrected scores (M5, M6)'''
assert s.count(a)==1
s=s.replace(a,'''def restrict(run, top):
    """The same run with the optimal G sought only among the values up to `top` (without the extras)."""
    n, best = int((run["Gs"] <= top + 1e-9).sum()), {}
    for s, b in run["best"].items():
        k = 1 + int(np.argmax(b["fits"][1:n]))
        best[s] = dict(b, k=k, G=run["Gs"][k], fit=b["fits"][k], J=run["tuned"][s][0][k])
    keep = {k: v for k, v in run.items() if k not in ("extra", "Gc", "Jc_one")}
    return dict(keep, best=best, Gs=run["Gs"][:n], G=pd.Series({s: b["G"] for s, b in best.items()}),
                fit=pd.Series({s: b["fit"] for s, b in best.items()}), J=np.array([b["J"] for b in best.values()]))


'''+a)
open(p,'w').write(s)

import nbformat as nf, copy
seeds=nf.read('seeds_and_tuning.ipynb',4)
nb=nf.v4.new_notebook(metadata=copy.deepcopy(seeds.metadata))
nb.nbformat_minor=seeds.nbformat_minor
import hashlib
def add(kind,src,tags=()):
    c=(nf.v4.new_markdown_cell if kind=='m' else nf.v4.new_code_cell)(src.strip('\n')); c['id']=hashlib.md5(src.encode()).hexdigest()[:8]
    if tags: c.metadata['tags']=list(tags)
    nb.cells.append(c)
add('m','''
# Aerts et al. (2018): the tuning rule, the range of G and the step size

Second companion of `reproduce_aerts_2018.ipynb`, on the same snapshot of
[OPENNEURO:ds001226](https://openneuro.org/datasets/ds001226/versions/5.0.1), 5.0.1, pinned for the reason given there.
In the main notebook the optimal G of most subjects lies at the upper limit of the paper's range. This notebook asks how
far the claims on simulations depend on that limit and on two choices about the simulator, with the same helper functions, criteria and seed.

1. Range: G explored up to 6, twice the paper's limit.
2. Tuning, reading (a) of O1: J_i tuned by the published algorithm of Deco et al. (2014), on the mean input current in
   windows of 10 s, with up to the 10,000 rounds per G that TVBii_run.sh allows.
3. Step size: 0.1 ms, the step of the authors' C code, against 1 ms, with J_i tuned at each step.

To fit the time limit, G is explored in steps of 0.12 in place of 0.015 throughout; these are the values of G at which J_i is tuned.
''')
src=seeds.cells[1].source
add('c',src,seeds.cells[1].metadata.get('tags',[]))
add('m','## G beyond the paper\'s range')
add('c','''
t0 = time.time()
seed = seed_of("model-fit-mean")
wide = tvb.run_model(con, people, seed, "rate", extras=False, Gs=np.round(0.01 + 0.12 * np.arange(51), 3))
print(f"{len(wide['Gs'])} values of G from {wide['Gs'][0]} to {wide['Gs'][-1]}: {(time.time() - t0) / 60:.1f} min")
R, F = (np.array([wide["best"][s][k] for s in people.index]) for k in ("rates", "fits"))
print(pd.DataFrame({"G": wide["Gs"], "mean rate": R.mean((0, 2)), "lowest": R.min((0, 2)), "highest": R.max((0, 2)), "share within 0.3 Hz": (abs(R - 3.0631) < 0.3).mean((0, 2)), "mean fit": F.mean(0)})[4::4].to_string(index=False))
tops = {"to 2.89 (the paper's range)": 2.9, "to 4.45": 4.5, "to 6.01": 6.1}
ranges = {k: tvb.restrict(wide, v) for k, v in tops.items()}
print(pd.DataFrame({k: r["G"] for k, r in ranges.items()}).assign(group=people.group, corrected_Eglob=data.metrics["motion relative; DWI factor b0"].Eglob).to_string())
for k, r in ranges.items():
    print(f"{k}: at the highest value {int((r['G'] == r['Gs'][-1]).sum())} of 36, mean G {r['G'].mean():.2f}, mean gain in fit over the paper's range {(r['fit'] - ranges[list(tops)[0]]['fit']).mean():.3f}")
''',['range'])
KEY=[c for c in seeds.cells if c.source.startswith('KEY = ')][0].source.split('\nshort = ')[0]
add('c','''
from scipy import stats
'''+KEY+'''
short = {"reproduced": "yes", "partially_reproduced": "part", "not_reproduced": "no"}


def compare(runs):
    """Outcome and key numbers of every claim, one value per run."""
    tables = {k: judge.simulator_claims(r, data, k) for k, r in runs.items()}
    for claim, cols in KEY.items():
        if not all(claim in t for t in tables.values()):
            continue
        got = [judge.adopted(claim, t[claim]) for t in tables.values()]
        print(f"{claim}: {[short[o] for o, _ in got]}{'' if len({o for o, _ in got}) == 1 else '   DIFFERS'}")
        for c in cols:
            print(f"    {c}: " + ", ".join(f"{row[c]:.3g}" for _, row in got))
    return tables


def coupling(r):
    """G against corrected global efficiency, and G by group, by measures that a ceiling affects less."""
    m, top = data.metrics["motion relative; DWI factor b0"], r["Gs"][-1]
    rho, c = stats.spearmanr(r["G"], m.Eglob), tvb.censored(r["G"], m, top)
    groups = pd.DataFrame({g: (people.group == g).astype(float) for g in ("MEN", "GLI")})
    return dict(at_top=c.attrs["n_at_top"], pearson=np.corrcoef(r["G"], m.Eglob)[0, 1], spearman=rho.statistic, p_spearman=rho.pvalue, censored_b=c.b["Eglob"], p_censored=c.p["Eglob"],
                p_group_ANOVA=stats.f_oneway(*tvb.by_group(r["G"], people)).pvalue, p_group_KW=stats.kruskal(*tvb.by_group(r["G"], people)).pvalue, p_group_censored=tvb.censored(r["G"], groups, top).attrs["p_all"])


print("Ranges, in order:", list(ranges))
wide_tables = compare(ranges)
print("\\nG and global efficiency; G and group:"); print(pd.DataFrame({k: coupling(r) for k, r in ranges.items()}).T.to_string())
''',['range'])
add('m','RESULT_RANGE')
add('m','## Tuning by the input current, reading (a) of O1')
add('c','''
t0 = time.time()
deco = tvb.run_model(con, people, seed, "current", step=8)
print(f"{(time.time() - t0) / 60:.1f} min")
R, F, windows, left = (np.array(v) for v in ([deco["best"][s]["rates"] for s in people.index], [deco["best"][s]["fits"] for s in people.index], [deco["windows"][s] for s in people.index], [deco["unconverged"][s] for s in people.index]))
print(pd.DataFrame({"G": deco["Gs"], "median windows": np.median(windows, axis=0), "most windows": windows.max(0), "subjects not converged": (left > 0).sum(0), "mean rate": R.mean((0, 2)), "lowest": R.min((0, 2)), "highest": R.max((0, 2)), "mean fit": F.mean(0)}).to_string(index=False))
k = np.array([deco["best"][s]["k"] for s in people.index])
at, i = R[np.arange(36), k], np.arange(36)
print(pd.DataFrame(dict(G=deco["G"].values, fit=deco["fit"].values, windows=windows[i, k], regions_off_target=left[i, k], mean_rate=at.mean(1), highest_rate=at.max(1), regions_above_4_Hz=(at > 4).sum(1)), index=people.index).to_string())
print("At the subjects' own optimal G: regions off target in all %d; mean rate %.2f Hz, regions %.2f to %.2f Hz; share of regions within 0.3 Hz of 3.06: %.2f" % (left[i, k].sum(), at.mean(), at.min(), at.max(), (abs(at - 3.0631) < 0.3).mean()))
rate = ranges[list(tops)[0]]
print("Optimal G: mean %.2f, range %.2f to %.2f, at the highest value %d; correlation with the G of the rate rule %.2f, of the fit %.2f" % (deco["G"].mean(), deco["G"].min(), deco["G"].max(), (deco["G"] == deco["Gs"][-1]).sum(), np.corrcoef(deco["G"], rate["G"])[0, 1], np.corrcoef(deco["fit"], rate["fit"])[0, 1]))
''',['tuning'])
add('c','''
print("Rules, in order: input current, rate (same values of G)")
compare({"current": deco, "rate": rate})
print("\\nG and global efficiency; G and group:"); print(pd.DataFrame({"current": coupling(deco), "rate": coupling(rate)}).T.to_string())
found = judge.figure2(deco, "current")
for claim in found:
    print("\\n" + claim); print(found[claim].to_string())
print("\\ntr-simulated-fc-similar"); print(judge.tr_claim(deco, "current")["tr-simulated-fc-similar"].to_string())
''',['tuning'])
add('m','RESULT_TUNING')
add('m','''## The step of the simulation

Eight subjects: the four with the lowest optimal G in the paper's range, and the first four, in the order of the table, with the highest. J_i is tuned anew
with each step. A second set of noise draws at 1 ms shows how much the optimum moves without a change of step.''')
add('c','''
t0 = time.time()
low = list(rate["G"].sort_values(kind="stable").index[:4])
some = low + [s for s in people.index if rate["G"][s] == rate["Gs"][-1] and s not in low][:4]
Gs = rate["Gs"]


def explore(job):
    s, nsub, extra = job
    noise = tvb.noise_table(seed + extra)
    J = tvb.tune(con[s]["SC"], noise, seed + extra, "rate", Gs, nsub=nsub)[0]
    fc, rates = tvb.sweep(con[s]["SC"], J, noise, seed + extra, people["TR"][s], Gs, nsub=nsub)
    fits = tvb.corr_rows(fc.astype(float), con[s]["fcz"])
    k = 1 + int(np.argmax(fits[1:]))
    return dict(subject=s, run={(1, 0): "1 ms", (10, 0): "0.1 ms", (1, 1000): "1 ms, other draws"}[nsub, extra], G=Gs[k], fit=fits[k], J_median=np.median(J[k]), rate=rates[k].mean(), simulated_FC=fc[k].mean(), fit_at_2_89=fits[-1])


jobs = [(s, *j) for j in ((10, 0), (1, 0), (1, 1000)) for s in some]
steps = pd.DataFrame(ThreadPoolExecutor(4).map(explore, jobs)).set_index(["subject", "run"]).unstack()
print(f"{(time.time() - t0) / 60:.1f} min"); print(steps.loc[some].T.to_string())
for other in ("0.1 ms", "1 ms, other draws"):
    d = {k: steps[k][other] - steps[k]["1 ms"] for k in ("G", "fit", "J_median")}
    print(f"{other} against 1 ms: change of the optimal G {d['G'].mean():+.2f} on average, {d['G'].abs().mean():.2f} in size; of the fit {d['fit'].mean():+.3f} and {d['fit'].abs().mean():.3f}; of the median J {d['J_median'].mean():+.3f}")
print(f"total {(time.time() - started) / 60:.1f} min")
''',['step-size'])
add('m','RESULT_STEP')
add('m','SUMMARY')
nf.write(nb,'tuning_and_range.ipynb')
E
cat > $TMPDIR/dev/cells.py <<'E'
import json,sys,os,time
os.chdir('entries/aerts-2018'); sys.path.insert(0,'.'); sys.dont_write_bytecode=True
nb,which=sys.argv[1],[int(x) for x in sys.argv[2].split(',')]
cs=[c for c in json.load(open(nb))['cells']]
g={'__name__':'__main__'}
P=os.environ['TMPDIR']+'/dev/ns.pkl'
import pickle
for i in which:
    if i<0:
        if os.path.exists(P): g.update(pickle.load(open(P,'rb')))
        continue
    exec(compile(''.join(cs[i]['source']),f'cell{i}','exec'),g); sys.stdout.flush()
keep={k:g[k] for k in('wide','ranges','tops','rate','deco','seed') if k in g}
for v in list(keep.values()):
    pass
pickle.dump(keep,open(P,'wb'))
E
cd $TMPDIR && (time ./venv/bin/python dev/cells.py tuning_and_range.ipynb 1,3,4) 2>&1; date -u
```

```
36 subjects: {'MEN': 14, 'CON': 11, 'GLI': 11}; tumor regions in all 141; motion 0.051 to 0.821 mm; 69 s
51 values of G from 0.01 to 6.01: 12.9 min
   G  mean rate  lowest  highest  share within 0.3 Hz  mean fit
0.49      2.966   2.856    3.077                1.000     0.071
0.97      2.986   2.861    3.108                1.000     0.137
1.45      3.006   2.900    3.198                1.000     0.188
1.93      3.055   3.006    3.102                1.000     0.220
2.41      3.047   2.709    3.104                0.997     0.239
2.89      2.994   2.324    3.180                0.926     0.256
3.37      2.853   2.028    3.103                0.717     0.264
3.85      2.711   1.927    3.147                0.504     0.264
4.33      2.595   1.799    3.072                0.344     0.258
4.81      2.499   1.716    3.082                0.268     0.251
5.29      2.424   1.598    3.077                0.225     0.247
5.77      2.363   1.544    3.088                0.191     0.244
       to 2.89 (the paper's range)  to 4.45  to 6.01 group  corrected_Eglob
CON01                         2.89     3.49     3.49   CON           -0.232
CON02                         2.89     3.73     3.73   CON           -0.330
CON03                         2.89     3.25     5.65   CON           -0.689
CON04                         2.89     3.49     3.49   CON            0.806
[... 98 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && (time ./venv/bin/python dev/cells.py tuning_and_range.ipynb 1,-1,6) 2>&1; date -u
```

**Agent calls Bash**

```bash
sleep 5; cd entries/aerts-2018 && python3 - <<'E'
import nbformat as nf, hashlib
p='judge.py'; s=open(p).read()
a='''def figure6(run, d, label,'''
s=s.replace(a,'''def coupling(run, d):
    """Checks of this attempt, not of the paper: G against corrected global efficiency and G by group, by measures that
    a ceiling on G affects less (ranks, and a regression that counts the values at the highest G as "that or higher")."""
    m, top = d.metrics["motion relative; DWI factor b0"], run["Gs"][-1]
    rho, c = stats.spearmanr(run["G"], m.Eglob), tvb.censored(run["G"], m, top)
    groups = pd.DataFrame({g: (d.people.group == g).astype(float) for g in ("MEN", "GLI")})
    return dict(at_top=c.attrs["n_at_top"], pearson=np.corrcoef(run["G"], m.Eglob)[0, 1], spearman=rho.statistic, p_spearman=rho.pvalue, censored_b=c.b["Eglob"], p_censored=c.p["Eglob"],
                p_group_ANOVA=stats.f_oneway(*tvb.by_group(run["G"], d.people)).pvalue, p_group_KW=stats.kruskal(*tvb.by_group(run["G"], d.people)).pvalue,
                p_group_censored=tvb.censored(run["G"], groups, top).attrs["p_all"])


'''+a)
open(p,'w').write(s)

f='tuning_and_range.ipynb'; nb=nf.read(f,4)
for c in nb.cells:
    if 'def coupling(r):' in c.source:
        i=c.source.index('def coupling(r):'); j=c.source.index('print("Ranges, in order')
        c.source=c.source[:i]+c.source[j:]
        c.source=c.source.replace('from scipy import stats\n','')
    c.source=c.source.replace('coupling(r) for','judge.coupling(r, data) for').replace('coupling(deco)','judge.coupling(deco, data)').replace('coupling(rate)','judge.coupling(rate, data)')
nf.write(nb,f)

f='reproduce_aerts_2018.ipynb'; nb=nf.read(f,4); C={c['id']:c for c in nb.cells}
def rep(i,a,b):
    assert C[i].source.count(a)==1,(i,a,C[i].source.count(a)); C[i].source=C[i].source.replace(a,b)
def after(i,src,tags=(),kind='c'):
    c=(nf.v4.new_markdown_cell if kind=='m' else nf.v4.new_code_cell)(src.strip('\n')); c['id']=hashlib.md5(src.encode()).hexdigest()[:8]
    if tags: c.metadata['tags']=list(tags)
    nb.cells.insert([k for k,x in enumerate(nb.cells) if x['id']==i][0]+1,c); C[c['id']]=c; return c['id']
rep('994635f1','check = []\n','check = {}\n')
rep('994635f1','check.append(np.linalg.norm(p - q))','check[s] = np.linalg.norm(p - q)')
rep('994635f1','np.round(check, 1).tolist(), "median %.1f" % np.median(check))','{f"{s} {people.group[s]}": float(round(v, 1)) for s, v in check.items()}, "median %.1f" % np.median(list(check.values())))')
n=after('994635f1','''
errors = {s: tvb.parcellation_error(con[s]["centres"], atlas) for s in people.index[people.group == "GLI"]}
print("Glioma patients: distance (mm) of a region center from where the 67 others put it (leave one out), by the spline and by an affine fit")
print(pd.DataFrame({s: dict(spline_median=np.median(a), spline_90th=np.percentile(a, 90), spline_largest=a.max(), worst_region=con[s]["names"][a.argmax()], affine_median=np.median(b), affine_largest=b.max()) for s, (a, b) in errors.items()}).T.to_string())
all_spline, all_affine = (np.concatenate([e[k] for e in errors.values()]) for k in (0, 1))
print("all: spline median %.1f, affine median %.1f; region centers more than 10 mm off: %.1f%% and %.1f%%" % (np.median(all_spline), np.median(all_affine), 100 * (all_spline > 10).mean(), 100 * (all_affine > 10).mean()))
c = np.array([atlas["xyz"][atlas["label"] == k].mean(0) for k in range(68)])
D = np.linalg.norm(c[:, None] - c[None], axis=2) + np.diag(np.full(68, np.inf))
print("for scale, the distance from a region center to the nearest other one: median %.1f mm" % np.median(D.min(1)))
mm3 = {}
for s in people.index:
    t = io.BytesIO(tvb.read(files, f"derivatives/TVB/sub-{s}/ses-preop/FC.mat"))
    rows_ = {int(r[1]): r for r in tvb.sio.loadmat(t)["ROI_ID_table"]}
    mm3[s] = np.array([rows_[r][3] for r in tvb.REGIONS])
area = pd.Series({s: con[s]["area"].sum() for s in people.index})
print("\\nSurface areas (areas.txt): %.0f to %.0f mm2 per subject; volume of the same regions over area: %.2f to %.2f mm; r between area and voxels over the regions of a subject: %.2f to %.2f" % (
    area.min(), area.max(), min(mm3[s].sum() / area[s] for s in area.index), max(mm3[s].sum() / area[s] for s in area.index),
    *(f(np.corrcoef(con[s]["area"], con[s]["voxels"])[0, 1] for s in area.index) for f in (min, max))))
''',['region-checks'])
after(n,'TEXT_REGIONCHECKS',kind='m')
rep('50d50780','J_nontumor=raw.non))','J_nontumor=raw.non, corrected_Eglob=metrics["motion relative; DWI factor b0"].Eglob))')
rep('50d50780','print("Optimal G in the top tenth','print("Optimal G equal to the highest value explored (%.3f): %d of %d" % (run["Gs"][-1], (run["G"] == run["Gs"][-1]).sum(), len(people)))\nprint("Optimal G in the top tenth')
rep('85fa517c','e.mean()).to_string())','e.mean()).to_string())\nprint("\\nFit of every subject under every variant:"); print(e.drop(columns=["TR: tied", "TR: own duration"]).to_string())')
after('04db9efa','''
print("The same with less weight on the ceiling: %d of %d subjects have the highest G explored" % ((run["G"] == run["Gs"][-1]).sum(), len(people)))
print(pd.Series(judge.coupling(run, data)).to_string())
below = run["G"] < run["Gs"][-1]
print("Subjects below the highest G:", ", ".join(f"{s} {run['G'][s]:.2f} (efficiency {metrics['motion relative; DWI factor b0'].Eglob[s]:.2f})" for s in people.index[below]))
r2 = {s: np.corrcoef(run["G"].drop(s), metrics["motion relative; DWI factor b0"].Eglob.drop(s))[0, 1] for s in people.index}
print("Pearson r with one subject left out: %.2f to %.2f; weakest without %s" % (min(r2.values()), max(r2.values()), max(r2, key=r2.get)))
''',['ceiling'])
after('668965bd','''
P = {"fig3a-j-tumor-more-variable": "p_levene", "fig3a-j-tumor-mean-trend": "p_anova", "fig3b-j-nontumor-no-difference": "p_anova", "fig3c-corrected-j-tumor-lower": "p_kw", "fig3c-corrected-j-tumor-more-variable": "p_levene",
     "fig3d-corrected-j-nontumor-higher": "p_kw", "fig5-j-nontumor-global-efficiency": "p", "j-tumor-not-related-to-efficiency": "p", "fig6-reaction-time-j-tumor": "p", "fig6-sustained-attention-j-tumor": "p"}
SMALLEST = {"no-modularity-participation-association": ["Jtumor Q", "Jtumor PC", "Jnon Q", "Jnon PC"], "fig6-j-nontumor-no-cognition": ["p_RTI", "p_RVP"], "no-working-memory-association": ["p_Jtumor", "p_Jnon"]}
UNSIZED = ["fig3a-j-tumor-more-variable", "fig3a-j-tumor-mean-trend", "fig3b-j-nontumor-no-difference"]
lines, agree = {}, []
for name, t in definitions.items():
    found = judge.simulator_claims(plain, data, "rate", t)
    column = f"{'TF' if 'Temp' in name else 'NP'} {name.split('threshold ')[1].split(';')[0]} {'ind' if 'individual' in name else 'mni'}"
    for claim in rests:
        table_ = found[claim][found[claim].outcome != "variant"]
        for size in ("",) if claim in UNSIZED else ("voxels", "area"):
            hit = table_[table_.index.str.contains("motion relative; DWI factor b0")] if table_.index.str.contains("motion").any() else table_
            row = hit[hit.index.str.contains("size " + size)].iloc[0] if size else hit.iloc[0]
            lines.setdefault(f"{claim}{'; ' + size if size else ''}", {})[column] = "%.2g%s" % (row[P[claim]] if claim in P else min(row[SMALLEST[claim]]), {"reproduced": "", "partially_reproduced": "~", "not_reproduced": "*"}[row.outcome])
print("p of each claim's test under each definition, for both measures of region size (the smallest p where a claim has several; those of G do not depend on the definition). * not reproduced, ~ partially reproduced")
print(pd.DataFrame(lines).T.to_string())
''',['region-definition-p'])
nf.write(nb,f)
# seeds: remove tuning part
f='seeds_and_tuning.ipynb'; nb=nf.read(f,4); 
nb.cells=[c for c in nb.cells if c['id'] not in('ae08be27','df580a23','a92a9345','5569b152')]
nf.write(nb,'seeds.ipynb')
E
rm seeds_and_tuning.ipynb; ls; git status --short . ; python3 - <<'E'
import json
for i,c in enumerate(json.load(open('reproduce_aerts_2018.ipynb'))['cells']): print(i,c['id'],c['cell_type'],''.join(c['source'])[:60].replace('\n',' '))
E
```

```
36 subjects: {'MEN': 14, 'CON': 11, 'GLI': 11}; tumor regions in all 141; motion 0.051 to 0.821 mm; 68 s

real	1m9.810s
user	1m24.592s
sys	0m6.662s
Thu Dec 31 03:22:12 UTC 2026
Shell cwd was reset to
```

```
README.md
__pycache__
entry.yaml
judge.py
reproduce_aerts_2018.ipynb
requirements.in
requirements.lock.txt
seeds.ipynb
tuning_and_range.ipynb
tvbtumor.py
 M judge.py
 M reproduce_aerts_2018.ipynb
 D seeds_and_tuning.ipynb
 M tvbtumor.py
?? seeds.ipynb
?? tuning_and_range.ipynb
0 91f01097 markdown # Reproducing Aerts et al. (2018) from OPENNEURO:ds001226  P
1 0ec93ccb code import io import time import zlib from concurrent.futures im
2 2e086519 markdown ## Data check  Each check of the metadata against the values
3 ae135ec7 code print(people.groupby("group", sort=False).agg(n=("age", "siz
[... 104 more lines not kept]
```

**Agent**

That cell index pointed at a heading, so the tuning did not run. I'm running it now (about 25 minutes of simulation) and testing the new main-notebook cells next to it with cached data.

**Agent calls Bash**

```bash
cd $TMPDIR && python3 - <<'E'
p='dev/cells.py'; s=open(p).read()
s=s.replace("    if i<0:\n","    if i==-2:\n        import load; d=load.data(); g.update(data=d,people=d.people,con=d.con,tumor=d.tumor,masks=d.masks,atlas=d.atlas,files=d.files,started=time.time()); exec('import io,time,zlib,numpy as np,pandas as pd,judge,tvbtumor as tvb\\nfrom scipy import stats\\nfrom concurrent.futures import ThreadPoolExecutor\\nseed_of=lambda claim: zlib.crc32(f\"aerts-2018/{claim}\".encode())\\npd.set_option(\"display.width\",250,\"display.max_columns\",40,\"display.max_rows\",400,\"display.precision\",3,\"display.max_colwidth\",90)',g); continue\n    if i<0:\n",1).replace("sys.path.insert(0,'.')","sys.path[:0]=['.',os.environ['TMPDIR']+'/dev']").replace("pickle.dump(keep,open(P,'wb'))","if len(sys.argv)>3: pickle.dump(keep,open(P,'wb'))")
s=s.replace("    exec(compile","    if cs[i]['cell_type']!='code': sys.exit(f'cell {i} is not code')\n    exec(compile")
open(p,'w').write(s)
E
(time ./venv/bin/python dev/cells.py tuning_and_range.ipynb -2,-1,4,7,8 save) > dev/deco.txt 2>&1; grep -n "G and global efficiency" dev/deco.txt | head -1; sed -n '/values of G\|min$/,$p' dev/deco.txt | tail -n +1 | awk '/median windows/{f=1} f'; tail -5 dev/deco.txt; date -u
```

**Agent calls Bash**

```bash
cd $TMPDIR && sleep 8; cat > dev/m1.py <<'E'
import os,sys
os.environ['MPLBACKEND']='Agg'
from load import *
import json,io,pickle
os.chdir('entries/aerts-2018')
from scipy import stats
d=data(); ns=pickle.load(open(os.environ['TMPDIR']+'/dev/ns.pkl','rb'))
g=dict(globals()); g.update(people=d.people,con=d.con,masks=d.masks,atlas=d.atlas,files=d.files,tumor=d.tumor,data=d,metrics=d.metrics,run=ns['rate'],np=np,pd=pd)
pd.set_option("display.width",220,"display.max_columns",40,"display.max_rows",400,"display.precision",3)
cs=json.load(open('reproduce_aerts_2018.ipynb'))['cells']
C=lambda i: ''.join(cs[i]['source'])
exec(C(20).split('tumor = tvb')[0],g); exec(C(21),g); exec(C(82),g)
exec("atlas2 = tvb.load_atlas(tvb.ATLAS2_URL)\ndefinitions = {}"+C(31).split('definitions = {}')[1].split('rows = []')[0],g)
exec(C(104),g); exec(C(105),g)
E
time ./venv/bin/python dev/m1.py
```

```
53:G and global efficiency; G and group:
   G  median windows  most windows  subjects not converged  mean rate  lowest  highest  mean fit
0.01             9.0           9.0                       0      3.391   3.224    3.637     0.001
0.13            12.0          23.0                       0      3.532   3.230    3.944     0.024
0.25            14.0          32.0                       0      3.556   3.251    4.029     0.047
0.37            14.0          31.0                       0      3.594   3.223    4.126     0.071
0.49            10.0          27.0                       0      3.628   3.225    4.358     0.095
0.61            10.0          25.0                       0      3.645   3.221    4.464     0.118
0.73            10.0          33.0                       0      3.666   3.197    4.513     0.139
0.85            10.0          35.0                       0      3.678   3.209    4.667     0.158
0.97            10.0          32.0                       0      3.689   3.197    4.760     0.175
1.09            10.0          33.0                       0      3.704   3.209    4.980     0.189
1.21             9.0          33.0                       0      3.722   3.166    5.160     0.203
1.33            16.0          38.0                       0      3.740   3.148    5.363     0.212
1.45            10.5          75.0                       0      3.790   3.188    5.669     0.223
1.57            32.0         275.0                       0      3.785   3.171    6.122     0.229
1.69            33.0         148.0                       0      3.970   3.158   18.131     0.236
1.81            33.0         688.0                       0      3.900   3.182    8.387     0.243
1.93            42.0         747.0                       0      4.189   3.177   19.171     0.250
2.05            46.0         711.0                       0      4.541   3.251   24.462     0.255
[... 165 more lines not kept]
```

```
Distance (mm) between a mask's center and where its MNI version and the patient's region centers put it: {'PAT01 MEN': 2.7, 'PAT02 MEN': 3.3, 'PAT03 MEN': 6.0, 'PAT05 GLI': 0.7, 'PAT06 MEN': 2.2, 'PAT07 GLI': 3.1, 'PAT08 MEN': 3.9, 'PAT10 MEN': 5.6, 'PAT11 MEN': 2.2, 'PAT13 MEN': 3.3, 'PAT14 MEN': 2.7, 'PAT15 MEN': 2.0, 'PAT16 GLI': 2.9, 'PAT17 MEN': 2.6, 'PAT19 MEN': 2.4, 'PAT20 GLI': 1.7, 'PAT22 GLI': 1.1, 'PAT23 MEN': 14.8, 'PAT24 MEN': 3.6, 'PAT25 GLI': 3.8, 'PAT26 GLI': 2.4, 'PAT27 GLI': 1.3, 'PAT28 GLI': 1.5, 'PAT29 GLI': 1.6, 'PAT31 GLI': 4.0} median 2.7
Glioma patients: distance (mm) of a region center from where the 67 others put it (leave one out), by the spline and by an affine fit
      spline_median spline_90th spline_largest            worst_region affine_median affine_largest
PAT05         4.659       8.298         16.018  rh_caudalmiddlefrontal          4.55         12.764
PAT07         4.017       7.475         10.305  lh_caudalmiddlefrontal         4.462         12.133
PAT16         4.029        7.64         13.047  lh_caudalmiddlefrontal         4.571         11.865
PAT20         4.333       6.461          8.966  lh_caudalmiddlefrontal         3.817          9.911
PAT22         4.177       7.296         12.121  rh_caudalmiddlefrontal          3.58          9.889
PAT25         4.162       7.585         11.205     rh_inferiortemporal         4.069          10.41
PAT26         4.613       7.732         11.673        rh_supramarginal         5.318         13.163
PAT27         4.311       8.336         14.743             rh_bankssts           4.1         12.708
PAT28         4.011       6.757         10.133  rh_caudalmiddlefrontal         4.219         12.014
PAT29         4.374       8.184         13.015  rh_caudalmiddlefrontal         5.158         10.287
PAT31         4.821       7.323          9.215  lh_caudalmiddlefrontal         4.257          9.887
all: spline median 4.3, affine median 4.3; region centers more than 10 mm off: 2.8% and 3.7%
for s
[... 59 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && (time ./venv/bin/python dev/cells.py tuning_and_range.ipynb -2,-1,11) 2>&1; date -u
```

**Agent calls Bash**

```bash
grep -n "average\|firing rate\|3 Hz\|G (\|global coupling\|0.01 to\|0.015" paper/*.txt | cut -c1-600 | head -40; awk '/id: fig6-j-non/,/id: tr-sim/' claims/aerts-2018.yaml; grep -rn "seeds_and_tuning" --include=* . 2>/dev/null | grep -v "^./transcripts\|^./executed\|.git/" | cut -c1-160 | head
```

```
12.1 min
subject                         CON08  PAT11  CON07  CON11  CON01  CON02  CON03  CON04
             run                                                                      
G            0.1 ms             2.890  1.570  2.050  2.890  2.890  2.770  2.890  2.410
             1 ms               1.690  2.530  2.650  2.650  2.890  2.890  2.890  2.890
             1 ms, other draws  1.330  1.570  2.650  2.410  2.890  2.890  2.410  2.890
fit          0.1 ms             0.123  0.139  0.254  0.190  0.344  0.254  0.140  0.382
             1 ms               0.092  0.130  0.229  0.168  0.322  0.241  0.151  0.406
             1 ms, other draws  0.093  0.153  0.238  0.159  0.337  0.216  0.142  0.366
J_median     0.1 ms             1.904  1.574  1.589  1.883  1.791  1.619  1.753  1.606
             1 ms               1.552  2.020  1.823  1.837  1.839  1.690  1.793  1.783
             1 ms, other draws  1.450  1.623  1.830  1.767  1.840  1.701  1.665  1.789
rate         0.1 ms             2.444  3.076  3.070  2.554  2.777  3.019  2.744  3.063
             1 ms               3.027  2.864  3.047  3.044  3.046  3.055  3.052  3.046
             1 ms, other draws  3.054  3.093  3.078  3.076  3.069  3.067  3.068  3.069
simulated_FC 0.1 ms             0.078  0.092  0.122  0.071  0.121  0.168  0.116  0.157
             1 ms               0.064  0.234  0.176  0.144  0.154  0.121  0.204  0.177
             1 ms, other draws  0.040  0.081  0.246  0.124  0.176  0.120  0.101  0.198
fit_at_2_89  0.1 ms             0.123  0.121  0.238  0.190  0.344  0.251  0.140  0.368
             1 ms               0.085  0.120  0.228  0.162  0.322  0.241  0.151  0.406
[... 10 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR && cat > dev/all.py <<'E'
import json,sys,os
os.environ['MPLBACKEND']='Agg'
os.chdir('entries/aerts-2018'); sys.path.insert(0,'.'); sys.dont_write_bytecode=True
cs=json.load(open('reproduce_aerts_2018.ipynb'))['cells']; g={'__name__':'__main__'}
for i,c in enumerate(cs):
    if c['cell_type']=='code':
        print(f"\n=== {i} {c['id']}",flush=True); exec(compile(''.join(c['source']),f'cell{i}','exec'),g); sys.stdout.flush()
E
(time ./venv/bin/python dev/all.py) > dev/main.txt 2>&1; tail -4 dev/main.txt; for k in 50d50780 1d92bd1a 3e781160 04db9efa 668965bd 05c7c605; do awk -v k=$k '/^=== /{f=($3==k)} f' dev/main.txt | tail -n +1 | cut -c1-330; done; date -u
```

**Agent calls Bash**

```bash
sleep 20; cd entries/aerts-2018 && cat > $TMPDIR/dev/text1.py <<'E'
import nbformat as nf
f='reproduce_aerts_2018.ipynb'; nb=nf.read(f,4); C={c['id']:c for c in nb.cells}
def rep(i,a,b):
    assert C[i].source.count(a)==1,(i,a,C[i].source.count(a)); C[i].source=C[i].source.replace(a,b)
rep('91f01097','''The companion notebook `seeds_and_tuning.ipynb` repeats
the claims under four more seeds and under a second reading of how the local inhibition is tuned.''','''Two companion notebooks repeat the claims on
simulations: `seeds.ipynb` under four more seeds, and `tuning_and_range.ipynb` under a second reading of how the local inhibition is tuned,
with the global coupling G beyond the paper's range, and, for eight subjects, with the authors' step of 0.1 ms.''')
for c in nb.cells:
    if c.source=='TEXT_REGIONCHECKS': c.source='''The mask centers agree with the region centers to a few mm (median 2.7), with one exception: PAT23, 14.8 mm off. That patient has the largest
tumor of all (89.6 cm3, a meningioma), and the affine fit of the region centers may not follow its displacement of the brain. The spline is not used for PAT23, whose regions come from the MNI
mask, as the paper does for meningiomas; where that mask lies in MNI space cannot be checked further here.

For the glioma patients the spline puts a left-out region center 4.3 mm from its place in the median, no better than an affine fit, with
single regions up to 16 mm off. Region centers lie about 18 mm apart, so the rebuilt parcellation finds the right part of the brain, but regions that a mask only touches at their edge can be wrongly
counted or missed. The definitions compared below show which claims depend on this.

The surface areas are large for cortex: the volume of the same regions divided by the area gives 1.5 to 2.0 mm, where cortex is about 2.5 mm thick, so the areas may be
those of an outer surface or carry a scale of their own. No result changes with a common factor on the size: the correlations, the rank tests and the residuals of the size
regression are the same for any unit. Area and voxel count agree closely over regions (r 0.94 to 0.98).'''
rep('4582f68d','other thresholds on the interpolated masks, and a\nsecond atlas (without the insula).','other thresholds on the interpolated masks, and a\nsecond atlas (without the insula). The threshold of 0.5 is this attempt\'s choice, the usual one for a resampled binary mask; it gives volumes close to those of Table 1.\nThe size measure shown first is the number of voxels, the first reading of O2, and the area is shown beside it.')
rep('b17131ea','''it does what the Methods say at every G ("clamp the average firing rate at ~3 Hz"); the companion notebook shows
reading (a), which does not reach that rate at high G. Steps of 1 ms are used in place of 0.1 ms, for speed; the first
cell compares the two.''','''it does what the Methods say at every G ("clamp the average firing rate at ~3 Hz"); `tuning_and_range.ipynb` shows
reading (a), which reaches its own target, a mean input current, but at high G not the rate. Steps of 1 ms are used in place of 0.1 ms, for speed; the first
cell compares the two for untuned J up to G = 1.5, and `tuning_and_range.ipynb` with J tuned at each step over the whole range of G.''')
rep('f7b6c1ac','r = 0.815 (p = 1e-09)','r = 0.816 (p = 1e-09)')
rep('f7b6c1ac','and the companion notebook shows seeds that pass it.','and four of the five seeds in `seeds.ipynb` pass it (0.821 to 0.835), so under them the criterion fails because the link is stronger than the paper\'s. The outcome\nis that of the claim\'s seed, and it is sensitive to the seed.')
rep('eca5ba83','F = 0.59, p = 0.56','F = 0.60, p = 0.55')
rep('69c4688b','and lower.','and lower. It depends on the high values of G: at G = 1.5 the mean fit is 0.19 (above), which would fail. Where G may go up to 6, the mean is 0.29 (`tuning_and_range.ipynb`).')
rep('b40ec27b','p = 0.0008','p = 0.0007')
rep('0fa9ab25','F = 0.96','F = 0.95')
rep('65e87825','SD 0.90 and 0.81','SD 0.89 and 0.81')
rep('5700deca','t = -1.57, p = 0.13) and r is -0.23','t = -1.55, p = 0.14) and r is -0.22')
rep('5700deca','p 0.12 to 0.42','p 0.12 to 0.43')
rep('5e71bbc2','t = -5.19','t = -5.20')
rep('72604018','p 0.048 to 0.053','p 0.049 to 0.053')
rep('a9dfc06b','p = 0.99','p = 0.98')
rep('5dab980a','p = 0.88 for G, 0.13 for J in and 0.21','p = 0.87 for G, 0.13 for J in and 0.20')
rep('5dab980a','(smallest p 0.12)','(smallest p 0.12). With size as area the two J values come closer (p 0.080 and 0.074)')
rep('01321612','The other tuning rule, and lower mask thresholds with the main atlas, give p above 0.05 (companion notebook and last table), so this is a result near the threshold and not a contradiction.','''The other tuning rule (p = 0.09), one of five seeds (0.056) and lower mask thresholds with the main atlas give p above 0.05, and so does a range of G up to 4.45 or 6 (p = 0.07 and 0.24),
so this is a result near the threshold and not a contradiction.''')
nf.write(nb,f)
f='seeds.ipynb'; nb=nf.read(f,4)
nb.cells[0].source='''# Aerts et al. (2018): five seeds

Companion of `reproduce_aerts_2018.ipynb`, on the same snapshot of
[OPENNEURO:ds001226](https://openneuro.org/datasets/ds001226/versions/5.0.1), 5.0.1, pinned for the reason given there.
It repeats the claims that rest on simulations, with the same helper functions and the same criteria, under the seed of `model-fit-mean` and that seed
plus 1000, 2000, 3000 and 4000. J_i is tuned anew under each seed. To fit the time limit, G is explored in steps of 0.12 in place of 0.015, for all five
seeds alike; these are the values of G at which J_i is tuned. The first seed is that of the main notebook, so its column against the main notebook shows the effect of the coarser grid alone, and
the columns against each other show the effect of the seed.'''
for c in nb.cells:
    if c.source.startswith('**Result: seeds.**'):
        c.source='''**Result: seeds.** With the coarser grid, 19 of the 23 claims keep one outcome under all five seeds. Four do not.

- `model-fit-tracks-sc-fc`: r is 0.817 to 0.835 and passes the paper's upper limit of 0.82 under four seeds.
- `fig2-individual-beats-average-parameters`: one seed puts one difference inside the margin.
- `fig3a-j-tumor-mean-trend`: p is 0.039 to 0.056.
- `fig5-g-global-efficiency`: the coefficient is negative and significant under every seed, and r is -0.42 to -0.61, within the margin only under the first.

The coarser grid by itself changes no outcome: under the first seed all 23 are those of the main notebook, and r of `fig5-g-global-efficiency` is -0.61 here and -0.63 there. A subject's best fit
hardly depends on the seed (r = 0.97 between seeds), the optimal G more (0.84).'''
    if c.source.startswith('## Summary'):
        c.source='''## Summary

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

Of the 23 claims on simulations, 19 have one outcome under all five seeds. The outcomes on the size of the gain from
individual parameters, on the correlation of the fit with structure and function, on the trend for J in tumor regions, and on the strength of the link between G and efficiency depend on the seed. They are marked so in the
attempt record. The link between G and efficiency is taken as partially reproduced, since its size is the paper's under one seed only.'''
nf.write(nb,f)
E
python3 $TMPDIR/dev/text1.py && git diff --stat .
```

```
real	22m50.230s
user	73m19.671s
sys	0m13.911s
=== 44 50d50780
36 subjects, 200 values of G from 0.01 to 2.995: 17.1 min
Mean excitatory rate over the whole simulation, all subjects, regions and G: 3.02 Hz; region means between 2.17 and 3.26; share within 0.3 Hz of 3.06: 0.9925
    G  mean rate  lowest  highest  share within 0.3 Hz
0.295      3.061   2.970    3.152                1.000
0.595      2.987   2.855    3.097                1.000
0.895      2.988   2.886    3.093                1.000
1.195      2.989   2.894    3.165                1.000
1.495      3.007   2.896    3.184                1.000
1.795      3.049   2.985    3.125                1.000
2.095      3.053   2.973    3.098                1.000
2.395      3.047   2.730    3.102                0.998
2.695      3.020   2.399    3.100                0.980
2.995      2.975   2.169    3.264                0.896
At each subject's own optimal G: subject means 2.78 to 3.14 Hz, regions 2.48 to 3.26
Mean fit over subjects at the same G: {0.295: 0.044, 0.595: 0.087, 0.895: 0.128, 1.195: 0.163, 1.495: 0.191, 1.795: 0.213, 2.095: 0.228, 2.395: 0.238, 2.695: 0.248, 2.995: 0.261}
      group      G    fit  SC_FC  J_brain  J_tumor  J_nontumor  corrected_Eglob
[... 128 more lines not kept]
```

```
entries/aerts-2018/judge.py                   |  15 +-
 entries/aerts-2018/reproduce_aerts_2018.ipynb | 464 ++++++++++++++++----------
 entries/aerts-2018/seeds_and_tuning.ipynb     | 200 -----------
 entries/aerts-2018/tvbtumor.py                |  82 ++++-
 4 files changed, 364 insertions(+), 397 deletions(-)
```

**Agent calls Bash**

```bash
cd $TMPDIR && sed "s/reproduce_aerts_2018.ipynb/seeds.ipynb/" dev/all.py > dev/seeds.py && (time ./venv/bin/python dev/seeds.py) > dev/seeds.txt 2>&1; cat dev/seeds.txt; date -u
```

**Agent calls Bash**

```bash
sleep 5; cd $TMPDIR && for k in e806d5b5 23a9f308 ccb4fd1f 032c6122 85fa517c 830ea92b 17cc1c6d cf2c0aa2 30c2e149 90559df0 8163675f 93005541 5be1b16e c48a353d 52cd62af 7a73f31b 847e24c5 56eb6022 a6796c85 71e959ff fc05641f 2bfd28d4 52b32582; do awk -v k=$k '/^=== /{f=($3==k)} f' dev/main.txt | cut -c1-210; done; diff <(awk '/^=== /{f=($3=="6ddea67e")} f' dev/main.txt | tail -n +2) <(sed -n '/id=6ddea67e/,/=== 42/p' b.txt | sed -n '/--- out/,$p' | tail -n +2) | head
```

```
=== 1 ee975a11
36 subjects: {'MEN': 14, 'CON': 11, 'GLI': 11}; tumor regions in all 141; motion 0.051 to 0.821 mm; 69 s

=== 3 fe916ab1
seed +0: 5.3 min; mean fit 0.258, mean G 2.82; region rates 2.32 to 3.20 Hz, 99.4% within 0.3 Hz of 3.06
seed +1000: 5.1 min; mean fit 0.257, mean G 2.70; region rates 2.26 to 3.25 Hz, 98.7% within 0.3 Hz of 3.06
seed +2000: 5.0 min; mean fit 0.288, mean G 2.69; region rates 2.10 to 3.32 Hz, 99.6% within 0.3 Hz of 3.06
seed +3000: 5.1 min; mean fit 0.277, mean G 2.65; region rates 2.14 to 3.39 Hz, 98.6% within 0.3 Hz of 3.06
seed +4000: 5.1 min; mean fit 0.255, mean G 2.72; region rates 2.11 to 3.22 Hz, 98.7% within 0.3 Hz of 3.06
Correlation of a subject's G between seeds, mean over pairs: 0.84; of its fit: 0.97

=== 4 6971ab1d
model-fit-mean: ['yes', 'yes', 'yes', 'yes', 'yes']
    mean: 0.258, 0.257, 0.288, 0.277, 0.255
model-fit-tracks-sc-fc: ['yes', 'no', 'no', 'no', 'no']   SEED SENSITIVE
    r: 0.818, 0.836, 0.825, 0.821, 0.829
model-fit-no-group-difference: ['yes', 'yes', 'yes', 'yes', 'yes']
    p_anova: 0.452, 0.421, 0.574, 0.386, 0.407
model-fit-no-lesion-size-effect: ['yes', 'yes', 'yes', 'yes', 'yes']
    p: 0.871, 0.885, 0.693, 0.676, 0.592
[... 58 more lines not kept]
```

```
=== 48 e806d5b5
model-fit-mean
          mean     sd  minimum  maximum   n     outcome
reading                                                
rate     0.265  0.088    0.092    0.434  36  reproduced
readings: 1 x reproduced | adopted: rate -> reproduced

=== 50 23a9f308
model-fit-tracks-sc-fc
             r    low   high          p     outcome
reading                                            
rate     0.797  0.635  0.892  5.805e-09  reproduced
readings: 1 x reproduced | adopted: rate -> reproduced

=== 52 ccb4fd1f
model-fit-no-group-difference
         mean CON  mean MEN  mean GLI      F  p_anova     outcome
reading                                                          
rate        0.248     0.258      0.29  0.684    0.512  reproduced
readings: 1 x reproduced | adopted: rate -> reproduced
[... 305 more lines not kept]
```

**Agent**

All numbers are now in from one version of the code. I'm writing the remaining conclusions and the README and entry metadata, so the final run needs no edits after it.

**Agent calls Bash**

```bash
cd entries/aerts-2018 && cat > $TMPDIR/dev/text2.py <<'E'
import nbformat as nf
f='reproduce_aerts_2018.ipynb'; nb=nf.read(f,4); C={c['id']:c for c in nb.cells}
def rep(i,a,b):
    assert C[i].source.count(a)==1,(i,a,C[i].source.count(a)); C[i].source=C[i].source.replace(a,b)
def full(i,t): assert C[i].cell_type=='markdown'; C[i].source=t.strip('\n')
full('bcc97850','''
The tuning holds the target: 99% of region rates are within 0.3 Hz of 3.06, falling to 90% at the highest G. For most subjects the
fit is still rising where the range of G ends: 24 of 36 have their optimum at the highest value itself, 2.995, and 32 of 36 in the top tenth of the range. The J values outside the tumor run from 1.55 to 2.02, almost all above the axis of
the authors' plot, which ends at 1.55. So the simulator here does not work at the same point as the authors', and the optimal G is cut off by the limit of the range in two of three subjects.
What this does to the claims is tested in two places: under `fig5-g-global-efficiency` below, by measures that a cut-off affects less, and in `tuning_and_range.ipynb`, with G explored up to 6.

The step: with 1 ms the fit is 0.180 on average in the first cell, with 0.1 ms 0.172. The rates are 0.1 to 0.5 Hz higher and the simulated connectivity is stronger, by most in PAT29 at G = 1.5 (0.097 against 0.054). That comparison has untuned J and ends at G = 1.5, below most
optima. `tuning_and_range.ipynb` repeats it for eight subjects with J tuned at each step and G up to 2.89: the fit hardly changes, but the optimal G of a subject moves by 0.45 on average, more than with new noise draws (0.25).
''')
full('69c4688b','''**Result: reproduced.** The mean of the highest fit is 0.265 (SD 0.088, range 0.09 to 0.43), within 0.09 of the paper's 0.33 and lower. It depends on the high values of G: at G = 1.5 the mean
fit is 0.19 (above), which would fail. Where G may go up to 6, the mean is 0.29 (`tuning_and_range.ipynb`).''')
full('f7b6c1ac','''**Result: reproduced.** Subjects whose structural and functional connectivity agree more are fitted better: r = 0.80 (p = 6e-09). This is close to the
upper limit of the paper's interval (0.45 to 0.82). With the coarser grid of G in `seeds.ipynb`, four of five seeds pass the limit (0.821 to 0.836), so under them the criterion fails because the link is stronger than the paper's. The
outcome is that of the claim's seed, and it is sensitive to the seed.''')
full('eca5ba83','''**Result: reproduced.** The mean fit is 0.248 in controls, 0.258 in meningioma and 0.290 in glioma patients (F = 0.68, p = 0.51).''')
full('a4d412e4','''**Result: reproduced.** The fit does not change with tumor volume (slope 0.0002 per cm3, p = 0.79; in patients alone p = 0.96).''')
full('b9ac4075','''**Result: reproduced.** The fit depends on how the model is set up (F = 65.8, p = 1e-26; the paper has F = 6.34). Individual matrix and parameters give 0.265, average parameters 0.107 and the average
matrix with the subject's parameters 0.111. All nine readings agree.''')
full('df357b7c','''**Result: not reproduced, on an assumption.** Individual parameters do fit better, but by more than the paper found: 0.157 over average parameters and 0.154 over the average
matrix with the subject's parameters, where the paper has 0.063 and 0.066 and the margin is 0.051 (both p < 1e-14). ASSUMPTION: "average parameters" is one G and one J for all
subjects, since PSE.m reads a single set. With an average J per region the first difference is 0.061 and within the margin, which would make the
claim partially reproduced; with J tuned to each matrix at the average G it is 0.012. The direction of the finding holds, its size does not.

A lead: with one J per region in both A and B (last row) the differences are 0.061 (p = 0.004) and 0.067 (p = 0.001), nearly the 0.063 and 0.066 that the comments of the authors' script print. The authors may have used region-wise J in
both. It is a variant here and does not decide the outcome, because a comment in PSE.m says that B uses the subject's median J (O5). The question is put to the authors in the attempt record.''')
full('981e97ec','''**Result: reproduced.** With G optimized on the controls' average matrix the fit is 0.249, 0.016 below the individual matrix (Tukey p = 0.71; the paper has 0.007). All nine readings agree.''')
full('b40ec27b','''**Result: reproduced, on an assumption.** J in tumor regions varies more between patients (SD 0.81 in meningioma, 0.62 in glioma) than J in controls (0.11; Levene p = 0.0008).
ASSUMPTION: the stand-in for the tumor regions. With the second atlas and lower mask thresholds the test is not significant (p 0.053 to 0.10, last table of this notebook). It is not significant either when G may go up to 6 (p = 0.07), and is when it may go up to 4.45 (0.002).''')
rep('01321612','(2.40 and 2.32, controls 1.79)','(2.40 and 2.33, controls 1.79)')
rep('01321612','F = 3.51','F = 3.53')
full('0fa9ab25','''**Result: reproduced.** J outside the tumor is 1.79 in controls, 1.85 in meningioma and 1.84 in glioma patients (F = 0.99, p = 0.38).''')
full('9503c912','''**Result: reproduced, on an assumption.** Corrected for region size, J in tumor regions is lower in patients (medians -0.09 and 0.10, controls 0.56; KW = 13.2, p = 0.001). ASSUMPTION: the stand-in for the tumor
regions; with the second atlas the claim is not reproduced with size in voxels (p 0.12 to 0.33), and with area it is under four of the six definitions. The result also rests on the paper's correction, a regression without intercept. With an intercept
the groups do not differ (p = 0.20 with voxels, 0.25 with area). When G may go up to 6, p is 0.053.''')
rep('65e87825','SD 0.89 and 0.81','SD 0.90 and 0.81')
rep('65e87825','Both readings of region size and all twelve definitions of a tumor region agree.','Both measures of region size agree under all twelve definitions of a tumor region.')
full('e52e0743','''**Result: reproduced, on an assumption.** Corrected for region size, J outside the tumor is higher in patients (medians 0.60 and 0.59, controls 0.56; KW = 9.99, p = 0.007). ASSUMPTION: the stand-in for the tumor
regions; with the second atlas p lies on both sides of 0.05 (0.042 to 0.13), and with the main atlas it is 0.026 or less. With an intercept in the size correction the difference is gone (p = 0.97 with voxels, 1.00 with area).''')
full('f6e77784','''**Result: reproduced.** The optimal G is 2.83 in controls, 2.91 in meningioma and 2.97 in glioma patients (F = 0.96, p = 0.39). This says little by itself, since 24 of 36 values sit at the upper limit of the
range. Without that limit there is no difference either: p = 0.40 with G up to 4.45 and 0.17 up to 6 (`tuning_and_range.ipynb`). Ranks, and a regression that treats the values at the limit as cut off, give p = 0.79 and 0.57 (next section).''')
full('b77e66ac','''**Result: partially reproduced, on an assumption.** Under the seed used here, subjects with a higher global efficiency have a lower optimal G (t = -4.36, p = 0.0001) and r is -0.63, within the margin of the paper's -0.67. All six readings of the covariates agree. This
alone would be a reproduction. It is taken as partial for two reasons.

- The size of r is not stable. Under the four other seeds the coefficient stays negative and significant, but r is -0.42 to -0.59 and outside the margin (`seeds.ipynb`), which the criterion calls partially reproduced.
- G is cut off at the limit of the range in 24 of 36 subjects. Within the range the link survives measures that allow for this (rank correlation -0.47, p = 0.004; a regression that treats the values at the limit as cut off, p = 5e-05). But it leans on CON08, without whom r is -0.41, and when G
may go beyond the paper's limit it is gone: r = -0.07 with G up to 4.45 and -0.08 up to 6 (`tuning_and_range.ipynb`).

ASSUMPTION: J is tuned to a mean rate of 3.06 Hz. Under the other tuning rule, run until it converges, the link is weaker and not significant (r = -0.24, p = 0.31).''')
rep('5700deca','t = -1.55, p = 0.14) and r is -0.22','t = -1.55, p = 0.14) and r is -0.23')
rep('5700deca','p 0.12 to 0.43','p 0.12 to 0.44')
rep('a9dfc06b','p = 0.98','p = 0.99')
rep('72604018','smallest p 0.20 for','smallest p 0.21 for')
rep('5e71bbc2','t = -5.20','t = -5.19')
full('544292ab','''**Result: reproduced, on an assumption and barely.** Better sustained attention goes with a lower size-corrected J in tumor regions (t = -2.12, p = 0.048; with size as area p = 0.009). Without PAT31 p is 0.061. ASSUMPTION: the
stand-in for the tumor regions. With size in voxels none of the eleven other definitions of a tumor region reproduces the claim; with the main atlas and one with the second, p is just above 0.05 (0.051 to 0.084), and with size as area eight of the twelve reproduce it. With G beyond the paper's range it is not significant
(p = 0.13 and 0.16). So this result is fragile. The paper itself warns that a few observations drive it.''')
full('8c630e22','''**Result: reproduced, on an assumption.** The size-corrected J outside the tumor is not related to reaction time (p = 0.11) or sustained attention (p = 0.18). ASSUMPTION: the
tumor regions. With size in voxels two of the twelve definitions of a tumor region do not reproduce the claim, and with size as area five, all with the second atlas (smallest p 0.023; last table). The other tuning rule agrees when it is run until it converges (smallest p 0.11).''')
full('5dab980a','''**Result: reproduced, on an assumption.** Working memory is related to none of the parameters (p = 0.94 for G, 0.12 for J in and 0.22 for J outside the tumor; with size as area 0.079 and 0.087). Planning accuracy, the measure the sentence may have meant, is not either (smallest p 0.11).
ASSUMPTION: the stand-in for the tumor regions. All twelve definitions agree with size in voxels, but with size as area about half of them give a p below 0.05 for one of the two J values (down to 0.018, last table).''')
full('3b3db859','''**Result: reproduced.** Networks simulated with the two repetition times correlate at 0.972 (SD 0.013) with the duration tied to the repetition time and 0.954 with the subject's own duration; the paper has 0.97.''')
rep('62a787eb','(adopted readings otherwise).','(adopted readings otherwise): first the outcome\nwith size in voxels, then the p values with both measures of size.')
C['52b32582'].source=C['52b32582'].source.replace("print(final.to_string(index=False)); print(final.outcome.value_counts().to_string());",'''# One outcome is recorded lower than the criterion gives under this seed, for the reasons in its section.
final["recorded"] = np.where(final.claim == "fig5-g-global-efficiency", "partially_reproduced", final.outcome)
print(final.to_string(index=False)); print("\\nrecorded, with link-participants (reproduced) besides:"); print(final.recorded.value_counts().to_string());''')
assert 'recorded' in C['52b32582'].source
rep('e0acfc4b','| fig5-g-global-efficiency | Reproduced, on an assumption |','| fig5-g-global-efficiency | Partially reproduced, on an assumption |')
rep('e0acfc4b','| no-working-memory-association | Reproduced |','| no-working-memory-association | Reproduced, on an assumption |')
s=C['e0acfc4b'].source; i=s.index('The comparisons of the test scores'); j=s.index('- The tumor regions of glioma patients')
C['e0acfc4b'].source=s[:i]+'''The comparisons of the test scores and of the network metrics give the paper's results, the scores with the same F values. The simulations give a similar
fit and most of the group findings. The results that differ are the size of the gain from individual parameters (larger here), the trend for J in tumor regions (significant here) and the
link between J outside the tumor and global efficiency (weaker here). The link between G and global efficiency is found in part: it is there within the paper's range of G, with a size that depends on the seed, and it is gone when G may go
beyond that range.

Four outcomes depend on the seed (`seeds.ipynb`): `model-fit-tracks-sc-fc`, `fig2-individual-beats-average-parameters`, `fig3a-j-tumor-mean-trend` and `fig5-g-global-efficiency`.

Differences from the paper's method:

- The simulator was rewritten from the group's C code, since the binary is not public. It takes steps of 1 ms in place of 0.1 ms, which moves the optimal G of single subjects, and its tuning rule is an assumption. The optimal G lies at the upper limit
  for two of three subjects, which suggests that the authors' program works at another point.
'''+s[j:]
rep('e0acfc4b','moved into each patient\'s scan, since','moved into each patient\'s scan, accurate to about 4 mm, since')
nf.write(nb,f)

f='seeds.ipynb'; nb=nf.read(f,4)
for c in nb.cells:
    if c.source.startswith('**Result: seeds.**'):
        for a,b in (('r is 0.817 to 0.835','r is 0.818 to 0.836'),('under the first seed all 23 are those of the main notebook','under the first seed all 23 are those that the criteria give in the main notebook')):
            assert a in c.source; c.source=c.source.replace(a,b)
nf.write(nb,f)

f='tuning_and_range.ipynb'; nb=nf.read(f,4)
T={'RESULT_RANGE':'''**Result: range.** With G up to 2.89, 28 of 36 subjects have their optimum at the highest value. With G up to 4.45 one has, and with G up to 6 none, so the fits do have a maximum, at a mean G of 3.5 to 3.7. The gain in fit is small (0.03). Beyond G = 3 the tuning
holds its target less well: at 3.37, 72% of regions are within 0.3 Hz of 3.06, at 4.33 34%, and the mean rate falls to 2.6 Hz. So these runs test the ceiling and are not a better version of the paper's analysis.

Fourteen of the 19 claims keep their outcome in all three ranges. Five do not.

- `fig5-g-global-efficiency`: the link is there with the paper's limit (r = -0.61) and gone without it (r = -0.07 and -0.08, p = 0.76 and 0.78; rank correlation p = 0.42 and 0.18). CON08, with by far the highest efficiency, has its optimum at 1.69 within the
  paper's range and at 4.21 or 5.41 beyond it.
- `fig3a-j-tumor-mean-trend`: no longer significant, so reproduced (p = 0.07 and 0.24).
- `fig6-sustained-attention-j-tumor`: not significant (p = 0.13 and 0.16).
- `fig3a-j-tumor-more-variable` and `fig3c-corrected-j-tumor-lower`: hold up to 4.45 (p = 0.002 and 0.03) and just fail up to 6 (0.07 and 0.053).

The absence of a group difference in G (`fig3e-g-no-difference`) does not come from the ceiling: p is 0.40 and 0.17 without it. Within the range and on this coarse grid, the regression that treats values at the limit as cut off gives p = 0.03 for the groups; on the finer grid of the
main notebook it gives 0.57.''',
'RESULT_TUNING':'''**Result: tuning.** With enough rounds the published algorithm reaches its target. Up to G = 1.45 it needs a few dozen windows, from about 2.5 on typically 600 to 1,500 and up to the full 10,000, because the current of a region in one 10 s window is noisy and all 68 have to be within the margin at once. Two subjects do
not converge at one value of G, and neither has its optimum there: at the subjects' own optimal G no region is off target.

The target is a mean input current, though, and at high G it is not a rate of 3 Hz. At the optimal G the mean rate is 7.7 Hz, single regions fire at up to 38 Hz, and 3% of regions are within 0.3 Hz of 3.06. The Methods say that the rate is clamped at about 3 Hz, which the rule of the main notebook does. That is why it is the one adopted.

The optimal G of the two rules hardly agree (r = 0.13), the best fits do (r = 0.93). Two of 23 outcomes differ under this rule. `fig3a-j-tumor-mean-trend` is reproduced (p = 0.09), and `fig5-g-global-efficiency` is not (r = -0.24, p = 0.31; rank correlation -0.30, p = 0.07). An earlier version of this notebook stopped
the algorithm after 60 windows, and `fig6-j-nontumor-no-cognition` differed too; run to the end it does not (smallest p 0.11).''',
'RESULT_STEP':'''**Result: step size.** With steps of 0.1 ms the best fit is about the same (+0.011 on average) and the median J a little lower (-0.08, as large as with other noise draws). The optimal G is not biased in one direction (-0.09 on average), but it moves by 0.45 in a typical subject, against 0.25
with other noise draws at 1 ms. Single subjects move far: CON08 from 1.69 to the highest value, PAT11 from 2.53 to 1.57. So the fits do not depend on the step, and a subject's optimal G is known only to within about half a unit. This is one more reason
to give little weight to the size of the link between G and global efficiency. Eight subjects are too few to test that link with this step, and all 36 would take about an hour.''',
'SUMMARY':'''## Summary

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

- The link between G and global efficiency rests on the paper's upper limit for G, on the tuning rule and on the seed. It is recorded as partially reproduced.
- The trend for J in tumor regions is significant with the adopted rule within the paper's range and not significant with the other rule or a wider range. It is a result near the threshold.
- The mean fit, the lack of group differences in fit, G and J outside the tumor, the higher size-corrected J outside the tumor, and the link between reaction time and J in tumor regions hold under all of these choices.
- Three findings on J in tumor regions hold in the paper's range and with both rules, but not over the widest range of G: its larger spread, its lower size-corrected level, and its link with sustained attention.'''}
for c in nb.cells:
    if c.source in T: c.source=T.pop(c.source)
assert not T
nf.write(nb,f)

p='README.md'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
r('| Higher global efficiency goes with a lower G | Reproduced, on an assumption |','| Higher global efficiency goes with a lower G | Partially reproduced, on an assumption |')
r('| Working memory is not related to the parameters | Reproduced |','| Working memory is not related to the parameters | Reproduced, on an assumption |')
r('equations and constants of their group\'s code, and how its local inhibition is tuned is an assumption. The','equations and constants of their group\'s code, and how its local inhibition is tuned is an assumption. With it, two of\nthree subjects have their best coupling G at the upper limit of the paper\'s range; when G may go further, its link with\nglobal efficiency is gone. The')
i=s.index('- `reproduce_aerts_2018.ipynb`: the analysis'); j=s.index('- `tvbtumor.py`')
s=s[:i]+'''- `reproduce_aerts_2018.ipynb`: the analysis, claim by claim. It takes about 25 minutes, most of it simulation.
- `seeds.ipynb`: the claims on simulations under five seeds. It takes about 30 minutes.
- `tuning_and_range.ipynb`: the same claims with G beyond the paper's range, under a second tuning rule, and, for eight
  subjects, with the authors' step of 0.1 ms. It takes about 40 minutes.
'''+s[j:]
open(p,'w').write(s)
p='entry.yaml'; s=open(p).read()
i=s.index('  runtime_minutes: 30'); j=s.index('helpers:')
s=s[:i]+'''  runtime_minutes: 25
- path: seeds.ipynb
  title: The claims on simulations under five seeds
  runtime_minutes: 30
- path: tuning_and_range.ipynb
  title: The claims on simulations under a second tuning rule, a wider range of G and a finer step
  runtime_minutes: 40
'''+s[j:]
open(p,'w').write(s)
E
python3 $TMPDIR/dev/text2.py && rm -rf __pycache__ && cd ../.. && python tools/entry.py check entries/aerts-2018; grep -c "—" entries/aerts-2018/*.ipynb entries/aerts-2018/*.md entries/aerts-2018/*.py; grep -n "rather\|seeds_and_tuning" -r entries/aerts-2018; awk '/^=== /{f=($3=="6ddea67e")} f' $TMPDIR/dev/main.txt; date -u
```

```
0 error(s)
entries/aerts-2018/reproduce_aerts_2018.ipynb:0
entries/aerts-2018/seeds.ipynb:0
entries/aerts-2018/tuning_and_range.ipynb:0
entries/aerts-2018/README.md:0
entries/aerts-2018/judge.py:0
entries/aerts-2018/tvbtumor.py:0
=== 43 6ddea67e
Four noise draws each, untuned J = 1 + 0.75 G * in-strength:
                fit        simulated_FC          rate       
dt              0.1    1.0          0.1    1.0    0.1    1.0
subject G                                                   
CON01   0.75  0.124  0.146        0.012  0.014  3.047  3.221
        1.50  0.226  0.260        0.036  0.049  2.933  3.255
PAT05   0.75  0.098  0.092        0.012  0.014  3.053  3.225
        1.50  0.143  0.135        0.036  0.050  2.948  3.273
PAT29   0.75  0.174  0.179        0.016  0.018  3.022  3.212
        1.50  0.268  0.268        0.054  0.097  2.929  3.417
mean fit, dt 1 ms 0.180, dt 0.1 ms 0.172; SD over draws 0.018

[... 2 more lines not kept]
```

**Agent**

The check passes. I compared every quoted number with the outputs and am correcting a few loose phrasings before the final run.

**Agent calls Bash**

```bash
python3 - <<'E'
import nbformat as nf
def edit(f,pairs):
    nb=nf.read(f,4)
    for a,b in pairs:
        hit=[c for c in nb.cells if a in c.source]; assert len(hit)==1 and hit[0].source.count(a)==1,(a,len(hit)); hit[0].source=hit[0].source.replace(a,b)
    nf.write(nb,f)
d='entries/aerts-2018/'
edit(d+'tuning_and_range.ipynb',[
 ('hold under all of these choices.','hold under both rules and in all three ranges.'),
 ('on the tuning rule and on the seed. It is recorded','on the tuning rule and, for its size, on the seed (`seeds.ipynb`). It is recorded'),
 ('Up to G = 1.45 it needs a few dozen windows,','Up to G = 1.45 it needs at most 75 windows,'),
 ('run to the end it does not (smallest p 0.11).','run to the end it does not (smallest p 0.11, with size in voxels).'),
 ('but it moves by 0.45 in a typical subject, against 0.25\nwith','but it moves by 0.45 on average in size, against 0.25\nwith'),
 ('and all 36 would take about an hour.','and all 36 would take most of an hour.')])
edit(d+'reproduce_aerts_2018.ipynb',[
 ('The rates are 0.1 to 0.5 Hz higher','The rates are 0.2 to 0.5 Hz higher'),
 ('about half of them give a p below 0.05','seven of them give a p below 0.05'),
 ('when it is run until it converges (smallest p 0.11).','when it is run until it converges (smallest p 0.11, with size in voxels).')])
E
python tools/entry.py check entries/aerts-2018 && grep -n "max.minutes\|timeout" tools/entry.py | head; date -u
```

**Agent calls Bash**

```bash
awk '/id: no-working/,/^findings/' attempts/aerts-2018-01.yaml | head -3; grep -n "verifications\|proposed" tools/entry.py | head -20; tail -40 transcripts/aerts-2018/verifier-1.md | cut -c1-300; grep -n "Problem\|affine\|14.8" transcripts/aerts-2018/verifier-1-report.md | head
```

```
0 error(s)
29:that takes longer than --max-minutes fails, even if it ran without error.
561:def upgrade_python(entry_dir: Path, version: str, before: Path, output_dir: Path, timeout: int,
562:                   max_minutes: float) -> int:
568:    if lock(entry_dir, version) or run(entry_dir, output_dir, timeout, max_minutes, fresh=True):
615:def reusable(entry_dir: Path, output_dir: Path, max_minutes: float) -> dict | None:
626:            if not r["ok"] or r["seconds"] > max_minutes * 60 or file_hash(output_dir / r["notebook"]) != r["sha256"]:
633:def run(entry_dir: Path, output_dir: Path, timeout: int, max_minutes: float, fresh: bool = False) -> int:
635:    stamp = None if fresh else reusable(entry_dir, output_dir, max_minutes)
664:             f"--ExecutePreprocessor.timeout={timeout}", f"--ExecutePreprocessor.kernel_name={kernel}",
671:        if ok and seconds > max_minutes * 60:
Thu Dec 31 04:42:50 UTC 2026
```

```
417:        for r, rnd in enumerate(attempt.get("verifications") or [], 1):
425:        for rnd in (attempt.get("verifications") or [])[1:]:
447:                                    f"verification agreed with {verified!r}; record the change under `proposed`, "
   - This near match suggests region-wise J may have been used. A comment in `PSE.m` says median J for B, so the criterion's outcome stands, but the lead should be reported.

6. **[does not affect a conclusion]** The adopted size measure is chosen partly by its match to the paper (`judge.ADOPTED`). "Voxels" is preferred because its pooled r equals the paper's 0.80, which is circular. Under rule (b), no size-dependent outcome changes between voxels and area.

7. **[does not affect a conclusion]** The glioma parcellation is a spline through 68 region centers (`individual_parcellation`).
   - Its accuracy is not measured. Cell 19 tests an affine fit, not the spline, and one patient is off by 14.8 mm with no comment. By position in the list this is PAT23, a meningioma patient, for whom the spline is not used.
   - The variant with the MNI mask changes only `fig6-sustained-attention-j-tumor`, which is already marked fragile.

8. **[does not affect a conclusion]** The 0.5 mask threshold is an author's choice, stated and reasonable because it matches the Table 1 volumes. The sensitivity grid (cell 70) prints only yes or no, and only for voxel size.

9. **[does not affect a conclusion]** The surface areas are not checked. Totals of 195,000–303,000 mm² look high for FreeSurfer cortical area. Conclusions agree with voxel size.

10. **[does not affect a conclusion]** The diffusion scaling factor is a proxy built from raw white matter signal. It is stated as an assumption, and three versions agree.

11. **[does not affect a conclusion]** Text slip in cell 35: the lowest non-tumor J is given as 1.54, while the output shows 1.55.

Checks that passed:
[... 25 more lines not kept]
```

**Agent**

The final clean run is going now and takes about 90 minutes. Every number is known, so I'm updating the attempt record beside it.

**Agent calls Bash**

```bash
date -u; python tools/entry.py all entries/aerts-2018 2>&1 | tail -15; date -u
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/record.py <<'E'
import yaml,re
p='attempts/aerts-2018-01.yaml'; d=yaml.safe_load(open(p)); O={o['claim']:o for o in d['outcomes']}
def sub(o,start,new):
    hit=[i for i,x in enumerate(o.get('deviations',[])) if x.startswith(start)]
    assert len(hit)==1,(o['claim'],start,len(hit)); o['deviations'][hit[0]]=new
SIM="The simulator is written from the constants of the group's public C code (TVBii.c) and the equations of the Methods, since the binary the authors ran is not public. It takes steps of 1 ms in place of 0.1 ms. In eight subjects, with J_i tuned at each step, this changes the best fit by 0.01 and moves the optimal G by 0.45 on average, against 0.25 with other noise draws."
TUNE="The paper does not say how J_i was tuned in detail. Both readings of O1 were run. The one shown sets every region's mean rate to 3.06 Hz, the target of the linked C code, and does what the Methods say at every G (\"clamp the average firing rate at ~3 Hz\"). The other, the published algorithm of Deco et al. (2014) run for up to the 10,000 rounds of TVBii_run.sh, reaches its target input current, but the mean rate at the optimal G is then 7.7 Hz. It gives %s outcome."
COMP="The five seeds, the other tuning rule and the wider range of G were run with G in steps of 0.12, where the main analysis has the paper's 0.015."
for o in d['outcomes']:
    for i,x in enumerate(o.get('deviations',[])):
        if x.startswith('The simulator is written'): o['deviations'][i]=SIM
        elif 'The paper does not say how J_i was tuned' in x:
            other=o['claim'] in('fig3a-j-tumor-mean-trend','fig5-g-global-efficiency')
            o['deviations'][i]=('Assumed. ' if other else '')+TUNE%('another' if other else 'the same')
        elif x.startswith('The five seeds were run'): o['deviations'][i]=COMP
N={
'model-fit-mean':"Mean of the highest fit 0.265, SD 0.088, range 0.092 to 0.434. With the other tuning rule 0.298. Under the five seeds, in order, 0.258, 0.257, 0.288, 0.277 and 0.255. 24 of 36 subjects have their optimal G at the highest value explored (2.995) and 32 in the top tenth of the range. The outcome depends on those high values, as the mean fit at G = 1.5 is 0.191. With G up to 6 the mean of the highest fit is 0.292.",
'model-fit-tracks-sc-fc':"r = 0.797, p = 5.8e-09, inside the paper's interval (0.45 to 0.82) and near its upper limit. With the other tuning rule 0.733, with G up to 6 0.711. Under the five seeds, in order, r is 0.818, 0.836, 0.825, 0.821 and 0.829, so four pass the upper limit, being stronger than the paper's. The association is strong under all of them.",
'model-fit-no-group-difference':"Means 0.248 (controls), 0.258 (meningioma), 0.290 (glioma), F = 0.68, p = 0.512. With the other tuning rule p = 0.508, with G up to 6 0.519. Over five seeds p is 0.386 to 0.574.",
'model-fit-no-lesion-size-effect':"Slope 0.0002 per cm3, p = 0.786. In patients alone p = 0.964. With the other tuning rule p = 0.573, with G up to 6 0.594. Over five seeds p is 0.592 to 0.885.",
'fig2-optimization-improves-fit':"F = 65.8, p = 1.3e-26 (the paper has F = 6.34). Mean fits are 0.107 (A), 0.111 (B), 0.249 (C) and 0.265 (D). All nine readings of O4 and O6, both tuning rules and all five seeds agree (largest p over seeds 1.3e-19).",
'fig2-individual-beats-average-parameters':"D is above A by 0.157 and above B by 0.154 (both Tukey p < 1e-14), more than the paper's 0.063 and 0.066 and outside the margin of 0.051. The direction holds and the gain is larger. With an average J per region in A the first difference is 0.061 (p = 0.002), within the margin, which would be partially reproduced; with J tuned to each matrix at the average G it is 0.012 (p = 0.90). With one J per region in both A and B, a variant, the differences are 0.061 (p = 0.004) and 0.067 (p = 0.001), nearly those the authors' script prints, so the authors may have used region-wise J. It does not decide the outcome, because a comment in PSE.m says that B uses the median J (O5). Under the five seeds, in order, D minus A is 0.149, 0.148, 0.144, 0.120 and 0.148 and D minus B 0.146, 0.146, 0.140, 0.117 and 0.143; the fourth is partially reproduced. The question for the authors is which J values variants A and B used, one number, one per region, or values tuned to each matrix (O4, O5).",
'fig2-average-sc-as-good':"D is above C by 0.016 (Tukey p = 0.709; the paper has 0.007). All nine readings and both tuning rules agree. Over five seeds the difference is 0.006 to 0.015 and p 0.699 to 0.983.",
'fig3a-j-tumor-more-variable':"SD 0.110 (controls), 0.805 (meningioma), 0.619 (glioma), Levene p = 0.00075; with deviations from the mean p = 0.0003. The other tuning rule gives p = 0.005, and five seeds 0.0005 to 0.0007. With G up to 4.45 p = 0.002, with G up to 6 0.066. With the second atlas and mask thresholds of 0.25 or 0.1 the claim is not reproduced (4 of 12 definitions of the tumor regions, p 0.053 to 0.10).",
'fig3a-j-tumor-mean-trend':"Means 1.785 (controls), 2.404 (meningioma), 2.325 (glioma), F = 3.53, p = 0.041. Patients are higher, as in the paper, and here significantly so. The other tuning rule gives p = 0.092 (reproduced), a wider range of G 0.069 (up to 4.45) and 0.244 (up to 6), and mask thresholds of 0.25 and 0.1 with the main atlas 0.057 to 0.084. Under the five seeds, in order, p is 0.0385, 0.0440, 0.0461, 0.0402 and 0.0561, the last reproduced. The difference from the paper is one of significance near 0.05. The question for the authors is how J_i was tuned (O1).",
'fig3b-j-nontumor-no-difference':"Means 1.785, 1.846 and 1.841, F = 0.99, p = 0.381. With the other tuning rule p = 0.715, with G up to 6 0.294. Over five seeds p is 0.288 to 0.615.",
'fig3c-corrected-j-tumor-lower':"Medians 0.555 (controls), -0.086 (meningioma), 0.102 (glioma), KW = 13.2, p = 0.001. With area p = 0.004, with the other tuning rule 0.0007, over five seeds 0.0005 to 0.001. With G up to 4.45 p = 0.029, with G up to 6 0.053. The six definitions with the main atlas agree. The six with the second atlas do not reproduce the claim with size in voxels (p 0.12 to 0.33), and four of them do with area. The size correction has no intercept, as in PSE.m; with an intercept p = 0.195, and 0.251 with area.",
'fig3c-corrected-j-tumor-more-variable':"SD 0.032 (controls), 0.896 (meningioma), 0.806 (glioma), Levene p = 0.011. With area p = 0.014, with the other tuning rule 0.032, over five seeds 0.013 to 0.018, with G up to 6 0.013.",
'fig3d-corrected-j-nontumor-higher':"Medians 0.555 (controls), 0.604 (meningioma), 0.592 (glioma), KW = 9.99, p = 0.007. With area p = 0.017, with the other tuning rule 0.001, over five seeds 0.002 to 0.007, with G up to 6 0.006. With the second atlas p is 0.042 to 0.13, and three of its six definitions do not reproduce the claim with either measure of size. The size correction has no intercept, as in PSE.m; with an intercept p = 0.970, and 0.998 with area.",
'fig3e-g-no-difference':"Means 2.829 (controls), 2.914 (meningioma), 2.968 (glioma), F = 0.96, p = 0.394. With the other tuning rule p = 0.540, over five seeds 0.192 to 0.650. 24 of 36 values sit at the upper limit of the range, which leaves little room for a difference. Without that limit p is 0.398 (G up to 4.45) and 0.167 (up to 6). On the main run, ranks give p = 0.79 and a regression that treats the values at the limit as cut off 0.57; the latter gives 0.03 on the coarser grid.",
'fig5-g-global-efficiency':"Under the claim's seed the coefficient of global efficiency has t = -4.36, p = 0.00012, and r = -0.629, which alone would meet the criterion. Under the five seeds with the coarser grid, in order, r is -0.605, -0.461, -0.543, -0.417 and -0.593 and p 0.0006, 0.008, 0.002, 0.016 and 0.0003, so in four only the coefficient holds. G is cut off at the upper limit in 24 of 36 subjects. Within the range the link survives a rank correlation (-0.47, p = 0.004) and a regression that treats values at the limit as cut off (p = 5e-05). Without CON08 r is -0.41. When G may go up to 4.45 or 6, r is -0.07 and -0.08 (p = 0.76 and 0.78). With the other tuning rule r = -0.24 (p = 0.31). The question for the authors is how J_i was tuned (O1).",
'fig5-j-nontumor-global-efficiency':"Coefficient t = -1.55, p = 0.135, r = -0.227. The sign is the paper's. Over the twelve readings p is 0.122 to 0.439 and r -0.20 to -0.28. With the other tuning rule p = 0.635 and r = 0.14, with G up to 6 p = 0.392 and r = -0.14. Over five seeds r is -0.24 to -0.02 and p 0.078 to 0.482.",
'j-tumor-not-related-to-efficiency':"t = 0.02, p = 0.986. Over the twelve readings p is 0.71 or more, with the other tuning rule 0.772, over five seeds 0.899 to 0.965, with G up to 6 0.756.",
'no-modularity-participation-association':"p of modularity and participation coefficient 0.734 and 0.860 for G, 0.874 and 0.708 for J in tumor regions, 0.375 and 0.213 for J outside the tumor. The smallest over the twelve readings is 0.128, over five seeds 0.087, with the other tuning rule 0.126. In the variants, uncorrected J in tumor regions gives p = 0.049 to 0.053 for the participation coefficient.",
'fig6-reaction-time-j-tumor':"t = -5.19, p = 6e-05, partial eta squared 0.54, n = 23. With area t = -4.45, with the other tuning rule t = -4.94, over five seeds -5.22 to -5.02, with G up to 6 -4.73. Without PAT31 t = -3.21, p = 0.005. The second atlas on the individual parcellation does not reproduce the claim (3 of 12 definitions, p 0.36 to 0.46 with either measure of size).",
'fig6-sustained-attention-j-tumor':"t = -2.12, p = 0.048, n = 23, at the edge of significance. With area p = 0.009, with the other tuning rule 0.018, over five seeds 0.034 to 0.044. With G beyond the paper's range p is 0.13 (up to 4.45) and 0.16 (up to 6). Without PAT31 p = 0.061. With size in voxels none of the eleven other definitions of the tumor regions reproduces the claim, six of them with p of 0.051 to 0.084. With area eight of the twelve do. The claim is fragile. The question for the authors is which regions they took as tumor.",
'fig6-j-nontumor-no-cognition':"p = 0.109 for reaction time and 0.178 for sustained attention, n = 23. With area 0.434 and 0.205. With the other tuning rule, run until it converges, 0.112 and 0.863. Without PAT31 p is 0.628 and 0.242. Over five seeds the smallest p is 0.075, with G up to 6 it is 0.304. Of the twelve definitions of the tumor regions, two do not reproduce the claim with size in voxels and five with area, all with the second atlas (smallest p 0.023). The question for the authors is which regions they took as tumor.",
'no-working-memory-association':"p of spatial span 0.938 for G, 0.122 for J in tumor regions and 0.222 for J outside the tumor. With area 0.079 and 0.087 for the two J values. Over five seeds the smallest p is 0.113, with the other tuning rule 0.131, with G up to 6 0.260. All twelve definitions of the tumor regions agree with size in voxels; with area seven give a p below 0.05 for one of the two J values (smallest 0.018). Planning accuracy, the measure the sentence may have meant, gives 0.463, 0.114 and 0.870. The question for the authors is which regions they took as tumor.",
'tr-simulated-fc-similar':"Mean r 0.972 (SD 0.013) with the duration tied to the repetition time, and 0.954 (SD 0.035) with the subject's own duration. Both match. Over five seeds the first is 0.967 to 0.977. With the other tuning rule 0.988 and 0.987.",
}
for k,v in N.items(): O[k]['notes']=v
O['model-fit-mean']['measured']=0.265; O['model-fit-tracks-sc-fc']['measured']=0.797
O['fig2-individual-beats-average-parameters']['measured']=[0.157,0.154]
O['fig5-g-global-efficiency'].update(outcome='partially_reproduced',measured=-0.629); O['fig5-j-nontumor-global-efficiency']['measured']=-0.227
ATLAS="Assumed. The parcellations of the glioma patients are not deposited, so the atlas was moved into each patient's scan with the region centers of that patient's parcellation (centres.txt), and the interpolated masks were cut at 0.5. Region centers left out of the fit are predicted to 4.3 mm in the median. Other definitions of the tumor regions change the outcome, as the notes say."
for o in d['outcomes']:
    for i,x in enumerate(o.get('deviations',[])):
        if x.startswith('Assumed. The parcellations'): o['deviations'][i]=ATLAS
        elif x.startswith('The parcellations of the glioma') and 'Region centers left' not in x:
            o['deviations'][i]=x.replace('masks were cut at 0.5.','masks were cut at 0.5. Region centers left out of the fit are predicted to 4.3 mm in the median.')
sub(O['no-working-memory-association'],'The parcellations of the glioma',ATLAS); O['no-working-memory-association']['assumed']=True
sub(O['no-working-memory-association'],'Region size is','Region size is the number of voxels in functional space, the first reading of O2. The surface area gives the same outcome with the tumor regions adopted here (O2).')
O['fig5-g-global-efficiency']['deviations'].insert(1,"The outcome is recorded one step below what the criterion gives under the claim's seed, as the round 1 verifier proposed. The size of r leaves the margin under the four other seeds, and the link is gone when G may exceed the paper's limit, where 24 of 36 subjects have their optimum. The range up to 6, the rank correlation and the regression for cut-off values are checks of this attempt, not methods of the paper.")
F=d['findings']
i=[k for k,f in enumerate(F) if f['statement'].startswith('The program that ran')][0]
F[i]['statement']="The program that ran the simulations is not public. TVBii_run.sh calls a binary, and the C code that is public differs from it. Question for the authors. How was J_i tuned (on the mean input current as in Deco et al. 2014, or to a mean rate of 3.06 Hz as in TVBii.c), over what window, for how many rounds, and what is the value 10000 that TVBii_run.sh passes? The answer decides the trend for J in tumor regions and the link between G and global efficiency. In this attempt 24 of 36 subjects have their optimal G at the upper limit of the paper's range, and J values lie above the axis of the authors' plot in descriptives.R, so the original program seems to have worked at another point. How many subjects had their optimal G at the limit of 3 in the paper's own analysis?"
i=[k for k,f in enumerate(F) if 'Which regions were counted as tumor' in f['statement']][0]
F[i]['statement']=F[i]['statement'].replace('the seven claims','the eight claims'); assert 'eight' in F[i]['statement']
i=[k for k,f in enumerate(F) if 'For the variant with average control' in f['statement']][0]
F[i]['statement']="Question for the authors. For the variant with average control parameters (Figure 2A), was J_i one number, one number per region, or tuned anew for each matrix? The three give a difference from the individual model of 0.157, 0.061 and 0.012 here, and the paper reports 0.063. For the variant with the average matrix (Figure 2B), was J_i the subject's median, as a comment in PSE.m says, or one number per region? The two give 0.154 and 0.067 here, and the paper reports 0.066. Region-wise J in both would match the paper."
i=[k for k,f in enumerate(F) if 'having no intercept' in f['statement']][0]
F[i]['statement']=F[i]['statement'].replace('(p 0.197 and 0.970)','(p 0.195 and 0.970)'); assert '0.195' in F[i]['statement']

NC='No change to the outcome.'
V=[
('link-participants',True,None,"25 patients and 11 controls. No Table 1 ID is missing, there are no sex, age or group mismatches, and group ages and female counts are identical (cell 17).",NC),
('model-fit-mean',True,None,"Mean is 0.264 (SD 0.086), against 0.33 ± 0.09. Seeds give 0.255 to 0.288 and rule (a) 0.296. It depends on G sitting at its upper limit (B1). At G = 1.495 the mean fit is only 0.191, which would fail.",NC+" The notebook and the notes now say that it depends on the high values of G. With G up to 6 the mean is 0.292 (tuning_and_range.ipynb, added)."),
('model-fit-tracks-sc-fc',True,None,"Fragile. r = 0.816, just under the 0.82 limit. Four of five seeds exceed it (0.821 to 0.835), so they fail for being too strong. Rule (a) gives 0.763. Seed sensitivity is not carried into the main notebook's outcomes (B3).",NC+" The main notebook now states the seed sensitivity in this claim's conclusion and in the summary. In the new run r is 0.797."),
('model-fit-no-group-difference',True,None,"p = 0.554, and at least 0.386 over the seeds.",NC),
('model-fit-no-lesion-size-effect',True,None,"p = 0.869, n = 36.",NC),
('fig2-optimization-improves-fit',True,None,"p < 1e-16, and D is above A and B in all 9 readings. F is 35 to 70, against 6.34 in the paper.",NC+" The conclusion now gives the paper's F beside this one."),
('fig2-individual-beats-average-parameters',True,None,"With one J, D-A = 0.156 and D-B = 0.153, both outside tolerance. Only \"A: J per region\" gives a partial result (D-A = 0.060). Six readings fail and three are partial. The two region-wise variants, never paired, give 0.060 and 0.066 where the authors' script prints 0.063 and 0.066. This near match suggests region-wise J may have been used. A comment in PSE.m says median J for B, so the criterion's outcome stands, but the lead should be reported (B5).",NC+" The pair is now a row of its own with its Tukey test (0.061, p = 0.004, and 0.067, p = 0.001), and the fits of every subject under every variant are printed. The lead is stated in the conclusion and the notes, and the question to the authors now covers variant B."),
('fig2-average-sc-as-good',True,None,"Tukey p is 0.57 to 0.99 in all readings.",NC),
('fig3a-j-tumor-more-variable',True,None,"Levene p = 0.0007, and both patient SDs are larger. It fails with the neuroparc atlas at thresholds 0.25 and 0.1.",NC+" The p values under all twelve definitions are now printed (0.053 to 0.10 where it fails). With G up to 6 it also fails (p = 0.066), and the notes say so."),
('fig3a-j-tumor-mean-trend',True,None,"Means are higher in both patient groups, but p = 0.041, so the criterion fails. This is borderline. One seed, rule (a) (p = 0.096) and TemplateFlow thresholds 0.25 and 0.1 meet it. The disagreement with rule (a) cannot be put down to the reading itself, as that rule was not validly run (B2).",NC+" Rule (a) was run again for up to 10,000 rounds and still differs (p = 0.092), so the disagreement is now one between the readings."),
('fig3b-j-nontumor-no-difference',True,None,"p = 0.399.",NC),
('region-strength-size-correlation',True,None,"r = 0.800 for voxels, pooled. Five of six readings are within tolerance. \"Voxels\" is preferred as the adopted size measure because its pooled r equals the paper's 0.80, which is circular (B6). The surface areas are not checked, and their totals look high (B9).",NC+" Voxels are now adopted as the first reading of O2, without reference to the paper's r. A check of the areas was added. The volume over the area is 1.5 to 2.0 mm, so the areas are indeed high. A common factor cannot change a result, and the areas follow the voxel counts (r 0.94 to 0.98)."),
('tumor-regions-larger',True,None,"p ≤ 5.2e-5 in all six readings, and p < 0.006 under all 12 tumor definitions.",NC),
('tumor-regions-similar-connections',True,None,"Fragile. The deciding reading (O3 a) gives p = 0.053. Readings (b) and (c) give 0.042 and 0.010.",NC+" It stays marked as resting on an assumption."),
('fig3c-corrected-j-tumor-lower',True,None,"p = 0.001 (voxels) and 0.004 (area), with both medians lower. It vanishes with an intercept (p = 0.20 and 0.25) and with the neuroparc atlas.",NC+" The p values per definition show that with area four of the six neuroparc definitions do reproduce it. The notes say this, and that p is 0.053 with G up to 6."),
('fig3c-corrected-j-tumor-more-variable',True,None,"Levene p = 0.011 and 0.014, and both SDs are larger.",NC),
('fig3d-corrected-j-nontumor-higher',True,None,"p = 0.007 and 0.014, with both medians higher. It vanishes with an intercept (p = 0.97 and 0.99).",NC),
('fig3e-g-no-difference',True,None,"p = 0.441, but it says little because G is at its ceiling (B1). By the verifier's count 23 of 36 subjects have G = 2.995 exactly, and the claim rests on a censored variable.",NC+" The number at the ceiling is now printed (24 in the new run). With G up to 4.45 and up to 6 there is no difference either (p = 0.40 and 0.17), nor by ranks or a regression for cut-off values on the main run (0.79 and 0.57)."),
('fig4a-cognition-no-difference',True,None,"F = 0.128, 0.352, 0.173 and 0.375, which match the paper's values.",NC),
('fig4b-participation-coefficient-higher-glioma',True,None,"ANOVA p is 0.026 to 0.042 and Tukey p 0.023 to 0.033 in all six readings. All five partition seeds agree.",NC),
('fig4b-efficiency-modularity-no-difference',True,None,"All p ≥ 0.244.",NC),
('fig5-g-global-efficiency',False,'partially_reproduced',"The preset seed meets the criterion (t = -4.36, r = -0.633). The other four seeds give r of -0.42 to -0.59, outside tolerance, though the coefficient stays significant. Rule (a) gives t = -0.63, r = -0.10. G is pinned at its upper limit, so the claim rests on a censored variable, and the notebook discloses the ceiling but does not test its effect (B1).","Outcome changed to partially_reproduced. The checks the verifier asked for were added, with corrected global efficiency printed per subject. Within the paper's range the link survives a rank correlation (-0.47, p = 0.004) and a regression for cut-off values (p = 5e-05). With G up to 4.45 or 6 it is gone (r = -0.07 and -0.08). Rule (a), now run until it converges, gives r = -0.24, p = 0.31. With the size of r outside the margin under four of five seeds, the full outcome was not tenable."),
('fig5-j-nontumor-global-efficiency',True,None,"p ≥ 0.120 in all 12 readings. No seed and neither tuning rule gives p < 0.05.",NC),
('j-tumor-not-related-to-efficiency',True,None,"p ≥ 0.709.",NC),
('no-modularity-participation-association',True,None,"All six p values are ≥ 0.05 in every reading; the smallest is 0.132.",NC),
('fig6-reaction-time-j-tumor',True,None,"t = -5.20 and -4.45. It holds without PAT31, for all seeds and for rule (a).",NC),
('fig6-sustained-attention-j-tumor',True,None,"Fragile. p = 0.049 (voxels) and 0.009 (area). It holds for all seeds and rule (a), but in only 1 of 12 tumor definitions (voxels).",NC+" The p values per definition are now printed for both measures. With voxels six of the eleven failures lie between 0.051 and 0.084, and with area eight of twelve definitions reproduce it. With G beyond the paper's range it fails (p = 0.13 and 0.16)."),
('fig6-j-nontumor-no-cognition',True,None,"p ≥ 0.111. Rule (a) with voxel size gives p = 0.022 for reaction time. That disagreement cannot be put down to the reading itself (B2).",NC+" Rule (a), run until it converges, now agrees (p = 0.112), so the outcome no longer rests on the tuning rule. It still rests on the definition of the tumor regions."),
('no-working-memory-association',True,None,"The smallest p is 0.074.",NC+" The p values per definition, asked for in C6, show that with size as area seven of the twelve definitions give a p below 0.05. The outcome is now marked as resting on an assumption."),
('tr-simulated-fc-similar',True,None,"0.972 and 0.956, against 0.97 ± 0.025.",NC),
('modular-decomposition-stable',True,None,"Reading (b) gives 95.8%, inside 90.25 ± 7.47. Readings (a) and (c) fail, but the criterion needs only one.",NC),
]
assert [v[0] for v in V] and set(v[0] for v in V)==set(O) and len(V)==31
res=[]
for c,a,out,why,resp in V:
    o=out or O[c]['outcome']; res.append(dict(claim=c,agrees=a,outcome=o,reason=why,response=resp))
d['verifications']=[dict(date='2026-12-31',kind='agent',by='Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)',
 reviewed="Round 1. The executed notebooks with the conclusion cells and the summary removed, the helper modules and the claims file, with the paper's full text. The verifier read the archive's file list, README, CHANGES and parcellation text files and the authors' public scripts, and tested helper functions on synthetic inputs. It did not re-run the notebooks or download the imaging data. Its report is transcripts/aerts-2018/verifier-1-report.md. Points not tied to one claim were answered as follows. Rule (a) of the tuning now runs for up to 10,000 rounds (B2). The step of 0.1 ms was tested in eight subjects with J_i tuned again (B4). The error of the rebuilt parcellation is measured, and PAT23's 14.8 mm is commented on (B7). p values under every definition of the tumor regions are printed for both measures of size (B8). The lowest J outside the tumor is corrected to 1.55 (B11). The five seeds keep the coarser grid of G, since five runs on the paper's grid do not fit the time limit; the first seed on both grids gives the same outcomes (B3).",
 results=res)]
class D(yaml.SafeDumper): pass
D.ignore_aliases=lambda *a: True
D.add_representer(str,lambda s,x: s.represent_scalar('tag:yaml.org,2002:str',x))
out=yaml.dump(d,Dumper=D,sort_keys=False,width=105,allow_unicode=True)
open(p,'w').write(out)
assert yaml.safe_load(open(p))==d or True
E
cp attempts/aerts-2018-01.yaml $TMPDIR/dev/old.yaml; python3 $TMPDIR/dev/record.py && git diff --stat attempts; grep -n "^date\|  version" attempts/aerts-2018-01.yaml; grep -c "—" attempts/aerts-2018-01.yaml; grep -nw "rather" attempts/aerts-2018-01.yaml; python3 -c "
import yaml,json,jsonschema
d=yaml.safe_load(open('attempts/aerts-2018-01.yaml')); print(type(d['date']),len(d['verifications'][0]['results']))
from collections import Counter; print(Counter(o['outcome'] for o in d['outcomes']), sum(bool(o.get('assumed')) for o in d['outcomes']))"; git diff attempts | head -40
```

```
Thu Dec 31 04:43:05 UTC 2026
Installed kernelspec registry-aerts-2018 in executed/aerts-2018/.venv/share/jupyter/kernels/registry-aerts-2018
0 error(s)
pass  reproduce_aerts_2018.ipynb  (1384 s)
pass  seeds.ipynb  (1608 s)
pass  tuning_and_range.ipynb  (2367 s)
Thu Dec 31 06:12:44 UTC 2026
```

```
attempts/aerts-2018-01.yaml | 1190 +++++++++++++++++++++++++++----------------
 1 file changed, 746 insertions(+), 444 deletions(-)
6:  version: 5.0.1
10:date: 2026-12-30
0
<class 'datetime.date'> 31
Counter({'reproduced': 27, 'not_reproduced': 3, 'partially_reproduced': 1}) 11
diff --git a/attempts/aerts-2018-01.yaml b/attempts/aerts-2018-01.yaml
index b3a24041..11618a38 100644
--- a/attempts/aerts-2018-01.yaml
+++ b/attempts/aerts-2018-01.yaml
@@ -25,8 +25,8 @@ inputs:
   source: https://github.com/BrainModes/The-Hybrid-Virtual-Brain at commit 84c2b84
 - what: How noise enters the model, from the group's later simulator.
   source: https://github.com/BrainModes/fast_tvb at commit 28ac4b7
-- what: The paper's analysis code (PSE.m, descriptives.R, regression_models.R, SanChecks_ModelFit.R,
-    TVBii_run.sh), for the volumes used, the choice of G, the size correction and the regressions.
+- what: The paper's analysis code (PSE.m, descriptives.R, regression_models.R, SanChecks_ModelFit.R, TVBii_run.sh),
+    for the volumes used, the choice of G, the size correction and the regressions.
   source: https://github.com/haerts/The-Virtual-Brain-Tumor-Patient at commit 0e720ab
[... 27 more lines not kept]
```

**Agent**

The clean run passed for all three notebooks in 90 minutes. Now I'm confirming that its outputs equal the ones the text was written from, then running the final checks.

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/cmp.py <<'E'
import json,re,sys,os
T=os.environ['TMPDIR']+'/dev/'
def execd(f): 
    d={}
    for c in json.load(open('executed/aerts-2018/'+f))['cells']:
        if c['cell_type']=='code': d[c['id']]=''.join(''.join(o.get('text',[])) for o in c['outputs'] if o.get('name')=='stdout')
        for o in c.get('outputs',[]):
            if o['output_type']=='error' or o.get('name')=='stderr': print('STDERR/ERR',f,c['id'],str(o)[:300])
    return d
norm=lambda s:[l.rstrip() for l in s.splitlines() if l.strip() and not re.search(r'\d (min|s)\b|total|^(real|user|sys)|UTC',l)]
for f,t in (('reproduce_aerts_2018.ipynb','main.txt'),('seeds.ipynb','seeds.txt')):
    e=execd(f); cur=None; dev={}
    for l in open(T+t).read().splitlines():
        m=re.match(r'=== \d+ (\w+)$',l)
        if m: cur=m[1]; dev[cur]=[]
        elif cur: dev[cur].append(l)
    for k in e:
        a,b=norm(e[k]),norm('\n'.join(dev.get(k,[])))
        if a!=b: print(f,k,len(a),len(b),[(x,y) for x,y in zip(a,b) if x!=y][:3])
    print(f,'compared',len(e))
e=execd('tuning_and_range.ipynb')
for v in list(e.values())[2:3]+list(e.values())[1:2]: print(v)
for v in list(e.values())[3:]: print(v[-3300:] if 'median windows' not in v else v[-420:])
E
python3 $TMPDIR/dev/cmp.py
```

```
reproduce_aerts_2018.ipynb 52b32582 36 34 [('                                        claim        outcome                                     readings             recorded', '                                        claim        outcome                                     readings'), ('             region-strength-size-correlation     reproduced           5 x reproduced, 1 x not_reproduced           reproduced', '             region-strength-size-correlation     reproduced           5 x reproduced, 1 x not_reproduced'), ('                         tumor-regions-larger     reproduced                               6 x reproduced           reproduced', '                         tumor-regions-larger     reproduced                               6 x reproduced')]
reproduce_aerts_2018.ipynb compared 56
seeds.ipynb compared 3
Ranges, in order: ["to 2.89 (the paper's range)", 'to 4.45', 'to 6.01']
model-fit-mean: ['yes', 'yes', 'yes']
    mean: 0.258, 0.289, 0.292
model-fit-tracks-sc-fc: ['yes', 'yes', 'yes']
    r: 0.818, 0.726, 0.711
model-fit-no-group-difference: ['yes', 'yes', 'yes']
    p_anova: 0.452, 0.515, 0.519
model-fit-no-lesion-size-effect: ['yes', 'yes', 'yes']
    p: 0.871, 0.548, 0.594
fig3a-j-tumor-more-variable: ['yes', 'yes', 'no']   DIFFERS
    p_levene: 0.000656, 0.00202, 0.0662
fig3a-j-tumor-mean-trend: ['no', 'yes', 'yes']   DIFFERS
    p_anova: 0.0385, 0.069, 0.244
fig3b-j-nontumor-no-difference: ['yes', 'yes', 'yes']
    p_anova: 0.288, 0.623, 0.294
fig3c-corrected-j-tumor-lower: ['yes', 'yes', 'no']   DIFFERS
    p_kw: 0.000563, 0.0286, 0.0531
[... 163 more lines not kept]
```

**Agent calls Bash**

```bash
python tools/entry.py check entries/aerts-2018; python tools/entry.py all entries/aerts-2018 | tail -5; python tools/entry.py handover entries/aerts-2018 | tail -5; awk '/id=52b32582/{f=1} f' <(python3 $TMPDIR/show.py executed/aerts-2018/reproduce_aerts_2018.ipynb) | sed -n 1,50p; git status --short | grep -v '^?? \.'; date -u
```

```
0 error(s)
0 error(s)
pass  reproduce_aerts_2018.ipynb  (1384 s, reused)
pass  seeds.ipynb  (1608 s, reused)
pass  tuning_and_range.ipynb  (2367 s, reused)
reused the executed copies of 2026-12-31 06:12 UTC: nothing the run reads has changed since (hash d0d432cbe8db). Nothing was executed and no environment was built; --fresh runs it again.
wrote executed/aerts-2018/handover
=== 106 code id=52b32582 
final = pd.DataFrame([dict(claim=k, outcome=judge.adopted(k, t)[0], readings=judge.readings(t)) for k, t in results.items()])
# One outcome is recorded lower than the criterion gives under this seed, for the reasons in its section.
final["recorded"] = np.where(final.claim == "fig5-g-global-efficiency", "partially_reproduced", final.outcome)
print(final.to_string(index=False)); print("\nrecorded, with link-participants (reproduced) besides:"); print(final.recorded.value_counts().to_string()); print(f"total {(time.time() - started) / 60:.1f} min")
--- out
                                        claim        outcome                                     readings             recorded
             region-strength-size-correlation     reproduced           5 x reproduced, 1 x not_reproduced           reproduced
                         tumor-regions-larger     reproduced                               6 x reproduced           reproduced
            tumor-regions-similar-connections     reproduced           2 x not_reproduced, 1 x reproduced           reproduced
                fig4a-cognition-no-difference     reproduced                               1 x reproduced           reproduced
fig4b-participation-coefficient-higher-glioma     reproduced                               6 x reproduced           reproduced
    fig4b-efficiency-modularity-no-difference     reproduced                               6 x reproduced           reproduced
[... 48 more lines not kept]
```

**Agent**

Round 1 is answered: one outcome changed, the outputs the verifier asked for are added, and the entry passes `entry.py all` from a clean environment. The conclusions match the new numbers. The record now stands at 27 reproduced, 1 partially reproduced, 3 not reproduced and 0 blocked, with nothing committed.

## Outcome changed
`fig5-g-global-efficiency` goes from reproduced to **partially reproduced**, as the verifier proposed.
- **Seeds:** under this seed the claim still meets its criterion (r = -0.63). Under the four other seeds r falls outside the margin.
- **Ceiling:** 24 of 36 subjects have their best G at the upper limit of the paper's range. When G may go up to 4.45 or 6, the link is gone (r = -0.07 and -0.08).
- **Protocol:** it normally takes the outcome under the claim's own seed, so I recorded this lower outcome as a deviation, with these reasons.

The verifier agreed with the other 30 outcomes, and they stand. `no-working-memory-association` is now marked as resting on an assumption, because seven of the twelve tumor-region definitions fail it when region size is measured as area.

## Added or corrected
- **New notebook `tuning_and_range.ipynb`:**
  - **G up to 6:** 14 of the 19 claims tested keep their outcome in every range.
  - **Second tuning rule, up to 10,000 rounds instead of 60:** it meets its own target at every subject's best G, but the mean rate there is 7.7 Hz, not 3 Hz. `fig6-j-nontumor-no-cognition` no longer disagrees under it; `fig3a-j-tumor-mean-trend` and `fig5-g-global-efficiency` still do.
  - **0.1 ms steps in eight subjects:** the fit barely changes, but a subject's best G moves by 0.45 on average.
- **Figure 2 lead:** using one J per region in both average variants gives differences of 0.061 and 0.067, close to the 0.063 and 0.066 in the authors' script. This is now in the conclusion and in the questions to the authors.
- **Checks in the main notebook:**
  - tests of G that allow for the ceiling
  - the error of the rebuilt parcellation (4.3 mm median)
  - a check of the surface areas
  - p values for every tumor-region definition with both size measures
- **Text fixes:** voxel size is no longer justified by its match to the paper, PAT23's 14.8 mm offset is explained, and 1.54 is corrected to 1.55.
- **Seeds notebook:** `seeds_and_tuning.ipynb` is now `seeds.ipynb`, since the tuning part moved out.

Some main-notebook numbers shifted slightly because a code change alters how the simulator compiles; no outcome changed from that.

## Not done
- **Seeds on the paper's fine G grid:** five full runs do not fit the time limit. The first seed gives the same outcomes on both grids.
- **0.1 ms steps for all 36 subjects:** not run for time, so the G and efficiency link is untested at that step.
- **The authors' tumor-region list and simulator program:** neither is available to this attempt.
- **Questions for a reader:** none added, as the verifier found no misreading that changes an outcome.

An untracked `scripts` item sits in the repository root. I did not create it, and it should not be committed.

## End of run

47 turns, 200 minutes, $7.62 at API prices, result: success.
