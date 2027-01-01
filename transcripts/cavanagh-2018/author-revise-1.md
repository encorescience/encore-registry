# cavanagh-2018 · author-revise-1 · run 52992651285

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/cavanagh-2018/verifier-1-report.md; ls -R entries/cavanagh-2018 transcripts/cavanagh-2018 questions paper | head -80; wc docs/protocol.md
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/85f365f4-e613-4b0b-b1c9-47c6c28ce252/tool-results/b0qrqninf.txt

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
Thu Dec 31 16:00:34 UTC 2026
**Verifier report, round 1: doi:10.1016/j.clinph.2017.11.023, ds003490 v1.1.0**

I read the notebook, both helper modules, the claims file and the paper. I ran the helpers on synthetic data and queried the archive's file list and README. Outcomes are for the main reading (VEOG rule, `participants.tsv` labels) unless stated.

## A. Outcomes

| Claim | My outcome | Reason |
|---|---|---|
| table1-groups-matched | reproduced | No measure differs (smallest p = 0.20) and there are 16 men per group. Mean ages are 69.68 and 69.32 (cell 24). |
| target-counts-accurate | partially_reproduced | ON is 100% and OFF 91.7%. CTL is 95.8% because of one entry of 75, and one control has no count (cell 26). |
| updrs-no-medication-change | reproduced | t(24) = -1.02, p = 0.32; means 23.36 and 24.80, as printed in the paper. |
| years-dx-levodopa-dose | reproduced | Pearson r = 0.596, p = 0.0017. |
| fig1-standard-enhanced-in-pd | partially_reproduced | ON-CTL has a cluster at 262-1500 ms. OFF-CTL has none (largest mass 32, threshold 242), under every reading and seed. |
| fig1-novel-enhanced-on | reproduced | ON has clusters at 130-296 and 1050-1500 ms. OFF has none, but its difference has the same sign (1.34). |
| fig1-topography-frontal-midline | partially_reproduced | The difference is positive at both sites in 6 of 6 contrasts. No OFF contrast is significant at Fz or FCz (best p = 0.058). |
| p3a-trend-larger-in-pd | reproduced | ON t = 1.62, OFF t = 1.00; both positive and not significant. |
| p3a-highpass-1hz-reverses-trend | partially_reproduced | Both t values fall (0.37 and 0.65) but stay positive, so there is no reversal. |
| no-on-off-eeg-differences | reproduced | None of the five contrasts has a significant cluster under any reading or seed. |
| fig2a-controls-habituate | not_reproduced | No significant cluster. The 400-700 ms change is +0.80, p = 0.18, opposite to the described decline. |
[... 168 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 45,
 "limit": 400
}
```

```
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
60	
61	Read the code the paper links to before writing criteria. Say what it holds,
62	and record the repository and commit read. Where the Methods leave a choice
63	open and the code settles it, follow the code and say so. Where they disagree,
64	follow the Methods for the main result and name the code's choice as a
[... 380 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 445
}
```

```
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
460	   by subject, session and condition, and the ranges and units of every
461	   variable used. State each check of the metadata against the data.
462	3. **One section per tested claim.** Quote the claim. The cells that show the
463	   result carry the tag `claim:<id>`.
464	   - Print the numbers the conclusion rests on; a figure alone is not enough.
[... 356 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/cavanagh-2018/entry.yaml entries/cavanagh-2018/README.md; ls attempts* claims* registry* data* 2>/dev/null | grep -i -E "cavan|:" ; git ls-files | grep -i cavanagh; ls
```

```
schema_version: 1
name: cavanagh-2018
type: reproduction
title: EEG habituation to novel sounds in Parkinson's disease (Cavanagh et al. 2018)
description: Tests the findings of Cavanagh, Kumar, Mueller, Richardson and Mueen (2018) on OpenNeuro
  ds003490, the EEG of 25 people with Parkinson's disease, ON and OFF medication, and 25 controls in
  an auditory oddball task. It covers the group tables, the ERPs to standard, target and novel sounds,
  their change over the task, phase consistency, a temporal component analysis, and the
  classification of patients against controls.
license: Apache-2.0
python: "3.13"
notebooks:
- path: reproduce_cavanagh_2018.ipynb
  title: Reproducing Cavanagh et al. (2018) from OpenNeuro ds003490
  runtime_minutes: 28
helpers:
- oddball.py
- oddball_stats.py
related:
- id: openneuro:ds003490/1.1.0
[... 180 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/cavanagh-2018-01.yaml"
}
```

```
1	schema_version: 3
2	id: cavanagh-2018-01
3	datasets:
4	- archive: openneuro
5	  id: ds003490
6	  version: 1.1.0
7	  doi: 10.18112/openneuro.ds003490.v1.1.0
8	  relation: primary
9	paper: doi:10.1016/j.clinph.2017.11.023
10	date: 2026-12-31
11	entry: cavanagh-2018
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 883 more lines not kept]
```

**Agent calls Bash**

```bash
find executed | head -30; ls questions | grep cavan; cat entries/cavanagh-2018/oddball.py
```

**Agent calls Bash**

```bash
cat entries/cavanagh-2018/oddball_stats.py
```

```
"""Tests, component analysis and classification for the entry on Cavanagh et al. (2018).

Methods and their sources (letters and O-numbers as in claims/cavanagh-2018.yaml):

- `cluster_test`: Run_Thresh_1D and Run_Thresh_2D (E). Paired tests shuffle all rows without
  keeping the pairs, as the code does (`scheme="code"`); flipping signs within pairs is the
  variant (`scheme="pairs"`).
- `laplacian`: laplacian_perrinX.m with order 10, m = 4 and smoothing 1e-6 (Step7).
- `temporal_pca`: Methods, EEG Recording and Preprocessing, paragraph 2, and Step7. Promax as MATLAB's
  rotatefactors: varimax on row-normalised loadings, fourth-power target, oblique Procrustes. The
  sign of a rotated factor is arbitrary; each is turned so that its largest loading is positive,
  the convention of MATLAB's pca.
- `spectrum`, `leave_pair_out`, `reduce_features`: Step4, CLASSIFY, Step8, CLASSIFY_DECREMENT (G).
  The SVM is the standard dual with box constraint 1, solved by sequential minimal optimisation to
  a gradient gap of 1e-3, the default of fitcsvm.
"""

from __future__ import annotations

