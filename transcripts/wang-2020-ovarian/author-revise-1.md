# wang-2020-ovarian · author-revise-1 · run 53000247087

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls -R entries/wang-2020-ovarian transcripts/wang-2020-ovarian questions paper | head -80; cat transcripts/wang-2020-ovarian/verifier-1-report.md; wc docs/protocol.md
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
Thu Dec 31 16:51:35 UTC 2026
entries/wang-2020-ovarian:
README.md
entry.yaml
group_stats.py
midbrain_fc.py
reproduce_wang_2020_ovarian.ipynb
requirements.in
requirements.lock.txt

paper:
10.1371-journal.pone.0237032.supp-pone.0237032.s004.docx
10.1371-journal.pone.0237032.supp-pone.0237032.s005.docx
10.1371-journal.pone.0237032.supp-pone.0237032.s006.docx
10.1371-journal.pone.0237032.supp-pone.0237032.s007.docx
10.1371-journal.pone.0237032.txt

questions:
README.md
adams-2017.yaml
[... 159 more lines not kept]
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/41644e92-e976-429d-8a9f-4463dd9cffde/tool-results/bosgkk65k.txt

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

**Agent calls Bash**

```bash
sed -n 45,440p docs/protocol.md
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
[... 376 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 440,819p docs/protocol.md
```

```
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
  notebook limit, over the time left (see "Time" above), or over 12 GB of
  memory, record the claim as blocked, `too_large`, with the estimate, and do
  not run it. To survey the dataset, read each file's
  metadata and array shapes, not its data.

The notebook has these parts, in this order:

1. **Header.** The paper, the dataset and version, the text the claims file
   was written from, and a table of the claims saying which are tested and which blocked.
2. **Data check.** A cell tagged `sanity` that prints what was loaded: counts
[... 360 more lines not kept]
```

**Agent calls Bash**

```bash
find . -name '*wang-2020-ovarian*' -not -path './.git/*'; cat entries/wang-2020-ovarian/entry.yaml | head -60; wc entries/wang-2020-ovarian/*; nproc; free -g; df -h . ; ls -la; ls transcripts/wang-2020-ovarian
```

```
./executed/wang-2020-ovarian
./executed/wang-2020-ovarian/.venv/share/jupyter/kernels/registry-wang-2020-ovarian
./entries/wang-2020-ovarian
./papers/datasets/wang-2020-ovarian.yaml
./attempts/wang-2020-ovarian-01.yaml
./transcripts/wang-2020-ovarian
./claims/wang-2020-ovarian.yaml
schema_version: 1
name: wang-2020-ovarian
type: reproduction
title: Ovarian hormones, BIS/BAS and midbrain connectivity (Wang et al. 2020)
description: Tests the findings of Wang et al. (2020) on OpenNeuro ds003114, which holds the hormone
  levels, BIS/BAS scores, T1 images and resting-state fMRI of 49 women in two phases of the menstrual
  cycle. It repeats the behavioural tests, then preprocesses the images and tests the connectivity of
  the ventral tegmental area and substantia nigra with the whole brain and with prefrontal regions,
  under every reading of the methods the paper leaves open.
license: Apache-2.0
python: "3.13"
notebooks:
- path: reproduce_wang_2020_ovarian.ipynb
[... 92 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/wang-2020-ovarian/midbrain_fc.py
```

```
"""Loading, preprocessing, seed connectivity and SPM-style cluster inference for OPENNEURO:ds003114, snapshot 1.0.1
(Wang et al. 2020, PLoS ONE 15(8), e0237032, doi:10.1371/journal.pone.0237032).

Everything is read into memory from openneuro:ds003114/1.0.1; the only files written are the registration
transforms ANTs makes, in a temporary directory that is removed.

Where the parameters come from
- Claims file, "SHARED IMAGING METHOD" (citing Methods, Preprocessing): order of steps, Friston 24 regressors, white
  matter and CSF signals, linear and quadratic trends, 4 mm FWHM smoothing, 0.001 to 0.08 Hz, seeds of 6 mm radius.
- Methods, Image acquisition: the first ten volumes are discarded.
- Claims file, O1 to O4: the readings that are run (cluster-forming threshold, normalisation, covariates, ROI pairs).
- Substitution (a deviation): SPM8 and DPABI need MATLAB, which a locked Python environment cannot hold. Slice timing,
  realignment, coregistration, regression, smoothing, filtering, the regressions and the cluster inference are written here after SPM's
  algorithms; the nonlinear registrations and the segmentation are made with ANTs in place of SPM's.
- Standard choices the paper does not state (claims file, O7): slice timing to the slice acquired in the middle of the
  TR; 3 mm grid of 61 x 73 x 61 voxels (all printed peaks are multiples of 3 mm); white matter and CSF masks from
  SPM8's tissue priors at 0.9 and 0.7, and analysis mask from SPM's brain prior at 0.5 (these are DPABI's own
  masks); Fisher Z maps; no global signal regression.
"""
import functools
[... 501 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/wang-2020-ovarian/group_stats.py entries/wang-2020-ovarian/README.md entries/wang-2020-ovarian/requirements.in; ls -laR executed/wang-2020-ovarian --ignore=.venv | head -40; cat transcripts/wang-2020-ovarian/author-report.md
```

```
"""Behavioural tests, voxelwise regressions and cluster inference for the claims of Wang et al. (2020) on
openneuro:ds003114/1.0.1.

- The behavioural tests are those the claims file names (independent t-tests with 47 degrees of freedom, Pearson and
  partial correlations, PROCESS Model 1 as an ordinary regression with an interaction).
- `cluster_table` follows SPM (spm_est_smoothness, spm_resels_vol, spm_ECdensity and spm_P_RF of
  github.com/spm/spm12 at commit 03ac9473): one-sided voxel threshold, clusters of voxels that share a face or an edge,
  smoothness from the standardised residuals, and the family-wise error corrected p of a cluster's extent.
- `at_printed` is the claims file's SHARED LOCATION RULE (a voxel within 6 mm of a printed peak).
"""
import numpy as np
import pandas as pd
import statsmodels.api as sm
from scipy import ndimage as ndi
from scipy import stats
from scipy.special import gamma, gammaln

from midbrain_fc import GRID, SHAPE, grid_xyz

EDGE = ndi.generate_binary_structure(3, 2)      # 18 neighbours, as spm_clusters
[... 330 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/wang-2020-ovarian; python3 - <<'E'
import json
nb=json.load(open('reproduce_wang_2020_ovarian.ipynb'))
for i,c in enumerate(nb['cells'][:35]):
    print(f"\n#### {i} {c['cell_type']} {c['metadata'].get('tags','')} id={c.get('id')}"); print(''.join(c['source']))
E
```

```
#### 0 markdown  id=cell-00
# Reproducing Wang et al. (2020) from OpenNeuro ds003114

Paper: Wang J-X, Zhuang J-Y, Fu L, Lei Q, Fan M, Zhang W (2020). How ovarian hormones influence the behavioral activation
and inhibition system through the dopamine pathway. *PLoS ONE* 15(8), e0237032.
[doi:10.1371/journal.pone.0237032](https://doi.org/10.1371/journal.pone.0237032). The claims file was written from the full text in
PubMed Central (PMC7425921) and the supplementary tables S1 to S4.

Dataset: [OPENNEURO:ds003114](https://openneuro.org/datasets/ds003114/versions/1.0.1), snapshot 1.0.1,
[doi:10.18112/openneuro.ds003114.v1.0.1](https://doi.org/10.18112/openneuro.ds003114.v1.0.1). The paper cites no version. This is the
most recent snapshot; the only other one, 1.0.0, differs in `CHANGES` and `dataset_description.json` alone (shown below). Each file's `id` is
its checksum: `participants.tsv` is git blob 07b4c075fb6e796712dc0a260f8f6a4a382172b2, and `midbrain_fc.files()` lists the `id` of every image read.

Outside inputs: SPM's tissue priors, brain prior and EPI template (github.com/spm/spm12 at commit 03ac9473), the MNI152NLin6Asym T1
template (TemplateFlow), and the AAL atlas. They stand in for the parts of SPM8 and DPABI the paper used.

| Claim | Tested here |
|---|---|
| demographics-age-no-difference | tested |
| fig1-prog-higher-in-lp | tested |
[... 288 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/wang-2020-ovarian; python3 - <<'E'
import json
nb=json.load(open('reproduce_wang_2020_ovarian.ipynb'))
for i,c in enumerate(nb['cells'][35:],35):
    print(f"\n#### {i} {c['cell_type']} {c['metadata'].get('tags','')}"); print(''.join(c['source']))
E
```

```
<persisted-output>
Output too large (32KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/41644e92-e976-429d-8a9f-4463dd9cffde/tool-results/bk8n5ooxx.txt

Preview (first 2KB):
#### 35 markdown 
**Result: reproduced.** None of the seven correlations is significant, partial (smallest p = 0.229) or zero-order (smallest p = 0.170). The partial values equal those of Table 3.

#### 36 markdown 
### fig2-prog-moderates-e2-bis

> Progesterone moderates the relation between estradiol and BIS scores, a significant E2 by PROG interaction with a positive coefficient.

#### 37 code ['claim:fig2-prog-moderates-e2-bis']
bis = gs.moderation(d, d.BIS)
print(f"BIS = E2 + PROG + E2 x PROG, n = {len(d)}: interaction b = {bis['b_int']:.4f}, F(1,{bis['df']}) = {bis['F']:.3f}, p = {bis['p']:.4f}"
      f" (paper 0.002, 4.494, 0.040)")
print(f"E2 coefficient {bis['b_E2']:.3f}, p = {bis['p_E2']:.3f} (paper -0.245, 0.160)")
loo = pd.DataFrame([dict(sub=s, **{k: v for k, v in gs.moderation(x, x.BIS).items() if k in ("b_int", "F", "p")})
                    for s in d["sub"] for x in [d[d["sub"] != s]]])
print(f"leaving out one woman at a time: p from {loo.p.min():.4f} to {loo.p.max():.4f}; p is 0.05 or more without "
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 45,230p /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/41644e92-e976-429d-8a9f-4463dd9cffde/tool-results/bk8n5ooxx.txt
```

```
f"{d.PROG.mean() + 2 * d.PROG.std():.3f}, mean - 1 SD {d.PROG.mean() - d.PROG.std():.3f}; women above 339.244: {(d.PROG > 339.244).sum()}")

#### 41 markdown 
**Result: reproduced.** The effect of E2 on BIS is 0.348 at PROG = 339.244 (p = 0.070) and -0.232 at 7.210 (p = 0.170), both within tolerance and neither significant. The first three rows match S2 Table to within 0.001 in the effect; the last is 0.348 where the table prints 0.365. The level labelled -1 SD, 7.210, is the lowest PROG in the sample. Four women have PROG above 339.244.

#### 42 markdown 
### no-other-bisbas-moderation

> Progesterone does not moderate the relation between estradiol and any BAS subscale.

#### 43 code ['claim:no-other-bisbas-moderation']
for v in ("BASr", "BASd", "BASf"):
    m = gs.moderation(d, d[v])
    print(f"{SCORES[v]}: interaction b = {m['b_int']:.5f}, F(1,{m['df']}) = {m['F']:.3f}, p = {m['p']:.3f}")

#### 44 markdown 
**Result: reproduced.** No interaction is significant for the three BAS subscales (p = 0.538, 0.806 and 0.390).

#### 45 markdown 
## Whole-brain connectivity
[... 165 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 230,460p /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/41644e92-e976-429d-8a9f-4463dd9cffde/tool-results/bk8n5ooxx.txt
```

```
#### 63 code ['claim:tab5-bas-drive-vta-reward']
w_drive = location_claim("VTA", "BASd", 1, {"medial frontal": [(-3, 51, -6), (0, 42, 6), (0, 54, 6)],
                         "right striatum": [(18, 18, -12), (9, 15, -18), (18, 27, -6)]}, count(2))
T, maps, info = gs.regression(R, gs.subsets(d)[gs.LEAD], "a", "VTA", "BASd", ["age"], mask["a"], .001)
c = T[(T.sign == 1) & T.sig]
xyz = fc.grid_xyz()[:, np.isin(maps[1], c.label).ravel()]
print("\ndistance from the significant cluster(s) of the deciding reading to the nearest printed medial frontal peak (mm):",
      round(min(np.linalg.norm(xyz - np.array(p)[:, None], axis=0).min() for p in [(-3, 51, -6), (0, 42, 6), (0, 54, 6)]), 1) if len(c) else "no cluster")

#### 64 markdown 
**Result: not reproduced.** BAS drive has no significant positive cluster for the VTA. T at the printed peaks lies between about -1.9 and 1.3 in the medial frontal cortex and between 0.2 and 2.6 in the striatum (printed peaks are listed in the claims file). No reading finds either cluster.

#### 65 markdown 
### tab5-bas-reward-rsn-negative

> Higher BAS-reward responsiveness goes with weaker connectivity between the right SN and the dlPFC, for which the table lists three left frontal clusters (superior, medial superior and inferior frontal gyri), and with a right cerebellar cluster.

#### 66 code ['claim:tab5-bas-reward-rsn-negative']
frontal = ("left superior frontal", "left IFG", "left BA 10")
w_rew = location_claim("R SN", "BASr", -1, {"left superior frontal": [(-6, 42, 54), (-21, 36, 51)], "right cerebellum": [(6, -51, -48)],
[... 210 more lines not kept]
```

**Agent calls Bash**

```bash
cd ../..; cat attempts/wang-2020-ovarian-01.yaml | head -330
```

```
schema_version: 3
id: wang-2020-ovarian-01
datasets:
- archive: openneuro
  id: ds003114
  version: 1.0.1
  doi: 10.18112/openneuro.ds003114.v1.0.1
  relation: primary
paper: doi:10.1371/journal.pone.0237032
date: '2026-12-31'
entry: wang-2020-ovarian
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-6
    protocol: pilot-20
  runner:
[... 310 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat attempts/wang-2020-ovarian-01.yaml | tail -n +331; cat executed/wang-2020-ovarian/result.json executed/wang-2020-ovarian/.clean-run.json; cat protocol.lock; ls questions/wang*
```

```
notebook: reproduce_wang_2020_ovarian.ipynb
  output: claim:tab5-bas-reward-rsn-negative
  notes: No significant negative cluster in the deciding reading. T at the printed peaks lies between
    -2.58 and 0.49 (printed 3.41 to 5.76 in size). None of the 30 readings finds any of the four clusters.
  deviations:
  - SPM8 and DPABI V3.2 are replaced. Slice timing, realignment, coregistration, regression, smoothing,
    filtering, the voxelwise tests and the cluster-level FWE correction are written after SPM's algorithms;
    the segmentation and the nonlinear registrations are made with ANTs.
  - Standard choices for what the paper does not state (claims file, O5 and O7). Slice timing to the middle
    slice in time, white matter and CSF masks from SPM's priors at 0.9 and 0.7, SPM's brain prior at 0.5
    as mask less voxels without signal, a 3 mm grid, Fisher Z maps, no global signal regression.
  - The nuisance regression follows the paper, but the images are interpolated once, to MNI space, before
    it. The registration settings were chosen on alignment with the templates, not on any claim.
  - 44 women where the paper has 49. The three runs with part of the brain cut away and both women of
    the shared recording are left out. The other choices, up to all 49 files, are shown. Leaving out the
    pair was decided before any image result was seen, the cut runs after a first look at the results.
  - The registrations sample voxels at random, so they have a seed, made from the paper's key and the
    word registration because all imaging claims share them. The protocol's four further seeds were not
    run for the whole pipeline (50 minutes each). Two earlier full runs, whose registrations were in effect
    unseeded, gave this same outcome, and two participants processed with the seed plus 1000 are compared
[... 285 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import json
nb=json.load(open('executed/wang-2020-ovarian/reproduce_wang_2020_ovarian.ipynb'))
for i,c in enumerate(nb['cells']):
    if c['cell_type']!='code' or not (i<6 or i>38): continue
    print(f"\n#### {i} {c['metadata'].get('tags','')} {c['metadata'].get('execution',{})}")
    for o in c['outputs']:
        t=o.get('text') or o.get('data',{}).get('text/plain','')
        print(''.join(t)[:9000])
E
```

```
<persisted-output>
Output too large (42.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/41644e92-e976-429d-8a9f-4463dd9cffde/tool-results/b8s76dtae.txt

Preview (first 2KB):
#### 1  {'iopub.execute_input': '2026-12-31T15:18:28.913151Z', 'iopub.status.busy': '2026-12-31T15:18:28.912942Z', 'iopub.status.idle': '2026-12-31T15:18:35.581488Z', 'shell.execute_reply': '2026-12-31T15:18:35.580452Z'}
openneuro:ds003114/1.0.1: 155 files, 49 participants
participants.tsv id: 07b4c075fb6e796712dc0a260f8f6a4a382172b2


#### 3  {'iopub.execute_input': '2026-12-31T15:18:35.583912Z', 'iopub.status.busy': '2026-12-31T15:18:35.583658Z', 'iopub.status.idle': '2026-12-31T16:14:47.256385Z', 'shell.execute_reply': '2026-12-31T16:14:47.255397Z'}
48 recordings under three normalisations in 56 min; none failed


#### 5 ['sanity'] {'iopub.execute_input': '2026-12-31T16:14:47.258577Z', 'iopub.status.busy': '2026-12-31T16:14:47.258242Z', 'iopub.status.idle': '2026-12-31T16:15:20.991087Z', 'shell.execute_reply': '2026-12-31T16:15:20.990387Z'}
Participants by group (paper: 25 late FP, 24 mid-LP): {'FP': 25, 'LP': 24} ; sex: <StringArray>
['F']
Length: 1, dtype: str
missing values: 0 ; age 19 to 28 (paper 19 to 28)
         age      E2     PROG    BASr   BASd    BASf     BIS
mean  22.857   5.528  100.965  13.939  12.49  15.041  16.449
[... 16 more lines not kept]
```

