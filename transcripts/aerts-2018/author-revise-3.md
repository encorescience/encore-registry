# aerts-2018 · author-revise-3 · run 53031381688

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls -R entries/aerts-2018 | head -80; ls transcripts/aerts-2018; cat transcripts/aerts-2018/verifier-3-report.md; cat docs/protocol.md
```

```
<persisted-output>
Output too large (55.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/68f9813c-5bfb-4b75-bdb6-766952376fed/tool-results/bvk7r8akr.txt

Preview (first 2KB):
Thu Dec 31 20:46:37 UTC 2026
entries/aerts-2018:
README.md
entry.yaml
fine_step.ipynb
judge.py
reproduce_aerts_2018.ipynb
requirements.in
requirements.lock.txt
seeds.ipynb
tuning_and_range.ipynb
tvbtumor.py
author-report.md
author-revise-1-report.md
author-revise-1.md
author-revise-2-report.md
[... 31 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/aerts-2018; wc -c $(git ls-files .) | sort -n | tail -40; git ls-files . | grep -iE 'ya?ml$|md$'
```

```
44 requirements.in
  1257 entry.yaml
  4844 README.md
  6623 seeds.ipynb
 11477 fine_step.ipynb
 12965 tuning_and_range.ipynb
 19420 judge.py
 35387 tvbtumor.py
 58504 requirements.lock.txt
 90289 reproduce_aerts_2018.ipynb
240810 total
README.md
entry.yaml
```

**Agent calls Bash**

```bash
cd  cat transcripts/aerts-2018/verifier-3-report.md | tail -n +20 | head -c 28000
```

```
- One change moves toward the paper and two move away from it.
- However, the rule to prefer 0.1 ms was written after the results were known. The record should say so.

**The numbers derive from the data.** I recomputed what the printed per-subject tables allow (main 44, fine 6):

| Correlation | Main run, 1 ms | Coarse grid, 1 ms | Coarse grid, 0.1 ms |
|---|---|---|---|
| Fit with SC-FC | 0.797 | 0.818 | 0.845 |
| G with global efficiency | -0.629 | -0.605 | -0.235 |

All six match the notebooks. I could not recompute the regression p or the ANOVA p, because their inputs at 0.1 ms are not printed.

**The 0.1 ms run is not better in every respect:**
- **Tuning.** At the subjects' own optimal G, 77% of regions are within 0.3 Hz of the target, against 98% at 1 ms. The lowest subject mean is 2.44 Hz (fine 3). The claims file (M2) asks for about 3 Hz in each region.
- **Cause of the missed rate.** Fine 4 supports the explanation of a jump to a high-rate state for CON03 and CON08. In PAT10, 3 Hz is reached. Only three subjects were tested, and only with a common shift of all J values. The record's flat "because" is therefore too strong.
- **Grid and seed.** The run has one seed and G in steps of 0.12, where M2 has 0.015. Its highest G is 2.89, not 2.995.
- **"The authors' step".** Neither the paper nor the claims file gives a step. It comes from the linked C code, which is not the program the authors ran. The record's reasons word this correctly; the README and the notebooks do not.

## Each claim

[... 41 more lines not kept]
```

**Agent calls Bash**

```bash
cd  wc -c docs/protocol.md; head -c 29000 docs/protocol.md
```

```
50016 docs/protocol.md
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
  understand the claims, but the claims file binds it: it cannot change a
  claim's statement, expected values or criterion. A method detail the file
  lacks it takes from the paper, citing the passage, and it asks a reader
[... 443 more lines not kept]
```

**Agent calls Bash**

```bash
cd  tail -c +29001 docs/protocol.md | head -c 29000
```

```
** Quote the claim. The cells that show the
   result carry the tag `claim:<id>`.
   - Print the numbers the conclusion rests on; a figure alone is not enough.
   - Give the range of every plotted quantity, or say how many points fall
     outside the axes.
   - When cells or trials come from several animals, break the result down by
     animal, or by session when there is one subject.
   - When a threshold or criterion is a choice, show how the result changes
     with it. Give every number its null or reference where the conclusion
     compares it with chance.
   - Report how much was dropped: units, trials, features, and fits that
     failed, did not converge or had nothing to fit.
   - Quote a bound or an effect size for every variant you show, not only the
     main one.
   - End with a short conclusion beginning "**Result: ...**". Every sentence
     in it must be backed by a number printed above it. Analyses run outside
     the notebook, while preparing, may be mentioned as not run here, but
     never decide an outcome or supply a number in the record.
4. **Summary.** A table of all claims and outcomes, how the analysis differs
   from the paper's, and what was found about the dataset.
[... 338 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat entries/aerts-2018/entry.yaml entries/aerts-2018/README.md; grep -rl aerts-2018 --include=* . --exclude-dir=.git | head -30; ls; cat transcripts/aerts-2018/author-revise-2-report.md
```

```
schema_version: 1
name: aerts-2018
type: reproduction
title: Virtual Brain models of brain tumor patients (Aerts et al. 2018)
description: Tests the findings of Aerts et al. (2018) on OPENNEURO:ds001226, which holds the scans, the
  connectivity matrices, the tumor masks and the test scores of 25 brain tumor patients and 11
  controls. It simulates each subject's functional connectivity with the Reduced Wong-Wang model,
  compares the fitted global coupling and local inhibition between groups and between tumor and
  other regions, and relates them to network topology and cognitive scores.
license: Apache-2.0
python: "3.13"
notebooks:
- path: reproduce_aerts_2018.ipynb
  title: Reproducing Aerts et al. (2018) from ds001226
  runtime_minutes: 20
- path: seeds.ipynb
  title: The claims on simulations under five seeds
  runtime_minutes: 20
- path: tuning_and_range.ipynb
  title: The claims on simulations under a second tuning rule and a wider range of G
[... 171 more lines not kept]
```

**Agent calls Bash**

```bash
cat .ripgreprc | head -5; wc attempts/aerts-2018-01.yaml; head -c 29000 attempts/aerts-2018-01.yaml
```

```
cat: .ripgreprc: Permission denied
 1253 14564 88098 attempts/aerts-2018-01.yaml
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
    harness: Claude Code
    model: claude-opus-5-6
[... 354 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29001 attempts/aerts-2018-01.yaml | head -c 29500
```

```
- The five seeds, the other tuning rule, the wider range of G and the step of 0.1 ms were run with G in steps
    of 0.12, where the main analysis has the paper's 0.015.
- claim: fig3d-corrected-j-nontumor-higher
  outcome: reproduced
  notebook: reproduce_aerts_2018.ipynb
  output: claim:fig3d-corrected-j-nontumor-higher
  notes: Medians 0.555 (controls), 0.604 (meningioma), 0.592 (glioma), KW = 9.96, p = 0.007. With area p = 0.015,
    with the other tuning rule 0.012, over five seeds 0.002 to 0.007, with G up to 6 0.006. With the second atlas
    p is 0.042 to 0.12, and three of its six definitions do not reproduce the claim with either measure of size.
    The size correction has no intercept, as in PSE.m; with an intercept p = 0.970, and 0.991 with area. With the
    step of 0.1 ms p = 0.005.
  deviations:
  - Assumed. The parcellations of the glioma patients are not deposited, so the atlas was moved into each patient's
    scan with the region centers of that patient's parcellation (centres.txt), and the interpolated masks were cut
    at 0.5. Region centers left out of the fit are predicted to 4.3 mm in the median. Other definitions of the tumor
    regions change the outcome, as the notes say.
  - Region size is the number of voxels in functional space; the surface area gives the same outcome (O2).
  - The simulator is written from the constants of the group's public C code (TVBii.c) and the equations of the
    Methods, since the binary the authors ran is not public. It takes steps of 1 ms in place of 0.1 ms, for speed.
    With 0.1 ms, tested in all 36 subjects (fine_step.ipynb), the outcome is the same.
[... 330 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +58501 attempts/aerts-2018-01.yaml | head -c 29500; head -20 transcripts/aerts-2018/verifier-3-report.md; ls -la executed/aerts-2018; cat executed/aerts-2018/result.json executed/aerts-2018/.clean-run.json | head -60; git status --short; git check-ignore executed
```

```
<persisted-output>
Output too large (32.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/68f9813c-5bfb-4b75-bdb6-766952376fed/tool-results/b48qdq1ag.txt

Preview (first 2KB):
atient the file names. The masks of PAT02, PAT03, PAT05 and PAT06 are
    not in tumor_masks at all; they are in derivatives/mriqc, in the folders of PAT27, PAT28, PAT29 and PAT31. A
    user who goes by folder analyses the wrong patient's tumor.
  about: data
  severity: major
  notebook: reproduce_aerts_2018.ipynb
  output: finding-tumor-mask-folders
- kind: metadata_error
  statement: In derivatives/mriqc, none of the 32 subject folders with a functional report holds the report of the
    subject it names. The folder of control CON04, for example, holds PAT01's report. In all 32 the file name and
    the subject written inside the JSON file agree with each other and contradict the folder.
  about: data
  severity: major
  notebook: reproduce_aerts_2018.ipynb
  output: finding-mriqc-folders
- kind: data_missing
[... 22 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/show.py <<'E'
import json,sys
nb=json.load(open(sys.argv[1])); sel=set(map(int,sys.argv[2].split(','))) if len(sys.argv)>2 else None
for i,c in enumerate(nb['cells']):
    if sel is not None and i not in sel: continue
    print(f'=== {i} {c["cell_type"]} {c.get("id")} {c["metadata"].get("tags")}'); print(''.join(c['source']))
    for o in c.get('outputs',[]):
        t=o.get('text') or o.get('data',{}).get('text/plain') or o.get('traceback','')
        print('--- out'); print(''.join(t))
E
for n in fine_step; do python $TMPDIR/show.py executed/aerts-2018/$n.ipynb; done
```

```
=== 0 markdown 2acfd8a8 None
# Aerts et al. (2018): the authors' step of 0.1 ms, in all subjects

Third companion of `reproduce_aerts_2018.ipynb`, on the same snapshot of
[OPENNEURO:ds001226](https://openneuro.org/datasets/ds001226/versions/5.0.1), 5.0.1, pinned for the reason given there.
The authors' C code takes steps of 0.1 ms; the other notebooks take 1 ms, for speed. Here the claims on the fit and the parameters (19 of the 23 on simulations) are judged with 0.1 ms in all 36 subjects, with J_i tuned at that
step, beside the same computation with 1 ms. The helper functions, criteria and seed are those of the main notebook. To fit the time limit, G is explored in steps of 0.12 in place of 0.015 for both, and the three claims of Figure 2 and the one on repetition times, which need further simulations, are left out.
=== 1 code 1815b15d ['sanity']
import time
import zlib
from concurrent.futures import ThreadPoolExecutor

import numpy as np
import pandas as pd

import judge
import tvbtumor as tvb

pd.set_option("display.width", 250, "display.max_columns", 40, "display.max_rows", 400, "display.precision", 3, "display.max_colwidth", 90)
started = time.time()
[... 242 more lines not kept]
```

**Agent calls Bash**

```bash
python $TMPDIR/show.py executed/aerts-2018/tuning_and_range.ipynb | cut -c1-1500 | head -c 29000
```

```
=== 0 markdown dcdf7efb None
# Aerts et al. (2018): the tuning rule and the range of G

Second companion of `reproduce_aerts_2018.ipynb`, on the same snapshot of
[OPENNEURO:ds001226](https://openneuro.org/datasets/ds001226/versions/5.0.1), 5.0.1, pinned for the reason given there.
In the main notebook the optimal G of most subjects lies at the upper limit of the paper's range. This notebook asks how
far the claims on simulations depend on that limit and on how J_i is tuned, with the same helper functions, criteria and seed.

1. Range: G explored up to 6, twice the paper's limit.
2. Tuning, reading (a) of O1: J_i tuned by the published algorithm of Deco et al. (2014), on the mean input current in
   windows of 10 s, with up to the 10,000 rounds per G that TVBii_run.sh allows.

The step of the simulation is tested in `fine_step.ipynb`.

To fit the time limit, G is explored in steps of 0.12 in place of 0.015 throughout; these are the values of G at which J_i is tuned.
=== 1 code faad988c ['sanity']
import time
import zlib
from concurrent.futures import ThreadPoolExecutor

[... 391 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; nproc; lscpu | grep Model; ls -la executed/aerts-2018; cat executed/aerts-2018/result.json; cat executed/aerts-2018/.clean-run.json | head -c 1500; git status --short; grep -n "claim:\|proposed\|outcome\|\.tags\|\"tags\"" tools/entry.py | head -60; wc -l attempts/aerts-2018-01.yaml; grep -n "^verifications\|^findings\|^- round\|^  round\|^[a-z]" attempts/aerts-2018-01.yaml
```

```
Thu Dec 31 20:47:06 UTC 2026
4
Model name:                              Intel(R) Xeon(R) 6975P-C
Model:                                   173
total 532
drwxr-xr-x 3 runner runner   4096 Dec 31 19:54 .
drwxr-xr-x 3 runner runner   4096 Dec 31 20:46 ..
-rw-r--r-- 1 runner runner    791 Dec 31 19:54 .clean-run.json
drwxr-xr-x 5 runner runner   4096 Dec 31 18:33 .venv
-rw-r--r-- 1 runner runner  24307 Dec 31 19:54 fine_step.ipynb
-rw-r--r-- 1 runner runner 440487 Dec 31 18:48 reproduce_aerts_2018.ipynb
-rw-r--r-- 1 runner runner    456 Dec 31 19:54 result.json
-rw-r--r-- 1 runner runner  13633 Dec 31 19:05 seeds.ipynb
-rw-r--r-- 1 runner runner  39013 Dec 31 19:23 tuning_and_range.ipynb
{
 "entry": "aerts-2018",
 "python": "3.13",
 "results": [
  {
   "notebook": "reproduce_aerts_2018.ipynb",
[... 109 more lines not kept]
```

**Agent calls Bash**

```bash
cat $TMPDIR/show.py >/dev/null; python - <<'E'
import json
nb=json.load(open('executed/aerts-2018/reproduce_aerts_2018.ipynb'))
for i,c in enumerate(nb['cells']):
    if c['cell_type']=='markdown': print(f'=== {i}'); print(''.join(c['source']))
E
```

```
<persisted-output>
Output too large (37.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/68f9813c-5bfb-4b75-bdb6-766952376fed/tool-results/baxkjkicj.txt

Preview (first 2KB):
=== 0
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
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 820,1253p attempts/aerts-2018-01.yaml | grep -v "^$" | head -c 29500
```

**Agent calls Bash**

```bash
python $TMPDIR/show.py executed/aerts-2018/seeds.ipynb | cut -c1-1200; python $TMPDIR/show.py executed/aerts-2018/tuning_and_range.ipynb 9,10,11,12
```

```
(relative or absolute), and which pairs of regions the stability of the modules is averaged over.
  about: paper
- kind: code_mismatch
  statement: The C code linked for the simulator belongs to the group's hybrid model and sets J_NMDA to 0, with
    the comment that it is replaced by injected input. As it stands it does not run the model the Methods describe,
    which has J_NMDA at 0.15 nA and no injected input.
  about: paper
- kind: paper_inconsistency
  statement: The Results give a negative association between reaction time and J in tumor regions, so that slower
    patients have lower values. The Discussion says that patients who did worse had higher values. This attempt
    finds the direction of the Results.
  about: paper
- kind: paper_inconsistency
  statement: The sentence on the cognitive scores without an association names one measure twice, since span length
    is the working memory score. Planning accuracy may have been meant. Neither is associated with a parameter here.
  about: paper
- kind: other
  statement: The group differences in size-corrected J (Figure 3C and 3D) depend on the regression on region size
    having no intercept, as PSE.m writes it. With an intercept the medians do not differ between groups in this
    attempt (p 0.197 and 0.970).
[... 414 more lines not kept]
```

```
=== 0 markdown a6f3f9f3 None
# Aerts et al. (2018): five seeds

Companion of `reproduce_aerts_2018.ipynb`, on the same snapshot of
[OPENNEURO:ds001226](https://openneuro.org/datasets/ds001226/versions/5.0.1), 5.0.1, pinned for the reason given there.
It repeats the claims that rest on simulations, with the same helper functions and the same criteria, under the seed of `model-fit-mean` and that seed
plus 1000, 2000, 3000 and 4000. J_i is tuned anew under each seed. To fit the time limit, G is explored in steps of 0.12 in place of 0.015, for all five
seeds alike; these are the values of G at which J_i is tuned. The first seed is that of the main notebook, so its column against the main notebook shows the effect of the coarser grid alone, and
the columns against each other show the effect of the seed.
=== 1 code ee975a11 ['sanity']
import time
import zlib
from concurrent.futures import ThreadPoolExecutor

import numpy as np
import pandas as pd

import judge
import tvbtumor as tvb

[... 158 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/aerts-2018; cat > $TMPDIR/chk.py <<'E'
import sys; sys.path.insert(0,'entries/aerts-2018')
import json
nb=json.load(open('entries/aerts-2018/seeds.ipynb'))
exec(''.join(nb['cells'][1]['source']))
r=tvb.run_model(con, people, seed_of("model-fit-mean")+1000, "rate", step=8)
judge.compare({"s1000":r},data)
E
export NUMBA_CACHE_DIR=$TMPDIR/nc; time ../../executed/aerts-2018/.venv/bin/python $TMPDIR/chk.py 2>&1 | tail -80; cd ../..; git status --short | grep -v '^??'; date -u
```

**Agent calls Bash**

```bash
grep -n "fastmath\|njit\|set_num_threads\|environ" entries/aerts-2018/tvbtumor.py; grep -n "def \|^class" entries/aerts-2018/judge.py; sed -n '/def compare/,/^def /p;/def coupling/,/^def /p;/fig5-g\|def model_fit\|tracks/p' entries/aerts-2018/judge.py; F=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/68f9813c-5bfb-4b75-bdb6-766952376fed/tool-results/baxkjkicj.txt; tail -c +2000 $F | head -c 24000
```

**Agent calls Bash**

```bash
F=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/68f9813c-5bfb-4b75-bdb6-766952376fed/tool-results/baxkjkicj.txt; tail -c +26000 $F; grep -n "proposed" -r schemas tools/*.py docs/agents/author-revise-3.md | head -30; grep -n "claim:" tools/entry.py tools/*.py | head -20
```

```
36 subjects: {'MEN': 14, 'CON': 11, 'GLI': 11}; tumor regions in all 141; motion 0.051 to 0.821 mm; 66 s
model-fit-mean: ['yes']
    mean: 0.257
model-fit-tracks-sc-fc: ['no']
    r: 0.835
model-fit-no-group-difference: ['yes']
    p_anova: 0.422
model-fit-no-lesion-size-effect: ['yes']
    p: 0.885
fig2-optimization-improves-fit: ['yes']
    p: 3.99e-27
fig2-individual-beats-average-parameters: ['no']
    D_minus_A: 0.148
    D_minus_B: 0.146
fig2-average-sc-as-good: ['yes']
    D_minus_C: 0.0151
    p_DC: 0.698
fig3a-j-tumor-more-variable: ['yes']
    p_levene: 0.00076
fig3a-j-tumor-mean-trend: ['no']
[... 46 more lines not kept]
```

```
215:    formula MCFLIRT reports. MCFLIRT itself is not in this environment; the notebook compares the relative
270:@nb.njit(fastmath=True, inline="always")
279:@nb.njit(fastmath=True, nogil=True, error_model="numpy")
288:@nb.njit(fastmath=True, nogil=True, error_model="numpy")
370:@nb.njit(fastmath=True, nogil=True, error_model="numpy")
548:@nb.njit
15:class Data:
18:    def __init__(self, people, con, tumor, scores, metrics):
25:def group_table(v, d):
39:def table(rows):
43:def pick(t, *cols):
48:def fit_claims(run, d, label):
64:def figure2(run, label):
85:def figure3(run, d, label, tumor=None, sizes=("voxels", "area")):
118:def strength_size(d):
128:def tumor_against_rest(d, values, tumor=None):
140:def tumor_size_claims(d, tumor=None):
152:def figure4(d):
170:def figure5(run, d, label, tumor=None, sizes=("voxels", "area")):
194:def coupling(run, d):
[... 279 more lines not kept]
```

```
ough the latter gives 0.03 on the coarser grid (`tuning_and_range.ipynb`).
=== 81
## Model parameters and network topology (Figure 5)

`fig5-g-global-efficiency`: *Subjects whose structural network has a higher global efficiency have a lower optimal global coupling (r = -0.67).* (Results, Modeling parameters are associated with structural network topology and cognitive performance, paragraph 1; Figure 5, left)

`fig5-j-nontumor-global-efficiency`: *In patients, a higher global efficiency goes with lower size-corrected local inhibition in non-tumor regions (r = -0.45).* (Results, Modeling parameters are associated with structural network topology and cognitive performance, paragraph 1; Figure 5, right)

`j-tumor-not-related-to-efficiency`: *Global efficiency is not related to local inhibition in the regions directly affected by the tumor.* (Discussion, Predictors of individual biophysical model parameters, paragraph 6)

`no-modularity-participation-association`: *No model parameter is associated with modularity or the participation coefficient.* (Results, Modeling parameters are associated with structural network topology and cognitive performance, paragraph 1)
=== 84
**Result: partially reproduced, on an assumption.** Under the seed used here, subjects with a higher global efficiency have a lower optimal G (t = -4.39, p = 0.0001) and r is -0.64, within the margin of the paper's -0.67. All six readings of the covariates agree. This
alone would be a reproduction. The outcome is recorded one step lower.

- The main reason is the limit on G. 23 of 36 subjects have their optimum at the highest value explored, and when G may go beyond it the link is gone: r = -0.07 with G up to 4.45 and -0.08 up to 6 (`tuning_and_range.ipynb`). This is what sets the claim apart from `model-fit-tracks-sc-fc`, which depends on the seed as well but holds as a strong association in every range.
- Within the range the evidence is mixed. On this grid the link survives measures that allow for th
[... 128 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 540,575p tools/entry.py; grep -n "add_argument\|add_parser" tools/entry.py; sed -n 43,62p entries/aerts-2018/judge.py; sed -n 85,117p entries/aerts-2018/judge.py; sed -n 170,193p entries/aerts-2018/judge.py; sed -n 242,277p entries/aerts-2018/judge.py; sed -n 300,345p schemas/attempt.schema.json; sed -n '/claim: \(model-fit-tracks-sc-fc\|fig3a-j-tumor-mean-trend\|fig5-g-global-efficiency\)$/,/^- /p' claims/aerts-2018.yaml; python -c "
import json;d=json.load(open('schemas/attempt.schema.json'));print(json.dumps(d['properties']['verifications'])[:3500])"
```

```
if r.returncode == 0:
        set_python(entry_dir, version)
        print(f"wrote {entry_dir.name}/requirements.lock.txt (Python {version}, with hashes)")
    return r.returncode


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

[... 185 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -A45 "id: \(model-fit-tracks-sc-fc\|fig3a-j-tumor-mean-trend\|fig5-g-global-efficiency\)$" claims/aerts-2018.yaml | grep -v "^--$" | cut -c1-220 | head -120; python $TMPDIR/show.py entries/aerts-2018/reproduce_aerts_2018.ipynb 45,51,69,82,83,106,107 | cut -c1-900; git log --oneline | head -5; grep -n "0\.1 ms\|authors' step\|because" entries/aerts-2018/{tvbtumor,judge}.py | cut -c1-250
```

```
178:- id: model-fit-tracks-sc-fc
179-  statement: Subjects whose simulated connectivity fits better also have a higher correlation between
180-    structural and empirical functional connectivity (r = 0.68).
181-  source: Results, Model fit of personalized virtual brain models, paragraph 1
182-  quote: The obtained correlations between simulated and empirical functional connectivity in turn
183-    correlated with the correlation coefficients between the subject's structural and empirical
184-    functional connectivity (Pearson's r (SC-FC emp , FC emp -FC sim ) = 0.68, 95% CI 0.45–0.82, p <
185-    0.0001)
186-  statistics:
187-  - test: Pearson correlation
188-    statistic: r = 0.68
189-    p: 0.0001
190-    p_relation: "<"
191-    ci:
192-      level: 0.95
193-      low: 0.45
194-      high: 0.82
195-    n: 36 subjects
196-  expected:
197-    quantity: Pearson r over subjects between SC-FCemp correlation and FCemp-FCsim correlation
[... 152 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/edit.py <<'E'
import json, copy
D='entries/aerts-2018/'
def load(n): return json.load(open(D+n))
def save(n,nb):
    raw=open(D+n).read(); ind=1
    open(D+n,'w').write(json.dumps(nb,indent=ind,ensure_ascii=False)+('\n' if raw.endswith('\n') else ''))
def S(c): return ''.join(c['source'])
def put(c,s): c['source']=s.splitlines(keepends=True)
def rep(c,*prs):
    s=S(c)
    for a,b in prs:
        assert s.count(a)>=1,(a,s[:80]); s=s.replace(a,b)
    put(c,s)

RULE="""the step of the C code the paper links, whose constants and target rate this attempt adopts"""
# ---------------- main
n='reproduce_aerts_2018.ipynb'; nb=load(n); C=nb['cells']
rep(C[0],("repeats most of them with the authors' step of 0.1 ms.","repeats 19 of them with a step of 0.1 ms, that of the C code the paper links. Where a claim was tested at both steps, that step decides its outcome."))
rep(C[46],("in the run that the second verification round reviewed, the optimal G","in the runs that the second and third verification rounds reviewed, the optimal G"),
 ("fits hardly change, the optimal G does, and three claims get another outcome.","fits hardly change, the optimal G does, and three claims get another outcome, which is the one recorded."))
put(C[52],"""**Result: not reproduced, because the link is stronger than the paper's.** Subjects whose structural and functional connectivity agree more are fitted better, as in the paper: here, with steps of 1 ms, r = 0.82 (0.815, p = 1e-09), just under the
upper limit of the paper's interval (0.45 to 0.82), so the table above says reproduced. The outcome is decided with the step of 0.1 ms, where r is 0.845 and above the limit (`fine_step.ipynb`). With the coarser grid of G and 1 ms in `seeds.ipynb`, four of five seeds pass the limit too (0.821 to 0.836).
The finding holds in direction and strength and fails only for being stronger than the paper's interval allows. The outcome was changed after the third verification round agreed.""")
put(C[70],"""**Result: reproduced, on an assumption and as a threshold result.** J in tumor regions is higher in patients (2.40 and 2.32, controls 1.79), as in the paper. With the steps of 1 ms used here the difference is just significant (F = 3.51, p = 0.041), so the table above says not reproduced.
The outcome is decided with the step of 0.1 ms, where both patient means are higher and p is just above 0.05 (0.071 in this run and 0.065 in the run that the third verification round reviewed; the paper has 0.081; `fine_step.ipynb`). ASSUMPTIONS: the tuning rule and the tumor regions. At 1 ms the other tuning rule, one of five seeds (0.056), lower mask thresholds with the main atlas and
a range of G up to 4.45 or 6 (p = 0.07 and 0.24) also give p above 0.05. The change is from just below the threshold to just above it. It was made after the third verification round agreed.""")
s=S(C[84]); i=s.index("- The main reason is the limit on G."); 
put(C[84],"""**Result: not reproduced, on an assumption.** The outcome is decided with the step of 0.1 ms, in all 36 subjects: the coefficient of global efficiency is not significant (p = 0.14, r = -0.26 in this run; p = 0.157, r = -0.235 in the run that the third verification round reviewed; `fine_step.ipynb`). The criterion asks for a
significant coefficient even for a partial reproduction. With the steps of 1 ms used here it is there: subjects with a higher global efficiency have a lower optimal G (t = -4.39, p = 0.0001) and r is -0.64, within the margin of the paper's -0.67, so the table above says reproduced. The other checks bear on how far that can be trusted.

- The limit on G. 23 of 36 subjects have their optimum at the highest value explored, and when G may go beyond it the link is gone: r = -0.07 with G up to 4.45 and -0.08 up to 6 (`tuning_and_range.ipynb`).
- Within the range, at 1 ms, the evidence is mixed. On this grid the link survives measures that allow for the cut-off (rank correlation -0.48, p = 0.003; a regression that treats the values at the limit as cut off, p = 6e-05). On the coarser grid of the companion notebooks they give less (-0.34, p = 0.041, and p = 0.015). It leans on CON08, without whom r is -0.43.
- In favor of the link, the coefficient stays negative and significant under all five seeds at 1 ms. The size of r is not stable: under the four other seeds it is -0.42 to -0.59 and outside the margin (`seeds.ipynb`).

ASSUMPTION: J is tuned to a mean rate of 3.06 Hz. Under the other tuning rule the coefficient is not significant either (r = -0.37, p = 0.14 in this run; r = -0.24, p = 0.31 in the runs that the second and third rounds reviewed). A tuning effect at 0.1 ms cannot be excluded: CON08, whose optimal G moves from 1.7 to 2.89 between the steps, is one of the subjects whose tuning misses its target rate there.

The outcome was partially reproduced until the third verification round agreed with this change.""")
rep(C[107],("""# One outcome is recorded lower than the criterion gives under this seed, for the reasons in its section.
final["recorded"] = np.where(final.claim == "fig5-g-global-efficiency", "partially_reproduced", final.outcome)""",
"""# Three outcomes are decided with the step of 0.1 ms (fine_step.ipynb), where the criterion gives another result than here.
fine = {"fig5-g-global-efficiency": "not_reproduced", "fig3a-j-tumor-mean-trend": "reproduced", "model-fit-tracks-sc-fc": "not_reproduced"}
final["recorded"] = [fine.get(c, o) for c, o in zip(final.claim, final.outcome)]"""))
s=S(C[108])
a=s.index("The comparisons of the test scores"); b=s.index("Four outcomes depend on the seed")
s=s[:a]+"""The comparisons of the test scores and of the network metrics give the paper's results, the scores with the same F values. The simulations give a similar
fit and most of the group findings. Four results differ: the gain from individual parameters is larger here, the link between the fit and the agreement of structure and function is stronger than the paper's interval allows (it holds in direction and strength),
the link between G and global efficiency is not significant with the step of 0.1 ms, and the link between J outside the tumor and global efficiency is weaker here.

Two time steps are behind the outcomes. This notebook takes 1 ms, for speed. `fine_step.ipynb` tests 19 claims with 0.1 ms, the step of the C code the paper links, and for these 19 that step decides. Sixteen have the same outcome at both. Three do not: `fig5-g-global-efficiency` (partially reproduced before, now not reproduced), `fig3a-j-tumor-mean-trend` (now reproduced) and
`model-fit-tracks-sc-fc` (now not reproduced). The third verification round agreed with these changes. The rule to prefer 0.1 ms was written after the results at both steps were known. One change moves toward the paper and two move away from it. The three claims of Figure 2 and `tr-simulated-fc-similar` rest on 1 ms and are untested at 0.1 ms.
The paper does not state a step, and the linked C code is not the program the authors ran.

"""+s[b:]
for x,y in (("| model-fit-tracks-sc-fc | Reproduced |","| model-fit-tracks-sc-fc | Not reproduced, the link being stronger than the paper's |"),
 ("| fig3a-j-tumor-mean-trend | Not reproduced, on an assumption |","| fig3a-j-tumor-mean-trend | Reproduced, on an assumption |"),
 ("| fig5-g-global-efficiency | Partially reproduced, on an assumption |","| fig5-g-global-efficiency | Not reproduced, on an assumption |"),
 ("Four outcomes depend on the seed (`seeds.ipynb`)","Four outcomes depend on the seed at 1 ms (`seeds.ipynb`)")):
    assert x in s,x; s=s.replace(x,y)
put(C[108],s); save(n,nb)

# ---------------- seeds
n='seeds.ipynb'; nb=load(n); C=nb['cells']
rep(C[5],("0.818 to 0.835","0.818 to 0.836"))
s=S(C[6]); i=s.index("The link between G and efficiency is recorded")
put(C[6],s[:i]+"""These runs take steps of 1 ms. The outcomes of `model-fit-tracks-sc-fc`, `fig3a-j-tumor-mean-trend` and `fig5-g-global-efficiency`
are decided with steps of 0.1 ms, under one seed (`fine_step.ipynb`). There the link between G and efficiency is not significant, although it is under all five seeds here.""")
save(n,nb)

# ---------------- tuning
n='tuning_and_range.ipynb'; nb=load(n); C=nb['cells']
rep(C[5],("main notebook it gives 0.57.","main notebook it gives 0.74 (0.57 in the runs that the second and third verification rounds reviewed)."))
s=S(C[9]); i=s.index("The optimal G of the two rules hardly agree")
put(C[9],s[:i]+"""The optimal G of the two rules hardly agree (r = 0.09), the best fits do (r = 0.92). `fig3a-j-tumor-mean-trend` is reproduced under this rule and not under the other at 1 ms (p = 0.12), and `fig5-g-global-efficiency` is not reproduced (r = -0.37, p = 0.14; rank correlation -0.45, p = 0.006).
In this run `fig6-j-nontumor-no-cognition` is not reproduced either (p = 0.015 for reaction time), so three of 23 outcomes differ.

This rule repeats less well than the other. With the same code and seed, the runs that the second and third verification rounds reviewed had two outcomes that differ, not three: `fig6-j-nontumor-no-cognition` was reproduced (p = 0.112). In them `fig3a-j-tumor-mean-trend` had p = 0.092 and `fig5-g-global-efficiency` r = -0.24 (p = 0.31), with a rank correlation that is not significant (-0.30, p = 0.07). The likely reason is the one given in the main notebook, rounding that the
simulation amplifies: the algorithm stops at the first window in which all regions are within the margin, and which one that is changes with small differences. So under this rule the outcome of `fig6-j-nontumor-no-cognition` and the rank correlation of G with efficiency are not certain. The first two claims named above have the same outcome under this rule in all these runs.""")
s=S(C[10]); a=s.index("It is recorded as partially"); b=s.index("- The trend for J in tumor")
put(C[10],s[:a]+"""It is also gone with a step
  of 0.1 ms (`fine_step.ipynb`), which decides its outcome, not reproduced.
"""+s[b:])
rep(C[10],("is significant with the adopted rule within the paper's range and not","is significant at 1 ms with the adopted rule within the paper's range and not"))
save(n,nb)

# ---------------- fine
n='fine_step.ipynb'; nb=load(n); C=nb['cells']
rep(C[0],("the authors' step of 0.1 ms, in all subjects","a step of 0.1 ms, in all subjects"),
 ("The authors' C code takes steps of 0.1 ms; the other notebooks take 1 ms, for speed.","The C code the paper links takes steps of 0.1 ms; the other notebooks take 1 ms, for speed. The paper states no step, and the linked code is not the program the authors ran."))
def code(id_,tag,src): 
    return {"cell_type":"code","execution_count":None,"id":id_,"metadata":{"tags":[tag]},"outputs":[],"source":src.splitlines(keepends=True)}
def md(id_,src): return {"cell_type":"markdown","id":id_,"metadata":{},"source":src.splitlines(keepends=True)}
new=[md("f1a0c001","## The three claims that 0.1 ms decides differently\n\nEach criterion applied at both steps, with the values of every subject that enter the test, so that it can be recomputed."),
code("f1a0c002","claim:model-fit-tracks-sc-fc","""both = lambda claim: print(pd.concat([tables[k][claim] for k in runs]).to_string())
both("model-fit-tracks-sc-fc")
fine = runs["0.1 ms"]
scfc = pd.Series(np.asarray(data.scfc, float), people.index)
loo = pd.Series({s: np.corrcoef(scfc.drop(s), fine["fit"].drop(s))[0, 1] for s in people.index})
print(f"0.1 ms, r with one subject left out: {loo.min():.3f} (without {loo.idxmin()}) to {loo.max():.3f}; at or under 0.82 in {int((loo <= 0.82).sum())} of {len(loo)}")
print(pd.DataFrame({"SC-FC": scfc, "fit 0.1 ms": fine["fit"]}).round(4).T.to_string())"""),
code("f1a0c003","claim:fig3a-j-tumor-mean-trend","""both("fig3a-j-tumor-mean-trend")
print("Median J in tumor regions (whole brain in controls):")
print(pd.DataFrame({k: tvb.parameters(r["J"], people, tumor).tumor for k, r in runs.items()}).assign(group=people.group).round(4).T.to_string())"""),
code("f1a0c004","claim:fig5-g-global-efficiency","""both("fig5-g-global-efficiency")
m = data.metrics["motion relative; DWI factor b0"]
for k, r in runs.items():
    print(f"{k}: r without CON08 {np.corrcoef(r['G'].drop('CON08'), m.Eglob.drop('CON08'))[0, 1]:.3f}")
print(m.assign(**{f"G {k}": r["G"] for k, r in runs.items()}).round(4).to_string())""")]
rep(C[8],("p = 0.0006, r = -0.61). With 0.1 ms it is not (p = 0.14), and r is -0.26.","p = 0.0006, r = -0.61). With 0.1 ms it is not (p = 0.14), and r is -0.26 (0.157 and -0.235 in the run that the third verification round reviewed)."),
 ("p is 0.071 in place of 0.039, a trend","p is 0.071 in place of 0.039 (0.065 in the reviewed run), a trend"),
 ("The table of moved J values shows why. At G = 2.89 the network has a second state","The table of moved J values, for three subjects and with one common shift of all J, points to a reason. At G = 2.89 the network has a second state"),
 ("In these two subjects no common shift tried gives 3 Hz.","In these two subjects no common shift tried gives 3 Hz. In PAT10 it is reached."),
 ("A lower rate than the target is therefore partly a property","A lower rate than the target may therefore be partly a property"),
 ("CON08, which carries much of the link at 1 ms, has its optimum at 1.69 with 1 ms and at 2.89 with 0.1 ms.","CON08, which carries much of the link at 1 ms, has its optimum at 1.69 with 1 ms and at 2.89 with 0.1 ms, where its tuning misses the target (2.45 Hz), so an effect of the tuning cannot be excluded."),
 ("This run has one seed and the coarser grid of G.","This run has one seed, and G in steps of 0.12 up to 2.89, where the paper has 0.015 up to 2.995."))
put(C[9],"""## Summary

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

The step of 0.1 ms is """+RULE+"""; 1 ms was taken for speed. So where the two give different outcomes, the outcome with 0.1 ms is recorded. This rule was written after the results at both steps were known.
It was proposed after the second verification round for the three claims that differ, and the third round agreed with all three changes:

| Claim | Before | Recorded now |
|---|---|---|
| fig5-g-global-efficiency | Partially reproduced | Not reproduced |
| fig3a-j-tumor-mean-trend | Not reproduced | Reproduced |
| model-fit-tracks-sc-fc | Reproduced | Not reproduced, the link being stronger than the paper's |

One change moves toward the paper and two move away from it. The first is the best supported, as the coefficient is also not significant at 1 ms with G beyond 3 (p = 0.76 and 0.78) and under the other tuning rule (`tuning_and_range.ipynb`), though it is significant under all five seeds at 1 ms (`seeds.ipynb`). The other two are results near a threshold: p just above 0.05, and 0.845 against 0.82.
For `model-fit-tracks-sc-fc` the finding holds in direction and strength and fails only for being stronger than the paper's interval.

The run with 0.1 ms is not better in every respect: its tuning holds the target rate less well, and it has one seed and a coarser grid of G. The step decides the 19 claims tested here. The three claims of Figure 2 and `tr-simulated-fc-similar` rest on 1 ms and are untested at 0.1 ms.""")
nb['cells']=C[:8]+new+C[8:]
save(n,nb)
E
git diff --stat; python - <<'E'
import json
for n in ['reproduce_aerts_2018','seeds','tuning_and_range','fine_step']:
    p=f'entries/aerts-2018/{n}.ipynb'; r=open(p).read(); d=json.loads(r)
    print(n,[json.dumps(d,indent=1,ensure_ascii=a)+e==r for a in (0,1) for e in ('','\n')])
E
python $TMPDIR/edit.py && git diff --stat && grep -n "authors' step\|a change is proposed\|third verification\|propos" entries/aerts-2018/* | cut -c1-260
grep -n "def parameters" -A22 entries/aerts-2018/tvbtumor.py; grep -n "scfc" entries/aerts-2018/judge.py; python tools/entry.py check entries/aerts-2018 | tail -5; date -u
```

```
reproduce_aerts_2018 [False, True, False, True]
seeds [False, True, False, True]
tuning_and_range [False, True, False, True]
fine_step [False, True, False, True]
 entries/aerts-2018/fine_step.ipynb            | 91 +++++++++++++++++++++++----
 entries/aerts-2018/reproduce_aerts_2018.ipynb | 54 ++++++++--------
 entries/aerts-2018/seeds.ipynb                |  6 +-
 entries/aerts-2018/tuning_and_range.ipynb     | 16 ++---
 4 files changed, 118 insertions(+), 49 deletions(-)
grep: entries/aerts-2018/__pycache__: Is a directory
entries/aerts-2018/README.md:48:simulations take steps of 1 ms for speed. With the authors' step of 0.1 ms three outcomes differ, and the attempt record
entries/aerts-2018/README.md:49:proposes these changes for a third verification round: the link between global efficiency and G to not reproduced, the
entries/aerts-2018/README.md:62:- `fine_step.ipynb`: the claims on fit and parameters with the authors' step of 0.1 ms, in all subjects. It takes about
entries/aerts-2018/entry.yaml:23:  title: The claims on simulations with the authors' step of 0.1 ms
entries/aerts-2018/fine_step.ipynb:235:    "- `fig5-g-global-efficiency`: with 1 ms the coefficient of global efficiency is significant (p = 0.0006, r = -0.61). With 0.1 ms it is not (p = 0.14), and r is -0.26 (0.157 and -0.235 in the run that the third verifi
entries/aerts-2018/fine_step.ipynb:259:    "It was proposed after the second verification round for the three claims that differ, and the third round agreed with all three changes:\n",
entries/aerts-2018/reproduce_aerts_2018.ipynb:866:    "The same seed does not give exactly the same numbers in every run of this notebook. Within one run the computation repeats (last cell, four subjects). Between runs small differences appear, although the co
entries/aerts-2018/reproduce_aerts_2018.ipynb:950:    "The finding holds in direction and strength and fails only for being stronger than the paper's interval allows. The outcome was changed after the third
[... 34 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/chk2.py <<'E'
import sys; sys.path.insert(0,'entries/aerts-2018')
import json
nb=json.load(open('entries/aerts-2018/fine_step.ipynb'))
exec(''.join(nb['cells'][1]['source']))
seed=seed_of("model-fit-mean"); G=np.array([.5,1.5,2.0,2.5,2.89])
runs={k:tvb.run_model(con,people,seed+i,"rate",extras=False,Gs=G) for i,k in enumerate(("1 ms","0.1 ms"))}
tables=judge.compare(runs,data)
for c in nb['cells'][8:]:
    if c['cell_type']=='code': exec(''.join(c['source']))
E
cd entries/aerts-2018; time ../../executed/aerts-2018/.venv/bin/python $TMPDIR/chk2.py 2>&1 | tail -75 | cut -c1-330; rm -rf __pycache__
```

**Agent calls Bash**

```bash
cd  python - <<'E'
p='entries/aerts-2018/entry.yaml'; s=open(p).read()
a="simulations with the authors' step of 0.1 ms"; assert a in s
open(p,'w').write(s.replace(a,"simulations with a step of 0.1 ms"))
p='entries/aerts-2018/README.md'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
r("| The fit follows the agreement of structural and functional connectivity | Reproduced |","| The fit follows the agreement of structural and functional connectivity | Not reproduced, the link being stronger than the paper's |")
r("| J in tumor regions is higher in patients, as a trend | Not reproduced, on an assumption |","| J in tumor regions is higher in patients, as a trend | Reproduced, on an assumption |")
r("| Higher global efficiency goes with a lower G | Partially reproduced, on an assumption |","| Higher global efficiency goes with a lower G | Not reproduced, on an assumption |")
a=s.index("The\nsimulations take steps of 1 ms for speed."); b=s.index("The parcellations and lists of tumor regions are not")
s=s[:a].rstrip()+"""
The parcellations and lists of tumor regions are not"""+s[b+len("The parcellations and lists of tumor regions are not"):]
r("The attempt record, with the reasons","""The time step decides three outcomes. Most simulations take steps of 1 ms, for speed. `fine_step.ipynb` tests 19 claims
with 0.1 ms, the step of the C code the paper links, and for these that step decides. The paper states no step, and the
linked code is not the program the authors ran. Three outcomes differ between the steps and were changed after a third
verification round agreed: the link between global efficiency and G (from partially reproduced to not reproduced), the
trend for J in tumor regions (from not reproduced to reproduced), and the link between the fit and the agreement of
structure and function (from reproduced to not reproduced). The last holds in direction and strength, and fails only for
being stronger than the paper's interval. The last two are results near a threshold. The rule to prefer 0.1 ms was
written after the results were known; one change moves toward the paper and two move away from it. The run with 0.1 ms
has one seed and a coarser grid of G, and its tuning holds the target rate less well at high G. The three claims on
individual and average parameters and matrices (Figure 2) and the one on repetition times rest on 1 ms and are untested
at 0.1 ms. The numbers of the simulations differ a little between runs with the same seed; the record gives both sets
where it matters.

The attempt record, with the reasons""")
r("with the authors' step of 0.1 ms, in all subjects. It takes about\n  45 minutes.","with a step of 0.1 ms, in all subjects. It takes 30 to 45\n  minutes. It decides the outcomes of the three claims named above.")
open(p,'w').write(s)
E
sed -n 40,85p entries/aerts-2018/README.md; date -u
```

```
Jnon PC: 0.0846, 0.258
fig6-reaction-time-j-tumor: ['yes', 'yes']
    t: -5.25, -5.04
    p: 5.47e-05, 8.58e-05
fig6-sustained-attention-j-tumor: ['yes', 'yes']
    t: -2.23, -2.2
    p: 0.0386, 0.0413
fig6-j-nontumor-no-cognition: ['yes', 'yes']
    p_RTI: 0.203, 0.213
    p_RVP: 0.285, 0.169
no-working-memory-association: ['yes', 'yes']
    p_G: 0.961, 0.899
    p_Jtumor: 0.105, 0.128
    p_Jnon: 0.303, 0.224
             r    low   high          p         outcome
reading                                                
1 ms     0.824  0.679  0.907  6.807e-10  not_reproduced
0.1 ms   0.835  0.697  0.913  2.498e-10  not_reproduced
0.1 ms, r with one subject left out: 0.811 (without PAT14) to 0.860; at or under 0.82 in 2 of 36
            CON01  CON02  CON03  CON04  CON05  CON06  CON07  CON08  CON09  CON10  CON11  PAT01  PAT02  PAT03  PAT05  PAT06  PAT07  PAT08  PAT10  PAT11  PAT13  PAT14  PAT15  PAT16  PAT17  PAT19  PAT20  PAT22  PAT23  PAT24  PAT25  PAT26  PAT27  PAT28  PAT29  PAT31
[... 59 more lines not kept]
```

```
| The modules are stable over runs | Reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

Three things carry the most weight. The authors' simulator is not public, so the model is written here from the
equations and constants of their group's code, and how its local inhibition is tuned is an assumption. With it, two of
three subjects have their best coupling G at the upper limit of the paper's range; when G may go further, its link with
global efficiency is gone.
The parcellations and lists of tumor regions are not in the dataset, so the tumor regions of glioma patients come from an
atlas moved into each patient's scan. And most folders of tumor masks hold another patient's mask than they
name; the masks are taken by their file names, which are right.

The time step decides three outcomes. Most simulations take steps of 1 ms, for speed. `fine_step.ipynb` tests 19 claims
with 0.1 ms, the step of the C code the paper links, and for these that step decides. The paper states no step, and the
linked code is not the program the authors ran. Three outcomes differ between the steps and were changed after a third
verification round agreed: the link between global efficiency and G (from partially reproduced to not reproduced), the
trend for J in tumor regions (from not reproduced to reproduced), and the link between the fit and the agreement of
structure and function (from reproduced to not reproduced). The last holds in direction and strength, and fails only for
being stronger than the paper's interval. The last two are results near a threshold. The rule to prefer 0.1 ms was
written after the results were known; one change moves toward the paper and two move away from it. The run with 0.1 ms
[... 17 more lines not kept]
```

**Agent**

Both scripts work. Next I'm testing whether the attempt record survives a YAML load and dump unchanged, so I can edit it as data. Then I'll write the round 3 changes.

**Agent calls Bash**

```bash
python - <<'E'
import re
p='entries/aerts-2018/README.md'; s=open(p).read()
a="structure and function (from reproduced to not reproduced). The last holds in direction"; assert a in s
s=s.replace(a,a.replace("The last holds","The third holds")).replace("The last two are results near a threshold.","The second and third are results near a threshold.")
open(p,'w').write(s)
import yaml
s=open('attempts/aerts-2018-01.yaml').read(); d=yaml.safe_load(s)
for w in range(100,121):
    if yaml.safe_dump(d,sort_keys=False,width=w,allow_unicode=True)==s: print('exact',w)
E
sed -n 40,80p entries/aerts-2018/README.md | grep -n "third holds\|second and third"
```

```
exact 110
18:structure and function (from reproduced to not reproduced). The third holds in direction and strength, and fails only for
19:being stronger than the paper's interval. The second and third are results near a threshold. The rule to prefer 0.1 ms was
```

**Agent calls Bash**

```bash
cat > $TMPDIR/rec.py <<'E'
import yaml
P='attempts/aerts-2018-01.yaml'
d=yaml.safe_load(open(P).read()); O={o['claim']:o for o in d['outcomes']}
R3="the run that the third verification round reviewed"
WHY=("The step of 0.1 ms decides this outcome. It is that of the linked C code, whose constants and target rate this attempt adopts; the paper states no step, the linked code is not the program the authors ran, and 1 ms was taken for speed. "
 "The rule to prefer 0.1 ms was written after the results at both steps were known.")
LIM=("The run with 0.1 ms (fine_step.ipynb) has one seed and G in steps of 0.12 up to 2.89. Its tuning is within 0.3 Hz of the target in 77% of regions at the subjects' own optimal G, against 98% with 1 ms, and the lowest subject mean is 2.44 Hz. "
 "In two of three subjects examined, a jump to a high-rate state just above the rates reached may explain this; in the third 3 Hz is reached. An effect of the tuning on the outcome cannot be excluded.")
def dev(o,a,b):
    hit=[i for i,x in enumerate(o['deviations']) if a in x]; assert len(hit)==1,(o['claim'],a,hit)
    o['deviations'][hit[0]]=o['deviations'][hit[0]].replace(a,b)
def common(c,new):
    o=O[c]; assert o.pop('proposed')['outcome']==new; o['outcome']=new
    o['notebook']='fine_step.ipynb'; o['output']='claim:'+c
    dev(o,"the outcome differs, and a change is proposed.","the outcome differs, and it is the one recorded.")
    o['deviations'].append(WHY); o['deviations'].append(LIM)
    return o

o=common('model-fit-tracks-sc-fc','not_reproduced'); o['measured']=0.845
o['notes']=("With the step of 0.1 ms r = 0.845, above the upper limit of the paper's interval (0.45 to 0.82). The finding holds in direction and strength, and fails only for being stronger than the paper's interval; the criterion has no partial level. "
 "By the third round verifier's calculation r stays above 0.82 when any one subject is left out, except in one case (0.818). "
 "With 1 ms r is 0.815 (p = 1.4e-09) on the paper's grid of G, inside the interval, and 0.797 in the runs that the second and third verification rounds reviewed. On the coarser grid it is 0.818, 0.835, 0.825, 0.821 and 0.829 under the five seeds, in order, so four pass the limit there too. "
 "Against the outcome, r is inside the interval at 1 ms with the other tuning rule (0.724; 0.733 in the reviewed run) and with G up to 4.45 (0.726) or 6 (0.712). "
 "The numbers of the simulations differ a little between runs with the same seed and code, likely from rounding on another processor, which was not traced; within one run they repeat.")

o=common('fig3a-j-tumor-mean-trend','reproduced')
o['notes']=("With the step of 0.1 ms both patient means are above that of the controls and p = 0.071 (0.0654 in "+R3+"), which the criterion calls reproduced; the paper has 0.081. It is a threshold result: the change is from just below 0.05 to just above it. "
 "With 1 ms the means are 1.785 (controls), 2.402 (meningioma) and 2.323 (glioma), F = 3.51, p = 0.041, not reproduced. Under the five seeds at 1 ms, in order, p is 0.0385, 0.0428, 0.0461, 0.0402 and 0.0561, the last reproduced. "
 "At 1 ms the other tuning rule gives p = 0.121 (0.0918 in the reviewed run), a wider range of G 0.069 (up to 4.45) and 0.244 (up to 6), and mask thresholds of 0.25 and 0.1 with the main atlas 0.059 to 0.086, all reproduced. The question for the authors is how J_i was tuned (O1).")

o=common('fig5-g-global-efficiency','not_reproduced'); o['measured']=-0.26
i=[k for k,x in enumerate(o['deviations']) if x.startswith("The outcome is recorded one step below")]; assert len(i)==1
o['deviations'][i[0]]=("The range of G up to 6, the rank correlation and the regression for cut-off values are checks of this attempt, not methods of the paper. Before the third verification round the outcome was partially reproduced, one step below what the criterion gives at 1 ms under the claim's seed, mainly because the link is gone when G may exceed the paper's limit.")
o['notes']=("With the step of 0.1 ms the coefficient of global efficiency is not significant (p = 0.14) and r = -0.26 (p = 0.157 and r = -0.235 in "+R3+"), and a partial reproduction needs the coefficient to hold. Measures that a limit on G affects less agree: a rank correlation gives -0.25 (p = 0.14; -0.219, p = 0.199 in the reviewed run) and a regression that treats values at the limit as cut off p = 0.22 (0.237). "
 "The coefficient is also not significant at 1 ms with G up to 4.45 or 6 (p = 0.76 and 0.78, r = -0.07 and -0.08), or under the other tuning rule (p = 0.14, r = -0.37; 0.309 and -0.244 in the reviewed run). A rank correlation under that rule is significant in this run (-0.45, p = 0.006) and not in the reviewed one (-0.303, p = 0.072). "
 "Against the outcome, with 1 ms within the paper's range of G the coefficient is significant: t = -4.39, p = 0.00011 and r = -0.635 (-0.629 in the reviewed run) on the paper's grid, and under the five seeds with the coarser grid, in order, r = -0.605, -0.448, -0.543, -0.417 and -0.593 with p 0.0006, 0.010, 0.002, 0.016 and 0.0003. There the link also survives a rank correlation (-0.48, p = 0.003) and the regression for cut-off values (p = 6e-05), which give -0.34 (p = 0.041) and p = 0.015 on the coarser grid. "
 "23 of 36 subjects have their optimum at the highest G at 1 ms (24 in the reviewed run). Much of the change between the steps comes from CON08, whose optimal G goes from 1.69 to 2.89 and whose tuning misses the target there (2.45 Hz). The question for the authors is how J_i was tuned (O1).")

o=O['model-fit-mean']; a="23 of 36 subjects have their optimal G at the highest value explored (2.995)"; assert a in o['notes']
o['notes']=o['notes'].replace(a,a+" (24 in the runs that the second and third verification rounds reviewed)")
o=O['fig6-j-nontumor-no-cognition']; a="in the run of the second verification round"; b="in the runs that the second and third verification rounds reviewed"
assert a in o['notes']; o['notes']=o['notes'].replace(a,b); dev(o,a,b)

rnd=dict(date='2026-12-31',kind='agent',by=d['verifications'][-1]['by'],
 reviewed=("Round 3. The three proposed changes of outcome and the analysis behind them, in the executed notebooks, the helper modules, the claims file and the attempt record, with the paper's full text. The verifier did not re-run any notebook or download the dataset. Its report is transcripts/aerts-2018/verifier-3-report.md. It agreed with all three changes, and they are applied. Points not tied to one claim were answered as follows. "
 "The rule to prefer 0.1 ms was written after the results were known, and the record, the README and the notebooks now say so. They no longer call 0.1 ms the authors' step, but the step of the linked C code. The limits of the run with 0.1 ms (one seed, a coarser grid of G, a tuning that holds its target less well) are stated with each of the three outcomes, and the explanation of the missed target rate is worded as a possible one, seen in two of three subjects. "
 "Basis of the outcomes. The step of 0.1 ms decides the 19 claims tested with it (fine_step.ipynb). Sixteen of them have the same outcome at both steps, and their records keep the numbers and cells of the main notebook. The three claims of Figure 2 and tr-simulated-fc-similar rest on 1 ms and are untested at 0.1 ms. "
 "The numbers that the report found different from the outputs come from another run with the same code and seed. The simulations give slightly different numbers from run to run, and the record now gives both sets for these claims. No outcome of the three differs between the runs. The text on the other tuning rule in tuning_and_range.ipynb now gives both runs as well. fine_step.ipynb now has a cell for each of the three claims, with the values of every subject that enter the test, so that the p values can be recomputed."),
 results=[
 dict(claim='fig5-g-global-efficiency',agrees=True,outcome='not_reproduced',
  reason='At 0.1 ms the coefficient has p = 0.157 and r = -0.235 (fine 6). "Partially reproduced" needs the coefficient to hold, and it does not. This is the best supported of the three. Against the change, the coefficient is significant under all five seeds at 1 ms (seeds 4). A tuning effect cannot be excluded, so `assumed` should stay.',
  response="Outcome changed to not_reproduced. The outcome now points to fine_step.ipynb. The notes give the evidence on both sides, the part of CON08, and the numbers of both runs. The statement that a rank correlation is significant under the other tuning rule is now limited to the run where it is. It stays marked as resting on an assumption."),
 dict(claim='fig3a-j-tumor-mean-trend',agrees=True,outcome='reproduced',
  reason='Yes, as a threshold result. At 0.1 ms p = 0.0654, and both patient means are above the controls (fine 6). The criterion calls that reproduced. The change is from just below 0.05 to just above it. `assumed` and `seed_sensitive` should stay.',
  response="Outcome changed to reproduced, and called a threshold result in the notes and the notebooks. The outcome now points to fine_step.ipynb. Both marks stay, and the numbers of both runs are given."),
 dict(claim='model-fit-tracks-sc-fc',agrees=True,outcome='not_reproduced',
  reason="At 0.1 ms r = 0.845, above the limit of 0.82 (fine 6). The criterion has no partial level. The association itself holds and is stronger than the paper's. The notes and the README should say that the finding holds in direction and strength, and fails only for being stronger than the paper's interval.",
  response="Outcome changed to not_reproduced. The notes, the README and the notebooks say that the finding holds in direction and strength and fails only for being stronger than the paper's interval. The outcome now points to fine_step.ipynb. The results that speak against the change, under the other tuning rule and with a wider G, are given in the notes.")])
d['verifications'].append(rnd)
open(P,'w').write(yaml.safe_dump(d,sort_keys=False,width=110,allow_unicode=True))
E
python $TMPDIR/rec.py && git diff --stat && grep -n "propos\|—\|rather\|authors' step" attempts/aerts-2018-01.yaml; python - <<'E'
import yaml,collections
d=yaml.safe_load(open('attempts/aerts-2018-01.yaml'));print(collections.Counter(o['outcome'] for o in d['outcomes']))
E
python tools/entry.py check entries/aerts-2018; date -u
```

```
attempts/aerts-2018-01.yaml                   | 201 ++++++++++++++++----------
 entries/aerts-2018/README.md                  |  30 ++--
 entries/aerts-2018/entry.yaml                 |   2 +-
 entries/aerts-2018/fine_step.ipynb            |  91 ++++++++++--
 entries/aerts-2018/reproduce_aerts_2018.ipynb |  54 +++----
 entries/aerts-2018/seeds.ipynb                |   6 +-
 entries/aerts-2018/tuning_and_range.ipynb     |  16 +-
 7 files changed, 265 insertions(+), 135 deletions(-)
1094:    response: No change to the outcome. With the step of 0.1 ms r is 0.845, and a change to not reproduced is proposed
1133:    response: No change to the outcome. A full run with the authors' step of 0.1 ms was added (p = 0.071), and a
1134:      change to reproduced is proposed for a third round.
1205:      -0.26), and a change to not reproduced is proposed for a third round.
1260:  reviewed: Round 3. The three proposed changes of outcome and the analysis behind them, in the executed notebooks,
1265:    say so. They no longer call 0.1 ms the authors' step, but the step of the linked C code. The limits of the run
Counter({'reproduced': 27, 'not_reproduced': 4})
0 error(s)
Thu Dec 31 21:02:04 UTC 2026
```

**Agent calls Bash**

```bash
cp -r executed/aerts-2018 $TMPDIR/prev 2>/dev/null; python tools/entry.py all entries/aerts-2018 2>&1 | tail -30; date -u; git status --short | grep -v '^??'
```

```
Installed kernelspec registry-aerts-2018 in executed/aerts-2018/.venv/share/jupyter/kernels/registry-aerts-2018
0 error(s)
pass  reproduce_aerts_2018.ipynb  (1234 s)
pass  seeds.ipynb  (1405 s)
pass  tuning_and_range.ipynb  (1401 s)
pass  fine_step.ipynb  (2631 s)
Thu Dec 31 22:53:34 UTC 2026
 M attempts/aerts-2018-01.yaml
 M entries/aerts-2018/README.md
 M entries/aerts-2018/entry.yaml
 M entries/aerts-2018/fine_step.ipynb
 M entries/aerts-2018/reproduce_aerts_2018.ipynb
 M entries/aerts-2018/seeds.ipynb
 M entries/aerts-2018/tuning_and_range.ipynb
```

**Agent**

All four notebooks pass. Now I'm comparing the new outputs with the text.

**Agent calls Bash**

```bash
python $TMPDIR/show.py executed/aerts-2018/fine_step.ipynb 3,4,6,7,9,10,11 | grep -v "^PAT\|^CON" | cut -c1-420
```

```
=== 3 code 72b21378 ['fine-step']
seed = seed_of("model-fit-mean")
runs = {}
for name, nsub in (("1 ms", 1), ("0.1 ms", 10)):
    t0 = time.time()
    runs[name] = tvb.run_model(con, people, seed, "rate", step=8, nsub=nsub, extras=False)
    print(f"{name}: {(time.time() - t0) / 60:.1f} min", flush=True)
rates = {k: np.array([r["best"][s]["rates"] for s in people.index]) for k, r in runs.items()}
print(pd.DataFrame({"G": tvb.GS[::8], **{f"{what}, {k}": v for k, R in rates.items() for what, v in (("mean rate", R.mean((0, 2))), ("lowest", R.min((0, 2))), ("highest", R.max((0, 2))), ("share within 0.3 Hz", (abs(R - 3.0631) < 0.3).mean((0, 2))))}})[::2].round(3).to_string(index=False))
for k, r in runs.items():
    at = np.array([r["best"][s]["rates"][r["best"][s]["k"]] for s in people.index])
    print(f"{k}, at the subjects' own optimal G: mean rate {at.mean():.2f} Hz, subject means {at.mean(1).min():.2f} to {at.mean(1).max():.2f}, share of regions within 0.3 Hz {(abs(at - 3.0631) < 0.3).mean():.2f}")
--- out
1 ms: 3.9 min

--- out
0.1 ms: 38.4 min

--- out
   G  mean rate, 1 ms  lowest, 1 ms  highest, 1 ms  share within 0.3 Hz, 1 ms  mean rate, 0.1 ms  lowest, 0.1 ms  highest, 0.1 ms  share within 0.3 Hz, 0.1 ms
[... 183 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/df.py <<'E'
import json,sys,difflib,os
T=os.environ['TMPDIR']
for n in ['seeds','tuning_and_range','reproduce_aerts_2018']:
    def outs(p):
        r=[]
        for c in json.load(open(p))['cells']:
            t=''.join(''.join(o.get('text') or o.get('data',{}).get('text/plain') or '') for o in c.get('outputs',[]))
            if t: r+= [f"[{(c['metadata'].get('tags') or ['-'])[0]}] "+l for l in t.splitlines()]
        return r
    print('#####',n)
    for l in difflib.unified_diff(outs(f'{T}/prev/{n}.ipynb'),outs(f'executed/aerts-2018/{n}.ipynb'),lineterm='',n=0):
        if l.startswith('+') : print(l[:330])
E
python $TMPDIR/df.py > $TMPDIR/df.txt; wc $TMPDIR/df.txt; head -c 28000 $TMPDIR/df.txt
```

```
405  4686 46745 /tmp/claude-1001/df.txt
##### seeds
+++ 
+[sanity] 36 subjects: {'MEN': 14, 'CON': 11, 'GLI': 11}; tumor regions in all 141; motion 0.051 to 0.821 mm; 66 s
+[-] seed +0: 4.6 min; mean fit 0.258, mean G 2.82; region rates 2.32 to 3.20 Hz, 99.4% within 0.3 Hz of 3.06
+[-] seed +1000: 4.4 min; mean fit 0.257, mean G 2.70; region rates 2.26 to 3.25 Hz, 98.7% within 0.3 Hz of 3.06
+[-] seed +2000: 4.4 min; mean fit 0.288, mean G 2.69; region rates 2.10 to 3.32 Hz, 99.6% within 0.3 Hz of 3.06
+[-] seed +3000: 4.4 min; mean fit 0.277, mean G 2.65; region rates 2.14 to 3.39 Hz, 98.6% within 0.3 Hz of 3.06
+[-] seed +4000: 4.4 min; mean fit 0.256, mean G 2.72; region rates 2.11 to 3.22 Hz, 98.7% within 0.3 Hz of 3.06
+[-] seed +1000 against the first seed, change on average and in size: G -0.120 and 0.120; fit -0.001 and 0.013
+[seeds]     mean: 0.258, 0.257, 0.288, 0.277, 0.256
+[seeds]     r: 0.818, 0.835, 0.825, 0.821, 0.829
+[seeds]     p_anova: 0.454, 0.422, 0.577, 0.386, 0.407
+[seeds]     p: 0.871, 0.885, 0.696, 0.676, 0.592
+[seeds]     p: 6.3e-26, 3.99e-27, 2.15e-22, 1.32e-19, 9.48e-26
+[seeds]     D_minus_C: 0.0142, 0.0151, 0.00591, 0.00633, 0.0127
+[seeds]     p_DC: 0.758, 0.698, 0.982, 0.972, 0.815
+[seeds]     p_levene: 0.000656, 0.00076, 0.000582, 0.000551, 0.00046
+[seeds]     p_anova: 0.0385, 0.0428, 0.0461, 0.0402, 0.0561
+[seeds]     p_anova: 0.287, 0.329, 0.321, 0.316, 0.615
[... 273 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +27800 $TMPDIR/df.txt; python $TMPDIR/show.py executed/aerts-2018/reproduce_aerts_2018.ipynb 107 | tail -45; date -u
```

```
e; DWI factor b0; size voxels       -1.558  21  0.134  0.101 -0.225  not_reproduced
+[claim:fig5-j-nontumor-global-efficiency] rate; motion relative; DWI factor b0; size area         -0.981  21  0.338  0.037 -0.258  not_reproduced
+[claim:fig5-j-nontumor-global-efficiency] rate; motion relative; DWI factor b2800; size voxels    -1.548  21  0.137  0.100 -0.223  not_reproduced
+[claim:fig5-j-nontumor-global-efficiency] rate; motion relative; DWI factor b2800; size area      -1.040  21  0.310  0.042 -0.276  not_reproduced
+[claim:fig5-j-nontumor-global-efficiency] rate; motion relative; DWI factor left out; size voxels -1.598  21  0.125  0.106 -0.232  not_reproduced
+[claim:fig5-j-nontumor-global-efficiency] rate; motion relative; DWI factor left out; size area   -1.017  21  0.321  0.040 -0.267  not_reproduced
+[claim:fig5-j-nontumor-global-efficiency] rate; motion absolute; DWI factor b0; size voxels       -1.601  21  0.124  0.106 -0.235  not_reproduced
+[claim:fig5-j-nontumor-global-efficiency] rate; motion absolute; DWI factor b0; size area         -0.812  21  0.426  0.026 -0.198  not_reproduced
+[claim:fig5-j-nontumor-global-efficiency] rate; motion absolute; DWI factor b2800; size voxels    -1.518  21  0.144  0.096 -0.220  not_reproduced
+[claim:fig5-j-nontumor-global-efficiency] rate; motion absolute; DWI factor b2800; size area      -0.881  21  0.388  0.031 -0.227  not_reproduced
+[claim:fig5-j-nontumor-global-efficiency] rate; motion absolute; DWI factor left out; size voxels -1.628  21  0.118  0.110 -0.241  not_reproduced
+[claim:fig5-j-nontumor-global-efficiency] rate; motion absolute; DWI factor left out; size area   -0.834  21  0.413  0.028 -0.206  not_reproduced
+[claim:j-tumor-not-related-to-efficiency] rate; motion relative; DWI factor b0; size voxels        0.020  21  0.984  reproduced
+[claim:j-tumor-not-related-to-efficiency] rate; motion relative; DWI factor b0; size area         -0.013  21  0.990  reproduced
+[claim:j-tumor-not-related-to-efficiency
[... 146 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json
for n,ids in (('reproduce_aerts_2018',[44,46,52,68,70,78,84,86,88,90,94,96,98,100,103]),('seeds',[5,6]),('fine_step',[12,13]),('tuning_and_range',[5,9,10])):
    c=json.load(open(f'entries/aerts-2018/{n}.ipynb'))['cells']
    for i in ids:
        if c[i]['cell_type']=='markdown' and (n!='reproduce_aerts_2018' or i in (46,68,78,103)): print('==',n,i); print(''.join(c[i]['source'])[:2600])
E
python $TMPDIR/show.py executed/aerts-2018/reproduce_aerts_2018.ipynb 43,44 | grep -A60 -- "--- out" | grep -v "^PAT\|^CON" | head -50
```

```
== reproduce_aerts_2018 46
The tuning holds the target: 99% of region rates are within 0.3 Hz of 3.06, falling to 90% at the highest G. Interpolating J costs nothing: the share is the same at the values of G where J is tuned (99.1%) and where it is interpolated (99.3%), also above G = 2.5 (95.1 and 95.6%). For most subjects the
fit is still rising where the range of G ends: 23 of 36 have their optimum at the highest value itself, 2.995, and 32 of 36 in the top tenth of the range. The J values outside the tumor run from 1.54 to 2.02, almost all above the axis of
the authors' plot, which ends at 1.55. So the simulator here does not work at the same point as the authors', and the optimal G is cut off by the limit of the range in two of three subjects.
What this does to the claims is tested in two places: under `fig5-g-global-efficiency` below, by measures that a cut-off affects less, and in `tuning_and_range.ipynb`, with G explored up to 6.

The step: with 1 ms the fit is 0.180 on average in the first cell, with 0.1 ms 0.172. The rates are 0.2 to 0.5 Hz higher and the simulated connectivity is stronger, by most in PAT29 at G = 1.5 (0.097 against 0.054). That comparison has untuned J and ends at G = 1.5, below most
optima. `fine_step.ipynb` repeats it in all subjects with J tuned at each step and G up to 2.89: the fits hardly change, the optimal G does, and three claims get another outcome, which is the one recorded.

The same seed does not give exactly the same numbers in every run of this notebook. Within one run the computation repeats (last cell, four subjects). Between runs small differences appear, although the code of the simulation was the same: in the runs that the second and third verification rounds reviewed, the optimal G was 2.995 in PAT16 (here 2.89) and 1.69 in CON08 (here 1.66), the count at the highest value
was 24 (here 23), and the correlation of `model-fit-tracks-sc-fc` was 0.797 (here 0.815). The first round had seen 0.816 and 23. The likely reason 
[... 145 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/fix.py <<'E'
import json,yaml
def fix(n,prs):
    p=f'entries/aerts-2018/{n}.ipynb'; nb=json.load(open(p))
    for i,a,b in prs:
        s=''.join(nb['cells'][i]['source']); assert s.count(a)==1,(n,i,a); nb['cells'][i]['source']=s.replace(a,b).splitlines(keepends=True)
    open(p,'w').write(json.dumps(nb,indent=1,ensure_ascii=False)+'\n')
fix('reproduce_aerts_2018',[(52,'0.821 to 0.836','0.821 to 0.835'),(68,'SD 0.81 in meningioma','SD 0.80 in meningioma'),(78,'KW = 9.99','KW = 9.96')])
fix('seeds',[(5,'0.818 to 0.836','0.818 to 0.835')])
fix('fine_step',[(12,'as cut off (p = 0.22) agree.','as cut off (p = 0.22) agree. Without CON08 r is -0.36 with 1 ms and -0.39 with 0.1 ms, so most of the change comes from that subject.'),
 (12,"so the criterion fails because the link is stronger than the paper's.","so the criterion fails because the link is stronger than the paper's. With one subject left out r stays above 0.82 in 35 of 36 cases (0.818 without PAT14).")])
P='attempts/aerts-2018-01.yaml'; d=yaml.safe_load(open(P)); O={o['claim']:o for o in d['outcomes']}
def r(o,a,b): assert o['notes'].count(a)==1,a; o['notes']=o['notes'].replace(a,b)
r(O['model-fit-tracks-sc-fc'],"By the third round verifier's calculation r stays above 0.82 when any one subject is left out, except in one case (0.818).","It stays above 0.82 when any one subject is left out, except PAT14 (0.818).")
o=O['fig5-g-global-efficiency']; o['measured']=-0.264
r(o,"(2.45 Hz).","(2.45 Hz); without CON08 r is -0.36 with 1 ms and -0.39 with 0.1 ms.")
open(P,'w').write(yaml.safe_dump(d,sort_keys=False,width=110,allow_unicode=True))
E
python $TMPDIR/fix.py && rm -rf $TMPDIR/run1 && mkdir $TMPDIR/run1 && cp executed/aerts-2018/*.ipynb executed/aerts-2018/result.json executed/aerts-2018/.clean-run.json $TMPDIR/run1/ && python tools/entry.py check entries/aerts-2018 && date -u
```

**Agent calls Bash**

```bash
python tools/entry.py all entries/aerts-2018 2>&1 | tail -20; date -u
```

```
0 error(s)
Thu Dec 31 22:54:25 UTC 2026
```

```
Installed kernelspec registry-aerts-2018 in executed/aerts-2018/.venv/share/jupyter/kernels/registry-aerts-2018
0 error(s)
pass  reproduce_aerts_2018.ipynb  (1239 s)
pass  seeds.ipynb  (1389 s)
pass  tuning_and_range.ipynb  (1386 s)
pass  fine_step.ipynb  (2653 s)
Fri Jan  1 00:45:45 UTC 2027
```

**Agent**

The second run passes too. Last checks: whether its numbers equal the previous run's, and the state of the repository.

**Agent calls Bash**

```bash
python - <<'E'
import json,os,re,yaml,collections
T=os.environ['TMPDIR']
for n in ['reproduce_aerts_2018','seeds','tuning_and_range','fine_step']:
    f=lambda p:[l for c in json.load(open(p))['cells'] for o in c.get('outputs',[]) for l in ''.join(o.get('text') or o.get('data',{}).get('text/plain') or '').splitlines()]
    a,b=f(f'{T}/run1/{n}.ipynb'),f(f'executed/aerts-2018/{n}.ipynb')
    d=[(x,y) for x,y in zip(a,b) if x!=y]; print(n,len(a),len(b),len(d)); [print('  ',y[:150]) for x,y in d[:12]]
    src=lambda p:[''.join(c['source']) for c in json.load(open(p))['cells']]
    print('  source same as entry:',src(f'entries/aerts-2018/{n}.ipynb')==src(f'executed/aerts-2018/{n}.ipynb'))
d=yaml.safe_load(open('attempts/aerts-2018-01.yaml'))
print(collections.Counter(o['outcome'] for o in d['outcomes']),[o['claim'] for o in d['outcomes'] if o.get('proposed')],len(d['verifications']),[(r['claim'],r['agrees'],r['outcome']) for r in d['verifications'][-1]['results']])
E
python tools/entry.py check entries/aerts-2018; git status --short | grep -v '^??'; git diff | grep '^+' | grep -n "—\|rather" ; date -u
```

```
reproduce_aerts_2018 963 963 2
   37 s; volumes per scan [180]; diffusion shells ['[0, 700, 1200, 2800]'], volumes [102]
   total 20.5 min
  source same as entry: True
seeds 71 71 3
   36 subjects: {'MEN': 14, 'CON': 11, 'GLI': 11}; tumor regions in all 141; motion 0.051 to 0.821 mm; 64 s
   seed +0: 4.5 min; mean fit 0.258, mean G 2.82; region rates 2.32 to 3.20 Hz, 99.4% within 0.3 Hz of 3.06
   seed +2000: 4.3 min; mean fit 0.288, mean G 2.69; region rates 2.10 to 3.32 Hz, 99.6% within 0.3 Hz of 3.06
  source same as entry: True
tuning_and_range 287 287 4
   36 subjects: {'MEN': 14, 'CON': 11, 'GLI': 11}; tumor regions in all 141; motion 0.051 to 0.821 mm; 66 s
   51 values of G from 0.01 to 6.01: 11.1 min
   10.8 min
   total 23.1 min
  source same as entry: True
fine_step 192 192 2
   0.1 ms: 38.8 min
   total 44.2 min
  source same as entry: True
Counter({'reproduced': 27, 'not_reproduced': 4}) [] 3 [('fig5-g-global-efficiency', True, 'not_reproduced'), ('fig3a-j-tumor-mean-trend', True, 'reproduced'), ('model-fit-tracks-sc-fc', True, 'not_reproduced')]
[... 9 more lines not kept]
```

**Agent**

The verifier agreed with all three proposed changes, so I applied all three and no proposals are left standing. The record now has 27 claims reproduced and 4 not reproduced.

| Claim | Before | Now | Result at the 0.1 ms step |
|---|---|---|---|
| `fig5-g-global-efficiency` | partially reproduced | not reproduced | p = 0.142, r = -0.264 |
| `fig3a-j-tumor-mean-trend` | not reproduced | reproduced, just past the threshold | p = 0.071 (paper 0.081) |
| `model-fit-tracks-sc-fc` | reproduced | not reproduced | r = 0.845, above the limit of 0.82 |

The last one fails only because the link is stronger than the paper's interval allows. Its direction and strength hold.

**Answers to the verifier's corrections**
- **Numbers that did not match:** these are differences between runs of the same code and seed. My runs gave the record's values again, so the record now quotes both sets for these claims. The likely cause is rounding on different processors, which I did not trace. None of the three outcomes differs between the runs.
- **Where the outcomes come from:** the three claims now point to their own cells in `fine_step.ipynb`. Those cells also print each subject's values, so the p values can be recomputed.
- **The choice of 0.1 ms:** the record, README and notebooks now say this rule was written after the results were known. They call it the step of the linked C code, not the authors' step.
- **What rests on which step:** 0.1 ms decides the 19 claims tested with it. The three Figure 2 claims and `tr-simulated-fc-similar` still rest on 1 ms and are untested at 0.1 ms.
- **Limits of the 0.1 ms run:** it has one seed, a coarser grid of G and weaker tuning at high G. This is now stated with each of the three outcomes.
- **Second tuning rule:** the text in `tuning_and_range.ipynb` now gives both runs, including the one where `fig6-j-nontumor-no-cognition` is reproduced.

I also corrected two small misprints in the main notebook (an SD and a test statistic).

**Checks:** all four notebooks passed a complete clean run of the final files, and the entry check gives 0 errors. Two full runs today gave the same results. Round 3 is recorded under `verifications`, and nothing was committed or pushed.

## End of run

34 turns, 240 minutes, $5.24 at API prices, result: success.