import os
[... 293 more lines not kept]
```

```
executed
executed/cavanagh-2018
executed/cavanagh-2018/.clean-run.json
executed/cavanagh-2018/.venv
executed/cavanagh-2018/.venv/.gitignore
executed/cavanagh-2018/.venv/pyvenv.cfg
executed/cavanagh-2018/.venv/CACHEDIR.TAG
executed/cavanagh-2018/.venv/lib64
executed/cavanagh-2018/.venv/lib
executed/cavanagh-2018/.venv/lib/python3.13
executed/cavanagh-2018/.venv/lib/python3.13/site-packages
executed/cavanagh-2018/.venv/lib/python3.13/site-packages/mistune
executed/cavanagh-2018/.venv/lib/python3.13/site-packages/mistune/helpers.py
executed/cavanagh-2018/.venv/lib/python3.13/site-packages/mistune/renderers
executed/cavanagh-2018/.venv/lib/python3.13/site-packages/mistune/renderers/__init__.py
executed/cavanagh-2018/.venv/lib/python3.13/site-packages/mistune/renderers/_list.py
executed/cavanagh-2018/.venv/lib/python3.13/site-packages/mistune/renderers/__pycache__
executed/cavanagh-2018/.venv/lib/python3.13/site-packages/mistune/renderers/__pycache__/__init__.cpython-313.pyc
executed/cavanagh-2018/.venv/lib/python3.13/site-packages/mistune/renderers/__pycache__/html.cpython-313.pyc
executed/cavanagh-2018/.venv/lib/python3.13/site-packages/mistune/renderers/html.py
[... 483 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,400p claims/cavanagh-2018.yaml | head -c 48000
```

```
# Claims for Cavanagh et al. (2018), Clinical Neurophysiology, doi:10.1016/j.clinph.2017.11.023,
# "Diminished EEG habituation to novel events effectively classifies Parkinson's patients".
# Data in OPENNEURO:ds003490.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-31,
# protocol as stated in docs/protocol.md. The dataset's files were not opened; its title and
# README text on the archive were read.
#
# Text read: the accepted author manuscript in PubMed Central (PMC5999543, JATS flattened), main text
# with Methods, Table 1 and figure legends. The text cites no supplement. No PDF or figure image was at
# hand, so values shown only inside the figures (the accuracies other than 82%, the correlations of
# Figures 5C and 6C, the extent of the significance bars) are not given here. The permutation results
# are printed without p values, so the claims that rest on them have no `statistics`.
#
# Code read: the paper says "All data and code for this experiment are available on the PRED+CT
# website: www.predictsite.com". Tool t001 there ("PD Oddball Classification", http://bit.ly/2qs4KTF, a
# shared folder without version or commit, files dated 2017-05-12 and 2017-08-11). Read:
# Step1_PreProcess_ODDBALL.m (epochs), APPLE_PDDys.m (artifacts), Step2_Get_Random_Effects_ERPs.m (ERPs,
# tertiles, wavelets), Step3_Plot_TF_n_ERPs.m (tests, topographies, correlations), Run_Thresh_1D.m and
# Run_Thresh_2D.m (permutation tests), Step4_Prep_For_Classification.m, Step5_Classify.m, CLASSIFY.m,
# Step6_Plot_Classify_Outputs.m, Step7_PCA_and_Laplace_During_Revisions.m,
[... 380 more lines not kept]
```

**Agent**

The report's numbers differ from the record's in many places (for example rho 0.40 against 0.39). I'll check which run each came from.

**Agent calls Bash**

```bash
date -u; nproc; lscpu | grep -E "Model name|Flags" | cut -c1-200; ls -la executed/cavanagh-2018 executed/cavanagh-2018/handover; cat executed/cavanagh-2018/.clean-run.json | head -c 1500; tail -c 5000 transcripts/cavanagh-2018/author-report.md
python3 - <<'E'
import json,glob
nb=json.load(open('entries/cavanagh-2018/reproduce_cavanagh_2018.ipynb'))
import os
os.makedirs(os.environ['TMPDIR'],exist_ok=True)
def dump(nb,p):
    with open(p,'w') as f:
        for i,c in enumerate(nb['cells']):
            f.write(f"\n#### [{i}] {c['cell_type']} {c['metadata'].get('tags','')} id={c.get('id')}\n"+''.join(c['source'])+'\n')
            for o in c.get('outputs',[]):
                t=''.join(o.get('text',[])) or ''.join(o.get('data',{}).get('text/plain',[]))
                if t: f.write('--- OUT\n'+t+'\n')
dump(nb,os.environ['TMPDIR']+'/src.txt')
for p in glob.glob('executed/cavanagh-2018/*.ipynb'):
    dump(json.load(open(p)),os.environ['TMPDIR']+'/exec.txt'); print(p)
E
wc $TMPDIR/*.txt
```

```
Thu Dec 31 16:00:50 UTC 2026
4
Model name:                              AMD EPYC 7763 64-Core Processor
Flags:                                   fpu vme de pse tsc msr pae mce cx8 apic sep mtrr pge mca cmov pat pse36 clflush mmx fxsr sse sse2 ht syscall nx mmxext fxsr_opt pdpe1gb rdtscp lm constant_tsc 
ls: cannot access 'executed/cavanagh-2018/handover': No such file or directory
executed/cavanagh-2018:
total 988
drwxr-xr-x 3 runner runner   4096 Dec 31 15:14 .
drwxr-xr-x 3 runner runner   4096 Dec 31 16:00 ..
-rw-r--r-- 1 runner runner    321 Dec 31 15:14 .clean-run.json
drwxr-xr-x 5 runner runner   4096 Dec 31 14:40 .venv
-rw-r--r-- 1 runner runner 988619 Dec 31 15:14 reproduce_cavanagh_2018.ipynb
-rw-r--r-- 1 runner runner    175 Dec 31 15:14 result.json
{
 "entry": "cavanagh-2018",
 "hash": "0fc113165aac0f51f3fda064375904a4504645242b57bcbd1b7b7fc395de6370",
 "finished": 1798730079,
 "results": [
  {
   "notebook": "reproduce_cavanagh_2018.ipynb",
[... 84 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 400,900p claims/cavanagh-2018.yaml
```

```
source: Results, Habituation to Novel Events, paragraph 1; Figure 2C
  quote: This specific measure of habituation (400 to 700 ms) correlated with years since diagnosis, but
    only in the OFF group (rho=.50, p=.01; without outlier rho=.43, p=.04)
  statistics:
  - about: OFF, all patients
    test: Spearman correlation
    statistic: rho = .50
    p: 0.01
    n: 25 PD
  - about: OFF, without the outlier
    test: Spearman correlation
    statistic: rho = .43
    p: 0.04
    n: 24 PD
  expected:
  - quantity: Spearman rho, OFF change with years since diagnosis
    value: 0.50
    tolerance: 0.05
  - quantity: Spearman rho without the outlier
    value: 0.43
[... 346 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,1100p $TMPDIR/exec.txt | cut -c1-1500 | head -c 100000 > $TMPDIR/p1.txt; wc $TMPDIR/p1.txt; head -c 48000 $TMPDIR/exec.txt
```

```
<persisted-output>
Output too large (46.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/85f365f4-e613-4b0b-b1c9-47c6c28ce252/tool-results/bbw3f440c.txt

Preview (first 2KB):
 1100 12205 98457 /tmp/claude-1001/p1.txt

#### [0] markdown  id=c000
# Reproducing Cavanagh et al. (2018) from OpenNeuro ds003490

Paper. Cavanagh JF, Kumar P, Mueller AA, Richardson SP, Mueen A (2018). Diminished EEG habituation to novel events effectively classifies Parkinson's patients. *Clinical Neurophysiology*, [doi:10.1016/j.clinph.2017.11.023](https://doi.org/10.1016/j.clinph.2017.11.023).

Dataset. [OpenNeuro ds003490](https://openneuro.org/datasets/ds003490/versions/1.1.0), snapshot 1.1.0, [doi:10.18112/openneuro.ds003490.v1.1.0](https://doi.org/10.18112/openneuro.ds003490.v1.1.0). The paper predates the archive and cites no version, so the published snapshot given for this attempt is pinned. Files are read at the addresses this snapshot gives, into memory.

Claims file. `claims/cavanagh-2018.yaml`, written from the accepted author manuscript in PubMed Central (PMC5999543) and from the scripts the paper links, before anyone analysed these data. It names shared methods by the letters A to G and open details as O1 to O9, and this notebook uses the same names. Every claim can be tested on this dataset, and none is blocked.

Data. 25 people with Parkinson's disease (PD), each recorded ON and OFF medication, and 25 controls (CTL), 75 recordings of an auditory oddball task with standard, target and novel sounds.

| Claim | Finding | Where in the paper | Status |
|---|---|---|---|
| `table1-groups-matched` | Groups matched in sex, age, education, MMSE, NAART and BDI | Table 1; Methods, Experimental Design, paragraph 2 | tested |
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 96000 $TMPDIR/exec.txt | tail -c 48000
```

```
<persisted-output>
Output too large (46.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/85f365f4-e613-4b0b-b1c9-47c6c28ce252/tool-results/b4a4q67l8.txt

Preview (first 2KB):
s, 5th to 95th percentile 120 to 165; lag to the grand mean, median 0 ms, |lag| > 40 ms in 7 of 75
target: grand-mean N1 at 140 ms (-2.07); per recording median 136 ms, 5th to 95th percentile 98 to 163; lag to the grand mean, median 2 ms, |lag| > 40 ms in 16 of 75
novel: grand-mean N1 at 128 ms (-0.83); per recording median 130 ms, 5th to 95th percentile 50 to 200; lag to the grand mean, median 0 ms, |lag| > 40 ms in 20 of 75

--- OUT
<Figure size 1500x360 with 3 Axes>

#### [10] markdown  id=c010
What was checked, with the numbers printed above.

- Counts. There are 75 recordings, 25 per group and state, and no two hold the same data. Complete recordings keep 127 to 139 standards, 28 to 30 targets and 27 to 30 novel sounds after artifact rejection. One recording, `sub-009_ses-01`, holds far fewer (next section).
- Artifacts. The table gives the bad channels, the rejected epochs and the components removed under each blink rule. The two rules remove the same components in 53 of 75 recordings. The line on Fp1 and Fp2 gives their correlation with the VEOG before and after each rule. Its median falls from 0.92 to 0.08 under both. It stays above 0.5 in 5 recordings under the VEOG rule and in 8 under the template rule, so some blinks remain in those. The raw VEOG drifts, and the median of its highest correlation with a component is only 0.26, so the rule often takes the largest of low correlations. Every ICA reached its tolerance.
- Units. The files give no unit. The stored numbers have large offsets, and the size of the ERPs is consistent with microvolts. No claim depends on the unit.
- Clock. With tones taken 450 ms after their trigger and novel sounds at it, the first negative peak falls at 138, 140 and 128 ms for standards, targets and no
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 144000 $TMPDIR/exec.txt | tail -c 48000
```

```
<persisted-output>
Output too large (46.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/85f365f4-e613-4b0b-b1c9-47c6c28ce252/tool-results/br5ld3gfn.txt

Preview (first 2KB):
shold 124, p = 0.594; significant none
    change Fz, Laplacian (n = 24): largest mass 0, threshold 337, p = 1.000; significant none
  [reproduced] seed + 3000
    standard FCz (n = 25): largest mass 0, threshold 165, p = 1.000; significant none
    novel FCz (n = 25): largest mass 21, threshold 230, p = 0.420; significant none
    target POz (n = 25): largest mass 0, threshold 237, p = 1.000; significant none
    change Fz (n = 24): largest mass 17, threshold 128, p = 0.599; significant none
    change Fz, Laplacian (n = 24): largest mass 0, threshold 337, p = 1.000; significant none
  [reproduced] seed + 4000
    standard FCz (n = 25): largest mass 0, threshold 168, p = 1.000; significant none
    novel FCz (n = 25): largest mass 21, threshold 208, p = 0.420; significant none
    target POz (n = 25): largest mass 0, threshold 181, p = 1.000; significant none
    change Fz (n = 24): largest mass 17, threshold 121, p = 0.592; significant none
    change Fz, Laplacian (n = 24): largest mass 0, threshold 355, p = 1.000; significant none
--> no-on-off-eeg-differences: reproduced; readings that differ: none

[... 17 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/exec.txt",
 "offset": 40,
 "limit": 720
}
```

```
40	| `fig5b-max-accuracy` | Highest accuracy 82%, OFF, novel sounds | Results, Pattern Classification, paragraph 1; Figure 5B | tested |
41	| `fig5a-novelty-best-condition` | Novel sounds classify best, alike ON and OFF | Results, Pattern Classification, paragraph 1; Figure 5A and 5B | tested |
42	| `fig5c-confidence-years-dx-on-only` | Classifier confidence follows years since diagnosis, ON only | Results, Pattern Classification, paragraph 1; Figure 5C | tested |
43	| `fig6b-tertiles-lower-difference-lowest` | Thirds classify less well, their difference worst | Results, Pattern Classification, paragraph 2; Figure 6A and 6B | tested |
44	| `fig6b-accuracy-increases-over-tertiles` | Accuracy rises from the first to the last third | Figure 6 legend, B | tested |
45	| `fig6c-off-correlation-grows` | OFF, confidence and years: correlation grows over thirds | Results, Pattern Classification, paragraph 2; Figure 6C and its legend | tested |
46	| `fig6c-on-correlation-falls` | ON, the same correlation falls over thirds | Results, Pattern Classification, paragraph 2; Figure 6C | tested |
47	| `fig7-about-thirty-features` | About 30 of 3000 features are enough | Results, Pattern Classification, paragraph 3; Figure 7 legend | tested |
48	| `fig7-delta-most-discriminating` | Delta band holds the most discriminating features | Results, Pattern Classification, paragraph 3; Figure 7 | tested |
49	| `fig7-midline-features` | Midline areas heavily represented | Results, Pattern Classification, paragraph 3; Figure 7, topographic plots | tested |
50	
51	The methods are in `oddball.py` (loading, preprocessing, ERPs, phase consistency) and `oddball_stats.py` (cluster tests, Laplacian, component analysis, classification). Their docstrings say where each choice comes from. The paper's own scripts are in the dataset's `code/` folder and are cited by name (Step1 to Step8). The identifiers of all files read are printed below.
52	
53	#### [1] code [] id=c001
54	import oddball as o           
[... 705 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/exec.txt",
 "offset": 760,
 "limit": 700
}
```

```
760	[partially_reproduced] cut recording left out
761	    ON-CTL: significant 278-1500 ms +; all p<=.05 runs 278-1500 ms +, 130-200 ms +, 0-42 ms +, 80-102 ms +; largest mass 1838 (threshold 250, p = 0.002); 400-700 ms difference 1.47, t = 3.03
762	    OFF-CTL: significant none; all p<=.05 runs 300-328 ms +, 400-428 ms +, 134-156 ms +, 914-934 ms +, 704-720 ms +, 584-600 ms +, 530-530 ms +; largest mass 32 (threshold 239, p = 0.195); 400-700 ms difference 1.14, t = 1.94
763	main reading under the four further seeds:
764	  [partially_reproduced] seed + 1000
765	    ON-CTL: significant 262-1500 ms +; all p<=.05 runs 262-1500 ms +, 126-208 ms +, 0-42 ms +, 78-110 ms +; largest mass 1923 (threshold 233, p = 0.002); 400-700 ms difference 1.51, t = 3.17
766	    OFF-CTL: significant none; all p<=.05 runs 300-328 ms +, 400-428 ms +, 134-156 ms +, 914-934 ms +, 704-720 ms +, 584-600 ms +, 530-530 ms +; largest mass 32 (threshold 195, p = 0.187); 400-700 ms difference 1.14, t = 1.94
767	  [partially_reproduced] seed + 2000
768	    ON-CTL: significant 262-1500 ms +; all p<=.05 runs 262-1500 ms +, 126-208 ms +, 0-42 ms +, 78-110 ms +; largest mass 1923 (threshold 229, p = 0.001); 400-700 ms difference 1.51, t = 3.17
769	    OFF-CTL: significant none; all p<=.05 runs 300-328 ms +, 400-428 ms +, 134-156 ms +, 914-934 ms +, 704-720 ms +, 584-600 ms +, 530-530 ms +; largest mass 32 (threshold 255, p = 0.196); 400-700 ms difference 1.14, t = 1.94
770	  [partially_reproduced] seed + 3000
771	    ON-CTL: significant 262-1500 ms +; all p<=.05 runs 262-1500 ms +, 126-208 ms +, 0-42 ms +, 78-110 ms +; largest mass 1923 (threshold 236, p = 0.001); 400-700 ms difference 1.51, t = 3.17
772	    OFF-CTL: significant none; all p<=.05 runs 300-328 ms +, 400-428 ms +, 134-156 ms +, 914-934 ms +, 704-720 ms +, 584-600 ms +, 530-530 ms +; largest mass 32 (threshold 274, p = 0.194); 400-700 ms difference 1.14, t = 1.94
773	  [partially_reproduced] seed + 4000
774	    ON-CTL: significant 262-1500 ms
[... 685 more lines not kept]
```

**Agent**

The executed copy gives different numbers from the conclusions, and two outcomes flip, so results depend on the machine. I'll read the rest, then trace the cause.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/exec.txt",
 "offset": 1460,
 "limit": 760
}
```

```
File content (30113 tokens) exceeds maximum allowed tokens (25000). That count is for the range asked for. With this offset, set limit to 553 or less, or search for specific content. To read it anyway, up to what still fits in your context, call Read again with allow_large: true — only if you genuinely need all of it or the user asked for the whole file.
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/exec.txt",
 "offset": 2220
}
```

```
File content (283.3KB) exceeds maximum allowed size (256KB). Use offset and limit parameters to read specific portions of the file, or search for specific content instead of reading the whole file. To read it anyway, up to what still fits in your context, call Read again with allow_large: true — only if you genuinely need all of it or the user asked for the whole file.
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/exec.txt",
 "offset": 1460,
 "limit": 480
}
```

```
1460	
1461	#### [76] markdown  id=c076
1462	### No change over trials for standards and targets
1463	
1464	> No statistical contrasts for habituation to standard or target conditions were significantly different than chance or different between groups, as expected
1465	>
1466	> (Results, Habituation to Novel Events, paragraph 1)
1467	
1468	Claim `habituation-novel-only`: The change over trials for standards and for targets is not significant in any group and does not differ between groups.
1469	
1470	Test: Last minus first third of standards and of targets, each group against zero and PD against controls, at Fz (a) and at the sites of Figure 1 (b).
1471	
1472	#### [77] code ['claim:habituation-novel-only'] id=c077
1473	def other_conditions(sites):
1474	    def fn(r, rng, scheme="code"):
1475	        txt, hit = [], []
1476	        for c in ("standard", "target"):
1477	            d = {g_: change(g_, c, r)[:, sites[c]] for g_ in ("ON", "OFF", "CTL")}
1478	            for lab, a, b, kind in [(g_, d[g_], None, "within") for g_ in d] + [(f"{g_}-CTL", d[g_], d["CTL"], "between") for g_ in ("ON", "OFF")]:
1479	                q = test(a, b, kind, rng, scheme=scheme)
[... 460 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/exec.txt",
 "offset": 1940,
 "limit": 480
}
```

```
1940	
1941	Test: The same test, controls against ON.
1942	
1943	#### [95] code ['claim:fig3d-ctl-on-itpc-uncorrected'] id=c095
1944	def f3d(r, rng, **kw):
1945	    a_, b_, txt = versus("ON")(r, rng, **kw)
1946	    return ("P" if a_ else "R" if b_ else "N"), txt
1947	judge("fig3d-ctl-on-itpc-uncorrected", f3d)
1948	for lab, kw in (("code's width", dict(width="code")), ("code's paired test", dict(kind="within")), ("code's width and paired test", dict(width="code", kind="within"))):
1949	    print(f"variant, {lab} ->", *f3d(MAIN, SEED("fig3d-ctl-on-itpc-uncorrected"), **kw))
1950	--- OUT
1951	[reproduced] main: VEOG rule
1952	    (first minus last) CTL minus ON: threshold 3626; largest clusters: 1.9-2.2 Hz, 448-614 ms, +, mass 402, p = 0.912; 2.6-2.8 Hz, 108-326 ms, +, mass 396, p = 0.916; 4.6-5.3 Hz, 616-782 ms, +, mass 334, p = 0.954; in 2-4 Hz t from -1.84 to 2.52, p<=.05 with CTL higher at 315 of 6759 points
1953	[reproduced] O1(b): template rule
1954	    (first minus last) CTL minus ON: threshold 3597; largest clusters: 11.0-15.1 Hz, 726-832 ms, +, mass 334, p = 0.951; 8.6-11.9 Hz, 288-366 ms, -, mass 311, p = 0.961; 4.6-5.3 Hz, 616-762 ms, +, mass 271, p = 0.975; in 2-4 Hz t from -1.82 to 2.42, p<=.05 with CTL higher at 211 of 6759 points
1955	[reproduced] medication as in the paper's code
1956	    (first minus last) CTL minus ON: threshold 3561; largest clusters: 2.6-3.9 Hz, 104-378 ms, +, mass 1009, p = 0.471; 1.9-2.2 Hz, 446-606 ms, +, mass 405, p = 0.914; 7.4-16.4 Hz, 1078-1184 ms, +, mass 378, p = 0.926; in 2-4 Hz t from -1.74 to 2.86, p<=.05 with CTL higher at 615 of 6759 points
1957	[reproduced] cut recording kept for change
1958	    (first minus last) CTL minus ON: threshold 3710; largest clusters: 1.9-3.6 Hz, 52-682 ms, +, mass 1847, p = 0.197; 7.4-16.4 Hz, 1084-1192 ms, +, mass 490, p = 0.846; 8.0-11.9 Hz, 280-372 ms, -, mass 352, p = 0.942; in 2-4 Hz t from -1.63 to 2.74, p<=.05 with CTL higher at 735 of 6759 points
1959	main reading under the four fur
[... 460 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/exec.txt",
 "offset": 2420,
 "limit": 480
}
```

```
2420	    Spearman (a): not_reproduced
2421	    Spearman (b): reproduced
2422	        Spearman: ON standard 0.56 (p = 0.004), ON target 0.03 (p = 0.888), ON novel 0.34 (p = 0.096), OFF standard 0.39 (p = 0.053), OFF target 0.21 (p = 0.318), OFF novel 0.21 (p = 0.325)
2423	        without the patient with most years: ON standard 0.51 (0.011), ON target 0.17 (0.438), ON novel 0.26 (0.218), OFF standard 0.31 (0.139), OFF target 0.17 (0.421), OFF novel 0.10 (0.642)
2424	        signed score, positive = PD: ON standard 0.25 (0.223), ON target 0.06 (0.784), ON novel 0.04 (0.853), OFF standard 0.34 (0.099), OFF target 0.15 (0.475), OFF novel 0.25 (0.229)
2425	    Pearson (a): partially_reproduced
2426	    Pearson (b): partially_reproduced
2427	        Pearson: ON standard 0.40 (p = 0.047), ON target 0.02 (p = 0.913), ON novel 0.55 (p = 0.004), OFF standard 0.47 (p = 0.019), OFF target 0.16 (p = 0.434), OFF novel 0.62 (p = 0.001)
2428	        without the patient with most years: ON standard 0.36 (0.080), ON target 0.19 (0.371), ON novel 0.31 (0.139), OFF standard 0.19 (0.362), OFF target 0.18 (0.407), OFF novel 0.04 (0.837)
2429	        signed score, positive = PD: ON standard 0.26 (0.206), ON target 0.03 (0.888), ON novel 0.31 (0.132), OFF standard 0.43 (0.031), OFF target -0.01 (0.967), OFF novel 0.60 (0.001)
2430	[reproduced] O1(b): template rule
2431	    Spearman (a): reproduced
2432	    Spearman (b): reproduced
2433	        Spearman: ON standard 0.45 (p = 0.024), ON target 0.36 (p = 0.080), ON novel 0.46 (p = 0.019), OFF standard 0.32 (p = 0.122), OFF target 0.34 (p = 0.093), OFF novel 0.24 (p = 0.244)
2434	        without the patient with most years: ON standard 0.54 (0.006), ON target 0.34 (0.105), ON novel 0.61 (0.002), OFF standard 0.32 (0.122), OFF target 0.30 (0.158), OFF novel 0.34 (0.108)
2435	        signed score, positive = PD: ON standard 0.02 (0.931), ON target -0.08 (0.704), ON novel 0.04 (0.836), OFF standard 0.09 (0.674), OFF target 0.21 (0.310), OFF nove
[... 464 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/exec.txt",
 "offset": 2900,
 "limit": 340
}
```

```
2900	
2901	
2902	#### [134] markdown  id=c134
2903	**Result: reproduced.** The median over all 200 repeats is 30.0 features, 1.0% of 3000, as in the paper. The contrasts differ, with medians of 16 and 29 OFF (all novel trials, last third) and 50 and 36.5 ON, so reading (a) fails and (b) holds. The five seeds give 24 to 31.5, one of them (24.0) outside the tolerance of 25 to 35. Taking the 5% as percentage points gives 26.5. Of the variants, the template rule with squared amplitude (24.0), the code's trial order (20.0) and the code's medication labels (23.0) fall below it. That about 1% of the features is enough holds in all of them (0.7 to 1.1%). The outcome rests on an assumption, as readings give different outcomes. It depends on the seed: the five seeds do not all give it.
2904	
2905	#### [135] markdown  id=c135
2906	### Delta band holds the most discriminating features
2907	
2908	> As predicted, the delta band was the most discriminating frequency band
2909	>
2910	> (Results, Pattern Classification, paragraph 3; Figure 7)
2911	
2912	Claim `fig7-delta-most-discriminating`: The delta band holds the most discriminating features.
2913	
2914	Test: Share of repeats in which a feature is kept, averaged over electrodes and the coefficients of each band.
2915	
2916	#### [136] code ['claim:fig7-delta-most-discriminating'] id=c136
2917	BANDS = {"delta": slice(0, 4), "theta": slice(4, 8), "alpha": slice(8, 12), "beta": slice(12, 30), "gamma": slice(30, 50)}
2918	TRUE = {"delta": (0, 4), "theta": (4, 8), "alpha": (8, 12), "beta": (12, 30), "gamma": (30, 50.01)}
2919	def delta(m, true=False):
[... 320 more lines not kept]
```

**Agent**

Next I'll fetch the paper's scripts from the dataset. The verifier asked for the cited lines, and I want to check my blink rule against them.

**Agent calls Bash**

```bash
date -u; export PATH=$PATH; ls executed/cavanagh-2018/.venv/bin | head -30; mkdir -p $TMPDIR/code $TMPDIR/dev; cat > $TMPDIR/dev/get.py <<'E'
import sys; sys.path.insert(0,'entries/cavanagh-2018')
import oddball as o, os
fl=o.snapshot_files()
for k in fl:
    if k.startswith('code/') or k in('README','CHANGES'):
        print(k, fl[k]['size'])
        if k.endswith(('.m','.txt','README','CHANGES','.xlsx')):
            open(os.path.join(sys.argv[1],os.path.basename(k)),'wb').write(o.fetch(fl[k]['url']))
E
executed/cavanagh-2018/.venv/bin/python $TMPDIR/dev/get.py $TMPDIR/code; cat $TMPDIR/code/APPLE_PDDys.m $TMPDIR/code/Step1_PreProcess_ODDBALL.m
```

**Agent calls Bash**

```bash
grep -n -i -E "before any result|fixed before|veog" transcripts/cavanagh-2018/author.md | cut -c1-300 | head -60; wc transcripts/cavanagh-2018/author.md
```

```
Thu Dec 31 16:01:28 UTC 2026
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
[... 370 more lines not kept]
```

```
173:# 500 Hz, 0.1 to 100 Hz, CPz reference, VEOG, and an accelerometer.
372:                % Data are 68 chans: 1=63 is EEG, 64 is VEOG, 66-68 is XYZ accelerometer.  Ref'd to CPz - - will want to retrieve that during re-referencing
841:500 Hz: 63 scalp sites, VEOG and three accelerometer axes). A recording is read into memory from
858:- Blink components (O1): `veog` and `template` are the two rules in APPLE_PDDys. The components the
900:BLINK = ["veog", "template"]                   # the two readings of O1
1042:def blink_components(w, a, x, veog, xyz):
1043:    """The two rules of APPLE_PDDys: correlation with the VEOG, or with a frontopolar template."""
1045:    r = np.abs(np.corrcoef(np.vstack([s, veog]))[-1, :-1])
1046:    by_veog = np.abs(stats.zscore(r, ddof=1)) > 3
1047:    if not by_veog.any():
1048:        by_veog[np.argmax(r)] = True
1056:    return {"veog": np.flatnonzero(by_veog), "template": np.flatnonzero(by_tpl)}, r
1148:    veog = raw[idx, names.index("VEOG")].astype(np.float64)
1169:    veog = veog.reshape(n_e, n_t)[~rej].ravel()
1176:    comps, r = blink_components(w, a, x, veog, pos["xyz"])
1182:               n_removed={k: len(c) for k, c in comps.items()}, top_veog_r=float(r.max()),
1183:               same_components=set(comps["veog"]) == set(comps["template"]),
1227:        out["debug"] = dict(x=x, w=w, a=a, comps=comps, veog=veog)
1252:  y=(r['P']['veog']@r['erp'][c,'all',.1])[i];print(c,np.round(y[::25],1))
1427:sub-001_ses-01 stride 1 it 78 g 9.3e-05 34.4 s {'veog': 2, 'template': 1} top r [0.07  0.088 0.109]
[... 41 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; sed -n 1,130p Step2_Get_Random_Effects_ERPs.m | cut -c1-260; grep -n -i -E "TERT|T1-|T3|corr\(|SITES|Yrs|Dx" Step3_Plot_TF_n_ERPs.m | cut -c1-220 | head -120
```

```
%%
clear all; clc
addpath('Y:\EEG_Data\PDDys\EEG\ODDBALL\');
addpath(genpath('Y:\Programs\eeglab12_0_2_1b'));
savedir='Y:\EEG_Data\PDDys\EEG\ODDBALL\Processed Data\';
datalocation='Y:\EEG_Data\PDDys\EEG\ODDBALL\Processed Data\';   % Data are here
cd(datalocation);

PDsx=[804 805 806 807 808 809 810 811 813 814 815 816 817 818 819 820 821 822 823 824 825 826 827 828 829];
CTLsx=[890 891 892 893 895 896 897 898 899 900 901 902 903 904 905 906 907 909 910 911 912 913 914 8060 8070];

ENDER='_FCz.mat';                  
chani=36; % FCz

for subj=[PDsx,CTLsx]
    for session=1:2
        if (subj>850 && session==1) || subj<850  % If not ctl, do session 2
            if  1 % ~(exist([num2str(subj),'_',num2str(session),'_PDDys_ODDBALL_ALLTFs.mat'])==2);
                disp(['Oddball ERPs --- Subno: ',num2str(subj),'      Session: ',num2str(session)]); disp(' ');
                
[... 143 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; sed -n 1,220p Step7_PCA_and_Laplace_During_Revisions.m | cut -c1-220; cd - >/dev/null; executed/cavanagh-2018/.venv/bin/python - <<'E'
import pandas as pd,os
pd.set_option('display.width',250,'display.max_columns',40,'display.max_rows',200)
for f in('PDDys_4BIDS.xlsx','IMPORT_ME.xlsx'):
    for k,v in pd.read_excel(os.environ['TMPDIR']+'/code/'+f,sheet_name=None).items(): print(f,k,v.shape);print(v.to_string()[:9000])
import openpyxl
for f in('PDDys_4BIDS.xlsx','IMPORT_ME.xlsx'):
    wb=openpyxl.load_workbook(os.environ['TMPDIR']+'/code/'+f)
    for ws in wb:
        for r in ws.iter_rows():
            for c in r:
                if c.comment: print(f,ws.title,c.coordinate,c.comment.text)
E
```

```
%%
clear all; clc
startup
datalocation='Y:\EEG_Data\PDDys\EEG\ODDBALL\';   % Data are here
cd(datalocation);
savedir=[datalocation,'Processed Data\'];

load('BV_Chanlocs_60.mat');
load('ONOFF_4Oddball.mat');
ONOFF=ONOFF_4Oddball;
BigN=size(ONOFF,1)./2;

% Subject list - each with their matched control - and PD demographics
[data,hdr]=xlsread([datalocation,'IMPORT_ME']);

% ###################
ENDER='_FCz.mat';
% ###################

row=1;
[... 266 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; mkdir -p $TMPDIR/raw; cat > $TMPDIR/dev/det.py <<'E'
import sys,os,time,pickle
sys.path.insert(0,'entries/cavanagh-2018')
tag,tol=sys.argv[1],float(sys.argv[2]); D=os.environ['TMPDIR']+'/raw/'
import oddball as o, numpy as np
of=o.fetch
def fetch(u,tries=5):
    import hashlib
    p=D+hashlib.md5(u.encode()).hexdigest()
    if not os.path.exists(p):
        b=of(u); open(p,'wb').write(b); return b
    return open(p,'rb').read()
o.fetch=fetch
oi=o._ica
o._ica=lambda x: oi(x,tol=tol,max_iter=1500)
if not os.path.exists(D+'files.pkl'): pickle.dump(o.snapshot_files(),open(D+'files.pkl','wb'))
f=pickle.load(open(D+'files.pkl','rb')); pos=o.channel_positions(f)
FZ=pos['names'].index('Fz'); out={}
for k in sys.argv[3:]:
    st=[x[:-8] for x in f if x.endswith('_eeg.set') and k in x][0]
    t=time.time(); r=o.process(f,st,pos)
    out[k]={(b,p):(r['P'][b]@r['erp']['novel',p,.1])[FZ] for b in o.BLINK for p in('all',0,2)}
    print(tag,k,r['n_iter'],round(r['top_veog_r'],3),r['n_removed'],round(time.time()-t),flush=True)
pickle.dump(out,open(D+f'det_{tag}.pkl','wb'))
E
PY=executed/cavanagh-2018/.venv/bin/python
R="sub-002_ses-02 sub-007_ses-01 sub-011_ses-02 sub-026_ses-02 sub-030_ses-01 sub-018_ses-01"
$PY $TMPDIR/dev/det.py host4 1e-4 $R
(OPENBLAS_CORETYPE=Prescott NUMBA_CPU_NAME=generic $PY $TMPDIR/dev/det.py pres4 1e-4 $R &
OPENBLAS_CORETYPE=Haswell NUMBA_CPU_NAME=haswell $PY $TMPDIR/dev/det.py hasw6 1e-6 $R &
OPENBLAS_CORETYPE=Prescott NUMBA_CPU_NAME=generic $PY $TMPDIR/dev/det.py pres6 1e-6 $R & wait)
$PY - <<'E'
import pickle,os,numpy as np
D=os.environ['TMPDIR']+'/raw/'; g=lambda t:pickle.load(open(D+f'det_{t}.pkl','rb'))
for a,b in(('host4','pres4'),('hasw6','pres6'),('host4','hasw6')):
    A,B=g(a),g(b)
    for k in A: print(a,b,k,{str(q):round(float(np.abs(A[k][q]-B[k][q]).max()),4) for q in A[k]})
E
date -u
```

```
Thu Dec 31 16:02:10 UTC 2026
host4 sub-002_ses-02 (107, 6.225781772217776e-05) 0.027 {'veog': 1, 'template': 1} 41
host4 sub-007_ses-01 (106, 8.194034657593718e-05) 0.023 {'veog': 1, 'template': 1} 48
host4 sub-011_ses-02 (75, 5.646260579417195e-05) 0.036 {'veog': 1, 'template': 1} 30
host4 sub-026_ses-02 (188, 3.634979587574904e-05) 0.099 {'veog': 1, 'template': 1} 60
host4 sub-030_ses-01 (56, 7.467747738498787e-05) 0.194 {'veog': 1, 'template': 1} 32
host4 sub-018_ses-01 (70, 8.089846279957236e-05) 0.07 {'veog': 1, 'template': 1} 33
hasw6 sub-002_ses-02 (128, 5.96969522925761e-07) 0.027 {'veog': 1, 'template': 1} 46
hasw6 sub-007_ses-01 (134, 5.284167350606715e-07) 0.023 {'veog': 1, 'template': 1} 54
pres4 sub-002_ses-02 (105, 8.284820719839381e-05) 0.027 {'veog': 1, 'template': 1} 108
pres6 sub-002_ses-02 (126, 5.65962358090033e-07) 0.027 {'veog': 1, 'template': 1} 120
hasw6 sub-011_ses-02 (96, 5.760192871573366e-07) 0.036 {'veog': 1, 'template': 1} 33
pres4 sub-007_ses-01 (102, 5.749057201631658e-05) 0.023 {'veog': 1, 'template': 1} 93
hasw6 sub-026_ses-02 (205, 6.490028341403182e-07) 0.099 {'veog': 1, 'template': 1} 80
pres4 sub-011_ses-02 (72, 7.681719462082626e-05) 0.036 {'veog': 1, 'template': 1} 41
pres6 sub-007_ses-01 (131, 4.454267785725108e-07) 0.023 {'veog': 1, 'template': 1} 138
hasw6 sub-030_ses-01 (74, 7.74182771334786e-07) 0.194 {'veog': 1, 'template': 1} 51
pres6 sub-011_ses-02 (96, 6.402333576627228e-07) 0.036 {'veog': 1, 'template': 1} 54
hasw6 sub-018_ses-01 (91, 7.834953347218843e-07) 0.07 {'veog': 1, 'template': 1} 55
pres4 sub-026_ses-02 (164, 7.675602298762296e-05) 0.099 {'veog': 1, 'template': 1} 105
[... 24 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/prof.py <<'E'
import sys,os,time,pickle,hashlib
os.environ.setdefault('OPENBLAS_CORETYPE','Haswell'); os.environ.setdefault('NUMBA_CPU_NAME','haswell')
sys.path.insert(0,'entries/cavanagh-2018'); D=os.environ['TMPDIR']+'/raw/'
import oddball as o, numpy as np
of=o.fetch
def fetch(u,tries=5):
    p=D+hashlib.md5(u.encode()).hexdigest()
    return open(p,'rb').read() if os.path.exists(p) else of(u)
o.fetch=fetch
T={}
def wrap(n):
    f=getattr(o,n)
    def g(*a,**k):
        t=time.time(); r=f(*a,**k); T[n]=T.get(n,0)+time.time()-t; return r
    setattr(o,n,g)
for n in('_ica','itpc','lowpass','highpass','to_100hz','channel_flags','epoch_flags'): wrap(n)
f=pickle.load(open(D+'files.pkl','rb')); pos=o.channel_positions(f); k=sys.argv[1]
st=[x[:-8] for x in f if x.endswith('_eeg.set') and k in x][0]
o._pass(np.eye(5),np.ones((5,100),np.float32))
t=time.time(); r=o.process(f,st,pos); print(k,r['n_iter'],'total',round(time.time()-t,1),{a:round(b,1) for a,b in T.items()})
E
PY=executed/cavanagh-2018/.venv/bin/python
time (for k in sub-002_ses-02 sub-007_ses-01 sub-011_ses-02 sub-030_ses-01; do timeout 150 $PY $TMPDIR/dev/prof.py $k & done; wait); free -g | head -2; du -sh $TMPDIR/raw; df -h $TMPDIR | tail -1
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; sed -n 262,350p Step3_Plot_TF_n_ERPs.m | cut -c1-200; sed -n 370,395p Step3_Plot_TF_n_ERPs.m; cat Run_Thresh_1D.m; grep -n "325\|375\|324\|376\|1Hz" Step3_Plot_TF_n_ERPs.m | head -20; grep -n -i "tert\|randperm\|/3" Step4_Prep_For_Classification.m Step8_Classify_WithDecrements.m | cut -c1-200; cat README; ls ../code
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/dev/prof.py", line 19, in <module>
    o._pass(np.eye(5),np.ones((5,100),np.float32))
    ~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "executed/cavanagh-2018/.venv/lib/python3.13/site-packages/numba/core/dispatcher.py", line 422, in _compile_for_args
    error_rewrite(e, 'typing')
    ~~~~~~~~~~~~~^^^^^^^^^^^^^
  File "executed/cavanagh-2018/.venv/lib/python3.13/site-packages/numba/core/dispatcher.py", line 363, in error_rewrite
    raise e.with_traceback(None)
numba.core.errors.TypingError: Failed in nopython mode pipeline (step: nopython frontend)
No implementation of function Function(<built-in function dot>) found for signature:
 
 >>> dot(array(float64, 2d, C), array(float32, 2d, C))
 
There are 4 candidate implementations:
 - Of which 2 did not match due to:
 Overload in function 'dot_2': File: numba/np/linalg.py: Line 585.
   With argument(s): '(array(float64, 2d, C), array(float32, 2d, C))':
  Rejected as the implementation raised a specific error:
    TypingError: Failed in nopython mode pipeline (step: nopython frontend)
[... 236 more lines not kept]
```

```
% See 'em all together
SET1=squeeze(mean(cat(3,OFF.Std(:,:,topo1:topo2),OFF.Std(:,:,topo1:topo2),OFF.Novelty(:,:,topo1:topo2),ON.Std(:,:,topo1:topo2),ON.Std(:,:,topo1:topo2),ON.Novelty(:,:,topo1:topo2)),3));
SET2=squeeze(mean(cat(3,CTL.Std(:,:,topo1:topo2),CTL.Std(:,:,topo1:topo2),CTL.Novelty(:,:,topo1:topo2)),3));

DATA=squeeze(mean(SET1-SET2,1));  P=ones(1,60);
[H,P,CI,STATS]=ttest2(SET1,SET2); P(P>=.05)=NaN; P(P<.05)=1; P(isnan(P))=0;
figure; topoplot(DATA,BV_Chanlocs_60,'maplimits',[-3 3],'emarker2', {find(P),'d','k',10,1});  
title('PD > CTL');
clear SET1 SET2 DATA H P CI STATS;

%% Fig 3 Trinary Split

site=2; % Fz

figure;  subplot(3,1,1); hold on
shadedErrorBar(tx2disp,squeeze(mean(ON.TRI.Novelty(:,1,site,:)-ON.TRI.Novelty(:,3,site,:))),squeeze(std(ON.TRI.Novelty(:,1,site,:)-ON.TRI.Novelty(:,3,site,:)))./sqrt(BigN),'k');
shadedErrorBar(tx2disp,squeeze(mean(OFF.TRI.Novelty(:,1,site,:)-OFF.TRI.Novelty(:,3,site,:))),squeeze(std(OFF.TRI.Novelty(:,1,site,:)-OFF.TRI.Novelty(:,3,site,:)))./sqrt(BigN),'r');
shadedErrorBar(tx2disp,squeeze(mean(CTL.TRI.Novelty(:,1,site,:)-CTL.TRI.Novelty(:,3,site,:))),squeeze(std(CTL.TRI.Novelty(:,1,site,:)-CTL.TRI.Novelty(:,3,site,:)))./sqrt(BigN),'b');
plot(tx2disp,squeeze(mean(ON.TRI.Novelty(:,1,site,:)-ON.TRI.Novelty(:,3,site,:))),'k','linewidth',2);
plot(tx2disp,squeeze(mean(OFF.TRI.Novelty(:,1,site,:)-OFF.TRI.Novelty(:,3,site,:))),'r','linewidth',2);
[... 188 more lines not kept]
```

**Agent calls Bash**

```bash
sed -i 's/np.eye(5),/np.eye(5,dtype=np.float32),/' $TMPDIR/dev/prof.py
PY=executed/cavanagh-2018/.venv/bin/python
time (for k in sub-002_ses-02 sub-007_ses-01 sub-011_ses-02 sub-030_ses-01; do timeout 150 $PY $TMPDIR/dev/prof.py $k 2>&1 | tail -3 & done; wait)
```

```
sub-011_ses-02 (75, 5.646260579417195e-05) total 47.0 {'channel_flags': 1.1, 'epoch_flags': 0.2, '_ica': 35.4, 'lowpass': 1.8, 'highpass': 1.2, 'itpc': 4.4, 'to_100hz': 0.8}
sub-030_ses-01 (56, 7.467747738498787e-05) total 49.4 {'channel_flags': 1.0, 'epoch_flags': 0.2, '_ica': 37.2, 'lowpass': 1.7, 'highpass': 1.4, 'itpc': 4.7, 'to_100hz': 0.7}
sub-002_ses-02 (107, 6.225781772217776e-05) total 57.0 {'channel_flags': 1.0, 'epoch_flags': 0.2, '_ica': 48.9, 'lowpass': 1.0, 'highpass': 0.8, 'itpc': 2.5, 'to_100hz': 0.5}
sub-007_ses-01 (106, 8.194034657593718e-05) total 64.7 {'channel_flags': 1.0, 'epoch_flags': 0.2, '_ica': 56.2, 'lowpass': 1.1, 'highpass': 0.9, 'itpc': 2.5, 'to_100hz': 0.5}

real	1m9.693s
user	3m50.337s
sys	0m4.053s
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/edit_helper.py <<'E'
p='entries/cavanagh-2018/oddball.py'; s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
pin='''# One thread per process, and the same machine code everywhere: OpenBLAS and numba otherwise pick
# their kernels by the processor, the rounding differs, and the ICA of a few recordings then ends in
# another solution. Needs a processor with AVX2.
for _k, _v in {"OMP_NUM_THREADS": "1", "OPENBLAS_NUM_THREADS": "1", "MKL_NUM_THREADS": "1", "NUMBA_NUM_THREADS": "1",
               "OPENBLAS_CORETYPE": "Haswell", "NUMBA_CPU_NAME": "haswell", "NUMBA_CPU_FEATURES": "+avx2,+fma,+bmi,+bmi2",
               "NPY_DISABLE_CPU_FEATURES": "AVX512F AVX512CD AVX512_SKX AVX512_CLX AVX512_CNL AVX512_ICL AVX512_SPR"}.items():
    os.environ.setdefault(_k, _v)
'''
old='''for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMBA_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
'''
rep(old,pin)
rep('''- Blink components (O1): `veog` and `template` are the two rules in APPLE_PDDys. The components the
  authors picked by eye are numbered for their own decomposition and cannot be followed.
''','''- Blink components (O1): `veog` and `template` are the two rules in APPLE_PDDys. The components the
  authors picked by eye are numbered for their own decomposition and cannot be followed.
  Three more removals are checks and not readings of the paper. `band` is the VEOG rule with the
  VEOG and the components filtered to 1 to 20 Hz, where blinks are, because the raw VEOG drifts.
  `start1` and `start2` are the VEOG rule on ICAs started from random rotations, which show how much
  a result depends on the solution the ICA ends in.
''')
rep('''BLINK = ["veog", "template"]                   # the two readings of O1
''','''BLINK = ["veog", "template"]                   # the two readings of O1
CHECKS = ["band", "start1", "start2"]          # further removals, as checks (see above)
''')
rep('''def _ica(x, tol=1e-4, max_iter=300, memory=7):
    """Picard (Ablin et al. 2018): L-BFGS on relative updates, preconditioned by the block Hessian."""
    n = x.shape[0]
    eye, w = np.eye(n), np.eye(n)
''','''def _ica(x, tol=1e-4, max_iter=300, memory=7, start=None):
    """Picard (Ablin et al. 2018): L-BFGS on relative updates, preconditioned by the block Hessian."""
    n = x.shape[0]
    eye, w = np.eye(n), np.eye(n) if start is None else start
''')
rep('''def infomax(x):
    """Unmixing W and mixing A (channel space) of logistic infomax ICA at the data's rank."""
''','''def infomax(x, restarts=0):
    """Unmixing W and mixing A (channel space) of logistic infomax ICA at the data's rank.

    The first solution starts from the identity. Each restart begins at a random rotation (seeded by
    the claim on the group difference), is fitted to every 16th sample and then to every second one."""
''')
rep('''    w, it, grad = _ica(y)
    return w @ k.T, (u[:, keep] * np.sqrt(s[keep])) @ np.linalg.inv(w), (it, grad)


def blink_components(w, a, x, veog, xyz):
    """The two rules of APPLE_PDDys: correlation with the VEOG, or with a frontopolar template."""
    s = w @ x
    r = np.abs(np.corrcoef(np.vstack([s, veog]))[-1, :-1])
    by_veog = np.abs(stats.zscore(r, ddof=1)) > 3
    if not by_veog.any():
        by_veog[np.argmax(r)] = True
''','''    back = u[:, keep] * np.sqrt(s[keep])
    out = []
    for i in range(restarts + 1):
        start = None
        if i:
            g = rng_for("fig2a-pd-ctl-change-differs", 1000 * i, second=9).standard_normal((len(y), len(y)))
            start = _ica(np.ascontiguousarray(y[:, ::8]), tol=1e-3, start=np.linalg.qr(g)[0])[0]
        w, it, grad = _ica(y, start=start)
        out.append((w @ k.T, back @ np.linalg.inv(w), (it, grad)))
    return out


def _over3(r):
    """Step of APPLE_PDDys: those with |z| > 3, or the largest when there is none."""
    hit = np.abs(stats.zscore(r, ddof=1)) > 3
    if not hit.any():
        hit[np.argmax(np.abs(r))] = True
    return np.flatnonzero(hit)


def blink_components(w, a, x, veog, xyz):
    """The two rules of APPLE_PDDys, correlation with the VEOG or with a frontopolar template, and the
    first one again at 1 to 20 Hz. Also what describes each component: its correlation with the VEOG,
    raw and at 1 to 20 Hz, that of its map with the template, and its rank by variance."""
    s = w @ x
    corr = lambda m, v: np.abs((m - m.mean(1, keepdims=True)) @ (v - v.mean()) / (m.std(1) * v.std() * v.size))
    r = corr(s, veog)
    rank = np.argsort(np.argsort(-(a**2).sum(0) * s.var(1))) + 1
    r_band = corr(*(m if len(m) > 1 else m[0] for m in (highpass(lowpass(q), FS, 1.) for q in (s, veog[None]))))
''')
rep('''    by_tpl = np.abs(stats.zscore(c, ddof=1)) > 3
    if not by_tpl.any():
        by_tpl[np.argmax(np.abs(c))] = True
    return {"veog": np.flatnonzero(by_veog), "template": np.flatnonzero(by_tpl)}, r
''','''    return ({"veog": _over3(r), "template": _over3(c), "band": _over3(r_band)},
            dict(raw=r, band=r_band, template=c, rank=rank))
''')
rep('''    w, a, n_iter = infomax(x)
    comps, r = blink_components(w, a, x, veog, pos["xyz"])
    P = {k: np.eye(60) - a[:, c] @ w[c] for k, c in comps.items()}
''','''    fits = infomax(x, restarts=2)
    w, a, n_iter = fits[0]
    comps, about = blink_components(w, a, x, veog, pos["xyz"])
    r = about["raw"]
    P = {k: np.eye(60) - a[:, c] @ w[c] for k, c in comps.items()}
    for i, (w_, a_, _it) in enumerate(fits[1:], 1):
        c = blink_components(w_, a_, x, veog, pos["xyz"])[0]["veog"]
        P[f"start{i}"] = np.eye(60) - a_[:, c] @ w_[c]
''')
rep('''               same_components=set(comps["veog"]) == set(comps["template"]),
''','''               same_components=set(comps["veog"]) == set(comps["template"]),
               blink={k: {q: [float(v) for v in about[q][c]] for q in about} for k, c in comps.items()},
               same_band=set(comps["veog"]) == set(comps["band"]),
''')
rep('''        out["itpc"][k, "code"] = itpc(f, sel, n_t, FREQS_CODE, s_code)
''','''        if k in BLINK:
            out["itpc"][k, "code"] = itpc(f, sel, n_t, FREQS_CODE, s_code)
''')
open(p,'w').write(s)
p='entries/cavanagh-2018/oddball_stats.py'; s=open(p).read()
rep(old,"import oddball  # noqa: F401  (first: it fixes the threads and the machine code of the libraries)\n")
rep("import os\n\n","")
open(p,'w').write(s)
E
python3 $TMPDIR/dev/edit_helper.py
cat > $TMPDIR/dev/cache.py <<'E'
import sys,os,time,pickle,hashlib,resource
sys.path.insert(0,'entries/cavanagh-2018'); D=os.environ['TMPDIR']+'/raw/'
import oddball as o, numpy as np
of=o.fetch
def fetch(u,tries=5):
    p=D+hashlib.md5(u.encode()).hexdigest()
    return open(p,'rb').read() if os.path.exists(p) else of(u)
o.fetch=fetch
f=pickle.load(open(D+'files.pkl','rb')); pos=o.channel_positions(f)
for k in sys.argv[1:]:
    st=[x[:-8] for x in f if x.endswith('_eeg.set') and k in x][0]
    t=time.time(); r=o.process(f,st,pos); pickle.dump(r,open(D+'rec_'+k+'.pkl','wb'))
    print(k,r['n_iter'],{q:(np.round(v['raw'],2).tolist(),np.round(v['band'],2).tolist(),v['rank']) for q,v in r['blink'].items()},{q:round(v,2) for q,v in r['blink_r'].items()},round(time.time()-t),'s',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss//1024,'MB',flush=True)
E
PY=executed/cavanagh-2018/.venv/bin/python
time (for k in sub-002_ses-02 sub-007_ses-01 sub-011_ses-02 sub-030_ses-01; do $PY $TMPDIR/dev/cache.py $k 2>&1 | tail -4 & done; wait); date -u
```

```
sub-030_ses-01 (56, 7.467747738498787e-05) {'veog': ([0.19], [0.9], [2.0]), 'template': ([0.19], [0.9], [2.0]), 'band': ([0.19], [0.9], [2.0])} {'before': 0.88, 'veog': 0.08, 'template': 0.08, 'band': 0.08, 'start1': 0.08, 'start2': 0.08} 90 s 1884 MB
sub-007_ses-01 (106, 8.194034657593718e-05) {'veog': ([0.02], [0.04], [24.0]), 'template': ([0.01], [0.07], [42.0]), 'band': ([0.0], [0.09], [26.0])} {'before': 0.11, 'veog': 0.11, 'template': 0.1, 'band': 0.1, 'start1': 0.12, 'start2': 0.11} 125 s 1871 MB
sub-002_ses-02 (107, 6.225781772217776e-05) {'veog': ([0.03], [0.01], [11.0]), 'template': ([0.0], [0.01], [10.0]), 'band': ([0.01], [0.03], [35.0])} {'before': 0.0, 'veog': 0.01, 'template': 0.0, 'band': 0.0, 'start1': 0.01, 'start2': 0.01} 130 s 1862 MB
sub-011_ses-02 (75, 5.646260579417195e-05) {'veog': ([0.04], [0.43], [1.0]), 'template': ([0.04], [0.43], [1.0]), 'band': ([0.04], [0.43], [1.0])} {'before': 0.43, 'veog': 0.09, 'template': 0.09, 'band': 0.09, 'start1': 0.18, 'start2': 0.15} 140 s 1902 MB

real	2m22.570s
user	8m3.841s
sys	0m5.548s
Thu Dec 31 16:19:31 UTC 2026
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/edit2.py <<'E'
import re
p='entries/cavanagh-2018/oddball.py'; s=open(p).read()
i=s.index('@numba.njit(cache=False, fastmath=True)\ndef _pass'); j=s.index('def _ica(x')
s=s[:i]+'''def _pass(w, x, chunk=2048):
    """Mean log cosh, tanh(y) y' and tanh'(y) (y^2)' over all samples, a cache-sized block at a time."""
    n, t = x.shape
    g, h, loss = np.zeros((n, n)), np.zeros((n, n)), 0.
    y, a, v, p = (np.empty((n, chunk), np.float32) for _ in range(4))
    for i in range(0, t, chunk):
        m = min(chunk, t - i)
        if m < chunk:
            y, a, v, p = (np.empty((n, m), np.float32) for _ in range(4))
        np.dot(w, np.ascontiguousarray(x[:, i:i + m]), out=y)
        np.abs(y, out=a)
        np.multiply(a, -2, out=v)
        np.exp(v, out=v)
        v += 1                                    # 1 + exp(-2|y|)
        np.divide(2, v, out=p)
        p -= 1                                    # tanh |y|
        loss += float(a.sum(dtype=np.float64)) + float(np.log(v, out=v).sum(dtype=np.float64))
        np.multiply(p, p, out=v)
        np.subtract(1, v, out=v)                  # derivative of tanh
        np.copysign(p, y, out=p)
        g += p @ y.T
        y *= y
        h += v @ y.T
    return loss / t, g / t, h / t


'''+s[j:]
s=s.replace('import numba\nimport numpy as np','import numpy as np').replace('OpenBLAS and numba otherwise pick\n# their kernels','OpenBLAS, numba and numpy otherwise\n# pick their kernels')
open(p,'w').write(s)
E
PY=executed/cavanagh-2018/.venv/bin/python
git show HEAD:entries/cavanagh-2018/oddball.py > $TMPDIR/dev/oldball.py
python3 $TMPDIR/dev/edit2.py; grep -n numba entries/cavanagh-2018/oddball.py | head
cat > $TMPDIR/dev/tpass.py <<'E'
import sys,os,time; sys.path[:0]=['entries/cavanagh-2018',os.environ['TMPDIR']+'/dev']
import oddball as o, oldball as q, numpy as np
r=np.random.default_rng(0); x=r.laplace(size=(57,190000)).astype(np.float32); w=(np.eye(57)+.05*r.standard_normal((57,57))).astype(np.float32)
q._pass(w,x[:,:100])
for f in (q._pass,o._pass):
    t=time.time(); a=f(w,x); print(time.time()-t); 
    if f is q._pass: b=a
print(abs(a[0]-b[0]),np.abs(a[1]-b[1]).max(),np.abs(a[2]-b[2]).max())
E
$PY $TMPDIR/dev/tpass.py
```

```
48:# One thread per process, and the same machine code everywhere: OpenBLAS, numba and numpy otherwise
0.8101768493652344
0.12189245223999023
5.947381538362606e-06 1.3491981865065839e-08 2.9553865354969844e-08
```

**Agent**

The new version is 6.6 times faster and agrees to about 1e-8. The restarts are now affordable. Preprocessing the four test recordings again:

**Agent calls Bash**

```bash
PY=executed/cavanagh-2018/.venv/bin/python
time (for k in sub-002_ses-02 sub-007_ses-01 sub-011_ses-02 sub-030_ses-01; do $PY $TMPDIR/dev/cache.py $k 2>&1 | tail -4 & done; wait); date -u
```

```
sub-030_ses-01 (56, 7.314388877466271e-05) {'veog': ([0.19], [0.9], [2.0]), 'template': ([0.19], [0.9], [2.0]), 'band': ([0.19], [0.9], [2.0])} {'before': 0.88, 'veog': 0.08, 'template': 0.08, 'band': 0.08, 'start1': 0.08, 'start2': 0.08} 63 s 1544 MB
sub-007_ses-01 (103, 9.415322161743234e-05) {'veog': ([0.02], [0.03], [15.0]), 'template': ([0.01], [0.09], [42.0]), 'band': ([0.02], [0.09], [43.0])} {'before': 0.11, 'veog': 0.13, 'template': 0.09, 'band': 0.1, 'start1': 0.12, 'start2': 0.13} 80 s 1530 MB
sub-002_ses-02 (106, 7.63464942973302e-05) {'veog': ([0.03], [0.01], [11.0]), 'template': ([0.0], [0.01], [10.0]), 'band': ([0.01], [0.03], [35.0])} {'before': 0.0, 'veog': 0.01, 'template': 0.0, 'band': 0.0, 'start1': 0.01, 'start2': 0.01} 82 s 1525 MB
sub-011_ses-02 (70, 8.782196044920809e-05) {'veog': ([0.04], [0.43], [1.0]), 'template': ([0.04], [0.43], [1.0]), 'band': ([0.04], [0.43], [1.0])} {'before': 0.43, 'veog': 0.09, 'template': 0.09, 'band': 0.09, 'start1': 0.18, 'start2': 0.15} 90 s 1559 MB

real	1m32.236s
user	5m14.164s
sys	0m5.428s
Thu Dec 31 16:21:30 UTC 2026
```

**Agent calls Bash**

```bash
PY=executed/cavanagh-2018/.venv/bin/python
time timeout 100 $PY -m cProfile -s tottime $TMPDIR/dev/cache.py sub-030_ses-01 2>&1 | head -30 | cut -c1-150
```

```
sub-030_ses-01 (56, 7.314388877466271e-05) {'veog': ([0.19], [0.9], [2.0]), 'template': ([0.19], [0.9], [2.0]), 'band': ([0.19], [0.9], [2.0])} {'befo
         3019853 function calls (2961876 primitive calls) in 37.656 seconds

   Ordered by: internal time

   ncalls  tottime  percall  cumtime  percall filename:lineno(function)
      373   19.915    0.053   22.064    0.059 oddball.py:202(_pass)
      707    3.859    0.005    3.859    0.005 {built-in method scipy.fft._duccfft.pyduccfft.c2c}
      470    3.652    0.008    3.652    0.008 {built-in method numpy._core._multiarray_umath.correlate}
    41861    2.094    0.000    2.094    0.000 {method 'reduce' of 'numpy.ufunc' objects}
       11    1.046    0.095    1.046    0.095 {built-in method scipy.fft._duccfft.pyduccfft.c2r}
       12    1.025    0.085    1.025    0.085 {built-in method scipy.fft._duccfft.pyduccfft.r2c}
        7    0.524    0.075    4.518    0.645 oddball.py:375(itpc)
    17115    0.468    0.000    0.468    0.000 {built-in method numpy.ascontiguousarray}
        1    0.394    0.394    0.570    0.570 oddball.py:158(channel_flags)
     1040    0.383    0.000    0.645    0.001 _methods.py:148(_var)
        1    0.346    0.346   35.627   35.627 oddball.py:392(process)
        3    0.244    0.081    4.825    1.608 oddball.py:302(blink_components)
        5    0.182    0.036    0.182    0.036 {method 'flatten' of 'numpy.ndarray' objects}
        1    0.160    0.160   22.345   22.345 oddball.py:272(infomax)
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/edit3.py <<'E'
p='entries/cavanagh-2018/oddball.py'; s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
rep('def blink_components(w, a, x, veog, xyz):','def blink_components(w, a, x, veog, xyz, band=True):')
rep('''    r_band = corr(*(m if len(m) > 1 else m[0] for m in (highpass(lowpass(q), FS, 1.) for q in (s, veog[None]))))
''','''    r_band = r if not band else corr(highpass(lowpass(s), FS, 1.), highpass(lowpass(veog[None]), FS, 1.)[0])
''')
rep('''        c = blink_components(w_, a_, x, veog, pos["xyz"])[0]["veog"]
''','''        c = blink_components(w_, a_, x, veog, pos["xyz"], band=False)[0]["veog"]
''')
rep('''                              for k, p in m.items()}
''','''                              for k, p in m.items()}
            front = {k: (p[fp] @ y.reshape(60, -1)).mean(0) for k, p in m.items() if k not in ("start1", "start2")}
            out["eye"] = {k: (float(v.std()), float(stats.kurtosis(v))) for k, v in {"VEOG": eye, **front}.items()}
''')
open(p,'w').write(s)
E
python3 $TMPDIR/dev/edit3.py
cat > $TMPDIR/dev/all.sh <<'E'
PY=executed/cavanagh-2018/.venv/bin/python
$PY - <<'P'
import pickle,os
f=pickle.load(open(os.environ['TMPDIR']+'/raw/files.pkl','rb')); ks=sorted(x.split('/')[-1][:14] for x in f if x.endswith('_eeg.set'))
for i in range(4): open(os.environ['TMPDIR']+f'/dev/part{i}','w').write(' '.join(ks[i::4]))
P
for i in 0 1 2 3; do $PY $TMPDIR/dev/cache.py $(cat $TMPDIR/dev/part$i) > $TMPDIR/dev/log$i 2>&1 & done; wait
cat $TMPDIR/dev/log? | wc -l; grep -h -A8 Traceback $TMPDIR/dev/log? | head; ls $TMPDIR/raw/rec_* | wc -l; tail -qn1 $TMPDIR/dev/log? | cut -c1-300; date -u
E
bash $TMPDIR/dev/all.sh
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/nb.py <<'E'
import json
P='entries/cavanagh-2018/reproduce_cavanagh_2018.ipynb'
nb=json.load(open(P)); C={c['id']:c for c in nb['cells']}
src=lambda i:''.join(C[i]['source'])
def put(i,t): C[i]['source']=t.splitlines(True)
def rep(i,a,b,n=1):
    t=src(i); assert t.count(a)==n,(i,t.count(a),a); put(i,t.replace(a,b))
def new(after,i,kind,t,tags=()):
    c=dict(cell_type=kind,id=i,metadata={'tags':list(tags)} if tags else {},source=t.splitlines(True))
    if kind=='code': c|=dict(execution_count=None,outputs=[])
    k=[x['id'] for x in nb['cells']].index(after); nb['cells'].insert(k+1,c); C[i]=c

rep('c006','''WHOLE = {k: v for k, v in READINGS.items() if v.short == "whole"} | {"cut recording left out": Reading(short="never")}
''','''WHOLE = {k: v for k, v in READINGS.items() if v.short == "whole"} | {"cut recording left out": Reading(short="never")}
CHECK = {"VEOG rule at 1 to 20 Hz": Reading(blink="band"), "VEOG rule, ICA restart 1": Reading(blink="start1"),
         "VEOG rule, ICA restart 2": Reading(blink="start2")}        # not readings of the paper
''')
rep('c006','OUT, SENSITIVE, DIFFER = {}, {}, {}','OUT, SENSITIVE, DIFFER, CHECKED = {}, {}, {}, {}')
rep('c006','''def judge(claim, fn, readings=READINGS, seeded=True):
    """Apply fn(reading, rng) -> (R|P|N, text) under every reading, and the main one under five seeds."""
''','''def judge(claim, fn, readings=READINGS, seeded=True, checks=CHECK):
    """Apply fn(reading, rng) -> (R|P|N, text) under every reading, the main one under five seeds, and the checks."""
''')
rep('c006','''    _TASK["fn"] = fn
''','''    n_ = len(jobs)
    jobs += [(r, claim, 0) for r in checks.values()]
    _TASK["fn"] = fn
''')
rep('c006','''zip(SEEDS[1:], res[len(keys):])''','''zip(SEEDS[1:], res[len(keys):n_])''')
rep('c006','''for q, _ in res[len(keys):])
''','''for q, _ in res[len(keys):n_])
''')
rep('c006','''    OUT[claim] = SHORTNAME[main]
    DIFFER''','''    print("checks (not readings of the paper):")
    for k, (q, txt) in zip(checks, res[n_:]):
        print(f"  [{SHORTNAME[q]}] {k}\\n    {txt}")
    CHECKED[claim] = [f"{k}: {SHORTNAME[q]}" for k, (q, _) in zip(checks, res[n_:]) if q != main]
    OUT[claim] = SHORTNAME[main]
    DIFFER''')
rep('c006','''readings that differ: {DIFFER[claim] or 'none'}")''','''readings that differ: {DIFFER[claim] or 'none'}; checks that differ: {CHECKED[claim] or 'none'}")''')

new('c010','r100','markdown','''### Do the removed components hold the blinks?

The raw VEOG drifts, so its correlation with a component can be low when the component does hold the blinks. For each recording in which the highest raw correlation is below 0.2, the table gives the component the main rule removes: its correlation with the raw VEOG and with the VEOG at 1 to 20 Hz, the correlation of its map with the frontopolar template, its rank by variance, and whether the two other rules remove the same. Then come Fp1 and Fp2 at 1 to 20 Hz: their correlation with the VEOG, their SD and their kurtosis (blinks make it high), before and after the removal.''')
new('r100','r101','code','''rec = pd.DataFrame({k: {"raw r": r["top_veog_r"], "r 1-20 Hz": max(r["blink"]["veog"]["band"]), "map r": max(r["blink"]["veog"]["template"], key=abs),
                        "variance rank": min(r["blink"]["veog"]["rank"]), "as template": r["same_components"], "as 1-20 Hz": r["same_band"],
                        "best r 1-20 Hz": max(r["blink"]["band"]["band"]), "Fp-VEOG before": r["blink_r"]["before"], "after": r["blink_r"]["veog"], "after, 1-20 Hz rule": r["blink_r"]["band"],
                        "Fp SD": r["eye"]["before"][0], "SD after": r["eye"]["veog"][0], "Fp kurtosis": r["eye"]["before"][1], "kurtosis after": r["eye"]["veog"][1],
                        "kurtosis after, 1-20 Hz rule": r["eye"]["band"][1], "VEOG SD": r["eye"]["VEOG"][0], "VEOG kurtosis": r["eye"]["VEOG"][1]} for k, r in records.items()}).T.infer_objects()
weak = rec[rec["raw r"] < .2]
with pd.option_context("display.width", 300):
    print(weak.astype(float).round(2).to_string())
print(f"\\nhighest raw correlation below 0.2 in {len(weak)} recordings, below 0.1 in {int((rec['raw r'] < .1).sum())}")
print(f"of the {len(weak)}: removed component correlates above 0.5 with the VEOG at 1 to 20 Hz in {int((weak['r 1-20 Hz'] > .5).sum())}, same component as the 1 to 20 Hz rule in {int(weak['as 1-20 Hz'].sum())}, as the template rule in {int(weak['as template'].sum())}")
print(f"all {len(rec)}: the raw and the 1 to 20 Hz rule remove the same components in {int(rec['as 1-20 Hz'].sum())}; the component ranks first or second by variance in {int((rec['variance rank'] <= 2).sum())}")
print("Fp-VEOG correlation above 0.5 after the removal:", {k: list(rec.index[rec[k] > .5]) for k in ("after", "after, 1-20 Hz rule")})
low = rec[rec["Fp-VEOG before"] < .3]
print(f"Fp-VEOG correlation below 0.3 before any removal in {len(low)} recordings: {list(low.index)}")
print("  of these, Fp1 and Fp2 have a kurtosis above 5 in", list(low.index[low["Fp kurtosis"] > 5]), "| median VEOG SD", round(low["VEOG SD"].median(), 1), "against", round(rec.drop(low.index)["VEOG SD"].median(), 1), "in the others")''')
new('r101','r102','markdown','TODO-BLINK')
new('r102','r103','markdown','''### The lines of the paper's scripts that the main choices follow

Printed from the dataset's `code/` folder: the bad channels, epochs and blink rules, the components the authors removed by number, the thirds, the sign of the change, the component analysis, and the features.''')
new('r103','r104','code','''LINES = {"Step1_PreProcess_ODDBALL.m": ["pop_epoch(", "EEG.VEOG=", "EEG.data([1:4", "pop_rmbase("],
         "APPLE_PDDys.m": ["pop_rejchan(", "FASTER_bad_chans =", "TOTAL_bad_chans=", "FASTER_bad_epochs =", "binarized(FASTER", "pop_rejepoch(", "corrcoef(temp,VEOG", "bad_VEOG_ICAs=find(", "bad_TEMPLATE_ICAs=find("],
         "Step2_Get_Random_Effects_ERPs.m": ["bad_ICAs_To_Remove=", "N{1}=", "N{3}="],
         "Step3_Plot_TF_n_ERPs.m": ["plot(tx2disp,squeeze(mean(ON.TRI.Novelty(:,1,site,:)-ON", "OFF_Habit=", "corr(YrsDx,OFF_Habit"],
         "Step7_PCA_and_Laplace_During_Revisions.m": ["THEGOODS=[", "=detrend(NOV.CTL", " = pca(", "FactorKeep=", "rotatefactors(", "PCAout.SCALED=", "laplacian_perrinX(squeeze(CTL"],
         "CLASSIFY.m": ["fft("], "Step4_Prep_For_Classification.m": ["shuffle", "randperm"], "Step8_Classify_WithDecrements.m": ["A_THIRD"], "CLASSIFY_DECREMENT.m": [".95", "95"]}
for f, pats in LINES.items():
    print(f)
    for i, ln in enumerate(o.fetch(files["code/" + f]["url"]).decode("latin-1").splitlines(), 1):
        if any(p_ in ln for p_ in pats) and not ln.strip().startswith("%"):
            print(f"  {i:4d}: {' '.join(ln.split())[:170]}")''')

rep('c027','''OUT["target-counts-accurate"] =''','''v = c[c.group == "PD"]
d_ = v[["block 1", "block 2"]].astype(float)
ok = ((d_ - 15).abs() <= 1).all(axis=1)
print("columns of the sheet around the counts:", list(sheet.columns[1:6]))
print(f"if the counts were of the second visit: ON {100 * ok[v['first visit'] == 'OFF'].mean():.1f}%, OFF {100 * ok[v['first visit'] == 'ON'].mean():.1f}%; all patients together {100 * ok.mean():.1f}% ({int(ok.sum())} of {len(ok)})")
OUT["target-counts-accurate"] =''')
rep('c077','for k, r in READINGS.items():','for k, r in (READINGS | CHECK).items():')
new('c095','r105','code','''# How often would the criterion be met by chance? Labels of controls and ON patients shuffled 2000 times.
a_, b_ = [phase(g_, MAIN, 1)[:, BAND] - phase(g_, MAIN, 3)[:, BAND] for g_ in ("CTL", "ON")]
x_, rng = np.concatenate([a_, b_]).reshape(len(a_) + len(b_), -1).astype(np.float32), o.rng_for("fig3d-ctl-on-itpc-uncorrected", second=1)
crit, share = stats.t.ppf(.975, len(x_) - 2), []
for _ in range(2000):
    p_ = rng.permutation(len(x_))
    share.append((s.t_two(x_[p_[:len(a_)]], x_[p_[len(a_):]])[0] >= crit).mean())
real = (s.t_two(a_.reshape(len(a_), -1), b_.reshape(len(b_), -1))[0] >= crit).mean()
print(f"shuffled labels: at least one point of the band with p <= 0.05 and controls higher in {100 * np.mean(np.array(share) > 0):.0f}% of shuffles; "
      f"as large a share of points as found ({100 * real:.1f}%) in {100 * np.mean(np.array(share) >= real):.0f}%")''')
rep('c098','def match(info, inside):','def match(info, inside, limit=1000):')
rep('c098','i["peak"] <= 1000','i["peak"] <= limit',2)
rep('c098','judge("fig4ab-pca-factors", pca_claim, WHOLE, seeded=False)\n','''judge("fig4ab-pca-factors", pca_claim, WHOLE, seeded=False)
for k, r in WHOLE.items():                                   # the late factors without the limit of 1000 ms
    m_ = [match(factors(r)[2], ins, np.inf) for ins in (True, False)]
    print(f"no limit on the latency of the late factors, {k} ->", [("R" if m[0] == (3, True) else "P" if m[0][0] >= 2 else "N", [x and x["peak"] for x in m[1:]]) for m in m_])
''')
rep('c105','for b in o.BLINK for k in records]','for b in o.BLINK + o.CHECKS for k in records]')
rep('c105','q["years"], q["n"] = np.abs(q["score"][:, 0]), q["score"][:, 0], years[idx], len(idx)','q["years"], q["n"], q["idx"] = np.abs(q["score"][:, 0]), q["score"][:, 0], years[idx], len(idx), idx')
rep('c105','counts = choose_trials','CLASS_CHECK = {k: Class(blink=r.blink) for k, r in CHECK.items()}\ncounts = choose_trials')
for i in ('c107','c110','c113'): rep(i,', CLASS)',', CLASS, checks=CLASS_CHECK)')
for i in ('c118','c121','c124','c127'): rep(i,', THIRDS)',', THIRDS, checks=CLASS_CHECK)')
rep('c105','CORR = {"Spearman": stats.spearmanr, "Pearson": stats.pearsonr}      # O6','''CORR = {"Spearman": stats.spearmanr, "Pearson": stats.pearsonr}      # O6
MANY = 100                                                          # further draws of the trials
def _many(k):
    return _TASK["fn"](o.rng_for(_TASK["claim"], 10000 + k))
def many_draws(claim, fn):
    """fn(rng) for 100 further draws of the trials (the claim's seed plus 10000 to 10099)."""
    _TASK.update(fn=fn, claim=claim)
    with ProcessPoolExecutor(4, mp_context=get_context("fork")) as ex:
        return list(ex.map(_many, range(MANY), chunksize=5))
def shares(v):
    return ", ".join(f"{SHORTNAME[k]} {100 * np.mean([x == k for x in v]):.0f}%" for k in "RPN")
def rho_boot(x, y, pick):
    """Spearman correlation of x with y in every resample of people (rows of pick)."""
    a, b = (stats.rankdata(v[pick], axis=1) for v in (x, y))
    a, b = a - a.mean(1, keepdims=True), b - b.mean(1, keepdims=True)
    return (a * b).sum(1) / np.sqrt((a**2).sum(1) * (b**2).sum(1))
def interval(v):
    return f"95% interval {np.percentile(v, 2.5):.2f} to {np.percentile(v, 97.5):.2f}"''')
new('c113','r106','code','''# Do the ON and OFF correlations differ? Patients resampled in pairs. And how often does each outcome come up?
q, ids = accuracies(Class(), o.rng_for("fig5c-confidence-years-dx-on-only")), o.rng_for("fig5c-confidence-years-dx-on-only", second=1).integers(25, size=(10000, 25))
for c in o.CONDS:
    a_, b_ = (rho_boot(q[g_, c]["conf"], years, ids) for g_ in ("ON", "OFF"))
    print(f"{c}: Spearman ON {stats.spearmanr(q['ON', c]['conf'], years)[0]:.2f}, OFF {stats.spearmanr(q['OFF', c]['conf'], years)[0]:.2f}; ON minus OFF {interval(a_ - b_)}")
def draw5c(rng):
    q = accuracies(Class(), rng)
    out = {}
    for lab, f_ in CORR.items():
        v = {k: f_(x["conf"], x["years"]) for k, x in q.items()}
        for rd, cs in (("(a)", ["novel"]), ("(b)", o.CONDS)):
            on_, off_ = (any(v[g_, c][0] > 0 and v[g_, c][1] < .05 for c in cs) for g_ in ("ON", "OFF"))
            out[lab, rd] = "P" if on_ and off_ else "R" if on_ else "N"
        out[lab, "ON"], out[lab, "OFF"] = v["ON", "novel"][0], v["OFF", "novel"][0]
    out["claim"] = max((x for k, x in out.items() if k[1] in ("(a)", "(b)")), key="NPR".index)
    return out
D5C = many_draws("fig5c-confidence-years-dx-on-only", draw5c)
print(f"{MANY} further draws of the trials, outcome of the criterion: {shares([x['claim'] for x in D5C])}")
for lab in CORR:
    print(f"  {lab}: reading (a) {shares([x[lab, '(a)'] for x in D5C])}; (b) {shares([x[lab, '(b)'] for x in D5C])}; novelty, median ON {np.median([x[lab, 'ON'] for x in D5C]):.2f}, OFF {np.median([x[lab, 'OFF'] for x in D5C]):.2f}, ON above OFF in {100 * np.mean([x[lab, 'ON'] > x[lab, 'OFF'] for x in D5C]):.0f}%")''')
rep('c124','''def fig6c_off(r, rng):
    q, res, txt = thirds(r, rng), [], []
    for lab, f_ in CORR.items():
        v, t_ = conf_corr(q, "OFF", f_)
        a, b, c, d = (v[k][0] for k in PARTS)
        res.append("R" if a < b < c and c > 0 and d > 0 else "P" if c > a else "N")
''','''def grows(v):
    a, b, c, d = (v[k][0] for k in PARTS)
    return "R" if a < b < c and c > 0 and d > 0 else "P" if c > a else "N"
def falls(v):
    a, b, c, _d = (v[k][0] for k in PARTS)
    return "R" if a > b > c else "P" if c < a else "N"
def fig6c_off(r, rng):
    q, res, txt = thirds(r, rng), [], []
    for lab, f_ in CORR.items():
        v, t_ = conf_corr(q, "OFF", f_)
        res.append(grows(v))
''')
rep('c127','''        a, b, c, d = (v[k][0] for k in PARTS)
        res.append("R" if a > b > c else "P" if c < a else "N")
''','''        res.append(falls(v))
''')
new('c127','r107','code','''# Figure 6C again: patients resampled in pairs, and 100 further draws of the trials
for claim, g_ in (("fig6c-off-correlation-grows", "OFF"), ("fig6c-on-correlation-falls", "ON")):
    q = thirds(Class(), o.rng_for(claim))
    n_ = q[g_, "first"]["n"]
    ids = o.rng_for(claim, second=1).integers(n_, size=(10000, n_))
    b_ = {k: rho_boot(q[g_, k]["conf"], q[g_, k]["years"], ids) for k in PARTS}
    print(f"{g_}, Spearman, last minus first third: {interval(b_['last'] - b_['first'])}; difference measure: {interval(b_['difference'])}")
def draw6c(rng):
    q = thirds(Class(), rng)
    v = {(g_, lab): conf_corr(q, g_, f_)[0] for g_ in ("ON", "OFF") for lab, f_ in CORR.items()}
    m = {k: (q["ON", k]["acc"] + q["OFF", k]["acc"]) / 2 for k in PARTS}
    return dict({(g_, lab): (grows if g_ == "OFF" else falls)(x) for (g_, lab), x in v.items()}, rho={k: [x[p_][0] for p_ in PARTS] for k, x in v.items()},
                rise=m["last"] > m["first"] and m["first"] <= m["middle"] <= m["last"])
D6C = many_draws("fig6c-off-correlation-grows", draw6c)
for g_ in ("OFF", "ON"):
    for lab in CORR:
        print(f"{g_}, {lab}, {MANY} further draws: {shares([x[g_, lab] for x in D6C])}; median correlation, first, middle, last, difference: {np.round(np.median([x['rho'][g_, lab] for x in D6C], 0), 2)}; last above first in {100 * np.mean([x['rho'][g_, lab][2] > x['rho'][g_, lab][0] for x in D6C]):.0f}%")
print(f"mean accuracy rises steadily over the thirds in {100 * np.mean([x['rise'] for x in D6C]):.0f}% of the draws")''')
rep('c131','''            "loss of 5 percentage points (20 repeats)": (Class(points=True), 0, 20)})''','''            "loss of 5 percentage points (20 repeats)": (Class(points=True), 0, 20), "check, VEOG rule at 1 to 20 Hz (20 repeats)": (Class(blink="band"), 0, 20)})''')
rep('c131','''if q != main and not k.startswith("seed")]
''','''if q != main and not k.startswith(("seed", "check"))]
    CHECKED[claim] = [f"{k[7:]}: {SHORTNAME[q]}" for k, (q, _) in res.items() if q != main and k.startswith("check")]
''')
rep('c131',"readings that differ: {DIFFER[claim] or 'none'}\")","readings that differ: {DIFFER[claim] or 'none'}; checks that differ: {CHECKED[claim] or 'none'}\")")
put('c142','''final = pd.DataFrame({"outcome": OUT, "five seeds agree": {k: not v for k, v in SENSITIVE.items()}}).reindex(OUT)
print(final.astype(object).fillna("").to_string())
print("\\nreadings of the paper that give another outcome:")
print("\\n".join(f"  {k}: {'; '.join(v)}" for k, v in DIFFER.items() if v))
print("checks that give another outcome:")
print("\\n".join(f"  {k}: {'; '.join(v)}" for k, v in CHECKED.items() if v))
print("\\n", dict(Counter(OUT.values())), "of", len(OUT))
print(f"notebook run time {(time.time() - START) / 60:.0f} min")''')
json.dump(nb,open(P,'w'),indent=1,ensure_ascii=False); open(P,'a').write('\n')
E
cp entries/cavanagh-2018/reproduce_cavanagh_2018.ipynb $TMPDIR/dev/orig.ipynb; python3 $TMPDIR/dev/nb.py && git diff --stat
```

```
75
75
sub-048_ses-01 (110, 7.326279884856124e-05) {'veog': ([0.56], [0.98], [1.0]), 'template': ([0.56], [0.98], [1.0]), 'band': ([0.56], [0.98], [1.0])} {'before': 0.96, 'veog': 0.04, 'template': 0.04, 'band': 0.04, 'start1': 0.05, 'start2': 0.04} 43 s 1662 MB
sub-049_ses-01 (84, 6.68362564777425e-05) {'veog': ([0.68], [0.93], [1.0]), 'template': ([0.68], [0.93], [1.0]), 'band': ([0.68], [0.93], [1.0])} {'before': 0.99, 'veog': 0.35, 'template': 0.35, 'band': 0.35, 'start1': 0.36, 'start2': 0.35} 46 s 1653 MB
sub-050_ses-01 (113, 9.880473351597807e-05) {'veog': ([0.54], [0.97], [1.0]), 'template': ([0.54], [0.97], [1.0]), 'band': ([0.54], [0.97], [1.0])} {'before': 0.98, 'veog': 0.15, 'template': 0.15, 'band': 0.15, 'start1': 0.15, 'start2': 0.15} 77 s 1636 MB
sub-047_ses-01 (66, 9.014002482099492e-05) {'veog': ([0.32], [0.96], [1.0]), 'template': ([0.32], [0.96], [1.0]), 'band': ([0.32], [0.96], [1.0])} {'before': 0.96, 'veog': 0.1, 'template': 0.1, 'band': 0.1, 'start1': 0.09, 'start2': 0.09} 72 s 1631 MB
Thu Dec 31 16:49:37 UTC 2026
```

```
entries/cavanagh-2018/oddball.py                   | 113 +++++++---
 entries/cavanagh-2018/oddball_stats.py             |   5 +-
 .../cavanagh-2018/reproduce_cavanagh_2018.ipynb    | 247 ++++++++++++++++++---
 3 files changed, 296 insertions(+), 69 deletions(-)
```

**Agent**

The cache is ready, so each notebook section can now run on its own in a few minutes. I'll run the sections in parallel, leaving Figure 7 (about 14 minutes) for the clean run.

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/run.py <<'E'
import sys,os,json,pickle,hashlib,glob,time,traceback
sys.path.insert(0,'entries/cavanagh-2018'); D=os.environ['TMPDIR']+'/raw/'
import oddball as o
os.environ['MPLBACKEND']='Agg'
of=o.fetch
def fetch(u,tries=5):
    p=D+hashlib.md5(u.encode()).hexdigest()
    if not os.path.exists(p): open(p+str(os.getpid()),'wb').write(of(u)); os.replace(p+str(os.getpid()),p)
    return open(p,'rb').read()
o.fetch=fetch; o.snapshot_files=lambda:pickle.load(open(D+'files.pkl','rb'))
o.process_all=lambda files,stems,pos:[pickle.load(open(D+'rec_'+s.split('/')[-1][:14]+'.pkl','rb')) for s in stems]
nb=json.load(open('entries/cavanagh-2018/reproduce_cavanagh_2018.ipynb'))
cells=[(c['id'],''.join(c['source'])) for c in nb['cells'] if c['cell_type']=='code']
base=['c001','c002','c004','c006']; want=base+sys.argv[1].split(',')
import __main__
g=__main__.__dict__
for i,s in cells:
    if i in want:
        t=time.time(); print(f'#### {i}',flush=True)
        try: exec(compile(s,i,'exec'),g)
        except Exception: traceback.print_exc()
        print(f'  ({time.time()-t:.0f} s)',flush=True)
E
PY=executed/cavanagh-2018/.venv/bin/python; O=$TMPDIR/dev
run(){ $PY $O/run.py $2 > $O/out_$1 2>&1; }
time ( run a c008,c009,r101,r104,c027,c036,c039,c042,c045,c048 & run b c051,c055,c056,c059,c062,c065,c068,c071,c074,c077 & run c c081,c084,c086,c089,c092,c095,r105,c098,c101 & wait )
grep -n -A6 Traceback $O/out_[abc]; grep -h "^-->" $O/out_[abc]; grep -h -B0 "^  (" $O/out_[abc] | tr '\n' ' '; date -u
```

**Agent calls Bash**

```bash
PY=executed/cavanagh-2018/.venv/bin/python; O=$TMPDIR/dev
run(){ $PY $O/run.py $2 > $O/out_$1 2>&1; }
time ( run d c105,c107,c110,c113,r106 & run e c105,c116,c118,c121,c124,c127,r107 & wait )
grep -n -A12 Traceback $O/out_[de]; grep -h "^-->" $O/out_[de]; grep -h "^  (" $O/out_[de] | tr '\n' ' '; date -u
```

```
real	0m6.498s
user	0m10.338s
sys	0m5.902s
/tmp/claude-1001/dev/out_a:186:Traceback (most recent call last):
/tmp/claude-1001/dev/out_a-187-  File "/tmp/claude-1001/dev/run.py", line 20, in <module>
/tmp/claude-1001/dev/out_a-188-    try: exec(compile(s,i,'exec'),g)
/tmp/claude-1001/dev/out_a-189-         ~~~~^^^^^^^^^^^^^^^^^^^^^^^
/tmp/claude-1001/dev/out_a-190-TypeError: exec() globals must be a dict, not DataFrame
/tmp/claude-1001/dev/out_a-191-  (0 s)
/tmp/claude-1001/dev/out_a-192-#### r101
/tmp/claude-1001/dev/out_a:193:Traceback (most recent call last):
/tmp/claude-1001/dev/out_a-194-  File "/tmp/claude-1001/dev/run.py", line 20, in <module>
/tmp/claude-1001/dev/out_a-195-    try: exec(compile(s,i,'exec'),g)
/tmp/claude-1001/dev/out_a-196-         ~~~~^^^^^^^^^^^^^^^^^^^^^^^
/tmp/claude-1001/dev/out_a-197-TypeError: exec() globals must be a dict, not DataFrame
/tmp/claude-1001/dev/out_a-198-  (0 s)
/tmp/claude-1001/dev/out_a-199-#### r104
/tmp/claude-1001/dev/out_a:200:Traceback (most recent call last):
/tmp/claude-1001/dev/out_a-201-  File "/tmp/claude-1001/dev/run.py", line 20, in <module>
/tmp/claude-1001/dev/out_a-202-    try: exec(compile(s,i,'exec'),g)
[... 262 more lines not kept]
```

```
real	0m2.871s
user	0m4.006s
sys	0m1.878s
/tmp/claude-1001/dev/out_d:96:concurrent.futures.process._RemoteTraceback: 
/tmp/claude-1001/dev/out_d-97-"""
/tmp/claude-1001/dev/out_d:98:Traceback (most recent call last):
/tmp/claude-1001/dev/out_d-99-  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/concurrent/futures/process.py", line 255, in _process_worker
/tmp/claude-1001/dev/out_d-100-    r = call_item.fn(*call_item.args, **call_item.kwargs)
/tmp/claude-1001/dev/out_d-101-  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/concurrent/futures/process.py", line 204, in _process_chunk
/tmp/claude-1001/dev/out_d-102-    return [fn(*args) for args in chunk]
/tmp/claude-1001/dev/out_d-103-            ~~^^^^^^^
/tmp/claude-1001/dev/out_d-104-  File "c105", line 5, in _spectra
/tmp/claude-1001/dev/out_d-105-    of=o.fetch
/tmp/claude-1001/dev/out_d-106-    
/tmp/claude-1001/dev/out_d-107-AttributeError: 'str' object has no attribute 'spectrum'
/tmp/claude-1001/dev/out_d-108-"""
/tmp/claude-1001/dev/out_d-109-
/tmp/claude-1001/dev/out_d-110-The above exception was the direct cause of the following exception:
--
/tmp/claude-1001/dev/out_d:112:Traceback (most recent call last):
[... 133 more lines not kept]
```

**Agent**

That's my test runner's fault: its loop variables overwrote the notebook's names. Renaming them and limiting the error output.

**Agent calls Bash**

```bash
cd $TMPDIR/dev; python3 - <<'E'
p='run.py'; s=open(p).read(); i=s.index('import __main__')
s=s[:i]+'''import __main__
_G=__main__.__dict__; _tb,_time=traceback,time
for _i,_s in cells:
    if _i in want:
        _t=_time.time(); print(f'#### {_i}',flush=True)
        try: exec(compile(_s,_i,'exec'),_G)
        except Exception: _tb.print_exc()
        print(f'  ({_time.time()-_t:.0f} s)',flush=True)
'''
s=s.replace("os.environ['MPLBACKEND']='Agg'","os.environ['MPLBACKEND']='Agg'; _keep=1").replace("lambda files,stems,pos:[pickle","lambda files,stems,pos,D=D:[pickle").replace("def fetch(u,tries=5):","def fetch(u,tries=5,D=D,of=of):").replace("o.snapshot_files=lambda:","o.snapshot_files=lambda D=D:")
open(p,'w').write(s)
E
cd - >/dev/null; PY=executed/cavanagh-2018/.venv/bin/python; O=$TMPDIR/dev
cat > $O/go.sh <<'E'
O=$TMPDIR/dev; PY=executed/cavanagh-2018/.venv/bin/python
while [ $# -gt 0 ]; do $PY $O/run.py $2 > $O/out_$1 2>&1 & L="$L $O/out_$1"; shift 2; done; wait
grep -h -A3 "Error:" $L | sort | uniq -c | head; grep -h "^-->" $L; for f in $L; do echo $f; grep -A0 -E "^####|^  \([0-9]+ s\)" $f | tr '\n' ' '; echo; done; date -u
E
time bash $O/go.sh a c008,c009,r101,r104,c027,c036,c039,c042,c045,c048 b c051,c055,c056,c059,c062,c065,c068,c071,c074,c077
```

**Agent calls Bash**

```bash
time bash $TMPDIR/dev/go.sh c c081,c084,c086,c089,c092,c095,r105,c098,c101 d c105,c107,c110,c113,r106
```

**Agent calls Bash**

```bash
time bash $TMPDIR/dev/go.sh e c105,c116,c118,c121,c124,c127,r107
```

```
--> partially_reproduced
--> fig1-standard-enhanced-in-pd: partially_reproduced; readings that differ: none; checks that differ: none
--> fig1-novel-enhanced-on: reproduced; readings that differ: none; checks that differ: none
--> fig1-topography-frontal-midline: partially_reproduced; readings that differ: ['O1(b): template rule: reproduced']; checks that differ: ['VEOG rule at 1 to 20 Hz: reproduced']
--> p3a-trend-larger-in-pd: reproduced; readings that differ: none; checks that differ: none
--> p3a-highpass-1hz-reverses-trend: partially_reproduced; readings that differ: none; checks that differ: none
--> no-on-off-eeg-differences: reproduced; readings that differ: none; checks that differ: none
--> fig2a-controls-habituate: not_reproduced; readings that differ: none; checks that differ: none
--> fig2a-on-sensitization: partially_reproduced; readings that differ: none; checks that differ: none
--> fig2a-pd-ctl-change-differs: not_reproduced; readings that differ: ['O1(b): template rule: partially_reproduced']; checks that differ: ['VEOG rule, ICA restart 1: partially_reproduced']
--> fig2b-laplacian-frontal-midline: reproduced; readings that differ: none; checks that differ: none
--> fig2c-off-habituation-years-dx: not_reproduced; readings that differ: ['O1(b): template rule: partially_reproduced', "medication as in the paper's code: partially_reproduced"]; checks that differ: ['VEOG rule at 1 to 20 Hz: partially_reproduced', 'VEOG rule, ICA restart 1: partially_reproduced']
--> fig2c-on-no-correlation: reproduced; readings that differ: none; checks that differ: none
--> fig2c-off-correlation-frontal-midline: not_reproduced; readings that differ: ['O1(b): template rule: partially_reproduced', "medication as in the paper's code: partially_reproduced"]; checks that differ: ['VEOG rule at 1 to 20 Hz: partially_reproduced', 'VEOG rule, ICA restart 1: partially_reproduced']
--> habituation-novel-only: reproduced; readings that differ: ['O1(b): template rule: not_reprod
[... 9 more lines not kept]
```

```
--> fig3a-novel-low-frequency-itpc: reproduced; readings that differ: none; checks that differ: none
--> fig3b-controls-itpc-declines: reproduced; readings that differ: none; checks that differ: none
--> fig3b-pd-itpc-no-change: reproduced; readings that differ: none; checks that differ: none
--> fig3c-ctl-off-itpc-change: reproduced; readings that differ: ['O1(b): template rule: partially_reproduced', "medication as in the paper's code: partially_reproduced"]; checks that differ: none
--> fig3d-ctl-on-itpc-uncorrected: reproduced; readings that differ: none; checks that differ: none
--> fig4ab-pca-factors: reproduced; readings that differ: none; checks that differ: none
--> fig4c-habituation-not-one-component: reproduced; readings that differ: ['O1(b): template rule: partially_reproduced']; checks that differ: none
--> fig5b-max-accuracy: reproduced; readings that differ: none; checks that differ: none
--> fig5a-novelty-best-condition: partially_reproduced; readings that differ: none; checks that differ: none
--> fig5c-confidence-years-dx-on-only: reproduced; readings that differ: ['O1(b) and O3(b): partially_reproduced']; checks that differ: ['VEOG rule at 1 to 20 Hz: not_reproduced']
/tmp/claude-1001/dev/out_c
#### c001   (1 s) #### c002 --   (0 s) #### c004 --   (0 s) #### c006   (0 s) #### c081 --   (0 s) #### c084 --   (0 s) #### c086 --   (58 s) #### c089 --   (71 s) #### c092 --   (25 s) #### c095 --   (25 s) #### r105 --   (1 s) #### c098 --   (7 s) #### c101 --   (4 s) 
/tmp/claude-1001/dev/out_d
#### c001   (1 s) #### c002 --   (0 s) #### c004 --   (0 s) #### c006   (0 s) #### c105 --   (11 s) #### c107 --   (33 s) #### c110 --   (2 s) #### c113 --   (2 s) #### r106 --   (14 s) 
Thu Dec 31 16:54:10 UTC 2026

real	3m13.650s
user	9m11.204s
sys	0m15.478s
```

```
--> fig6b-tertiles-lower-difference-lowest: reproduced; readings that differ: ['O7(b): spectrum of trial differences: partially_reproduced', 'O7(c): spectrum of the averaged difference: partially_reproduced']; checks that differ: none
--> fig6b-accuracy-increases-over-tertiles: reproduced; readings that differ: ['O3(b): squared amplitude: partially_reproduced']; checks that differ: ['VEOG rule at 1 to 20 Hz: partially_reproduced']
--> fig6c-off-correlation-grows: reproduced; readings that differ: ['O3(b): squared amplitude: partially_reproduced', 'O1(b) and O3(b): partially_reproduced', "O8: code's trial order: not_reproduced"]; checks that differ: none
--> fig6c-on-correlation-falls: partially_reproduced; readings that differ: ['O3(b): squared amplitude: not_reproduced', "medication as in the paper's code: reproduced", 'matched set cut to the short recording: reproduced', "O8: code's trial order: not_reproduced"]; checks that differ: ['VEOG rule, ICA restart 1: reproduced', 'VEOG rule, ICA restart 2: reproduced']
/tmp/claude-1001/dev/out_e
#### c001   (0 s) #### c002 --   (0 s) #### c004 --   (0 s) #### c006   (0 s) #### c105 --   (5 s) #### c116   (0 s) #### c118 --   (10 s) #### c121 --   (10 s) #### c124 --   (10 s) #### c127 --   (10 s) #### r107 --   (19 s) 
Thu Dec 31 16:55:17 UTC 2026

real	1m7.015s
user	3m38.705s
sys	0m11.664s
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; sed -n '/#### c008/,/#### c036/p' out_a | grep -v "^sub-0.*  *\(PD\|CTL\)  *[0-9]" | cut -c1-330
```

```
#### c008
               group  standard presented  target presented  novel presented  standard kept  target kept  novel kept  bad_channels  epochs_rejected  ica_rank  removed_veog  removed_template   same  veog_r  median_sd  ica_steps
recording                                                                                                                                                                                                                        

ICA: largest remaining gradient 9.996859232574984e-05 (tolerance 1e-4); steps 50 to 186
Kept trials per complete recording: {'standard': (127, 139), 'target': (28, 30), 'novel': (27, 30)}
Bad channels per recording: median 2.0 range 0 5 | epochs rejected: median 5.0 range 0 10
The two blink rules remove the same components in 52 of 75 recordings
|r| of Fp1 and Fp2 with the VEOG, 1 to 20 Hz, median (90th percentile, highest) over recordings: {'before': '0.92 (0.99, 1.00)', 'veog': '0.08 (0.45, 0.90)', 'template': '0.07 (0.54, 0.89)', 'band': '0.07 (0.36, 0.77)', 'start1': '0.08 (0.44, 0.89)', 'start2': '0.08 (0.44, 0.87)'} | still above 0.5: {'before': 63, 'veog': 5, 'te
Raw amplitude, 0.1 to 99.9 percentile over recordings (stored numbers): [-439960.   46865.]
Medication by session, participants.tsv: Counter({'ON': 13, 'OFF': 12}) ON in session 1 or not
Files with identical content: 0
Age and sex agree between participants.tsv and the sheet: True True
Pair table and sheet agree (LED, years, UPDRS ON, UPDRS OFF, BDI, MMSE, NAART): [True, True, True, True, True, True, True]
  (0 s)
#### c009
standard: grand-mean N1 at 140 ms (-1.68); per recording median 142 ms, 5th to 95th percentile 120 to 165; lag to the grand mean, median 0 ms, |lag| > 40 ms in 7 of 75
target: grand-mean N1 at 140 ms (-2.07); per recording median 136 ms, 5th to 95th percentile 98 to 163; lag to the grand mean, median 2 ms, |lag| > 40 ms in 16 of 75
novel: grand-mean N1 at 128 ms (-0.83); per recording median 130 ms, 5th to 95th percentile 50 t
[... 117 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; sed -n '/#### c036/,$p' out_a | grep -v "all p<=.05 runs 300-3" | cut -c1-420; sed -n '/#### c105/,/#### c113/p' out_d | cut -c1-300
```

```
#### c036
[partially_reproduced] main: VEOG rule
    ON-CTL: significant 262-1500 ms +; all p<=.05 runs 262-1500 ms +, 126-208 ms +, 0-42 ms +, 78-110 ms +; largest mass 1928 (threshold 287, p = 0.002); 400-700 ms difference 1.51, t = 3.18
[partially_reproduced] O1(b): template rule
    ON-CTL: significant 250-1500 ms +; all p<=.05 runs 250-1500 ms +, 130-208 ms +, 0-42 ms +, 76-108 ms +; largest mass 1936 (threshold 274, p = 0.002); 400-700 ms difference 1.52, t = 3.14
    OFF-CTL: significant none; all p<=.05 runs 394-430 ms +, 298-330 ms +, 910-938 ms +, 132-158 ms +, 580-606 ms +, 700-722 ms +, 822-838 ms +, 522-536 ms +; largest mass 40 (threshold 244, p = 0.168); 400-700 ms difference 1.17, t = 1.98
[partially_reproduced] medication as in the paper's code
    ON-CTL: significant 252-1500 ms +; all p<=.05 runs 252-1500 ms +, 116-218 ms +, 0-42 ms +, 78-112 ms +; largest mass 1972 (threshold 293, p = 0.002); 400-700 ms difference 1.55, t = 3.24
    OFF-CTL: significant none; all p<=.05 runs 582-600 ms +, 916-930 ms +, 144-154 ms +, 310-320 ms +, 710-716 ms +; largest mass 20 (threshold 255, p = 0.245); 400-700 ms difference 1.11, t = 1.90
[partially_reproduced] cut recording left out
    ON-CTL: significant 278-1500 ms +; all p<=.05 runs 278-1500 ms +, 130-200 ms +, 0-42 ms +, 80-102 ms +; largest mass 1843 (threshold 248, p = 0.002); 400-700 ms difference 1.48, t = 3.04
main reading under the four further seeds:
  [partially_reproduced] seed + 1000
    ON-CTL: significant 262-1500 ms +; all p<=.05 runs 262-1500 ms +, 126-208 ms +, 0-42 ms +, 78-110 ms +; largest mass 1928 (threshold 233, p = 0.002); 400-700 ms difference 1.51, t = 3.18
  [partially_reproduced] seed + 2000
    ON-CTL: significant 262-1500 ms +; all p<=.05 runs 262-1500 ms +, 126-208 ms +, 0-42 ms +, 78-110 ms +; largest mass 1928 (threshold 230, p = 0.001); 400-700 ms difference 1.51, t = 3.18
  [partially_reproduced] seed + 3000
    ON-CTL: significant 262-1500 ms +; all p<=.05 runs 262-1500 ms
[... 241 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; sed -n '/#### c051/,$p' out_b | grep -v -E "^    (standard|target) (Fz|FCz|POz) .*significant none" | cut -c1-520
```

```
<persisted-output>
Output too large (30KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/85f365f4-e613-4b0b-b1c9-47c6c28ce252/tool-results/b471hcr0c.txt

Preview (first 2KB):
#### c051
[reproduced] main: VEOG rule
    novel FCz (n = 25): largest mass 22, threshold 199, p = 0.406; significant none
    change Fz (n = 24): largest mass 18, threshold 123, p = 0.588; significant none
    change Fz, Laplacian (n = 24): largest mass 0, threshold 309, p = 1.000; significant none
[reproduced] O1(b): template rule
    novel FCz (n = 25): largest mass 19, threshold 197, p = 0.432; significant none
    change Fz (n = 24): largest mass 0, threshold 117, p = 1.000; significant none
    change Fz, Laplacian (n = 24): largest mass 0, threshold 310, p = 1.000; significant none
[reproduced] medication as in the paper's code
    novel FCz (n = 25): largest mass 25, threshold 198, p = 0.373; significant none
    change Fz (n = 24): largest mass 94, threshold 126, p = 0.092; significant none
    change Fz, Laplacian (n = 24): largest mass 9, threshold 299, p = 0.335; significant none
[reproduced] cut recording kept for change
    novel FCz (n = 25): largest mass 22, threshold 199, p = 0.406; significant none
    change Fz (n = 25): largest mass 30, threshold 123, p = 0.432; significant none
[... 15 more lines not kept]
```

## Prompt

This session is being continued from a previous conversation that ran out of context. The summary below covers the earlier portion of the conversation.


Summary:
## 1. Primary Request and Intent
(User's task prompt, condensed but complete in its rules.) I am the **author** of reproduction attempt `cavanagh-2018-01` (entry `entries/cavanagh-2018`) in ` doing **author-revise round 1** in reply to the independent verifier's round-1 report `transcripts/cavanagh-2018/verifier-1-report.md`, following `docs/protocol.md` step 6 ("Hand over for verification") and the rules it refers to (protocol version `pilot-20`).
- For each point in the report: fix it or say why not. Add any output it asked for. Where it disagrees with an outcome, either change the outcome and say why, or keep it and record the disagreement. (Only "In round 2, no outcome may change" and needs `proposed`; this is round 1, so outcomes may change.)
- Re-run with `python tools/entry.py all entries/cavanagh-2018` and make every conclusion match the new numbers.
- Record the round under `verifications` in `attempts/cavanagh-2018-01.yaml`: for each claim, whether the verifier agreed, the outcome it would give, its reason in its own words (quote or closely paraphrase, add nothing), and what I changed in reply under `response`. (A round's `findings` review of `critical` findings is for round 2; the record has no critical findings at present.)
- Keep findings in their order; add new ones at the end.
- Do not commit or push (the workflow commits).
- Do not change a claim's statement, expected values or criterion in `claims/cavanagh-2018.yaml`. Missing method details come from the paper, citing the passage. If the verifier reports the claims file misreads the paper, add a question to `questions/cavanagh-2018.yaml`; the verifier found "no misreading that changes a test", so none is needed.
- Where an assumption is found unreasonable: adopt a better-supported choice, or block as `methods_underspecified`.
- Prose plain: **no em dashes, never the word "rather"**. YAML plain scalars must not contain ": ".
- Final message: a short report of what changed in the outcomes, what was added or corrected, and anything not done and why.
- Run every command in the foreground and wait; anything still running at the end is lost. Before a long command, time a subset.
- **Time:** run started 15:42 UTC, stopped at 20:42 UTC. At **19:57 UTC stop analysing and finish**. Check `date -u` between steps. Last clock seen: 16:55 UTC.

System-prompt rules that still apply: use they/them for people whose pronouns are not stated; keep user/project details private in outside requests; do not use the word-level em dashes etc. in deliverables; use `$TMPDIR` (= `/tmp/claude-1001`) for temp files; do not set `dangerouslyDisableSandbox` unless a sandbox failure is evident; run Python that reads untrusted downloads from a separate dir. Repeated **system** (not user) notices: make slow commands finish sooner, split independent parts to run in parallel in one tool call, keep checks to about a minute unless a longer run is needed for a reliable answer, still run every check, do not overload the machine, and look before deleting anything I did not create.

## 2. Key Technical Concepts
- EEG oddball pipeline: FASTER-style channel/epoch rejection, infomax ICA by Picard, blink removal (open detail O1: `veog` main rule, `template` alternative), ERPs, ITPC, cluster permutation tests, Laplacian, promax PCA, linear SVM leave-one-pair-out, feature removal.
- **Machine dependence found this session:** the executed copy the verifier saw (`executed/cavanagh-2018/`, run on another CPU) gives numbers different from the record and notebook text, and flips 4 outcomes against the record (fig2c-off, fig2c-frontal, fig6c-off to partial; fig6c-on to reproduced). Cause: OpenBLAS/numba/numpy pick kernels by CPU, rounding differs, and the ICA of a few recordings (e.g. sub-007_ses-01, sub-026_ses-02) ends in another solution. Tighter tolerance (1e-6) does not cure it; kernel pinning does.
- Outcome rule: outcome is the main reading under the claim's own seed; `seed_sensitive: true` if the five seeds (0, +1000..+4000) do not all agree; `assumed: true` if readings of the paper differ. The new "checks" (band-limited VEOG rule, two ICA restarts) are NOT readings of the paper; they are shown and mentioned but do not decide outcomes.
- Correlation readings: fig5c's criterion says "under one reading of each" (so best of Spearman/Pearson); fig6c's criteria only say the readings are each run and give no such rule, so the best supported (Spearman, used by Step3 with years diagnosed) decides, as an assumption. This must be explained in the notebook (c104 or c123/c125) and record (verifier problem 4).

## 3. Files and Code Sections
**Changed this session (all pre-existing files made by the earlier author run, not created by me now):**
- `entries/cavanagh-2018/oddball.py`: 
  - env block at the import top sets one thread plus `OPENBLAS_CORETYPE=Haswell`, `NUMBA_CPU_NAME=haswell`, `NUMBA_CPU_FEATURES=+avx2,+fma,+bmi,+bmi2`, `NPY_DISABLE_CPU_FEATURES=AVX512...` (needs AVX2);
  - `_pass` rewritten with vectorised numpy float32 (numba import removed here); `_ica(..., start=None)`; `infomax(x, restarts=0)` returns a list of (W, A, (it, grad)), restarts from random rotations seeded by `rng_for("fig2a-pd-ctl-change-differs", 1000*i, second=9)`, coarse fit on every 16th sample then every 2nd;
  - `_over3`, `blink_components(..., band=True)` returns ({"veog","template","band"}, dict(raw, band, template, rank)); `CHECKS = ["band","start1","start2"]`;
  - `process` adds P for band/start1/start2, `blink`, `same_band`, `eye` (SD and kurtosis of VEOG and Fp before/after), itpc "code" width only for `BLINK` rules; docstring explains checks.
- `entries/cavanagh-2018/oddball_stats.py`: the thread block replaced by `import oddball  # noqa ...`; `import os` removed.
- `entries/cavanagh-2018/reproduce_cavanagh_2018.ipynb` (edited by `$TMPDIR/dev/nb.py`, original saved at `$TMPDIR/dev/orig.ipynb`; do not re-run nb.py on the edited file). Cells have ids c000..c143. New: `r100` md + `r101` code (do removed components hold the blinks: table for recordings with raw r < 0.2, and Fp-VEOG correlation summary), `r102` md = **placeholder "TODO-BLINK" to be written**, `r103` md + `r104` code (prints the cited lines of the paper's scripts), `r105` (after c095: chance rate of the fig3d criterion, 2000 shuffles), `r106` (after c113: paired bootstrap of ON minus OFF, 100 further draws), `r107` (after c127: fig6c bootstrap, 100 further draws, share of rising accuracy). Edited: c006 (`CHECK` dict, `CHECKED`, `judge(..., checks=CHECK)`), c027 (sheet columns, counts if they were of the second visit, all patients together), c077, c098 (`match(..., limit=1000)`, plus a print without the latency limit), c105 (SPEC for checks, `CLASS_CHECK`, `many_draws`, `shares`, `rho_boot`, `interval`, `idx`), c107/c110/c113/c118/c121/c124/c127 (checks passed; `grows`/`falls` helpers), c131 (adds "check, VEOG rule at 1 to 20 Hz (20 repeats)" and CHECKED in judge7), c142 (compact final printing incl. checks that differ).
- **Not yet changed:** all conclusion markdown cells, summary cells c141/c143, c005, c010, `attempts/cavanagh-2018-01.yaml`, `entries/cavanagh-2018/README.md`, `entries/cavanagh-2018/entry.yaml` (runtime_minutes 28).

**Read:** the verifier report, docs/protocol.md, claims file, the attempt record (35 outcomes, 14 findings, none critical), the old executed notebook, and the paper's scripts and tables (copied to `$TMPDIR/code/`). Facts from the scripts:
- APPLE_PDDys correlates components with the raw VEOG (same as our rule; VEOG not baseline-corrected in Step1 either), `zscore>3` else the maximum.
- Step2 removes by number: default component 1, with [1,2], [1,2,3] and others up to 5 or number 18 for named people, and none for 808 session 1.
- Step3 plots tertile 1 minus tertile 3 in the Figure 2 curves and correlates first minus last with Yrs Dx by Spearman.
- Step7 FactorKeep=10.
- PDDys_4BIDS.xlsx holds one pair of target counts per person, in columns right after "1st Visit Meds Status", with no visit label and no cell comment about it.

**Dev tools in `$TMPDIR/dev`:** `cache.py` (preprocess recordings into `$TMPDIR/raw/rec_<rec>.pkl`; all 75 done with the current helper), `run.py` (run chosen notebook cells on the cache), `go.sh` (parallel groups: `bash $TMPDIR/dev/go.sh name cellids ...`), outputs `$TMPDIR/dev/out_a` to `out_e` (current results with all numbers, except Figure 7). Python: `executed/cavanagh-2018/.venv/bin/python`.

## 4. Errors and fixes
- `prof.py` numba dtype error: fixed with a float32 identity (dev script only).
- First dev runs of notebook cells failed with many NameError/TypeError because my runner's variables `s`, `g`, `D` clashed with the notebook's names; fixed by renaming. The later runs had no errors.
- Preprocessing with restarts was too slow (90 to 140 s per recording, 4 in parallel); `_pass` rewrite is 6.6 times faster, and the band filter is skipped for restarts.

## 5. Problem Solving: checks run and results
- Kernel test on 6 recordings (host vs Prescott kernels; tol 1e-4 and 1e-6): largest cleaned novel ERP difference at Fz about 0.6 in sub-007_ses-01, 0.08 in sub-026_ses-02, near 0 to 0.035 in the others; tolerance alone changes at most 0.008. Pinned Haswell gives the same iteration counts as this machine.
- New `_pass` vs old on synthetic data: gradients differ by at most 3e-8, loss by 6e-6. PASS.
- Full preprocessing of 75 recordings with the final helper: all 75 done, no errors, about 28 min including download, about 1.6 GB per worker. (Estimate for the whole notebook: about 45 min; must be under 60.)
- Some recordings have almost no correlation of Fp1/Fp2 with the VEOG even before removal (sub-002_ses-02 0.00, sub-007_ses-01 0.11): possible new data finding (VEOG channel does not record the blinks); r101 output in `out_a` gives the list. Check it before writing.
- Dev run of all claims except Table 1, UPDRS, levodopa (unchanged) and Figure 7 (not run yet) with the final code. Outcomes, readings that differ (R), checks that differ (C):
  - target-counts partial; fig1-standard partial; fig1-novel reproduced
  - fig1-topography partial (R: template reproduced; C: band reproduced)
  - p3a-trend reproduced; p3a-highpass partial; no-on-off reproduced; fig2a-controls not_reproduced; fig2a-on partial
  - fig2a-pd-ctl not_reproduced (R: template partial; C: restart 1 partial)
  - fig2b reproduced
  - fig2c-off not_reproduced (R: template and medication label partial; C: band and restart 1 partial)
  - fig2c-on reproduced
  - fig2c-frontal not_reproduced (R: template and medication label partial; C: band and restart 1 partial)
  - habituation-novel-only reproduced (R: template not_reproduced; C: restarts 1 and 2 not_reproduced)
  - fig3a, fig3b-controls, fig3b-pd reproduced; fig3c reproduced (R: template and medication label partial); fig3d reproduced
  - fig4ab reproduced; fig4c reproduced (R: template partial)
  - fig5b reproduced; fig5a partial; fig5c reproduced (R: O1(b)+O3(b) partial; C: band not_reproduced)
  - fig6b-tertiles reproduced (R: O7(b), O7(c) partial)
  - fig6b-accuracy reproduced (R: squared amplitude partial, so `assumed: true` is now needed; C: band partial)
  - fig6c-off reproduced (R: squared amplitude and O1(b)+O3(b) partial, code's trial order not_reproduced)
  - fig6c-on partial (R: squared amplitude and code's order not_reproduced, medication label and strict matching reproduced; C: both restarts reproduced)
  These equal the outcomes now in the record. The verifier, on the other machine's numbers, gave **partial** for fig2c-off-habituation-years-dx, fig2c-off-correlation-frontal-midline and fig6c-off-correlation-grows; it agreed with the record's outcome on the other 32 (including fig6c-on partial).
- Not yet run: Figure 7 cells (c131 to c139, about 14 min) with the new code, `tools/entry.py check/all`, any repository tests.

## 6. All user messages
- One user message: the task prompt summarised in section 1 (with context: branch `attempt/cavanagh-2018`, main branch `main`; commit/PR attribution lines apply only if committing, and the task says "Do not commit or push: the workflow commits your changes."). No later user messages. No other security constraints were stated by the user.

## 7. Pending Tasks
1. Read `$TMPDIR/dev/out_a` to `out_e` for numbers; run Figure 7 cells once (dev or in the clean run).
2. Rewrite all conclusion cells to the new numbers, and:
   - r102 text (blinks); c005 (add the checks; the claims file lists rule (a) first and was written before the data were opened; do not claim more than can be shown on "fixed before any result was seen", verifier section C);
   - c010: N1 text (138/140/128) and median VEOG correlation (0.26) must match the printed output (verifier problem 10);
   - fig2/fig4c text: "reproduced" means only that a difference exists, in the direction opposite to the paper; more years go with a larger drop in the last third (problem 2);
   - fig5c weak evidence and bootstrap, fig6c seeds/bootstrap/correlation rule (3, 4, 5); fig7 instability (7); target counts assumed to be of the first visit, partial rule is the author's own (8; set `assumed: true`, since the second-visit assignment would change the outcome); fig3d chance rate (9); PCA 1000 ms limit stated with the no-limit result (11); accuracies after removal are optimistic (12); trial counts 27 to 29 against 23 to 29 suggest lighter rejection (13); medication label (6);
   - summary c141 table and text, c143 differences.
3. Run `python tools/entry.py all entries/cavanagh-2018` (about 45 min; start early enough to finish before 19:57), confirm all text matches the executed copy, and check run time under 60 min.
4. Update the record: outcomes' notes, measured, deviations (kernel pinning, checks, count visit assumption, medication), `assumed`/`seed_sensitive` flags, findings (update existing ones such as the counts of claims affected by blink rule and label; append new ones at the end, e.g. VEOG not recording blinks if confirmed, target-count visit not stated), and `verifications` round 1 for every claim with `agrees`, outcome, reason, `response`; look at `attempts/cavanagh-2021-01.yaml` or `cavanagh-2019-01.yaml` and `schemas/` for the format. State that the verifier's three disagreements came from a run on another processor, and how each was settled.
5. Update README table (assumption/seed marks, run time) and `runtime_minutes` in entry.yaml.
6. Run `python tools/entry.py check entries/cavanagh-2018` and any record/schema checks; grep prose for em dashes, "rather", and ": " in plain scalars.
7. Final short report.

## 8. Current Work
The helper and notebook code edits are finished and every section except Figure 7 has run without errors on the cached recordings (last finished 16:55 UTC). The per-claim outcome lines are listed above; the detailed numbers have not been read yet. The conclusion text, record and README still hold the old numbers.

## 9. Optional Next Step
Read the numbers in `$TMPDIR/dev/out_a` to `out_e` (r101, r104, c027, r105, r106, r107 first), then start the clean run or the Figure 7 cells while writing the conclusions, in line with the user's request: "Re-run the entry with `python tools/entry.py all entries/cavanagh-2018` and make every conclusion match the new numbers."

If you need specific details from before compaction (like exact code snippets, error messages, or content you generated), read the full transcript at: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/85f365f4-e613-4b0b-b1c9-47c6c28ce252.jsonl
Continue the conversation from where it left off without asking the user any further questions. Resume directly — do not acknowledge the summary, do not recap what was happening, do not preface with "I'll continue" or similar. Pick up the last task as if the break never happened.

The messages after this summary are the most recent messages from before compaction, kept verbatim. The summary was written without seeing them, so something it says has not happened yet may already have happened in them.

**Agent calls Bash**

```bash
date -u; cd $TMPDIR/dev; cat go.sh; F="grep -v -E"; sed -n '/#### c051/,$p' out_b | grep -E "main|largest|-->|O1|medication|cut|seed|checks|VEOG|\[" | grep -v -E "seed \+|^    (standard|target) " | cut -c1-260 | head -150
```

```
Thu Dec 31 16:56:26 UTC 2026
O=$TMPDIR/dev; PY=executed/cavanagh-2018/.venv/bin/python
while [ $# -gt 0 ]; do $PY $O/run.py $2 > $O/out_$1 2>&1 & L="$L $O/out_$1"; shift 2; done; wait
grep -h -A3 "Error:" $L | sort | uniq -c | head; grep -h "^-->" $L; for f in $L; do echo $f; grep -A0 -E "^####|^  \([0-9]+ s\)" $f | tr '\n' ' '; echo; done; date -u
[reproduced] main: VEOG rule
    novel FCz (n = 25): largest mass 22, threshold 199, p = 0.406; significant none
    change Fz (n = 24): largest mass 18, threshold 123, p = 0.588; significant none
    change Fz, Laplacian (n = 24): largest mass 0, threshold 309, p = 1.000; significant none
[reproduced] O1(b): template rule
    novel FCz (n = 25): largest mass 19, threshold 197, p = 0.432; significant none
    change Fz (n = 24): largest mass 0, threshold 117, p = 1.000; significant none
    change Fz, Laplacian (n = 24): largest mass 0, threshold 310, p = 1.000; significant none
[reproduced] medication as in the paper's code
    novel FCz (n = 25): largest mass 25, threshold 198, p = 0.373; significant none
    change Fz (n = 24): largest mass 94, threshold 126, p = 0.092; significant none
    change Fz, Laplacian (n = 24): largest mass 9, threshold 299, p = 0.335; significant none
[reproduced] cut recording kept for change
    novel FCz (n = 25): largest mass 22, threshold 199, p = 0.406; significant none
    change Fz (n = 25): largest mass 30, threshold 123, p = 0.432; significant none
    change Fz, Laplacian (n = 25): largest mass 0, threshold 310, p = 1.000; significant none
[... 135 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; bash go.sh fig7 c105 c131 c133 c134 c136 c137 c139 2>&1 | tail -5; ls -la out_*; sed -n '/#### c131/,$p' out_fig7* 2>/dev/null | cut -c1-330 | head -150; date -u
```

```
/tmp/claude-1001/dev/out_c134

/tmp/claude-1001/dev/out_c137

Thu Dec 31 16:56:27 UTC 2026
-rw-r--r-- 1 runner runner 63936 Dec 31 16:50 out_a
-rw-r--r-- 1 runner runner 54742 Dec 31 16:50 out_b
-rw-r--r-- 1 runner runner 48604 Dec 31 16:54 out_c
-rw-r--r-- 1 runner runner    82 Dec 31 16:56 out_c131
-rw-r--r-- 1 runner runner    82 Dec 31 16:56 out_c134
-rw-r--r-- 1 runner runner    82 Dec 31 16:56 out_c137
-rw-r--r-- 1 runner runner 36728 Dec 31 16:52 out_d
-rw-r--r-- 1 runner runner 30285 Dec 31 16:55 out_e
-rw-r--r-- 1 runner runner    82 Dec 31 16:56 out_fig7
Thu Dec 31 16:56:27 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; cat out_fig7; cat run.py; cd  python3 - <<'E'
import json
nb=json.load(open('entries/cavanagh-2018/reproduce_cavanagh_2018.ipynb'))
for c in nb['cells']:
    s=''.join(c['source'])
    if c['cell_type']=='markdown': print('=====',c['id']);print(s)
    else: print('== code',c['id'],len(s))
E
```

```
<persisted-output>
Output too large (54.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/85f365f4-e613-4b0b-b1c9-47c6c28ce252/tool-results/b89bsofr5.txt

Preview (first 2KB):
go.sh: line 2: executed/cavanagh-2018/.venv/bin/python: No such file or directory
import sys,os,json,pickle,hashlib,glob,time,traceback
sys.path.insert(0,'entries/cavanagh-2018'); D=os.environ['TMPDIR']+'/raw/'
import oddball as o
os.environ['MPLBACKEND']='Agg'; _keep=1
of=o.fetch
def fetch(u,tries=5,D=D,of=of):
    p=D+hashlib.md5(u.encode()).hexdigest()
    if not os.path.exists(p): open(p+str(os.getpid()),'wb').write(of(u)); os.replace(p+str(os.getpid()),p)
    return open(p,'rb').read()
o.fetch=fetch; o.snapshot_files=lambda D=D:pickle.load(open(D+'files.pkl','rb'))
o.process_all=lambda files,stems,pos,D=D:[pickle.load(open(D+'rec_'+s.split('/')[-1][:14]+'.pkl','rb')) for s in stems]
nb=json.load(open('entries/cavanagh-2018/reproduce_cavanagh_2018.ipynb'))
cells=[(c['id'],''.join(c['source'])) for c in nb['cells'] if c['cell_type']=='code']
base=['c001','c002','c004','c006']; want=base+sys.argv[1].split(',')
import __main__
[... 16 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat transcripts/cavanagh-2018/verifier-1-report.md
```

```
**Verifier report, round 1: doi:10.1016/j.clinph.2017.11.023, ds003490 v1.1.0**

I read the notebook, both helper modules, the claims file and the paper. I ran the helpers on synthetic data and queried the archive's file list and README. Outcomes are for the main reading (VEOG rule, `participants.tsv` labels) unless stated.

## A. Outcomes

| Claim | My outcome | Reason |
|---|---|---|
| table1-groups-matched | reproduced | No measure differs (smallest p = 0.20) and there are 16 men per group. Mean ages are 69.68 and 69.32 (cell 24). |
| target-counts-accurate | partially_reproduced | ON is 100% and OFF 91.7%. CTL is 95.8% because of one entry of 75, and one control has no count (cell 26). |
| updrs-no-medication-change | reproduced | t(24) = -1.02, p = 0.32; means 23.36 and 24.80, as printed in the paper. |
| years-dx-levodopa-dose | reproduced | Pearson r = 0.596, p = 0.0017. |
| fig1-standard-enhanced-in-pd | partially_reproduced | ON-CTL has a cluster at 262-1500 ms. OFF-CTL has none (largest mass 32, threshold 242), under every reading and seed. |
| fig1-novel-enhanced-on | reproduced | ON has clusters at 130-296 and 1050-1500 ms. OFF has none, but its difference has the same sign (1.34). |
| fig1-topography-frontal-midline | partially_reproduced | The difference is positive at both sites in 6 of 6 contrasts. No OFF contrast is significant at Fz or FCz (best p = 0.058). |
| p3a-trend-larger-in-pd | reproduced | ON t = 1.62, OFF t = 1.00; both positive and not significant. |
| p3a-highpass-1hz-reverses-trend | partially_reproduced | Both t values fall (0.37 and 0.65) but stay positive, so there is no reversal. |
| no-on-off-eeg-differences | reproduced | None of the five contrasts has a significant cluster under any reading or seed. |
| fig2a-controls-habituate | not_reproduced | No significant cluster. The 400-700 ms change is +0.80, p = 0.18, opposite to the described decline. |
| fig2a-on-sensitization | partially_reproduced | There is a significant cluster a
[... 86 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; sed -n '/fig2b-lap/,$p' out_b | cut -c1-400 | head -20; grep -n "####" out_b out_c out_d out_e | tr '\n' ' '
```

```
--> fig2b-laplacian-frontal-midline: reproduced; readings that differ: none; checks that differ: none
  (1 s)
#### c068
[not_reproduced] main: VEOG rule
    (a) first minus last: rho = 0.39, p = 0.054 (n = 25); without the outlier (20 years) rho = 0.32, p = 0.132
    (b) last minus first: rho = -0.39, p = 0.054 (n = 25); without the outlier (20 years) rho = -0.32, p = 0.132
[partially_reproduced] O1(b): template rule
    (a) first minus last: rho = 0.41, p = 0.044 (n = 25); without the outlier (20 years) rho = 0.33, p = 0.110
    (b) last minus first: rho = -0.41, p = 0.044 (n = 25); without the outlier (20 years) rho = -0.33, p = 0.110
[partially_reproduced] medication as in the paper's code
    (a) first minus last: rho = 0.40, p = 0.049 (n = 25); without the outlier (20 years) rho = 0.32, p = 0.130
    (b) last minus first: rho = -0.40, p = 0.049 (n = 25); without the outlier (20 years) rho = -0.32, p = 0.130
[not_reproduced] cut recording kept for change
    (a) first minus last: rho = 0.39, p = 0.054 (n = 25); without the outlier (20 years) rho = 0.32, p = 0.132
    (b) last minus first: rho = -0.39, p = 0.054 (n = 25); without the outlier (20 years) rho = -0.32, p = 0.132
checks (not readings of the paper):
  [partially_reproduced] VEOG rule at 1 to 20 Hz
    (a) first minus last: rho = 0.40, p = 0.048 (n = 25); without the outlier (20 years) rho = 0.33, p = 0.118
    (b) last minus first: rho = -0.40, p = 0.048 (n = 25); without the outlier (20 years) rho = -0.33, p = 0.118
  [partially_reproduced] VEOG rule, ICA restart 1
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
cd  bash $TMPDIR/dev/go.sh fig7 c105,c131,c133,c134,c136,c137,c139 2>&1 | tail -30; sed -n '/#### c131/,$p' $TMPDIR/dev/out_fig7 | cut -c1-360
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; sed -n '199,300p;326,500p' out_b | cut -c1-420 | grep -v "seed +"
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; sed -n '95,400p' out_c | cut -c1-420
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; sed -n '167,400p' out_d | cut -c1-420
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; sed -n '95,400p' out_e | cut -c1-420
```

**Agent calls Bash**

```bash
cat /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/85f365f4-e613-4b0b-b1c9-47c6c28ce252/tool-results/b89bsofr5.txt | sed -n '25,$p'
```

**Agent calls Bash**

```bash
cd  cat attempts/cavanagh-2018-01.yaml
```

```
--> fig7-about-thirty-features: reproduced; sensitive to the seed: True; readings that differ: ['O1(b) and O3(b) (20 repeats): partially_reproduced', "medication as in the paper's code (20 repeats): not_reproduced", "O8: code's trial order (20 repeats): partially_reproduced"]; checks that differ: none
--> fig7-delta-most-discriminating: reproduced; sensitive to the seed: False; readings that differ: ['O3(b): squared amplitude (20 repeats): partially_reproduced', 'O1(b) and O3(b) (20 repeats): partially_reproduced', "medication as in the paper's code (20 repeats): partially_reproduced", 'matched set cut to the short recording (20 repeats): partially_reproduced']; checks that differ: ['VEOG rule at 1 to 20 Hz (20 repeats): partially_reproduced']
--> fig7-midline-features: partially_reproduced; sensitive to the seed: True; readings that differ: ['O3(b): squared amplitude (20 repeats): reproduced', 'O1(b): template rule (20 repeats): reproduced', 'matched set cut to the short recording (20 repeats): reproduced']; checks that differ: none
/tmp/claude-1001/dev/out_fig7
#### c001   (0 s) #### c002 --   (0 s) #### c004 --   (0 s) #### c006   (0 s) #### c105 --   (5 s) #### c131 --   (1180 s) #### c133 --   (0 s) #### c136 --   (0 s) #### c139 --   (0 s) 
Thu Dec 31 17:16:25 UTC 2026
#### c131
14 settings x 4 contrasts x 50 or 20 repeats x 3000 features in 19.7 min
  (1180 s)
#### c133
[reproduced] main: VEOG rule, amplitude
    (b) median over all repeats 29.5 (1.0% of 3000); (a) OFF-CTL, all novel trials: 23.0 (quartiles 16 to 31), accuracy 84% with all, median 84% after; ON-CTL, all novel trials: 34.5 (quartiles 25 to 46), accuracy 66% with all, median 74% after; OFF-CTL, last third: 28.5 (quartiles 22 to 36), accuracy 82% with all, median 82% after; ON-CTL, last third: 33.0 
[not_reproduced] seed + 1000
    (b) median over all repeats 24.0 (0.8% of 3000); (a) OFF-CTL, all novel trials: 20.0 (quartiles 14 to 27), accuracy 82% with all, median 83% after; ON-CTL, all novel 
[... 205 more lines not kept]
```

```
#### c056
share of 400 simulated groups without a change that get a significant cluster: {'code': '6.8%', 'pairs': '6.0%'} (nominal 5%)
  (11 s)
#### c059
[partially_reproduced] main: VEOG rule
    ON (n = 24), last minus first third: significant 650-826 ms -; all p<=.05 runs 650-826 ms -, 582-612 ms -, 870-892 ms -; largest mass 282 (threshold 134, p = 0.009); mean 700-900 ms -1.93, t = -2.96, p = 0.007
[partially_reproduced] O1(b): template rule
    ON (n = 24), last minus first third: significant 654-826 ms -; all p<=.05 runs 654-826 ms -, 868-896 ms -; largest mass 240 (threshold 117, p = 0.012); mean 700-900 ms -1.71, t = -2.73, p = 0.012
[partially_reproduced] medication as in the paper's code
    ON (n = 24), last minus first third: significant 648-840 ms -; all p<=.05 runs 648-840 ms -, 576-614 ms -, 862-898 ms -; largest mass 314 (threshold 140, p = 0.009); mean 700-900 ms -2.22, t = -3.15, p = 0.005
[partially_reproduced] cut recording kept for change
    ON (n = 25), last minus first third: significant 648-838 ms -; all p<=.05 runs 648-838 ms -, 576-616 ms -, 860-898 ms -; largest mass 318 (threshold 130, p = 0.008); mean 700-900 ms -2.10, t = -3.24, p = 0.003
main reading under the four further seeds:
    ON (n = 24), last minus first third: significant 650-826 ms -; all p<=.05 runs 650-826 ms -, 582-612 ms -, 870-892 ms -; largest mass 282 (threshold 130, p = 0.010); mean 700-900 ms -1.93, t = -2.96, p = 0.007
    ON (n = 24), last minus first third: significant 650-826 ms -; all p<=.05 runs 650-826 ms -, 582-612 ms -, 870-892 ms -; largest mass 282 (threshold 131, p = 0.011); mean 700-900 ms -1.93, t = -2.96, p = 0.007
    ON (n = 24), last minus first third: significant 650-826 ms -; all p<=.05 runs 650-826 ms -, 582-612 ms -, 870-892 ms -; largest mass 282 (threshold 125, p = 0.009); mean 700-900 ms -1.93, t = -2.96, p = 0.007
    ON (n = 24), last minus first third: significant 650-826 ms -; all p<=.05 runs 650-826 ms -, 582-612 ms -, 870-892 ms -; 
[... 245 more lines not kept]
```

```
<persisted-output>
Output too large (37.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/85f365f4-e613-4b0b-b1c9-47c6c28ce252/tool-results/b2zfjfk20.txt

Preview (first 2KB):
#### c081
[reproduced] main: VEOG rule
    maximum 0.483 at 2.41 Hz, 348 ms; largest value in 2-4 Hz 0.483, time-average there 0.305; map from 0.109 to 0.483
[reproduced] O1(b): template rule
    maximum 0.481 at 2.61 Hz, 336 ms; largest value in 2-4 Hz 0.481, time-average there 0.305; map from 0.111 to 0.481
[reproduced] medication as in the paper's code
    maximum 0.483 at 2.41 Hz, 348 ms; largest value in 2-4 Hz 0.483, time-average there 0.305; map from 0.109 to 0.483
[reproduced] cut recording left out
    maximum 0.483 at 2.41 Hz, 348 ms; largest value in 2-4 Hz 0.483, time-average there 0.305; map from 0.109 to 0.483
checks (not readings of the paper):
  [reproduced] VEOG rule at 1 to 20 Hz
    maximum 0.481 at 2.61 Hz, 340 ms; largest value in 2-4 Hz 0.481, time-average there 0.305; map from 0.114 to 0.481
  [reproduced] VEOG rule, ICA restart 1
    maximum 0.487 at 2.41 Hz, 348 ms; largest value in 2-4 Hz 0.487, time-average there 0.305; map from 0.107 to 0.487
  [reproduced] VEOG rule, ICA restart 2
    maximum 0.483 at 2.41 Hz, 348 ms; largest value in 2-4 Hz 0.483, time-average there 0.304; map from 0.108 to 0.483
[... 12 more lines not kept]
```

```
#### c113
[reproduced] main: VEOG rule, amplitude
    Spearman (a): reproduced
    Spearman (b): reproduced
        Spearman: ON standard 0.39 (p = 0.054), ON target 0.25 (p = 0.220), ON novel 0.43 (p = 0.033), OFF standard 0.31 (p = 0.127), OFF target 0.34 (p = 0.092), OFF novel 0.23 (p = 0.271)
        without the patient with most years: ON standard 0.49 (0.015), ON target 0.28 (0.188), ON novel 0.44 (0.032), OFF standard 0.30 (0.148), OFF target 0.30 (0.157), OFF novel 0.30 (0.153)
        signed score, positive = PD: ON standard 0.07 (0.736), ON target -0.03 (0.876), ON novel 0.10 (0.648), OFF standard 0.09 (0.667), OFF target 0.19 (0.358), OFF novel 0.22 (0.297)
    Pearson (a): not_reproduced
    Pearson (b): not_reproduced
        Pearson: ON standard 0.14 (p = 0.503), ON target 0.15 (p = 0.466), ON novel 0.30 (p = 0.149), OFF standard 0.33 (p = 0.110), OFF target 0.30 (p = 0.150), OFF novel 0.11 (p = 0.605)
        without the patient with most years: ON standard 0.45 (0.029), ON target 0.33 (0.119), ON novel 0.42 (0.042), OFF standard 0.37 (0.079), OFF target 0.35 (0.090), OFF novel 0.30 (0.152)
        signed score, positive = PD: ON standard 0.04 (0.854), ON target -0.08 (0.688), ON novel 0.11 (0.588), OFF standard -0.15 (0.469), OFF target -0.01 (0.977), OFF novel -0.06 (0.789)
[reproduced] O3(b): squared amplitude
    Spearman (a): not_reproduced
    Spearman (b): reproduced
        Spearman: ON standard 0.52 (p = 0.008), ON target 0.17 (p = 0.403), ON novel 0.36 (p = 0.080), OFF standard 0.39 (p = 0.054), OFF target 0.17 (p = 0.424), OFF novel 0.16 (p = 0.453)
        without the patient with most years: ON standard 0.48 (0.017), ON target 0.21 (0.323), ON novel 0.28 (0.187), OFF standard 0.31 (0.141), OFF target 0.14 (0.499), OFF novel 0.05 (0.833)
        signed score, positive = PD: ON standard 0.22 (0.290), ON target 0.08 (0.709), ON novel 0.04 (0.852), OFF standard 0.33 (0.103), OFF target 0.13 (0.533), OFF novel 0.22 (0.291)
    Pearson (a): par
[... 149 more lines not kept]
```

```
#### c105
FFT coefficients: 1.32 Hz apart; numbers 1 to 50 are 0 to 64.5 Hz, those from number 40 on lie past the 50 Hz Nyquist limit and mirror lower ones
coefficient 40 equals coefficient 38 (mirror): True
trials per condition after matching: {27: 1, 28: 13, 29: 11} (paper: 23 to 29, mode 28)
  (5 s)
#### c116
  (0 s)
#### c118
[reproduced] main: VEOG rule, amplitude
    ON: all 68, first 65, middle 67, last 54, difference 38; OFF: all 80, first 64, middle 76, last 80, difference 42; mean: all 74, first 64, middle 71, last 67, difference 40; thirds below all True; difference below each third True
[reproduced] O3(b): squared amplitude
    ON: all 64, first 60, middle 67, last 56, difference 38; OFF: all 82, first 68, middle 76, last 78, difference 58; mean: all 73, first 64, middle 71, last 67, difference 48; thirds below all True; difference below each third True
[reproduced] O1(b): template rule
    ON: all 66, first 62, middle 67, last 58, difference 42; OFF: all 84, first 68, middle 72, last 82, difference 46; mean: all 75, first 65, middle 69, last 70, difference 44; thirds below all True; difference below each third True
[reproduced] O1(b) and O3(b)
    ON: all 66, first 65, middle 62, last 54, difference 48; OFF: all 82, first 68, middle 72, last 76, difference 60; mean: all 74, first 66, middle 67, last 65, difference 54; thirds below all True; difference below each third True
[reproduced] medication as in the paper's code
    ON: all 68, first 62, middle 69, last 54, difference 38; OFF: all 82, first 66, middle 72, last 80, difference 52; mean: all 75, first 64, middle 70, last 67, difference 45; thirds below all True; difference below each third True
[reproduced] cut recording left out
    ON: all 67, first 65, middle 67, last 54, difference 38; OFF: all 80, first 64, middle 76, last 80, difference 42; mean: all 73, first 64, middle 71, last 67, difference 40; thirds below all True; difference below each third True
[... 187 more lines not kept]
```

```
<persisted-output>
Output too large (52.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/85f365f4-e613-4b0b-b1c9-47c6c28ce252/tool-results/bj2bxmczz.txt

Preview (first 2KB):
# Reproducing Cavanagh et al. (2018) from OpenNeuro ds003490

Paper. Cavanagh JF, Kumar P, Mueller AA, Richardson SP, Mueen A (2018). Diminished EEG habituation to novel events effectively classifies Parkinson's patients. *Clinical Neurophysiology*, [doi:10.1016/j.clinph.2017.11.023](https://doi.org/10.1016/j.clinph.2017.11.023).

Dataset. [OpenNeuro ds003490](https://openneuro.org/datasets/ds003490/versions/1.1.0), snapshot 1.1.0, [doi:10.18112/openneuro.ds003490.v1.1.0](https://doi.org/10.18112/openneuro.ds003490.v1.1.0). The paper predates the archive and cites no version, so the published snapshot given for this attempt is pinned. Files are read at the addresses this snapshot gives, into memory.

Claims file. `claims/cavanagh-2018.yaml`, written from the accepted author manuscript in PubMed Central (PMC5999543) and from the scripts the paper links, before anyone analysed these data. It names shared methods by the letters A to G and open details as O1 to O9, and this notebook uses the same names. Every claim can be tested on this dataset, and none is blocked.

Data. 25 people with Parkinson's disease (PD), each recorded ON and OFF medication, and 25 controls (CTL), 75 recordings of an auditory oddball task with standard, target and novel sounds.

| Claim | Finding | Where in the paper | Status |
|---|---|---|---|
| `table1-groups-matched` | Groups matched in sex, age, education, MMSE, NAART and BDI | Table 1; Methods, Experimental Design, paragraph 2 | tested |
| `target-counts-accurate` | Target counts within one: ON and CTL 100%, OFF 92% | Results, paragraph 1 | tested |
| `updrs-no-medication-change` | UPDRS does not differ between ON and OFF | Results, paragraph 1; Table 1, rows UPDRS ON and UPDRS OFF | tested |
| `years-dx-levod
[... 2 more lines not kept]
```

```
<persisted-output>
Output too large (64.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/85f365f4-e613-4b0b-b1c9-47c6c28ce252/tool-results/bqn2ys86s.txt

Preview (first 2KB):
schema_version: 3
id: cavanagh-2018-01
datasets:
- archive: openneuro
  id: ds003490
  version: 1.1.0
  doi: 10.18112/openneuro.ds003490.v1.1.0
  relation: primary
paper: doi:10.1016/j.clinph.2017.11.023
date: 2026-12-31
entry: cavanagh-2018
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 38 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/85f365f4-e613-4b0b-b1c9-47c6c28ce252/tool-results/bj2bxmczz.txt"
}
```

```
1	# Reproducing Cavanagh et al. (2018) from OpenNeuro ds003490
2	
3	Paper. Cavanagh JF, Kumar P, Mueller AA, Richardson SP, Mueen A (2018). Diminished EEG habituation to novel events effectively classifies Parkinson's patients. *Clinical Neurophysiology*, [doi:10.1016/j.clinph.2017.11.023](https://doi.org/10.1016/j.clinph.2017.11.023).
4	
5	Dataset. [OpenNeuro ds003490](https://openneuro.org/datasets/ds003490/versions/1.1.0), snapshot 1.1.0, [doi:10.18112/openneuro.ds003490.v1.1.0](https://doi.org/10.18112/openneuro.ds003490.v1.1.0). The paper predates the archive and cites no version, so the published snapshot given for this attempt is pinned. Files are read at the addresses this snapshot gives, into memory.
6	
7	Claims file. `claims/cavanagh-2018.yaml`, written from the accepted author manuscript in PubMed Central (PMC5999543) and from the scripts the paper links, before anyone analysed these data. It names shared methods by the letters A to G and open details as O1 to O9, and this notebook uses the same names. Every claim can be tested on this dataset, and none is blocked.
8	
9	Data. 25 people with Parkinson's disease (PD), each recorded ON and OFF medication, and 25 controls (CTL), 75 recordings of an auditory oddball task with standard, target and novel sounds.
10	
11	| Claim | Finding | Where in the paper | Status |
12	|---|---|---|---|
13	| `table1-groups-matched` | Groups matched in sex, age, education, MMSE, NAART and BDI | Table 1; Methods, Experimental Design, paragraph 2 | tested |
14	| `target-counts-accurate` | Target counts within one: ON and CTL 100%, OFF 92% | Results, paragraph 1 | tested |
15	| `updrs-no-medication-change` | UPDRS does not differ between ON and OFF | Results, paragraph 1; Table 1, rows UPDRS ON and UPDRS OFF | tested |
16	| `years-dx-levodopa-dose` | Years since diagnosis correlate with levodopa dose | Results, paragraph 1 | tested |
17	| `fig1-standard-enhanced-in-pd` | Late standard ERP larger in PD, ON and OFF | Results, ERPs, 
[... 639 more lines not kept]
```

**Agent calls Bash**

```bash
cd  nproc; python3 - <<'E'
import json
nb=json.load(open('entries/cavanagh-2018/reproduce_cavanagh_2018.ipynb'))
for c in nb['cells']:
    if c['id'] in('c131','c008','c006','c142','r105'): print('=====',c['id']);print(''.join(c['source']))
E
grep -n "def drop_features\|def removal\|def .*feature" -A45 entries/cavanagh-2018/oddball_stats.py | head -120; grep -n "def process_all" -A25 entries/cavanagh-2018/oddball.py
```

```
4
===== c006
# Rows are the 25 pairs in the order of the paper's table IMPORT_ME.xlsx
sub_of = {int(r.Original_ID): r.participant_id for r in people.itertuples()}
session_on = {int(r.Original_ID): (1 if r.sess1_Med == "ON" else 2) for r in people.itertuples() if r.Group == "PD"}
session_on_code = {int(p): int(se) for p, se, on in onoff if on == 1}
PD, CTL = pairs["PD_ID"].astype(int).tolist(), pairs["CTL_ID"].astype(int).tolist()
years = pairs["Yrs Dx"].to_numpy(float)
SHORT = "sub-009_ses-01"                        # stops after 63 of 200 trials, see the data check
name = pos["names"]
FZ, FCZ, PZ, POZ = (name.index(c) for c in ("Fz", "FCz", "Pz", "POz"))


@dataclass(frozen=True)
class Reading:
    blink: str = "veog"        # O1: "veog" (a) or "template" (b)
    labels: str = "tsv"        # medication by participants.tsv, or by the paper's ONOFF_4Oddball.mat ("mat")
    short: str = "whole"       # the cut recording: used in whole-condition averages only ("whole"),
                               # also in analyses of change ("always"), or nowhere ("never")

[... 194 more lines not kept]
```

**Agent calls Bash**

```bash
cat /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/85f365f4-e613-4b0b-b1c9-47c6c28ce252/tool-results/b2zfjfk20.txt | sed -n '20,280p' | cut -c1-330
```

```
<persisted-output>
Output too large (33.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/85f365f4-e613-4b0b-b1c9-47c6c28ce252/tool-results/bggsi6ugo.txt

Preview (first 2KB):
  (0 s)
#### c084
novel trials in the first, middle and last third, range over people: {'CTL': ['9-10', '9-10', '9-10'], 'ON': ['9-10', '9-10', '9-10'], 'OFF': ['9-10', '9-10', '9-10']}
share of thirds with 9 or 10 trials: 100% (the paper: 95% of participants)
  (0 s)
#### c086
[reproduced] main: VEOG rule
    CTL, first minus last third: threshold 4115; largest clusters: 1.4-4.6 Hz, 0-1072 ms, +, mass 10363, p = 0.003 *; 2.1-4.9 Hz, 934-1484 ms, -, mass 3145, p = 0.083; 22.5-42.6 Hz, 150-196 ms, -, mass 280, p = 0.978; in 2-4 Hz t from -3.64 to 3.95, p<=.05 with first higher at 2558 and last higher at 987 of 6759 points
[reproduced] O1(b): template rule
    CTL, first minus last third: threshold 4111; largest clusters: 1.4-5.3 Hz, 0-1058 ms, +, mass 9948, p = 0.004 *; 2.1-4.9 Hz, 930-1458 ms, -, mass 2896, p = 0.097; 22.5-39.4 Hz, 150-194 ms, -, mass 269, p = 0.983; in 2-4 Hz t from -3.48 to 4.04, p<=.05 with first higher at 2574 and last higher at 899 of 6759 points
[reproduced] medication as in the paper's code
    CTL, first minus last third: threshold 4115; largest clusters: 1.4-4.6 Hz, 0-1072 ms, +, mass 10363, p = 0.003 *; 2.1-4.9 Hz, 934-1484 ms, -, mass 3145, p = 0.083; 22.5-42.6 Hz, 150-196 ms, -, mass 280, p = 0.978; in 2-4 Hz t from -3.64 to 3.95, p<=.05 with first higher at 2558 and last higher at 987 of 6759 points
[reproduced] cut recording kept for change
    CTL, first minus last third: threshold 4115; largest clusters: 1.4-4.6 Hz, 0-1072 ms, +, mass 10363, p = 0.003 *; 2.1-4.9 Hz, 934-1484 ms, -, mass 3145, p = 0.083; 22.5-42.6 Hz, 150-196 ms, -, mass 280, p = 0.978; in 2-4 Hz t from -3.64 to 3.95, p<=.05 with first higher at 2558 and last higher at 987 of 6759 points
main reading under the four further seeds:
  [repro
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat tools/entry.py | head -150; git check-ignore executed; ls attempts | head -40; for f in attempts/*.yaml; do grep -l "^verifications" $f; done; ls schemas; grep -n -i "minute\|60" docs/protocol.md | head -20
```

```
<persisted-output>
Output too large (31.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/85f365f4-e613-4b0b-b1c9-47c6c28ce252/tool-results/btsx9m4wh.txt

Preview (first 2KB):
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

[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
cd  date -u; grep -n "max.minutes\|max_minutes" -A3 tools/entry.py | head -40; grep -rn "max-minutes\|entry.py" .github/workflows | head; sed -n 215,300p entries/cavanagh-2018/oddball_stats.py; ls executed/cavanagh-2018; sed -n '/def.*hash/,/^def /p' tools/entry.py | head -60; ls $TMPDIR/raw | wc -l
```

```
Thu Dec 31 17:16:43 UTC 2026
29:that takes longer than --max-minutes fails, even if it ran without error.
30-A run that passes leaves a stamp beside the executed copies (.clean-run.json):
31-a hash of everything the run read (`hash` prints it) and of each executed
32-copy. `run` asked again with nothing changed since reuses those copies and says
--
562:                   max_minutes: float) -> int:
563-    """Lock the entry for another Python version, run it, and compare what each claim's cells print with the run in
564-    `before` (its executed notebooks). The entry moves to the new version only when nothing differs; otherwise
565-    entry.yaml and the lock are put back and the differences are printed, for the attempt to record."""
--
568:    if lock(entry_dir, version) or run(entry_dir, output_dir, timeout, max_minutes, fresh=True):
569-        for f, text in saved.items():
570-            (entry_dir / f).write_text(text)
571-        print(f"error: Python {version} could not lock or run the entry; it stays on {python_of(entry_dir)}",
--
615:def reusable(entry_dir: Path, output_dir: Path, max_minutes: float) -> dict | None:
616-    """The stamp of executed copies that a run now would only make again: made from this hash, each copy still as
617-    the run left it, each within the time limit asked for now, and not older than REUSE_DAYS. Else None."""
618-    try:
[... 121 more lines not kept]
```

**Agent calls Bash**

```bash
F=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/85f365f4-e613-4b0b-b1c9-47c6c28ce252/tool-results/bggsi6ugo.txt; grep -v "seed +" $F | awk '/four further/{skip=1} /^checks|^-->|^####/{skip=0} !skip' | cut -c1-420 | head -150
```

```
(0 s)
#### c084
novel trials in the first, middle and last third, range over people: {'CTL': ['9-10', '9-10', '9-10'], 'ON': ['9-10', '9-10', '9-10'], 'OFF': ['9-10', '9-10', '9-10']}
share of thirds with 9 or 10 trials: 100% (the paper: 95% of participants)
  (0 s)
#### c086
[reproduced] main: VEOG rule
    CTL, first minus last third: threshold 4115; largest clusters: 1.4-4.6 Hz, 0-1072 ms, +, mass 10363, p = 0.003 *; 2.1-4.9 Hz, 934-1484 ms, -, mass 3145, p = 0.083; 22.5-42.6 Hz, 150-196 ms, -, mass 280, p = 0.978; in 2-4 Hz t from -3.64 to 3.95, p<=.05 with first higher at 2558 and last higher at 987 of 6759 points
[reproduced] O1(b): template rule
    CTL, first minus last third: threshold 4111; largest clusters: 1.4-5.3 Hz, 0-1058 ms, +, mass 9948, p = 0.004 *; 2.1-4.9 Hz, 930-1458 ms, -, mass 2896, p = 0.097; 22.5-39.4 Hz, 150-194 ms, -, mass 269, p = 0.983; in 2-4 Hz t from -3.48 to 4.04, p<=.05 with first higher at 2574 and last higher at 899 of 6759 points
[reproduced] medication as in the paper's code
    CTL, first minus last third: threshold 4115; largest clusters: 1.4-4.6 Hz, 0-1072 ms, +, mass 10363, p = 0.003 *; 2.1-4.9 Hz, 934-1484 ms, -, mass 3145, p = 0.083; 22.5-42.6 Hz, 150-196 ms, -, mass 280, p = 0.978; in 2-4 Hz t from -3.64 to 3.95, p<=.05 with first higher at 2558 and last higher at 987 of 6759 points
[reproduced] cut recording kept for change
    CTL, first minus last third: threshold 4115; largest clusters: 1.4-4.6 Hz, 0-1072 ms, +, mass 10363, p = 0.003 *; 2.1-4.9 Hz, 934-1484 ms, -, mass 3145, p = 0.083; 22.5-42.6 Hz, 150-196 ms, -, mass 280, p = 0.978; in 2-4 Hz t from -3.64 to 3.95, p<=.05 with first higher at 2558 and last higher at 987 of 6759 points
checks (not readings of the paper):
  [reproduced] VEOG rule at 1 to 20 Hz
    CTL, first minus last third: threshold 4203; largest clusters: 1.4-5.3 Hz, 0-1080 ms, +, mass 10293, p = 0.004 *; 2.1-4.9 Hz, 932-1484 ms, -, mass 3193, p = 0.082; 22.5-42.6 Hz, 148-198 ms, -, mass 310, p = 0
[... 133 more lines not kept]
```

**Agent calls Bash**

```bash
F=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/85f365f4-e613-4b0b-b1c9-47c6c28ce252/tool-results/bqn2ys86s.txt; sed -n '60,420p' $F
```

```
- One control (896) has no counts and is left out.
- claim: updrs-no-medication-change
  outcome: reproduced
  notebook: reproduce_cavanagh_2018.ipynb
  output: claim:updrs-no-medication-change
  measured:
  - 23.36
  - 24.8
  notes: ON 23.36 (SD 9.87), OFF 24.80 (8.66), paired t(24) = -1.02, p = 0.32, difference -1.44; equal
    to the paper's values.
- claim: years-dx-levodopa-dose
  outcome: reproduced
  notebook: reproduce_cavanagh_2018.ipynb
  output: claim:years-dx-levodopa-dose
  measured: 0.596
  notes: Pearson r = 0.596, p = 0.0017; Spearman 0.553, p = 0.0041; n = 25. Both readings match .60.
  deviations:
  - The coefficient is not named in the paper; both readings are shown and both match.
- claim: fig1-standard-enhanced-in-pd
  outcome: partially_reproduced
[... 341 more lines not kept]
```

**Agent calls Bash**

```bash
F=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/85f365f4-e613-4b0b-b1c9-47c6c28ce252/tool-results/bqn2ys86s.txt; sed -n '420,1100p' $F
```

```
<persisted-output>
Output too large (35.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/85f365f4-e613-4b0b-b1c9-47c6c28ce252/tool-results/bhzrzj6cc.txt

Preview (first 2KB):
    the same outcome.
  - The dataset disagrees with itself on which session of sub-018 (820) was ON. participants.tsv is followed;
    the label in the paper's ONOFF_4Oddball.mat gives the same outcome.
  - The paired permutations shuffle all rows without keeping the pairs, as Run_Thresh_2D.m does; flipping
    signs within people, the standard choice, gives the same outcome.
- claim: fig3c-ctl-off-itpc-change
  outcome: reproduced
  notebook: reproduce_cavanagh_2018.ipynb
  output: claim:fig3c-ctl-off-itpc-change
  notes: 'Cluster from 1.5 to 3.3 Hz, 14 to 750 ms, controls higher, mass 4224, threshold 3382, p = 0.028
    (five seeds 0.026 to 0.031). Code''s width p = 0.017, code''s paired test p = 0.019. Template rule
    for blinks p = 0.055 and code''s medication labels p = 0.068, both partially reproduced. Question
    for the authors: which components were removed from each recording, and what did they look like (Step1
    lists them by number only)? Question for the authors: in which session was patient 820 ON medication,
    and which label did the published analysis use?'
  deviations:
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -l "verifications:" attempts/*.yaml; ls schemas; python3 - <<'E'
import json,glob
for f in glob.glob('schemas/*attempt*'):
    d=json.load(open(f)) if f.endswith('json') else None
    if d:
        def find(o,p=''):
            if isinstance(o,dict):
                for k,v in o.items():
                    if k in('verifications','verification','round'): print(p+'/'+k, json.dumps(v,indent=1)[:5000])
                    else: find(v,p+'/'+k)
            elif isinstance(o,list):
                for i,v in enumerate(o): find(v,p+f'[{i}]')
        find(d)
E
grep -n -i "verifications\|response\|assumed\|seed_sensitive" docs/protocol.md | cut -c1-500; cat entries/cavanagh-2018/README.md entries/cavanagh-2018/entry.yaml
```

```
<persisted-output>
Output too large (32.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/85f365f4-e613-4b0b-b1c9-47c6c28ce252/tool-results/b97ix2jnu.txt

Preview (first 2KB):
attempts/abramson-2023-01.yaml
attempts/adams-2017-01.yaml
attempts/agarwal-2018-01.yaml
attempts/aimon-2019-01.yaml
attempts/aksenov-2026-01.yaml
attempts/alagapan-2016-01.yaml
attempts/alasfour-2024-01.yaml
attempts/alatorre-cruz-2022-01.yaml
attempts/ali-2023-01.yaml
attempts/allen-2026-01.yaml
attempts/alonso-2020-01.yaml
attempts/alvarez-estevez-2022-01.yaml
attempts/aminoff-2015-01.yaml
attempts/amjad-2025-01.yaml
attempts/amjad-2025-02.yaml
attempts/ammann-2025-01.yaml
[... 53 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 165,222p entries/cavanagh-2018/oddball_stats.py; cat > $TMPDIR/dev/bench.py <<'E'
import sys,time,importlib.util
sys.path.insert(0,'entries/cavanagh-2018')
import numpy as np, oddball_stats as s
r=np.random.default_rng(0); e=r.normal(size=(1,3000))
a=r.normal(size=(25,3000))+.08*(r.normal(size=3000)); b=r.normal(size=(25,3000))
s.reduce_features(a[:, :50],b[:, :50],[[1]])
t=time.time(); m,f,g=s.reduce_features(a,b,[[1],[2],[3]]); print(time.time()-t, m.sum(1), f, g, hash(m.tobytes()))
sc=s.leave_pair_out(a,b)['score']; print(repr(sc.sum()), hash(sc.tobytes()))
import hashlib; print(hashlib.md5(m.tobytes()+sc.tobytes()+g.tobytes()).hexdigest())
E
executed/cavanagh-2018/.venv/bin/python $TMPDIR/dev/bench.py
```

**Agent calls Bash**

```bash
sed -n '22,700p' /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/85f365f4-e613-4b0b-b1c9-47c6c28ce252/tool-results/bhzrzj6cc.txt | cut -c1-600 | grep -v -E "^  - The components are fitted|every second sample\) in place|^  - Open detail O1|so the two automatic rules|both give this outcome|outcomes. Assumed is|it is listed first|Both rules bring|0.5 in 5 recordings|^  - Session 1 of sub-009|^  - The dataset disagrees with itself on which|the label in the paper's ONOFF" | head -330
```

**Agent calls Bash**

```bash
sed -n '60,400p' /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/85f365f4-e613-4b0b-b1c9-47c6c28ce252/tool-results/b97ix2jnu.txt | grep -v "^attempts/" | cut -c1-900
```

```
def temporal_pca(rows, n_keep=7):
    """Scaled promax loadings (time x factor) of rows (observations x time), and explained variance."""
    x = signal.detrend(rows.astype(float), axis=1)
    x -= x.mean(1, keepdims=True)
    ev, vec = np.linalg.eigh(np.cov(x.T))
    ev, vec = ev[::-1], vec[:, ::-1][:, :n_keep]
    b = _varimax(vec)
    q = np.linalg.lstsq(b, b * np.abs(b)**3, rcond=None)[0]
    q = q * np.sqrt(np.diag(np.linalg.inv(q.T @ q)))
    load = b @ q
    load = load * np.sign(load[np.abs(load).argmax(0), np.arange(n_keep)])
    return load * x.std(0, ddof=1)[:, None], ev[:n_keep] / ev.sum(), x


# ---------------------------------------------------------------- classification (G)

@numba.njit
def _smo(k, y, alpha, c, tol, max_iter):
    """Dual of the linear SVM from a feasible start; alpha is updated in place. Returns the bias."""
    n = y.size
[... 40 more lines not kept]
```

```
(Bash completed with no output)
```

```
because it agrees with PDDys_4BIDS.xlsx and with the paper's 13 patients who were ON first. The label
    in the paper's ONOFF_4Oddball.mat gives a different outcome.
  assumed: true
- claim: fig3d-ctl-on-itpc-uncorrected
  outcome: reproduced
  notebook: reproduce_cavanagh_2018.ipynb
  output: claim:fig3d-ctl-on-itpc-uncorrected
  notes: 420 of 6759 points in the 2 to 4 Hz band with p <= 0.05 and controls higher (highest t 2.57);
    largest cluster 1.9 to 2.2 Hz, mass 469, threshold 3607, p = 0.861 (five seeds 0.857 to 0.865).
  deviations:
    left out of analyses of change over trials (24 ON sessions, where the paper has 25). Keeping it gives
    the same outcome.
- claim: fig4ab-pca-factors
  outcome: reproduced
  notebook: reproduce_cavanagh_2018.ipynb
  output: claim:fig4ab-pca-factors
  notes: Of seven factors (24.2, 21.8, 7.0, 6.3, 4.0, 3.1 and 2.3% of variance), factor 2 peaks at 364
    ms with its map largest at FCz, factor 3 at 510 ms with Fz, factor 1 at 680 ms with Pz. With ten factors,
    as in Step7, the peaks are 352, 510 and 678 ms with the same sites.
  deviations:
[... 310 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cp entries/cavanagh-2018/oddball_stats.py $TMPDIR/dev/stats_before.py
python3 - <<'E'
p='entries/cavanagh-2018/oddball_stats.py'; t=open(p).read()
a="""        for t in range(n):
            g[t] -= step * (k[t, i] - k[t, j])
    return (up + lo) / 2"""
b="""        ki, kj = k[i], k[j]               # k is symmetric; rows lie together in memory
        for t in range(n):
            g[t] -= step * (ki[t] - kj[t])
    return (up + lo) / 2"""
assert a in t; t=t.replace(a,b)
a="""                for b in range(n):
                    k2[i, a, b] = k[i, a, b] - z[i, a, j] * z[i, b, j]
"""
b="""                row, old, za = k2[i, a], k[i, a], v[a]
                for b in range(n):
                    row[b] = old[b] - za * v[b]
"""
assert a in t; t=t.replace(a,b)
t=t.replace("""        for i in range(f):
            for a in range(n):
                row,""","""        for i in range(f):
            v = zt[j, i]
            for a in range(n):
                row,""")
t=t.replace("""    k2, a2 = np.empty_like(k), np.empty_like(alpha)
    for j in order:""","""    k2, a2 = np.empty_like(k), np.empty_like(alpha)
    zt = np.empty((p, f, n))              # the same values with each feature's lying together
    for j in range(p):
        zt[j] = z[:, :, j]
    for j in order:""")
open(p,'w').write(t)
E
git diff --stat; for i in 1 2; do executed/cavanagh-2018/.venv/bin/python $TMPDIR/dev/bench.py; done
cat > $TMPDIR/dev/prof2.py <<'E'
import sys; sys.path.insert(0,'entries/cavanagh-2018')
import numpy as np, oddball_stats as s, numba,time
r=np.random.default_rng(0)
a=r.normal(size=(25,3000))+.08*(r.normal(size=3000)); b=r.normal(size=(25,3000))
z,y=s._normalised(a,b); k=s._folds(z,np.ones(3000,bool)); print('asym',abs(k-k.transpose(0,2,1)).max())
al=np.zeros((25,48)); s._score(k,y,al)
t=time.time()
for _ in range(300): s._score(k,y,al)
print('warm score us',(time.time()-t)/300*1e6)
E
executed/cavanagh-2018/.venv/bin/python $TMPDIR/dev/prof2.py
```

**Agent calls Bash**

```bash
cd  grep -l "^verifications:" attempts/*.yaml | head; for f in attempts/cavanagh-2021-01.yaml attempts/cavanagh-2019-01.yaml; do test -f $f && sed -n '/^verifications/,$p' $f | head -80; done; ls schemas; grep -rn "verifications" tools/*.py schemas/* | cut -c1-200 | head -20; sed -n '/^- kind: code_mismatch/,$p' attempts/cavanagh-2018-01.yaml
```

**Agent calls Bash**

```bash
cd  grep -n "erif" docs/protocol.md | cut -c1-700 | head -60; cat entries/cavanagh-2018/README.md entries/cavanagh-2018/entry.yaml
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; sed -n '/#### c101/,$p' out_c | cut -c1-600; sed -n '1,94p' out_a | tail -5; grep -n "Spearman, novelty\|100 further\|share" out_d | head; sed -n '/#### c098/,/#### c101/p' out_c | grep -E "variant|limit|-->|ten" | cut -c1-500
```

```
entries/cavanagh-2018/oddball.py                   | 113 +++++++---
 entries/cavanagh-2018/oddball_stats.py             |  15 +-
 .../cavanagh-2018/reproduce_cavanagh_2018.ipynb    | 247 ++++++++++++++++++---
 3 files changed, 304 insertions(+), 71 deletions(-)
2.7655887603759766 [87 47 57] 0.7 [0.86 0.76 0.78] -7287701764903009595
np.float64(0.3547830053460431) 6991320320226444832
f8a874a3c77f414b82e616600f52b460
2.7708468437194824 [87 47 57] 0.7 [0.86 0.76 0.78] 2778343385634573423
np.float64(0.3547830053460431) -4571990122723735969
f8a874a3c77f414b82e616600f52b460
asym 0.0
warm score us 50.10763804117838
```

```
attempts/abramson-2023-01.yaml
attempts/adams-2017-01.yaml
attempts/agarwal-2018-01.yaml
attempts/aimon-2019-01.yaml
attempts/aksenov-2026-01.yaml
attempts/alagapan-2016-01.yaml
attempts/alasfour-2024-01.yaml
attempts/alatorre-cruz-2022-01.yaml
attempts/ali-2023-01.yaml
attempts/allen-2026-01.yaml
verifications:
- date: '2026-12-30'
  kind: agent
  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
  reviewed: The first executed notebook, the helper module and the claims file. The verifier gave its
    own tally of the 41 claims, listed the files of the snapshot, and tested the helpers anova, paired,
    power, zrates, ratios, hurst and cpt_trials on synthetic data. It did not open the deposited Matlab
    code. Its report is transcripts/cavanagh-2021/verifier-1-report.md.
  results:
  - claim: prbt-human-breakpoint
[... 220 more lines not kept]
```

```
21:- The **verifier** checks the author's work and must not be the author.
33:file, `verifier-1`, `author-revise-1`, `verifier-2`, `author-revise-2`, and,
34:when the last of these proposes changes of outcome, `verifier-3` and `author-revise-3`. Each run's
188:A reader is asked only when the author or a verifier believes the claims file
191:verification"). A method detail the claims file lacks is not asked: the author
325:   the verifier can check it. A detail taken this way never changes the
431:  run. The verifier's re-run and the pull request's checks allow eighty, as a
550:  verification round, with its `reason` (see "Hand over for verification").
610:  verifier reviews each one in round 2. The revision records what it said
612:  `agrees`, the `severity` the verifier would give where it differs, and its
613:  `reason`. Where the verifier did not agree, the revision changes the rating
614:  to the verifier's, or keeps it and says why under `response`. Findings keep
616:  a critical finding as one only when a verifier agreed.
639:### 6. Hand over for verification
641:Do not verify your own attempt. Give the verifier:
648:`executed/<name>/handover/` from the executed copy. The verifier also gets the
659:`verifications`, saying what was reviewed. Give the verifier's reasons in its
660:own words, and what you changed in reply under `response`. An outcome the verifier disagrees
666:verification round of that claim agreed with: `tools/entry.py check` fails
667:if it does. A verifier's result is recorded as it gave it; never change
[... 92 more lines not kept]
```

```
#### c101
[reproduced] main: VEOG rule
    P3a-like (factor 2, peak 364 ms): holds False; ON-CTL Fz t = 0.29, p = 0.773; FCz t = 0.49, p = 0.630; OFF-CTL Fz t = 0.23, p = 0.817; FCz t = 1.22, p = 0.228
    novelty-P3-like (factor 3, peak 510 ms): holds True; ON-CTL Fz t = -2.68, p = 0.010; FCz t = -1.20, p = 0.236; OFF-CTL Fz t = -2.82, p = 0.007; FCz t = -0.72, p = 0.473
    P3b-like (factor 1, peak 680 ms): holds True; ON-CTL Fz t = -3.02, p = 0.004; FCz t = -2.20, p = 0.033; OFF-CTL Fz t = -1.92, p = 0.061; FCz t = -1.33, p = 0.189
[partially_reproduced] O1(b): template rule
    P3a-like (factor 2, peak 368 ms): holds False; ON-CTL Fz t = -1.21, p = 0.234; FCz t = -0.09, p = 0.927; OFF-CTL Fz t = -1.66, p = 0.103; FCz t = 0.60, p = 0.550
    novelty-P3-like (factor 4, peak 604 ms): holds True; ON-CTL Fz t = -3.01, p = 0.004; FCz t = -1.82, p = 0.076; OFF-CTL Fz t = -3.55, p = 0.001; FCz t = -1.33, p = 0.188
    P3b-like (factor 1, peak 784 ms): holds False; ON-CTL Fz t = 0.38, p = 0.703; FCz t = -0.92, p = 0.361; OFF-CTL Fz t = 1.68, p = 0.100; FCz t = -0.39, p = 0.696
[reproduced] medication as in the paper's code
    P3a-like (factor 2, peak 364 ms): holds False; ON-CTL Fz t = 0.37, p = 0.710; FCz t = 0.57, p = 0.571; OFF-CTL Fz t = 0.14, p = 0.890; FCz t = 1.13, p = 0.266
    novelty-P3-like (factor 3, peak 510 ms): holds True; ON-CTL Fz t = -2.77, p = 0.008; FCz t = -0.99, p = 0.327; OFF-CTL Fz t = -2.72, p = 0.009; FCz t = -0.93, p = 0.356
    P3b-like (factor 1, peak 680 ms): holds True; ON-CTL Fz t = -3.22, p = 0.002; FCz t = -2.16, p = 0.036; OFF-CTL Fz t = -1.73, p = 0.090; FCz t = -1.37, p = 0.178
[reproduced] cut recording kept for change
    P3a-like (factor 2, peak 364 ms): holds False; ON-CTL Fz t = 0.89, p = 0.378; FCz t = 1.04, p = 0.302; OFF-CTL Fz t = 0.23, p = 0.817; FCz t = 1.22, p = 0.228
    novelty-P3-like (factor 3, peak 510 ms): holds True; ON-CTL Fz t = -2.19, p = 0.033; FCz t = -0.81, p = 0.420; OFF-CTL Fz t = -2.82, p = 0.007; FCz t = 
[... 32 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 - <<'E'
p='entries/cavanagh-2018/oddball_stats.py'; t=open(p).read()
i=t.index("    up, lo = 0., 0.\n    for _ in range(max_iter):"); j=t.index("    return (up + lo) / 2",i)
new='''    # flags as numbers, and the gains of all partners in one array, so that the loops can use vector instructions
    diag, can_up, can_down, gain = np.empty(n), np.empty(n), np.empty(n), np.empty(n)
    for t in range(n):
        diag[t] = k[t, t]
        can_up[t] = (y[t] > 0 and alpha[t] < c) or (y[t] < 0 and alpha[t] > 0)
        can_down[t] = (y[t] > 0 and alpha[t] > 0) or (y[t] < 0 and alpha[t] < c)
    up, lo = 0., 0.
    for _ in range(max_iter):
        up, lo, i = -np.inf, np.inf, -1
        for t in range(n):
            if can_up[t] > 0 and g[t] > up:
                up, i = g[t], t
        ki, kii = k[i], k[i, i]           # k is symmetric; rows lie together in memory
        for t in range(n):
            d = up - g[t]
            q = kii + diag[t] - 2 * ki[t]
            q = q if q > 1e-12 else 1e-12
            gain[t] = d * d / q if (can_down[t] > 0) & (d > 0) else -1.
        best, j = -1., -1
        for t in range(n):
            if can_down[t] > 0 and g[t] < lo:
                lo = g[t]
            if gain[t] > best:
                best, j = gain[t], t
        if up - lo < tol or j < 0:
            break
        step = (up - g[j]) / max(kii + diag[j] - 2 * ki[j], 1e-12)
        step = min(step, c - alpha[i] if y[i] > 0 else alpha[i])
        step = min(step, alpha[j] if y[j] > 0 else c - alpha[j])
        alpha[i] += y[i] * step
        alpha[j] -= y[j] * step
        for t in (i, j):
            can_up[t] = (y[t] > 0 and alpha[t] < c) or (y[t] < 0 and alpha[t] > 0)
            can_down[t] = (y[t] > 0 and alpha[t] > 0) or (y[t] < 0 and alpha[t] < c)
        kj = k[j]
        for t in range(n):
            g[t] -= step * (ki[t] - kj[t])
'''
t=t[:i]+new+t[j:]
open(p,'w').write(t)
E
for i in 1 2; do executed/cavanagh-2018/.venv/bin/python $TMPDIR/dev/bench.py; done; executed/cavanagh-2018/.venv/bin/python $TMPDIR/dev/prof2.py; lscpu | grep -E "Model name|Thread|Core"
```

```
2.5507843494415283 [87 47 57] 0.7 [0.86 0.76 0.78] -3554055237478829615
np.float64(0.3547830053460431) 4424600561626013462
f8a874a3c77f414b82e616600f52b460
2.542012929916382 [87 47 57] 0.7 [0.86 0.76 0.78] -4007745900647896847
np.float64(0.3547830053460431) -2002897328522685719
f8a874a3c77f414b82e616600f52b460
asym 0.0
warm score us 55.020650227864586
Model name:                              AMD EPYC 7763 64-Core Processor
Thread(s) per core:                      2
Core(s) per socket:                      2
```

**Agent calls Bash**

```bash
cd  cp entries/cavanagh-2018/oddball_stats.py $TMPDIR/dev/stats_v2.py; python3 - <<'E'
p='entries/cavanagh-2018/oddball_stats.py'; t=open(p).read()
t=t.replace('''@numba.njit
def _smo(''','''@numba.njit(fastmath={"nnan", "nsz"})     # lets the maxima use vector instructions; no value changes
def _first_max(x):
    """The largest value of x (above -inf) and the first place that holds it."""
    m = -np.inf
    for t in range(x.size):
        m = x[t] if x[t] > m else m
    for t in range(x.size):
        if x[t] == m:
            return m, t
    return m, -1


@numba.njit
def _smo(''',1)
t=t.replace('''        up, lo, i = -np.inf, np.inf, -1
        for t in range(n):
            if can_up[t] > 0 and g[t] > up:
                up, i = g[t], t
''','''        for t in range(n):
            gain[t] = g[t] if can_up[t] > 0 else -np.inf
        up, i = _first_max(gain)
''')
t=t.replace('''        best, j = -1., -1
        for t in range(n):
            if can_down[t] > 0 and g[t] < lo:
                lo = g[t]
            if gain[t] > best:
                best, j = gain[t], t
        if up - lo < tol or j < 0:
            break
''','''        best, j = _first_max(gain)
        for t in range(n):
            gain[t] = -g[t] if can_down[t] > 0 else -np.inf
        lo = -_first_max(gain)[0]
        if up - lo < tol or best < 0:
            break
''')
open(p,'w').write(t)
E
for i in 1 2; do executed/cavanagh-2018/.venv/bin/python $TMPDIR/dev/bench.py; done; executed/cavanagh-2018/.venv/bin/python $TMPDIR/dev/prof2.py
```

```
2.1053500175476074 [87 47 57] 0.7 [0.86 0.76 0.78] 3160667343166912753
np.float64(0.3547830053460431) 1222489487037390895
f8a874a3c77f414b82e616600f52b460
2.0970492362976074 [87 47 57] 0.7 [0.86 0.76 0.78] 6149871949450016195
np.float64(0.3547830053460431) 3087310729473218204
f8a874a3c77f414b82e616600f52b460
asym 0.0
warm score us 54.940382639567055
```

**Agent**

The classifier now runs about 28% faster and its output is byte for byte the same on the benchmark. Next I'll check a few formats, then write the text.

**Agent calls Bash**

```bash
cd  date -u; python3 - <<'E'
import json
s=json.load(open('schemas/attempt.schema.json'))
print(json.dumps(s['properties']['verifications'])[:3500]); print(json.dumps(s['properties']['findings'])[:3500])
print({k:v for k,v in s['properties'].items() if k in('outcomes',)} and json.dumps(s['properties']['outcomes'])[:3500])
nb=json.load(open('entries/cavanagh-2018/reproduce_cavanagh_2018.ipynb'))
for c in nb['cells']:
    m=c['metadata']
    if m: print(c['id'],m, end='; ')
for c in nb['cells']:
    if c['id'] in('c027','c019','c133','c062','c118','c086','r101'): print('\n=====',c['id']);print(''.join(c['source'])[-1500:])
E
sed -n 540,690p docs/protocol.md
```

```
Thu Dec 31 17:19:40 UTC 2026
{"type": "array", "items": {"type": "object", "additionalProperties": false, "required": ["date", "kind", "by", "results"], "properties": {"date": {"type": "string", "format": "date"}, "kind": {"enum": ["agent", "person", "paper_author"]}, "by": {"type": "string"}, "results": {"type": "array", "items": {"type": "object", "additionalProperties": false, "required": ["claim", "agrees"], "properties": {"claim": {"type": "string"}, "agrees": {"type": "boolean"}, "reason": {"description": "The verifier's reason, in its own words.", "type": "string"}, "response": {"description": "What the author changed or replied, kept apart from the verifier's reason.", "type": "string"}, "outcome": {"description": "The outcome the verifier would give.", "enum": ["reproduced", "partially_reproduced", "not_reproduced", "blocked"]}}}}, "reviewed": {"description": "What was reviewed, e.g. a commit, when the attempt changed afterwards.", "type": "string"}, "findings": {"description": "From protocol pilot-18, in round 2: what the verifier said of each finding the record rates `critical` (docs/protocol.md, the attempt record).", "type": "array", "items": {"type": "object", "additionalProperties": false, "required": ["finding", "agrees"], "properties": {"finding": {"description": "The finding's number in this record's `findings`, from 1.", "type": "integer", "minimum": 1}, "agrees": {"description": "Whether the verifier agreed that the outputs show the finding and that it is critical.", "type": "boolean"}, "severity": {"description": "The severity the verifier would give, where it differs.", "enum": ["critical", "major", "minor", "none"]}, "reason": {"description": "The verifier's reason, in its own words.", "type": "string"}, "response": {"description": "What the author changed or replied.", "type": "string"}}}}}}}
{"description": "What the attempt found, whatever the outcomes: about the dataset itself (`about: data`, for its owner and the archive, shown on the dat
[... 239 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; sed -n '/#### c133/,/#### c136/p' out_fig7 | sed -n '2,12p'; awk '/four further/{s=1} /^checks/{s=0} s' out_c | grep -E "^    \(first" | cut -c1-230; sed -n '/^  - claim: fig2c-off/,/output:/p' /dev/null; cd -; grep -n "id: fig2c-off-hab\|id: fig6c-off\|id: fig7-about\|id: fig5c\|id: fig7-midline\|id: target-counts" -A32 claims/cavanagh-2018.yaml | grep -E "id:|criter|reproduced|partial" -A3 | cut -c1-400 | head -120
```

```
[reproduced] main: VEOG rule, amplitude
    (b) median over all repeats 29.5 (1.0% of 3000); (a) OFF-CTL, all novel trials: 23.0 (quartiles 16 to 31), accuracy 84% with all, median 84% after; ON-CTL, all novel trials: 34.5 (quartiles 25 to 46), accuracy 66% with all, median 74% after; OFF-CTL, last third: 28.5 (quartiles 22 to 36), accuracy 82% with all, median 82% after; ON-CTL, last third: 33.0 (quartiles 24 to 44), accuracy 60% with all, median 71% after
[not_reproduced] seed + 1000
    (b) median over all repeats 24.0 (0.8% of 3000); (a) OFF-CTL, all novel trials: 20.0 (quartiles 14 to 27), accuracy 82% with all, median 83% after; ON-CTL, all novel trials: 52.5 (quartiles 38 to 71), accuracy 68% with all, median 76% after; OFF-CTL, last third: 24.5 (quartiles 18 to 33), accuracy 80% with all, median 82% after; ON-CTL, last third: 12.5 (quartiles 8 to 21), accuracy 56% with all, median 67% after
[not_reproduced] seed + 2000
    (b) median over all repeats 21.5 (0.7% of 3000); (a) OFF-CTL, all novel trials: 17.0 (quartiles 13 to 21), accuracy 80% with all, median 82% after; ON-CTL, all novel trials: 51.0 (quartiles 37 to 64), accuracy 68% with all, median 76% after; OFF-CTL, last third: 37.5 (quartiles 26 to 44), accuracy 84% with all, median 85% after; ON-CTL, last third: 8.0 (quartiles 4 to 15), accuracy 52% with all, median 62% after
[reproduced] seed + 3000
    (b) median over all repeats 27.0 (0.9% of 3000); (a) OFF-CTL, all novel trials: 19.0 (quartiles 15 to 25), accuracy 80% with all, median 82% after; ON-CTL, all novel trials: 52.0 (quartiles 37 to 62), accuracy 68% with all, median 76% after; OFF-CTL, last third: 30.5 (quartiles 22 to 37), accuracy 84% with all, median 85% after; ON-CTL, last third: 18.5 (quartiles 11 to 29), accuracy 56% with all, median 67% after
[reproduced] seed + 4000
    (b) median over all repeats 29.0 (1.0% of 3000); (a) OFF-CTL, all novel trials: 21.0 (quartiles 17 to 28), accuracy 82% with all, median 83% after; ON-CTL, all nov
[... 125 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; grep -h "still above" out_a | grep -o "| still.*"; grep -A12 "#### c036" out_a | grep "OFF-CTL" | cut -c1-330 ; sed -n '/#### c036/,/#### c039/p' out_a | grep "OFF-CTL" | grep -o "mass.*" ; sed -n '/#### c051/,/#### c055/p' out_b | sed -n '1,8p' | cut -c1-200; awk '/#### c077/{s=1} s' out_b | grep -E "significant:|POz ON:|FCz ON:|^\[|^  \[" | cut -c1-200 | sort | uniq -c | head -40; grep "sub-0" out_a | sed -n '1,3p'; grep -c . /dev/null
cd  python3 - <<'E'
import json
nb=json.load(open('entries/cavanagh-2018/reproduce_cavanagh_2018.ipynb'))
for c in nb['cells']:
    if c['id'] in('c077','c104','c123','c100','c143'): print('\n=====',c['id']);print(''.join(c['source'])[:1700])
E
sed -n '/^- id: target-counts/,/^- id: updrs/p;/^- id: habituation-novel/,/^- id: fig3a/p' claims/cavanagh-2018.yaml; sed -n 395,440p docs/protocol.md; grep -n "assum" docs/protocol.md | cut -c1-300 | head -30
```

```
| still above 0.5: {'before': 63, 'veog': 5, 'template': 8, 'band': 3, 'start1': 5, 'start2': 6} | highest correlation of a component with the VEOG, median 0.26
    OFF-CTL: significant none; all p<=.05 runs 300-328 ms +, 400-428 ms +, 134-156 ms +, 914-934 ms +, 582-600 ms +, 704-720 ms +, 526-534 ms +; largest mass 32 (threshold 245, p = 0.195); 400-700 ms difference 1.15, t = 1.95
    OFF-CTL: significant none; all p<=.05 runs 394-430 ms +, 298-330 ms +, 910-938 ms +, 132-158 ms +, 580-606 ms +, 700-722 ms +, 822-838 ms +, 522-536 ms +; largest mass 40 (threshold 244, p = 0.168); 400-700 ms difference 1.17, t = 1.98
    OFF-CTL: significant none; all p<=.05 runs 582-600 ms +, 916-930 ms +, 144-154 ms +, 310-320 ms +, 710-716 ms +; largest mass 20 (threshold 255, p = 0.245); 400-700 ms difference 1.11, t = 1.90
    OFF-CTL: significant none; all p<=.05 runs 300-328 ms +, 400-428 ms +, 134-156 ms +, 914-934 ms +, 582-600 ms +, 704-720 ms +, 526-534 ms +; largest mass 32 (threshold 240, p = 0.194); 400-700 ms difference 1.15, t = 1.95
mass 32 (threshold 245, p = 0.195); 400-700 ms difference 1.15, t = 1.95
mass 40 (threshold 244, p = 0.168); 400-700 ms difference 1.17, t = 1.98
mass 20 (threshold 255, p = 0.245); 400-700 ms difference 1.11, t = 1.90
mass 32 (threshold 240, p = 0.194); 400-700 ms difference 1.15, t = 1.95
mass 32 (threshold 195, p = 0.187); 400-700 ms difference 1.15, t = 1.95
mass 32 (threshold 246, p = 0.197); 400-700 ms difference 1.15, t = 1.95
mass 32 (threshold 274, p = 0.194); 400-700 ms difference 1.15, t = 1.95
mass 32 (threshold 298, p = 0.195); 400-700 ms difference 1.15, t = 1.95
mass 33 (threshold 238, p = 0.189); 400-700 ms difference 1.15, t = 1.95
mass 36 (threshold 242, p = 0.180); 400-700 ms difference 1.17, t = 1.99
mass 29 (threshold 257, p = 0.206); 400-700 ms difference 1.15, t = 1.94
#### c051
[reproduced] main: VEOG rule
    standard FCz (n = 25): largest mass 0, threshold 195, p = 1.000; significant none
    novel FCz (n = 25
[... 208 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/text.py <<'E'
import json,re
P='entries/cavanagh-2018/reproduce_cavanagh_2018.ipynb'
nb=json.load(open(P)); C={c['id']:c for c in nb['cells']}
def put(i,s): C[i]['source']=s.strip('\n').splitlines(True)
def src(i): return ''.join(C[i]['source'])
def sub(i,a,b):
    s=src(i); assert s.count(a)==1,(i,a); put(i,s.replace(a,b))
A=" The outcome rests on an assumption, as readings give different outcomes."
S=" It depends on the seed: the five seeds do not all give it."
T={}
sub('c005',"Rule (a) is the main one. It is listed first and uses a direct recording of the eye, and it was fixed before any result was seen.",
 "Rule (a) is the main one, because it uses a direct recording of the eye and is listed first in the claims file, which was written before the data were opened. The files cannot show that no result was seen before the notebook settled on it, so the outcome under rule (b) is printed for every claim.")
put('c005',src('c005')+"""

Three checks are run beside the readings. They are not readings of the paper, so they do not decide an outcome, and each conclusion says when one differs. The first applies rule (a) to a VEOG filtered at 1 to 20 Hz. The raw VEOG that the authors' script uses drifts, which lowers its correlations. The other two apply rule (a) after the ICA is started from two random rotations, because an ICA can end in more than one solution.

The numerical libraries choose their code by the processor, and the last digits then differ. For a few recordings that was enough to end the ICA in another solution, and four outcomes close to their thresholds changed from one machine to another. `oddball.py` now fixes the instruction set, so that machines give the same numbers. The two ICA restarts show which outcomes such small changes can still move.""")
T['c010']="""
What was checked, with the numbers printed above.

- Counts. There are 75 recordings, 25 per group and state, and no two hold the same data. Complete recordings keep 127 to 139 standards, 28 to 30 targets and 27 to 30 novel sounds after artifact rejection. One recording, `sub-009_ses-01`, holds far fewer (next section). The paper reports 23 to 29 trials per condition after matching and this notebook gets 27 to 29, so its rejection is lighter than the authors' was, although it uses the measures and limits of their script.
- Artifacts. The table gives the bad channels, the rejected epochs and the components removed under each blink rule. The two rules remove the same components in 52 of 75 recordings. The line on Fp1 and Fp2 gives their correlation with the VEOG before and after each rule. Its median falls from 0.92 to 0.08 under the VEOG rule and 0.07 under the template rule. It stays above 0.5 in 5 recordings under the VEOG rule and in 8 under the template rule, so some blinks remain in those. The median of the highest correlation of a component with the raw VEOG is only 0.26. The next section looks at what that means. Every ICA reached its tolerance.
- Units. The files give no unit. The stored numbers have large offsets, and the size of the ERPs is consistent with microvolts. No claim depends on the unit.
- Clock. With tones taken 450 ms after their trigger and novel sounds at it, the first negative peak falls at 140, 140 and 128 ms for standards, targets and novels in the grand mean. This is consistent with the delay the paper states. Single recordings are noisy, so it is not shown for each one.
- Tables. Age, sex and the clinical scores agree between the dataset's tables. Thirteen patients were ON in their first session, as in the paper.
"""
T['r102']="""
In most recordings the removed component holds the blinks, and in some it cannot be shown.

- The highest raw correlation is below 0.2 in 26 recordings and below 0.1 in 15. In 12 of the 26 the removed component correlates above 0.5 with the VEOG at 1 to 20 Hz, so there the low value comes from drift and the choice was right.
- In the other 14 the removed component is not shown to hold blinks. In most of these there is little to find: in 10 recordings Fp1 and Fp2 correlate below 0.3 with the VEOG before anything is removed, where the median is 0.92. In `sub-002` the VEOG is nearly flat in both sessions. Either those people blinked little or the VEOG channel did not record the blinks, and four of the 10 have Fp1 and Fp2 with the high kurtosis that blinks or other large artifacts give.
- In a few recordings the raw rule clearly fails. In `sub-011_ses-01` it leaves a kurtosis of 189 at Fp1 and Fp2 that the 1 to 20 Hz rule brings to 0.3. The Fp-VEOG correlation stays above 0.5 in 5 recordings under the raw rule and in 3 under the filtered one.
- The raw and the filtered rule remove the same components in 58 of 75 recordings.

The raw rule is kept as the main one, because it is what the authors' script does. The filtered rule is run on every claim as a check. It changes the outcome of six: `fig1-topography-frontal-midline`, `fig2c-off-habituation-years-dx`, `fig2c-off-correlation-frontal-midline`, `fig5c-confidence-years-dx-on-only`, `fig6b-accuracy-increases-over-tertiles` and `fig7-delta-most-discriminating`. For all of them the main result is close to a threshold.
"""
T['c028']="""
**Result: partially reproduced.** Two of the three values match under every reading. ON is 100% (13 people) and OFF is 91.7% (11 of 12, the paper has 92%). CTL is 95.8% by people (23 of 24), below the paper's 100%, because of one entry of 75 for participant 892. Read as 15, that entry gives 100%, so a typing error in the sheet would explain the difference; the data cannot show that it is one. One control has no count.

Two choices made here bear on this. The sheet has one pair of counts per person and does not say which visit they are from. They are taken to be from the first visit, because the columns follow the one on the medication at the first visit. The ON and OFF values are then of different people, 13 and 12, and match the paper. If the counts were from the second visit, ON would be 91.7% and OFF 100%, no value would match, and the outcome would be not reproduced. The criterion also does not say when the outcome is partial, and two of three values is the rule used here. The outcome rests on an assumption.
"""
T['c037']="""
**Result: partially reproduced.** ON medication the ERP to standards at FCz is larger than in controls from 262 to 1500 ms (cluster mass 1928 against a threshold of 287, p = 0.002). OFF medication no cluster survives: the largest has mass 32 against 245. The OFF difference over 400 to 700 ms has the same direction and is smaller (1.15 against 1.51, t = 1.95 against 3.18). All readings, seeds and checks give this outcome.
"""
T['c040']="""
**Result: reproduced.** ON medication the novel ERP at FCz is larger than in controls from 130 to 296 ms and from 1048 to 1500 ms. OFF medication no cluster is significant (largest mass 111 against 219), and the difference over the time of the ON clusters has the same sign (1.34, ON 2.11). All readings, seeds and checks agree.
"""
T['c043']="""
**Result: partially reproduced.** The PD minus control difference is positive at Fz and FCz in all six contrasts. It is significant at FCz in all three conditions ON medication (t = 3.18, 2.36 and 3.03) and at neither site OFF medication (smallest p 0.057, standards at FCz). Under the template rule for blinks, the OFF difference to targets at Fz reaches p = 0.045, which would make the claim reproduced, and with the VEOG at 1 to 20 Hz it reaches p = 0.043. The outcome therefore depends on the blink rule and on a p value close to the threshold."""+A
T['c046']="""
**Result: reproduced.** The P3a is larger in both medication states and in neither significantly: ON t = 1.62, p = 0.11, OFF t = 0.99, p = 0.32 (the paper has 1.90 and 1.56). The code's measure, the mean from 324 to 376 ms, gives 1.51 and 0.81. All readings and checks agree.
"""
T['c049']="""
**Result: partially reproduced.** Both t values fall when the high-pass filter is raised to 1 Hz (ON 0.37, OFF 0.65), and the group difference is nearly gone, but it stays positive where the paper reports -.25 and -.75. All readings and checks give this. With the code's measure and the cut recording left out, the ON value is 0.00.
"""
T['c052']="""
**Result: reproduced.** None of the five contrasts has a significant cluster. The largest is in the novel ERP (mass 22 against 199, p = 0.41). All readings, seeds and checks agree, and so does flipping signs within pairs.
"""
T['c057']="""
**Result: not reproduced.** The controls' ERP at Fz does not get smaller. From 400 to 700 ms it is 0.86 higher in the last third than in the first (t = 1.50, p = 0.15), and no cluster in the whole epoch is significant (largest mass 42 against 123). Under the template rule for blinks the increase is larger (1.31, p = 0.021) and still no cluster survives. All seeds and checks agree. The direction is opposite to the paper's words, and fits its curves only if they show first minus last third, as the paper's Methods and Step3 have it. Simulated groups without a change get a significant cluster in 6.8% of cases with the code's permutation and 6.0% with sign flips, so the way of permuting does not explain the result.
"""
T['c060']="""
**Result: partially reproduced.** ON medication the ERP at Fz changes over the task at about the paper's time, in the opposite direction. It is lower in the last third from 650 to 826 ms (mass 282 against 134, p = 0.009), and the mean from 700 to 900 ms falls by 1.93 (t = -2.96, p = 0.007), in 17 of 24 people. One person falls by 11.04; without them the test gives p = 0.010. The criterion counts a cluster of opposite sign as partial, because the sign the paper used is in doubt. OFF medication no cluster is significant. All readings, seeds and checks agree.
"""
T['c063']="""
**Result: not reproduced.** PD and controls differ in the direction opposite to the paper's words. The ERP at Fz rises over the task in controls and falls in PD, so the change is lower in PD, by 2.08 ON (t = -2.55, p = 0.014) and 1.63 OFF (t = -2.47, p = 0.017) over 400 to 700 ms. This is not less habituation in PD. ON the cluster from 578 to 732 ms is significant (mass 197 against 144); OFF none is (83 against 122, p = 0.10). At FCz neither contrast differs (p = 0.51 and 0.86).

Two clusters of opposite sign would count as partial. The template rule for blinks gives both, and so does the first of the two ICA restarts; with the VEOG at 1 to 20 Hz there is neither. A group difference in the mean change at Fz is in the data under all of them (p from 0.001 to 0.030). Its direction is what fails, and whether its clusters survive correction depends on how blinks are removed."""+A
T['c066']="""
**Result: reproduced.** With the Laplacian the group difference is still found at Fz, with the sign found in voltage (PD lower). ON it is significant in the 400 to 700 ms map (t = -2.31, p = 0.025) and not as a cluster. OFF it is significant in both, with a cluster from 374 to 712 ms and t = -3.29. Few other sites are significant: P3 ON, PO3 and AF4 OFF, all of opposite sign. FCz does not differ. All readings, seeds and checks agree.

This outcome says only that the difference found in this notebook is local to Fz. The criterion takes the sign from the voltage result here, and that sign is opposite to the paper's words, so it does not support less habituation in PD.
"""
T['c069']="""
**Result: not reproduced.** OFF medication, rho is 0.39 (p = 0.054) with the change as first minus last third, and 0.32 (p = 0.13) without the patient diagnosed 20 years ago. The paper has .50 and .43. The correlation has the paper's sign only for first minus last. More years since diagnosis then go with a larger drop of the ERP in the last third, which is more habituation and not less.

The p value sits on the threshold. The template rule for blinks (0.41, p = 0.044), the code's medication labels (0.40, p = 0.049), the VEOG at 1 to 20 Hz (0.40, p = 0.048) and one of two ICA restarts (0.40, p = 0.045) all bring it just under 0.05, which would be partial. On another processor the main reading did so too. Under no reading does the first value come within 0.05 of .50, or the test without the outlier become significant, so the claim is not fully reproduced under any."""+A
T['c072']="""
**Result: reproduced.** ON medication the correlation is not significant: rho = 0.29 for first minus last third, p = 0.17 (n = 24). The paper has .10. All readings and checks agree. The value is not far below the OFF one (0.39), so the data do not show that the two states differ.
"""
T['c075']="""
**Result: not reproduced.** The correlation is not specific to frontal midline sites. It is highest at C5 (0.46), significant at C5 and PO7, and just short of the threshold at Fz (0.39, p = 0.054). FCz shows none (0.06). The template rule for blinks, the code's medication labels, the VEOG at 1 to 20 Hz and one of two ICA restarts bring Fz just under 0.05, which would be partial, with C5 still in the list. With 60 electrodes and no correction, about three are expected below 0.05 by chance."""+A
T['c078']="""
**Result: reproduced.** None of the twenty tests of the two readings of the site has a significant cluster. The nearest to its threshold in the main reading (a) is the controls' change to standards at Fz (mass 72 against 126, p = 0.11).

This is a fragile result. With the template rule for blinks, controls change to standards at Fz from 1060 to 1374 ms (p = 0.015), and ON patients to targets at POz from 1412 to 1500 ms (p = 0.041), which would be not reproduced. Both ICA restarts also give the controls' change at Fz (p = 0.016), and the VEOG at 1 to 20 Hz comes close (p = 0.051). The absence of a change for standards is therefore not firmly shown."""+A
T['c082']="""
**Result: reproduced.** The controls' phase consistency at FCz is highest at 2.41 Hz, 348 ms after the sound (0.483). Over all sessions the maximum is at the same frequency (0.444). All readings, the checks and the code's wavelet width put it between 2.2 and 2.7 Hz.
"""
T['c087']="""
**Result: reproduced.** In controls phase consistency is higher in the first third than in the last over a cluster from 1.4 to 4.6 Hz and 0 to 1072 ms (mass 10363 against 4115, p = 0.003). A later cluster at 2.1 to 4.9 Hz has the opposite sign and is not significant (p = 0.083). All readings, seeds, checks, the code's wavelet width, 1000 permutations and sign flips agree.
"""
T['c090']="""
**Result: reproduced.** Neither PD state has a significant cluster: ON the largest mass is 922 against 3850 (p = 0.55), OFF 482 against 3737 (p = 0.86). All readings, seeds, checks and variants agree.
"""
T['c093']="""
**Result: reproduced.** The decline is larger in controls than OFF medication over a cluster from 1.5 to 3.3 Hz and 12 to 750 ms (mass 4215 against 3381, p = 0.029). The five seeds, the three checks and the code's own test and wavelet width agree. The result is not far from the threshold, and two readings miss it: the template rule for blinks (p = 0.056) and the code's medication labels (p = 0.069), which would be partial."""+A
T['c096']="""
**Result: reproduced.** In the 2 to 4 Hz band 315 of 6759 points have p <= 0.05 with the larger decline in controls, and no cluster survives correction (largest mass 400 against 3612, p = 0.91). All readings, seeds, checks and variants agree.

The uncorrected part is weak evidence. The criterion asks for one point only, and that is easy to meet by chance: when the labels of controls and ON patients are shuffled, 72% of shuffles have such a point, and 18% have as large a share of points as the 4.7% found here.
"""
T['c099']="""
**Result: reproduced.** Three factors match. One has its loading at 364 ms and its map largest at FCz (P3a-like), one at 510 ms and Fz (novelty-P3-like), and one at 680 ms and Pz (P3b-like). Both readings of the P3a range, all readings and checks of the preprocessing, and ten factors in place of seven agree.

The late factors are looked for up to 1000 ms. The criterion does not name that limit; it is a choice made here. Without it the same three factors are matched under every reading.
"""
T['c102']="""
**Result: reproduced.** Both later factors carry the group difference with the sign found in voltage (PD lower). At Fz the novelty-P3-like factor gives t = -2.68 ON and -2.82 OFF, and the P3b-like factor -3.02 ON and -1.92 OFF (p = 0.061). The P3a-like factor shows none (t = 0.29 and 0.23). The three checks agree. With the template rule for blinks only the novelty-P3-like factor holds, which would be partial.

As for the Laplacian, reproduced means only that a difference exists in both factors, in this notebook's own direction. That direction is opposite to the paper's words, so the result does not support less habituation in PD."""+A
T['c104']="""
Trial selection, features and the classifier (shared method G), with the readings of O3, O7 and O8.

The paper does not name the correlation between confidence and years since diagnosis (O6), and the criteria treat this in two ways. The criterion of `fig5c-confidence-years-dx-on-only` is met when one reading meets it, so the better of Spearman and Pearson counts there. The criteria of the two claims on Figure 6C ask for both to be run and do not say which decides. There Spearman decides, as an assumption, because Step3 uses it for the other correlations with years since diagnosis. Pearson is printed beside it.
"""
T['c108']="""
**Result: reproduced.** OFF medication against controls in the novelty condition is classified with 84% accuracy (sensitivity 80, specificity 88), where the paper has 82%. It is the highest of the six contrasts. Every reading gives 80 to 86%, the checks 80 to 84%, and the four further seeds 82%. The lead over the other OFF conditions is small: OFF standards have 80%, and reach the same 82% under one seed.
"""
T['c111']="""
**Result: partially reproduced.** Novel sounds give the highest accuracy in both states: ON 68% (standards 58, targets 54) and OFF 82% (standards 76, targets 76). The two states are not alike, as OFF is 14 points higher and the criterion allows 8.2. All readings, seeds and checks agree, with differences of 12 to 18 points. With the code's medication labels, novel sounds only equal targets ON medication (66%).
"""
T['c114']="""
**Result: reproduced.** ON medication, confidence in the novelty condition correlates with years since diagnosis (Spearman 0.43, p = 0.033), and OFF medication no condition does (0.23 to 0.34, p from 0.092). This meets the criterion, and it is weak evidence for the claim.

- It holds for Spearman only. Pearson gives 0.30 (p = 0.15) for ON, which would be not reproduced.
- Three of the five seeds miss it, with p from 0.051 to 0.058 for ON. Of 100 further draws of the trials, 75% give reproduced and 22% not reproduced.
- The data do not show that ON and OFF differ. A paired bootstrap of ON minus OFF gives a 95% interval from -0.33 to 0.70 for novel sounds.
- With the VEOG at 1 to 20 Hz the ON correlation is 0.39 (p = 0.057), which would be not reproduced. Squared amplitude with the template rule gives a significant OFF correlation as well, which would be partial.
- Confidence is the absolute distance from the boundary, so patients classified wrongly with confidence count as well. The signed distance shows no relation (ON 0.10, OFF 0.22).

Without the patient with most years the values are 0.44 (p = 0.032) ON and 0.30 (p = 0.15) OFF."""+A+S
T['c119']="""
**Result: reproduced.** In the mean over ON and OFF, all novel trials give 74%, the thirds 64, 71 and 67%, and the difference between last and first 40%, below chance. All seeds and checks agree. The second part depends on how the difference is formed. With the spectra of trial-by-trial differences it gives 72%, and with the spectrum of the averaged difference 66%, and then it is not the lowest."""+A
T['c122']="""
**Result: reproduced.** The mean over ON and OFF rises from 63 to 69 and 71%, so the claim holds under reading (b). It comes from OFF medication alone, 64, 72 and 84%. ON medication accuracy is 62, 67 and 58%, lower in the last third than in the first, so reading (a) fails.

The steps between thirds are one or two people of 50, and the steady rise is not stable. One of the five seeds gives 65, 68 and 68%, squared amplitude 64, 66 and 65%, and the VEOG at 1 to 20 Hz 66, 69 and 68%, all of which would be partial. Of 100 further draws of the trials, 48% give a mean that rises steadily."""+A+S
T['c125']="""
**Result: reproduced.** OFF medication, the Spearman correlation rises from 0.20 to 0.35 and 0.52 (p = 0.008 in the last third), and is positive but small for the difference (0.14, p = 0.50). Pearson gives the same pattern (0.02, 0.36, 0.70 and 0.13). All five seeds and all checks agree, and so do 93% of 100 further draws of the trials; the others are partial.

Two things limit this. The correlation for the difference is so close to zero that its sign can change with small differences in the preprocessing; on another processor it was -0.02, which would be partial. And with 25 patients the rise itself is uncertain: the bootstrap interval of last minus first third runs from -0.26 to 0.86. The rise also depends on choices. Squared amplitude has no steady rise, and with the trial order the paper's code leaves, the pattern is gone (0.44, 0.19, 0.33)."""+A
T['c128']="""
**Result: partially reproduced.** ON medication, the Spearman correlation is 0.33, 0.34 and 0.16 over the thirds. The last third is below the first without a steady fall, which is partial. None of the three is significant, and the bootstrap interval of last minus first third runs from -0.70 to 0.44, so the fall is not shown to be more than chance.

The steady fall comes and goes. Of the five seeds one gives it, and so do 12% of 100 further draws of the trials; 87% are partial. Pearson falls steadily (0.37, 0.20, 0.01) under the claim's seed and in 34% of the draws. Spearman decides here, as explained at the start of this part. The code's medication labels, the matched set cut to the short recording and both ICA restarts also give a steady fall. Squared amplitude and the code's trial order give no fall."""+A+S
T['c134']="""
**Result: reproduced.** The median over all 200 repeats is 29.5 features, 1.0% of 3000, as in the paper. The contrasts differ, with medians of 23 and 28.5 OFF (all novel trials, last third) and 34.5 and 33 ON, so reading (a) fails for one of four and (b) holds.

The number is not stable. The five seeds give 29.5, 24, 21.5, 27 and 29, and two of them fall below the tolerance of 25 to 35 and would be not reproduced. The medians of single contrasts run from 8 to 52.5 over the seeds. Taking the 5% as percentage points gives 27. Of the variants, the code's medication labels (21.5), the template rule with squared amplitude (24) and the code's trial order (24) fall below the tolerance. What holds in all of them is that about 1% of the features is enough (0.7 to 1.0%).

The accuracies after removal, 71 to 84% here, are optimistic. They are measured on the same held-out pairs that decided which features to keep, as in the paper's procedure. No claim uses them."""+A+S
T['c137']="""
**Result: reproduced.** Delta has the highest share of kept features in all four contrasts (1.50, 1.84, 1.70 and 1.53%, against at most 1.68% in any other band of the same contrast). The five seeds agree. The lead is often small, 1.53 against 1.42% for theta in one contrast. In that contrast, ON with the last third, other choices put another band first and give three of four: squared amplitude alone and with the template rule, the code's medication labels, the matched set cut to the short recording, bands by true frequency, and the VEOG at 1 to 20 Hz."""+A
T['c140']="""
**Result: partially reproduced.** Midline sites keep more delta features than the others in two of four contrasts (2.08 against 1.44% and 2.83 against 1.39%), and slightly fewer in the other two (1.75 against 1.85% and 1.67 against 1.70%). The result is not stable: over the five seeds midline is higher in 2, 4, 3, 2 and 2 contrasts, so one seed gives reproduced. Squared amplitude, the template rule and the matched set cut to the short recording give four of four, which would be reproduced as well. Pz is below the mean of the other sites in three of the four contrasts, so parietal midline is not heavily represented here."""+A+S
for i,v in T.items(): put(i,v)
# DIFFER for target counts, tag for the VEOG table
if 'DIFFER["target-counts-accurate"]' not in src('c027'):
    sub('c027','print("-->", OUT["target-counts-accurate"])','''second = [100 * ok[v["first visit"] == x].mean() for x in ("OFF", "ON")]         # ON, OFF if the counts were of the second visit
hits = sum((second[0] == 100, res["CTL"][0] == 100, abs(second[1] - 92) <= 4))
DIFFER["target-counts-accurate"] = [] if "NNPR"[hits] == SHORTNAME_INV[OUT["target-counts-accurate"]] else [f"counts of the second visit: {SHORTNAME['NNPR'[hits]]}"]
print("-->", OUT["target-counts-accurate"], "; readings that differ:", DIFFER["target-counts-accurate"] or "none")''')
    sub('c027','DIFFER["target-counts-accurate"] = [] if "NNPR"[hits] == SHORTNAME_INV[OUT["target-counts-accurate"]] else [','DIFFER["target-counts-accurate"] = [] if SHORTNAME["NNPR"[hits]] == OUT["target-counts-accurate"] else [')
C['r101']['metadata']['tags']=['finding-veog-channel']
# summary
assumed="target-counts-accurate fig1-topography-frontal-midline fig2a-pd-ctl-change-differs fig2c-off-habituation-years-dx fig2c-off-correlation-frontal-midline habituation-novel-only fig3c-ctl-off-itpc-change fig4c-habituation-not-one-component fig5c-confidence-years-dx-on-only fig6b-tertiles-lower-difference-lowest fig6b-accuracy-increases-over-tertiles fig6c-off-correlation-grows fig6c-on-correlation-falls fig7-about-thirty-features fig7-delta-most-discriminating fig7-midline-features".split()
seed="fig5c-confidence-years-dx-on-only fig6b-accuracy-increases-over-tertiles fig6c-on-correlation-falls fig7-about-thirty-features fig7-midline-features".split()
L=src('c141').split('\n'); out=[]
for l in L:
    m=re.search(r'\(`([a-z0-9-]+)`\) \| ([a-z ]+) \|',l)
    if m:
        l=l[:m.end()]+(" yes |" if m[1] in assumed else "  |")+(" yes |" if m[1] in seed else "  |")
    out.append(l)
s='\n'.join(out); i=s.index("The numbers of Table 1"); j=s.index("The next cell prints")
s=s[:i]+"""The numbers of Table 1 and the classification of OFF patients against controls (84%, the paper has 82%) come out as reported, as do the decline of phase consistency in controls and its absence in PD. The late ERP enhancement holds ON medication and is weaker OFF.

The change of the ERP over novel trials at Fz differs between the groups in the direction opposite to the paper's words: it rises over the task in controls and falls in PD. The Methods and the code compute the first third minus the last, and the words fit last minus first, so the paper's words and its computation may disagree. The two claims on this change that are reproduced (Laplacian and components) show only that a difference exists. They do not support less habituation of the ERP in PD. OFF medication, more years since diagnosis go with a larger drop of the ERP, not a smaller one.

The correlations of classifier confidence with years since diagnosis depend on the feature, the coefficient, the order of trials or the draw of trials, and no test here shows that ON and OFF differ. The number of features that are enough varies with the seed, between 21.5 and 29.5.

"""+s[j:]
put('c141',s)
sub('c143',"and the infomax ICA is fitted with another optimiser, to every second sample.","and the infomax ICA is fitted with another optimiser, to every second sample. The numerical libraries are held to one instruction set (AVX2), so that machines agree.")
sub('c143',"- The variants of Figure 7 use 20 repeats, not 50.","- The variants of Figure 7 use 20 repeats, not 50.\n- Slightly fewer trials are rejected than in the paper: matched counts are 27 to 29, where the paper has 23 to 29.")
sub('c143',"counts exist for one visit per person.","there is one pair of counts per person, and the sheet does not say from which visit.\n- In 10 of 75 recordings the VEOG channel has little in common with Fp1 and Fp2, so it may not have recorded the blinks.")
for c in nb['cells']:
    if c['cell_type']=='markdown':
        s=''.join(c['source'])
        for l in s.split('\n'):
            if l.startswith('>') or l.startswith('|'): continue
            assert '—' not in l and 'rather' not in l and 'TODO' not in l,(c['id'],l[:80])
json.dump(nb,open(P,'w'),indent=1,ensure_ascii=False); open(P,'a').write('\n')
E
cd  cp entries/cavanagh-2018/reproduce_cavanagh_2018.ipynb $TMPDIR/dev/before_text.ipynb; tail -c 50 entries/cavanagh-2018/reproduce_cavanagh_2018.ipynb | xxd | tail -2; python3 $TMPDIR/dev/text.py && git diff --stat; sed -i 's/runtime_minutes: 28/runtime_minutes: 50/' entries/cavanagh-2018/entry.yaml; python tools/entry.py check entries/cavanagh-2018 | tail -20; bash $TMPDIR/dev/go.sh t c027; tail -5 $TMPDIR/dev/out_t; grep -c "one person" /dev/null; sed -n '/#### c077/,$p' $TMPDIR/dev/out_b | grep -A30 "reading (b)" | grep -E "^\[|POz|FCz" | head -12 | cut -c1-140; date -u
```

```
00000020: 6f72 6d61 745f 6d69 6e6f 7222 3a20 350a  ormat_minor": 5.
00000030: 7d0a                                     }.
 entries/cavanagh-2018/oddball.py                   | 113 ++++--
 entries/cavanagh-2018/oddball_stats.py             |  64 ++--
 .../cavanagh-2018/reproduce_cavanagh_2018.ipynb    | 399 +++++++++++++++++----
 3 files changed, 444 insertions(+), 132 deletions(-)
0 error(s)
--> partially_reproduced ; readings that differ: ['counts of the second visit: not_reproduced']
/tmp/claude-1001/dev/out_t
#### c001   (0 s) #### c002 --   (0 s) #### c004 --   (0 s) #### c006   (0 s) #### c027 --   (0 s) 
Thu Dec 31 17:21:44 UTC 2026
CTL with the entry of 75 read as 15: 100.0 %
columns of the sheet around the counts: ['Group', '1st Visit Meds Status', 'Oddball Count Block 1', 'Oddball Count Block 2', 'Where Accel (left or right)']
if the counts were of the second visit: ON 91.7%, OFF 100.0%; all patients together 96.0% (24 of 25)
--> partially_reproduced ; readings that differ: ['counts of the second visit: not_reproduced']
  (0 s)
0
reading (b), FCz for standards and POz for targets:
[reproduced] main: VEOG rule
    standard FCz ON: mass 32/105, p = 0.356, significant none
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import json,re
P='entries/cavanagh-2018/reproduce_cavanagh_2018.ipynb'
nb=json.load(open(P))
c=next(c for c in nb['cells'] if c['id']=='r102'); s=''.join(c['source'])
a=s[s.index("- In the other 14"):s.index("- In a few recordings")]
b="""- In the other 14 the removed component is not shown to hold blinks. In 9 of them there is little to find, as Fp1 and Fp2 correlate below 0.3 with the VEOG before anything is removed, where the median over all recordings is 0.92. One more recording, `sub-006_ses-02`, has the same. Either these people blinked little or the VEOG channel did not record the blinks. In `sub-002` the VEOG has an SD of about 120 in both sessions, where most recordings have several thousand. Four of the 10 have the high kurtosis at Fp1 and Fp2 that blinks or other large artifacts give.
"""
s=s.replace(a,b); c['source']=s.splitlines(True)
json.dump(nb,open(P,'w'),indent=1,ensure_ascii=False); open(P,'a').write('\n')
# README
assumed="Target counts within one|PD larger at frontal|PD change over|OFF, change corr|OFF correlation spec|No change over trials|Decline larger in controls than OFF|Change differs in both|Classifier confidence|Thirds classify|Accuracy rises|OFF, confidence|ON, the same|About 30|Delta band|Midline".split('|')
seed="Classifier confidence|Accuracy rises|ON, the same|About 30|Midline".split('|')
R='entries/cavanagh-2018/README.md'; t=open(R).read(); o=[]
for l in t.split('\n'):
    m=re.match(r'\| (.+) \| (Reproduced|Partially reproduced|Not reproduced)( \(.*)? \|$',l)
    if m:
        l=f"| {m[1]} | {m[2]}"+(" (assumption)" if any(m[1].startswith(x) for x in assumed) else "")+(" (seed)" if any(m[1].startswith(x) for x in seed) else "")+" |"
    o.append(l)
t='\n'.join(o)
a="would change; \"seed\" marks one that is not the same under all five seeds.\n"; assert a in t
t=t.replace(a,a+"""
"Reproduced" for the two claims on the change over novel trials after a Laplacian and in the PCA
factors means that a group difference exists. Its direction is opposite to the paper's words: the ERP
at Fz rises over the task in controls and falls in PD.
""")
a="It takes about 30 minutes on 4 CPUs, half of it\n  streaming and preprocessing the recordings."; assert a in t
t=t.replace(a,"It takes about 50 minutes on 4 CPUs, more\n  than half of it streaming and preprocessing the recordings. It needs a processor with AVX2.")
open(R,'w').write(t)
E
grep -n "assumption)\|(seed)" entries/cavanagh-2018/README.md | wc -l; grep -n "—\|–\|rather" entries/cavanagh-2018/*.py entries/cavanagh-2018/README.md | head; git diff entries/cavanagh-2018/README.md | grep "^[+-]"; sed -n 1,40p entries/cavanagh-2018/oddball_stats.py; df -h /tmp | tail -1; free -g | sed -n 2p
```

```
16
--- a/entries/cavanagh-2018/README.md
+++ b/entries/cavanagh-2018/README.md
-| Target counts within one: ON and CTL 100%, OFF 92% | Partially reproduced |
+| Target counts within one: ON and CTL 100%, OFF 92% | Partially reproduced (assumption) |
-| Accuracy rises from the first to the last third | Reproduced (seed) |
-| OFF, confidence and years: correlation grows over thirds | Reproduced (assumption) (seed) |
+| Accuracy rises from the first to the last third | Reproduced (assumption) (seed) |
+| OFF, confidence and years: correlation grows over thirds | Reproduced (assumption) |
-| Midline areas heavily represented | Partially reproduced (seed) |
+| Midline areas heavily represented | Partially reproduced (assumption) (seed) |
+"Reproduced" for the two claims on the change over novel trials after a Laplacian and in the PCA
+factors means that a group difference exists. Its direction is opposite to the paper's words: the ERP
+at Fz rises over the task in controls and falls in PD.
+
-- `reproduce_cavanagh_2018.ipynb`: the analysis. It takes about 30 minutes on 4 CPUs, half of it
-  streaming and preprocessing the recordings.
+- `reproduce_cavanagh_2018.ipynb`: the analysis. It takes about 50 minutes on 4 CPUs, more
+  than half of it streaming and preprocessing the recordings. It needs a processor with AVX2.
"""Tests, component analysis and classification for the entry on Cavanagh et al. (2018).
[... 41 more lines not kept]
```

**Agent calls Bash**

```bash
cd  date -u; python tools/entry.py all entries/cavanagh-2018 2>&1 | tail -30; date -u
```

```
Thu Dec 31 17:22:07 UTC 2026
Installed kernelspec registry-cavanagh-2018 in executed/cavanagh-2018/.venv/share/jupyter/kernels/registry-cavanagh-2018
0 error(s)
pass  reproduce_cavanagh_2018.ipynb  (2723 s)
Thu Dec 31 18:07:52 UTC 2026
```

**Agent**

The clean run passed in 45 minutes, inside the 60-minute limit. Next I'll check that its output matches the numbers the conclusions were written from.

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import json,re,os
nb=json.load(open('executed/cavanagh-2018/reproduce_cavanagh_2018.ipynb'))
D=os.environ['TMPDIR']+'/dev/'
ex={}
for c in nb['cells']:
    if c['cell_type']=='code':
        ex[c['id']]=''.join(''.join(o.get('text','')) for o in c['outputs'] if o['output_type']=='stream')
        for o in c['outputs']:
            if o['output_type']=='error' or o.get('name')=='stderr': print('ERR',c['id'],str(o)[:200])
dev={}
for f in ('out_a','out_b','out_c','out_d','out_e','out_fig7','out_t'):
    for m in re.finditer(r'#### (\w+)\n(.*?)\n?  \(\d+ s\)\n',open(D+f).read(),re.S): dev[m[1]]=m[2]
bad=0
for k,v in dev.items():
    a=[l.rstrip() for l in v.strip().split('\n')]; b=[l.rstrip() for l in ex.get(k,'').strip().split('\n')]
    d=[(x,y) for x,y in zip(a,b) if x!=y]
    if d or len(a)!=len(b):
        bad+=1; print(k,len(a),len(b),len(d)); [print('   dev',x[:200],'\n   run',y[:200]) for x,y in d[:2]]
print('cells compared',len(dev),'different',bad); print(ex['c142'])
print(ex['c024'][-1500:]); 
E
```

```
c004 1 1 1
   dev 75 recordings read and preprocessed in 0.0 min 
   run 75 recordings read and preprocessed in 26.6 min
c131 1 1 1
   dev 14 settings x 4 contrasts x 50 or 20 repeats x 3000 features in 19.7 min 
   run 14 settings x 4 contrasts x 50 or 20 repeats x 3000 features in 13.9 min
cells compared 48 different 2
                                                     outcome five seeds agree
table1-groups-matched                             reproduced                 
target-counts-accurate                  partially_reproduced                 
updrs-no-medication-change                        reproduced                 
years-dx-levodopa-dose                            reproduced                 
fig1-standard-enhanced-in-pd            partially_reproduced             True
fig1-novel-enhanced-on                            reproduced             True
fig1-topography-frontal-midline         partially_reproduced                 
p3a-trend-larger-in-pd                            reproduced                 
p3a-highpass-1hz-reverses-trend         partially_reproduced                 
no-on-off-eeg-differences                         reproduced             True
fig2a-controls-habituate                      not_reproduced             True
fig2a-on-sensitization                  partially_reproduced             True
[... 63 more lines not kept]
```

**Agent**

The clean run gives exactly the numbers I wrote from: all 48 cells I compared differ only in their timing lines. Now the attempt record.

**Agent calls Bash**

```bash
cd  for k in c086 c089; do sed -n "/#### $k/,/#### c09/p" $TMPDIR/dev/out_c | awk '/four further/{s=1} /^checks/{s=0} s' | grep threshold | cut -c1-190; done; sed -n '/#### c065/,/#### c068/p' $TMPDIR/dev/out_b | grep -c x; python3 - <<'E'
import yaml
t=open('attempts/cavanagh-2018-01.yaml').read(); d=yaml.safe_load(t)
for w in (90,95,99,100,105,110):
    print(w, yaml.safe_dump(d,sort_keys=False,allow_unicode=True,width=w)==t)
from collections import Counter
c=Counter(x for o in d['outcomes'] for x in o.get('deviations',[]))
for x,n in c.most_common(): 
    if n>1: print(n,'|',x)
E
sed -n '/#### c105/,/#### c107/p;' $TMPDIR/dev/out_e | head -3; sed -n '/#### c098/,/#### c101/p' $TMPDIR/dev/out_c | grep -A12 "ten factors" | cut -c1-200; ls transcripts/cavanagh-2018; grep -n "by:" attempts/cavanagh-2019-01.yaml
```

```
CTL, first minus last third: threshold 4137; largest clusters: 1.4-4.6 Hz, 0-1072 ms, +, mass 10363, p = 0.004 *; 2.1-4.9 Hz, 934-1484 ms, -, mass 3145, p = 0.077; 22.5-42.6 Hz, 150-196 
    CTL, first minus last third: threshold 3994; largest clusters: 1.4-4.6 Hz, 0-1072 ms, +, mass 10363, p = 0.005 *; 2.1-4.9 Hz, 934-1484 ms, -, mass 3145, p = 0.077; 22.5-42.6 Hz, 150-196 
    CTL, first minus last third: threshold 3879; largest clusters: 1.4-4.6 Hz, 0-1072 ms, +, mass 10363, p = 0.005 *; 2.1-4.9 Hz, 934-1484 ms, -, mass 3145, p = 0.075; 22.5-42.6 Hz, 150-196 
    CTL, first minus last third: threshold 4167; largest clusters: 1.4-4.6 Hz, 0-1072 ms, +, mass 10363, p = 0.002 *; 2.1-4.9 Hz, 934-1484 ms, -, mass 3145, p = 0.088; 22.5-42.6 Hz, 150-196 
    ON: threshold 3938; largest clusters: 6.3-11.9 Hz, 148-360 ms, +, mass 922, p = 0.566; 10.1-15.1 Hz, 656-796 ms, -, mass 897, p = 0.581; 1.1-1.4 Hz, 1256-1500 ms, +, mass 506, p = 0.855
    OFF: threshold 3571; largest clusters: 3.3-4.6 Hz, 144-352 ms, +, mass 482, p = 0.864; 2.6-3.1 Hz, 454-600 ms, -, mass 348, p = 0.949; 1.6-1.9 Hz, 894-1124 ms, +, mass 345, p = 0.950
    ON: threshold 3890; largest clusters: 6.3-11.9 Hz, 148-360 ms, +, mass 922, p = 0.556; 10.1-15.1 Hz, 656-796 ms, -, mass 897, p = 0.572; 1.1-1.4 Hz, 1256-1500 ms, +, mass 506, p = 0.848
    OFF: threshold 3742; largest clusters: 3.3-4.6 Hz, 144-352 ms, +, mass 482, p = 0.860; 2.6-3.1 Hz, 454-600 ms, -, mass 348, p = 0.947; 1.6-1.9 Hz, 894-1124 ms, +, mass 345, p = 0.948
    ON: threshold 3845; largest clusters: 6.3-11.9 Hz, 148-360 ms, +, mass 922, p = 0.556; 10.1-15.1 Hz, 656-796 ms, -, mass 897, p = 0.570; 1.1-1.4 Hz, 1256-1500 ms, +, mass 506, p = 0.851
    OFF: threshold 3704; largest clusters: 3.3-4.6 Hz, 144-352 ms, +, mass 482, p = 0.862; 2.6-3.1 Hz, 454-600 ms, -, mass 348, p = 0.941; 1.6-1.9 Hz, 894-1124 ms, +, mass 345, p = 0.943
    ON: threshold 3824; largest clusters: 6.3-11.9 Hz, 148-360 ms, +, mass 922, p = 0.543; 10.1-15.1 Hz, 656-
[... 83 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/rec.py <<'E'
import yaml
P='attempts/cavanagh-2018-01.yaml'; d=yaml.safe_load(open(P)); O={o['claim']:o for o in d['outcomes']}
def dev(o,start,new):
    i=[k for k,x in enumerate(o['deviations']) if x.startswith(start)]; assert len(i)==1,(o['claim'],start,len(i)); o['deviations'][i[0]]=new
o1same="Open detail O1. The authors picked blink components by eye, numbered for their own decomposition (Step1), so the two automatic rules in their APPLE_PDDys.m are run in place of it; both give this outcome."
o1diff=("Open detail O1. The authors picked blink components by eye, numbered for their own decomposition (Step1), so the two automatic rules in their APPLE_PDDys.m are run in place of it, and they give different outcomes. "
 "Assumed is the rule on the correlation with the VEOG (z over 3, or the largest), because it uses a direct recording of the eye and is listed first in the claims file, written before the data were opened. "
 "It uses the raw VEOG, as the script does. The median correlation of Fp1 and Fp2 with the VEOG falls from 0.92 to 0.08 (0.07 under the other rule); it stays above 0.5 in 5 recordings under this rule and in 8 under the other.")
for o in d['outcomes']:
    for k,x in enumerate(o.get('deviations',[])):
        if 'It was fixed before any result was seen' in x: o['deviations'][k]=o1diff
        if x.startswith('The components are fitted with another optimiser'):
            o['deviations'][k]="The components are fitted with another optimiser of the same model (logistic infomax by Picard, on every second sample) in place of runica, which the paper's code calls without options. The numerical libraries are held to one instruction set, because the last digits, and with them the solution for a few recordings, otherwise depend on the processor."
dev(O['fig7-midline-features'],'Open detail O1',o1diff)
Qc="Question for the authors: which components were removed from each recording, and what did they look like (Step1 lists them by number only)?"
Qs="Question for the authors: is Figure 2A first minus last third, as the Methods and Step3 have it, or last minus first, as its legend says?"
Qm="Question for the authors: in which session was patient 820 ON medication, and which label did the published analysis use?"
N={}
N['target-counts-accurate']="Reading (a), people within one in both blocks, gives ON 100% (13 people), CTL 95.8% (23 of 24) and OFF 91.7% (11 of 12); (b) blocks 100, 97.9 and 95.8%; (c) mean count 100, 95.8 and 91.7%, total count 100, 91.7 and 91.7%. ON and OFF match under each and CTL under none. The CTL value fails on one entry, 75 for participant 892 in block 1 (15 targets were played); with it read as 15, CTL is 100%. If the counts were from the second visit, ON would be 91.7% and OFF 100%, and the outcome not reproduced. All patients together have 96.0% (24 of 25). Question for the authors: from which visit are the target counts in PDDys_4BIDS.xlsx?"
N['fig1-standard-enhanced-in-pd']="ON against CTL, a cluster from 262 to 1500 ms with PD larger (mass 1928, threshold 287, p = 0.002). OFF against CTL, no significant cluster (largest mass 32, threshold 245, p = 0.195), although the mean from 400 to 700 ms is larger by 1.15 (t = 1.95; ON 1.51, t = 3.18). Under the five seeds the thresholds are 228 to 287 (ON) and 195 to 298 (OFF), p 0.001 to 0.002 and 0.187 to 0.197, and the outcome is the same. The three checks (VEOG at 1 to 20 Hz, two ICA restarts) agree."
N['fig1-novel-enhanced-on']="ON against CTL, clusters from 1048 to 1500 ms (mass 542, threshold 211, p = 0.014) and 130 to 296 ms, PD larger. OFF against CTL, none (largest mass 111, threshold 219, p = 0.095); over the time of the ON clusters the mean difference is 2.11 ON and 1.34 OFF. Over the five seeds p is 0.014 to 0.017 (ON) and 0.084 to 0.104 (OFF), same outcome. The three checks agree."
N['fig1-topography-frontal-midline']="Positive at both sites in 6 of 6 contrasts. ON significant at FCz for standards (t = 3.18, p = 0.003), targets (2.36, 0.022) and novels (3.03, 0.004). OFF not significant at either site (FCz standards p = 0.057, Fz targets p = 0.076). With the template rule for blinks OFF targets at Fz have p = 0.045 and the outcome is reproduced; the other readings give the same as the main one. Of the checks, the VEOG at 1 to 20 Hz gives reproduced too (OFF targets at Fz p = 0.043), and the two ICA restarts agree with the main result. PD is larger at central sites near the midline (CP1, C1, CPz, C3, CP3, Cz) as well. "+Qc
N['p3a-trend-larger-in-pd']="ON t(48) = 1.62, p = 0.11, difference 0.93; OFF t(48) = 0.99, p = 0.32, difference 0.68. The paper has 1.90 and 1.56. With the mean from 324 to 376 ms (Step3) 1.51 and 0.81. The three checks agree."
N['p3a-highpass-1hz-reverses-trend']="ON t = 0.37, p = 0.71, OFF t = 0.65, p = 0.52, against 1.62 and 0.99 at 0.1 Hz; the paper has -.25 and -.75. The trend goes away and does not reverse. With the mean from 324 to 376 ms 0.22 and 0.29. The three checks agree."
N['no-on-off-eeg-differences']="Largest cluster mass and threshold: standard FCz 0 and 195, novel FCz 22 and 199, target POz 0 and 188, change at Fz 18 and 123, change at Fz with the Laplacian 0 and 309. The nearest to significance under any reading is the change at Fz with the code's medication labels (94 against 126, p = 0.092). Over the five seeds the p values move by at most 0.018. The three checks agree."
N['fig2a-controls-habituate']="Mean from 400 to 700 ms, last minus first third, +0.86 (t(24) = 1.50, p = 0.146). No significant cluster (largest mass 42, threshold 123, p = 0.245; over five seeds thresholds 120 to 135, p 0.241 to 0.259, same outcome). Template rule for blinks +1.31, t = 2.48, p = 0.021, largest mass 132 against 140. The three checks agree. The sign is opposite to the claim's; Step3 computes first minus last, so the paper's words and its computation may disagree. "+Qs
N['fig2a-on-sensitization']="A cluster from 650 to 826 ms with the last third lower (mass 282, threshold 134, p = 0.009; over five seeds thresholds 125 to 134, p 0.009 to 0.011). Mean from 700 to 900 ms -1.93, t(23) = -2.96, p = 0.007 (lower in 17 of 24 people, Wilcoxon p = 0.011; without the lowest value p = 0.010). The timing is the paper's and the direction is opposite to its words, which is the partial outcome the criterion names. The three checks agree. OFF has no cluster (mass 47 against 106; mean -0.73, p = 0.164). "+Qs
N['fig2a-pd-ctl-change-differs']="ON against CTL, a cluster from 578 to 732 ms with PD lower (mass 197, threshold 144, p = 0.031); OFF against CTL none (mass 83, threshold 122, p = 0.100). Mean from 400 to 700 ms at Fz -2.08 (t = -2.55, p = 0.014) and -1.63 (t = -2.47, p = 0.017); FCz t = -0.66 and 0.17. The voltage rises over the task in controls and falls in PD, so this is not less habituation in PD. Over five seeds p is 0.029 to 0.034 and 0.099 to 0.114, same outcome. With the template rule both have clusters of opposite sign (454 to 738 and 410 to 666 ms) and the outcome is partially reproduced. Checks: ICA restart 1 gives partially reproduced (OFF p = 0.021), restart 2 and the VEOG at 1 to 20 Hz not reproduced (with the latter ON p = 0.102, OFF 0.111). "+Qc+" "+Qs
N['fig2b-laplacian-frontal-midline']="The sign in voltage is negative (PD lower) for both. ON, no significant cluster at Fz, map at Fz t = -2.31, p = 0.025; significant sites Fz and, with opposite sign, P3. OFF, a cluster from 374 to 712 ms at Fz, map t = -3.29, p = 0.002; significant sites Fz and, with opposite sign, PO3 and AF4. FCz is not significant (p = 0.73 and 0.74). The five seeds give the same clusters and outcome, and the three checks agree. Reproduced here means that the difference found in this attempt is local to Fz. Its direction is opposite to the paper's words, so it does not support less habituation in PD."
N['fig2c-off-habituation-years-dx']="First minus last third, rho = 0.39, p = 0.054 (n = 25); without the outlier (20 years) 0.32, p = 0.132. Last minus first gives the same values with a negative sign. A positive correlation (first minus last) means that more years go with a larger drop of the voltage at Fz in the last third, not with less habituation. Template rule 0.41 (p = 0.044) and 0.33; code's medication labels 0.40 (p = 0.049) and 0.32; both partially reproduced. Checks: VEOG at 1 to 20 Hz 0.40 (p = 0.048) and ICA restart 1 0.40 (p = 0.045), both partially reproduced; restart 2 0.38 (p = 0.059), not reproduced. The run the verifier read, on another processor, had 0.40 and p = 0.048. The result sits on the threshold in every reading, and none is within 0.05 of .50. "+Qc+" "+Qs+" "+Qm
N['fig2c-on-no-correlation']="rho = 0.29 (first minus last), p = 0.171, n = 24; with the cut recording 0.29, p = 0.154, n = 25. The paper has .10. The three checks agree (0.32 to 0.38, smallest p = 0.067). The OFF value is 0.39, and the difference between the states is not tested."
N['fig2c-off-correlation-frontal-midline']="Sign first minus last. Highest rho at C5 (0.46); significant positive C5 and PO7, negative P4 and C2; Fz 0.39 (p = 0.054), FCz 0.06. With the template rule Fz, C5 and PO7 are significant and the highest is PO7 (0.46); with the code's medication labels likewise; both partially reproduced. Checks: the VEOG at 1 to 20 Hz and ICA restart 1 bring Fz to p = 0.048 and 0.045 (partially reproduced), restart 2 does not (p = 0.059). Readings (a) and (b) of the criterion hold under none. "+Qc+" "+Qm
N['habituation-novel-only']="Reading (a), Fz for both, no significant cluster in ten tests; the largest relative to its threshold is CTL standards (72 against 126, p = 0.111; over five seeds p 0.097 to 0.116). Reading (b), FCz and POz, none in ten (nearest ON targets at POz, p = 0.099). With the template rule for blinks CTL standards at Fz (1060 to 1374 ms, p = 0.015) and ON targets at POz (1412 to 1500 ms, p = 0.041) are significant and the outcome is not reproduced. Checks: both ICA restarts give a significant change of CTL standards at Fz (p = 0.016), which is not reproduced; the VEOG at 1 to 20 Hz gives p = 0.051, reproduced. The outcome is fragile. "+Qc
N['fig3a-novel-low-frequency-itpc']="Controls, maximum 0.483 at 2.41 Hz and 348 ms; all sessions 0.444 at 2.41 Hz and 302 ms; code's wavelet width 0.487 at 2.45 Hz and 0.448 at 2.26 Hz. The three checks agree (2.41 to 2.61 Hz)."
N['fig3b-controls-itpc-declines']="Cluster from 1.4 to 4.6 Hz, 0 to 1072 ms, first third higher, mass 10363, threshold 4115, p = 0.003; over five seeds thresholds 3879 to 4167, p 0.002 to 0.005. A cluster of opposite sign, 2.1 to 4.9 Hz and 934 to 1484 ms, has p = 0.083. The three checks agree. Each third holds 9 or 10 trials in every person."
N['fig3b-pd-itpc-no-change']="ON largest mass 922, threshold 3850, p = 0.549 (five seeds 0.543 to 0.566); OFF 482, 3737, p = 0.864 (0.860 to 0.864). The three checks agree."
N['fig3c-ctl-off-itpc-change']="Cluster from 1.5 to 3.3 Hz, 12 to 750 ms, controls higher, mass 4215, threshold 3381, p = 0.029 (five seeds 0.026 to 0.031). Code's width p = 0.018, code's paired test p = 0.019. Template rule for blinks p = 0.056 and code's medication labels p = 0.069, both partially reproduced. The three checks agree with the main result (p 0.031 to 0.038). "+Qc+" "+Qm
N['fig3d-ctl-on-itpc-uncorrected']="315 of 6759 points in the 2 to 4 Hz band with p <= 0.05 and controls higher (highest t 2.49); largest cluster 4.6 to 5.3 Hz, mass 400, threshold 3612, p = 0.913 (five seeds 0.909 to 0.916). The three checks agree. The uncorrected part is weak evidence. With the labels of controls and ON patients shuffled 2000 times, 72% of shuffles have at least one such point, which is all the criterion asks, and 18% have as large a share as the 4.7% found."
N['fig4ab-pca-factors']="Of seven factors (24.2, 21.8, 7.0, 6.3, 4.0, 3.1 and 2.3% of variance), factor 2 peaks at 364 ms with its map largest at FCz, factor 3 at 510 ms with Fz, factor 1 at 680 ms with Pz. With ten factors, as in Step7, the peaks are 352, 510 and 678 ms with the same sites. The three checks agree. Without the limit of 1000 ms on the late factors the same factors are matched under every reading."
N['fig4c-habituation-not-one-component']="PD minus CTL at Fz: novelty-P3-like factor ON t = -2.68, p = 0.010, OFF t = -2.82, p = 0.007; P3b-like factor ON t = -3.02, p = 0.004, OFF t = -1.92, p = 0.061; P3a-like factor ON t = 0.29, OFF t = 0.23. The signs are those of the voltage, opposite to the paper's words, so reproduced means only that a difference exists in both factors and not that PD habituates less. With the template rule the P3b-like factor (peak 784 ms) does not hold and the outcome is partially reproduced. The three checks and ten factors give the main outcome. "+Qc
N['fig5b-max-accuracy']="Total accuracy 84% (sensitivity 80, specificity 88; binomial p against 50% below 0.0001). Five seeds 84, 82, 82, 82 and 82%. Others under the claim's seed: ON standard 56, ON target 56, ON novel 66, OFF standard 80, OFF target 74. OFF novelty is the highest in all readings; under seed + 4000 OFF standard ties with it at 82. Squared amplitude 82%, template rule 86%, both together 80%; checks 80 to 84%. Matched trials per condition are 27 to 29 (paper 23 to 29), so epoch rejection is lighter here than the authors' was."
N['fig5a-novelty-best-condition']="ON standard 58, target 54, novelty 68%; OFF 76, 76 and 82%. Novelty is highest in both and the states differ by 14 points (criterion 8.2). Over five seeds the difference is 12 to 18 points, over the readings 14 to 18, in the checks 12 to 14. With the code's medication labels ON novelty only equals ON targets (66%)."
N['fig5c-confidence-years-dx-on-only']="Spearman, ON novel 0.43 (p = 0.033), standard 0.39 (0.054), target 0.25 (0.220); OFF novel 0.23 (0.271), standard 0.31 (0.127), target 0.34 (0.092). Reproduced under Spearman with readings (a) and (b); not under Pearson (ON novel 0.30, p = 0.149). Without the patient with most years ON novel is 0.44 (p = 0.032) and OFF novel 0.30 (0.153). ON novel over the five seeds 0.43, 0.39, 0.39, 0.38 and 0.41 (p 0.033, 0.057, 0.051, 0.058, 0.043), reproduced, not, not, not, reproduced. Of 100 further draws of the trials 75% give reproduced, 3% partially and 22% not. A paired bootstrap of ON minus OFF gives a 95% interval of -0.33 to 0.70, so the states are not shown to differ. Squared amplitude with the template rule gives partially reproduced (OFF also significant). Checks: VEOG at 1 to 20 Hz not reproduced (ON novel 0.39, p = 0.057), both ICA restarts reproduced. The signed score gives nothing (ON novel 0.10). The evidence for the claim is weak. Question for the authors: which correlation was used, and is the feature the amplitude or its square?"
N['fig6b-tertiles-lower-difference-lowest']="ON all 68, first 65, middle 67, last 54, difference 38; OFF all 80, first 64, middle 76, last 80, difference 42; means 74, 64, 71, 67 and 40%. Over five seeds the mean for the difference is 39 to 45% and the outcome is the same; the three checks agree. O7(b), spectrum of trial differences, gives 72% and O7(c), spectrum of the averaged difference, 66% for the difference; both partially reproduced. Question for the authors: how was the difference between thirds formed for classification?"
N['fig6b-accuracy-increases-over-tertiles']="Mean 63, 69 and 71% (reading b). OFF 64, 72 and 84; ON 62, 67 and 58 (reading a fails). Mean of the last third over the five seeds 68 to 71%; seed + 3000 gives 65, 68 and 68 (partially reproduced), the others reproduced. Of 100 further draws of the trials 48% give a mean that rises steadily. Squared amplitude 64, 66 and 65 (partially reproduced). Checks: VEOG at 1 to 20 Hz 66, 69 and 68 (partially reproduced), both ICA restarts reproduced. With the code's trial order both states rise (ON 58, 60, 65; OFF 64, 72, 80). Question for the authors: is the feature the amplitude or its square?"
N['fig6c-off-correlation-grows']="Spearman 0.20, 0.35 and 0.52 (p = 0.346, 0.083, 0.008), difference 0.14 (p = 0.502); Pearson 0.02, 0.36 and 0.70, difference 0.13. Over the five seeds the last third is 0.48 to 0.53 and the difference 0.14 to 0.44, all reproduced. Of 100 further draws of the trials 93% give reproduced and 7% partially (Pearson 96 and 4%). The bootstrap 95% interval of last minus first third is -0.26 to 0.86, and of the difference measure -0.28 to 0.54. The three checks agree; their difference measure is 0.02 to 0.11, close to zero, and it was -0.02 in the run the verifier read, on another processor. Squared amplitude 0.20, -0.01 and 0.52 (partially reproduced), also with the template rule. Difference measure under O7(b) 0.53, under O7(c) 0.17. Code's trial order 0.44, 0.19, 0.33 and -0.15 (not reproduced). Questions for the authors: were the thirds of Figure 6 in order of time (Step4 leaves cut sets shuffled), which correlation was used, and is the feature the amplitude or its square?"
N['fig6c-on-correlation-falls']="Spearman 0.33, 0.34 and 0.16 (p = 0.118, 0.103, 0.448), difference 0.43 (p = 0.036); Pearson 0.37, 0.20 and 0.01, difference 0.41. Last third over the five seeds 0.10 to 0.24; seed + 1000 gives reproduced (0.47, 0.42, 0.10), the others partially reproduced. Of 100 further draws of the trials 12% give reproduced, 87% partially and 1% not (Pearson 34, 66 and 0%). The bootstrap 95% interval of last minus first third is -0.70 to 0.44. Pearson, the code's medication labels and the strict matching give reproduced; squared amplitude (0.16, 0.42, 0.27) and the code's trial order (0.20, 0.06, 0.49) not reproduced. Checks: both ICA restarts reproduced, VEOG at 1 to 20 Hz partially. Questions for the authors: as for fig6c-off-correlation-grows. "+Qm
N['fig7-about-thirty-features']="Median over 200 repeats 29.5 (reading b); by contrast 23.0 (OFF, all novel), 34.5 (ON, all novel), 28.5 (OFF, last third) and 33.0 (ON, last third). Five seeds 29.5, 24.0, 21.5, 27.0 and 29.0; seeds + 1000 and + 2000 are not reproduced, the others reproduced. Single contrasts run from 8.0 to 52.5 over the seeds. Median accuracy after removal is 71 to 84%, not below that with all features; it is optimistic, because the pairs that measure it also guided the removal. Variants 21.5 to 30.0; code's medication labels 21.5 (not reproduced), template rule with squared amplitude 24.0 and code's trial order 24.0 (partially reproduced). Check, VEOG at 1 to 20 Hz 25.5 (reproduced). "+Qm
N['fig7-delta-most-discriminating']="Delta against the next band: OFF all novel 1.50 and 0.82%, ON all novel 1.84 and 1.68%, OFF last third 1.70 and 1.38%, ON last third 1.53 and 1.42%. Delta is highest in 4 of 4 contrasts under all five seeds. In 3 of 4 (partially reproduced) with squared amplitude, alone and with the template rule, the code's medication labels and the strict matching (20 repeats each), with bands by true frequency, and in the check with the VEOG at 1 to 20 Hz. The contrast that fails is always ON, last third. "+Qm+" Question for the authors: is the feature the amplitude or its square?"
N['fig7-midline-features']="Midline against other sites: OFF all novel 2.08 and 1.44%, ON all novel 1.75 and 1.85%, OFF last third 1.67 and 1.70%, ON last third 2.83 and 1.39%. Fz 1.00, 1.00, 0.50 and 2.50; Cz 1.00, 2.00, 1.50 and 5.50; Pz 2.00, 0.50, 0.50 and 0.50. Contrasts with midline higher over the five seeds 2, 4, 3, 2 and 2 (partially, reproduced, partially, partially, partially). Squared amplitude, the template rule and the strict matching give 4 of 4 (reproduced); the other readings and the check with the VEOG at 1 to 20 Hz give 2 or 3. "+Qc+" Question for the authors: is the feature the amplitude or its square?"
for k,v in N.items(): O[k]['notes']=v
O['target-counts-accurate'].setdefault('deviations',[]).append("Assumed is that the counts are from the first visit, because their columns follow the one on the medication at the first visit in PDDys_4BIDS.xlsx, and because ON and OFF then match the paper. The sheet does not say it. Counts of the second visit would give not reproduced.")
O['target-counts-accurate']['deviations'].append("The criterion does not say when the outcome is partial. Two of three values matching is the rule used here.")
O['target-counts-accurate']['assumed']=True
O['fig2c-off-habituation-years-dx']['measured']=[0.39,0.32]
O['fig7-about-thirty-features']['measured']=29.5
o3="Open detail O3. The Methods say power, the code takes twice the absolute value of the FFT coefficient. "
amp="Assumed is the amplitude, because the paper's code computes it; "
dev(O['fig5c-confidence-years-dx-on-only'],'Open detail O3',o3+amp+"its square gives the same outcome, and with the template rule for blinks partially reproduced.")
dev(O['fig6b-accuracy-increases-over-tertiles'],'Open detail O3',o3+amp+"its square gives partially reproduced.")
O['fig6b-accuracy-increases-over-tertiles']['assumed']=True
dev(O['fig7-about-thirty-features'],'Open detail O3',o3+amp+"its square gives the same outcome, and with the template rule for blinks partially reproduced.")
dev(O['fig7-delta-most-discriminating'],'Open detail O3',o3+amp+"its square gives partially reproduced.")
dev(O['fig7-midline-features'],'Open detail O3',o3+amp+"its square gives reproduced.")
O['fig7-midline-features']['assumed']=True
order="Trials are put in order of time before they are split in thirds, as the Methods say. Step4 leaves the trials of a set that was cut to size in shuffled order (O8); the code's order gives the same outcome."
for k in('fig7-delta-most-discriminating','fig7-midline-features'): dev(O[k],'Trials are put in order',order)
pair="The pair of the cut recording (sub-009, session 1) is matched without it, and its ON contrast is cut to its few trials apart; it is left out of the analyses of thirds (24 pairs ON). Step4 read literally would cut the whole matched set to 9 trials per condition, which is shown as a variant."
dev(O['fig7-midline-features'],'The pair of the cut',pair+" It gives reproduced here, and is not adopted because it discards most trials of three complete recordings.")
for k in('fig6c-off-correlation-grows','fig6c-on-correlation-falls'):
    dev(O[k],'Open detail O6',"Open detail O6. The criterion asks for Spearman and Pearson and does not say which decides, unlike that of fig5c-confidence-years-dx-on-only, which is met by either. Assumed is Spearman, which Step3 uses with years since diagnosis; Pearson gives "+("the same outcome." if 'off' in k else "reproduced."))
dev(O['fig5c-confidence-years-dx-on-only'],'Open detail O6',"Open detail O6. The correlation is not named, and the criterion is met when one reading meets it. Reproduced under Spearman, which Step3 uses with years since diagnosis, and not under Pearson.")
O['fig6c-off-correlation-grows'].pop('seed_sensitive',None)
# the variants of 5% reading in fig7
x=[k for k,v in enumerate(O['fig7-about-thirty-features']['deviations']) if v.startswith('The 5% is taken')][0]
O['fig7-about-thirty-features']['deviations'][x]="The 5% is taken as a ratio, as in Step8. The Methods can also be read as 5 percentage points; that reading gives a median of 27.0 (20 repeats) and the same outcome for all three claims on Figure 7."
O['fig7-about-thirty-features']['deviations'].append("The outcome is that of reading (b), the median over all repeats. Reading (a), each contrast within tolerance, fails for OFF with all novel trials.")
# key order: assumed, seed_sensitive last
for o in d['outcomes']:
    for k in('assumed','seed_sensitive'):
        if k in o: o[k]=o.pop(k)
F=d['findings']
def fnd(start): 
    r=[f for f in F if f['statement'].startswith(start) or start in f['statement']]; assert len(r)==1,(start,len(r)); return r[0]
f=fnd('In code/PDDys_4BIDS.xlsx participant 892'); f['statement']="In code/PDDys_4BIDS.xlsx participant 892 has a target count of 75 for block 1, in which 15 targets were played (their block 2 count is 16), and participant 896 has none. There is one pair of counts per person although patients came twice, and the sheet does not say from which visit it is."
f=fnd('The Results give the accuracy of target counts'); f['statement']="The Results give the accuracy of target counts for ON, OFF and CTL as if for all sessions. The dataset has one pair of counts per person and does not say from which visit. Taken as first visits they give 100% ON and 91.7% OFF, in the 13 and 12 patients who had that state first, which match the paper; taken as second visits they do not. The published values then seem to rest on one visit per patient."
f=fnd('The two automatic rules in APPLE_PDDys.m give different outcomes'); f['statement']="Question for the authors on O1. Blink components were chosen by eye and are listed by number for a decomposition that is not deposited. Which components were removed from each recording, and could the ICA weights be shared? The two automatic rules in APPLE_PDDys.m give different outcomes for eight claims (fig1-topography-frontal-midline, fig2a-pd-ctl-change-differs, fig2c-off-habituation-years-dx, fig2c-off-correlation-frontal-midline, habituation-novel-only, fig3c-ctl-off-itpc-change, fig4c-habituation-not-one-component, fig7-midline-features)."
f=fnd('Question for the authors on classification (O3'); f['statement']="Question for the authors on classification (O3, O6, O7, O8). Were the features the amplitude or the power of the FFT? Which correlation relates confidence to years since diagnosis in Figures 5C and 6C? How was the difference between the last and first thirds formed? Were the thirds in order of time? The answers bear on fig5c-confidence-years-dx-on-only, fig6b-tertiles-lower-difference-lowest, fig6b-accuracy-increases-over-tertiles, fig6c-off-correlation-grows, fig6c-on-correlation-falls and the three claims on Figure 7."
nbk='reproduce_cavanagh_2018.ipynb'
new=dict(kind='metadata_insufficient',about='data',severity='minor',notebook=nbk,output='finding-veog-channel',
 statement="In 10 of 75 recordings the VEOG channel has little in common with the frontal electrodes. The correlation of the mean of Fp1 and Fp2 with the VEOG at 1 to 20 Hz is below 0.3, where the median over recordings is 0.92 (sub-002, sub-004 in both sessions; session 1 of sub-007, sub-008, sub-018 and sub-025; session 2 of sub-006 and sub-022). In sub-002 the VEOG has an SD of about 120, where the median of the other recordings is about 7000. Whether these people blinked little or the channel did not record the blinks cannot be told from the files, and nothing in them flags the channel. Blink removal that relies on this channel should be checked in these recordings.")
new2=dict(kind='methods_unavailable',about='paper',statement="Question for the authors on the target counts. From which visit are the counts in PDDys_4BIDS.xlsx, and do the published 100% and 92% for ON and OFF rest on one visit per patient? The answer bears on target-counts-accurate.")
new3=dict(kind='other',about='paper',statement="The direction of the correlation with years since diagnosis. The code (Step3) correlates the first third minus the last with years since diagnosis. With that sign the correlation OFF medication is positive in this attempt (0.39, p = 0.054; the paper has .50), which means that more years go with a larger drop of the ERP at Fz in the last third. That is more habituation of the voltage with longer disease, where the paper presents it as evidence for less habituation in PD.")
for n in (new,new3,new2):
    if not any(f['statement']==n['statement'] for f in F): F.append(n)
yaml.safe_dump(d,open(P,'w'),sort_keys=False,allow_unicode=True,width=100)
E
cd  cp attempts/cavanagh-2018-01.yaml $TMPDIR/dev/record_before.yaml; python3 $TMPDIR/dev/rec.py; git diff --stat; python tools/entry.py check entries/cavanagh-2018 | tail; grep -n "def \|mean\|Fp" entries/cavanagh-2018/oddball.py | grep -i "fp\|eye" | head; sed -n '/#### c065/,/#### c068/p' $TMPDIR/dev/out_b | grep -c "Fz cluster"; grep -n -i "habituat" paper/* 2>/dev/null | grep -i "years\|disease dur" | head
```

**Agent calls Bash**

```bash
cd  grep -n '"eye"\|blink_r\|same_band' -B3 -A6 entries/cavanagh-2018/oddball.py | sed -n 1,60p; ls paper 2>/dev/null; find . -maxdepth 3 -name "*avanagh-2018*" -not -path "./executed/*" | head; cat questions/cavanagh-2018.yaml 2>/dev/null | head -20
```

Result: not kept, because it reads the paper's text.

```
447-               n_removed={k: len(c) for k, c in comps.items()}, top_veog_r=float(r.max()),
448-               same_components=set(comps["veog"]) == set(comps["template"]),
449-               blink={k: {q: [float(v) for v in about[q][c]] for q in about} for k, c in comps.items()},
450:               same_band=set(comps["veog"]) == set(comps["band"]),
451-               n={c: len(k) for c, k in where.items()},
452-               order={c: order[k] for c, k in where.items()},
453-               P={k: p.astype(np.float32) for k, p in P.items()},
454-               raw_sd=raw_sd, raw_range=raw_range)
455-
456-    # ERPs: channel x time, average-referenced, before component removal
--
466-            eye = highpass(lowpass(veog[None]), FS, 1.)[0]
467-            fp = [pos["names"].index(c) for c in ("Fp1", "Fp2")]
468-            m = {"before": np.eye(60), **P}
469:            out["blink_r"] = {k: float(np.abs(np.corrcoef((p[fp] @ y.reshape(60, -1)).mean(0), eye)[0, 1]))
470-                              for k, p in m.items()}
471-            front = {k: (p[fp] @ y.reshape(60, -1)).mean(0) for k, p in m.items() if k not in ("start1", "start2")}
472:            out["eye"] = {k: (float(v.std()), float(stats.kurtosis(v))) for k, v in {"VEOG": eye, **front}.items()}
473-        for (c, part), k in sets.items():
474-            if cut == 1. and (c, part) != ("novel", "all"):
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/ver.py <<'E'
import yaml,re
P='attempts/cavanagh-2018-01.yaml'; d=yaml.safe_load(open(P))
d['findings']=[f for f in d['findings'] if not f['statement'].startswith('The direction of the correlation with years since diagnosis. The code (Step3)')]
rep=open('transcripts/cavanagh-2018/verifier-1-report.md').read()
tab={m[1]:(m[2],m[3]) for m in re.finditer(r'^\| ([a-z0-9-]+) \| (\w+) \| (.+) \|$',rep,re.M) if m[2]!='My'}
prob={int(m[1]):m[2] for m in re.finditer(r'^(\d+)\. \*\*(.+?)(?=^\d+\. \*\*|^\*\*Claims file)',rep,re.M|re.S)}
def q(n,*parts):
    """verbatim pieces of problem n, checked against the report"""
    body=re.sub(r'\s+',' ',prob[n].replace('**','').replace('\n   - ',' '))
    for p in parts: assert p in body,(n,p,body)
    return f" Problem {n}. "+' '.join(parts)
C=rep[rep.index('## C.'):].replace('**','')
def cc(*parts):
    for p in parts: assert p in C,p
    return " Could not be checked. "+' '.join(parts)
O={o['claim']:o for o in d['outcomes']}; assert set(tab)==set(O),set(O)^set(tab)
base="Outcome kept. The three checks (VEOG at 1 to 20 Hz, two restarts of the ICA) were added and agree. The values moved slightly, because the numerical libraries are now held to one instruction set."
X={}  # extra reason, response
X['table1-groups-matched']=("","No change needed.")
X['updrs-no-medication-change']=("","No change needed."); X['years-dx-levodopa-dose']=("","No change needed.")
X['target-counts-accurate']=(q(8,"Each patient's single set of counts is assigned to the first visit's medication state. This is not stated as an assumption or checked. OFF is then 11 of 12 people, not 25.","The rule for a partial outcome (two of three values match) is the author's own, as the criterion gives none."),
 "Outcome kept, now marked as resting on an assumption. The notebook prints the sheet's columns around the counts, which follow the one on the medication at the first visit, and the result if the counts were of the second visit (ON 91.7%, OFF 100%), which would be not reproduced. Both choices are stated as deviations, and the question which visit the counts are from was added for the authors.")
for k in ('fig1-standard-enhanced-in-pd','fig1-novel-enhanced-on','p3a-trend-larger-in-pd','p3a-highpass-1hz-reverses-trend','no-on-off-eeg-differences','fig3a-novel-low-frequency-itpc','fig3b-controls-itpc-declines','fig3b-pd-itpc-no-change'): X[k]=("",base)
X['fig1-topography-frontal-midline']=(cc("So would a rerun of the Fz claims with that filtered VEOG."),"Outcome kept. The rerun with the VEOG at 1 to 20 Hz was added. It gives reproduced, as the template rule does (OFF targets at Fz p = 0.043 and 0.045), and the text says so. Both ICA restarts give the main outcome.")
dirn=q(2,"Every PD-CTL difference at Fz is negative for last minus first. Controls rise and ON falls, the reverse of the paper's words.")
X['fig2a-controls-habituate']=(q(2,"The data fit the paper's figures if they were plotted as first minus last.")+cc("the plotting sign in Step3"),base+" The lines of Step3 that set the sign are now printed. They plot the first third minus the last.")
X['fig2a-on-sensitization']=(dirn,base+" The lines of Step3 that set the sign are now printed.")
X['fig2a-pd-ctl-change-differs']=(dirn+q(1,"The outcome changes with the blink rule for fig2a-pd-ctl-change-differs, habituation-novel-only, fig4c, fig6c-off, fig6c-on and fig7-delta."),"Outcome kept. With the instruction set fixed, the ON cluster is significant (p = 0.031) and the OFF one is not (p = 0.100), which is still not reproduced. The first ICA restart gives partially reproduced, the second and the VEOG at 1 to 20 Hz not reproduced. The conclusion now says that the ERP rises over the task in controls and falls in PD, which is not less habituation in PD.")
X['fig2b-laplacian-frontal-midline']=(q(2,"\"Reproduced\" for fig2b and fig4c means only that a difference exists in the notebook's own direction. It does not support \"less habituation in PD\"."),base+" The conclusion, the notes, the summary and the README now say that reproduced means only that a difference exists, in the direction opposite to the paper's words.")
kept="The verifier read a run made on another processor, where p was 0.048. The record and the notebook text held 0.054 from the author's own run. The difference was traced to the ICA of a few recordings, which ended in another solution because the numerical libraries choose their code by the processor. The instruction set is now fixed in oddball.py, so that every machine should give the same numbers, and the main reading then has rho = 0.39, p = 0.054. "
X['fig2c-off-habituation-years-dx']=(q(2,"More years since diagnosis go with a larger drop in the last third. Any conclusion must say so."),"Disagreement recorded, outcome kept as not_reproduced. "+kept+"The criterion asks for p < 0.05 for a partial outcome. The conclusion says that the value sits on the threshold, and that the template rule, the code's medication labels, the VEOG at 1 to 20 Hz and one of two ICA restarts give partially reproduced. It also says that more years go with a larger drop.")
X['fig2c-on-no-correlation']=("",base)
X['fig2c-off-correlation-frontal-midline']=("","Disagreement recorded, outcome kept as not_reproduced. "+kept+"Fz is then not significant, and C5 and PO7 are, so neither reading of the criterion nor its partial case holds. The conclusion names the readings and checks that bring Fz under 0.05, which would be partial. All of them leave C5 in the list as well.")
X['habituation-novel-only']=(q(1,"No band-limited VEOG was tried as a check."),"Outcome kept. The check with the VEOG at 1 to 20 Hz gives reproduced (CTL standards p = 0.051). Both ICA restarts give not reproduced (p = 0.016), as the template rule does. In the main reading p is now 0.111. The conclusion calls the result fragile and says that the absence of a change for standards is not firmly shown.")
med=q(6,"The dataset's files disagree for sub-018. Using `participants.tsv` is reasonable, since it gives the paper's 13 ON-first patients.")
X['fig3c-ctl-off-itpc-change']=(med+" The `.mat` labels change fig3c, fig5c, fig7-about-thirty-features and fig7-delta.",base+" The medication label was already stated as an assumption, and the outcome under the other label is given.")
assert "The `.mat` labels change fig3c, fig5c, fig7-about-thirty-features and fig7-delta." in prob[6]
X['fig3d-ctl-on-itpc-uncorrected']=(q(9,"Only 4.7% of band points pass, and the largest cluster has p = 0.91. The criterion accepts any single point, so it is easy to meet by chance."),"Outcome kept. A cell was added that shuffles the labels 2000 times. 72% of shuffles have at least one such point and 18% as large a share as found. The conclusion calls the uncorrected part weak evidence. The three checks agree.")
X['fig4ab-pca-factors']=(q(11,"Late factors must peak by 1000 ms. This is not in the criterion or stated as an assumption.","the three required factors are found without it."),"Outcome kept. The conclusion now states the limit as a choice made here, and the notebook prints the matching without it. The same three factors are found under every reading. The three checks agree. The lines of Step7 on the PCA are now printed.")
X['fig4c-habituation-not-one-component']=(q(2,"\"Reproduced\" for fig2b and fig4c means only that a difference exists in the notebook's own direction. It does not support \"less habituation in PD\"."),base+" The conclusion, the notes, the summary and the README now say that reproduced means only that a difference exists, in the direction opposite to the paper's words.")
X['fig5b-max-accuracy']=(q(13,"Matched counts are 27 to 29, against the paper's 23 to 29. This suggests lighter epoch rejection than the authors had."),"Outcome kept. With the instruction set fixed OFF novelty is 84%, 82% under each of the four further seeds, and OFF standards 80%. The lighter rejection is now stated in the data check, the list of differences and the notes. The lines of APPLE_PDDys.m on the bad channels and epochs are printed.")
X['fig5a-novelty-best-condition']=(q(13,"Matched counts are 27 to 29, against the paper's 23 to 29."),"Outcome kept. ON is now 68% and OFF 82%. The three checks agree. The trial counts are discussed in the data check.")
X['fig5c-confidence-years-dx-on-only']=(q(5,"Pearson gives not_reproduced in the main reading.","ON 0.45 and OFF 0.34 are close, and no test compares them.","The outcome meets the criterion but should carry these limits.")+q(4,"`fig5c` returns the best of Spearman and Pearson. `fig6c_off` and `fig6c_on` return Spearman only (`res[0]`), and the notebook does not say why.")+cc("A paired bootstrap of the difference, and outcome shares over many seeds, would show it."),
 "Outcome kept, with the limits now listed in the conclusion. The two outputs asked for were added. The paired bootstrap of ON minus OFF has a 95% interval of -0.33 to 0.70. Of 100 further draws of the trials 75% give reproduced and 22% not. The VEOG at 1 to 20 Hz gives not reproduced (p = 0.057). The notebook now explains the choice of correlation, which here follows the criterion, met when one reading meets it.")
X['fig6b-tertiles-lower-difference-lowest']=("","Outcome kept. The means are now 74, 64, 71, 67 and 40%. The three checks agree.")
X['fig6b-accuracy-increases-over-tertiles']=("","Outcome kept, now marked as resting on an assumption, because squared amplitude gives partially reproduced (64, 66, 65%). The means are 63, 69 and 71%. The VEOG at 1 to 20 Hz gives partially reproduced, and 48% of 100 further draws of the trials give a steady rise. The conclusion says that ON falls and that the rise is not stable.")
X['fig6c-off-correlation-grows']=(q(4,"For fig6c-off, Pearson gives reproduced under the main seed, with a difference correlation of 0.01. Three of four further seeds also give reproduced.","The partial outcome rests on whether a near-zero correlation is above or below zero."),
 "Disagreement recorded, outcome kept as reproduced. The verifier read a run made on another processor, where the correlation of the difference measure was -0.02. With the instruction set now fixed in oddball.py it is 0.14 and Spearman rises 0.20, 0.35, 0.52, which meets the criterion under all five seeds, in the three checks and in 93% of 100 further draws of the trials. The conclusion says that the difference measure is close to zero and that its sign decides between reproduced and partial, and gives the bootstrap interval of the rise (-0.26 to 0.86). The notebook now explains why Spearman decides for Figure 6C, which is recorded as an assumption. The outcome is no longer marked as depending on the seed.")
X['fig6c-on-correlation-falls']=(q(3,"The claim's own seed gives reproduced and three of four further seeds give partial. O3(b) and O8 (the code's trial order) give not_reproduced. Reporting only the claim seed overstates the result.")+q(4,"`fig6c_off` and `fig6c_on` return Spearman only (`res[0]`), and the notebook does not say why."),
 "Outcome kept. With the instruction set fixed the claim's own seed gives partially reproduced (0.33, 0.34, 0.16) and one further seed reproduced. Of 100 further draws of the trials 12% give reproduced, 87% partially and 1% not, and these shares are in the conclusion with the bootstrap interval. Why Spearman decides is now explained and recorded as an assumption.")
X['fig7-about-thirty-features']=(q(7,"The overall median runs from 23 to 33 over seeds, and one seed gives partial. Single-contrast medians run from 11 to 58.5. It passes only under pooled reading (b).")+q(12,"They are measured on the same held-out pairs that guided the removal, so they are optimistic."),
 "Outcome kept. With the instruction set fixed the median is 29.5 and runs from 21.5 to 29.5 over the seeds, two of which give not reproduced. The conclusion now says that the number is not stable, gives the range of the single contrasts (8 to 52.5), that only reading (b) holds, and that the accuracies after removal are optimistic. The check with the VEOG at 1 to 20 Hz gives 25.5, reproduced.")
X['fig7-delta-most-discriminating']=(med,"Outcome kept. The check with the VEOG at 1 to 20 Hz gives three of four contrasts, partially reproduced, and so do four readings. The conclusion says that the lead is small and names the contrast that fails.")
X['fig7-midline-features']=("","Outcome kept, now marked as resting on an assumption, because squared amplitude, the template rule and the strict matching give four of four contrasts. In the main reading midline is higher in 2 of 4, and over the seeds in 2 to 4. The check with the VEOG at 1 to 20 Hz gives 3 of 4.")
res=[]
for o in d['outcomes']:
    k=o['claim']; out,why=tab[k]; e,r=X[k]
    res.append(dict(claim=k,agrees=out==o['outcome'],outcome=out,reason=(why+e).replace('`',''),response=r))
print([x['claim'] for x in res if not x['agrees']],len(res))
rev=("Round 1. The executed notebook, both helper modules, the claims file and the paper. The verifier ran the helpers on synthetic data, which showed no fault, and queried the archive's file list and README. It did not download the recordings or the code folder. It agreed with 32 of the 35 outcomes and found no misreading of the paper in the claims file. "
"The executed copy it read was made on another processor than the author's run, and gave other numbers than the record and the text (its point 10), with four outcomes changed. The cause was the ICA of a few recordings. The helper now fixes the instruction set, and the fixed run gives the outcomes of the record. The three disagreements all come from this. "
"In reply to its point 1 and section C the notebook now shows for each recording with a raw correlation below 0.2 whether the removed component holds the blinks. In 12 of 26 it does, by the VEOG at 1 to 20 Hz; in 10 of all 75 recordings the VEOG has little in common with Fp1 and Fp2 to begin with, which is a new finding. The rule with the VEOG at 1 to 20 Hz and two restarts of the ICA are run on the claims as checks. They are not readings of the paper and do not decide outcomes. "
"The lines of the paper's scripts that the main choices follow are printed. The text no longer says that the VEOG rule was fixed before any result was seen, since the files cannot show it. "
"Its report is transcripts/cavanagh-2018/verifier-1-report.md.")
d['verifications']=[dict(date='2026-12-31',kind='agent',by="Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)",reviewed=rev,results=res)]
yaml.safe_dump(d,open(P,'w'),sort_keys=False,allow_unicode=True,width=100)
def walk(o,p=''):
    if isinstance(o,dict): [walk(v,p+'/'+str(k)) for k,v in o.items()]
    elif isinstance(o,list): [walk(v,p+f'/{i}') for i,v in enumerate(o)]
    elif isinstance(o,str):
        if '—' in o or 'rather' in o.lower().split(): print('PROSE',p,o[:100])
walk(d)
E
cd  python3 $TMPDIR/dev/ver.py && python tools/entry.py check entries/cavanagh-2018 | tail -5; python tools/entry.py check entries/*/ 2>&1 | tail -2; date -u; ls tests 2>/dev/null | head; grep -n "\-\-check\|build_site" .github/workflows/check.yml | head -5; tail -30 attempts/cavanagh-2018-01.yaml
```

```
['fig2c-off-habituation-years-dx', 'fig2c-off-correlation-frontal-midline', 'fig6c-off-correlation-grows'] 35
0 error(s)
zynudheen-2026: 0 error(s)
0 of 760 entries with errors
Thu Dec 31 18:51:34 UTC 2026
conftest.py
test_build_site.py
test_build_targets.py
test_intake.py
test_notify.py
test_protocol_pin.py
test_publish_site.py
test_readme_row.py
test_replicates.py
test_reuse_targets.py
      (0.33, 0.34, 0.16) and one further seed reproduced. Of 100 further draws of the trials 12% give
      reproduced, 87% partially and 1% not, and these shares are in the conclusion with the bootstrap
      interval. Why Spearman decides is now explained and recorded as an assumption.
  - claim: fig7-about-thirty-features
    agrees: true
[... 25 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python tools/entry.py all entries/cavanagh-2018 2>&1 | tail -4; git status --short | head; (timeout 300 python -m pytest -q tests 2>&1 | tail -5); python3 - <<'E'
import json,yaml,re
nb=json.load(open('entries/cavanagh-2018/reproduce_cavanagh_2018.ipynb')); ex=json.load(open('executed/cavanagh-2018/reproduce_cavanagh_2018.ipynb'))
print([a['id'] for a,b in zip(nb['cells'],ex['cells']) if ''.join(a['source'])!=''.join(b['source'])], any(c.get('outputs') for c in nb['cells'] if c['cell_type']=='code'))
d=yaml.safe_load(open('attempts/cavanagh-2018-01.yaml')); md={}
last=None; t=''.join(''.join(c['source'])+'\n' for c in nb['cells'] if c['id']=='c141')
rd=open('entries/cavanagh-2018/README.md').read()
order=None
for o,l in zip(d['outcomes'],[l for l in t.split('\n') if re.search(r'\(`',l)]):
    a=[x.strip() for x in l.strip('|').split('|')]
    ok=o['claim'] in a[0] and a[1]==o['outcome'].replace('_',' ') and (a[2]=='yes')==bool(o.get('assumed')) and (a[3]=='yes')==bool(o.get('seed_sensitive'))
    name=a[0].split(' (`')[0]; want=f"| {name} | {a[1].capitalize()}"+(" (assumption)" if o.get('assumed') else "")+(" (seed)" if o.get('seed_sensitive') else "")+" |"
    if not ok or want not in rd: print('MISMATCH',o['claim'],a,want in rd)
from collections import Counter; print(Counter(o['outcome'] for o in d['outcomes']),len(d['findings']))
E
git diff attempts/cavanagh-2018-01.yaml | grep "^-- kind\|^-  statement" | head
```

```
0 error(s)
pass  reproduce_cavanagh_2018.ipynb  (2723 s, reused)
reused the executed copies of 2026-12-31 18:07 UTC: nothing the run reads has changed since (hash 2e5c8fda1a3f). Nothing was executed and no environment was built; --fresh runs it again.
 M attempts/cavanagh-2018-01.yaml
 M entries/cavanagh-2018/README.md
 M entries/cavanagh-2018/entry.yaml
 M entries/cavanagh-2018/oddball.py
 M entries/cavanagh-2018/oddball_stats.py
 M entries/cavanagh-2018/reproduce_cavanagh_2018.ipynb
?? .bash_profile
?? .bashrc
?? .gitconfig
?? .idea
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python: No module named pytest
[] False
Counter({'reproduced': 23, 'partially_reproduced': 8, 'not_reproduced': 4}) 16
```

**Agent**

I've finished revision round 1 for `cavanagh-2018-01`, and no outcome changed: 23 claims reproduced, 8 partially reproduced, 4 not reproduced. The clean run took 45 minutes and `entry.py check` gives 0 errors. The conclusions, summary, README and record match its numbers. I couldn't run the repository's own tests because `pytest` isn't installed here. Nothing is committed.

**Disagreements**

The verifier agreed on 32 of 35 outcomes. I kept my outcome on the other three and recorded each disagreement:

| Claim | Verifier | Kept | Pinned run |
|---|---|---|---|
| `fig2c-off-habituation-years-dx` | partially reproduced | not reproduced | p = 0.054 |
| `fig2c-off-correlation-frontal-midline` | partially reproduced | not reproduced | Fz p = 0.054 |
| `fig6c-off-correlation-grows` | partially reproduced | reproduced | difference correlation 0.14 |

- **Cause:** the verifier read a run made on another processor. Rounding differences there changed the ICA solution for a few recordings.
- **Fix:** `oddball.py` now fixes the instruction set, which should make machines agree, but I have only run it on this one. It now needs a processor with AVX2.
- **Still borderline:** both Figure 2C results sit right at p = 0.05, and the text says so.

**Markings changed**
- **Rests on an assumption (added):** target counts, the rise in accuracy over thirds, and midline features.
- **Depends on the seed (removed):** `fig6c-off-correlation-grows`.

**Added**
- **Blink removal:** a table for recordings with weak blink detection. Every EEG claim was also rerun with the eye channel filtered at 1 to 20 Hz, and two ICA restarts were run on all but the Figure 7 claims. These are checks and don't decide outcomes.
- **Uncertainty:** bootstraps and 100 further trial draws for Figures 5C and 6C, and a chance rate for Figure 3D.
- **Sources and limits:** the cited lines of the paper's scripts, the component matching without its 1000 ms limit, and the target counts read as second-visit counts.
- **Findings:** two new ones. In 10 of 75 recordings the eye channel has little in common with the frontal electrodes. There is also a question for the authors about which visit the target counts are from.

**Corrected**
- "Reproduced" for Figures 2B and 4C now says that only a difference exists, in the direction opposite to the paper's words.
- The limits of Figures 5C, 6C and 7 are spelled out, along with why Spearman decides for Figure 6C.
- I removed the statement that the blink rule was fixed before any result was seen, because the files can't show it.

**Not done**
- The raw eye-channel rule stays as the main one, because it is what the authors' script uses. The filtered version would change six outcomes, and these are named in the notebook.
- I added no question about the claims file, since the verifier found no misreading that changes a test.

## End of run

88 turns, 172 minutes, $8.66 at API prices, result: success.