**Agent calls Bash**

```bash
f=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/41644e92-e976-429d-8a9f-4463dd9cffde/tool-results/b8s76dtae.txt; sed -n 38,190p $f
```

```
largest shares of the brain mask without signal: {'sub-238': 0.122, 'sub-121': 0.099, 'sub-117': 0.09, 'sub-128': 0.027, 'sub-216': 0.024}
at or over 2.5: {'sub-224': {'max_mm': 2.35, 'max_deg': 2.55}}
analysis mask voxels: {'a': 64675, 'b': 64816, 'c': 67323} of 70651 ; voxels per 6 mm seed: 33 (paper 28)

Mean connectivity of each seed over 44 participants, t at landmarks:
  VTA: {'itself': 16.8, 'R thalamus': 5.6, 'R putamen': 2.0, 'R accumbens': 2.1, 'medial OFC': 3.9}
  R SN: {'itself': 22.2, 'R thalamus': 9.0, 'R putamen': 4.9, 'R accumbens': 4.1, 'medial OFC': 5.0}
  L SN: {'itself': 22.7, 'R thalamus': 8.4, 'R putamen': 5.5, 'R accumbens': 3.6, 'medial OFC': 6.1}


#### 40 ['claim:fig2-conditional-e2-bis-tendencies'] {'iopub.execute_input': '2026-12-31T16:15:34.785196Z', 'iopub.status.busy': '2026-12-31T16:15:34.784993Z', 'iopub.status.idle': '2026-12-31T16:15:34.791422Z', 'shell.execute_reply': '2026-12-31T16:15:34.790591Z'}
   PROG  effect      t     p
  7.210  -0.232 -1.394 0.170
100.965  -0.068 -0.565 0.575
220.105   0.140  1.132 0.264
339.244   0.348  1.856 0.070
paper, S2 Table: -0.232 (t -1.384, p 0.170); -0.068 (-0.565, 0.575); 0.139 (1.132, 0.264); 0.365 (1.882, 0.066)
PROG: minimum 7.21, mean 100.965, mean + 1 SD 220.105, mean + 2 SD 339.244, mean - 1 SD -18.174; women above 339.244: 4


[... 134 more lines not kept]
```

**Agent calls Bash**

```bash
f=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/41644e92-e976-429d-8a9f-4463dd9cffde/tool-results/b8s76dtae.txt; sed -n 190,420p $f
```

```
49 (all files)    a    0.001 age + other hormone      main            1                                      left occipital partially_reproduced
    49 (all files)    a    0.005 age + other hormone      main            3                                      left occipital partially_reproduced
    49 (all files)    a    0.005                 age      main            1                                      left occipital partially_reproduced
    49 (all files)    b    0.005 age + other hormone      main            1                                      left occipital partially_reproduced
    49 (all files)    c    0.005 age + other hormone      main            1                                      left occipital partially_reproduced
                44    a    0.001 age + other hormone 0.01-0.08            0                                                   -       not_reproduced


#### 60 ['claim:tab4-opposite-hormone-parietal'] {'iopub.execute_input': '2026-12-31T16:17:28.184785Z', 'iopub.status.busy': '2026-12-31T16:17:28.184468Z', 'iopub.status.idle': '2026-12-31T16:18:03.017621Z', 'shell.execute_reply': '2026-12-31T16:18:03.017272Z'}
right SN connectivity at (36, -42, 45); the first row is the deciding reading. Paper: T = 4.46 for PROG and -4.66 for E2
                 n norm  p_voxel          covariates      band  T_PROG  cluster_PROG  T_E2  cluster_E2              outcome
                44    a    0.001 age + other hormone      main    0.94         False -2.90       False       not_reproduced
                44    a    0.001                 age      main    0.22         False -2.75       False       not_reproduced
                44    a    0.005 age + other hormone      main    0.94         False -2.90        True partially_reproduced
                44    a    0.005                 age      main    0.22         False -2.75       False       not_reproduced
                44    b    0.001 age + other hormone      main    0.24         False -1.45       False   
[... 215 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/wang-2020-ovarian.yaml | head -170; grep -n "tab4-e2-rsn-negative" -A45 claims/wang-2020-ovarian.yaml; grep -n "D1\|D2" -A8 claims/wang-2020-ovarian.yaml | head -80
```

```
# Claims for Wang, Zhuang, Fu, Lei, Fan & Zhang (2020), "How ovarian hormones influence the
# behavioral activation and inhibition system through the dopamine pathway", PLoS ONE 15(8),
# e0237032, doi:10.1371/journal.pone.0237032, on OPENNEURO:ds003114.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-31,
# protocol as stated in docs/protocol.md (version pilot-20).
#
# Text read: the full text of the published article as served by PubMed Central (PMC7425921, JATS),
# in paper/10.1371-journal.pone.0237032.txt, with Tables 1 to 5 and all legends; and the four
# supplementary tables S1 to S4 (docx). No PDF and no images were supplied, so Figs 1 to 4 and
# S1 to S3 Figs were not seen; only their legends were read. Every number below is printed in the
# text, a table or a supplementary table.
# Code read: none. The paper links no analysis code. It names DPABI V3.2, SPM8, SPSS 19.0 and
# PROCESS (Model 1).
# The dataset's title and README were read (they cite this paper); its files were not looked at.
#
# DATA THE PAPER USED. 53 healthy right-handed women, 19 to 28 years; two excluded for head motion
# (2.5 mm or more, or 2.5 degrees or more) and two for a cycle longer than 30 days. 49 analysed, each
# scanned once, 25 in the late follicular phase (FP) and 24 in the mid-luteal phase (LP), between
# subjects. Per participant: age; menstrual phase group; salivary estradiol (E2) and progesterone
# (PROG) in pg/ml; PANAS positive (PA) and negative (NA) affect, each the mean of 10 items rated 1
[... 323 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i "normaliz\|normalis\|exclu\|covariat\|28 voxel\|voxels\|radius\|head motion\|global" paper/10.1371-journal.pone.0237032.txt | cut -c1-900; grep -ln "verifications:" attempts/*.yaml | head -400 | tail -2; ls schemas tools; cat questions/README.md | head -60
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
date -u; ls executed/wang-2020-ovarian/.venv/bin | head -30; echo $TMPDIR; python3 - <<'E'
p='entries/wang-2020-ovarian/midbrain_fc.py'
s=open(p).read()
s=s.replace('''def sphere(centre, radius=6.0):
    d = np.linalg.norm(grid_xyz() - np.array(centre, float)[:, None], axis=0)
    return (d <= radius + 1e-6).reshape(SHAPE)
''','''def sphere(centre, radius=6.0, edge=True):
    """Voxels within the radius: 33 of the 3 mm grid, or 27 without those whose centre is exactly at 6 mm (edge=False).
    The paper prints 28, which no sphere centred on a voxel of this grid holds."""
    d = np.linalg.norm(grid_xyz() - np.array(centre, float)[:, None], axis=0)
    return (d <= radius + 1e-6 if edge else d < radius - 1e-6).reshape(SHAPE)
''')
s=s.replace('''BANDS = {"main": (0.001, 0.08), "0.01-0.08": (0.01, 0.08)}
''','''BANDS = {"main": (0.001, 0.08), "0.01-0.08": (0.01, 0.08), "27 voxels": (0.001, 0.08)}   # the last with smaller spheres
''')
s=s.replace('''    ball = {k: sphere(c)[mk["wide"]] & covered for k, c in {**SEEDS, **TARGETS}.items()}
    for b in bands:
''','''    for b in bands:
        ball = {k: sphere(c, edge=b != "27 voxels")[mk["wide"]] & covered for k, c in {**SEEDS, **TARGETS}.items()}
''')
open(p,'w').write(s)
E
mkdir -p $TMPDIR/dev; cat > $TMPDIR/dev/prof.py <<'E'
import sys,time; sys.path.insert(0,'entries/wang-2020-ovarian')
import midbrain_fc as fc, cProfile,pstats,resource
fc.files(); fc.masks(); fc.templates()
if __name__=="__main__":
    p=cProfile.Profile(); t=time.time(); r=p.runcall(fc.first_pass,"sub-118"); print(time.time()-t)
    pstats.Stats(p).sort_stats("cumtime").print_stats(45)
    print(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
E
executed/wang-2020-ovarian/.venv/bin/python $TMPDIR/dev/prof.py 2>&1 | cut -c1-150 | tail -75
```

**Agent calls Bash**

```bash
cat questions/$(grep -l "answered" questions/*.yaml | head -1 | xargs basename); grep -l "misread\|cannot change the outcome" questions/*.yaml | head -3; python3 - <<'E'
import json
s=json.load(open('schemas/attempt.schema.json'))
def f(o,k):
    if isinstance(o,dict):
        for a,b in o.items():
            if a==k: print(json.dumps(b,indent=1)[:6000])
            else: f(b,k)
    elif isinstance(o,list):
        for x in o: f(x,k)
f(s,'verifications')
E
grep -n "verifications:" -A60 $(grep -l "round: 1" attempts/*.yaml | tail -1) | head -90
```

```
Thu Dec 31 16:52:54 UTC 2026
activate
activate.bat
activate.csh
activate.fish
activate.nu
activate.ps1
activate.xsh
activate_this.py
deactivate.bat
debugpy
debugpy-adapter
f2py
fonttools
idna
ipython
ipython3
jsonschema
jupyter
jupyter-dejavu
[... 67 more lines not kept]
```

```
Exit code 143
Command timed out after 1h 0m 0s
# Questions from attempt allen-2026-01 (author, 2026-11-25) about the claims file
# claims/allen-2026.yaml. Each is asked under docs/protocol.md, Author, step 1.6. The attempt applied
# the criteria as written and showed the reading the questions propose as a variant.
dataset: DRYAD:rjdfn2zqz
paper: doi:10.1038/s42003-025-09506-6
questions:
- claim: fig4b-shared-down-sets
  asked: 2026-11-25
  question: The criterion reads "36" as (a) the sets down-regulated in either treatment or (b) all sets
    of the Venn diagram. The Results sentence goes on to cite "the intersect GSEA ridgeplot", and the
    deposited script (squid.zip, R_scritps.Rmd, Figure 4C chunk) plots the sets significant in both
    treatments with showCategory = 36. Should the criterion's readings include the sets significant
    in both treatments, in any direction?
  passage: Results, RNA-seq profiling in the optic lobes, paragraph 2, "only 2 out of 36 GO gene sets
    were down-regulated in both acute and chronic acidified conditions ... as indicated in the
    intersect GSEA ridgeplot"; Figure 4C legend, "Ridge plots comparing normalized enrichment scores
    (NES) of significantly altered GO terms between acute (left) and chronic (right) OA versus control".
  why: In the authors' GSEA results the two shared down-regulated sets are the two the paper names,
[... 182 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; git status --short | head; git diff --stat; git diff entries/wang-2020-ovarian/midbrain_fc.py; grep -n "def run\|timeout\|3600\|4800" tools/entry.py | head -20; free -g | head -2; uptime
```

```
Thu Dec 31 17:54:56 UTC 2026
 M entries/wang-2020-ovarian/midbrain_fc.py
?? .bash_profile
?? .bashrc
?? .gitconfig
?? .idea
?? .mcp.json
?? .profile
?? .ripgreprc
?? .vscode
?? .zprofile
 entries/wang-2020-ovarian/midbrain_fc.py | 10 ++++++----
 1 file changed, 6 insertions(+), 4 deletions(-)
diff --git a/entries/wang-2020-ovarian/midbrain_fc.py b/entries/wang-2020-ovarian/midbrain_fc.py
index 7cc5d880..ce2fcc73 100644
--- a/entries/wang-2020-ovarian/midbrain_fc.py
+++ b/entries/wang-2020-ovarian/midbrain_fc.py
@@ -48,7 +48,7 @@ GRID = np.array([[-3., 0, 0, 90], [0, 3, 0, -126], [0, 0, 3, -72], [0, 0, 0, 1]]
 SHAPE = (61, 73, 61)
 SEEDS = {"VTA": (0, -15, -12), "R SN": (12, -12, -12), "L SN": (-12, -12, -12)}
[... 40 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
p='entries/wang-2020-ovarian/midbrain_fc.py'
s=open(p).read()
s=s.replace('''BANDS = {"main": (0.001, 0.08), "0.01-0.08": (0.01, 0.08), "27 voxels": (0.001, 0.08)}   # the last with smaller spheres
''','''# The deciding series and its variants: another filter band, smaller spheres, and the global signal partialled out. The
# paper names no global signal regression; the last is a check on how specific an effect is, not a reading of the paper.
BANDS = {"main": (0.001, 0.08), "0.01-0.08": (0.01, 0.08), "27 voxels": (0.001, 0.08), "no global": (0.001, 0.08)}
''')
s=s.replace('''        Fz = std(F)
        for s in SEEDS:
            z = np.arctanh(np.clip(std(S[s]) @ Fz / n, -0.999999, 0.999999))
''','''        Fz = std(F)
        whole = std(F[:, mk["brain"].ravel()[wide] & covered].mean(1))      # the global signal
        rg = whole @ Fz / n
        for s in SEEDS:
            r = std(S[s]) @ Fz / n
            if b == "no global":                                            # partial correlation given the global signal
                sg = whole @ std(S[s]) / n
                r = (r - sg * rg) / np.sqrt((1 - sg ** 2) * (1 - rg ** 2)).clip(1e-6)
            z = np.arctanh(np.clip(r, -0.999999, 0.999999))
''')
s=s.replace("for s in subs[1:3]], chunksize=1)","for s in subs[1:2]], chunksize=1)")
s=s.replace("template fit, and two participants again with another seed","template fit, and one participant again with another seed")
open(p,'w').write(s)
E
cat > $TMPDIR/dev/syn.py <<'E'
import sys; sys.path.insert(0,'entries/wang-2020-ovarian')
import numpy as np, midbrain_fc as fc
rng=np.random.default_rng(0)
aff=np.diag([-3.44,3.44,4.2,1.]); aff[:3,3]=[108,-126,-72]
y=(1000+rng.normal(0,20,(64,64,33,230))+30*np.cumsum(rng.normal(0,.2,230))).astype(np.float32)
o=fc.connectivity(y,aff,np.repeat(np.eye(4)[None],230,0),rng.normal(0,.1,(230,6)),fc.grid_xyz(),tuple(fc.BANDS))
B=fc.masks()["brain"]
for b in fc.BANDS: print(b,[round(float(o["z"][b,s][B].mean()),4) for s in fc.SEEDS],{k[1:]:round(v,3) for k,v in o["roi"].items() if k[0]==b and k[1]=="VTA"})
print(fc.sphere((0,-15,-12)).sum(),fc.sphere((0,-15,-12),edge=False).sum())
E
timeout 300 executed/wang-2020-ovarian/.venv/bin/python $TMPDIR/dev/syn.py; date -u; ls transcripts/wang-2020-ovarian >/dev/null; grep -ln "^verifications:" attempts/a*.yaml | head -2
```

```
main [0.0057, 0.006, 0.0025] {('VTA', 'L OFC', 'a'): -0.032, ('VTA', 'L OFC', 'b'): -0.072, ('VTA', 'R dlPFC', 'a'): 0.019, ('VTA', 'R dlPFC', 'b'): 0.055}
0.01-0.08 [0.0051, 0.0068, 0.003] {('VTA', 'L OFC', 'a'): -0.051, ('VTA', 'L OFC', 'b'): -0.106, ('VTA', 'R dlPFC', 'a'): 0.027, ('VTA', 'R dlPFC', 'b'): 0.073}
27 voxels [0.0057, 0.0058, 0.0019] {('VTA', 'L OFC', 'a'): -0.015, ('VTA', 'L OFC', 'b'): -0.031, ('VTA', 'R dlPFC', 'a'): 0.023, ('VTA', 'R dlPFC', 'b'): 0.059}
no global [0.0002, 0.0004, 0.0005] {('VTA', 'L OFC', 'a'): -0.034, ('VTA', 'L OFC', 'b'): -0.072, ('VTA', 'R dlPFC', 'a'): 0.012, ('VTA', 'R dlPFC', 'b'): 0.055}
33 27
Thu Dec 31 17:55:41 UTC 2026
attempts/abramson-2023-01.yaml
attempts/adams-2017-01.yaml
```

**Agent**

The synthetic check passes. Starting the development pass now, about 50 minutes in the foreground, with its results cached so I can build and test the new analyses against them.

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/run.py <<'E'
import sys,time,pickle,os; sys.path.insert(0,'entries/wang-2020-ovarian')
import midbrain_fc as fc
if __name__=="__main__":
    t=time.time(); d=fc.participants(); subs=[s for s in d["sub"] if s!="sub-232"]
    R,again=fc.run_all(subs)
    pickle.dump((R,again),open(os.environ["TMPDIR"]+"/dev/R.pkl","wb"),protocol=4)
    print("minutes",(time.time()-t)/60,len(R))
