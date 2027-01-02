# fajardo-valdez-2024 · verifier-1 · run 53204746237

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  find . -type f -not -path './.claude/*' | head -50 | xargs ls -la; cat *.y*ml claims* 2>/dev/null | head -400
```

```
<persisted-output>
Output too large (29.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/5380fde6-e8e7-49c2-a9dd-dc4e19bb7ec3/tool-results/bk41z2smo.txt

Preview (first 2KB):
crw-rw-rw- 1 nobody nogroup    1, 3 Jan  1 21:48 ./.bash_profile
crw-rw-rw- 1 nobody nogroup    1, 3 Jan  1 21:48 ./.bashrc
-rw-r--r-- 1 runner runner        0 Jan  2 00:11 ./.env
-rw-r--r-- 1 runner runner        0 Jan  2 00:11 ./.env.development
-rw-r--r-- 1 runner runner        0 Jan  2 00:11 ./.env.development.local
-rw-r--r-- 1 runner runner        0 Jan  2 00:11 ./.env.local
-rw-r--r-- 1 runner runner        0 Jan  2 00:11 ./.env.production
-rw-r--r-- 1 runner runner        0 Jan  2 00:11 ./.env.production.local
-rw-r--r-- 1 runner runner        0 Jan  2 00:11 ./.env.test
-rw-r--r-- 1 runner runner        0 Jan  2 00:11 ./.env.test.local
crw-rw-rw- 1 nobody nogroup    1, 3 Jan  1 21:48 ./.gitconfig
crw-rw-rw- 1 nobody nogroup    1, 3 Jan  1 21:48 ./.github
-rw-r--r-- 1 runner runner        0 Jan  2 00:11 ./.gitmodules
crw-rw-rw- 1 nobody nogroup    1, 3 Jan  1 21:48 ./.idea
crw-rw-rw- 1 nobody nogroup    1, 3 Jan  1 21:48 ./.mcp.json
-rw-r--r-- 1 runner runner        0 Jan  2 00:11 ./.npmrc
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
cd  ls -la . paper docs 2>&1 | grep -v nobody; wc fajardo-valdez-2024.yaml; head -c 28000 fajardo-valdez-2024.yaml
```

```
<persisted-output>
Output too large (29.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/5380fde6-e8e7-49c2-a9dd-dc4e19bb7ec3/tool-results/bpnlguvxe.txt

Preview (first 2KB):
ls: cannot access 'docs': No such file or directory
.:
total 3344
drwxr-xr-x 6 runner runner     4096 Jan  2 00:11 .
drwxr-xr-x 8 runner runner     4096 Jan  2 00:11 ..
drwxr-xr-x 5 runner runner     4096 Jan  2 00:11 .claude
-rw-r--r-- 1 runner runner        0 Jan  2 00:11 .env
-rw-r--r-- 1 runner runner        0 Jan  2 00:11 .env.development
-rw-r--r-- 1 runner runner        0 Jan  2 00:11 .env.development.local
-rw-r--r-- 1 runner runner        0 Jan  2 00:11 .env.local
-rw-r--r-- 1 runner runner        0 Jan  2 00:11 .env.production
-rw-r--r-- 1 runner runner        0 Jan  2 00:11 .env.production.local
-rw-r--r-- 1 runner runner        0 Jan  2 00:11 .env.test
-rw-r--r-- 1 runner runner        0 Jan  2 00:11 .env.test.local
drwx------ 2 runner runner     4096 Jan  2 00:11 .git
-rw-r--r-- 1 runner runner        0 Jan  2 00:11 .gitmodules
[... 23 more lines not kept]
```

**Agent calls Bash**

```bash
cd  tail -c +28001 fajardo-valdez-2024.yaml | head -c 28000
```

```
PN anticorrelations) was negatively correlated with cognitive
    performance
  criterion: >-
    The significant pairs of fig4a-glm-associations, under the same readings, each classed as within
    a network or between DMN and TPN by Table 1, with the sign of the FC slope. In S4C Fig all 39
    within-network pairs are positive and all 14 DMN-TPN pairs negative; the text says "Roughly".
    Reproduced when at least 90% of the pairs in each class have the stated sign and each class has
    at least one pair. Partially reproduced when more than half in each class do.
  depends_on:
  - fig4a-glm-associations
- id: fig4a-example-correlations
  statement: >-
    Connectivity between the paracingulate gyrus and the contralateral insula correlates positively
    with delayed memory, and connectivity between the ipsilateral hippocampus and the ipsilateral
    precentral gyrus correlates negatively with working memory.
  source: Figure 4A, scatter plots; S4C Fig
  inferred: >-
    The two correlations are printed only in the scatter plots of Figure 4A and S4C Fig (r = 0.54, p =
    9.7e-05 and r = -0.53, p = 0.00014); no sentence states them.
  expected:
[... 480 more lines not kept]
```

**Agent calls Bash**

```bash
cd  tail -c +56001 fajardo-valdez-2024.yaml; wc *.py
```

```
inal gyri, intraparietal sulci, ipsilateral precentral gyrus and
    contralateral occipital cortex.
  source: Results, Association between BOLD activity during retention phase and cognitive scores, paragraph 1; Figure 6B; S5 Fig B
  quote: >-
    the correlation between cognitive indexes and BOLD activity within supramarginal gyri,
    intraparietal sulci, ipsilateral precentral gyrus and contralateral occipital cortex significantly
    differed between groups
  statistics:
  - about: BOLD by group term, clusters of Figure 6B
    test: voxelwise ANCOVA
    p: 0.05
    p_relation: "<"
    corrected: family-wise error
    n: 49 participants
  criterion: >-
    As fig6a-bold-score-correlation, for the BOLD by group term of the ANCOVA, with the same readings.
    S5 Fig B shows it for AMI and DMI. The repository's maps of these two (AMI_anc, DMI_anc) have
    clusters in the contralateral supramarginal and angular cortex (48, -41, 50 and 56, -48, 38), the
    ipsilateral intraparietal sulcus (-36, -43, 44), the ipsilateral middle frontal gyrus (-41, 33,
    28) and the paracingulate cortex (6, 8, 45), and none in the precentral gyrus. Reproduced when
[... 135 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "fajardo-valdez-2024.yaml",
 "limit": 430
}
```

```
1	# Claims for Fajardo-Valdez, Camacho-Tellez et al. (2024), "Functional correlates of cognitive
2	# performance and working memory in temporal lobe epilepsy: Insights from task-based and
3	# resting-state fMRI", PLOS ONE, doi:10.1371/journal.pone.0295142, on OPENNEURO:ds004469.
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2027-01-01,
5	# protocol as stated in docs/protocol.md (version pilot-21).
6	#
7	# TEXT READ. The version of record as served by PubMed Central (PMC10936866, JATS), in
8	# paper/10.1371-journal.pone.0295142.txt: main text, Methods, Results, legends, Table 1. The two
9	# supplementary files supplied under paper/ (s006, s007) are the responses to reviewers. Figures 1 to 6 and
10	# the supporting figures S1 to S5 were not supplied; they were read from the journal's public
11	# site (figures g001 to g006, files s001 to s005). Numbers that are only in a figure are marked so.
12	#
13	# CODE READ. https://github.com/alffajardo/TLE2023_fMRI at commit
14	# d853302c3b186bf72331034d0c998080f443840f. Its README says it is under construction. It holds
15	# result maps in MNI space (zstat_maps/), the ROI template and two plotting scripts. It holds NO
16	# preprocessing, first-level, NBS, GLM, ANCOVA or behavioural code, although the paper says code
17	# for the statistical models is there. So the code settles only what its maps show, cited below.
18	# zstat_maps/rs-analysis_templates/all_array.nii.gz is a 21 x 21 x 46 array, by its size the
19	# connectivity matrices of the 46 resting-state subjects. Only its shape and range were seen here. A
20	# test that uses it uses data from outside the dataset, and its subject order is not given.
[... 410 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "tle_fmri.py"
}
```

```
1	"""Loading and preprocessing of OPENNEURO:ds004469 (snapshot 1.2.0) for Fajardo-Valdez et al. (2024).
2	
3	Everything is read into memory from the URLs that OpenNeuro pins to the snapshot; nothing is written
4	except the small transform files that ANTs keeps in a temporary directory.
5	
6	Where each choice comes from ("criterion" is the claims file, which cites the paper):
7	
8	- slice timing, motion correction, alignment to T1, warp to MNI152 at 2 mm, 6 mm smoothing, 12 motion
9	  terms, mean WM and CSF, 6 aCompCor components, linear and quadratic trends, FD > 0.25 spikes, 0.01 to
10	  0.08 Hz: criterion, "shared RS method" (Methods, Resting-state fMRI preprocessing).
11	- right-TLE images flipped on x, 4 mm spheres at the Table 1 coordinates: criterion, same place.
12	- three stage regressors with FSL's gamma response, high-pass, 6 motion terms, top 10 aCompCor:
13	  criterion, "shared task method" (Methods, General linear model of fMRI during Sternberg's task).
14	- ASSUMPTIONS, for software that cannot be pip-installed (C-PAC, fMRIPrep, FSL): rigid motion correction
15	  is a Gauss-Newton least-squares fit written here; registration is ANTs (rigid EPI to T1, SyN T1 to
16	  MNI152NLin6Asym); the tissue masks are Harvard-Oxford white matter and lateral ventricles cut by the
17	  subject's T1 intensity; the first-level noise model is AR(1), not FILM's.
18	- standard choices that the paper leaves open: linear interpolation, mask erosion, points used for
19	  motion estimation.
20	"""
[... 409 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "tle_rest.py"
}
```

```
1	"""Resting-state and score analyses of the fajardo-valdez-2024 entry. Every model, threshold and reading is the
2	one of the claims file's criteria ("shared score models", open details 1 to 4), which cite the paper."""
3	import numpy as np
4	from scipy import stats
5	from scipy.optimize import linear_sum_assignment
6	
7	import tle_fmri as T
8	import tle_stats as S
9	
10	N = len(T.NODES)
11	PAIRS = np.column_stack(np.triu_indices(N, 1))
12	EDGES = [f"{T.NODES[a]}-{T.NODES[b]}" for a, b in PAIRS]
13	IX = {e: i for i, e in enumerate(EDGES)}
14	DMN = PAIRS < 8
15	KIND = np.where(DMN.all(1), "DMN", np.where(~DMN.any(1), "TPN", "DMN-TPN"))
16	
17	FIG3 = {"DMN": "C.HIPP-I.HIPP C.HIPP-I.MTG C.HIPP-PCC I.HIPP-C.MTG I.HIPP-VmPFC C.MTG-I.MTG".split(),
18	        "TPN": "PCG-I.INS PCG-C.INS PCG-C.SMG I.INS-C.INS I.INS-C.SMG".split()}
19	# the 53 pairs of S4C Fig and the 8 of S4D Fig, as the claims file's opening comment lists them
20	GLM53 = """AMI: C.HIPP-I.HIPP 0.46, C.INS-C.FP 0.41, C.MTG-I.MTG 0.41, I.HIPP-C.INS -0.37, I.HIPP-C.SMG -0.41, I.HIPP-I.MTG 0.38, I.HIPP-I.PrG -0.39, I.HIPP-I.SMG -0.48, I.INS-C.FP 0.37, I.INS-I.SMG 0.39, I.MTG-TO-C.PrC 0.39, I.MTG-TO-I.SMG 0.47, PCC-I.INS -0.39, PCG-C.INS 0.47, PCG-I.INS 0.47
[... 163 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "tle_stats.py"
}
```

```
1	"""Statistics for the fajardo-valdez-2024 entry: the parts of NBS, FSL FEAT, FLAME 1, cluster and randomise
2	that the paper used, written in numpy and numba because that software cannot be pip-installed.
3	
4	- nbs: Zalesky et al. (2010), the toolbox the paper names; one-sided, t > 2.1, 5000 permutations, component
5	  size by extent or intensity (criterion, open detail 4).
6	- first_level: stage regressors with FSL's gamma response (mean lag 6 s, sd 3 s), AR(1) prewhitening in
7	  place of FILM (assumption, see tle_fmri.py).
8	- flame1: mixed effects with known first-level variances, between-subject variance at the maximum of its
9	  marginal posterior (Woolrich et al. 2004), t with N - p degrees of freedom turned into z.
10	- grf_clusters: cluster p-values by Gaussian random field theory as FSL's `cluster` computes them
11	  (Friston et al. 1994), z > 3.1, smoothness from the standardised residuals.
12	- tfce / randomise: threshold-free cluster enhancement (E = 0.5, H = 2, 6-connectivity, randomise's
13	  defaults) with family-wise error from the maximum over voxels.
14	"""
15	import numba as nb
16	import numpy as np
17	from scipy import ndimage, special, stats
18	
19	
20	def fdr(p):
[... 276 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "tle_task.py"
}
```

```
1	"""First-level model and group maps of the Sternberg task for the fajardo-valdez-2024 entry.
2	
3	Model (criterion, "shared task method"): stage regressors for encoding, retention and retrieval with FSL's gamma
4	response, high-pass, 6 motion terms and the top 10 aCompCor components; retention is the contrast.
5	
6	The dataset's events files give the three stages of each trial but not the number of digits or the response,
7	so the load regressors and the regressor of incorrect trials cannot be built. What that leaves of open
8	detail 5:
9	- D2 (load during retrieval): the load regressors then only split the retrieval response, so the retention
10	  estimate of the three-stage model stands in for it.
11	- D1 (load over the whole trial, rank deficiency solved by a pseudo-inverse): the null direction is the
12	  three stages minus the three loads. With no difference between loads the minimum-norm solution takes one
13	  sixth of the sum of the stage effects from each of them, so retention becomes 5/6 retention - 1/6 encoding
14	  - 1/6 retrieval. Computed as that contrast; the differences between loads are the part that is missing.
15	Smoothing: S1 6 mm, S2 5 mm. High-pass 100 s, with 128 s as a variant (open detail 6).
16	"""
17	import numpy as np
18	from scipy import stats
19	
20	import tle_fmri as T
[... 144 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/d.py <<'E'
import json,sys
nb=json.load(open(sys.argv[1]))
for i,c in enumerate(nb['cells']):
    print(f"\n=== [{i}] {c['cell_type']}"); print(''.join(c['source']))
    for o in c.get('outputs',[]):
        d=o.get('data',{})
        t=''.join(o.get('text',[])) or ''.join(d.get('text/plain',[]))
        print('--- out:',[k for k in d if 'image' in k], t[:9000])
        if o['output_type']=='error': print('ERR',o['evalue'])
E
python3 $TMPDIR/d.py cognition_and_resting_state.ipynb > $TMPDIR/a.txt; python3 $TMPDIR/d.py task_fmri.ipynb > $TMPDIR/b.txt; wc $TMPDIR/*.txt; echo $TMPDIR; ls paper
```

```
1510  13141 102648 /tmp/claude-1001/a.txt
   589   5595  42308 /tmp/claude-1001/b.txt
  2099  18736 144956 total
/tmp/claude-1001
10.1371-journal.pone.0295142.supp-pone.0295142.s006.pdf
10.1371-journal.pone.0295142.supp-pone.0295142.s007.docx
10.1371-journal.pone.0295142.txt
```

**Agent calls Bash**

```bash
head -c 29000 /tmp/claude-1001/a.txt
```

```
=== [0] markdown
# Cognitive scores and resting-state connectivity: Fajardo-Valdez et al. (2024) from ds004469

Paper: Fajardo-Valdez A, Camacho-Téllez V, Rodríguez-Cruces R, García-Gomar ML, Pasaye EH, Concha L (2024).
Functional correlates of cognitive performance and working memory in temporal lobe epilepsy: Insights from
task-based and resting-state fMRI. *PLOS ONE*.
[doi:10.1371/journal.pone.0295142](https://doi.org/10.1371/journal.pone.0295142). The claims file was written from
the version of record in PubMed Central (PMC10936866), its figures and supporting figures, and the paper's repository.

Dataset: [OPENNEURO:ds004469](https://openneuro.org/datasets/ds004469/versions/1.2.0), snapshot 1.2.0,
doi:10.18112/openneuro.ds004469.v1.2.0. The paper cites 1.1.3. 1.2.0 is the newest and the one this attempt was
asked to read; the cell below shows that the two differ in one T1 image, which was replaced because it was not
defaced, and in descriptive files. Every file is read into memory from the address OpenNeuro pins to the snapshot.

Outside inputs: The FSL MNI152 template and Harvard-Oxford atlas (TemplateFlow, fixed object versions), as the
standard space and region names the paper uses; and, from the paper's repository at commit `d853302`, the 46
connectivity matrices and the seed maps. The repository's files are a reference beside the results. They settle
open statistical choices, and no outcome is computed from them.

This is the first of two notebooks. It tests the claims on scores and on resting-state fMRI. `task_fmri.ipynb`
[... 474 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29001 /tmp/claude-1001/a.txt | head -c 29000
```

```
er 120 volumes at FD <= 0.25:")
print(mo[~mo["in sample"].astype(bool)].to_string())
for k in ("kept, Power", "kept, Jenkinson"):
    print(f"under 120 {k}: {list(mo.index[mo[k] < 120])}; of these in the sample: {[s for s in mo.index[mo[k] < 120] if s in L]}")
print("sample:", len(L), "| median mean FD (Power), controls and TLE:", *[round(float(np.median(mo.loc[[s for s, q in zip(L, g) if q == k], 'FD Power'].astype(float))), 3) for k in (0, 1)],
      "| T1 to template r, min and median:", round(mo["T1 fit r"].astype(float).min(), 2), round(mo["T1 fit r"].astype(float).median(), 2))
--- out: [] The paper left out 2 of these 53 for signal dropout and 5 for under 120 volumes at FD <= 0.25:
      in sample volumes  FD Power FD Jenkinson kept, Power kept, Jenkinson  T1 fit r
27872     False     130  0.520995     0.314264          29              68  0.822839
27934     False     130  0.248482     0.128342         111             122  0.842101
27974     False     130  0.281605     0.165912          57             108  0.857765
28620     False     200  0.176404     0.104701         168             195  0.818899
35272     False     200  0.087172     0.047372         195             200  0.822652
35538     False     200  0.342848     0.194225         100             154  0.844451
36737     False     200  0.227902     0.125466         143             189  0.809673
under 120 kept, Power: ['27872', '27934', '27960', '27974', '35538', '37149']; of these in the sample: ['27960', '37149']
under 120 kept, Jenkinson: ['27872', '27974']; of these in the sample: []
sample: 46 | median mean FD (Power), controls and TLE: 0.127 0.139 | T1 to template r, min and median: 0.77 0.83


[... 380 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +58001 /tmp/claude-1001/a.txt | head -c 29000
```

```
and model (edges in three or more). Orange: all seven")
plt.show()
--- out: [] edges at p < 0.05 in all seven models, and edges passing FDR in each:
 matrices onset as controls  in all 7  n  FDR group  FDR onset  FDR age+sex  FDR MTS  FDR volumes  FDR onset+MTS  FDR onset+volumes  min FDR p, 6 models
jenkinson    onset     zero         2 46          1          0            0        1            0              0                  0                0.048
jenkinson    onset      age         6 46          1          0            0        1            0              0                  0                0.048
jenkinson duration     zero         1 46          1          2            0        1            0              0                  0                0.030
jenkinson duration      age         5 46          1          0            0        1            0              0                  0                0.048
    power    onset     zero         2 46          1          0            1        1            0              0                  0                0.022
    power    onset      age         5 46          1          0            1        1            0              0                  0                0.022
    power duration     zero         1 46          1          2            1        1            0              0                  0                0.022
    power duration      age         4 46          1          0            1        1            0              1                  0                0.022
  authors    onset     zero         9 46          2          2            2        0            2              0                  0                0.001
  authors    onset      age        11 46          2          2            2        0            2              1                  1                0.001
  authors duration     zero         3 46          2          1            2        0            2              0                  1                0.001
  authors durat
[... 397 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +87001 /tmp/claude-1001/a.txt
```

```
re  paper r, controls  r controls  p controls  paper r, TLE   r TLE  p TLE  TLE within  p interaction
PCC-C.POS    PS             -0.016     -0.0335      0.8739         -0.64 -0.4701 0.0315       False         0.0547
PCC-C.POS  VWMI              0.240      0.1188      0.5717         -0.52 -0.4941 0.0228        True         0.0216
('authors', 'z')
     edge score  paper r, controls  r controls  p controls  paper r, TLE   r TLE  p TLE  TLE within  p interaction
PCC-C.POS    PS             -0.016     -0.0159      0.9398         -0.64 -0.6401 0.0018        True         0.0026
PCC-C.POS  VWMI              0.240      0.2355      0.2571         -0.52 -0.5188 0.0160        True         0.0050

--- out: ['image/png'] <Figure size 720x300 with 2 Axes>

=== [51] markdown
> In TLE patients, higher connectivity between the ipsilateral posterior parietal lobule and the ipsilateral supramarginal gyrus,
> and between the ipsilateral precentral gyrus and the ipsilateral frontal pole, also goes with lower processing speed.

=== [52] code
want = [("I.PPL-I.SMG", "PS"), ("I.PrG-I.FP", "PS")]
for k in READ:
    print(k)
    print(anc_table(k, want).round(4).to_string(index=False))
tle_scatter(anc_table((T.MAIN, "z"), want))
[... 186 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 29000 /tmp/claude-1001/b.txt
```

```
=== [0] markdown
# Sternberg task fMRI: Fajardo-Valdez et al. (2024) from ds004469

Paper: Fajardo-Valdez A, Camacho-Téllez V, Rodríguez-Cruces R, García-Gomar ML, Pasaye EH, Concha L (2024).
Functional correlates of cognitive performance and working memory in temporal lobe epilepsy: Insights from
task-based and resting-state fMRI. *PLOS ONE*.
[doi:10.1371/journal.pone.0295142](https://doi.org/10.1371/journal.pone.0295142). The claims file was written from
the version of record in PubMed Central (PMC10936866), its figures and supporting figures, and the paper's repository.

Dataset: [OPENNEURO:ds004469](https://openneuro.org/datasets/ds004469/versions/1.2.0), snapshot 1.2.0,
doi:10.18112/openneuro.ds004469.v1.2.0, for the reasons given in `cognition_and_resting_state.ipynb`. The events files and
task images are the same in 1.1.3, the snapshot the paper cites.

Outside inputs: The FSL MNI152 template and Harvard-Oxford atlas (TemplateFlow, fixed object versions). From the paper's
repository at commit `d853302`, the retention map, whose local maxima are one reading of where the regions lie, and the
maps of S5 Fig, shown for reference.

| Claims | Status |
|---|---|
| Retention activity (Figure 5B), group differences in regions (Figure 5C, 3 claims) | tested here |
[... 402 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29001 /tmp/claude-1001/b.txt
```

```
k}:", ", ".join(f"r = {a[0]:.2f} (p = {a[1]:.3f})" for a in r))
for k in KEYS:
    z, lab, cl = SM[(*k, "active here", "glm", "VWMI")]
    for i, n, p, pk in cl:
        q = MAPS[k]["c"][cog][:, (lab == i)[M]].mean(1)
        print(f"  {k} cluster of {n} voxels at {T.nib.affines.apply_affine(AF, pk).astype(int).tolist()}: r = {stats.pearsonr(q, Yc[:, T.SCORES.index('VWMI')])[0]:.2f} (chosen for its association)")
q, y, r = at_point((-50.5, -48.5, 43.5), "VWMI", MAINK)
fig, ax = plt.subplots(1, 2, figsize=(9, 3.2))
for i, c in ((0, CTL), (1, TLE)):
    ax[0].scatter(q[gc == i], y[gc == i], color=c, s=18, label=["controls", "TLE"][i])
v = np.linspace(q.min(), q.max(), 2)
ax[0].plot(v, np.polyval(np.polyfit(q, y, 1), v), color=REF, lw=1.5)
ax[0].set(xlabel="retention, percent change at (-50.5, -48.5, 43.5)", ylabel="VWMI", title=f"r = {r[0][0]:.2f} (paper 0.43)")
ax[0].legend(fontsize=7)
ax[1].scatter(range(9), [SM[(*MAINK, "active here", "glm", s)][0].max() for s in T.SCORES], color=CTL, s=36)
ax[1].axhline(3.1, color=REF, ls="--", lw=1)
ax[1].set_xticks(range(9), T.SCORES, fontsize=7)
ax[1].set(ylabel="largest z (dashed: forms clusters)", title="Peak association in the active regions")
plt.tight_layout()
plt.show()
[... 147 more lines not kept]
```

**Agent**

The notebooks and helper modules are read. Next I'm checking the archive, the paper passages that decide the close calls, and the helper functions on synthetic inputs.

**Agent calls Bash**

```bash
cd  grep -n -i -E "pseudo|recalling|voxelwise|voxel-wise|Table 1|FLAME|regions of interest|ROI-analysis|smooth|family|mask|sequential|type I |flipp|band-pass|bandpass|framewise|Bonferroni|FDR" paper/*.txt | cut -c1-900
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/arch.py <<'E'
import requests,collections,io,pandas as pd
def q(s):
    r=requests.post("https://openneuro.org/crn/graphql",json={"query":s},timeout=120);r.raise_for_status();return r.json()
d=q('query{dataset(id:"ds004469"){snapshots{tag created}}}');print(d)
for s in d['data']['dataset']['snapshots']:
    f=q('query{snapshot(datasetId:"ds004469",tag:"%s"){files(recursive:true){filename size id urls}}}'%s['tag'])['data']['snapshot']['files']
    import re
    print(s['tag'],len(f),collections.Counter(re.sub(r'\d{5}','N',x['filename']) for x in f if not x['filename'].startswith('.')))
    last={x['filename']:x for x in f}
ev=[x for x in last.values() if x['filename'].endswith('events.tsv')]
print('sizes',collections.Counter(x['size'] for x in ev),'ids',len({x['id'] for x in ev}))
print(requests.get(ev[0]['urls'][0]).text)
j=[x for x in last.values() if x['filename'].endswith('sternberg_bold.json')]
print(requests.get(j[0]['urls'][0]).text[:1500] if j else 'no json')
for n in ('README','README.md','CHANGES','task-sternberg_bold.json'):
    if n in last: print(n,requests.get(last[n]['urls'][0]).text[:3000])
P=pd.read_csv(io.StringIO(requests.get(last['participants.tsv']['urls'][0]).text),sep='\t');P['s']=P.participant_id.str[4:]
F={x['filename'].split('/')[0][4:] for x in last.values() if x['filename'].startswith('sub-')}
I=P[P.s.isin(F)]
for c in P.columns[-5:-1]: print(c,sorted(I.s[I[c]!=1]), int((P[c]==1).sum()))
E
python3 $TMPDIR/arch.py
```

```
Exit code 1
Traceback (most recent call last):
  File "/tmp/claude-1001/arch.py", line 1, in <module>
    import requests,collections,io,pandas as pd
ModuleNotFoundError: No module named 'requests'
```

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/t.py <<'E'
import sys; sys.path.insert(0,'.')
import numpy as np
from scipy import ndimage,stats
import tle_stats as S
# D1 scaling
n=190; on=np.array([6+30*k for k in range(12)],float)   # 4 enc,10 ret,4 test
raw=[S.gamma_regressor(on+o,[d]*12,n) for o,d in((0,4),(4,10),(14,4))]
m=[r.max() for r in raw]; print('regressor maxima enc,ret,test',np.round(m,3))
R=np.column_stack(raw); b=np.array([1.,2.,.5])  # response heights
lo=[S.gamma_regressor(on[i::3],[18]*4,n) for i in range(3)]
X=np.column_stack(raw+lo+[np.ones(n)])
y=R/np.array(m)@b
bh=np.linalg.pinv(X)@y
print('true min-norm retention (height units)',bh[1]*m[1],' notebook contrast',-b[0]/6+5/6*b[1]-b[2]/6)
print('correct weights',np.round([-m[1]/m[0]/6,5/6,-m[1]/m[2]/6],3))
# tfce brute force
rng=np.random.default_rng(0)
v=ndimage.gaussian_filter(rng.normal(size=(12,12,12)),1);v/=v.std();mask=np.ones(v.shape,bool)
nei=S.neighbours(mask); f=S.tfce_map(v[mask],nei)
dh=.002;bf=np.zeros(v.shape)
for h in np.arange(dh/2,v.max(),dh):
    l,k=ndimage.label(v>h);sz=np.bincount(l.ravel());sz[0]=0;bf+=np.sqrt(sz[l])*h*h*dh
print('tfce max rel err',np.abs(f-bf[mask]).max()/bf.max())
# ols/nbs null
from tle_rest import PAIRS,N
g=np.r_[np.zeros(25),np.ones(21)];D=np.column_stack([1-g,np.ones(46)])
ps=[]
for i in range(60):
    Y=rng.normal(size=(46,210));c=S.nbs(Y,D,0,PAIRS,N,rng,n_perm=200)
    ps.append([min(x[1] for x in c),min(x[2] for x in c)])
print('nbs null reject',(np.array(ps)<.05).mean(0))
# flame vs ols t equal variances; grf null
import tle_fmri as T
sh=(40,40,40);M=np.ones(sh,bool);hit=0
for i in range(60):
    e=np.stack([ndimage.gaussian_filter(rng.normal(size=sh),1.5) for _ in range(30)]).reshape(30,-1);e/=e.std()
    z,_,r=S.flame1(e,np.full_like(e,.05),np.ones((30,1)),np.array([1.]))
    d,_,fw=S.smoothness(r,M);hit+=len(S.grf_clusters(z.reshape(sh),M,d)[1])>0
print('grf FWE (nominal .05)',hit/60,'fwhm',fw,'expect',1.5*2.3548)
# realign
im=ndimage.gaussian_filter(rng.normal(size=(40,40,24)),3);im=(im-im.min())/np.ptp(im)*1000
g3=np.stack(np.meshgrid(*[np.arange(k) for k in im.shape],indexing='ij'),-1).reshape(-1,3);c=(np.array(im.shape)-1)/2;zo=np.array([2,2,3.])
ser=[];P=[]
for t in range(10):
    p=np.r_[rng.normal(0,.4,3),rng.normal(0,.006,3)]*(t>0);P.append(p);A=np.linalg.inv(T._rigid(p))
    q=((g3-c)*zo@A[:3,:3].T+A[:3,3])/zo+c;ser.append(ndimage.map_coordinates(im,q.T,order=1,mode='nearest').reshape(im.shape))
mm=T.realign(np.stack(ser,-1).astype(np.float32),zo);rel=[mm[t]@np.linalg.inv(mm[0]) for t in range(10)]
e=[np.abs(T._params(rel[t])-P[t]) for t in range(10)];print('realign err mm/rad',np.max(e,0).round(4))
E
pip list 2>/dev/null | grep -i -E "numba|nibabel|scipy|ants|pandas"; python3 $TMPDIR/t.py
```

```
Exit code 1
Traceback (most recent call last):
  File "/tmp/claude-1001/t.py", line 2, in <module>
    import numpy as np
ModuleNotFoundError: No module named 'numpy'
```

**Agent**

The Python packages are missing, so I'm installing them into a temporary virtual environment.

**Agent calls Bash**

```bash
cd $TMPDIR && python3 -m venv v 2>&1 | tail -2; v/bin/pip install -q numpy scipy pandas requests nibabel numba 2>&1 | tail -3; v/bin/python arch.py; cd  && PYTHONDONTWRITEBYTECODE=1 $TMPDIR/v/bin/python $TMPDIR/t.py
```

**Agent calls Bash**

```bash
cd  sed -n '45p;289,293p;351,365p' paper/*.txt | cut -c800-4000; mkdir -p $TMPDIR/im; python3 - <<'E'
import json,base64,os
for nb in ('cognition_and_resting_state','task_fmri'):
    for i,c in enumerate(json.load(open(nb+'.ipynb'))['cells']):
        for j,o in enumerate(c.get('outputs',[])):
            if 'image/png' in o.get('data',{}): open(f"{os.environ['TMPDIR']}/im/{nb[:4]}_{i}.png",'wb').write(base64.b64decode(o['data']['image/png']))
E
ls $TMPDIR/im
```

```
Exit code 1

[notice] A new release of pip is available: 26.2.2 -> 26.3.1
[notice] To update, run: /tmp/claude-1001/v/bin/python3 -m pip install --upgrade pip
{'data': {'dataset': {'snapshots': [{'tag': '1.0.0', 'created': '2023-02-07T16:50:14.000Z'}, {'tag': '1.1.0', 'created': '2023-08-25T19:51:47.000Z'}, {'tag': '1.1.1', 'created': '2023-08-26T00:21:56.000Z'}, {'tag': '1.1.2', 'created': '2023-11-07T22:22:26.000Z'}, {'tag': '1.1.3', 'created': '2023-11-10T01:58:42.000Z'}, {'tag': '1.1.4', 'created': '2024-09-13T14:55:04.000Z'}, {'tag': '1.2.0', 'created': '2026-10-01T17:53:59.000Z'}]}}, 'extensions': {'openneuro': {'version': '5.14.0'}}}
1.0.0 515 Counter({'sub-N/anat/sub-N_T1w.json': 74, 'sub-N/anat/sub-N_T1w.nii.gz': 74, 'sub-N/func/sub-N_task-resting_bold.json': 73, 'sub-N/func/sub-N_task-resting_bold.nii.gz': 73, 'sub-N/func/sub-N_task-sternberg_bold.json': 71, 'sub-N/func/sub-N_task-sternberg_bold.nii.gz': 71, 'sub-N/func/sub-N_task-sternberg_events.tsv': 71, 'CHANGES': 1, 'README': 1, 'dataset_description.json': 1, 'participants.json': 1, 'participants.tsv': 1})
1.1.0 515 Counter({'sub-N/anat/sub-N_T1w.json': 74, 'sub-N/anat/sub-N_T1w.nii.gz': 74, 'sub-N/func/sub-N_task-resting_bold.json': 73, 'sub-N/func/sub-N_task-resting_bold.nii.gz': 73, 'sub-N/func/sub-N_task-sternberg_bold.json': 71, 'sub-N/func/sub-N_task-sternberg_bold.nii.gz': 71, 'sub-N/func/sub-N_task-sternberg_events.tsv': 71, 'CHANGES': 1, 'README': 1, 'dataset_description.json': 1, 'participants.json': 1, 'participants.tsv': 1})
1.1.1 459 Counter({'sub-N/anat/sub-N_T1w.json': 66, 'sub-N/anat/sub-N_T1w.nii.gz': 66, 'sub-N/func/sub-N_task-resting_bold.json': 65, 'sub-N/func/sub-N_task-resting_bold.nii.gz': 65, 'sub-N/func/sub-N_task-sternberg_bold.json': 63, 'sub-N/func/sub-N_task-sternberg_bold.nii.gz': 63, 'sub-N/func/sub-N_task-sternberg_events.tsv': 63, 'CHANGES': 1, 'README': 1, 'dataset_description.json': 1, 'participants.json': 1, 'participants.tsv': 1})
1.1.2 459 Counter({'sub-N/anat/sub
[... 81 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1; PY=$TMPDIR/v/bin/python
H='import sys; sys.path.insert(0,".")
import numpy as np
from scipy import ndimage,stats
import tle_stats as S
rng=np.random.default_rng(1)
'
cat > $TMPDIR/n.py <<E
$H
from tle_rest import PAIRS,N
g=np.r_[np.zeros(25),np.ones(21)];D=np.column_stack([1-g,np.ones(46)]);ps=[]
for i in range(60):
    c=S.nbs(rng.normal(size=(46,210)),D,0,PAIRS,N,rng,n_perm=150)
    ps.append([min([x[1] for x in c]+[1]),min([x[2] for x in c]+[1])])
print('nbs null reject (nominal .05)',(np.array(ps)<.05).mean(0))
E
cat > $TMPDIR/g.py <<E
$H
sh=(30,30,30);M=np.ones(sh,bool);hit=0;K=60
for i in range(K):
    e=np.stack([ndimage.gaussian_filter(rng.normal(size=sh),1.5) for _ in range(30)]).reshape(30,-1);e/=e.std()
    z,_,r=S.flame1(e,np.full_like(e,.05),np.ones((30,1)),np.array([1.]))
    d,_,fw=S.smoothness(r,M);hit+=len(S.grf_clusters(z.reshape(sh),M,d)[1])>0
print('grf FWE (nominal .05)',hit/K,'fwhm vox',fw,'expect',1.5*2.3548)
E
cat > $TMPDIR/r.py <<E
$H
import tle_fmri as T
im=ndimage.gaussian_filter(rng.normal(size=(40,40,24)),3);im=(im-im.min())/np.ptp(im)*1000
g3=np.stack(np.meshgrid(*[np.arange(k) for k in im.shape],indexing='ij'),-1).reshape(-1,3);c=(np.array(im.shape)-1)/2;zo=np.array([2,2,3.])
ser=[];P=[]
for t in range(8):
    p=np.r_[rng.normal(0,.4,3),rng.normal(0,.006,3)]*(t>0);P.append(p);A=np.linalg.inv(T._rigid(p))
    q=((g3-c)*zo@A[:3,:3].T+A[:3,3])/zo+c;ser.append(ndimage.map_coordinates(im,q.T,order=1,mode='nearest').reshape(im.shape))
mm=T.realign(np.stack(ser,-1).astype(np.float32),zo)
print('realign max err mm/rad',np.max([np.abs(T._params(mm[t]@np.linalg.inv(mm[0]))-P[t]) for t in range(8)],0).round(4))
# slice timing: linear ramp + sinusoid
tt=np.arange(50)*2.; st=[0,1,.5]; d=np.stack([np.sin(2*np.pi*.03*(tt+s)) for s in st])[None,None]
o=T.slice_time(d.copy().astype(np.float32),st); print('slice-time err',np.abs(o[0,0,:,2:-2]-np.sin(2*np.pi*.03*(tt[2:-2]+1))).max())
E
cat > $TMPDIR/s.py <<E
$H
# smooth null data: how many voxels pass when something passes?
sh=(30,30,30);M=np.ones(sh,bool);nei=S.neighbours(M);g=np.r_[np.zeros(25,int),np.ones(21,int)];out=[]
for i in range(60):
    y=np.stack([ndimage.gaussian_filter(rng.normal(size=sh),1.27) for _ in range(46)]).reshape(46,-1)
    t,obs,mx=S.randomise(y,g,nei,i,60)
    for k in (0,1):
        p=(mx[:,k][:,None]>=obs[k][None]-1e-9).mean(0);out.append((p.min(),(p<.05).sum()))
out=np.array(out);print('TFCE null FWE',(out[:,0]<.05).mean(),'n voxels when p<.05',sorted(out[out[:,0]<.05,1].astype(int)))
E
cat > $TMPDIR/o.py <<'E'
import requests
def q(s): return requests.post("https://openneuro.org/crn/graphql",json={"query":s},timeout=60).json()
for t in ('1.0.0','1.1.0','1.1.4'):
    f={x['filename']:x for x in q('query{snapshot(datasetId:"ds004469",tag:"%s"){files(recursive:true){filename id urls}}}'%t)['data']['snapshot']['files']}
    print(t,requests.get(f['participants.tsv']['urls'][0],timeout=60).text.split('\n')[0])
    hs=set()
    for n in [k for k in f if k.endswith('events.tsv')][:12 if t=='1.0.0' else 3]:
        hs.add(requests.get(f[n]['urls'][0],timeout=60).text.split('\n')[0])
    print('  events headers',hs)
E
for s in n g r s o; do (timeout 240 $PY $TMPDIR/$s.py > $TMPDIR/$s.out 2>&1) & done; wait; tail -n 8 $TMPDIR/{n,g,r,s,o}.out; nproc
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/im/cogn_56.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/im/cogn_58.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/im/task_6.png"
}
```

```
==> /tmp/claude-1001/n.out <==
nbs null reject (nominal .05) [0.01666667 0.06666667]

==> /tmp/claude-1001/g.out <==
grf FWE (nominal .05) 0.05 fwhm vox [3.52377917 3.50447819 3.48809979] expect 3.5322

==> /tmp/claude-1001/r.out <==
realign max err mm/rad [0.0077 0.0091 0.0166 0.0001 0.0001 0.0003]
slice-time err 0.017712771892547607

==> /tmp/claude-1001/s.out <==
TFCE null FWE 0.03333333333333333 n voxels when p<.05 [np.int64(1), np.int64(1), np.int64(1), np.int64(1)]

==> /tmp/claude-1001/o.out <==
1.0.0 participant_id	Group	hasMTS	TLEside	age	gender	cogPhenotype	IQ	VCI	PR	PS	WMI	VMI	VWMI	IMI	DMI	AMI
  events headers {'onset\tduration\ttrial_type'}
1.1.0 participant_id	Group	hasMTS	TLEside	age	gender	cogPhenotype	IQ	VCI	PR	PS	WMI	VMI	VWMI	IMI	DMI	AMI	cognition_group_comparisons	rs_analysis_fc_conition	task_fmri_vw	task.fmri_cognition
  events headers {'onset\tduration\ttrial_type'}
1.1.4 participant_id	Group	hasMTS	TLEside	age	gender	cogPhenotype	IQ	VCI	PR	PS	WMI	VMI	VWMI	IMI	DMI	AMI	years.onset	Treatements	L.hipp Volume	R.hipp Volume	cognition_group_comparisons	rs_analysis_fc_conition	task_fmri_vw	task.fmri_cognition
  events headers {'onset\tduration\ttrial_type'}
[... 1 more lines not kept]
```

Result: no output.

Result: no output.

Result: no output.

**Agent calls Bash**

```bash
cd  grep -c '^- id:' fajardo-valdez-2024.yaml; grep '^- id:' fajardo-valdez-2024.yaml | nl; grep -c "finding-task-events" $TMPDIR/a.txt; grep -rn "joint" $TMPDIR/a.txt | head; rm -rf __pycache__
```

```
37
     1	- id: fig2-scores-lower-in-tle
     2	- id: fig2-controls-at-norm
     3	- id: fig2-memory-indexes-lowest
     4	- id: s2-subsamples-same-differences
     5	- id: fig3-nbs-dmn-decrease
     6	- id: fig3-nbs-tpn-decrease
     7	- id: fig3-nbs-dmn-tpn-anticorrelation-lost
     8	- id: fig3-edges-fdr
     9	- id: s3-covariates
    10	- id: fig4a-glm-associations
    11	- id: fig4a-sign-within-between
    12	- id: fig4a-example-correlations
    13	- id: inter-hippocampal-fc-delayed-memory
    14	- id: ihipp-iprg-fc-negative
    15	- id: fig4a-edges-also-differ-between-groups
    16	- id: fig4b-ancova-interactions
    17	- id: fig4b-correlated-in-tle-only
    18	- id: pcc-cpos-fc-negative-in-tle
    19	- id: ps-negative-fc-pairs-in-tle
[... 21 more lines not kept]
```

**Agent**

# Verifier report, round 1: doi:10.1371/journal.pone.0295142 on ds004469 v1.2.0

"Cog" is `cognition_and_resting_state.ipynb` and "Task" is `task_fmri.ipynb`. Numbers in brackets are cell indices.

Where a criterion leaves a detail open, I took the best outcome under any reading it allows, and I say where the outcome depends on that reading.

## A. Outcomes

The claims file has 37 claims. My outcomes are 8 reproduced, 5 partially reproduced, 16 not reproduced and 8 blocked.

| Claim | Outcome | Reason |
|---|---|---|
| fig2-scores-lower-in-tle | partially_reproduced | All 9 means are lower in TLE and all 9 have uncorrected p < 0.05. After Bonferroni, 6/8 survive with t and Welch (PS and VCI fail) and 7/8 with U (VMI fails). VWMI fails, as stated. Cog [12] |
| fig2-controls-at-norm | reproduced | 18 of 18 means are within tolerance; the largest difference is 1.08 points. Cog [14] |
| fig2-memory-indexes-lowest | reproduced | The four lowest TLE means are IMI, DMI, AMI and VMI. Cog [16] |
| s2-subsamples-same-differences | partially_reproduced | At n = 46, 8/8 survive under every test. At n = 49, 5/8 survive with t and Welch and 6/8 with U. Cog [18] |
| fig3-nbs-dmn-decrease | reproduced (depends on reading) | The DMN block run gives 6/6 nodes, p 0.004 by extent and 0.002 by intensity. On the whole matrix, intensity passes (p = 0.034) but the component also joins I.POS, which is only partial. With Power FD it has 5 of the 6 nodes, DMN only, p = 0.034. Whole-matrix extent never passes. Cog [27] |
| fig3-nbs-tpn-decrease | not_reproduced | The PCG/I.INS/C.INS component has p ≥ 0.55 on the whole matrix and ≥ 0.27 in the TPN block. Cog [28] |
| fig3-nbs-dmn-tpn-anticorrelation-lost | not_reproduced | Only single-edge components appear, with p ≥ 0.27. Group means go the stated way (−0.084 and −0.009), but no component is significant. Cog [29] |
| fig3-edges-fdr | not_reproduced | Both edges are lower in TLE (p = 0.0009 and 0.028), but FDR p is 0.09 and 0.54. Only C.MTG-I.MTG passes. Cog [31] |
| s3-covariates | not_reproduced | 1 to 6 edges pass all seven models, against 9 ± 0.9. One edge passes FDR in the MTS model under every reading, and NBS intensity passes in several models (for example 0.027), so both parts fail. Cog [33] |
| fig4a-glm-associations | not_reproduced | G1 gives 43 to 46 pairs (the range is 47.7 to 58.3), and only 11 to 15 of the 53 are the paper's (27 needed). Cog [35] |
| fig4a-sign-within-between | reproduced | Main pipeline, G1: 23/25 within-network pairs are positive (92%) and 21/21 DMN-TPN pairs negative. Under Power FD the within share is 88% (G1) or 75% (G2), which is partial. Cog [37] |
| fig4a-example-correlations | partially_reproduced | r = 0.375 (p = 0.010) and −0.39 (p = 0.007). The signs are right; both are out of tolerance. Cog [40] |
| inter-hippocampal-fc-delayed-memory | reproduced | G1 p = 0.0005, positive slope, r = 0.468 against 0.45 ± 0.045. It fails under G2 (p = 0.049), and r is out of tolerance under Power FD. Cog [41] |
| ihipp-iprg-fc-negative | partially_reproduced | G1 passes for WMI (0.0024) and VCI (0.0027) and fails for AMI (0.045) and IMI (0.054). Cog [42] |
| fig4a-edges-also-differ-between-groups | not_reproduced | The share is at most 0.18 under (a), (b) and (c). Cog [44] |
| fig4b-ancova-interactions | not_reproduced | 6 to 11 pairs are found, but only 1 or 2 of the paper's eight (4 needed). About 10 are expected by chance. Cog [46] |
| fig4b-correlated-in-tle-only | not_reproduced | 3 or 4 of 8 pairs are significant in TLE (5 needed). C.HIPP-I.FP with VWMI has r = 0.37 against 0.74. Cog [48] |
| pcc-cpos-fc-negative-in-tle | partially_reproduced (low confidence) | Under Power FD both TLE correlations are negative with p < 0.05 (0.029 and 0.021). Under the notebook's main pipeline PS has p = 0.054, which is not_reproduced. No interaction passes 0.0055. Cog [50] |
| ps-negative-fc-pairs-in-tle | not_reproduced | I.PPL-I.SMG holds (r = −0.56, interaction p = 0.0047). I.PrG-I.FP is null (r = −0.05, p = 0.84). Cog [52] |
| accuracy-no-group-difference, accuracy-wmi-correlation, accuracy-load-effect, accuracy-controls-2-vs-4, accuracy-no-interaction (5 claims) | blocked: data_missing | The archive has no responses or digit loads (see below). |
| rt-group-effect, rt-load-effect-controls, rt-no-interaction (3 claims) | blocked: data_missing | The archive has no reaction times, correctness or loads (see below). |
| fig5b-retention-activation | reproduced | 10/10 regions under D2 in the pooled map and in both groups apart. D1 gives 8/10 pooled and 0/10 in both groups, but D1 is mis-scaled (problem 1). Task [6] |
| fig5c-iprg-iins-lower-in-tle | reproduced | Both regions pass FDR at the T2 and T3 coordinates in all four judged models, by t and by U. At T1, 0 or 1 passes. Task [10] |
| contralateral-frontal-operculum-greater | not_reproduced | No TLE > controls cluster. The sphere is lower in TLE (p about 0.01), the opposite direction. Task [12] |
| fig5c-controls-greater-everywhere | reproduced (fragile) | 9/9 regions only for D2 with T3, at both smoothings. The other 10 of the 12 judged readings give 7 or 8, which is partial. C.MFG differs by only 0.013%. Task [14] |
| fig6a-bold-score-correlation | not_reproduced | The VWMI clusters are frontal (main one at −36, 36, 32), with no parietal voxels. r at the paper's coordinate is 0.12 to 0.17, and the cluster mean gives 0.60, also out of tolerance. Task [17] |
| fig6b-bold-score-group-interaction | not_reproduced | No AMI or DMI cluster in the active regions, which the legend and criterion require. The whole-brain search finds a contralateral DMI cluster (56, −42, 40), which would be partial. Task [19] |
| fig6b-positive-in-tle-only | not_reproduced | At the coordinate, TLE r is 0.23 to 0.33 with p ≥ 0.096. The r of about 0.52 comes from a whole-brain cluster selected for this same interaction, so it is circular. Task [21] |
| fig6c-insula-seeds | not_reproduced | 5000 permutations: smallest controls > TLE p is 0.058 (I.INS) and 0.243 (C.INS). Cog [56] |
| fig6c-ismg-ifp-seeds | not_reproduced | Smallest p is 0.814 and 0.207. Cog [58] |
| fig6c-hippocampal-seeds | not_reproduced | Neither direction passes for either seed. Controls > TLE is 0.112 for both, although t is about 3 at the other hippocampus. Cog [60] |

**Blocked claims, checked on the archive.**
- I queried the file list of all seven snapshots, 1.0.0 to 1.2.0. None has a behavioural file or an events sidecar.
- The events headers I opened in 1.0.0, 1.1.0 and 1.1.4 (a sample), and the one 1.2.0 file I read, hold only `onset`, `duration` and `trial_type`. Cog [6] shows the same for all 63 files in 1.2.0.
- The task BOLD JSON has only acquisition fields.
- `participants.tsv` has no task performance column in 1.0.0, 1.1.0, 1.1.4 or 1.2.0.
- Only WMI is available for `accuracy-wmi-correlation`. No part of the eight claims can be tested.

## B. Problems

1. **[affects a conclusion] The D1 contrast is wrong (`tle_task.CONS`, `tle_task.design`).**
   - The weights (−1/6, 5/6, −1/6) hold for unscaled regressors, but `design` scales each stage regressor to a maximum of 1. The raw maxima are about 0.54, 0.93 and 0.54.
   - The correct weights are about (−0.29, 0.83, −0.29). A synthetic pseudo-inverse check gave 1.24 where the notebook's contrast gave 1.42.
   - Every D1 row in Task [6] to [21] is therefore not the stated reading. D2 carries the fig5b and fig5c outcomes. The D1 parts of fig6a, fig6b and fig5c-controls-greater-everywhere are unsupported.

2. **[affects a conclusion] The stated reason for the main resting pipeline is not supported (`tle_fmri.PIPES`/`MAIN`).**
   - The docstring says "jenkinson" is closest to the authors' matrices. Cog [23] shows that only for the group mean (0.973 against 0.971).
   - "power" is better on subjects matched (46 against 45) and on median r (0.651 against 0.648).
   - The choice decides pcc-cpos, and it changes the level for fig4a-sign, inter-hippocampal and the whole-matrix DMN component.

3. **[affects a conclusion] Two of the four pipelines never reach the claims (Cog [24], `READ`).**
   - "joint" and "joint-jenkinson" are computed and then dropped, and their claim-level results are not shown.
   - The Methods list the band-pass inside the nuisance matrix, so "joint" is arguably the literal reading.

4. **[affects a conclusion] The second reading for the BOLD interaction was not run (Task [19]).**
   - The criterion gives fig6b the same readings as fig6a, including ROI means with FDR. Only the voxelwise test was run.

5. **[affects a conclusion] The voxelwise fig6a model uses only BOLD adjusted for group (`tle_task.score_map`, "glm").**
   - Cog [24] shows that the authors' 53 pairs come from entering FC first, and the Methods say the BOLD models are the same.
   - The BOLD-first reading was run only on ROI means, where it gives many more hits. It could change the count of indexes, though not the r at the VWMI coordinate.

6. **[affects a conclusion] Seed maps were run under one pipeline only (Cog [54], `rest_measures`).**
   - I.INS has p = 0.058, close enough to the threshold that Power FD could make fig6c-insula-seeds partial.
   - The Pearson r scale, a named reading, has only 200 permutations where the criterion asks for 5000.

7. **[does not affect a conclusion] The whole-brain search in Task [16] to [21] is outside the criterion.** It should be labelled a variant, and its cluster must not be used to upgrade fig6b or fig6b-positive.

8. **[does not affect a conclusion] The load and error regressors are missing (Task [0], `tle_task`).** The files make this unavoidable, and it is disclosed. The task maps are therefore a three-stage approximation of the paper's model, even under D2.

9. **[does not affect a conclusion] T3 is a mixed reading (`roi_coordinates`).** JLC and C.MFG come from this notebook's own maxima. This is disclosed, but C.MFG is the region that decides 9/9 against 8/9.

10. **[does not affect a conclusion] The group difference in motion is not followed up (Task [3]).** FD is higher in TLE (0.193 against 0.150 mm, p = 0.037). The fig5c group differences have no motion sensitivity check.

11. **[does not affect a conclusion] The task group mask is small (Task [3]).** It keeps 161,101 of 228,483 brain voxels (71%), and the notebook does not show where the losses are.

12. **[does not affect a conclusion] Group-level choices taken from the authors' matrices (Cog [24], [25]).** G1 and Fisher z were adopted because they return the paper's 53 and 8 pairs. This is disclosed, the alternatives are shown, and the claims file independently favours G1.

13. **[does not affect a conclusion] A dangling reference (Task [0]).** It cites `finding-task-events` in the first notebook, and no such label exists in the version I was given.

**Checks that passed**
- The participant flags match the claims file's exclusion lists for all four samples.
- The `hasMTS` recoding is justified by the volumes and the count of 17.
- On synthetic data, TFCE matches brute force to 0.07%, and its null family-wise error is 0.03.
- NBS null rejection is 0.02 by extent and 0.07 by intensity (60 simulations).
- FLAME with GRF gives a family-wise error of 0.05 (60 simulations).
- Realignment recovers motion to under 0.02 mm, and slice timing is correct.
- I found no hard-coded result. The constants taken from the paper are used as references, and the authors' repository map sets the T2 coordinates.

**Claims file against the paper:** I found no misreading in the passages I checked. The restriction to active regions in fig6a and fig6b matches the Figure 6 legend.

## C. What I could not check

- **Claims under the "joint" pipelines.** Add them to `READ` in Cog [24].
- **D1 results with correct weights.** Rerun with regressors left unscaled, or with the weights rescaled.
- **The ROI-level BOLD by group interaction, and the BOLD-first voxelwise GLM.** Add a table to Task [17] and [19].
- **Seed maps under Power FD, and the r scale at 5000 permutations.** Add them to Cog [54].
- **Registration of EPI to T1 and the right-TLE flip, per subject.** Only T1-to-template r is printed (minimum 0.77). An EPI-to-T1 similarity value or overlay per subject would settle it. The match to the authors' matrices is good indirect evidence for the resting runs only.
- **Event timing against the images.** The comment in Task [3] promises a check with the stage responses, but only retention is printed. Encoding and retrieval responses in visual and motor cortex would do it.
- **Figures 1 to 6 and S1 to S5.** They were not in my materials, so values the claims file read from figures rest on its second reader.

## End of run

27 turns, 4 minutes, $1.97 at API prices, result: success.
