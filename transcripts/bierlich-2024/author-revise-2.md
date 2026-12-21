# bierlich-2024 · author-revise-2 · run 50818705416

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/bierlich-2024/verifier-2-report.md; ls entries/bierlich-2024 entries/bierlich-2024/*
```

```
Mon Dec 21 14:20:42 UTC 2026
**Verifier report, round 2: bierlich-2024-01**

**1. Outcomes**

The claims file has 18 claims and the attempt record has 18 outcomes: 14 reproduced, 1 not_reproduced (dyad-composition-no-effect) and 3 blocked as data_missing (the two Table 1 claims and structural-no-group-difference).

- **Agreement:** I agree with all 18.
- **Assumptions:** No outcome now carries `assumed: true`. Removing it from the three ratings claims is justified. NB1 cell 33 reads the paper's deposited `mod_full_IDint.rds`, which has 59 random intercepts (IDs 4 to 62), including the 8 participants excluded from the fMRI sample. So reading i is the paper's own sample.
  - The regex reader for the .rds file is crude but adequate for counting the `r_ID[...]` names.
- **No other outcome rests on an untested reading:**
  - wb-no-association: every IPS column and design gives no cluster under all five seeds (NB2 cell 23).
  - The dyad outcome follows the criterion as written.

**2. Text against the printed outputs**

Almost every number in the conclusions, the Summary, the README and the record's notes matches the outputs. These are the exceptions:

- **README, run times:** "Each notebook takes 12 to 27 minutes" is wrong. The printed run times are 760 s, 1667 s, 1124 s and 675 s (NB1 cell 40, NB2 cell 25, NB3 cell 8, NB4 cell 7), which is about 11 to 28 minutes.
- **README and NB4 cell 8, t maps:** "The recomputed group t maps equal the paper's deposited randomise t maps to within 1e-6" says more than the outputs show.
[... 62 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "" docs/protocol.md | sed -n '1,400p' | grep -n -i -A40 "Hand over for verification" | head -120
```

```
(Bash completed with no output)
```

**Agent calls Bash**

```bash
grep -n -i "verification\|^#" docs/protocol.md | head -80; wc -l docs/protocol.md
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
191:verification"). A method detail the claims file lacks is not asked: the author
199:## Author
215:### 1. Establish what can be tested
374:### 2. Check the data against its description
398:### 3. Write the entry
483:### 4. Lock, check and run
503:### 5. Record the attempt
550:  verification round, with its `reason` (see "Hand over for verification").
639:### 6. Hand over for verification
659:`verifications`, saying what was reviewed. Give the verifier's reasons in its
666:verification round of that claim agreed with: `tools/entry.py check` fails
677:## Repeat attempts
[... 6 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 500,680p docs/protocol.md; sed -n 795,819p docs/protocol.md
```

```
was kept, so a session that changes nothing in the entry need not run it
again. Any edit to the entry makes the next `run` a real one.

### 5. Record the attempt

Write `attempts/<paper>-<nn>.yaml`, numbered after the paper's earlier attempts.

- **`datasets`**: every dataset the attempt used, each with `archive`, `id`,
  the pinned `version`, its `doi` where the archive gives one, and
  `relation` as `papers/datasets/<paper>.yaml` gives it (`primary` or
  `reuses`). Use as many of the paper's datasets as can be loaded.
- **`missing_datasets`**: each dataset the paper's claims rest on that this
  attempt could not use, with `archive` and `id` where it has them, and
  `why` (not in any open archive, not yet converted, unreadable). A missing
  dataset does not stop the attempt: test what the others allow, and block
  each claim that needs a missing one with `dataset_missing`. The site flags
  the attempt, so that a later one can add the dataset.

- **One outcome per claim**, including blocked ones. The outcome describes the
  result, not the method:
[... 186 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/bierlich-2024-01.yaml; cat questions/bierlich-2024.yaml; cat entries/bierlich-2024/README.md
```

```
<persisted-output>
Output too large (35.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/2032ea38-1224-4ad9-85ca-97c49a2204d7/tool-results/bl3u633x8.txt

Preview (first 2KB):
schema_version: 3
id: bierlich-2024-01
datasets:
- archive: osf
  id: cw7n4
  version: "2026-11-05T08:54:19.121750"
  relation: primary
paper: doi:10.1002/hbm.70052
date: 2026-12-21
entry: bierlich-2024
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
[... 33 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/bierlich-2024-01.yaml"
}
```

```
1	schema_version: 3
2	id: bierlich-2024-01
3	datasets:
4	- archive: osf
5	  id: cw7n4
6	  version: "2026-11-05T08:54:19.121750"
7	  relation: primary
8	paper: doi:10.1002/hbm.70052
9	date: 2026-12-21
10	entry: bierlich-2024
11	provenance:
12	  kind: agent
13	  accountable:
14	    name: CatalystNeuro
15	  agent:
16	    harness: Claude Code
17	    model: claude-opus-5-5
18	    protocol: pilot-20
19	  runner:
20	    platform: GitHub Actions
[... 508 more lines not kept]
```

**Agent calls Bash**

```bash
cat questions/bierlich-2024.yaml; echo ----; cat entries/bierlich-2024/README.md; echo ----; ls paper; sed -n 130,140p paper/*.md 2>/dev/null | cut -c1-2500
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd paper; grep -n -i "both hemispheres\|superior temporal" 10.1002-hbm.70052.txt | cut -c1-1500
```

```
11:How the temporal dynamics of social interactions are perceived arguably plays an important role in how one engages in social interactions and how difficulties in establishing smooth social interactions may occur. One aspect of temporal dynamics in social interactions is the mutual coordination of individuals' behaviors during social interaction, otherwise known as behavioral interpersonal synchrony (IPS). Behavioral IPS has been studied increasingly in various contexts, such as a feature of the social interaction difficulties inherent to autism. To fully understand the temporal dynamics of social interactions, or reductions thereof in autism, the neural basis of IPS perception needs to be established. Thus, the current study's aim was twofold: to establish the basic neuro‐perceptual processing of IPS in social interactions for typical observers and to test whether it might differ for autistic individuals. In a task‐based fMRI paradigm, participants viewed short, silent video vignettes of humans during social interactions featuring a variation of behavioral IPS. The results show that observing behavioral IPS modulates the Action Observation Network (AON). Interestingly, autistic participants showed similar neural activation patterns as non‐autistic participants which were modulated by the behavioral IPS they observed in the videos, suggesting that the perception of temporal dynamics of social interactions is spared and may not underly reduced behavioral IPS often observed i
17:Observing others in social interactions largely informs how one learns to interact with others (Bandura 1977 ). Recently, increasing research interest has led to studies beginning to unravel how humans neurally process social interactions they observe; arguably, a fundamental aspect of one's ability to engage in social interactions (Abassi and Papeo 2022 ; Centelles et al. 2011 ; Isik et al. 2017 ; Landsiedel et al. 2022 ; Quadflieg and Koldewyn 2017 ; Walbrin, Downing, and Koldewyn 2018 ; W
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/bierlich-2024.yaml | grep -n -B3 -A30 "wb-no-association" | head -60
```

```
cat: claims/bierlich-2024.yaml: No such file or directory
```

**Agent calls Bash**

```bash
cd  ls claims | grep bier; f=$(ls claims/*bierlich* | head -1); grep -n -A25 "id: wb-no-association" $f
```

```
bierlich-2024.yaml
379:- id: wb-no-association-with-produced-ips
380-  statement: The neural correlates of observed IPS are not associated with the IPS the same
381-    participants produced in a conversation task, in the pooled sample, and the association does
382-    not differ between groups.
383-  source: Results, Whole Brain Analysis, paragraph 1; Methods, Behavioral and fMRI Analysis,
384-    paragraph 2
385-  quote: We also found no association between the neural correlates of observed IPS and the
386-    behavioral execution of IPS in the pooled sample and no differences between groups.
387-  data: elsewhere
388-  where: The produced IPS of the conversation task of Bierlich, Scheel, et al. (2024); the paper
389-    gives no archive or identifier for it.
390-  criterion: Uses the IPS each participant produced with a confederate in the conversation task
391-    of Bierlich, Scheel, et al. (2024), computed as for the stimuli (Methods, Experimental Design
392-    and Procedure, paragraph 4); the paper does not say where those values are deposited, and
393-    the scripts read hold no script for this analysis. A claim of absence, judged on the paper's
394-    test, which the Methods describe only as a whole-brain model of the association "both within
395-    the pooled sample and between groups"; cluster-mass randomise with -C 3.1 and 5000
396-    permutations as in the other whole-brain tests is assumed from the Methods' group-level
397-    paragraph. Open, the design. Readings (a) subject-level cope1 regressed on the demeaned
[... 7 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/bierlich-2024; python - <<'EOF'
import json
for nb in ["02_whole_brain.ipynb","03_dyad_composition.ipynb"]:
    d=json.load(open(nb))
    for i,c in enumerate(d['cells']):
        if i in (0,1,2,3,4,5) or (nb.startswith('03') and i<8):
            print("=====",nb,i,c['cell_type'],c['metadata'].get('tags'))
            print(''.join(c['source'])[:3000])
            for o in c.get('outputs',[]):
                print('--OUT--', (''.join(o.get('text',''))  or str(o.get('data',{}).get('text/plain','')))[:1500])
EOF
```

```
===== 02_whole_brain.ipynb 0 markdown None
# Reproducing Bierlich et al. (2024): whole-brain analyses (notebook 2 of 4)

Paper: Bierlich et al. (2024), Human Brain Mapping, doi:10.1002/hbm.70052. Dataset: OSF project cw7n4, every
file pinned to its version and SHA-256 in `ips_fmri.MANIFEST` (all at version 1; project last modified
2026-11-05T08:54:19.121750; notebook 1 prints the full table and says why this version). Claims file:
`claims/bierlich-2024.yaml`, from the version of record and its Supporting Information.

| claim | status |
|---|---|
| wb-ips-modulation | tested here |
| wb-task-nonautistic-greater-mfg | tested here |
| wb-ips-no-group-difference | tested here |
| task-effect-pooled | tested here |
| wb-no-association-with-produced-ips | tested here |

The other claims are in notebooks 1, 3 and 4; the summary of all claims is at the end of notebook 4.
===== 02_whole_brain.ipynb 1 code None
import time, resource
import numpy as np, pandas as pd
[... 142 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "^def \|^    def " ips_fmri.py; grep -n -A30 "^def setup_design" ips_fmri.py | head -60; grep -n -A15 "^def observed_t" ips_fmri.py
```

```
571:def read_bytes(rel: str, tries: int = 10) -> bytes:
589:def file_info(rel: str) -> dict:
594:def read_csv(rel: str, **kw) -> pd.DataFrame:
598:def read_text(rel: str) -> str:
602:def read_nifti(rel: str) -> nib.Nifti1Image:
606:def paths(prefix: str) -> list[str]:
616:def subjects(model: str = "sync", cope: int = 1) -> list[str]:
622:def load_maps(model: str, kind: str, subs: list[str], workers: int = 2):
624:    def one(s):
638:def read_fsl_matrix(rel: str) -> np.ndarray:
643:def claim_seed(claim_id: str) -> int:
647:def vox_to_mni(ijk, affine) -> np.ndarray:
654:def t_one_sample(Y: np.ndarray, signs: np.ndarray | None = None) -> np.ndarray:
667:def t_two_group(Y: np.ndarray, g1: np.ndarray, Y2sum=None) -> np.ndarray:
689:def cluster_masses(vol: np.ndarray, thresh: float, excess: bool = False):
703:def _stat_chunk(P):
722:def _null_chunk(rows):
739:def setup_design(Y, mask, kind, x=None, Z=None):
758:def observed_t(st) -> np.ndarray:
769:def permutation_null(st, seed, n_perm=5000, signs=(1.0,), thresh=3.1, tfce=False,
[... 65 more lines not kept]
```

**Agent calls Bash**

```bash
grep -o '"[^"]*uptt[^"]*tstat[^"]*"' ips_fmri.py | sort -u; grep -o '"[^"]*ctrl[^"]*tstat[^"]*"' ips_fmri.py | sort -u | head; grep -n "^GROUP\|^SUBJ\|^DESIGN" ips_fmri.py
```

```
610:SUBJ = "Data/fMRI/subj-level-stat-maps/"
611:GROUP = "Data/fMRI/group-level-stat-maps/"
612:DESIGN = "Scripts/preproc_analysis/fMRIanalysis/group-level/"
```

**Agent calls Bash**

```bash
grep -n "MANIFEST" ips_fmri.py | head; grep -c "tstat" ips_fmri.py; grep "uptt" ips_fmri.py | head -30
```

```
11:Every file is streamed from OSF Storage at the version pinned in `MANIFEST` (taken from the
71:MANIFEST = [
566:_FILES = {m[0]: m for m in MANIFEST}
35
    ('Data/fMRI/group-level-stat-maps/exp/dyad-type/uptt/cope3/output-summary/ASD-TD/cluster-summary_corrp1.txt', 'https://osf.io/download/65c600c83280d80ce0a3afea/', 1, 125, 'a17392317c41223124eb3ba22cc3e7957dd894f7d7894d66004952ae53454dc4'),
    ('Data/fMRI/group-level-stat-maps/exp/dyad-type/uptt/cope3/output-summary/ASD-TD/randomise-output_local-max.txt', 'https://osf.io/download/65c600c935be200d6fa502b2/', 1, 27, '8a64a6a8a5f29b71c33f88f9c4440da4924dc71de6b67976a48736f0af8ba891'),
    ('Data/fMRI/group-level-stat-maps/exp/dyad-type/uptt/cope3/output-summary/ASD-TD/randomise_output_all.txt', 'https://osf.io/download/2hf3t/', 1, 97, '5f6bf965ef7ef5b230b14612da044542d486d4eaf6cc2b305a15e6021b31e3f0'),
    ('Data/fMRI/group-level-stat-maps/exp/dyad-type/uptt/cope3/output-summary/TD-ASD/cluster-summary_corrp1.txt', 'https://osf.io/download/65c600d535be200d68a5002b/', 1, 125, 'a17392317c41223124eb3ba22cc3e7957dd894f7d7894d66004952ae53454dc4'),
    ('Data/fMRI/group-level-stat-maps/exp/dyad-type/uptt/cope3/output-summary/TD-ASD/randomise-output_local-max.txt', 'https://osf.io/download/65c600d71a30ef0d5fc3406c/', 1, 27, '8a64a6a8a5f29b71c33f88f9c4440da4924dc71de6b67976a48736f0af8ba891'),
    ('Data/fMRI/group-level-stat-maps/exp/dyad-type/uptt/cope3/output-summary/TD-ASD/randomise_output_all.txt', 'https://osf.io/download/65c600d61a30ef0d68c33d19/', 1, 97, '5f6bf965ef7ef5b230b14612da044542d486d4eaf6cc2b305a15e6021b31e3f0'),
    ('Data/fMRI/group-level-stat-maps/exp/dyad-type/uptt/cope3/output_tfce_corrp_tstat1.nii.gz', 'https://osf.io/download/65c600a31a30ef0d5fc34050/', 1, 115950, '24f3e473ab9fb269235418376ffcf9752f3a705c8ce59587df321ec1269a62f4'),
    ('Data/fMRI/group-level-stat-maps/exp/dyad-type/uptt/cope3/output_tfce_corrp_tstat2.nii.gz', 'https://osf.io/download/65c600a19b32ca0da197f575/', 1, 111767, 'f312dc80
[... 22 more lines not kept]
```

**Agent calls Bash**

```bash
grep -o "Data/fMRI/group-level-stat-maps/[^']*output_tstat[^']*" ips_fmri.py | sort -u
```

```
Data/fMRI/group-level-stat-maps/ctrl/cope2/output_tstat1.nii.gz
Data/fMRI/group-level-stat-maps/exp/dyad-type/ostt/cope3/output_tstat1.nii.gz
Data/fMRI/group-level-stat-maps/exp/dyad-type/ostt/cope4/output_tstat1.nii.gz
Data/fMRI/group-level-stat-maps/exp/dyad-type/uptt/cope3/output_tstat1.nii.gz
Data/fMRI/group-level-stat-maps/exp/dyad-type/uptt/cope3/output_tstat2.nii.gz
Data/fMRI/group-level-stat-maps/exp/dyad-type/uptt/cope4/output_tstat1.nii.gz
Data/fMRI/group-level-stat-maps/exp/dyad-type/uptt/cope4/output_tstat2.nii.gz
Data/fMRI/group-level-stat-maps/exp/sync/ostt/cope1/output_tstat1.nii.gz
Data/fMRI/group-level-stat-maps/exp/sync/uptt/cope1/output_tstat1.nii.gz
Data/fMRI/group-level-stat-maps/exp/sync/uptt/cope1/output_tstat2.nii.gz
Data/fMRI/group-level-stat-maps/exp/sync/uptt/cope2/output_tstat1.nii.gz
Data/fMRI/group-level-stat-maps/exp/sync/uptt/cope2/output_tstat2.nii.gz
Data/fMRI/group-level-stat-maps/hyp/ostt/cope1/output_tstat1.nii.gz
Data/fMRI/group-level-stat-maps/hyp/uptt/cope1/output_tstat1.nii.gz
Data/fMRI/group-level-stat-maps/hyp/uptt/cope1/output_tstat2.nii.gz
Data/fMRI/group-level-stat-maps/hyp/uptt/cope2/output_tstat1.nii.gz
Data/fMRI/group-level-stat-maps/hyp/uptt/cope2/output_tstat2.nii.gz
```

**Agent calls Bash**

```bash
cd entries/bierlich-2024; time python - <<'EOF'
import numpy as np, ips_fmri as H
subs = H.subjects("sync", 1)
X = H.read_fsl_matrix(H.DESIGN + "exp/sync/sync.mat")
M, _ = H.load_maps("sync", "subj-masks", subs)
for cope in ["cope1","cope2"]:
    C, _ = H.load_maps("sync", cope, subs)
    nz = (C != 0).any(0); m = (M[0] > 0) & nz
    st = H.setup_design(C.reshape(51, -1)[:, m.ravel()].astype(float), m, "fl", x=X[:, 0])
    t = H.observed_t(st)
    for k, sg in [(1, 1), (2, -1)]:
        dep = np.asarray(H.read_nifti(H.GROUP + f"exp/sync/uptt/{cope}/output_tstat{k}.nii.gz").dataobj)
        print(cope, k, float(np.abs(sg*t - dep)[m].max()), bool(((dep!=0)==m).all()))
EOF
```

```
Exit code 1
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
ModuleNotFoundError: No module named 'numpy'

real	0m0.018s
user	0m0.013s
sys	0m0.005s
```

**Agent calls Bash**

```bash
cd  sed -n 1,80p tools/entry.py | grep -n -i "venv\|python\|uv" | head; ls -a; ls .venv* 2>/dev/null | head
```

```
3:    python tools/entry.py lock  entries/<name>   # pin the environment
4:    python tools/entry.py check entries/<name>   # validate metadata and conventions
5:    python tools/entry.py check entries/*/       # the same for every entry, in one process
6:    python tools/entry.py run   entries/<name>   # execute every notebook from a clean environment
7:    python tools/entry.py all   entries/<name>   # check, then run
8:    python tools/entry.py handover entries/<name> # the verifier's package, from the executed copies
41:Requires `uv` on PATH, and `pyyaml`, `jsonschema` and `nbformat` to run this
66:PYTHON_VERSION = "3.13"
74:READS_A_FIGURE = re.compile(r"""(imread|Image\.open|IPython\.display\.Image|display\.Image)\s*\(""")
.
..
.bash_profile
.bashrc
.claude
.env
.env.development
.env.development.local
.env.local
.env.production
.env.production.local
[... 48 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/bierlich-2024; cat > $TMPDIR/t2.py <<'EOF'
import numpy as np, ips_fmri as H
subs = H.subjects("sync", 1)
X = H.read_fsl_matrix(H.DESIGN + "exp/sync/sync.mat")
M, _ = H.load_maps("sync", "subj-masks", subs)
for cope in ["cope1","cope2"]:
    C, _ = H.load_maps("sync", cope, subs)
    nz = (C != 0).any(0); m = (M[0] > 0) & nz
    st = H.setup_design(C.reshape(51, -1)[:, m.ravel()].astype(float), m, "fl", x=X[:, 0])
    t = H.observed_t(st)
    for k, sg in [(1, 1), (2, -1)]:
        dep = np.asarray(H.read_nifti(H.GROUP + f"exp/sync/uptt/{cope}/output_tstat{k}.nii.gz").dataobj)
        print(cope, k, float(np.abs(sg*t - dep)[m].max()), bool(((dep!=0)==m).all()))
EOF
time uv run --python 3.13 --with-requirements requirements.lock.txt python $TMPDIR/t2.py
```

```
Exit code 1
Downloading scipy (33.7MiB)
Downloading matplotlib (9.4MiB)
Downloading jax (3.5MiB)
Downloading pandas (11.4MiB)
Downloading aiohttp (1.8MiB)
Downloading scikit-learn (9.1MiB)
Downloading statsmodels (11.5MiB)
Downloading llvmlite (56.9MiB)
Downloading numpy (15.0MiB)
Downloading pillow (6.8MiB)
Downloading fonttools (6.4MiB)
Downloading kiwisolver (1.4MiB)
Downloading numba (3.7MiB)
Downloading xarray (1.5MiB)
Downloading jaxlib (79.5MiB)
Downloading nibabel (3.2MiB)
 Downloaded kiwisolver
 Downloaded xarray
 Downloaded aiohttp
[... 22 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/bierlich-2024; time PYTHONPATH=. uv run --python 3.13 --with-requirements requirements.lock.txt python $TMPDIR/t2.py 2>&1 | tail -8
```

```
cope1 1 1.34568868936924e-07 True
cope1 2 1.34568868936924e-07 True
cope2 1 2.3704139895386334e-07 True
cope2 2 2.3704139895386334e-07 True

real	2m28.124s
user	0m5.558s
sys	0m0.620s
```

**Agent calls Bash**

```bash
grep -n -o ".\{200\}\(1e-6\|Monte Carlo\|companion studies\|both hemispheres\|225763\|12 to 27\|51 analysed\).\{200\}" *.ipynb README.md ../../attempts/bierlich-2024-01.yaml | cut -c1-600
```

```
(Bash completed with no output)
```

**Agent calls Bash**

```bash
cat > $TMPDIR/md.py <<'EOF'
import json,sys,re
pat=re.compile(sys.argv[1])
for nb in ["01_sample_roi_ratings.ipynb","02_whole_brain.ipynb","03_dyad_composition.ipynb","04_tfce_summary.ipynb"]:
    d=json.load(open(nb))
    for i,c in enumerate(d['cells']):
        s=''.join(c['source'])
        if pat.search(s):
            print("=====",nb,i,c['cell_type'],c['metadata'].get('tags'))
            for m in pat.finditer(s):
                print("  ...", s[max(0,m.start()-300):m.end()+300].replace("\n"," "))
EOF
python3 $TMPDIR/md.py "1e-6|Monte Carlo|companion stud|both hemispheres|225763|12 to 27|51 analysed|within 0\.0"
```

```
===== 01_sample_roi_ratings.ipynb 0 markdown None
  ... ery file the four notebooks read.  Claims file: `claims/bierlich-2024.yaml`, written from the version of record (Europe PMC PMC11502411) and the Supporting Information (Data S1), with the paper's scripts on OSF.  What the project holds for this paper: the FSL FEAT subject-level contrast maps of the 51 analysed participants (IPS model cope1 to cope3, dyad-composition model cope3 and cope4) and their brain masks, on the 2 mm MNI152NLin6Asym grid; the paper's group-level design files and ROI mask; the deposited randomise outputs; the preprocessed naturalness ratings; group summary tables of the structural c
  ... e3, dyad-composition model cope3 and cope4) and their brain masks, on the 2 mm MNI152NLin6Asym grid; the paper's group-level design files and ROI mask; the deposited randomise outputs; the preprocessed naturalness ratings; group summary tables of the structural comparison; and, in the folder of the companion study (Bierlich, Scheel, et al.), each participant's produced IPS in the conversation task. No demographic, questionnaire or raw MRI data are deposited.  | claim | notebook | status | |---|---|---| | sample-analysed | 1 | tested | | table1-groups-matched-age-iq | 1 | blocked (data_missing) | | table1-gr
===== 01_sample_roi_ratings.ipynb 9 code ['finding-no-demographics']
  ... # No demographic or questionnaire variables are deposited for this paper: the paper folder's files and columns. print(H.read_text("Data/README.txt")) print("ratings columns:", list(H.read_csv(H.RATINGS_CSV).columns)) conv = H.read_csv(H.CONVERSATION_CSV) print("companion study (conversation task) columns:", list(conv.columns)) # The companion "social reciprocity" study's behavioural files (same participants) hold no demographics either. for f in ["Neural processing of social reciprocity in autism/Data/behavioral/rapport_preprocessed.csv",           "Neural processing of
===== 01_sample_roi_ratings.ipynb 13 markdown None
  ... ps
[... 25 more lines not kept]
```

**Agent calls Bash**

```bash
ls ../../executed/bierlich-2024/; cat > $TMPDIR/out.py <<'EOF'
import json,sys
nb=sys.argv[1]; cells=[int(x) for x in sys.argv[2].split(',')]
d=json.load(open(nb))
for i in cells:
    c=d['cells'][i]
    print("=====",i,c['cell_type'],c['metadata'].get('tags'))
    print(''.join(c['source'])[:4000])
    for o in c.get('outputs',[]):
        print('--OUT--', (''.join(o.get('text',''))  or ''.join(o.get('data',{}).get('text/plain','')))[:6000])
EOF
python3 $TMPDIR/out.py ../../executed/bierlich-2024/01_sample_roi_ratings.ipynb 30,31
```

```
01_sample_roi_ratings.ipynb
02_whole_brain.ipynb
03_dyad_composition.ipynb
04_tfce_summary.ipynb
result.json
===== 30 code ['check-deposited-p']
for name, Y_, kind, kw, res_, t_, dep in [
        ("ROI one-sample cope1 (roi-ips-modulation)", Yroi, "signflip", {}, res, t_roi1, "hyp/ostt/cope1/output_clusterm_corrp_tstat1.nii.gz"),
        ("ROI TD-ASD cope2 (roi-task-nonautistic-greater)", Yroi2, "fl", {"x": X[:, 0]}, res_c2, t_c2, "hyp/uptt/cope2/output_clusterm_corrp_tstat1.nii.gz")]:
    sd = sorted({s for s, _ in res_})[0]
    nx = H.permutation_null(H.setup_design(Y_, mroi, kind, **kw), sd, excess=True)[:, 0]
    cmp = H.compare_deposited(t_, mroi, res_[(sd, 1.0)]["null"], H.GROUP + dep, aff, nx)
    print(name); print(cmp.to_string())
    for c in ["p_sum_t", "p_excess"]:
        print(f"   largest |{c} - p_deposited|: {(cmp[c] - cmp.p_deposited).abs().max():.4f}; "
              f"same side of 0.05 as the deposited p: {int(((cmp[c] < 0.05) == (cmp.p_deposited < 0.05)).sum())} of {len(cmp)}")
    if "uptt" in dep:
        print(H.read_text(H.GROUP + "hyp/uptt/cope2/output-summary/TD-ASD/cluster-summary_corrp1.txt"))
    else:
        print(H.read_text(H.GROUP + "hyp/ostt/cope1/group-mean_output-summary/cluster-summary_corrp1.txt"))
[... 69 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/out.py ../../executed/bierlich-2024/02_whole_brain.ipynb 19,20 | grep -v "^\s*[0-9]*\s*[0-9]*\s*0\.\|Cluster Index" | head -60; python3 $TMPDIR/out.py ../../executed/bierlich-2024/02_whole_brain.ipynb 19 | grep -A30 "TD-ASD" | head -30
```

```
===== 19 code ['check-deposited-p']
for name, Y_, m_, kind, kw, res_, t_, dep, summ in [
        ("whole-brain one-sample cope1 (wb-ips-modulation)", Y1, nz1, "signflip", {}, res, t1, "exp/sync/ostt/cope1/output_clusterm_corrp_tstat1.nii.gz",
         "exp/sync/ostt/cope1/group-mean_output-summary/cluster-summary_corrp1.txt"),
        ("whole-brain TD-ASD cope2 (wb-task-nonautistic-greater-mfg)", Y2, mw, "fl", {"x": X[:, 0]}, res2, t2, "exp/sync/uptt/cope2/output_clusterm_corrp_tstat1.nii.gz",
         "exp/sync/uptt/cope2/output-summary/TD-ASD/cluster-summary_corrp1.txt"),
        ("whole-brain one-sample cope2 (task-effect-pooled)", Yc, nz2, "signflip", {}, resc, tc, "ctrl/cope2/output_clusterm_corrp_tstat1.nii.gz",
         "ctrl/cope2/group-mean_output-summary/cluster-summary_corrp1.txt")]:
    sd = sorted({s for s, _ in res_})[0]
    nx = H.permutation_null(H.setup_design(Y_, m_, kind, **kw), sd, excess=True)[:, 0]
    cmp = H.compare_deposited(t_, m_, res_[(sd, 1.0)]["null"], H.GROUP + dep, aff, nx)
    print(name); print(cmp.head(25).to_string())
    for c in ["p_sum_t", "p_excess"]:
        print(f"   largest |{c} - p_deposited|: {(cmp[c] - cmp.p_deposited).abs().max():.4f}; "
              f"same side of 0.05 as the deposited p: {int(((cmp[c] < 0.05) == (cmp.p_deposited < 0.05)).sum())} of {len(cmp)}")
    print("deposited cluster summary:"); print(H.read_text(H.GROUP + summ))
--OUT-- whole-brain one-sample cope1 (wb-ips-modulation)
    size  max_t        peak_mni  p_sum_t  p_excess  p_deposited
0   2142   5.95    (46, -68, 6)   0.0008    0.0004       0.0020
1   1862   5.43    (42, 16, 28)   0.0012    0.0008       0.0020
[... 70 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/out.py ../../executed/bierlich-2024/01_sample_roi_ratings.ipynb 6,8,9; python3 $TMPDIR/out.py ../../executed/bierlich-2024/04_tfce_summary.ipynb 3
```

```
===== 6 code ['sanity']
Yroi = C1.reshape(51, -1)[:, (roi & nz1).ravel()].astype(float)
checks = []
for rel, cope, mask, kind in [("hyp/ostt/cope1/output_tstat1.nii.gz", C1, roi & nz1, "signflip"),
                              ("hyp/uptt/cope1/output_tstat1.nii.gz", C1, roi & nz1, "fl"),
                              ("hyp/uptt/cope2/output_tstat1.nii.gz", C2, roi & nz1, "fl"),
                              ("exp/sync/ostt/cope1/output_tstat1.nii.gz", C1, nz1, "signflip"),
                              ("ctrl/cope2/output_tstat1.nii.gz", C2, (C2 != 0).any(0), "signflip")]:
    Y = cope.reshape(51, -1)[:, mask.ravel()].astype(float)
    t = H.observed_t(H.setup_design(Y, mask, kind, x=X[:, 0]))
    dep = np.asarray(H.read_nifti(H.GROUP + rel).dataobj)
    checks.append({"deposited": rel, "voxels": int(mask.sum()), "max_abs_diff": float(np.abs(t - dep)[mask].max()),
                   "max_t_here": round(float(t[mask].max()), 3), "max_t_deposited": round(float(dep.max()), 3)})
print(pd.DataFrame(checks).to_string())
--OUT--                                   deposited  voxels  max_abs_diff  max_t_here  max_t_deposited
0       hyp/ostt/cope1/output_tstat1.nii.gz   54075  2.383509e-07       5.946            5.946
1       hyp/uptt/cope1/output_tstat1.nii.gz   54075  1.189702e-07       3.094            3.094
2       hyp/uptt/cope2/output_tstat1.nii.gz   54075  2.370414e-07       5.077            5.077
3  exp/sync/ostt/cope1/output_tstat1.nii.gz  273614  2.383509e-07       6.290            6.290
4           ctrl/cope2/output_tstat1.nii.gz  273614  9.456674e-07      15.156           15.156
[... 53 more lines not kept]
```

**Agent calls Bash**

```bash
grep -o "('[^']*\.\(csv\|tsv\|txt\|xlsx\|rds\|RData\|sav\)'" ips_fmri.py | grep -v "group-level-stat-maps" | head -50; grep -n "^def paths" -A10 ips_fmri.py
```

```
('Attenuated behavioral interpersonal synchrony in autistic adults is not explained by perception of timing/data-for-analysis.csv'
('Neural processing of social reciprocity in autism/Data/behavioral/rapport_preprocessed.csv'
('Neural processing of social reciprocity in autism/Data/behavioral/perceived-synchrony_preprocessed.csv'
('Data/behavioral/mod_full_IDint.rds'
('Data/README.txt'
('Data/behavioral/obs_rating_preprocessed.csv'
('Scripts/preproc_analysis/behav/README.txt'
('Scripts/preproc_analysis/behav/obs_stim_sync_values.csv'
('Supplementary Data File/S5_supplfile_grey-matter.csv'
('Supplementary Data File/S5_supplfile_white-matter.csv'
606:def paths(prefix: str) -> list[str]:
607-    return sorted(p for p in _FILES if p.startswith(prefix))
608-
609-
610-SUBJ = "Data/fMRI/subj-level-stat-maps/"
611-GROUP = "Data/fMRI/group-level-stat-maps/"
612-DESIGN = "Scripts/preproc_analysis/fMRIanalysis/group-level/"
613-ROI_MASK = DESIGN + "hyp/OBS_anat-mask_AON+occip-temp.nii.gz"
614-
615-
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; grep -n "def compare_deposited" -A28 ips_fmri.py
```

```
Mon Dec 21 14:24:40 UTC 2026
1057:def compare_deposited(t, mask, null, deposited_corrp, affine, null_excess=None, thresh=3.1,
1058-                      min_size=10):
1059-    """Per cluster of t > thresh (26-connected, at least min_size voxels): size, maximum t and
1060-    its MNI coordinate, the corrected p here (sum of t; null from run_test), the corrected p
1061-    with the mass as the sum of t - thresh (null_excess, when given), and the p of randomise's
1062-    deposited map (output_clusterm_corrp_tstat*, which holds 1 - p; the largest value in the
1063-    cluster). randomise drew its own permutations, so its p differs from these by Monte Carlo
1064-    error, about 0.003 at p = 0.05 with 5000 permutations."""
1065-    dep = np.asarray(read_nifti(deposited_corrp).dataobj, dtype=float)
1066-    vol = np.where(mask, t, 0.0)
1067-    lab, mass = cluster_masses(vol, thresh)
1068-    _, mass_x = cluster_masses(vol, thresh, excess=True)
1069-    rows = []
1070-    for k in range(1, len(mass) + 1):
1071-        vox = lab == k
1072-        if vox.sum() < min_size:
1073-            continue
1074-        peak = np.unravel_index(np.argmax(np.where(vox, t, -np.inf)), t.shape)
1075-        r = {"size": int(vox.sum()), "max_t": round(float(t[peak]), 2),
[... 10 more lines not kept]
```

**Agent**

Now the notebook edits: extra prints in the check cells, the new two-group t-map checks in NB2 and NB3.

**Agent calls Bash**

```bash
cat > $TMPDIR/edit.py <<'EOF'
import json
def load(nb): return json.load(open(nb))
def save(nb,d): json.dump(d,open(nb,'w'),indent=1,ensure_ascii=False); open(nb,'a').write("\n")
def src(c): return ''.join(c['source'])
def setsrc(c,s):
    lines=s.split('\n'); c['source']=[l+'\n' for l in lines[:-1]]+[lines[-1]]

extra = '''    near = cmp.p_deposited < 0.1
    print(f"   p_sum_t - p_deposited: largest |difference| {(cmp.p_sum_t - cmp.p_deposited)[near].abs().max():.4f} where the deposited p < 0.1, "
          f"{(cmp.p_sum_t - cmp.p_deposited)[~near].abs().max() if (~near).any() else float('nan'):.4f} where it is 0.1 or more; "
          f"p here higher than deposited in {int((cmp.p_sum_t > cmp.p_deposited).sum())} of {len(cmp)}")
'''
for nb,i in [("01_sample_roi_ratings.ipynb",30),("02_whole_brain.ipynb",19)]:
    d=load(nb); c=d['cells'][i]; s=src(c)
    anchor='              f"same side of 0.05 as the deposited p: {int(((cmp[c] < 0.05) == (cmp.p_deposited < 0.05)).sum())} of {len(cmp)}")\n'
    assert anchor in s and 'near =' not in s
    s=s.replace(anchor, anchor+extra,1); setsrc(c,s); c['outputs']=[]; c['execution_count']=None
    save(nb,d)

# NB2: two-group t maps against the deposited ones
d=load("02_whole_brain.ipynb")
assert d['cells'][4]['metadata'].get('tags')==['finding-wb-mask-first-volume']
new={"cell_type":"code","execution_count":None,"id":"check-two-group-t","metadata":{"tags":["sanity"]},"outputs":[],"source":[]}
setsrc(new,'''# The whole-brain two-group t maps (TD-ASD as tstat1, ASD-TD as tstat2) against the paper's deposited randomise t maps.
for name, C_, nz_ in [("cope1", C1, nz1), ("cope2", C2, nz2)]:
    m_ = m04 & nz_
    t_ = H.observed_t(H.setup_design(C_.reshape(51, -1)[:, m_.ravel()].astype(float), m_, "fl", x=X[:, 0]))
    for k, sg in [(1, 1.0), (2, -1.0)]:
        dep = np.asarray(H.read_nifti(H.GROUP + f"exp/sync/uptt/{name}/output_tstat{k}.nii.gz").dataobj)
        print(f"exp/sync/uptt/{name}/output_tstat{k}: extent equal {bool(((dep != 0) == m_).all())} | "
              f"max abs difference {float(np.abs(sg * t_ - dep)[m_].max()):.2e}")''')
if not any(c.get('id')=="check-two-group-t" for c in d['cells']):
    d['cells'].insert(5,new)
save("02_whole_brain.ipynb",d)

# NB3: dyad two-group t maps
d=load("03_dyad_composition.ipynb"); c=d['cells'][3]; s=src(c)
add='''
st2 = H.setup_design(D3.reshape(51, -1)[:, m04.ravel()].astype(float), m04, "fl", x=X[:, 0])
t2 = H.observed_t(st2)
for rel, sg in [("exp/dyad-type/uptt/cope3/output_tstat1.nii.gz", 1.0), ("exp/dyad-type/uptt/cope3/output_tstat2.nii.gz", -1.0),
                ("exp/dyad-type/uptt/cope4/output_tstat1.nii.gz", -1.0), ("exp/dyad-type/uptt/cope4/output_tstat2.nii.gz", 1.0)]:
    dep = np.asarray(H.read_nifti(H.GROUP + rel).dataobj)
    print(f"two-group t of cope3 (sign {sg:+.0f}) against the deposited {rel}, max abs difference: {float(np.abs(sg * t2 - dep)[m04].max()):.2e}")
dep = np.asarray(H.read_nifti(H.GROUP + "exp/dyad-type/ostt/cope4/output_tstat1.nii.gz").dataobj)
print("one-sample t of cope3, negated, against the deposited cope4 t map, max abs difference:", float(np.abs(-H.observed_t(st) - dep)[nz3].max()))'''
if 'st2 =' not in s:
    s=s+add; setsrc(c,s); c['outputs']=[]; c['execution_count']=None
save("03_dyad_composition.ipynb",d)
EOF
python3 $TMPDIR/edit.py && git diff --stat
```

```
entries/bierlich-2024/01_sample_roi_ratings.ipynb |  4 ++++
 entries/bierlich-2024/02_whole_brain.ipynb        | 25 +++++++++++++++++++++++
 entries/bierlich-2024/03_dyad_composition.ipynb   | 10 ++++++++-
 3 files changed, 38 insertions(+), 1 deletion(-)
```

**Agent calls Bash**

```bash
python3 - > $TMPDIR/nb3.py <<'EOF'
import json
d=json.load(open("03_dyad_composition.ipynb"))
print(''.join(d['cells'][1]['source'])); print(''.join(d['cells'][3]['source']))
EOF
time PYTHONPATH=. uv run --python 3.13 --with-requirements requirements.lock.txt python $TMPDIR/nb3.py 2>&1 | tail -12
```

```
... and the other cope and mask files, all version 1 (MANIFEST)
cope3 (51, 91, 109, 91) -1544.581298828125 1538.701416015625 | cope4 -1538.701416015625 1544.581298828125
cope4 = -cope3 in every voxel: True | max |cope3 + cope4|: 0.0
dyad-type.mat TD rows 25 ASD rows 26 | same as sync.mat: True
deposited exp/dyad-type/ostt/cope3/output_tstat1.nii.gz: 273614 voxels, equal to the mask here: True
deposited exp/dyad-type/uptt/cope3/output_tstat1.nii.gz: 225763 voxels, equal to the mask here: True
one-sample t of cope3 against the deposited t map, max abs difference: 2.3809593674428697e-07
two-group t of cope3 (sign +1) against the deposited exp/dyad-type/uptt/cope3/output_tstat1.nii.gz, max abs difference: 2.14e-07
two-group t of cope3 (sign -1) against the deposited exp/dyad-type/uptt/cope3/output_tstat2.nii.gz, max abs difference: 2.14e-07
two-group t of cope3 (sign -1) against the deposited exp/dyad-type/uptt/cope4/output_tstat1.nii.gz, max abs difference: 2.14e-07
two-group t of cope3 (sign +1) against the deposited exp/dyad-type/uptt/cope4/output_tstat2.nii.gz, max abs difference: 2.14e-07
one-sample t of cope3, negated, against the deposited cope4 t map, max abs difference: 2.3809593674428697e-07

real	3m0.996s
user	0m4.357s
sys	0m0.610s
```

**Agent calls Bash**

```bash
cat > $TMPDIR/p.py <<'EOF'
import json,re
for nb,i in [("01_sample_roi_ratings.ipynb",30),("02_whole_brain.ipynb",19)]:
    d=json.load(open("../../executed/bierlich-2024/"+nb))
    for o in d['cells'][i]['outputs']:
        t=''.join(o.get('text',''))
        if 'p_sum_t' not in t: continue
        name=t.splitlines()[0]
        rows=[l.split() for l in t.splitlines() if re.match(r'^\s*\d+\s+\d+\s+[\d.]+\s+\(',l)]
        rows=[(float(r[-3]),float(r[-1])) for r in rows]
        near=[abs(a-b) for a,b in rows if b<0.1]; far=[abs(a-b) for a,b in rows if b>=0.1]
        print(name, len(rows), "near max %.4f"%max(near), "far max %.4f"%(max(far) if far else float('nan')), "higher", sum(a>b for a,b in rows), "lower", sum(a<b for a,b in rows))
EOF
python3 $TMPDIR/p.py
```

```
ROI one-sample cope1 (roi-ips-modulation) 22 near max 0.0056 far max 0.0162 higher 19 lower 2
ROI TD-ASD cope2 (roi-task-nonautistic-greater) 10 near max 0.0076 far max 0.0062 higher 10 lower 0
whole-brain one-sample cope1 (wb-ips-modulation) 25 near max 0.0028 far max 0.0214 higher 20 lower 5
whole-brain TD-ASD cope2 (wb-task-nonautistic-greater-mfg) 21 near max 0.0040 far max 0.0314 higher 21 lower 0
whole-brain one-sample cope2 (task-effect-pooled) 10 near max 0.0026 far max 0.0128 higher 7 lower 3
```

**Agent calls Bash**

```bash
python3 - <<'EOF'
import json
for nb,i in [("02_whole_brain.ipynb",21),("04_tfce_summary.ipynb",8)]:
    d=json.load(open(nb)); print("=====",nb,i); print(''.join(d['cells'][i]['source']))
EOF
```

```
===== 02_whole_brain.ipynb 21
**Check result.** With the cluster mass as the sum of t, the corrected p of every cluster is within 0.022 of
the paper's deposited map for the whole-brain IPS test (43 clusters), within 0.032 for the whole-brain task TD-ASD
test (21 clusters) and within 0.013 for the pooled task test (10 clusters), and every cluster falls on the same side
of 0.05 as in the deposited map. With the mass as the sum of t - 3.1 the differences reach 0.21, 0.18 and 0.10,
and one cluster of the pooled task test (89 voxels, t 6.85) would become significant (p 0.028; deposited 0.090).
The right MFG cluster has p 0.046 here and 0.045 in the deposited map; the 180-voxel cluster that one seed makes
significant has p 0.052 under the claim's seed and 0.052 in the deposited map. The deposited cluster summaries
list the same nine, one and five clusters, with the same sizes.
===== 04_tfce_summary.ipynb 8
## Summary

| claim | outcome | notes |
|---|---|---|
| sample-analysed | reproduced | 26 autistic, 25 non-autistic; sex not deposited |
| table1-groups-matched-age-iq | blocked, data_missing | age, CFT-20-R, MWT-B not deposited |
| table1-groups-differ-aq-adc | blocked, data_missing | AQ not deposited (ADC is, in the companion study's file) |
| roi-ips-modulation | reproduced | 10 of 10 clusters, same sizes and peaks |
| roi-ips-no-group-difference | reproduced | no cluster either way |
| roi-task-nonautistic-greater | reproduced | 3 right-hemisphere clusters, same sizes |
[... 30 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'EOF'
import json
nb="01_sample_roi_ratings.ipynb"
d=json.load(open(nb)); c=d['cells'][6]; s=''.join(c['source'])
old_list='''for rel, cope, mask, kind in [("hyp/ostt/cope1/output_tstat1.nii.gz", C1, roi & nz1, "signflip"),
                              ("hyp/uptt/cope1/output_tstat1.nii.gz", C1, roi & nz1, "fl"),
                              ("hyp/uptt/cope2/output_tstat1.nii.gz", C2, roi & nz1, "fl"),
                              ("exp/sync/ostt/cope1/output_tstat1.nii.gz", C1, nz1, "signflip"),
                              ("ctrl/cope2/output_tstat1.nii.gz", C2, (C2 != 0).any(0), "signflip")]:'''
new_list='''for rel, cope, mask, kind, sg in [("hyp/ostt/cope1/output_tstat1.nii.gz", C1, roi & nz1, "signflip", 1.0),
                                  ("hyp/uptt/cope1/output_tstat1.nii.gz", C1, roi & nz1, "fl", 1.0),
                                  ("hyp/uptt/cope1/output_tstat2.nii.gz", C1, roi & nz1, "fl", -1.0),
                                  ("hyp/uptt/cope2/output_tstat1.nii.gz", C2, roi & nz1, "fl", 1.0),
                                  ("hyp/uptt/cope2/output_tstat2.nii.gz", C2, roi & nz1, "fl", -1.0),
                                  ("exp/sync/ostt/cope1/output_tstat1.nii.gz", C1, nz1, "signflip", 1.0),
                                  ("ctrl/cope2/output_tstat1.nii.gz", C2, (C2 != 0).any(0), "signflip", 1.0)]:'''
assert old_list in s
s=s.replace(old_list,new_list)
old2='''    t = H.observed_t(H.setup_design(Y, mask, kind, x=X[:, 0]))'''
assert old2 in s
s=s.replace(old2, old2+" * sg")
lines=s.split('\n'); c['source']=[l+'\n' for l in lines[:-1]]+[lines[-1]]
json.dump(d,open(nb,'w'),indent=1,ensure_ascii=False); open(nb,'a').write("\n")
print(s)
EOF
git diff --stat
```

```
Yroi = C1.reshape(51, -1)[:, (roi & nz1).ravel()].astype(float)
checks = []
for rel, cope, mask, kind, sg in [("hyp/ostt/cope1/output_tstat1.nii.gz", C1, roi & nz1, "signflip", 1.0),
                                  ("hyp/uptt/cope1/output_tstat1.nii.gz", C1, roi & nz1, "fl", 1.0),
                                  ("hyp/uptt/cope1/output_tstat2.nii.gz", C1, roi & nz1, "fl", -1.0),
                                  ("hyp/uptt/cope2/output_tstat1.nii.gz", C2, roi & nz1, "fl", 1.0),
                                  ("hyp/uptt/cope2/output_tstat2.nii.gz", C2, roi & nz1, "fl", -1.0),
                                  ("exp/sync/ostt/cope1/output_tstat1.nii.gz", C1, nz1, "signflip", 1.0),
                                  ("ctrl/cope2/output_tstat1.nii.gz", C2, (C2 != 0).any(0), "signflip", 1.0)]:
    Y = cope.reshape(51, -1)[:, mask.ravel()].astype(float)
    t = H.observed_t(H.setup_design(Y, mask, kind, x=X[:, 0])) * sg
    dep = np.asarray(H.read_nifti(H.GROUP + rel).dataobj)
    checks.append({"deposited": rel, "voxels": int(mask.sum()), "max_abs_diff": float(np.abs(t - dep)[mask].max()),
                   "max_t_here": round(float(t[mask].max()), 3), "max_t_deposited": round(float(dep.max()), 3)})
print(pd.DataFrame(checks).to_string())
 entries/bierlich-2024/01_sample_roi_ratings.ipynb | 18 ++++++++++------
 entries/bierlich-2024/02_whole_brain.ipynb        | 25 +++++++++++++++++++++++
 entries/bierlich-2024/03_dyad_composition.ipynb   | 10 ++++++++-
 3 files changed, 46 insertions(+), 7 deletions(-)
```

**Agent calls Bash**

```bash
python3 - <<'EOF'
import json
def edit(nb,i,old,new):
    d=json.load(open(nb)); c=d['cells'][i]; s=''.join(c['source'])
    assert s.count(old)==1,(nb,i,old)
    s=s.replace(old,new); lines=s.split('\n'); c['source']=[l+'\n' for l in lines[:-1]]+[lines[-1]]
    json.dump(d,open(nb,'w'),indent=1,ensure_ascii=False); open(nb,'a').write("\n")
edit("01_sample_roi_ratings.ipynb",31,"randomise's own run. The deposited cluster summaries",
 "randomise's own run. Where the deposited p is below 0.1 the sum of t is within 0.006 (ROI IPS) and 0.008 (ROI task)\nof it; at larger p the difference reaches 0.016, beyond the Monte Carlo error, and the p here is higher than the\ndeposited p for 19 of 22 and 10 of 10 clusters. No cluster changes side of 0.05. The deposited cluster summaries")
edit("02_whole_brain.ipynb",21,"the paper's deposited map for the whole-brain IPS test (43 clusters), within 0.032 for the whole-brain task TD-ASD\ntest (21 clusters) and within 0.013 for the pooled task test (10 clusters), and every cluster falls on the same side\nof 0.05 as in the deposited map.",
 "the paper's deposited map for the whole-brain IPS test (43 clusters), within 0.032 for the whole-brain task TD-ASD\ntest (21 clusters) and within 0.013 for the pooled task test (10 clusters), and every cluster falls on the same side\nof 0.05 as in the deposited map. Where the deposited p is below 0.1 the differences are at most 0.003, 0.004 and\n0.003; at p 0.1 to 0.5 they reach 0.021, 0.031 and 0.013 (for example 0.4842 against 0.4528 in the TD-ASD test),\nabout three times the Monte Carlo error, and the p here is higher than the deposited p for most clusters (counts\nprinted above). No conclusion depends on a cluster with p above 0.1.")
edit("04_tfce_summary.ipynb",8,"the group t maps equal the deposited randomise t maps to within 1e-6, so only the\npermutation draws differ.",
 "all 17 group t maps the paper deposited (notebooks 1 to 4, cells `sanity`)\nequal the recomputed ones to within 1e-6, so the inputs and designs are the paper's. The corrected cluster p are\nwithin 0.008 of the paper's deposited corrected-p maps where those are below 0.1, and within 0.031 above it, the p\nhere mostly the higher; every cluster falls on the same side of 0.05.")
EOF
git diff --stat
```

```
entries/bierlich-2024/01_sample_roi_ratings.ipynb | 22 +++++++++++------
 entries/bierlich-2024/02_whole_brain.ipynb        | 30 ++++++++++++++++++++++-
 entries/bierlich-2024/03_dyad_composition.ipynb   | 10 +++++++-
 entries/bierlich-2024/04_tfce_summary.ipynb       |  6 +++--
 4 files changed, 57 insertions(+), 11 deletions(-)
```

**Agent calls Bash**

```bash
cd ../..; grep -n -i "kept\|stale\|fingerprint\|hash" tools/entry.py | head -30
```

```
31:a hash of everything the run read (`hash` prints it) and of each executed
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
621:        if stamp["hash"] != entry_hash(entry_dir) or time.time() - stamp["finished"] > REUSE_DAYS * 86400:
626:            if not r["ok"] or r["seconds"] > max_minutes * 60 or file_hash(output_dir / r["notebook"]) != r["sha256"]:
640:        print(f"reused the executed copies of {when}: nothing the run reads has changed since (hash "
641:              f"{stamp['hash'][:12]}). Nothing was executed and no environment was built; --fresh runs it again.")
683:            "entry": entry["name"], "hash": entry_hash(entry_dir), "finished": round(time.time()),
[... 7 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/bierlich-2024; python3 - <<'EOF'
p="README.md"; s=open(p).read()
reps=[("""For the 51 analysed participants it holds the
subject-level FSL contrast maps, the paper's group-level design files, ROI mask and randomise outputs,
and the naturalness ratings.""","""It holds the subject-level FSL contrast maps of the 51
analysed participants, the paper's group-level design files, ROI mask and randomise outputs, and the
naturalness ratings of 59 participants (the 51 and 8 the paper excluded)."""),
("""The recomputed group t maps equal the paper's deposited randomise t maps to within 1e-6, so the
subject maps, their order and the group labels are those the paper used.""","""The recomputed group t maps equal all 17 of the paper's deposited randomise t maps (one-sample and
two-group, ROI, whole brain and dyad composition) to within 1e-6, so the subject maps, their order and
the group labels are those the paper used."""),
("Each notebook takes 12 to 27 minutes, most of it the 5000 permutations under five seeds.",
 "Each notebook prints its run time at the end, most of it the 5000 permutations under five seeds.")]
for a,b in reps:
    assert s.count(a)==1,a; s=s.replace(a,b)
open(p,"w").write(s)
EOF
git diff README.md | head -40; date -u
```

```
diff --git a/entries/bierlich-2024/README.md b/entries/bierlich-2024/README.md
index 2ad2f37f..35689288 100644
--- a/entries/bierlich-2024/README.md
+++ b/entries/bierlich-2024/README.md
@@ -1,9 +1,9 @@
 # Bierlich et al. (2024) from OSF project cw7n4
 
 Tests the findings of [Bierlich et al. (2024)](https://doi.org/10.1002/hbm.70052) that can be tested
-on [OSF project cw7n4](https://osf.io/cw7n4/). For the 51 analysed participants it holds the
-subject-level FSL contrast maps, the paper's group-level design files, ROI mask and randomise outputs,
-and the naturalness ratings. The group-level permutation tests are rerun here from the subject maps,
+on [OSF project cw7n4](https://osf.io/cw7n4/). It holds the subject-level FSL contrast maps of the 51
+analysed participants, the paper's group-level design files, ROI mask and randomise outputs, and the
+naturalness ratings of 59 participants (the 51 and 8 the paper excluded). The group-level permutation tests are rerun here from the subject maps,
 and the Bayesian ratings model is refitted.
 
 | Claim | Outcome |
@@ -30,8 +30,9 @@ and the Bayesian ratings model is refitted.
 A failure to reproduce here may be a failure of this attempt, not of the paper: see the
 reasoning and the differences from the paper's method.
[... 16 more lines not kept]
```

**Agent**

Text and notebook edits are in. Starting the full re-run now (about 70 minutes, from the previous run times).

**Agent calls Bash**

```bash
cd  python tools/entry.py all entries/bierlich-2024 2>&1 | tail -40; date -u
```

```
Installed kernelspec registry-bierlich-2024 in executed/bierlich-2024/.venv/share/jupyter/kernels/registry-bierlich-2024
0 error(s)
pass  01_sample_roi_ratings.ipynb  (509 s)
pass  02_whole_brain.ipynb  (1187 s)
pass  03_dyad_composition.ipynb  (746 s)
pass  04_tfce_summary.ipynb  (614 s)
Mon Dec 21 15:20:07 UTC 2026
```

**Agent**

Run passed. Checking the new outputs against the text.

**Agent calls Bash**

```bash
cd entries/bierlich-2024; E=../../executed/bierlich-2024; python3 $TMPDIR/out.py $E/01_sample_roi_ratings.ipynb 6 | grep -A12 OUT; python3 $TMPDIR/out.py $E/01_sample_roi_ratings.ipynb 30 | grep "largest\|p_sum_t -"; python3 $TMPDIR/out.py $E/02_whole_brain.ipynb 5,20 | grep "OUT\|exp/sync/uptt/cope.*extent\|largest\|p_sum_t -"; python3 $TMPDIR/out.py $E/03_dyad_composition.ipynb 3 | grep -A12 OUT
```

```
--OUT--                                   deposited  voxels  max_abs_diff  max_t_here  max_t_deposited
0       hyp/ostt/cope1/output_tstat1.nii.gz   54075  2.383509e-07       5.946            5.946
1       hyp/uptt/cope1/output_tstat1.nii.gz   54075  1.189702e-07       3.094            3.094
2       hyp/uptt/cope1/output_tstat2.nii.gz   54075  1.189702e-07       3.981            3.981
3       hyp/uptt/cope2/output_tstat1.nii.gz   54075  2.370414e-07       5.077            5.077
4       hyp/uptt/cope2/output_tstat2.nii.gz   54075  2.370414e-07       3.141            3.141
5  exp/sync/ostt/cope1/output_tstat1.nii.gz  273614  2.383509e-07       6.290            6.290
6           ctrl/cope2/output_tstat1.nii.gz  273614  9.456674e-07      15.156           15.156

        print(f"   largest |{c} - p_deposited|: {(cmp[c] - cmp.p_deposited).abs().max():.4f}; "
    print(f"   p_sum_t - p_deposited: largest |difference| {(cmp.p_sum_t - cmp.p_deposited)[near].abs().max():.4f} where the deposited p < 0.1, "
          f"{(cmp.p_sum_t - cmp.p_deposited)[~near].abs().max() if (~near).any() else float('nan'):.4f} where it is 0.1 or more; "
   largest |p_sum_t - p_deposited|: 0.0162; same side of 0.05 as the deposited p: 22 of 22
   largest |p_excess - p_deposited|: 0.1124; same side of 0.05 as the deposited p: 21 of 22
   p_sum_t - p_deposited: largest |difference| 0.0056 where the deposited p < 0.1, 0.0162 where it is 0.1 or more; p here higher than deposited in 19 of 22
   largest |p_sum_t - p_deposited|: 0.0076; same side of 0.05 as the deposited p: 10 of 10
   largest |p_excess - p_deposited|: 0.1754; same side of 0.05 as the deposited p: 10 of 10
   p_sum_t - p_deposited: largest |difference| 0.0076 where the deposited p < 0.1, 0.0062 where it is 0.1 or more; p here higher than deposited in 10 of 10
--OUT-- exp/sync/uptt/cope1/output_tstat1: extent equal True | max abs difference 1.35e-07
--OUT-- exp/sync/uptt/cope1/output_tstat2: extent equal True | max abs difference 1.35e-0
[... 40 more lines not kept]
```

**Agent calls Bash**

```bash
cd ../..; git status --short | head; git diff --stat -- executed | tail -3; cat executed/bierlich-2024/result.json | head -30
```

```
M entries/bierlich-2024/01_sample_roi_ratings.ipynb
 M entries/bierlich-2024/02_whole_brain.ipynb
 M entries/bierlich-2024/03_dyad_composition.ipynb
 M entries/bierlich-2024/04_tfce_summary.ipynb
 M entries/bierlich-2024/README.md
?? .bash_profile
?? .bashrc
?? .gitconfig
?? .idea
?? .mcp.json
{
 "entry": "bierlich-2024",
 "python": "3.13",
 "results": [
  {
   "notebook": "01_sample_roi_ratings.ipynb",
   "ok": true,
   "seconds": 509,
   "error": null
  },
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
cd executed/bierlich-2024; python3 - <<'EOF' > $TMPDIR/all.txt
import json
for nb in ["01_sample_roi_ratings.ipynb","02_whole_brain.ipynb","03_dyad_composition.ipynb","04_tfce_summary.ipynb"]:
    d=json.load(open(nb))
    for i,c in enumerate(d['cells']):
        for o in c.get('outputs',[]):
            t=''.join(o.get('text',''))  or ''.join(o.get('data',{}).get('text/plain',''))
            print(f"[{nb[:2]} {i}] "+t)
EOF
grep -n "seconds\| s$\|total\|run time" $TMPDIR/all.txt | tail -8; grep -c "" $TMPDIR/all.txt; grep -n "535\|38018\|0\.767\|0\.950\|0\.305" $TMPDIR/all.txt | head -20
```

```
875:[02 17] 62 s
1015:[02 24] 717 s
1105:[02 26] notebook run time 1185 s; peak memory 2.05 GB
1133:[03 5] 138 s
1161:[03 6] 374 s
1175:[03 8] notebook run time 743 s; peak memory 1.64 GB
1184:[04 5] 563 s
1193:[04 7] notebook run time 611 s; peak memory 0.77 GB
1194
6:3                             Neural processing of social reciprocity in autism/Data/behavioral/perceived-synchrony_preprocessed.csv        1  7549b5cbf85f65c77784beab2ef5a49eaa334ab34888be6f7f13c535b82b2bb1
189:186                                                               Data/fMRI/subj-level-stat-maps/dyad-type/cope4/sub-54_cope4.nii.gz        1  60337696220d3f38ec7f9d7e0df7746ec42e925d4822c2f38f5358b8af92a58f
233:230                                                      Data/fMRI/subj-level-stat-maps/dyad-type/subj-masks/sub-47_func-mask.nii.gz        1  2549a3a438dff4833c721ec57d936a535270f6f5f13278b513552eb9389fc4f5
236:233                                                      Data/fMRI/subj-level-stat-maps/dyad-type/subj-masks/sub-50_func-mask.nii.gz        1  e1873a8535d96aacf9ff52ffbc4ab17c6e70b86129ec8e6eccfe89670c6e0f89
242:239                                                      Data/fMRI/subj-level-stat-maps/dyad-type/subj-masks/sub-56_func-mask.nii.gz        1  a9a54d6a593d2838bffdac5eb4039535b8c116f701b41cf201d8564988e921a7
272:269                                                                    Data/fMRI/subj-level-stat-maps/sync/cope1/sub-33_cope1.nii.gz        1  af8856fcf06fe2a5c5193ccaf941de6d95f51535fd4ee1d5e9782ef971664b5e
347:344                                                                    Data/fMRI/subj-level-stat-maps/sync/cope2/sub-59_cope2.nii.gz        1  9b95351625eb4cfbe998f36bc3e97de34714c91865a63892104ce8b2f2d34941
370:367                                                                    Data/fMRI/subj-level-stat-maps/sync/cope3/sub-27_cope3.nii.gz        1  a852ea535ce63435c950ccc4c00223f5a5b2e4e8d1339806750ddd48cafe4d84
437:434                               
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 725,775p $TMPDIR/all.txt
```

```
2	164	0.98	79	38	39	74.6	40	45.4
1	105	0.96	70	55	29	69.6	54.1	32.5


[01 33] {'path': 'Data/behavioral/mod_full_IDint.rds', 'version': 1, 'size': 8074749, 'sha256': '9a1508422b0a407bbef047e08029be10234197c8bffc146f8b606a689403facd'}
participants in the deposited model: 59 | IDs 4 to 62
the 8 not in the fMRI sample are in it: [7, 23, 25, 26, 28, 29, 35, 40] | the 51 all in it: True

[01 34] executed/bierlich-2024/.venv/lib/python3.13/site-packages/tqdm/auto.py:21: TqdmWarning: IProgress not found. Please update jupyter and ipywidgets. See https://ipywidgets.readthedocs.io/en/stable/user_install.html
  from .autonotebook import tqdm as notebook_tqdm

[01 34]       reading       seed  b_sync  P_sync>0  b_group1  P_group1>0   b_int  P_int>0  divergences  max_rhat  n_obs  n_subj
0   i: all 59  781830505  0.2585    0.7670    0.1492      0.9486 -0.1553   0.3061            0    1.0037   2581      59
1   i: all 59  781831505  0.2552    0.7631    0.1490      0.9523 -0.1490   0.3138            0    1.0050   2581      59
2   i: all 59  781832505  0.2600    0.7617    0.1489      0.9492 -0.1531   0.3078            0    1.0010   2581      59
3   i: all 59  781833505  0.2553    0.7575    0.1403      0.9393 -0.1521   0.3101            0    1.0014   2581      59
4   i: all 59  781834505  0.2501    0.7535    0.1462      0.9497 -0.1517   0.3131            0    1.0051   2581      59
5  ii: the 51  781830505 -0.0010    0.4956    0.1117      0.9121 -0.2958   0.1761            0    1.0025   2232      51

[01 35] b_sync: seed range 0.2501 to 0.2600
[... 30 more lines not kept]
```

**Agent calls Bash**

```bash
cd ../../entries/bierlich-2024; sed -n 1105,1200p ips_fmri.py; grep -n "XLA\|jax.config\|host_device\|set_host" ips_fmri.py *.ipynb | head
```

```
# ---------------------------------------------------------------- naturalness ratings

RATINGS_CSV = "Data/behavioral/obs_rating_preprocessed.csv"


def fit_ratings(df: pd.DataFrame, seed: int, warmup=1500, iter_=6000, chains=4) -> pd.DataFrame:
    """Cumulative-probit mixed model of 4_brms_analysis.R, refitted with NumPyro NUTS.

    resp ~ 1 + group + sync_cent + group:sync_cent + mq_cent + (1 | ID); missed responses
    (resp == 0) removed; group sum-coded with R's level order (ASD = +1, TD = -1, so `group1`
    is the autistic level); priors normal(-0.67, 1), normal(0, 1), normal(0.67, 1) on the three
    thresholds, normal(0, 1) on the coefficients, half-normal(0, 1) on the random-intercept SD
    (brms bounds an sd prior at zero); 4 chains, 6000 iterations with 1500 warm-up. All from
    the script and the claim's criterion. As in brms, the threshold priors apply to the
    thresholds of the model with centred predictors (brms centres the design matrix); the
    coefficients are not affected. Ordered thresholds are enforced. brms initialises within
    +-0.1 (init = 0.1); here within +-0.2 on the unconstrained scale (init_to_uniform), a
    standard choice that does not change the posterior. Returns posterior draws of the four
    coefficients."""
    import os
[... 44 more lines not kept]
```

**Agent calls Bash**

```bash
for v in 0.0486 0.0498 0.0538 0.4842 0.4528 0.929 35288 99.8 25.51 58.92 0.8672 0.6212 0.0722 0.0717; do printf "%s: " $v; grep -c -- "$v" $TMPDIR/all.txt; done; grep -n "seed range\|min_corr_p\|smallest" $TMPDIR/all.txt | head -60
```

```
0.0486: 2
0.0498: 2
0.0538: 3
0.4842: 1
0.4528: 1
0.929: 1
35288: 1
99.8: 19
25.51: 1
58.92: 1
0.8672: 1
0.6212: 1
0.0722: 0
0.0717: 0
606:[01 18]          seed  n_clusters  min_corr_p  max_t                                                   sizes
623:         seed  n_clusters  min_corr_p  max_t sizes
630:         seed  n_clusters  min_corr_p  max_t sizes
646:         seed  n_clusters  min_corr_p  max_t            sizes
659:         seed  n_clusters  min_corr_p  max_t sizes
744:[01 35] b_sync: seed range 0.2501 to 0.2600
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1130,1175p $TMPDIR/all.txt
```

```
[03 3] one-sample t of cope3, negated, against the deposited cope4 t map, max abs difference: 2.3809593674428697e-07

[03 5] 138 s
                                    test        seed  n_clusters  min_corr_p  max_t  sizes
0   pooled, cope3 (mixed > non-autistic)  4190979838           1      0.0118   5.49  [535]
1   pooled, cope4 (non-autistic > mixed)  4190979838           0      0.2626   3.70     []
2   pooled, cope3 (mixed > non-autistic)  4190980838           1      0.0104   5.49  [535]
3   pooled, cope4 (non-autistic > mixed)  4190980838           0      0.2612   3.70     []
4   pooled, cope3 (mixed > non-autistic)  4190981838           1      0.0108   5.49  [535]
5   pooled, cope4 (non-autistic > mixed)  4190981838           0      0.2642   3.70     []
6   pooled, cope3 (mixed > non-autistic)  4190982838           1      0.0110   5.49  [535]
7   pooled, cope4 (non-autistic > mixed)  4190982838           0      0.2576   3.70     []
8   pooled, cope3 (mixed > non-autistic)  4190983838           1      0.0104   5.49  [535]
9   pooled, cope4 (non-autistic > mixed)  4190983838           0      0.2626   3.70     []
10           cope3 TD-ASD = cope4 ASD-TD  4190979838           0      0.2018   4.10     []
11           cope3 ASD-TD = cope4 TD-ASD  4190979838           0      0.5136   3.78     []
12           cope3 TD-ASD = cope4 ASD-TD  4190980838           0      0.2024   4.10     []
13           cope3 ASD-TD = cope4 TD-ASD  4190980838           0      0.5110   3.78     []
14           cope3 TD-ASD = cope4 ASD-TD  4190981838           0      0.2142   4.10     []
15           cope3 ASD-TD = cope4 TD-ASD  4190981838           0      0.5234   3.78     []
[... 25 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/md.py "0\.95|0\.305|0\.315|0\.498|0\.913|0\.174|0\.750|0\.153|-0\.30|0\.001|0\.140|0\.149|0\.154" | cut -c1-900
```

```
===== 01_sample_roi_ratings.ipynb 36 markdown None
  ... ants of the ratings file, as the script reads it and as the paper's deposited fitted model has them: 59 random intercepts, IDs 4 to 62, the 8 excluded participants among them).** Under the claim's seed the IPS coefficient is 0.259 with P(> 0) 0.767 (paper 0.26, 0.76), the autistic-group coefficient 0.149 with P(> 0) 0.950, below 0.975 (paper 0.15, 0.94), and the interaction -0.153 with P(> 0) 0.305 (paper -0.16, 0.31); all six values are within tolerance under each of the five seeds (ranges printed above), with no divergent transitions and R-hat at most 1.006. Under reading ii, the 51 participants 
  ... s file, as the script reads it and as the paper's deposited fitted model has them: 59 random intercepts, IDs 4 to 62, the 8 excluded participants among them).** Under the claim's seed the IPS coefficient is 0.259 with P(> 0) 0.767 (paper 0.26, 0.76), the autistic-group coefficient 0.149 with P(> 0) 0.950, below 0.975 (paper 0.15, 0.94), and the interaction -0.153 with P(> 0) 0.305 (paper -0.16, 0.31); all six values are within tolerance under each of the five seeds (ranges printed above), with no divergent transitions and R-hat at most 1.006. Under reading ii, the 51 participants of the fMRI analy
  ... fitted model has them: 59 random intercepts, IDs 4 to 62, the 8 excluded participants among them).** Under the claim's seed the IPS coefficient is 0.259 with P(> 0) 0.767 (paper 0.26, 0.76), the autistic-group coefficient 0.149 with P(> 0) 0.950, below 0.975 (paper 0.15, 0.94), and the interaction -0.153 with P(> 0) 0.305 (paper -0.16, 0.31); all six values are within tolerance under each of the five seeds (ranges printed above), with no divergent transitions and R-hat at most 1.006. Under reading ii, the 51 participants of the fMRI analysis, the IPS coefficient is 0.001 (P 0.498), the group coeffi
  ... hem: 59 random intercepts, IDs 4 to 62, the 8 excluded participants among them).** Under the claim's seed th
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'EOF'
import json
def edit(nb,i,pairs):
    d=json.load(open(nb)); c=d['cells'][i]; s=''.join(c['source'])
    for old,new in pairs:
        assert s.count(old)==1,(nb,i,old); s=s.replace(old,new)
    lines=s.split('\n'); c['source']=[l+'\n' for l in lines[:-1]]+[lines[-1]]
    json.dump(d,open(nb,'w'),indent=1,ensure_ascii=False); open(nb,'a').write("\n")
edit("01_sample_roi_ratings.ipynb",36,[
 ("the IPS coefficient is 0.259 with P(> 0) 0.767","the IPS coefficient is 0.2585 with P(> 0) 0.767"),
 ("0.149 with P(> 0) 0.950, below","0.149 with P(> 0) 0.949, below"),
 ("the interaction -0.153 with P(> 0) 0.305","the interaction -0.155 with P(> 0) 0.306"),
 ("R-hat at most 1.006","R-hat at most 1.005"),
 ("the IPS coefficient is 0.001 (P 0.498), the group coefficient 0.112 (P 0.913) and the interaction -0.30 (P 0.174)",
  "the IPS coefficient is -0.001 (P 0.496), the group coefficient 0.112 (P 0.912) and the interaction -0.30 (P 0.176)")])
edit("04_tfce_summary.ipynb",8,[("| 0.259, P 0.767;","| 0.2585, P 0.767;"),("| 0.149, P 0.950 |","| 0.149, P 0.949 |"),("| -0.153, P 0.305 |","| -0.155, P 0.306 |")])
EOF
python3 $TMPDIR/md.py "0\.950|0\.305|0\.498|0\.913|0\.174|1\.006" | head
```

```
Traceback (most recent call last):
  File "<stdin>", line 8, in <module>
  File "<stdin>", line 5, in edit
AssertionError: ('01_sample_roi_ratings.ipynb', 36, 'the interaction -0.153 with P(> 0) 0.305')
===== 01_sample_roi_ratings.ipynb 36 markdown None
  ... s file, as the script reads it and as the paper's deposited fitted model has them: 59 random intercepts, IDs 4 to 62, the 8 excluded participants among them).** Under the claim's seed the IPS coefficient is 0.259 with P(> 0) 0.767 (paper 0.26, 0.76), the autistic-group coefficient 0.149 with P(> 0) 0.950, below 0.975 (paper 0.15, 0.94), and the interaction -0.153 with P(> 0) 0.305 (paper -0.16, 0.31); all six values are within tolerance under each of the five seeds (ranges printed above), with no divergent transitions and R-hat at most 1.006. Under reading ii, the 51 participants of the fMRI analys
  ... hem: 59 random intercepts, IDs 4 to 62, the 8 excluded participants among them).** Under the claim's seed the IPS coefficient is 0.259 with P(> 0) 0.767 (paper 0.26, 0.76), the autistic-group coefficient 0.149 with P(> 0) 0.950, below 0.975 (paper 0.15, 0.94), and the interaction -0.153 with P(> 0) 0.305 (paper -0.16, 0.31); all six values are within tolerance under each of the five seeds (ranges printed above), with no divergent transitions and R-hat at most 1.006. Under reading ii, the 51 participants of the fMRI analysis, the IPS coefficient is 0.001 (P 0.498), the group coefficient 0.112 (P 0.9
  ... , 0.76), the autistic-group coefficient 0.149 with P(> 0) 0.950, below 0.975 (paper 0.15, 0.94), and the interaction -0.153 with P(> 0) 0.305 (paper -0.16, 0.31); all six values are within tolerance under each of the five seeds (ranges printed above), with no divergent transitions and R-hat at most 1.006. Under reading ii, the 51 participants of the fMRI analysis, the IPS coefficient is 0.001 (P 0.498), the group coefficient 0.112 (P 0.913) and the interaction -0.30 (P 0.174), all three estimates outside tolera
[... 6 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'EOF'
import json,re
def edit(nb,i,pairs):
    d=json.load(open(nb)); c=d['cells'][i]; s=''.join(c['source'])
    for old,new in pairs:
        pat=r'\s+'.join(re.escape(w) for w in old.split(' '))
        m=list(re.finditer(pat,s)); assert len(m)==1,(old,len(m))
        # keep line breaks: replace word by word preserving whitespace
        seg=s[m[0].start():m[0].end()]
        ws=re.findall(r'\s+',seg); nw=new.split(' ')
        if len(ws)==len(nw)-1:
            rep=''.join(w+(ws[k] if k<len(ws) else '') for k,w in enumerate(nw))
        else: rep=new
        s=s[:m[0].start()]+rep+s[m[0].end():]
    lines=s.split('\n'); c['source']=[l+'\n' for l in lines[:-1]]+[lines[-1]]
    json.dump(d,open(nb,'w'),indent=1,ensure_ascii=False); open(nb,'a').write("\n")
edit("01_sample_roi_ratings.ipynb",36,[
 ("the IPS coefficient is 0.259 with P(> 0) 0.767","the IPS coefficient is 0.2585 with P(> 0) 0.767"),
 ("0.149 with P(> 0) 0.950, below","0.149 with P(> 0) 0.949, below"),
 ("the interaction -0.153 with P(> 0) 0.305","the interaction -0.155 with P(> 0) 0.306"),
 ("R-hat at most 1.006","R-hat at most 1.005"),
 ("the IPS coefficient is 0.001 (P 0.498), the group coefficient 0.112 (P 0.913) and the interaction -0.30 (P 0.174)",
  "the IPS coefficient is -0.001 (P 0.496), the group coefficient 0.112 (P 0.912) and the interaction -0.30 (P 0.176)")])
edit("04_tfce_summary.ipynb",8,[("| 0.259, P 0.767;","| 0.2585, P 0.767;"),("| 0.149, P 0.950 |","| 0.149, P 0.949 |"),("| -0.153, P 0.305 |","| -0.155, P 0.306 |")])
EOF
python3 $TMPDIR/md.py "0\.950|0\.305|0\.498|0\.913|0\.174|1\.006" | head -3; git diff 01_sample_roi_ratings.ipynb | tail -30
```

```
@@ -562,7 +568,9 @@
     "t - 3.1 the differences reach 0.11 and 0.18, and the 81-voxel cluster at -52, -20, 42 would move from p 0.054\n",
     "to 0.084 (deposited 0.050). The deposited maps therefore support the sum of t, and the borderline clusters (ROI\n",
     "parietal operculum and left postcentral, p 0.046 and 0.047 here against 0.043 and 0.046 deposited) agree with\n",
-    "randomise's own run. The deposited cluster summaries list the same ten and three clusters, with the same sizes."
+    "randomise's own run. Where the deposited p is below 0.1 the sum of t is within 0.006 (ROI IPS) and 0.008 (ROI task)\n",
+    "of it; at larger p the difference reaches 0.016, beyond the Monte Carlo error, and the p here is higher than the\n",
+    "deposited p for 19 of 22 and 10 of 10 clusters. No cluster changes side of 0.05. The deposited cluster summaries list the same ten and three clusters, with the same sizes."
    ]
   },
   {
@@ -661,12 +669,12 @@
    "source": [
     "**Result: reproduced, for all three claims, under reading i (the 59 participants of the ratings file, as the\n",
     "script reads it and as the paper's deposited fitted model has them: 59 random intercepts, IDs 4 to 62, the 8\n",
-    "excluded participants among them).** Under the claim's seed the IPS coefficient is 0.259 with P(> 0) 0.767 (paper 0.26, 0.76), the\n",
-    "autistic-group coefficient 0.149 with P(> 0) 0.950, below 0.975 (paper 0.15, 0.94), and the interaction -0.153\n",
-    "with P(> 0) 0.305 (paper -0.16, 0.31); all six values are within tolerance under each of the five seeds (ranges\n",
-    "printed above), with no divergent transitions and R-hat at most 1.006. Under reading ii, the 51 participants of\n",
-    "the fMRI analysis, the IPS coefficient is 0.001 (P 0.498), the group coefficient 0.112 (P 0.913) and the\n",
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
cd  date -u; python tools/entry.py all entries/bierlich-2024 2>&1 | tail -6; date -u
```

```
Mon Dec 21 15:21:17 UTC 2026
Installed kernelspec registry-bierlich-2024 in executed/bierlich-2024/.venv/share/jupyter/kernels/registry-bierlich-2024
0 error(s)
pass  01_sample_roi_ratings.ipynb  (386 s)
pass  02_whole_brain.ipynb  (1244 s)
pass  03_dyad_composition.ipynb  (669 s)
pass  04_tfce_summary.ipynb  (573 s)
Mon Dec 21 16:09:23 UTC 2026
```

**Agent calls Bash**

```bash
cd executed/bierlich-2024; python3 - <<'EOF' > $TMPDIR/all2.txt
import json
for nb in ["01_sample_roi_ratings.ipynb","02_whole_brain.ipynb","03_dyad_composition.ipynb","04_tfce_summary.ipynb"]:
    d=json.load(open(nb))
    for i,c in enumerate(d['cells']):
        for o in c.get('outputs',[]):
            t=''.join(o.get('text',''))  or ''.join(o.get('data',{}).get('text/plain',''))
            print(f"[{nb[:2]} {i}] "+t)
EOF
diff <(grep -v "run time\| s$\|^\[0. [0-9]*\] [0-9]* s" $TMPDIR/all.txt) <(grep -v "run time\| s$\|^\[0. [0-9]*\] [0-9]* s" $TMPDIR/all2.txt) | head -30
```

```
528c528,529
< voxels non-zero in any subject: 273614 | in every subject mask: 183902 | ROI mask: 54824
---
> 
> [01 4] voxels non-zero in any subject: 273614 | in every subject mask: 183902 | ROI mask: 54824
1102c1103,1104
< cope4 = -cope3 in every voxel: True | max |cope3 + cope4|: 0.0
---
> 
> [03 3] cope4 = -cope3 in every voxel: True | max |cope3 + cope4|: 0.0
```

**Agent calls Bash**

```bash
cd ../..; ls schemas; python3 -c "
import yaml,json,glob
for f in glob.glob('schemas/*attempt*'):
    s=yaml.safe_load(open(f)) if f.endswith(('yaml','yml')) else json.load(open(f))
    v=s['properties']['verifications']
    print(json.dumps(v,indent=1)[:4000])
"
```

```
attempt.schema.json
claims.schema.json
entry.schema.json
paper-match.schema.json
record.schema.json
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
[... 94 more lines not kept]
```

**Agent**

Outputs identical between the two runs on this machine. Now the record.

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "attempts/bierlich-2024-01.yaml",
 "old_string": "    files are not included; no file of the paper's folder or of the two companion studies' folders has\n    these variables; the \"social reciprocity\" study's rapport_preprocessed.csv and\n    perceived-synchrony_preprocessed.csv hold only ID, group, condition and a rating, cell\n    finding-no-demographics).",
 "new_string": "    files are not included; the paper folder's behavioural files hold none of these variables, nor do\n    the three companion-study files whose columns cell finding-no-demographics prints, the conversation\n    study's data-for-analysis.csv and the \"social reciprocity\" study's rapport_preprocessed.csv and\n    perceived-synchrony_preprocessed.csv, which hold only ID, group, condition and a rating)."
}
```

```
The file attempts/bierlich-2024-01.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "attempts/bierlich-2024-01.yaml",
 "old_string": "0.047 here and 0.043 and 0.046 deposited. Every region has clusters in both hemispheres except the superior temporal\n    one (right only), as in Table 2 and against the Results' \"All modulations were present in both\n    hemispheres\". The recomputed t map equals the deposited randomise t map to 2.4e-7.",
 "new_string": "0.047 here and 0.043 and 0.046 deposited. Every region has clusters in both hemispheres except the superior temporal\n    one (right only), as in Table 2 and in the Results sentence that names the right superior temporal\n    area, which then closes \"All modulations were present in both hemispheres\". The recomputed t map\n    equals the deposited randomise t map to 2.4e-7."
}
```

```
The file attempts/bierlich-2024-01.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "attempts/bierlich-2024-01.yaml",
 "old_string": "    tests (notebooks 1 and 2, cells check-deposited-p); the sum of t matches them within Monte\n    Carlo error, the sum of t - 3.1 does not (differences up to 0.21).",
 "new_string": "    tests (notebooks 1 and 2, cells check-deposited-p). With the sum of t the corrected p are within\n    0.008 of the deposited ones where those are below 0.1, which is within Monte Carlo error; at p 0.1\n    to 0.5 they differ by up to 0.031 (0.4842 against 0.4528 in the whole-brain TD-ASD test), about\n    three times the Monte Carlo error, and the p here is the higher for most clusters (19 of 22, 10\n    of 10, 38 of 43, 21 of 21 and 7 of 10 in the five tests). Every cluster falls on the same side\n    of 0.05 as in the deposited maps, so no conclusion is affected. The sum of t - 3.1 differs by up\n    to 0.21."
}
```

```
The file attempts/bierlich-2024-01.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "attempts/bierlich-2024-01.yaml",
 "old_string": "    0.008 of the deposited ones where those are below 0.1, which is within Monte Carlo error; at p 0.1",
 "new_string": "    0.008 of the deposited ones where those are below 0.1 (0.004 or less near p = 0.05); at p 0.1"
}
```

```
The file attempts/bierlich-2024-01.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "attempts/bierlich-2024-01.yaml",
 "old_string": "  measured:\n  - 0.259\n  - 0.767\n  notes: On the 59 participants of the ratings file (reading i) the IPS coefficient is 0.259 with\n    P(> 0) 0.767; over the five seeds 0.250 to 0.260 and 0.750 to 0.767, all within tolerance.\n    No divergent transitions; R-hat at most 1.006. On the 51 participants of the fMRI analysis\n    (reading ii) the coefficient is 0.001 with P 0.498, outside tolerance, so the outcome rests",
 "new_string": "  measured:\n  - 0.2585\n  - 0.767\n  notes: On the 59 participants of the ratings file (reading i) the IPS coefficient is 0.2585 with\n    P(> 0) 0.767; over the five seeds 0.250 to 0.260 and 0.7535 to 0.767, all within tolerance.\n    No divergent transitions; R-hat at most 1.005. On the 51 participants of the fMRI analysis\n    (reading ii) the coefficient is -0.001 with P 0.496, outside tolerance, so the outcome rests"
}
```

```
The file attempts/bierlich-2024-01.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "attempts/bierlich-2024-01.yaml",
 "old_string": "    (59 random intercepts); the paper's analysed sample is 51. The result under the 51 is shown.",
 "new_string": "    (59 random intercepts); the paper's analysed sample is 51. The result under the 51 is shown.\n  - The NUTS fits are seeded but not bitwise reproducible across machines. The run the round-2\n    verifier read gave, under the same seeds, 0.259 and 0.767 for the IPS coefficient, 0.149 and\n    0.950 for the group coefficient and -0.153 and 0.305 for the interaction; this run gives 0.2585\n    and 0.767, 0.149 and 0.949, and -0.155 and 0.306. Two runs on the same machine gave identical\n    values. The differences are in the third decimal and every value is within tolerance in both."
}
```

```
The file attempts/bierlich-2024-01.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "attempts/bierlich-2024-01.yaml",
 "old_string": "  measured:\n  - 0.149\n  - 0.950\n  notes: The autistic-level coefficient is 0.149 with P(> 0) 0.950, below 0.975; over the five\n    seeds 0.140 to 0.150 and 0.939 to 0.953, all within tolerance. On the 51 participants 0.112\n    (P 0.913), outside tolerance.",
 "new_string": "  measured:\n  - 0.149\n  - 0.949\n  notes: The autistic-level coefficient is 0.149 with P(> 0) 0.949, below 0.975; over the five\n    seeds 0.140 to 0.149 and 0.939 to 0.952, all within tolerance. On the 51 participants 0.112\n    (P 0.912), outside tolerance."
}
```

```
The file attempts/bierlich-2024-01.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "attempts/bierlich-2024-01.yaml",
 "old_string": "  measured:\n  - -0.153\n  - 0.305\n  notes: The interaction coefficient is -0.153 with P(> 0) 0.305, between 0.05 and 0.95; over the\n    five seeds -0.154 to -0.149 and 0.305 to 0.315, all within tolerance. On the 51 participants\n    -0.30 (P 0.174), outside tolerance.",
 "new_string": "  measured:\n  - -0.155\n  - 0.306\n  notes: The interaction coefficient is -0.155 with P(> 0) 0.306, between 0.05 and 0.95; over the\n    five seeds -0.155 to -0.149 and 0.306 to 0.314, all within tolerance. On the 51 participants\n    -0.30 (P 0.176), outside tolerance."
}
```

```
The file attempts/bierlich-2024-01.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "attempts/bierlich-2024-01.yaml",
 "old_string": "    one-sample t map equals the deposited one to 2.4e-7. Whether",
 "new_string": "    one-sample t map equals the deposited one to 2.4e-7, the two-group t maps the deposited ones\n    (cope3 and cope4, both contrasts) to 2.1e-7. Whether"
}
```

```
The file attempts/bierlich-2024-01.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "attempts/bierlich-2024-01.yaml",
 "old_string": "    from subject level. The deposited outputs cover exactly the first subject's (sub-04's) mask,\n    225763 voxels, so only that mask was used; the intersection of all masks has 183902 voxels.",
 "new_string": "    from subject level. The deposited outputs cover exactly the first subject's (sub-04's) mask\n    (227942 voxels) restricted to the voxels non-zero in any subject, 225763 voxels, so only that\n    mask was used; the intersection of all masks has 183902 voxels."
}
```

```
The file attempts/bierlich-2024-01.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "attempts/bierlich-2024-01.yaml",
 "old_string": "  statement: The Results say all IPS modulations in the ROI analysis were present in both\n    hemispheres, but Table 2, and the recomputed analysis, have the superior temporal cluster in\n    the right hemisphere only.",
 "new_string": "  statement: The Results sentence on the ROI analysis names the right superior temporal area and\n    then closes \"All modulations were present in both hemispheres\". Table 2, and the recomputed\n    analysis, have the superior temporal cluster in the right hemisphere only, so the closing\n    sentence holds for every region but that one. A small inconsistency, since the same paragraph\n    gives the hemisphere."
}
```

```
The file attempts/bierlich-2024-01.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cat >> attempts/bierlich-2024-01.yaml <<'EOF'
- date: '2026-12-21'
  kind: agent
  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebooks)
  reviewed: Round 2. The four fully executed notebooks with the conclusion cells and the summary, the README,
    the helper module, the claims file, the attempt record and the paper's full text. Its report is
    transcripts/bierlich-2024/verifier-2-report.md. No finding is rated critical, so none was reviewed as
    such; the verifier said none of the findings meets the critical definition and it would not re-rate
    any. Text it found unsupported, corrected in this revision. The README gave the notebook run times as
    12 to 27 minutes, against the printed 11 to 28; it now points to the run time each notebook prints.
    The README said the ratings file holds the 51 analysed participants; it holds 59, and the README says
    so. The README and the summary said every recomputed group t map equals the deposited one, while only
    some were compared; all 17 deposited t maps are now compared (notebook 1 cell sanity adds the two
    ROI ASD-TD maps, notebook 2 a new sanity cell for the four whole-brain two-group maps, notebook 3 the
    four dyad two-group maps and the cope4 one-sample map), each within 1e-6. Finding 3 gave 225763 voxels
    as sub-04's mask; it is that mask restricted to voxels non-zero in any subject, and sub-04's mask has
    227942. Finding 6 is reworded to say the same Results sentence names the right superior temporal area.
    The re-run gave the ratings fits slightly different values from the run the verifier read (third
    decimal, all within tolerance; NUTS is not bitwise reproducible across machines); the conclusions,
    summary and record now give the new values.
  results:
  - claim: sample-analysed
    agrees: true
    outcome: reproduced
    reason: Agrees with all 18 outcomes.
    response: No change.
  - claim: table1-groups-matched-age-iq
    agrees: true
    outcome: blocked
    reason: Agrees with the outcome. The record's "no file of ... the two companion studies' folders has these
      variables" goes beyond NB1 cell 9, which prints the columns of only three companion files.
    response: The note now says what the cell shows, that the paper folder's behavioural files and the three
      companion-study files whose columns it prints hold none of the variables. Outcome unchanged.
  - claim: table1-groups-differ-aq-adc
    agrees: true
    outcome: blocked
    reason: Agrees with all 18 outcomes.
    response: No change.
  - claim: roi-ips-modulation
    agrees: true
    outcome: reproduced
    reason: Agrees with the outcome; round-1 point 3 is resolved, the sum of t fits the deposited maps and the
      sum of t - 3.1 does not (NB1 cell 30, NB2 cell 19). The deviation "the sum of t matches them within
      Monte Carlo error" holds near p = 0.05, where differences are 0.004 or less. At p 0.2 to 0.5 the
      differences reach 0.031, about 3 SD of Monte Carlo error (0.4842 against 0.4528, whole-brain TD-ASD),
      and the p here is higher than the deposited p for almost every such cluster. Every cluster still falls
      on the same side of 0.05, so no conclusion is affected. Finding 6 (both hemispheres) is weak, as the
      same Results sentence names the right superior temporal area.
    response: The deviation now gives the differences below and above p 0.1 and how often the p here is the
      higher, which the check cells now print (cells check-deposited-p); the conclusions in notebooks 1 and 2
      and the summary say the same. The cause of the larger differences at high p was not looked into; no
      conclusion rests on a cluster with p above 0.1. Finding 6 and this outcome's notes are reworded. Outcome
      unchanged.
  - claim: roi-ips-no-group-difference
    agrees: true
    outcome: reproduced
    reason: Agrees with all 18 outcomes.
    response: No change.
  - claim: roi-task-nonautistic-greater
    agrees: true
    outcome: reproduced
    reason: Agrees with all 18 outcomes.
    response: No change.
  - claim: roi-task-no-autistic-greater
    agrees: true
    outcome: reproduced
    reason: Agrees with all 18 outcomes.
    response: No change.
  - claim: wb-ips-modulation
    agrees: true
    outcome: reproduced
    reason: Agrees with all 18 outcomes.
    response: No change.
  - claim: wb-task-nonautistic-greater-mfg
    agrees: true
    outcome: reproduced
    reason: Agrees with the outcome. The whole-brain two-group t maps were not compared with the deposited
      ones, only their extent (NB2 cell 3). Finding 3 gives 225763 voxels as sub-04's mask, which has 227942;
      225763 is that mask restricted to voxels non-zero in any subject (NB2 cells 3 and 4).
    response: The four whole-brain two-group t maps (cope1 and cope2, both contrasts) are now compared with the
      deposited ones, within 2.4e-7 (notebook 2, cell check-two-group-t). Finding 3 is corrected. Outcome
      unchanged.
  - claim: wb-ips-no-group-difference
    agrees: true
    outcome: reproduced
    reason: Agrees with all 18 outcomes.
    response: No change.
  - claim: wb-no-association-with-produced-ips
    agrees: true
    outcome: reproduced
    reason: Round-1 point 4 is resolved; every IPS column and design gives no cluster under all five seeds (NB2
      cell 23). Second claims-file point, outcome not affected; the claim is filed as data elsewhere, while
      the produced IPS is in this OSF project, in the companion study's data-for-analysis.csv, as the record
      says in its inputs.
    response: Added to questions/bierlich-2024.yaml as a question for a reader; the claim is unchanged.
      Outcome unchanged.
  - claim: task-effect-pooled
    agrees: true
    outcome: reproduced
    reason: Agrees with all 18 outcomes.
    response: No change.
  - claim: dyad-composition-no-effect
    agrees: true
    outcome: not_reproduced
    reason: The outcome follows the criterion as written. Under cluster mass, the method the criterion names,
      there is a significant 535-voxel cluster, p 0.010 to 0.012 under all five seeds (NB3 cell 5). Under
      TFCE, the method of the paper's scripts and of every deposited dyad output, the smallest p is 0.072,
      and the deposited TFCE map gives 1 - p = 0.929 (NB3 cell 6). In its view the claims file misreads the
      paper here, following the Methods over the code that produced the reported null; the reader question in
      questions/bierlich-2024.yaml is still open. The dyad two-group t maps were not compared with the
      deposited ones, only their extent (NB3 cell 3).
    response: The question for a reader stays as asked in round 1. The four dyad two-group t maps and the
      cope4 one-sample map are now compared with the deposited ones (notebook 3, cell sanity), within 2.4e-7.
      Outcome unchanged.
  - claim: tfce-cluster-leakage
    agrees: true
    outcome: reproduced
    reason: Agrees with all 18 outcomes.
    response: No change.
  - claim: ratings-ips-effect
    agrees: true
    outcome: reproduced
    reason: No outcome now carries assumed, and removing it from the three ratings claims is justified. NB1
      cell 33 reads the paper's deposited mod_full_IDint.rds, which has 59 random intercepts (IDs 4 to 62),
      including the 8 participants excluded from the fMRI sample, so reading i is the paper's own sample. The
      regex reader for the .rds file is crude but adequate for counting the r_ID names. The README's "For
      the 51 analysed participants it holds ... the naturalness ratings" is wrong; the ratings file holds 59
      participants (NB1 cells 3 and 8).
    response: README corrected. The re-run gives 0.2585 and 0.767 (was 0.259 and 0.767), within tolerance under
      every seed; the notes, measured values and a deviation record the change. Outcome unchanged.
  - claim: ratings-group-effect
    agrees: true
    outcome: reproduced
    reason: As for ratings-ips-effect, removing assumed is justified.
    response: The re-run gives 0.149 and 0.949 (was 0.149 and 0.950), within tolerance under every seed; notes
      and measured values updated. Outcome unchanged.
  - claim: ratings-interaction
    agrees: true
    outcome: reproduced
    reason: As for ratings-ips-effect, removing assumed is justified.
    response: The re-run gives -0.155 and 0.306 (was -0.153 and 0.305), within tolerance under every seed;
      notes and measured values updated. Outcome unchanged.
  - claim: structural-no-group-difference
    agrees: true
    outcome: blocked
    reason: Agrees with all 18 outcomes.
    response: No change.
EOF
date -u
```

```
Mon Dec 21 16:10:35 UTC 2026
```

**Agent calls Bash**

```bash
python3 - <<'EOF'
p="attempts/bierlich-2024-01.yaml"; s=open(p).read()
old="deposited ones, within 2.4e-7 (notebook 2, cell check-two-group-t)."
assert s.count(old)==1
s=s.replace(old,"deposited ones, within 2.4e-7 (notebook 2, a new cell tagged sanity after cell\n      finding-wb-mask-first-volume).")
open(p,"w").write(s)
import yaml
d=yaml.safe_load(open(p))
# find plain scalars with ': ' by scanning raw lines of continuation
for i,l in enumerate(open(p)):
    st=l.strip()
    if ': ' in st and not st.startswith(('- ',)) and not __import__('re').match(r'^[\w_-]+: ',st):
        print(i+1, st[:120])
    elif st.startswith('- ') and ': ' in st[2:] and not __import__('re').match(r'^- [\w_-]+: ',st):
        print(i+1, st[:120])
EOF
```

```
(Bash completed with no output)
```

**Agent calls Bash**

```bash
grep -nE "^\s*-? ?[a-z_]+: .*: " attempts/bierlich-2024-01.yaml questions/bierlich-2024.yaml | head; grep -n "—\|rather" attempts/bierlich-2024-01.yaml entries/bierlich-2024/README.md | head
```

```
(Bash completed with no output)
```

**Agent**

Now the reader question for the `data: elsewhere` point.

**Agent calls Bash**

```bash
python3 - <<'EOF'
p="questions/bierlich-2024.yaml"; s=open(p).read()
s=s.replace("""# Questions from attempt bierlich-2024-01 (author revision after verifier round 1, 2026-12-21) about""",
"""# Questions from attempt bierlich-2024-01 (author revisions after verifier rounds 1 and 2, 2026-12-21) about""")
s=s.rstrip("\n")+"""
- claim: wb-no-association-with-produced-ips
  asked: 2026-12-21
  question: The claim is filed as data elsewhere, with the note that the paper gives no archive or
    identifier for the produced IPS. The produced IPS of the conversation task is in this OSF project
    (cw7n4), in the folder of the companion study "Attenuated behavioral interpersonal synchrony in
    autistic adults is not explained by perception of timing", file data-for-analysis.csv, one row per
    participant with all 51 of this paper present and group labels that agree. Should the claim be
    filed as data in this dataset, with that file named in the criterion?
  passage: Methods, Behavioral and fMRI Analysis, paragraph 2; Results, Whole Brain Analysis,
    paragraph 1; the OSF project's folder of the companion study (Bierlich, Scheel, et al. 2024).
  why: The attempt tested the claim on that file (reproduced, no cluster under any reading and seed).
    The verifier reported the filing (round 2) as a second point where the claims file misreads the
    data's location; the outcome is not affected.
"""
open(p,"w").write(s)
import yaml; yaml.safe_load(open(p)); print("ok")
EOF
python tools/entry.py check entries/bierlich-2024 2>&1 | tail -15
```

```
ok
0 error(s)
```

**Agent calls Bash**

```bash
python tools/entry.py hash entries/bierlich-2024; grep '"hash"' executed/bierlich-2024/.clean-run.json; git status --short | grep -v "^??"; date -u
```

```
14e49610be5bbdab27d961ddc543ec5e2ccef2aaa19808fe65ca253e3c7200b0
 "hash": "14e49610be5bbdab27d961ddc543ec5e2ccef2aaa19808fe65ca253e3c7200b0",
 M attempts/bierlich-2024-01.yaml
 M entries/bierlich-2024/01_sample_roi_ratings.ipynb
 M entries/bierlich-2024/02_whole_brain.ipynb
 M entries/bierlich-2024/03_dyad_composition.ipynb
 M entries/bierlich-2024/04_tfce_summary.ipynb
 M entries/bierlich-2024/README.md
 M questions/bierlich-2024.yaml
Mon Dec 21 16:11:00 UTC 2026
```

**Agent**

All 18 outcomes are as the verifier agreed: 14 reproduced, 1 not reproduced (dyad-composition-no-effect), 3 blocked as data missing. I proposed no changes, so no third round is needed. The entry was re-run twice with `python tools/entry.py all entries/bierlich-2024`. Both runs passed, `check` reports 0 errors, and the executed copies match the current entry.

**New outputs added**
- **t maps:** all 17 group t maps the paper deposited are now compared with the recomputed ones, and each matches to within 1e-6. These include the whole-brain and dyad two-group maps the verifier noted were missing. The README and summary now say "all 17".
- **Corrected p against the deposited maps:** the check cells now print the largest difference where the deposited p is below 0.1 and where it is above, and how often my p is the higher. Below 0.1 the differences are at most 0.008. Above it they reach 0.031, and my p is mostly the higher. No cluster changes side of 0.05. The record no longer says the sum-of-t p agree "within Monte Carlo error". I did not look into why my p run high at large p values; no conclusion depends on a cluster above 0.1.

**Text corrected**
- **README:**
  - It now says the ratings file holds 59 participants, not the 51 analysed.
  - The wrong "12 to 27 minutes" is gone; it now points to the run time each notebook prints.
- **Record:**
  - The table1 note now claims only the three companion-study files whose columns the notebook prints.
  - Finding 3 now gives sub-04's mask as 227,942 voxels; the 225,763 is that mask restricted to voxels non-zero in any subject.
  - Finding 6 is reworded to say the same Results sentence names the right superior temporal area. Its number and position are unchanged.

**Ratings numbers changed on re-run.** The Bayesian ratings model gave slightly different values from the run the verifier read, under the same seeds:

| Coefficient | Before | Now |
|---|---|---|
| Group | 0.149, P 0.950 | 0.149, P 0.949 |
| Interaction | −0.153, P 0.305 | −0.155, P 0.306 |
| IPS | 0.259 | 0.2585 |

All values stay within tolerance, and two runs on this machine gave identical numbers. I updated the conclusions, the summary and the measured values, and added a deviation saying the fit is not bitwise reproducible across machines. On another machine the third decimal could shift again.

**Questions and verification record**
- I added a reader question to `questions/bierlich-2024.yaml`: the claims file lists wb-no-association-with-produced-ips as "data elsewhere", but the data are in the same OSF project. The claim itself is unchanged.
- The dyad cluster-mass versus TFCE question from round 1 is still open, as the verifier noted.
- Round 2 is recorded under `verifications`. There are no `findings` entries because no finding is rated critical, and the verifier would not re-rate any.

Nothing is committed or pushed.

## End of run

65 turns, 111 minutes, $2.68 at API prices, result: success.