E
date -u; timeout 4500 executed/wang-2020-ovarian/.venv/bin/python $TMPDIR/dev/run.py 2>&1 | tail -5; date -u; ls -la $TMPDIR/dev
```

```
Thu Dec 31 17:55:52 UTC 2026
minutes 46.463273616631824 48
Thu Dec 31 18:42:21 UTC 2026
total 1287656
drwxr-xr-x 2 runner runner       4096 Dec 31 18:42 .
drwx------ 7 runner runner       4096 Dec 31 18:39 ..
-rw-r--r-- 1 runner runner 1318536008 Dec 31 18:42 R.pkl
-rw-r--r-- 1 runner runner        403 Dec 31 16:52 prof.py
-rw-r--r-- 1 runner runner        366 Dec 31 17:55 run.py
-rw-r--r-- 1 runner runner        651 Dec 31 17:55 syn.py
```

**Agent**

The pass took 46 minutes, inside the limit. First question: which printed locations do the three cut runs actually cover? That decides the sample issue on data coverage and not on results.

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/ex.py <<'E'
import sys,os,pickle,time; sys.path.insert(0,'entries/wang-2020-ovarian')
import numpy as np, midbrain_fc as fc, group_stats as gs
R,again=pickle.load(open(os.environ["TMPDIR"]+"/dev/R.pkl","rb")); R["sub-232"]=R["sub-223"]
d=fc.participants(); B=fc.masks()["brain"]
P={"PROG par":[(39,-42,69),(36,-42,45)],"E2 VTA IFG":[(51,12,15),(57,12,33)],"E2 rSN":[(-21,-72,57),(-21,-63,54),(-45,-66,-12),(-48,-60,-6),(36,-42,45),(57,-51,-12)],
"BASd":[(-3,51,-6),(0,42,6),(0,54,6),(18,18,-12),(9,15,-18),(18,27,-6)],"BASr":[(-6,42,54),(-21,36,51),(6,-51,-48),(-54,33,6),(-12,57,24),(-15,60,0)],"BIS dl":[(45,42,27),(33,45,39)],"BIS thal":[(21,-15,12),(21,-3,12)]}
for k,v in P.items(): print(k,{p:[round(float(R[s]["a"]["covered"][fc.sphere(p)&B].mean()),2) for s in gs.CUT] for p in v})
S=gs.subsets(d); atlas=fc.aal()
def m(s,n): return B&np.all([R[x][n]["covered"] for x in s["sub"]],0)
for n,s in S.items():
    mk=m(s,"a"); T,maps,i=gs.regression(R,s,"a","R SN","E2",["age","PROG"],mk,.001)
    print(n,mk.sum(),gs.describe(T[T.sign==-1].head(2),atlas),len(gs.at_printed(T,maps,-1,P["E2 rSN"])))
    T,maps,i=gs.regression(R,s,"a","VTA","E2",["age","PROG"],mk,.001)
    print("   vta",gs.describe(gs.at_printed(T,maps,-1,P["E2 VTA IFG"]),atlas),int((T.sig&(T.sign==-1)).sum()))
E
date -u; time executed/wang-2020-ovarian/.venv/bin/python $TMPDIR/dev/ex.py
```

```
Thu Dec 31 18:42:34 UTC 2026
PROG par {(39, -42, 69): [1.0, 1.0, 1.0], (36, -42, 45): [1.0, 1.0, 1.0]}
E2 VTA IFG {(51, 12, 15): [0.0, 0.03, 1.0], (57, 12, 33): [0.0, 0.0, 1.0]}
E2 rSN {(-21, -72, 57): [1.0, 1.0, 1.0], (-21, -63, 54): [1.0, 1.0, 1.0], (-45, -66, -12): [1.0, 1.0, 1.0], (-48, -60, -6): [1.0, 1.0, 1.0], (36, -42, 45): [1.0, 1.0, 1.0], (57, -51, -12): [1.0, 1.0, 1.0]}
BASd {(-3, 51, -6): [0.85, 0.3, 0.61], (0, 42, 6): [1.0, 1.0, 1.0], (0, 54, 6): [0.79, 0.15, 0.3], (18, 18, -12): [1.0, 1.0, 1.0], (9, 15, -18): [1.0, 1.0, 1.0], (18, 27, -6): [1.0, 1.0, 1.0]}
BASr {(-6, 42, 54): [1.0, 1.0, 1.0], (-21, 36, 51): [1.0, 1.0, 1.0], (6, -51, -48): [1.0, 1.0, 0.52], (-54, 33, 6): [1.0, 1.0, 0.0], (-12, 57, 24): [0.7, 0.03, 0.7], (-15, 60, 0): [0.03, 0.0, 0.03]}
BIS dl {(45, 42, 27): [0.0, 0.42, 1.0], (33, 45, 39): [0.86, 1.0, 1.0]}
BIS thal {(21, -15, 12): [1.0, 1.0, 1.0], (21, -3, 12): [1.0, 1.0, 1.0]}
44 64691 k=13 p=0.328 T=-4.51 (-36,-72,-9) Occipital_Inf_L; k=11 p=0.474 T=-3.88 (54,-45,18) Temporal_Sup_R 0
   vta k=127 p=0.000 T=-5.91 (57,12,12) Frontal_Inf_Oper_R 20
45 (pair as 223) 64675 k=15 p=0.226 T=-4.86 (-36,-72,-9) Occipital_Inf_L; k=5 p=0.967 T=-3.66 (39,-57,-21) Fusiform_R 0
   vta k=91 p=0.000 T=-5.34 (57,12,12) Frontal_Inf_Oper_R 12
45 (pair as 232) 64675 k=13 p=0.330 T=-4.36 (-39,-72,-12) Occipital_Inf_L; k=10 p=0.565 T=-3.79 (54,-45,18) Temporal_Sup_R 0
   vta k=123 p=0.000 T=-5.87 (57,12,12) Frontal_Inf_Oper_R 22
47 (cut runs kept) 53327 k=36 p=0.004 T=-4.69 (-39,-69,-12) Occipital_Inf_L; k=11 p=0.404 T=-4.09 (51,-42,18) Temporal_Sup_R 1
   vta none 14
49 (all files) 53316 k=36 p=0.004 T=-4.90 (-39,-69,-12) Occipital_Inf_L; k=8 p=0.685 T=-3.78 (30,-69,-9) Fusiform_R 1
   vta none 10

real	0m6.691s
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/edit.py <<'PY'
import json
p='entries/wang-2020-ovarian/group_stats.py'
s=open(p).read()
def rep(s,a,b):
    assert s.count(a)==1,(s.count(a),a[:60]); return s.replace(a,b)
s=rep(s,'''def in_regions(table, maps, sign, regions, atlas):
    """Significant clusters of this sign with a voxel in one of the named AAL regions."""
    lab, names = atlas
    want = [k for k, v in names.items() if v in regions]
    hit = set(np.unique(maps[sign][np.isin(lab, want)])) - {0}
    return table[(table.sign == sign) & table.sig & table.label.isin(hit)]
''','''def in_regions(table, maps, sign, regions, atlas):
    """Significant clusters of this sign that lie in the named AAL regions: their peak, or at least half of their voxels,
    is inside. (One shared voxel would also count clusters that belong to a neighbouring region.)"""
    lab, names = atlas
    inside = np.isin(lab, [k for k, v in names.items() if v in regions])
    own = table[(table.sign == sign) & table.sig]
    return own[[bool(inside[maps[sign] == c.label].mean() >= .5 or value_at(inside, (c.x, c.y, c.z))) for c in own.itertuples()]]
''')
a=s.index("def readings(d, hormone=None):"); b=s.index("def describe(")
s=s[:a]+'''def common_mask(R, d, norm):
    """Analysis mask of a sample: SPM's brain prior where every participant of the sample has signal, as SPM's implicit
    mask. With a cut run in the sample, the part of the brain it lacks is outside the mask."""
    return masks()["brain"] & np.all([R[s][norm]["covered"] for s in d["sub"]], 0)


def readings(d, hormone=None, lead=LEAD):
    """Every combination of O1 (voxel threshold), O2 (normalisation), O3 (covariates; hormones only) and of the
    participants used, the deciding one (claims file, D1, with the sample `lead`) first; then variants of the deciding one:
    the 0.01 to 0.08 Hz filter (O6), spheres of 27 voxels, and the global signal partialled out."""
    covs = {"age + other hormone": ["age", {"PROG": "E2", "E2": "PROG"}[hormone]], "age": ["age"]} if hormone else {
        "age": ["age"]}
    S = subsets(d)
    out = [dict(n=n, d=S[n], norm=norm, p=p, covariates=c, cov=v, band="main")
           for n in sorted(S, key=lambda n: n != lead) for norm in "abc" for p in (0.001, 0.005) for c, v in covs.items()]
    first = next(iter(covs))
    return out + [dict(n=lead, d=S[lead], norm="a", p=0.001, covariates=first, cov=covs[first], band=b)
                  for b in ("0.01-0.08", "27 voxels", "no global")]


def _null_extents(args):
    """Largest cluster of one sign in each of n random reorderings of the residuals (Freedman and Lane 1983)."""
    Y, X, mask, sign, u, seed, n = args
    rng = np.random.default_rng(seed)
    Z = X[:, 1:]
    E = (Y - Z @ (np.linalg.pinv(Z) @ Y)).astype(np.float32)
    total, df = (E ** 2).sum(0), len(X) - np.linalg.matrix_rank(X)
    Qz = np.linalg.qr(Z)[0]
    x = X[:, 0] - Qz @ (Qz.T @ X[:, 0])
    Q = np.column_stack([x / np.linalg.norm(x), Qz]).astype(np.float32)
    vol, out = np.zeros(SHAPE, bool), []
    for _ in range(n):
        b = Q[rng.permutation(len(X))].T @ E                 # reordering the design is the same as reordering the residuals
        t = b[0] / np.sqrt((total - (b ** 2).sum(0)).clip(1e-12) / df)
        vol[mask] = sign * t > u
        out.append(np.bincount(ndi.label(vol, structure=EDGE)[0].ravel())[1:].max(initial=0))
    return np.array(out)


def permutation_extent(jobs, n=400, workers=4):
    """Null distributions of the largest cluster for each job (Y, X with the tested variable first, mask, sign, u, seed),
    under the seed and the seed plus 1000 to 4000. A check on the parametric correction, with no assumption on smoothness."""
    import multiprocessing as mp
    tasks = [(Y, X, m, sign, u, seed + 1000 * i, n) for Y, X, m, sign, u, seed in jobs for i in range(5)]
    with mp.get_context("spawn").Pool(workers) as pool:
        out = pool.map(_null_extents, tasks, chunksize=1)
    return [out[5 * i:5 * i + 5] for i in range(len(jobs))]


'''+s[b:]
s=rep(s,"from midbrain_fc import GRID, SHAPE, grid_xyz","from midbrain_fc import GRID, SHAPE, grid_xyz, masks")
s=rep(s,'''LEAD = "44"
''','''LEAD = "44"                                     # deciding where a claim needs the front of the brain
BACK = "47 (cut runs kept)"                     # deciding where all printed places have signal in the cut runs too
''')
s=rep(s,'''    """Which participants the image analyses use. The deciding one leaves out the three runs with part of the brain cut
    away, and both women of the duplicated recording, as it cannot be told whose it is. The others are shown beside it."""''',
'''    """Which participants the image analyses use. The deciding sample leaves out both women of the duplicated recording, as
    it cannot be told whose it is, and, where a claim needs a part of the brain they lack, the three cut runs."""''')
s=rep(s,"    return dict(b_E2=m.params[1], p_E2=m.pvalues[1], b_int=m.params[3], F","    return dict(b_E2=m.params[1], p_E2=m.pvalues[1], b_int=m.params[3], se_int=m.bse[3], F")
open(p,'w').write(s)

p='entries/wang-2020-ovarian/reproduce_wang_2020_ovarian.ipynb'
nb=json.load(open(p)); C=nb['cells']
src=lambda i:''.join(C[i]['source'])
def put(i,t): C[i]['source']=t.splitlines(True)
def sub(i,a,b): put(i,rep(src(i),a,b))
sub(5,'''mask = {n: fc.masks()["brain"] & np.all([R[s][n]["covered"] for s in R if s not in gs.CUT], 0) for n in "abc"}''','''sample = gs.subsets(d)
masks = {(k, n): gs.common_mask(R, s, n) for k, s in sample.items() for n in "abc"}
mask = {n: masks[gs.LEAD, n] for n in "abc"}''')
sub(5,'''print("analysis mask voxels:", {n: int(m.sum()) for n, m in mask.items()}, "of", int(B.sum()),
      "; voxels per 6 mm seed:", int(fc.sphere(fc.SEEDS["VTA"]).sum()), "(paper 28)")''','''print("recordings off by 6 mm or more along z, of", len(Q), ":", {k: int((Q["z_offset_" + k].abs() >= 6).sum()) for k in "abc"})
print("analysis mask voxels of", int(B.sum()), ":", {k: {n: int(masks[k, n].sum()) for n in "abc"} for k in sample})
print("voxels per 6 mm seed:", int(fc.sphere(fc.SEEDS["VTA"]).sum()), "; without those at exactly 6 mm:",
      int(fc.sphere(fc.SEEDS["VTA"], edge=False).sum()), "(paper 28)")''')
sub(5,'gs.maps_of(R, gs.subsets(d)[gs.LEAD], "a", seed, mask["a"])','gs.maps_of(R, sample[gs.LEAD], "a", seed, mask["a"])')
# 45/46 whole-brain intro
put(46,'''atlas = fc.aal()
PRINTED = {
    "tab4-prog-rsn-parietal-positive": ("R SN", "PROG", 1, {"right parietal": [(39, -42, 69), (36, -42, 45)]}),
    "tab4-e2-vta-ifg-negative": ("VTA", "E2", -1, {"right IFG": [(51, 12, 15), (57, 12, 33)]}),
    "tab4-e2-rsn-negative": ("R SN", "E2", -1, {"left parietal": [(-21, -72, 57), (-21, -63, 54)], "left occipital": [(-45, -66, -12), (-48, -60, -6)],
                                               "right IPL": [(36, -42, 45)], "right ITG": [(57, -51, -12)]}),
    "tab5-bas-drive-vta-reward": ("VTA", "BASd", 1, {"medial frontal": [(-3, 51, -6), (0, 42, 6), (0, 54, 6)],
                                                     "right striatum": [(18, 18, -12), (9, 15, -18), (18, 27, -6)]}),
    "tab5-bas-reward-rsn-negative": ("R SN", "BASr", -1, {"left superior frontal": [(-6, 42, 54), (-21, 36, 51)], "right cerebellum": [(6, -51, -48)],
                                                          "left IFG": [(-54, 33, 6)], "left BA 10": [(-12, 57, 24), (-15, 60, 0)]}),
    "tab5-bis-rsn-dlpfc-positive": ("R SN", "BIS", 1, {"right dlPFC": [(45, 42, 27), (33, 45, 39)]}),
    "tab5-bis-rsn-thalamus-putamen": ("R SN", "BIS", 1, {"right thalamus and putamen": [(21, -15, 12), (21, -3, 12)]})}

print("share of the 6 mm sphere at each printed peak that has signal in the three cut runs, normalisation (a):")
lead = {}
for claim, (*_, printed) in PRINTED.items():
    c = {p: [round(float(R[s]["a"]["covered"][fc.sphere(p) & B].mean()), 2) for s in gs.CUT] for pk in printed.values() for p in pk}
    lead[claim] = gs.BACK if min(min(v) for v in c.values()) == 1 else gs.LEAD
    print(f"  {claim}: deciding sample {lead[claim]}\\n     ", c)
for k, p in fc.TARGETS.items():
    print(f"  {k}, {p}:", [round(float(R[s]["a"]["covered"][fc.sphere(p) & B].mean()), 2) for s in gs.CUT])

def outcome_of(r, seed, var, sign, printed, rule, regions=()):
    """One reading: the clusters, where they are, and the outcome. Printed clusters with no voxel near a peak in the
    analysis mask cannot be found, and are named under `cut_away`."""
    m = masks.get((r["n"], r["norm"]))
    m = gs.common_mask(R, r["d"], r["norm"]) if m is None else m
    T, maps, info = gs.regression(R, r["d"], r["norm"], seed, var, r["cov"], m, r["p"], r["band"])
    found = {k: gs.at_printed(T, maps, sign, pk) for k, pk in printed.items()}
    region = gs.in_regions(T, maps, sign, regions, atlas)
    away = [k for k, pk in printed.items() if not any((fc.sphere(p) & m).any() for p in pk)]
    out = "region cut away" if len(away) == len(printed) else rule({k: len(v) > 0 for k, v in found.items()}, len(region) > 0)
    return T, info, found, region, away, out

def location_claim(claim, rule, regions=()):
    """Runs every reading; prints the deciding one in full and the outcome of each."""
    seed, var, sign, printed = PRINTED[claim]
    rows = []
    for i, r in enumerate(gs.readings(d, var if var in ("PROG", "E2") else None, lead[claim])):
        T, info, found, region, away, out = outcome_of(r, seed, var, sign, printed, rule, regions)
        own = T[(T.sign == sign) & T.sig]
        if i == 0:
            print(f"DECIDING READING: {seed} on {var}, sign {'+' if sign > 0 else '-'}, n = {len(r['d'])}, df = {info['df']}, voxel T > {info['u']:.2f}, "
                  f"smoothness {info['fwhm_mm'].round(1)} mm FWHM")
            print("  significant clusters:", gs.describe(own, atlas, 12))
            print("  smallest corrected p of this sign:", gs.describe(T[T.sign == sign].head(1), atlas))
            for k, pk in printed.items():
                print(f"  {k}: T at the printed peaks", {p: round(gs.value_at(info["t"], p), 2) for p in pk}, "; cluster there:",
                      gs.describe(found[k], atlas))
            if regions:
                print("  significant clusters in the named AAL regions:", gs.describe(region, atlas))
        rows.append(dict(n=r["n"], norm=r["norm"], p_voxel=r["p"], covariates=r["covariates"], band=r["band"], significant=len(own),
                         at_printed=", ".join(k for k in found if len(found[k])) or "-", cut_away=", ".join(away) or "-", outcome=out))
    W = pd.DataFrame(rows)
    main = W[W.band == "main"]
    print("\\noutcomes over the", len(main), "readings of O1 to O3 and participants used:", main.outcome.value_counts().to_dict())
    print(pd.crosstab([main.norm, main.p_voxel], main.outcome).to_string())
    print(W[(W.n == lead[claim]) | (W.outcome != W.outcome[0])].to_string(index=False))
    return W

one_place = lambda f, region: "reproduced" if any(f.values()) else "partially_reproduced" if region else "not_reproduced"
def count(full):
    return lambda f, region: "reproduced" if all(f.values()) else "partially_reproduced" if any(f.values()) else "not_reproduced"
frontal = ("left superior frontal", "left IFG", "left BA 10")
RULES = {"tab4-prog-rsn-parietal-positive": (one_place, ("Postcentral_R", "Parietal_Inf_R")),
         "tab4-e2-vta-ifg-negative": (one_place, ("Frontal_Inf_Oper_R", "Frontal_Inf_Tri_R", "Frontal_Inf_Orb_R")),
         "tab4-e2-rsn-negative": (count(4),), "tab5-bas-drive-vta-reward": (count(2),),
         "tab5-bas-reward-rsn-negative": (lambda f, region: "reproduced" if all(f.values()) else "partially_reproduced" if any(f[k] for k in frontal) else "not_reproduced",),
         "tab5-bis-rsn-dlpfc-positive": (one_place, ("Frontal_Mid_R", "Frontal_Mid_Orb_R")),
         "tab5-bis-rsn-thalamus-putamen": (one_place, ("Thalamus_R", "Putamen_R"))}
''')
sub(48,'gs.two_groups(R, s, norm, seed, cov, mask[norm], p)','gs.two_groups(R, s, norm, seed, cov, masks[n, norm], p)')
call=lambda v,c:f'{v} = location_claim("{c}", *RULES["{c}"])'
put(51,call("w_prog","tab4-prog-rsn-parietal-positive"))
t=src(54); a=t.index("T, maps, info = gs.regression"); put(54,call("w_vta","tab4-e2-vta-ifg-negative")+"\n"+t[a:])
put(57,call("w_e2sn","tab4-e2-rsn-negative")+'''

print("\\nthe left occipital cluster under the deciding settings (normalisation a, 0.001, age and PROG), by participants used:")
occipital = PRINTED["tab4-e2-rsn-negative"][3]["left occipital"]
sets = dict(sample) | {f"49 without {s}": d[d["sub"] != s] for s in gs.CUT} | {f"47 without {s}": sample[gs.BACK][sample[gs.BACK]["sub"] != s] for s in gs.CUT}
rows = []
for name, s in sets.items():
    m = gs.common_mask(R, s, "a")
    T, maps, info = gs.regression(R, s, "a", "R SN", "E2", ["age", "PROG"], m, .001)
    near = T[(T.sign == -1) & ((T.x + 45).abs() <= 15) & ((T.y + 66).abs() <= 15) & ((T.z + 12).abs() <= 15)].head(1)
    rows.append(dict(participants=name, women=len(s), mask_voxels=int(m.sum()), k=near.k.iloc[0], peak_T=near.peak_T.iloc[0], p_fwe=near.p_fwe.iloc[0],
                     peak=tuple(int(v) for v in near[["x", "y", "z"]].iloc[0]), at_printed=len(gs.at_printed(T, maps, -1, occipital)) > 0,
                     **{f"T{p}": gs.value_at(info["t"], p) for p in occipital}))
    if name in (gs.LEAD, gs.BACK):                                   # the same sample inside the other's mask
        both = masks[gs.BACK, "a"] & masks[gs.LEAD, "a"]
        T2 = gs.regression(R, s, "a", "R SN", "E2", ["age", "PROG"], both, .001)[0]
        near = T2[(T2.sign == -1) & ((T2.x + 45).abs() <= 15) & ((T2.y + 66).abs() <= 15) & ((T2.z + 12).abs() <= 15)].head(1)
        rows.append(dict(participants=name + ", mask of both", women=len(s), mask_voxels=int(both.sum()), k=near.k.iloc[0], peak_T=near.peak_T.iloc[0], p_fwe=near.p_fwe.iloc[0]))
print(pd.DataFrame(rows).round(3).to_string(index=False))''')
sub(60,'zip(gs.readings(d, "PROG"), gs.readings(d, "E2"))','zip(gs.readings(d, "PROG", gs.BACK), gs.readings(d, "E2", gs.BACK))')
sub(60,'r["cov"], mask[r["norm"]], r["p"], r["band"])','r["cov"], masks[r["n"], r["norm"]], r["p"], r["band"])')
sub(60,'W[(W.n == gs.LEAD) |','W[(W.n == gs.BACK) |')
t=src(63); a=t.index("T, maps, info = gs.regression"); put(63,call("w_drive","tab5-bas-drive-vta-reward"))
put(66,call("w_rew","tab5-bas-reward-rsn-negative")); put(69,call("w_bis","tab5-bis-rsn-dlpfc-positive")); put(72,call("w_tha","tab5-bis-rsn-thalamus-putamen"))
# ROI cells
sub(82,'''    (gs.LEAD, gs.subsets(d)[gs.LEAD], "a", "a", "0.01-0.08")]''','''    (gs.LEAD, gs.subsets(d)[gs.LEAD], "a", "a", b) for b in ("0.01-0.08", "27 voxels", "no global")]''')
sub(82,'rows.append(dict(n=n, norm=norm,','rows.append(dict(n=n, women=len(y), norm=norm,')
sub(85,'''    rows.append(dict(zip(("n", "norm", "pair_strength", "band"), k)) | dict(b_int=round(m["b_int"], 6), F''','''    rows.append(dict(zip(("n", "norm", "pair_strength", "band"), k)) | dict(women=m["df"] + 4, b_int=round(m["b_int"], 6), se=round(m["se_int"], 6), F''')
put(85,src(85)+'''

slope = (0.030 + 0.030) / (339.244 - 7.210)
print(f"\\nthe printed conditional effects (-0.030 at PROG 7.210, 0.030 at 339.244) imply an interaction of {slope:.6f}. What each sample can tell, reading (a, a):")
tests = {k: s for k, s in sample.items()} | {"49 without sub-224": d[d["sub"] != "sub-224"], "44 without sub-224": sample[gs.LEAD][sample[gs.LEAD]["sub"] != "sub-224"]}
rows = []
for k, s in tests.items():
    y = roi_values(s, "a", "R SN", "R dlPFC", "a"); ok = np.isfinite(y); s, y = s[ok], y[ok]
    m, beh = gs.moderation(s, y), gs.moderation(s, s.BIS)
    lo, hi = m["b_int"] + np.array([-1, 1]) * stats.t.isf(.025, m["df"]) * m["se_int"]
    l = pd.Series({w: gs.moderation(s[s["sub"] != w], y[(s["sub"] != w).to_numpy()])["p"] for w in s["sub"]})
    rows.append(dict(participants=k, women=len(s), b_int=m["b_int"], se=m["se_int"], ci_low=lo, ci_high=hi, implied_over_se=slope / m["se_int"], p=m["p"],
                     loo_p_min=l.min(), without=l.idxmin(), loo_p_max=l.max(), BIS_F=beh["F"], BIS_p=beh["p"]))
print(pd.DataFrame(rows).round(6).to_string(index=False))
print("BIS_F and BIS_p: the interaction on BIS scores (fig2-prog-moderates-e2-bis) in the same women; all 49 give F = 4.494")''')
# diagnostics
t=src(78)
t=t.replace('gs.regression(R, gs.subsets(d)[gs.LEAD], "a", seed, v, cov, mask["a"], .001)','gs.regression(R, sample[gs.LEAD], "a", seed, v, cov, mask["a"], .001)')
t=t.replace('''print("smoothness measured here:", info["fwhm_mm"].round(1), "mm\\n")''','''info = gs.regression(R, sample[gs.LEAD], "a", "R SN", "BIS", ["age"], mask["a"], .001)[2]
print("smoothness measured here (right SN on BIS, n = 44):", info["fwhm_mm"].round(1), "mm\\n")''')
put(78,t)
def cell(kind,text,tag=None,id=None):
    c=dict(cell_type=kind,id=id,metadata=dict(tags=[tag]) if tag else {},source=text.splitlines(True))
    if kind=="code": c|=dict(outputs=[],execution_count=None)
    return c
glob=cell("code",'''grey = (prior > .5) & mask["a"]
def measures(s):
    fd = [np.abs(np.diff(R[x]["q"] * np.r_[1, 1, 1, 50, 50, 50], axis=0)).sum(1).mean() for x in s["sub"]]
    return pd.DataFrame({f"mean grey {k}": [R[x]["a"]["z"]["main", k][grey].mean() for x in s["sub"]] for k in fc.SEEDS} | {"motion (mean FD, mm)": fd}, index=s.index)
for name in (gs.LEAD, gs.BACK):
    s = sample[name]; M = measures(s)
    print(f"{name}: correlation of E2 (age and PROG controlled) and of PROG (age and E2 controlled) with")
    for k in M:
        print(f"   {k}: " + "; ".join("{} r = {:.3f}, p = {:.4f}".format(h, *gs.correlation(s[h], M[k], s[["age", o]])) for h, o in (("E2", "PROG"), ("PROG", "E2"))))
rows = []
for claim in ("tab4-e2-vta-ifg-negative", "tab4-e2-rsn-negative"):
    seed, var, sign, printed = PRINTED[claim]; n = lead[claim]; s = sample[n]; M = measures(s)
    s = s.assign(grey=M["mean grey " + seed], fd=M["motion (mean FD, mm)"])
    for label, extra, band in (("as decided", [], "main"), ("+ mean grey connectivity", ["grey"], "main"), ("+ motion", ["fd"], "main"), ("global signal partialled out", [], "no global")):
        T, maps, info = gs.regression(R, s, "a", seed, "E2", ["age", "PROG", *extra], masks[n, "a"], .001, band)
        t = info["t"][masks[n, "a"]]
        rows.append(dict(regression=f"{seed} on E2, n = {n[:2]}", model=label, negative_clusters=int((T.sig & (T.sign == -1)).sum()), positive_clusters=int((T.sig & (T.sign == 1)).sum()),
                         share_of_T_below_0=(t < 0).mean(), mean_T=t.mean(), at_printed="; ".join(f"{k}: {gs.describe(v, atlas)}" for k in printed for v in [gs.at_printed(T, maps, sign, printed[k])] if len(v)) or "none",
                         T_at_peaks=[round(gs.value_at(info["t"], p), 2) for pk in printed.values() for p in pk]))
print(); print(pd.DataFrame(rows).round(3).to_string(index=False))''',"e2-specificity","cell-e2-specificity")
robust=cell("code",'''import zlib
jobs, base = [], []
for claim, (seed, var, sign, printed) in PRINTED.items():
    r = gs.readings(d, var if var in ("PROG", "E2") else None, lead[claim])[0]
    m = masks[r["n"], "a"]
    X = r["d"][[var, *r["cov"]]].to_numpy(float)
    X = np.column_stack([X - X.mean(0), np.ones(len(X))])
    T, maps, info = gs.regression(R, r["d"], "a", seed, var, r["cov"], m, .001)
    top = T[T.sign == sign].head(1)
    jobs.append((gs.maps_of(R, r["d"], "a", seed, m), X, m, sign, info["u"], zlib.crc32(f"wang-2020-ovarian/{claim}".encode())))
    base.append((claim, r["n"][:2], top, gs.at_printed(T, maps, sign, [p for pk in printed.values() for p in pk])))
T = gs.regression(R, sample[gs.LEAD], "a", "R SN", "E2", ["age", "PROG"], mask["a"], .001)[0]      # the same with n = 44
X = sample[gs.LEAD][["E2", "age", "PROG"]].to_numpy(float); X = np.column_stack([X - X.mean(0), np.ones(len(X))])
jobs.append((gs.maps_of(R, sample[gs.LEAD], "a", "R SN", mask["a"]), X, mask["a"], -1, stats.t.isf(.001, 40), jobs[2][-1]))
base.append(("tab4-e2-rsn-negative", "44", T[T.sign == -1].head(1), T.iloc[:0]))
rows = []
for (claim, n, top, at), null in zip(base, gs.permutation_extent(jobs)):
    pv = lambda k: [(1 + (x >= k).sum()) / (1 + len(x)) for x in null]
    c = (at if len(at) else top).iloc[0]
    rows.append(dict(claim=claim, n=n, cluster="at a printed peak" if len(at) else "largest anywhere", k=c.k, parametric_p=c.p_fwe, permutation_p=pv(c.k)[0],
                     over_5_seeds=f"{min(pv(c.k)):.3f} to {max(pv(c.k)):.3f}", k_needed_permutation=int(np.quantile(null[0], .95)) + 1,
                     k_needed_parametric=next(k for k in range(1, 400) if gs.extent_p(k, *null_args[claim, n]) < .05) if (null_args := globals().get("null_args", {})).get((claim, n)) else -1))
print("cluster-level correction of the deciding readings, by random field theory and by 400 permutations under each of 5 seeds:")
print(pd.DataFrame(rows).round(4).to_string(index=False))

rows = []
for claim, (seed, var, sign, printed) in PRINTED.items():
    rs = gs.readings(d, var if var in ("PROG", "E2") else None, lead[claim])
    row = dict(claim=claim, deciding=outcome_of(rs[0], seed, var, sign, printed, *RULES[claim])[-1])
    s = rs[0]["d"]
    row["without sub-224"] = outcome_of(rs[0] | dict(n="x", d=s[s["sub"] != "sub-224"]), seed, var, sign, printed, *RULES[claim])[-1]
    for b in ("27 voxels", "no global"):
        row[b] = outcome_of(rs[0] | dict(band=b), seed, var, sign, printed, *RULES[claim])[-1]
    for norm in "bc":
        good = s[[abs(Q.loc[x.replace("sub-232", "sub-223"), "z_offset_" + norm]) < 6 for x in s["sub"]]]
        row[f"({norm}), aligned only, n = {len(good)}"] = " / ".join(outcome_of(rs[0] | dict(n="x", d=good, norm=norm, p=p), seed, var, sign, printed, *RULES[claim])[-1] for p in (.001, .005))
    rows.append(row)
print("\\noutcomes under the deciding settings with one thing changed; for (b) and (c), at voxel p < 0.001 / 0.005, only recordings less than 6 mm off:")
for row in rows:
    print(" ", row.pop("claim")); print("     ", "; ".join(f"{k}: {v}" for k, v in row.items()))
s = sample[gs.LEAD]; s = s[s["sub"] != "sub-224"]
G2 = {seed: gs.two_groups(R, s, "a", seed, [], gs.common_mask(R, s, "a"), .001)[0] for seed in fc.SEEDS}
print("  rsfc-no-group-difference without sub-224: significant clusters", {k: int(v.sig.sum()) for k, v in G2.items()}, ", smallest corrected p", {k: round(v.p_fwe.min(), 3) for k, v in G2.items()})
y = roi_values(s, "a", "VTA", "L OFC", "a")
print("  fig3-prog-vta-ofc-negative without sub-224: partial r = {:.3f} (p = {:.3f}), zero-order r = {:.3f} (p = {:.3f})".format(*gs.correlation(y, s.PROG, s.E2), *gs.correlation(y, s.PROG)))''',"robustness","cell-robustness")
seeds=cell("code",'''labels = [s for s in R if s != "sub-232"]
xs, ys = np.arange(-90, 91, 3), np.arange(-126, 91, 3)
k = int((-12 + 72) / 3)
fig, axes = plt.subplots(6, 8, figsize=(12, 13.5))
for ax, s in zip(axes.flat, labels):
    m, g = R[s]["a"]["mean"][:, :, k], R[s]["gm_warped"][:, :, k]
    ax.imshow(m[::-1].T, origin="lower", cmap="gray", extent=(-91.5, 91.5, -127.5, 91.5), vmin=0, vmax=np.percentile(m, 99.5))
    ax.contour(xs, ys, ndi.gaussian_filter(g, .7)[::-1].T, [.3], colors="#f47230", linewidths=.5)
    for x, y, _ in fc.SEEDS.values():
        ax.add_patch(plt.Circle((-x, y), 6, fill=False, color="#6aabf1", lw=1))
    ax.set_title(f"{s}, z {Q.loc[s, 'z_offset_a']:+d} mm", fontsize=8); ax.axis("off")
fig.suptitle("Normalisation (a), z = -12 mm: each mean functional image, the outline of the woman's own grey matter from the T1 image (orange) and the seeds (blue)", fontsize=10)
fig.tight_layout(); plt.show()
inside = pd.DataFrame({n: {s: np.mean([R[s][n]["covered"][fc.sphere(c)].mean() for c in fc.SEEDS.values()]) for s in labels} for n in "abc"})
print("share of the seed voxels with signal, lowest over the recordings:", inside.min().round(3).to_dict())
T1 = pd.Series({s: np.corrcoef(R[s]["a"]["mean"][B], np.mean([R[x]["a"]["mean"] / R[x]["a"]["mean"][B].mean() for x in labels], 0)[B])[0, 1] for s in labels})
print("correlation of each normalised mean image with the mean of all: lowest", T1.sort_values().head(4).round(3).to_dict(), "; median", round(T1.median(), 3))''',"seed-placement","cell-seed-placement")
seeds['source']=["from scipy import ndimage as ndi\n"]+seeds['source']
mdrob=cell("markdown","ROBUST",None,"cell-robustness-text"); mdglob=cell("markdown","GLOBAL",None,"cell-e2-specificity-text")
# order: seed figure after 5; glob after 58 (md for e2-rsn); robust after ROI (88/89)
new=[]
for i,c in enumerate(C):
    if i==6: new.append(seeds)
    new.append(c)
    if i==58: new+= [cell("markdown","### How specific are the E2 effects?","", "cell-e2-specificity-head"),glob,mdglob]
    if i==89: new+= [cell("markdown","### How far the image outcomes depend on the correction, one woman, the sphere and the alignment","", "cell-robustness-head"),robust,mdrob]
nb['cells']=new
json.dump(nb,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write("\n")
PY
cp entries/wang-2020-ovarian/reproduce_wang_2020_ovarian.ipynb $TMPDIR/dev/orig.ipynb; cp entries/wang-2020-ovarian/group_stats.py $TMPDIR/dev/orig_gs.py
python3 $TMPDIR/dev/edit.py && date -u
```

```
Thu Dec 31 18:44:30 UTC 2026
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/fix.py <<'PY'
import json
p='entries/wang-2020-ovarian/group_stats.py'; s=open(p).read()
a='''dict(fwhm_mm=fwhm * 3, resels=R[3], u=u, df=df, t=vol)'''
assert s.count(a)==1
s=s.replace(a,'''dict(fwhm_mm=fwhm * 3, resels=R, u=u, df=df, t=vol)''')
s=s.replace('''def at_printed(''','''def extent_needed(info):
    """Smallest cluster whose parametric corrected p is below 0.05."""
    k = np.arange(1, 1000)
    return int(k[extent_p(k, info["u"], info["df"], info["resels"], info["fwhm_mm"] / 3) < 0.05][0])


def at_printed(''',1)
open(p,'w').write(s)
p='entries/wang-2020-ovarian/reproduce_wang_2020_ovarian.ipynb'; nb=json.load(open(p))
c=next(c for c in nb['cells'] if c['id']=='cell-robustness'); t=''.join(c['source'])
i=t.index("                     k_needed_parametric=next"); j=t.index("\n",i)
i0=t.rindex("k_needed_permutation",0,i)
t=t[:i]+"                     k_needed_parametric=need))"+t[j:]
t=t.replace("for (claim, n, top, at), null in zip(base","for (claim, n, top, at, need), null in zip(base")
t=t.replace("for pk in printed.values() for p in pk])))\nT = gs.reg","for pk in printed.values() for p in pk]), gs.extent_needed(info)))\nT, _, info = gs.reg")
t=t.replace('["age", "PROG"], mask["a"], .001)[0]      # the','["age", "PROG"], mask["a"], .001)      # the')
t=t.replace("T[T.sign == -1].head(1), T.iloc[:0]))","T[T.sign == -1].head(1), T.iloc[:0], gs.extent_needed(info)))")
c['source']=t.splitlines(True)
json.dump(nb,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write("\n")
PY
python3 $TMPDIR/dev/fix.py
cat > $TMPDIR/dev/nbrun.py <<'E'
# runs the notebook's code cells with the cached images; figures go to $TMPDIR/dev
import sys,os,json,pickle,time,traceback
sys.path.insert(0,'entries/wang-2020-ovarian')
import matplotlib; matplotlib.use("Agg")
if __name__=="__main__":
    import matplotlib.pyplot as plt
    nb=json.load(open('entries/wang-2020-ovarian/reproduce_wang_2020_ovarian.ipynb')); D=os.environ["TMPDIR"]+"/dev/"
    n=[0]
    def show(): 
        n[0]+=1; plt.savefig(D+f"fig{n[0]}.png",dpi=80); plt.close("all")
    plt.show=show
    for i,c in enumerate(nb['cells']):
        if c['cell_type']!='code': continue
        print(f"\n#### {i} {c['id']} {c['metadata'].get('tags','')}"); t=time.time()
        if c['id']=='cell-03':
            R,again=pickle.load(open(D+"R.pkl","rb")); R["sub-232"]=R["sub-223"]; continue
        try: exec(''.join(c['source']),globals())
        except Exception: traceback.print_exc(file=sys.stdout)
        print(f"[{time.time()-t:.0f} s]",flush=True)
E
date -u; timeout 1500 executed/wang-2020-ovarian/.venv/bin/python $TMPDIR/dev/nbrun.py > $TMPDIR/dev/out.txt 2>&1; date -u; grep -n "Error\|^\[" $TMPDIR/dev/out.txt | tr '\n' ' '; tail -5 $TMPDIR/dev/out.txt | cut -c1-300
```

```
Thu Dec 31 18:44:45 UTC 2026
Thu Dec 31 18:46:52 UTC 2026
5:[1 s] 11:['F'] 44:[43 s] 49:[4 s] 59:[5 s] 66:[8 s] 72:[0 s] 77:[5 s] 83:[0 s] 89:[0 s] 95:[0 s] 102:[0 s] 108:[0 s] 115:[0 s] 125:[0 s] 134:[0 s] 140:[0 s] 151:[0 s] 160:[0 s] 170:[0 s] 176:[0 s] 196:[1 s] 211:[30 s] 226:    raise KeyError(key) 227:KeyError: 'tab4-prog-rsn-parietal-positive' 228:[0 s] 243:    raise KeyError(key) 244:KeyError: 'tab4-e2-vta-ifg-negative' 245:[0 s] 260:    raise KeyError(key) 261:KeyError: 'tab4-e2-rsn-negative' 262:[0 s] 286:    raise KeyError(key) 287:KeyError: 'tab4-e2-vta-ifg-negative' 288:[0 s] 316:[22 s] 331:    raise KeyError(key) 332:KeyError: 'tab5-bas-drive-vta-reward' 333:[0 s] 348:    raise KeyError(key) 349:KeyError: 'tab5-bas-reward-rsn-negative' 350:[0 s] 365:    raise KeyError(key) 366:KeyError: 'tab5-bis-rsn-dlpfc-positive' 367:[0 s] 382:    raise KeyError(key) 383:KeyError: 'tab5-bis-rsn-thalamus-putamen' 384:[0 s] 392:NameError: name 'w_drive' is not defined 393:[0 s] 415:TypeError: unsupported format string passed to numpy.ndarray.__format__ Traceback (most recent call last):
  File "/tmp/claude-1001/dev/nbrun.py", line 19, in <module>
    print(f"[{time.time()-t:.0f} s]",flush=True)
             ^^^^^^^^^^^^^^^^^^^
TypeError: unsupported format string passed to numpy.ndarray.__format__
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json,re,os
p='entries/wang-2020-ovarian/reproduce_wang_2020_ovarian.ipynb'; nb=json.load(open(p))
for c in nb['cells']:
    if c['cell_type']=='code':
        t=''.join(c['source']); t2=t.replace("lead[claim]","DECIDES[claim]").replace("lead = {}\n","DECIDES = {}\n"); c['source']=t2.splitlines(True)
json.dump(nb,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write("\n")
p='entries/wang-2020-ovarian/group_stats.py'; s=open(p).read()
s=s.replace('or partial with one control variable (n - 3 degrees of freedom)','or partial with control variables (each takes one degree of freedom)')
assert s.count("        df -= 1\n")==1
s=s.replace("        df -= 1\n","        df -= Z.shape[1] - 1\n"); open(p,'w').write(s)
p=os.environ['TMPDIR']+'/dev/nbrun.py'; s=open(p).read()
s=s.replace("    n=[0]\n","    n=[0]; G={'__name__':'__main__'}\n").replace("R[\"sub-232\"]=R[\"sub-223\"]; continue","R[\"sub-232\"]=R[\"sub-223\"]; G.update(R=R,again=again); continue").replace("globals())","G)")
open(p,'w').write(s)
E
date -u; timeout 1500 executed/wang-2020-ovarian/.venv/bin/python $TMPDIR/dev/nbrun.py > $TMPDIR/dev/out.txt 2>&1; date -u; grep -n "Error\|^\[" $TMPDIR/dev/out.txt | tr '\n' ' '; grep -n "^####" $TMPDIR/dev/out.txt | tail -28
```

```
Thu Dec 31 18:47:02 UTC 2026
Thu Dec 31 18:51:10 UTC 2026
5:[1 s] 11:['F'] 44:[43 s] 49:[4 s] 59:[5 s] 66:[5 s] 72:[0 s] 77:[6 s] 83:[0 s] 89:[0 s] 95:[0 s] 102:[0 s] 108:[0 s] 115:[0 s] 125:[0 s] 134:[0 s] 140:[0 s] 151:[0 s] 160:[0 s] 170:[0 s] 176:[0 s] 196:[2 s] 211:[29 s] 249:[10 s] 307:[18 s] 387:[16 s] 410:[2 s] 438:[22 s] 466:[6 s] 496:[6 s] 524:[6 s] 552:[6 s] 565:[6 s] 583:[4 s] 622:[0 s] 671:[1 s] 716:[0 s] 747:[46 s] 751:[0 s] 97:#### 19 cell-18 ['claim:fig1-prog-higher-in-lp']
104:#### 21 cell-20 ['claim:fig1-e2-similar']
110:#### 24 cell-23 ['claim:tab3-e2-prog-correlated']
117:#### 27 cell-26 ['claim:tab2-bisbas-no-group-difference']
127:#### 30 cell-29 ['claim:tab3-subscale-intercorrelations']
136:#### 33 cell-32 ['claim:tab3-prog-bas-drive-trend']
142:#### 35 cell-34 ['claim:tab3-no-other-hormone-correlations']
153:#### 38 cell-37 ['claim:fig2-prog-moderates-e2-bis']
162:#### 41 cell-40 ['claim:fig2-conditional-e2-bis-tendencies']
172:#### 44 cell-43 ['claim:no-other-bisbas-moderation']
178:#### 47 cell-46 
198:#### 49 cell-48 ['claim:rsfc-no-group-difference']
213:#### 52 cell-51 ['claim:tab4-prog-rsn-parietal-positive']
251:#### 55 cell-54 ['claim:tab4-e2-vta-ifg-negative']
309:#### 58 cell-57 ['claim:tab4-e2-rsn-negative']
389:#### 61 cell-e2-specificity ['e2-specificity']
412:#### 64 cell-60 ['claim:tab4-opposite-hormone-parietal']
440:#### 67 cell-63 ['claim:tab5-bas-drive-vta-reward']
[... 10 more lines not kept]
```

**Agent**

All cells run, adding about 4 minutes. Next: the numbers and figures.

**Agent calls Bash**

```bash
sed -n 20,44p $TMPDIR/dev/out.txt; sed -n 178,310p $TMPDIR/dev/out.txt | cut -c1-900
```

```
Image headers, all participants:
kind  shape              voxel_mm_and_TR         
bold  (64, 64, 33, 240)  (3.438, 3.438, 4.2, 2.0)    49
T1w   (192, 256, 256)    (1.0, 1.0, 1.0)             49

Motion (paper excluded 2.5 mm or 2.5 degrees and more), brain volume, correlation of the warped grey matter with SPM's prior,
fit to the group template, offset of each normalised image along z (mm), and agreement of the mean images of readings (b) and (c) with (a):
     zero_voxels  brain_without_signal  max_mm  max_deg  brain_ml  grey_overlap  template_fit  epi_b_a  z_offset_a  z_offset_b  z_offset_c  epi_c_a
min        0.122                 0.005   0.209    0.122  1107.456         0.732         0.985    0.909        -3.0       -12.0        -3.0    0.351
50%        0.217                 0.011   0.557    0.795  1251.332         0.755         0.988    0.939         0.0        -3.0         3.0    0.660
max        0.555                 0.122   2.350    2.555  1504.600         0.772         0.990    0.965         3.0         3.0        12.0    0.832
offset along z, participants at each value (mm): {'a': {-3: 4, 0: 33, 3: 11}, 'b': {-12: 2, -9: 5, -6: 4, -3: 18, 0: 18, 3: 1}, 'c': {-3: 3, 0: 14, 3: 18, 6: 11, 9: 1, 12: 1}}
largest shares of zero voxels: {'sub-238': 0.555, 'sub-117': 0.544, 'sub-121': 0.477, 'sub-141': 0.272, 'sub-217': 0.265}
largest shares of the brain mask without signal: {'sub-238': 0.122, 'sub-121': 0.099, 'sub-117': 0.09, 'sub-128': 0.027, 'sub-216': 0.024}
at or over 2.5: {'sub-224': {'max_mm': 2.35, 'max_deg': 2.55}}
recordings off by 6 mm or more along z, of 48 : {'a': 0, 'b': 11, 'c': 13}
analysis mask voxels of 70651 : {'44': {'a': 64691, 'b': 64836, 'c': 67388}, '45 (pair as 223)': {'a': 64675, 'b': 64816, 'c': 67323}, '45 (pair as 232)': {'a': 64675, 'b': 64816, 'c': 67323}, '47 (cut runs kept)': {'a': 53327, 'b': 52776, 'c': 67298}, '49 (all files)': {'a': 53316, 'b': 52762, 'c': 67233}}
voxels per 6 mm seed: 33 ; without those at exactly 6 mm: 27 (
[... 139 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 310,440p $TMPDIR/dev/out.txt | cut -c1-700
```

```
DECIDING READING: R SN on E2, sign -, n = 47, df = 43, voxel T > 3.29, smoothness [7.4 7.8 8.2] mm FWHM
  significant clusters: k=36 p=0.004 T=-4.69 (-39,-69,-12) Occipital_Inf_L
  smallest corrected p of this sign: k=36 p=0.004 T=-4.69 (-39,-69,-12) Occipital_Inf_L
  left parietal: T at the printed peaks {(-21, -72, 57): -1.96, (-21, -63, 54): -2.72} ; cluster there: none
  left occipital: T at the printed peaks {(-45, -66, -12): -2.99, (-48, -60, -6): -2.3} ; cluster there: k=36 p=0.004 T=-4.69 (-39,-69,-12) Occipital_Inf_L
  right IPL: T at the printed peaks {(36, -42, 45): -2.82} ; cluster there: none
  right ITG: T at the printed peaks {(57, -51, -12): -1.4} ; cluster there: none

outcomes over the 60 readings of O1 to O3 and participants used: {'partially_reproduced': 29, 'not_reproduced': 29, 'reproduced': 2}
outcome       not_reproduced  partially_reproduced  reproduced
norm p_voxel                                                  
a    0.001                 7                     3           0
     0.005                 0                    10           0
b    0.001                 9                     1           0
     0.005                 3                     7           0
c    0.001                 8                     2           0
     0.005                 2                     6           2
                 n norm  p_voxel          covariates      band  significant                                          at_printed cut_away              outcome
47 (cut runs kept)    a    0.001 age + other hormone      main            1                                      left occipital        - partially_reproduced
47 (cut runs kept)    a    0.001                 age      main            1                                      left occipital        - partially_reproduced
[... 111 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 440,760p $TMPDIR/dev/out.txt | cut -c1-420; ls -la $TMPDIR/dev/*.png
```

```
#### 67 cell-63 ['claim:tab5-bas-drive-vta-reward']
DECIDING READING: VTA on BASd, sign +, n = 44, df = 41, voxel T > 3.30, smoothness [7.3 7.6 8. ] mm FWHM
  significant clusters: none
  smallest corrected p of this sign: k=3 p=0.999 T=4.10 (-12,-30,-9) outside AAL
  medial frontal: T at the printed peaks {(-3, 51, -6): 0.44, (0, 42, 6): -1.92, (0, 54, 6): 1.4} ; cluster there: none
  right striatum: T at the printed peaks {(18, 18, -12): 0.44, (9, 15, -18): 2.61, (18, 27, -6): 0.19} ; cluster there: none

outcomes over the 30 readings of O1 to O3 and participants used: {'not_reproduced': 30}
outcome       not_reproduced
norm p_voxel                
a    0.001                 5
     0.005                 5
b    0.001                 5
     0.005                 5
c    0.001                 5
     0.005                 5
 n norm  p_voxel covariates      band  significant at_printed cut_away        outcome
44    a    0.001        age      main            0          -        - not_reproduced
44    a    0.005        age      main            0          -        - not_reproduced
44    b    0.001        age      main            0          -        - not_reproduced
[... 296 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/dev/fig1.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cat papers/datasets/wang-2020-ovarian.yaml; grep -n "O3\.\|0.064\|fits neither" claims/wang-2020-ovarian.yaml | head; grep -n "interaction\|0.000\|int_1" -r paper/*s006* 2>/dev/null | head -2; python3 - <<'E'
import zipfile,re
for n in "4567":
    x=zipfile.ZipFile(f"paper/10.1371-journal.pone.0237032.supp-pone.0237032.s00{n}.docx").read("word/document.xml").decode()
    print(n,re.sub(r"\s+"," ",re.sub("<[^>]+>"," ",x))[:900])
E
grep -n "correlat.*OFC\|0.283" paper/*.txt | cut -c1-500 | head; sed -n '/^verifications/,/^[a-u]/p' attempts/adams-2017-01.yaml | head -60
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/text.py <<'PY'
import json
p='entries/wang-2020-ovarian/reproduce_wang_2020_ovarian.ipynb'; nb=json.load(open(p))
I={c['id']:c for c in nb['cells']}
g=lambda i:''.join(I[i]['source'])
def put(i,t): I[i]['source']=t.splitlines(True)
def sub(i,a,b):
    t=g(i); assert t.count(a)==1,(i,t.count(a),a[:50]); put(i,t.replace(a,b))
sub('cell-06','Readings (b) and (c) are off by up to 12 mm for a few, so (a) is the best aligned of the three as well as the deciding one.','''Readings (b) and (c) are poorly aligned: 11 and 13 of the 48 recordings are off by 6 mm or more, the radius of a seed, and up to 12 mm, so
many of their seeds miss their target. (a) is the best aligned of the three as well as the deciding one. Agreement of (b) and (c) with (a) is therefore weak extra support, and
the outcomes below are counted for each normalisation apart. The figure shows the seeds of reading (a) on every woman's mean functional image, with the outline of her own grey matter;
every seed has signal, and the front of the brain is missing in sub-117, sub-121 and sub-238.''')
sub('cell-37','fig, ax = plt.subplots(figsize=(6, 4))','''small = gs.moderation(gs.subsets(d)["44"], gs.subsets(d)["44"].BIS)
print(f"without sub-223 (PROG 452.56): p = {loo.set_index('sub').p['sub-223']:.4f}; in the 44 women of the image analyses: F = {small['F']:.3f}, p = {small['p']:.3f}")

fig, ax = plt.subplots(figsize=(6, 4))''')
ids=[c['id'] for c in nb['cells']]
i45=ids[ids.index('cell-46')-1]
put(i45,'''## Whole-brain connectivity

Each claim is tested under every reading of the claims file's O1 (voxel threshold 0.001 or 0.005), O2 (normalisation a, b
or c) and, for the hormones, O3 (covariates). The deciding reading (its D1) is threshold 0.001, normalisation (a), and age
and the other hormone as covariates.

### Which participants

The claims file has all 49 women. Two problems shown above bear on the images.

- One recording stands under two women, sub-223 and sub-232, and nothing in the files says whose it is. Protocol step 1.2 asks for each
  recording to be counted once, and giving it to the wrong woman would pair it with the wrong hormone levels. Both are left out of the
  deciding sample. This was decided before any image result was seen.
- Three runs (sub-117, sub-121, sub-238) have part of the front of the brain cut away. They are left out where a claim needs that part, and kept where they have signal at
  every place the paper prints. The next cell shows which claims these are.

So the deciding sample has 47 women for the claims on parietal, occipital, temporal, thalamic and putamen clusters, and 44 for those on frontal ones and for the comparison of the
whole brain between the groups. The first version of this notebook left the cut runs out everywhere, after a first look at the results; the rule by place was adopted
after the first verification, which pointed out that the missing front is no reason to drop them for an occipital cluster. It changes one outcome, tab4-e2-rsn-negative. Every
sample, up to all 49 files, is shown for every reading. The analysis mask of each sample holds only voxels with signal in all of its women, so with the cut runs kept
some frontal places are outside it ("region cut away").''')
def after(cell): return ids[ids.index(cell)+1]
put(after('cell-48'),'''**Result: reproduced, on an assumption.** In the deciding reading no cluster is significant for any seed; every corrected p is above 0.9. 56 of the 60 readings agree. The other four use the looser voxel threshold of 0.005 and normalisation (b) or (c), and find a cluster near the right supramarginal or inferior parietal gyrus for the left SN, stronger in the mid-LP. The outcome assumes the voxel threshold of 0.001.''')
put(after('cell-51'),'''**Result: not reproduced, on an assumption.** In the deciding reading (n = 47) PROG has no significant positive cluster for the right SN, and T at the two printed peaks is 0.95 and 0.76 (printed 4.42 and 4.46). None of the 20 readings with normalisation (a), and none of the 20 with (b), finds the cluster. Four of the 20 with the EPI template (c) do; that normalisation is the least well aligned.''')
put(after('cell-54'),'''**Result: reproduced, on an assumption, but as part of a widespread effect.** A significant negative cluster of 127 voxels, with its peak T of -5.91 at (57, 12, 12), lies at the printed inferior frontal peak (51, 12, 15), where T is -5.20. The criterion is met in every reading with normalisation (a) or (b) whose mask holds the region (24 of 24); with the EPI template 12 of 20 meet it and the other 8 are partial. With the cut runs kept, the region is outside the mask under (a) and (b), so those 16 readings cannot test it.

This is not a finding specific to the VTA and the inferior frontal gyrus. The deciding reading has 20 significant negative clusters, the largest (519 and 470 voxels) in the Rolandic operculum and precentral gyrus, where Table 4 lists one. The next section but one asks how much of it is a general decrease.''')
put(after('cell-57'),'''**Result: partially reproduced, on assumptions.** In the deciding reading (n = 47) one of the four printed clusters is found, the left occipital one: 36 voxels, corrected p = 0.004, peak T = -4.69 at (-39, -69, -12) (printed 323 voxels). The other three are not. T is negative at all six printed peaks, from -1.40 to -2.99 (printed 4.16 to 5.54 in size).

The outcome depends on who is included. The cluster is significant with 47 women and with all 49 files, and not with the 44 that leave out the three cut runs (13 voxels, p = 0.328), where the claim would not be reproduced. The mask is not the cause: inside the same voxels the 44 still give p = 0.273. Of the cut runs, sub-121 matters most: without her alone the cluster fails with 49 files (p = 0.130) and with 47 (p = 0.230); without sub-238 it fails with 47 (p = 0.238) and holds with 49 (p = 0.014). It also depends on the threshold: under normalisation (a) all 10 readings at 0.005 find at least one cluster, and 3 of 10 at 0.001. Two of the 60 readings, both with the EPI template at 0.005, find all four.''')
I['cell-e2-specificity-head']['metadata']={}; I['cell-robustness-head']['metadata']={}
put('cell-e2-specificity-head','''### How specific are the E2 effects?

A check on the two E2 claims above, asked for in verification. If women with more E2 have weaker connectivity of the midbrain with the whole brain, a cluster at a printed
place says little about that place. The mean connectivity of each seed with grey matter, head motion (mean framewise displacement) and the global signal are each taken into account. The paper does
none of this, so it changes no outcome.''')
put('cell-e2-specificity-text','''Much of the E2 effect is general. Women with more E2 have weaker VTA connectivity with grey matter as a whole (r = -0.415, p = 0.006, n = 44), and T is negative in 80% of the brain. With the mean grey matter
connectivity as a covariate the 20 negative clusters shrink to one. That one is at the printed inferior frontal place (20 voxels, p = 0.021), and with the global signal partialled out a cluster is also
there (32 voxels, one of three), so some of the effect is local. For the right SN the left occipital cluster does not survive either step. E2 is not related to motion (r = -0.017 and 0.018), and motion as a covariate changes neither
result.''')
put(after('cell-60'),'''**Result: not reproduced, on an assumption.** At (36, -42, 45) the signs are as printed (T is 0.76 for PROG and -2.82 for E2, n = 47), but in the deciding reading neither hormone has a significant cluster there. 51 of the 60 readings agree. In the other nine E2 alone has a cluster there and the claim would be partially reproduced: two with normalisation (a) at voxel p < 0.005, and seven with the EPI template. No reading finds a cluster for PROG and one for E2 together.''')
put(after('cell-63'),'''**Result: not reproduced.** BAS drive has no significant positive cluster for the VTA. T at the printed peaks lies between -1.92 and 1.40 in the medial frontal cortex and between 0.19 and 2.61 in the striatum (printed 3.78 to 4.74). No reading finds either cluster, under any of the three normalisations.''')
put(after('cell-66'),'''**Result: not reproduced.** BAS-reward responsiveness has no significant negative cluster for the right SN in the deciding reading. T at the printed peaks lies between -2.58 and 0.49. No reading finds any of the four clusters.''')
put(after('cell-69'),'''**Result: not reproduced.** BIS has no significant positive cluster for the right SN, and T at the printed peaks is 0.15 and 0.09 (printed 4.43 and 4.01). No reading finds the cluster or one elsewhere in the right middle frontal gyrus.''')
put(after('cell-72'),'''**Result: not reproduced.** T at the printed peaks is negative, -0.41 and -1.24 with n = 47 (printed 5.24 and 4.02), and no reading finds a cluster there or elsewhere in the right thalamus or putamen.''')
put(after('cell-75'),'''**Result: not reproduced.** Neither of the two claims it rests on is reproduced, in any reading. In the deciding reading BAS drive has no significant cluster for any seed. BIS has one for the VTA and none for the SN, the reverse of the pattern the paper describes.''')
j=ids[ids.index('cell-78')-1]
sub(j,'The last compares two participants processed again','The last compares one participant processed again')
put(after('cell-78'),'''The printed sizes and p-values fit a voxel threshold of 0.001 better (rms error 0.17 against 0.35), at 10.5 mm smoothness; the smoothness
measured here, 7.6 to 8.2 mm, is nearer to the 7.7 mm that 0.005 would need. The tables do not settle the threshold.

No other seed or side gives the printed effects for the BIS/BAS scores: the mean T at the printed peaks stays below 2 in the printed direction. The two E2
regressions do have the printed direction (4.22 for the VTA and 2.23 for the right SN). That shows the pipeline can find an effect, but it is weak evidence that it would find a local one, since the E2 effect is
widespread. The registrations' random sampling changes the maps of the participant checked very little (correlations of 0.999). The whole pipeline was not repeated with other seeds, as one pass takes about 50 minutes.''')
put(after('cell-82'),'''**Result: not reproduced, on an assumption.** With n = 44, r is -0.069 zero-order (p = 0.655) and 0.000 with E2 controlled (p = 0.999). The printed -0.283 is inside the 95% interval of the zero-order r (-0.359 to 0.232), so the data do not exclude it. 29 of the 30 readings agree; the exception keeps the cut runs, uses the EPI template and correlates mean time series (r = -0.288, p = 0.050).''')
put(after('cell-85'),'''**Result: not reproduced.** No reading of 30 reaches p < 0.05; the smallest p is 0.089. The deciding sample (n = 44) says little by itself: its interaction is 0.000046 (F = 0.071, p = 0.791) with a standard error of 0.000173, about the size of the effect the paper's conditional effects imply (0.000181). Even the interaction on the BIS scores, which all 49 women show, is absent in these 44 (F = 0.021, p = 0.886). Both lean on sub-223, one of the two women of the shared recording, who is second highest in PROG and in E2.

The outcome rests on the samples that have her. With the recording given to her (n = 45) the interaction is 0.000094 (p = 0.129), and with all files (48 with signal in the dlPFC) 0.000088 (p = 0.133), about half the implied size and with the printed sign. Their 95% intervals reach 0.000217 and 0.000204, so they do not exclude the implied effect. Whether the recording is hers is unknown; given to sub-232 instead, p = 0.818.''')
put(after('cell-88'),'''**Result: not reproduced, on an assumption.** In the deciding reading the effect of E2 is -0.0139 at low PROG (p = 0.508) and 0.0014 at high PROG (p = 0.972), so neither is significant. As for the interaction, 44 women without sub-223 can show little. With all files the effects are -0.0197 (p = 0.099) and 0.0096 (p = 0.469), with the printed signs and still not significant. 26 of the 30 readings agree; four with the EPI template, with the shared recording given to sub-223 or all files used, have a significant negative effect at low PROG and would be partially reproduced.''')
put('cell-robustness-head','''### How far the image outcomes depend on the correction, one woman, the sphere and the alignment

Checks asked for in verification. The first compares the parametric correction of the cluster sizes with a permutation test of the same regressions (the residuals reordered at random, 400 times
under the claim's seed and under four more). The second repeats the deciding readings without sub-224, whose motion is just over the paper's limit, with spheres of 27 voxels (the paper prints 28), with the global
signal partialled out, and under normalisations (b) and (c) with only the recordings they align to within 6 mm.''')
put('cell-robustness-text','''The parametric correction is not strict here. It calls clusters of 21 to 23 voxels significant, where the permutations ask for 20 to 43. So it did not hide the clusters that are missing: under permutation too, no cluster of the claims
that fail comes near significance (p = 0.13 or more). The inferior frontal cluster holds (p = 0.012). The left occipital cluster of tab4-e2-rsn-negative is borderline, at p = 0.040 under the claim's seed and 0.025 to 0.052 over the five.

Leaving out sub-224 changes one outcome: tab4-e2-rsn-negative would not be reproduced. Smaller spheres change none. Without the misaligned recordings (b) keeps the inferior frontal result and
(c) loses it, and neither finds any of the Table 5 clusters.''')
t=g('cell-robustness')
t=t.replace("{k: round(v.p_fwe.min(), 3) for k, v in G2.items()}","{k: round(float(v.p_fwe.min()), 3) for k, v in G2.items()}")
put('cell-robustness',t)
# summary
s=next(c['id'] for c in nb['cells'] if ''.join(c['source']).startswith('## Summary'))
sub(s,'| tab4-e2-rsn-negative | Not reproduced, on an assumption |','| tab4-e2-rsn-negative | Partially reproduced, on assumptions |')
json.dump(nb,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write("\n")
print(g(s)[1500:])
PY
python3 $TMPDIR/dev/text.py; date -u; grep -n "k_needed\|idxmax\|_p_max" entries/wang-2020-ovarian/*.ipynb | head -3; python3 -c "
import json;print([''.join(c['source'])[:3000] for c in json.load(open('entries/wang-2020-ovarian/reproduce_wang_2020_ovarian.ipynb'))['cells'][-3:]])"
```

```
reproduced: no difference between the cycle phases, and the negative relation of E2 with VTA to inferior frontal connectivity. The regressions on the BIS/BAS scores and
the region pairs are not.

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

### How this differs from the paper

- SPM8 and DPABI V3.2 were replaced: slice timing, realignment, coregistration, regression, filtering and cluster inference were written
  after SPM's algorithms, and the segmentation and nonlinear registrations are ANTs'. DARTEL is stood in for by a group template.
- 44 women in the images where the paper has 49. Three runs have part of the brain cut away and one recording stands under two women. The paper's own
  images presumably had neither problem.
- The voxel threshold, the normalisation, the covariates and the way a region pair is measured are not fixed by the paper. Every reading is shown;
  outcomes that depend on the choice are marked as resting on an assumption.

### What was found about the dataset

- sub-223 and sub-232 hold the same recording, functional and T1. The two women have very different hormone levels.
- In sub-117, sub-121 and sub-238 the defacing removed part of the front of the brain from the functional image.
- The PANAS scores are missing.
- 26 of 49 runs started outside the 12:00 to 19:00 the paper gives for all sessions.
[... 6 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/text2.py <<'PY'
import json
p='entries/wang-2020-ovarian/reproduce_wang_2020_ovarian.ipynb'; nb=json.load(open(p)); C=nb['cells']
def rep(c,a,b):
    t=''.join(c['source']); assert t.count(a)==1,(t.count(a),a[:50]); c['source']=t.replace(a,b).splitlines(True)
s=next(c for c in C if ''.join(c['source']).startswith('## Summary'))
t=''.join(s['source']); i=t.index("two are reproduced: no difference"); j=t.index("A failure to reproduce here may")
s['source']=(t[:i]+'''two are reproduced, one in part and ten are not.

- Reproduced: no difference between the cycle phases, and the negative relation of E2 with VTA to inferior frontal connectivity. The second is part of a widespread decrease of VTA connectivity with E2.
- In part: of the four clusters printed for E2 and the right SN, the left occipital one is found with 47 women and with all 49 files. It is not found with the 44 that leave out the cut runs, or without sub-224,
  and it does not survive a control for the seed's mean connectivity.
- Not reproduced: the regressions on the BIS/BAS scores, the PROG clusters and the region pairs. For the interaction of E2 and PROG on SN to dlPFC connectivity, the data do not exclude the effect the paper implies.

'''+t[j:]).splitlines(True)
rep(s,"- 44 women in the images where the paper has 49. Three runs have part of the brain cut away and one recording stands under two women. The paper's own\n  images presumably had neither problem.",
"- 47 women in the images, or 44 where a claim needs the front of the brain, where the paper has 49. One recording stands under two women, and three runs have part of\n  the brain cut away. The paper's own images presumably had neither problem.")
v=next(k for k,c in enumerate(C) if c['id']=='cell-54'); rep(C[v+1],"The next section but one asks","The section on the specificity of the E2 effects, below, asks")
r=next(c for c in C if c['id']=='cell-robustness-text'); rep(r,"(p = 0.13 or more)","(p = 0.13 or more under the claims' own seeds)"); rep(r,"holds (p = 0.012)","holds (p = 0.0125)")
json.dump(nb,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write("\n")
k=next(k for k,c in enumerate(C) if c['id']=='cell-37'); print(''.join(C[k+1]['source']))
p='entries/wang-2020-ovarian/README.md'; s=open(p).read()
def r2(a,b):
    global s; assert s.count(a)==1,a; s=s.replace(a,b)
r2("| tab4-e2-rsn-negative | Not reproduced, on an assumption |","| tab4-e2-rsn-negative | Partially reproduced, on assumptions |")
r2('''front of the brain was removed with the face. The deciding analysis of the images leaves these five out; the notebook shows the others too.''','''front of the brain was removed with the face. The deciding analyses of the images leave out the first two, and the other three where a claim needs the part they lack
(47 or 44 women); the notebook shows every sample. One outcome, tab4-e2-rsn-negative, depends on this choice.''')
r2("alignment of every normalised image; and the effect of the registrations' random seed.","alignment of every normalised image and the place of the seeds in it; the cluster-level correction against a permutation test; whether the effects of\nestradiol are specific or general; and the effect of the registrations' random seed in one participant.")
r2("about 50 minutes on 4 CPUs","about 55 minutes on 4 CPUs")
open(p,'w').write(s)
p='entries/wang-2020-ovarian/entry.yaml'; s=open(p).read(); r2("runtime_minutes: 50","runtime_minutes: 55"); open(p,'w').write(s)
PY
python3 $TMPDIR/dev/text2.py
cat > $TMPDIR/dev/one.py <<'E'
import sys,json; sys.path.insert(0,'entries/wang-2020-ovarian')
import matplotlib; matplotlib.use("Agg")
G={'__name__':'x'}
for c in json.load(open('entries/wang-2020-ovarian/reproduce_wang_2020_ovarian.ipynb'))['cells']:
    if c['id'] in('cell-01','cell-37'): exec(''.join(c['source']),G)
E
executed/wang-2020-ovarian/.venv/bin/python $TMPDIR/dev/one.py; grep -n "rank of PROG" $TMPDIR/dev/out.txt; date -u; git diff --stat; grep -n "—\|rather" entries/wang-2020-ovarian/*.{md,py,yaml,ipynb} | head
```

```
**Result: reproduced.** The interaction is positive with F(1,45) = 4.494, p = 0.0396, and the E2 coefficient is -0.245. It depends on single women: leaving out any one of six raises p to 0.05 or more, up to 0.6857.
openneuro:ds003114/1.0.1: 155 files, 49 participants
participants.tsv id: 07b4c075fb6e796712dc0a260f8f6a4a382172b2
BIS = E2 + PROG + E2 x PROG, n = 49: interaction b = 0.0017, F(1,45) = 4.494, p = 0.0396 (paper 0.002, 4.494, 0.040)
E2 coefficient -0.245, p = 0.159 (paper -0.245, 0.160)
leaving out one woman at a time: p from 0.0150 to 0.6857; p is 0.05 or more without 6 of 49: ['sub-128', 'sub-133', 'sub-221', 'sub-223', 'sub-225', 'sub-238']
without sub-223 (PROG 452.56): p = 0.6857; in the 44 women of the image analyses: F = 0.021, p = 0.886
PROG below its mean: slope of BIS on E2 = -0.226, r = -0.204, p = 0.240
PROG above its mean: slope of BIS on E2 = 0.215, r = 0.491, p = 0.075
plotted ranges: E2 1.86 to 16.61 pg/ml, BIS 12 to 20; no point falls outside the axes
57:rank of PROG among 49: [2, 34] ; rank of E2: [2, 24]
Thu Dec 31 18:52:52 UTC 2026
 entries/wang-2020-ovarian/README.md                |  10 +-
 entries/wang-2020-ovarian/entry.yaml               |   2 +-
 entries/wang-2020-ovarian/group_stats.py           |  81 +++-
 entries/wang-2020-ovarian/midbrain_fc.py           |  24 +-
 .../reproduce_wang_2020_ovarian.ipynb              | 406 +++++++++++++++++----
 5 files changed, 415 insertions(+), 108 deletions(-)
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
p='entries/wang-2020-ovarian/reproduce_wang_2020_ovarian.ipynb'; nb=json.load(open(p)); C=nb['cells']
k=next(k for k,c in enumerate(C) if c['id']=='cell-37')
C[k+1]['source']=["**Result: reproduced.** The interaction is positive with F(1,45) = 4.494, p = 0.0396, and the E2 coefficient is -0.245. It depends on single women: leaving out any one of six raises p to 0.05 or more. It depends most on sub-223, one of the two women of the shared recording: without her p = 0.686, and in the 44 women of the frontal image analyses p = 0.886."]
json.dump(nb,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write("\n")
E
python3 tools/entry.py check entries/wang-2020-ovarian 2>&1 | tail -15
```

```
0 error(s)
```

**Agent**

The checks pass. Starting the final clean run in the foreground, about 55 minutes, which should finish near 19:50.

**Agent calls Bash**

```bash
date -u; python tools/entry.py all entries/wang-2020-ovarian 2>&1 | tail -15; date -u; cat executed/wang-2020-ovarian/result.json
```

```
Thu Dec 31 18:53:15 UTC 2026
Installed kernelspec registry-wang-2020-ovarian in executed/wang-2020-ovarian/.venv/share/jupyter/kernels/registry-wang-2020-ovarian
0 error(s)
pass  reproduce_wang_2020_ovarian.ipynb  (3051 s)
Thu Dec 31 19:44:26 UTC 2026
{
 "entry": "wang-2020-ovarian",
 "python": "3.13",
 "results": [
  {
   "notebook": "reproduce_wang_2020_ovarian.ipynb",
   "ok": true,
   "seconds": 3051,
   "error": null
  }
 ]
}
```

**Agent**

The clean run passed in 51 minutes, inside the limit. Next check: do its numbers match the development pass the conclusions were written from?

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/cmp.py <<'E'
import json,os,re
nb=json.load(open('executed/wang-2020-ovarian/reproduce_wang_2020_ovarian.ipynb'))
new=[]
for c in nb['cells']:
    if c['cell_type']=='code':
        for o in c['outputs']:
            if o['output_type']=='error': print("ERR",c['id'])
            new+= [l.rstrip() for l in ''.join(o.get('text','')).split("\n") if l.strip()]
old=set(l.rstrip() for l in open(os.environ['TMPDIR']+'/dev/out.txt'))
for l in new:
    if l not in old: print(l[:260])
E
python3 $TMPDIR/dev/cmp.py
```

```
48 recordings under three normalisations in 47 min; none failed
without sub-223 (PROG 452.56): p = 0.6857; in the 44 women of the image analyses: F = 0.021, p = 0.886
  rsfc-no-group-difference without sub-224: significant clusters {'VTA': 0, 'R SN': 0, 'L SN': 0} , smallest corrected p {'VTA': 0.961, 'R SN': 0.999, 'L SN': 0.745}
run time 51 min
```

**Agent**

The results are identical: every number the conclusions quote is reproduced exactly. Now the attempt record and the question for the reader.

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/rec.py <<'PY'
import yaml,re
p='attempts/wang-2020-ovarian-01.yaml'; raw=open(p).read(); D=yaml.safe_load(raw)
O={o['claim']:o for o in D['outcomes']}
CL=[o['claim'] for o in D['outcomes']]
IM=CL[CL.index('rsfc-no-group-difference'):]
BACK={'tab4-prog-rsn-parietal-positive','tab4-e2-rsn-negative','tab4-opposite-hormone-parietal','tab5-bis-rsn-thalamus-putamen'}
seed='''The registrations sample voxels at random, so they have a seed, made from the paper's key and the word registration because all imaging claims share them. The protocol's four further seeds were not run, as one pass of the pipeline takes about 50 minutes; one participant processed with the seed plus 1000 is compared in the notebook (its maps correlate at 0.999).'''
s44='''44 women where the paper has 49. Both women of the shared recording are left out, and the three runs with part of the front of the brain cut away, as this claim needs that part. The other choices, up to all 49 files, are shown. Leaving out the pair was decided before any image result was seen, the cut runs after a first look at the results.'''
s47='''47 women where the paper has 49. Both women of the shared recording are left out, which was decided before any image result was seen. The three runs with part of the front of the brain cut away are kept, as they have signal at every place printed for this claim. The first version left them out here too; the rule by place was adopted after the first verification round. The other choices, up to all 49 files, are shown.'''
for c in IM:
    v=O[c]['deviations']
    for i,t in enumerate(v):
        if t.startswith('44 women'): v[i]=s47 if c in BACK else s44
        if t.startswith('The registrations sample'): v[i]=seed
        if 'SPM\'s brain prior at 0.5 as mask less voxels without signal' in t: v[i]=t.replace('as mask less voxels without signal','as mask where every woman of the sample has signal')
    v.append('The 6 mm spheres hold 33 voxels of the 3 mm grid, where the paper prints 28. Spheres of 27 voxels were run as a variant and '+('give the same outcome.' if c not in('rsfc-no-group-difference','bas-vta-bis-sn-dissociation') else 'change no outcome of the regressions; they were not run for this test.'))
O['fig2-prog-moderates-e2-bis']['notes']='p = 0.0396, interaction coefficient 0.0017. Leaving out any one of six women raises p to 0.05 or more. Most depends on sub-223, one of the two women of the shared recording (p = 0.6857 without her); in the 44 women of the frontal image analyses F = 0.021, p = 0.886.'
Q=' Questions for the paper\'s authors are in the findings.'
N={
'rsfc-no-group-difference':'Deciding reading, n = 44, no significant cluster for any seed. Largest cluster and smallest corrected p, VTA k = 5, 0.961; right SN k = 2, 1.000; left SN k = 6, 0.916. 56 of 60 readings agree. The other four, all with voxel p < 0.005 and normalisation (b) or (c), have a cluster near the right supramarginal or inferior parietal gyrus for the left SN (corrected p 0.001 to 0.049), stronger in the mid-LP. The same without sub-224, whose motion is just over the paper\'s limit.'+Q,
'tab4-prog-rsn-parietal-positive':'Deciding reading, n = 47, no significant positive cluster (smallest corrected p 1.000). T at the printed peaks is 0.95 and 0.76 (printed 4.42 and 4.46). None of 20 readings with normalisation (a) and none of 20 with (b) finds the cluster; four of 20 with the EPI template do. That normalisation puts 13 of 48 recordings 6 mm or more off, and with only the aligned ones it does not find it either.'+Q,
'tab4-e2-vta-ifg-negative':'Deciding reading, n = 44, cluster of k = 127, corrected p below 0.001 (0.0125 by permutation), peak T = -5.91 at (57, 12, 12), at the printed peak (51, 12, 15), where T = -5.20 (printed k = 71, T = 4.55 in size). All 24 readings with normalisations (a) and (b) whose mask holds the region reproduce it; the 16 with the cut runs kept cannot test it. With the EPI template 12 of 20 reproduce it and 8 would be partially reproduced. It is not specific to this region. There are 20 significant negative clusters where Table 4 lists one, up to 519 voxels, and E2 goes with weaker VTA connectivity with grey matter as a whole (r = -0.415, p = 0.006). With that mean connectivity as a covariate one negative cluster is left, at the printed place (k = 20, p = 0.021). E2 is not related to motion.'+Q,
'tab4-e2-rsn-negative':'Deciding reading, n = 47, one of the four clusters is found, the left occipital one, k = 36, corrected p = 0.004, peak T = -4.69 at (-39, -69, -12) (printed k = 323). T at the six printed peaks is -1.40 to -2.99 (printed 4.16 to 5.54 in size). The outcome rests on the sample. With all 49 files the cluster is also found (k = 36, p = 0.004); with the 44 women that leave out the three cut runs it is not (k = 13, p = 0.328) and the claim would not be reproduced. It is also lost without sub-121 or sub-238 alone, without sub-224, whose motion is just over the paper\'s limit, and with the seed\'s mean grey matter connectivity as a covariate or the global signal partialled out. By permutation its p is 0.040, 0.025 to 0.052 over five seeds. Under normalisation (a) 3 of 10 readings at voxel p < 0.001 and all 10 at 0.005 are partially reproduced. Over all 60 readings 29 are partially reproduced, 29 not and 2 in full.'+Q,
'tab4-opposite-hormone-parietal':'Deciding reading, n = 47. At (36, -42, 45) T = 0.76 for PROG and -2.82 for E2 (printed 4.46 and 4.66 in size), the printed signs, but neither has a significant cluster there. 51 of 60 readings agree; in nine E2 alone has a cluster there and they would be partially reproduced, two with normalisation (a) at voxel p < 0.005 and seven with the EPI template.'+Q,
'tab5-bas-drive-vta-reward':O['tab5-bas-drive-vta-reward']['notes'].replace('the open details.','the open details.'),
'tab5-bis-rsn-thalamus-putamen':'T at the printed peaks is -0.41 and -1.24 with n = 47 (printed 5.24 and 4.02). None of the 30 readings finds the cluster, or one elsewhere in the right thalamus or putamen.',
'bas-vta-bis-sn-dissociation':'Neither claim it depends on is reproduced under any reading. In the deciding reading BAS drive has no significant cluster for any of the three seeds, and BIS has one positive cluster for the VTA and none for either SN, the reverse of the pattern claimed.',
'fig4-prog-moderates-e2-sn-dlpfc':'p = 0.791 with 40 residual degrees of freedom. No reading of 30 reaches p < 0.05 (smallest 0.089). The deciding sample says little by itself. Its interaction is 0.000046 with a standard error of 0.000173, and the paper\'s conditional effects imply 0.000181. The outcome rests on the samples with sub-223 (PROG 452.56), who is one of the two women of the shared recording. With it given to her (n = 45) the interaction is 0.000094, F = 2.399, p = 0.129, and with all files (n = 48 with signal) 0.000088, F = 2.345, p = 0.133. The 95% interval with all files, -0.000028 to 0.000204, includes the implied effect, so the data do not exclude it. Given to sub-232, F = 0.054.',
'fig4-conditional-e2-sn-dlpfc':'p = 0.972 at PROG 339.244 and 0.508 at 7.210. At the mean the effect is -0.0096 (p = 0.297) and at +1 SD -0.0041 (p = 0.836). The signs at the two levels are as printed, but neither is significant; 44 women without sub-223 can show little (see the interaction). With all files the effects are 0.0096 (p = 0.469) and -0.0197 (p = 0.099). 26 of 30 readings agree; four with the EPI template, with the shared recording given to sub-223 or with all files, have a significant negative effect at low PROG and would be partially reproduced.'+Q,
}
for k,v in N.items(): O[k]['notes']=v
for c in ('fig3-prog-vta-ofc-negative',): assert 'earlier' not in O[c]['notes']
e=O['tab4-e2-rsn-negative']; e['outcome']='partially_reproduced'
e['deviations'].append('Assumption. The sample decides this outcome. The three cut runs are kept because they have signal at all six printed peaks and the claims file has all 49 women; the 44 without them would give not reproduced.')
F=D['findings']
f=next(f for f in F if 'cluster-forming threshold' in f['statement'])
f['statement']="The paper reports cluster-level FWE p < 0.05 but not the cluster-forming threshold. In some readings the outcomes for the hormones with the right SN, and for the group comparison, change between voxel p < 0.001 and 0.005. The printed sizes and p-values do not settle it; they fit 0.001 at 10.5 mm smoothness and, less well, 0.005 at 7.7 mm, and 7.2 to 8.2 mm was measured here. Which threshold was used?"
S=['fig4-samples']
same='No change.'
R=[
('demographics-age-no-difference','Cell 15: t(47) = -1.052, p = 0.298. Group sizes, means and d match.',same),
('fig1-prog-higher-in-lp','Cell 17: means 68.172 and 135.125, p = 0.048. It is borderline, with Welch p = 0.050.',same+' The Welch p was already stated.'),
('fig1-e2-similar','Cell 18: p = 0.233, and the means match.',same),
('tab3-e2-prog-correlated','Cell 20: r = 0.336, p = 0.018. The correlation comes from the FP group (r = 0.737); in LP it is 0.059.',same),
('panas-no-difference','No PANAS data in the archive. The snapshot has 155 files; the only table is participants.tsv, whose header has no affect column, and participants.json, the README and dataset_description.json do not mention PANAS. No part of the claim can be tested.',same),
('tab2-bisbas-no-group-difference','Cell 22: p = 0.648, 0.675, 0.700 and 0.744.',same),
('tab3-subscale-intercorrelations','Cell 24: all six r values match the printed ones, with the same significance pattern.',same),
('tab3-prog-bas-drive-trend','Cell 26: partial r = -0.267 (p = 0.067) and zero-order r = -0.269 (p = 0.061). Both are within tolerance and neither is below 0.05. (Problem 11) The claims file says PROG with BAS drive fits neither O3 form and gives a zero-order p of about 0.064. The data give zero-order p = 0.061, so the paper prints the partial r with the zero-order p. No misreading that changes a criterion.','No change to the claim. The note in the claims file is put to a reader in questions/wang-2020-ovarian.yaml.'),
('tab3-no-other-hormone-correlations','Cell 27: the smallest partial p is 0.229, and all seven r values match.',same),
('fig2-prog-moderates-e2-bis','Cell 29: F(1,45) = 4.494, p = 0.0396, E2 coefficient -0.245. Fragile: p reaches 0.05 or more when any one of six women is left out, one of them sub-223.','The notebook now prints p without sub-223 (0.686) and in the 44 women of the frontal image analyses (0.886), and the conclusion says the result depends most on her.'),
('fig2-conditional-e2-bis-tendencies','Cell 31: 0.348 (p = 0.070) and -0.232 (p = 0.170). Both are within tolerance.',same),
('no-other-bisbas-moderation','Cell 33: p = 0.538, 0.806 and 0.390.',same),
('rsfc-no-group-difference','Resting on an assumption. Cell 37: no cluster in the deciding reading (smallest corrected p = 0.916). Four of 60 readings have one, all for the left SN at p < 0.005 under normalisation (b) or (c). (Problem 7) The cluster correction is conservative; on synthetic null data one-sided family-wise error was 5 of 362 maps at voxel p < 0.001 and 0 of 118 at p < 0.005.','Outcome unchanged. The conclusion names the normalisations of the four readings, and the test is repeated without sub-224 (no cluster). A permutation test of the seven regressions was added. On these data it asks for clusters of 20 to 43 voxels where the parametric correction asks for 21 to 23, so the correction is not strict here. It was not run for this group comparison.'),
('tab4-prog-rsn-parietal-positive','Resting on an assumption. Cell 39: no significant cluster, T = 1.06 and 0.94 at the peaks. Four of 60 readings reproduce it, all under normalisation (c). (Problem 4) Normalisations (b) and (c) are poorly aligned, 6 mm or more in z for 11 and 13 of 48 recordings, so "55 of 60 readings" overstates the independent support.','Outcome unchanged. The deciding sample is now 47 women, as the cut runs have signal at the printed peaks (T = 0.95 and 0.76). Readings are counted for each normalisation apart, the text gives the 11 and 13 recordings, and (b) and (c) are repeated with the aligned recordings only.'),
('tab4-e2-vta-ifg-negative','Resting on an assumption. Cell 41: k = 127, corrected p < 0.001, T = -5.20 at (51, 12, 15). 52 of 60 readings reproduce it and 8 are partial, all under (c). (Problem 3) There are 20 significant negative clusters, including k = 519 and k = 470 in Rolandic and precentral cortex. The criterion is met, but this could be a global or physiological effect. It should not be described as a specific VTA-IFG finding. A diffuse effect is weak evidence that the pipeline can find effects.','Outcome unchanged. A section on specificity was added. E2 correlates with the mean grey matter connectivity of the VTA (r = -0.415); with that as a covariate the 20 clusters become one, at the printed place (p = 0.021). E2 is not related to motion. The conclusion, summary and notes now call the effect widespread, and the text on what it shows about the pipeline is weaker. The mask of each sample now holds only voxels with signal in all its women (problem 5), so 16 readings with the cut runs kept can no longer test this region and the count is 36 of 60. A cluster now counts as in a region when its peak or half its voxels are there (problem 10).'),
('tab4-e2-rsn-negative','Resting on the sample choice. Cell 43: the deciding settings find the left occipital cluster with all 49 files and with 47. They find nothing with n = 44, where the outcome would be not_reproduced. (Problem 1) The claims file specifies all 49 participants; the n = 44 sample is the author\'s own choice. Dropping the duplicated pair is well justified. Dropping the three cut runs is reasonable for frontal regions, but they were found after a first look at the results. The cuts are at the front, so they do not remove the left occipital cluster. The conclusion must state this dependence and not give a flat "not reproduced".','Outcome changed from not_reproduced to partially_reproduced. The cut runs have signal at all six printed peaks, so they are now kept for this claim (n = 47), closer to the claims file\'s 49. The conclusion states the dependence on the sample. The table asked for was added, with k, T and corrected p for all five samples and with each cut run left out singly; sub-121 matters most. The cluster is also lost without sub-224 and with the seed\'s mean connectivity as a covariate, which the notes say.'),
('tab4-opposite-hormone-parietal','Resting on an assumption. Cell 45: T = 0.94 and -2.90, with no cluster for either hormone. No reading reproduces it; 9 of 60 are partial.','Outcome unchanged. The deciding sample is now 47 women (T = 0.76 and -2.82). The conclusion wrongly said that a few readings have a cluster for both hormones; corrected, none does.'),
('tab5-bas-drive-vta-reward','Cell 47: 0 of 30 readings. T at the peaks runs from -1.92 to 2.61.','No change of outcome. The conclusion gives the exact range of T.'),
('tab5-bas-reward-rsn-negative','Cell 49: 0 of 30 readings.','No change of outcome.'),
('tab5-bis-rsn-dlpfc-positive','Cell 51: 0 of 30 readings. T = 0.15 and 0.09 at the peaks.','No change of outcome.'),
('tab5-bis-rsn-thalamus-putamen','Cell 53: 0 of 30 readings. T is negative at both peaks.','No change of outcome. The deciding sample is now 47 women (T = -0.41 and -1.24).'),
('bas-vta-bis-sn-dissociation','Cell 55: both claims it depends on fail. BIS also has a cluster for the VTA, the reverse of the claimed pattern.','No change of outcome. The conclusion and notes now say the pattern is the reverse.'),
('fig3-prog-vta-ofc-negative','Resting on an assumption. Cell 61: partial r = 0.000, zero-order r = -0.069 (p = 0.655). One non-deciding reading of 30 reproduces it (47 women, (c), O4 (b)). The interval, -0.359 to 0.232, still includes the printed r.','No change of outcome. The table prints the number of women in each row (problem 6), and the test is repeated without sub-224 and with 27-voxel spheres.'),
('fig4-prog-moderates-e2-sn-dlpfc','Cell 63: F = 0.071, p = 0.79. No reading reaches p < 0.05; the smallest p is 0.089. (Problem 2) The n = 44 sample is nearly uninformative for the interaction. sub-223 ranks second on both PROG and E2, so it carries much of the leverage. The conclusion should rest on the 49-file and "pair as 223" rows (b about 0.00009, p = 0.13), not on F = 0.071. Whether that recording belongs to sub-223 is unknown.','Outcome unchanged. The conclusion now rests on those rows and says the data do not exclude the effect the paper implies. Standard errors, intervals, leave-one-out p-values, the actual number of women (problem 6) and the BIS interaction in each sample were added.'),
('fig4-conditional-e2-sn-dlpfc','Resting on an assumption. Cell 65: -0.0139 (p = 0.508) and 0.0014 (p = 0.972). Four readings are partial, all under (c).','No change of outcome. The conclusion adds the effects with all files and says how little the 44 women can show.'),
]
assert [r[0] for r in R]==CL
D['verifications']=[dict(date='2026-12-31',kind='agent',by='Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)',
 reviewed='Round 1. The first executed notebook with the conclusion cells and the summary removed, the helper modules midbrain_fc.py and group_stats.py and the claims file, with the paper. The verifier tested helper functions on synthetic inputs and checked the file list of the archive; it did not re-run the imaging pipeline and had no attempt record. Its report is transcripts/wang-2020-ovarian/verifier-1-report.md. Also done in reply, apart from the responses below: a figure of the seeds on every normalised image, a variant with 27-voxel spheres (problem 8), and removal of the statement about two earlier unseeded runs (problem 9), whose tables were not kept.',
 results=[dict(claim=c,agrees=c!='tab4-e2-rsn-negative',outcome=('partially_reproduced' if c=='tab4-e2-rsn-negative' else O[c]['outcome']),reason=a,response=b) for c,a,b in R])]
class Du(yaml.SafeDumper): pass
Du.increase_indent=lambda self,flow=False,indentless=False: yaml.SafeDumper.__base__.__mro__[0] and yaml.emitter.Emitter.increase_indent(self,flow,indentless)
open(p,'w').write(yaml.dump(D,Dumper=yaml.SafeDumper,sort_keys=False,allow_unicode=True,width=105))
q='''# Question from attempt wang-2020-ovarian-01 (first verification round, 2026-12-31) about the claims file
# claims/wang-2020-ovarian.yaml, asked under docs/protocol.md, Author, step 1.6. No outcome depends on it.
dataset: OPENNEURO:ds003114
paper: doi:10.1371/journal.pone.0237032
questions:
- claim: tab3-prog-bas-drive-trend
  asked: 2026-12-31
  question: The opening comment (O3) says PROG with BAS drive (r = -0.267, p = 0.061) fits neither the
    partial nor the zero-order form, and the file's checks give a zero-order p of about 0.064. Should
    they say that Table 3 pairs the partial r with the zero-order p?
  passage: Table 3, PROG with BAS drive, r = -0.267, p = 0.061; Results, Hormone assays, where E2 and PROG
    are "each other's control variable".
  why: The verifier of attempt wang-2020-ovarian-01 reported it and found no misreading that changes a
    criterion. In the data the partial r is -0.267 (p = 0.067) and the zero-order r is -0.269 (p = 0.061).
    The 0.064 comes from putting the partial r into the zero-order formula. The claim is reproduced under
    either form, so the outcome is the same either way.
'''
open('questions/wang-2020-ovarian.yaml','w').write(q); yaml.safe_load(q)
PY
sed -i '/^class Du/d;/^Du\./d' $TMPDIR/dev/rec.py
P=executed/wang-2020-ovarian/.venv/bin/python; (python3 -c "import yaml" && python3 $TMPDIR/dev/rec.py) ; python tools/entry.py check entries/wang-2020-ovarian; git diff --stat; git diff attempts | head -60; grep -n "—\|rather\|earlier" attempts/wang-2020-ovarian-01.yaml questions/wang-2020-ovarian.yaml entries/wang-2020-ovarian/{README.md,*.py,*.ipynb}; sed -n 778,790p claims/wang-2020-ovarian.yaml; grep -n "each other" paper/*.txt | cut -c1-600; date -u
```

Result: not kept, because it reads the paper's text.

**Agent**

Everything validates. The diff is noisier than it should be because of line wrapping, so I'll match the file's original width and then do a last read of the record.

**Agent calls Bash**

```bash
python3 - <<'E'
import yaml,subprocess,difflib
p='attempts/wang-2020-ovarian-01.yaml'; D=yaml.safe_load(open(p)); old=subprocess.check_output(['git','show','HEAD:'+p],text=True)
O=yaml.safe_load(old)
best=min(range(90,121),key=lambda w: yaml.dump(O,Dumper=yaml.SafeDumper,sort_keys=False,allow_unicode=True,width=w)!=old)
print(best, yaml.dump(O,Dumper=yaml.SafeDumper,sort_keys=False,allow_unicode=True,width=best)==old)
open(p,'w').write(yaml.dump(D,Dumper=yaml.SafeDumper,sort_keys=False,allow_unicode=True,width=best))
from collections import Counter
print(Counter(o['outcome'] for o in D['outcomes']))
for a,b in zip(O['outcomes'],D['outcomes']):
    if a['outcome']!=b['outcome']: print(b['claim'],a['outcome'],'->',b['outcome'],b.get('assumed'))
print([(f['kind'],f.get('severity')) for f in D['findings']]==[(f['kind'],f.get('severity')) for f in O['findings']])
E
python tools/entry.py check entries/wang-2020-ovarian
python tools/entry.py all entries/wang-2020-ovarian 2>&1 | tail -4
git diff --stat; git status --short | grep -v '^?? \.'; git diff attempts | grep "^+" | sed -n 1,75p; rm -r "$TMPDIR/dev"; date -u
```

```
Permission for this tool use was denied. It requires approval, and this session has no approval surface — nobody can answer a permission prompt here — so it was denied automatically. The action was NOT performed; do not claim it succeeded, and do not retry it: this action, and anything else that requires approval, will be denied the same way for the rest of this session. Tell the user what was blocked and why you needed it, then continue with the parts of the task that do not require approval. What required approval: This Bash command contains multiple operations. The following parts require approval: python3 - <<'E'
import yaml,subprocess,difflib
p='attempts/wang-2020-ovarian-01.yaml'; D=yaml.safe_load(open(p)); old=subprocess.check_output(['git','show','HEAD:'+p],text=True)
O=yaml.safe_load(old)
best=min(range(90,121),key=lambda w: yaml.dump(O,Dumper=yaml.SafeDumper,sort_keys=False,allow_unicode=True,width=w)!=old)
print(best, yaml.dump(O,Dumper=yaml.SafeDumper,sort_keys=False,allow_unicode=True,width=best)==old)
open(p,'w').write(yaml.dump(D,Dumper=yaml.SafeDumper,sort_keys=False,allow_unicode=True,width=best))
from collections import Counter
print(Counter(o['outcome'] for o in D['outcomes']))
for a,b in zip(O['outcomes'],D['outcomes']):
    if a['outcome']!=b['outcome']: print(b['claim'],a['outcome'],'->',b['outcome'],b.get('assumed'))
print([(f['kind'],f.get('severity')) for f in D['findings']]==[(f['kind'],f.get('severity')) for f in O['findings']])
E
python tools/entry.py check entries/wang-2020-ovarian
python tools/entry.py all entries/wang-2020-ovarian 2>&1, sed -n 1,75p; rm -r "$TMPDIR/dev"; date -u
```

**Agent**

That combined command was denied, so nothing in it ran. The re-wrap was cosmetic and the cleanup optional, so I'm dropping both and doing only the final read-only checks.

**Agent calls Bash**

```bash
python tools/entry.py check entries/wang-2020-ovarian
```

**Agent calls Bash**

```bash
git diff --stat
```

**Agent calls Grep**

```json
{
 "pattern": "^  outcome: |^    agrees: false|^verifications|^  severity: critical",
 "path": "attempts/wang-2020-ovarian-01.yaml",
 "output_mode": "content"
}
```

**Agent calls Grep**

```json
{
 "pattern": "claim: tab4-e2-rsn-negative",
 "path": "attempts/wang-2020-ovarian-01.yaml",
 "output_mode": "content",
 "-A": 62
}
```

```
0 error(s)
```

```
37:  outcome: reproduced
43:  outcome: reproduced
52:  outcome: reproduced
57:  outcome: reproduced
63:  outcome: blocked
68:  outcome: reproduced
74:  outcome: reproduced
85:  outcome: reproduced
94:  outcome: reproduced
100:  outcome: reproduced
112:  outcome: reproduced
122:  outcome: reproduced
128:  outcome: reproduced
162:  outcome: not_reproduced
199:  outcome: reproduced
239:  outcome: partially_reproduced
283:  outcome: not_reproduced
319:  outcome: not_reproduced
348:  outcome: not_reproduced
376:  outcome: not_reproduced
[... 8 more lines not kept]
```

```
238:- claim: tab4-e2-rsn-negative
239-  outcome: partially_reproduced
240-  notebook: reproduce_wang_2020_ovarian.ipynb
241-  output: claim:tab4-e2-rsn-negative
242-  assumed: true
243-  notes: Deciding reading, n = 47, one of the four clusters is found, the left occipital one, k = 36, corrected
244-    p = 0.004, peak T = -4.69 at (-39, -69, -12) (printed k = 323). T at the six printed peaks is -1.40 to
245-    -2.99 (printed 4.16 to 5.54 in size). The outcome rests on the sample. With all 49 files the cluster is
246-    also found (k = 36, p = 0.004); with the 44 women that leave out the three cut runs it is not (k = 13,
247-    p = 0.328) and the claim would not be reproduced. It is also lost without sub-121 or sub-238 alone, without
248-    sub-224, whose motion is just over the paper's limit, and with the seed's mean grey matter connectivity
249-    as a covariate or the global signal partialled out. By permutation its p is 0.040, 0.025 to 0.052 over
250-    five seeds. Under normalisation (a) 3 of 10 readings at voxel p < 0.001 and all 10 at 0.005 are partially
251-    reproduced. Over all 60 readings 29 are partially reproduced, 29 not and 2 in full. Questions for the paper's
252-    authors are in the findings.
253-  deviations:
254-  - SPM8 and DPABI V3.2 are replaced. Slice timing, realignment, coregistration, regression, smoothing, filtering,
255-    the voxelwise tests and the cluster-level FWE correction are written after SPM's algorithms; the segmentation
256-    and the nonlinear registrations are made with ANTs.
257-  - Standard choices for what the paper does not state (claims file, O5 and O7). Slice timing to the middle
[... 107 more lines not kept]
```

```
attempts/wang-2020-ovarian-01.yaml                 | 888 +++++++++++++--------
 entries/wang-2020-ovarian/README.md                |  10 +-
 entries/wang-2020-ovarian/entry.yaml               |   2 +-
 entries/wang-2020-ovarian/group_stats.py           |  81 +-
 entries/wang-2020-ovarian/midbrain_fc.py           |  24 +-
 .../reproduce_wang_2020_ovarian.ipynb              | 408 ++++++++--
 6 files changed, 970 insertions(+), 443 deletions(-)
```

**Agent**

The round-1 revision is finished: one of the 25 outcomes changed. The final clean run passed in 51 minutes with 0 check errors, and its numbers match every conclusion. The attempt now has 13 claims reproduced, 1 partially reproduced, 10 not reproduced and 1 blocked. Nothing is committed.

## Outcome changed
**`tab4-e2-rsn-negative` goes from not reproduced to partially reproduced**, as the verifier argued. The three scans with the front of the brain cut away still have signal at every location the paper prints for this claim, so I now keep them (47 women). One of the four printed clusters is found, the left occipital one (36 voxels, p = 0.004).

The result is fragile, and the notebook and record say so. The cluster is lost:
- with the 44-woman sample
- without sub-121, sub-238 or sub-224 alone
- once each woman's average seed connectivity is controlled for

## Corrected
- **Sample:** 47 women are used where the cut scans cover the printed locations, and 44 where a claim needs the front of the brain. I adopted this rule after the verification, and the notebook says so.
- **E2 and the VTA:** this is now described as a widespread decrease. Controlling for average connectivity leaves 1 of 20 clusters, at the paper's inferior frontal location.
- **Fig. 4 interaction:** the conclusion now rests on the samples that include sub-223. They don't rule out the effect the paper implies.
- **Smaller fixes:**
  - Analysis masks now leave out areas without signal.
  - Region matching is stricter.
  - Counts are given per normalisation.
  - One wrong sentence about the opposite-hormone claim is corrected.

## Added
- Seed positions shown on every scan, a sample-by-sample table for the occipital cluster, and results without sub-224.
- Smaller 27-voxel seeds, which change no outcome.
- A permutation test of the cluster correction. The verifier called the correction conservative; on these data it is, if anything, slightly lenient.
- One question for a reader, about a p-value note in the claims file. No outcome depends on it.

## Not done
- **Earlier unseeded runs:** their tables were not kept, so I removed the statement that relied on them.
- **Other random seeds:** the full pipeline ran under one seed only, because each pass takes about 50 minutes. One participant was repeated with a second seed.
- **SPM8/DPABI comparison:** not possible here, because both need MATLAB.
- **Record formatting:** a last command to re-wrap the record's lines and delete my temporary files was denied. The record's diff therefore shows extra line-wrap changes, and the temporary files remain outside the repository.

## End of run

44 turns, 175 minutes, $4.65 at API prices, result: success.
