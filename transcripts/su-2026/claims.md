# su-2026 · claims · run 52320563688

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls -la paper claims/su-2026 claims/su-2026.yaml; wc paper/*.txt; grep -n '^#' docs/protocol.md
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "claims/fouke-2025.yaml"
}
```

```
1	# Claims for Fouke, He, Loring & Naumann (2025) on dandiset 001453.
2	# Source: the accepted author manuscript in PubMed Central (PMC12218792), full text, read
3	# from its Results, figure legends and STAR Methods. The version of record is not open access.
4	#
5	# When these criteria were written, the author had seen the data check only: the file list,
6	# subject metadata, frame rates, units, trial structure and stimulus codes of every file, and
7	# the extent of positions. No claim's analysis had been run. The author had also read the
8	# outputs printed in the paper's own analysis notebook (Fig1-S1.ipynb, GitLab commit 33a5c29),
9	# which include per-stimulus median speeds and angular velocities and its statistics.
10	#
11	# The dandiset holds only the freely swimming tracking data of Figure 1 and Figure S1. Its
12	# stimulus codes 0 to 20 carry no names. The names come from the paper's code and from the
13	# stimulus software's protocol file (see stimulus-code-link), so the claims that need them
14	# use outside data and depend on that claim.
15	#
16	# Method choices fixed here, from the paper's Fig1-S1.ipynb where the Methods are silent: a
17	# trial is one stim_index; tracked frames only; positions smoothed with a Savitzky-Golay filter
18	# (21 frames, order 2); trials rejected when the absolute cumulative heading change exceeds
19	# 1000 degrees in the first 10 s or 2000 degrees in the first 35 s, or the mean speed exceeds
20	# 100 mm/s; measures taken from 3 s to 35 s after the first frame (the 3 s stationary phase is
[... 302 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "limit": 340
}
```

```
1	# Protocol for an attempt
2	
3	Version: `pilot-14`. Record this version in the attempt's provenance.
4	
5	This is what agents, or people, do to attempt a target and deposit the
6	result. A target is a dataset in a public archive and a paper it names. How
7	each archive's datasets are named, versioned and read is in
8	[archives.md](archives.md); the examples here are from DANDI, the first. It is written from the pilot attempts
9	([pilot notes](pilot-notes.md)); the reasons for the rules are there.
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
[... 320 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/su-2026/001893.yaml",
 "allow_large": true
}
```

```
1	# Claims for Su, Kosillo, Jung et al. (2026), "Topographic structure and function of locus
2	# coeruleus noradrenaline neurons", Nature, doi:10.1038/s41586-026-11026-0, on dandiset 001893.
3	#
4	# Provenance. Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub
5	# Actions"), 2026-11-04, under docs/protocol.md version pilot-13 (Reader). The reader did not
6	# look at the dataset's data or files; only its title and description on the archive.
7	#
8	# Text read. The version of record, as served by Crossref from the publisher's HTML (stored
9	# 2026-10-21): main text, Methods, figure legends and Extended Data Fig. 1 to 15 legends. The
10	# Supplementary Tables 1 to 3 (a PDF) are not in the text; the paper cites them only for
11	# injection coordinates and volumes (Tables 1 and 2) and model priors (Table 3), and no result
12	# rests on them. The bioRxiv preprint (doi:10.64898/2026.04.10.717727, version 1) was also
13	# read, only to compare. It differs in places used here. Its Figure S14k legend names "paired
14	# t-tests" where the version of record (Extended Data Fig. 11k) names two-sided Welch's
15	# t-tests, and its Figure S15t p-values differ from Extended Data Fig. 12t. The version of
16	# record is followed.
17	#
18	# Code read. (1) github.com/AllenNeuralDynamics/locus_coeruleus_norepinephrine_neurons at
19	# 43f7083 (the index the paper's Code availability links), which lists one capsule per
20	# analysis. (2) Capsule 13, github.com/AllenNeuralDynamics/LCNE-patchseq-figures at 79fa20a,
[... 716 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/su-2026/001950.yaml",
 "allow_large": true
}
```

```
1	# Claims for "Topographic structure and function of locus coeruleus noradrenaline neurons"
2	# (Nature, doi:10.1038/s41586-026-11026-0) on dandiset 001950.
3	# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"),
4	# 2026-11-04, protocol as stated in docs/protocol.md.
5	#
6	# Text read: the version of record text under paper/ holds only the abstract and the
7	# reference list, so the claims are read from the bioRxiv preprint, version 1
8	# (doi:10.64898/2026.04.10.717727, JATS XML flattened): Results, Methods and the legends of
9	# the main and supplementary figures (S1 to S18), which the preprint carries inline. The
10	# preprint's equations and Table 3 (model priors) are lost in the flattened text. Figure,
11	# section and quote references below are to the preprint; the Nature version may number
12	# the supplementary figures as Extended Data (the code calls S12 to S17 "E9" to "E14").
13	# No PDF was available. No supplementary data table is cited by the claims.
14	#
15	# Code read (linked from the preprint's Methods and Data and code availability):
16	# github.com/AllenNeuralDynamics/aind-beh-ephys-analysis at commit 971c1ca (in vivo spiking,
17	# photometry, pupil, licks and spatial analyses; its README says all physiology and behavior
18	# sessions are on DANDI:001950, one NWB file per session), github.com/AllenNeuralDynamics/
19	# aind_stan_fit_sim at commit 89371ee (hierarchical Stan Q-learning model with learning rates
20	# for reward and no reward, forgetting rate, inverse temperature and side bias), and the index
[... 891 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41586-026-11026-0.txt",
 "limit": 110,
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41586-026-11026-0.txt",
 "offset": 111,
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent**

The version of record has the Methods and the Extended Data legends. Next I'll check the multi-dataset format and get the code.

**Agent calls Bash**

```bash
cat papers/datasets/su-2026.yaml; ls questions attempts 2>/dev/null | grep -i su-; grep -ln '^  datasets:' claims/*.yaml | head; ls schemas; python tools/claims_check.py --help | head -40; f=$(grep -ln '^  datasets:' claims/*.yaml | head -1); [ -n "$f" ] && head -90 $f; ls claims | head -80 | tr '\n' ' '
```

```
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.1038/s41586-026-11026-0
datasets:
- archive: dandi
  id: 001893
  relation: primary
- archive: dandi
  id: 001950
  relation: primary
su-2026-01.yaml
su-2026
attempt.schema.json
claims.schema.json
entry.schema.json
paper-match.schema.json
record.schema.json
Check a claims file against the full text of its paper.

    python tools/claims_check.py claims/<dandiset>/<doi>.yaml paper/<text>.txt [more texts ...]
[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/code && cd $TMPDIR/code && for r in locus_coeruleus_norepinephrine_neurons LCNE-patchseq-figures aind-beh-ephys-analysis aind_stan_fit_sim LC-beh-physiology-analysis; do git clone -q https://github.com/AllenNeuralDynamics/$r 2>&1 | tail -2; [ -d $r ] && echo $r $(git -C $r log -1 --format='%h %ad') && du -sh $r; done
```

```
locus_coeruleus_norepinephrine_neurons 43f7083 Wed Sep 16 13:04:55 2026 -0700
280K	locus_coeruleus_norepinephrine_neurons
LCNE-patchseq-figures 79fa20a Wed Oct 7 22:05:26 2026 +0000
508K	LCNE-patchseq-figures
aind-beh-ephys-analysis 971c1ca Mon Oct 5 15:13:27 2026 -0700
2.1G	aind-beh-ephys-analysis
aind_stan_fit_sim 89371ee Fri Sep 4 00:20:58 2026 +0000
38M	aind_stan_fit_sim
LC-beh-physiology-analysis 971c1ca Mon Oct 5 15:13:27 2026 -0700
2.1G	LC-beh-physiology-analysis
Shell cwd was reset to
```

**Agent calls Bash**

```bash
ls -d questions/su-* attempts/su-* 2>/dev/null; grep -c '^  datasets:\|^- datasets:' claims/*.yaml | grep -v ':0'; cat schemas/claims.schema.json
```

```
attempts/su-2026-01.yaml
questions/su-2026
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "Claims proposed for one target (a dataset and one of its papers)",
  "description": "Draft. To be revised after the pilot.",
  "type": "object",
  "additionalProperties": false,
  "required": [
    "schema_version",
    "paper",
    "claims"
  ],
  "properties": {
    "schema_version": {
      "const": 2
    },
    "dataset": {
      "description": "Before the cutover to paper-first records, the dataset a per-dataset claims file was read for. A paper's own claims file (claims/<paper>.yaml) leaves it out.",
      "type": "object",
[... 335 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/aind-beh-ephys-analysis && cat README.md | head -150; git ls-files | grep -v '\.png\|\.pdf\|\.svg' | grep -E '\.(py|ipynb|json|sh|md)$' | xargs ls -S -l | awk '{print $5,$9}' | head -220
```

```
# LC-beh-physiology-analysis

### Table of Contents
- LC-beh-physiology-analysis
    - Table of Contents
    - Overview
- Code
    - Data Preparation Pipeline
    - Analysis Notebooks
        - Behavior
        - Behavior and Electrophysiology
        - Pupil
        - Electrophysiology
        - Waveform and Spatial Organization
        - Behavior and Photometry
- Data
    - NWB Data on DANDI (001950)
    - Electrophysiology Recordings with and without behavior
    - Anatomical Registration and Spatial Mapping
    - Behavior Video Tracking
[... 321 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code && cat locus_coeruleus_norepinephrine_neurons/README.md; cat LCNE-patchseq-figures/README.md; git -C LCNE-patchseq-figures ls-files; git -C aind_stan_fit_sim ls-files | head -60
```

```
# Locus Coeruleus Norepinephrine Neurons

This repository is an index of the computational capsules associated with our publication on locus coeruleus norepinephrine (LC-NE) neurons. Each capsule contains the code, environment, and links to data needed to reproduce the corresponding analyses and figures.

The full collection is also available as a public Code Ocean collection:
[https://codeocean.allenneuraldynamics.org/collections/9cf044ce-93c7-4c7e-bfa1-5d8c37aa42ec](https://codeocean.allenneuraldynamics.org/collections/9cf044ce-93c7-4c7e-bfa1-5d8c37aa42ec)

## Capsules

| # | Capsule | Description | GitHub | Code Ocean |
|---|---------|-------------|--------|------------|
| 1 | trailmap_with_point_calls | Immunolabeling in cleared brains: LC-NE neuron definition and brain-wide projection imaging (data prep) | [GitHub](https://github.com/AllenNeuralDynamics/trailmap_with_point_calls) | [Code Ocean](https://codeocean.allenneuraldynamics.org/capsule/0999722/tree) |
| 2 | LC_H2B_points_to_mesh | Figure generation from LC-NE point data | [GitHub](https://github.com/AllenNeuralDynamics/LC_H2B_points_to_mesh) | [Code Ocean](https://codeocean.allenneuraldynamics.org/capsule/8736312/tree) |
| 3 | aind-LC-morphologies | ExA-SPIM single neuron reconstructions projection analysis | [GitHub](https://github.com/AllenNeuralDynamics/aind-LC-morphologies) | [Code Ocean](https://codeocean.allenneuraldynamics.org/capsule/5888750/tree) |
| 4 | LC somatodendritic morphology analysis | ExA-SPIM somatodendritic morphology analysis | [GitHub](https://github.com/AllenNeuralDynamics/LC-somatodendritic-morphology) | [Code Ocean](https://codeocean.allenneuraldynamics.org/capsule/7421970/tree) |
| 5 | aind-LC-morphologies_supplemental_figure | Supplemental analysis of LC reconstruction Markov models | [GitHub](https://github.com/AllenNeuralDynamics/aind-LC-morphologies_supplemental_figure) | [Code Ocean](https://codeocean.allenneuraldynamics.org/capsule/7470432/tree) |
| 6 | LC-NE_retrograde_
[... 198 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/aind-beh-ephys-analysis && sed -n 150,400p README.md; cd code/beh_ephys_analysis/session_combine; for f in metrics/*.json metrics/*/*.json; do echo "== $f"; cat $f; echo; done; cat figure_preparation/sequence.txt
```

```
**Run time:** ~3 min\
**Manuscript figure panels:** Fig. E13 d,f,g(right),h,j,l,n\
**Prerequisites:**
- Preprocessed per-session pupil data, unit quality metrics and behavioral regression results, waveform features and basic ephys characterization, session-level behavioral performance metrics


## Electrophysiology Analysis

### Opto-Tagging Examples
**Notebook:** [`F_ephys_opto_examples.ipynb`](code/beh_ephys_analysis/session_combine/manuscript_figures/F_ephys_opto_examples.ipynb)\
Generates single-unit example rasters, PSTHs, and raw voltage traces for opto-tagging and antidromic-stimulation experiments, illustrating light-evoked spiking and collision tests for identified LC-NE and projection neurons.\
**Run time:** ~8 min\
**Manuscript figure panels:** Fig. E10 c,d(left,right),i\
**Prerequisites:**
- Per-session spike and raw opto-stimulation trace data

### Antidromic stimulation
**Notebook:** [`F_antidromic_combined.ipynb`](code/beh_ephys_analysis/session_combine/manuscript_figures/F_antidromic_combined.ipynb)\
Identifies and characterizes antidromically-activated projection neurons across sessions. Applies a tiered classification system (tier 1: jitter, collision test, and antidromic response criteria; tier 2: looser thresholds) to classify PrL → subcortical projection neurons.\
**Run time:** ~1 min\
[... 922 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/aind-beh-ephys-analysis/code/beh_ephys_analysis/session_combine; cat figure_preparation/response_tstats_generation.py; cat figure_preparation/photometry_generation.py
```

```
<persisted-output>
Output too large (34KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6643535e-346b-4079-957c-c1302fb2c6bf/tool-results/b2cllw5uw.txt

Preview (first 2KB):
"""
Step 8 of figure preparation pipeline: Generate trial-aligned response t-statistics for all units.

Prerequisites:
    MUST run FIRST:
    1. make_combined_unit_tbl.py (Step 1) - Creates combined_unit_tbl.pkl

    Data requirements:
    - combined_unit_tbl.pkl from Step 1 (contains spike times)
    - Per-session trial tables (goCue times, choice times, reward times)
    - Session tables for trial-by-trial behavioral events
    - Quality metrics and drift information for stable recording periods

Pipeline Position:
    Script #8 in sequence.txt (line 8)
    Can run IN PARALLEL with:
[... 39 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/aind-beh-ephys-analysis/code/beh_ephys_analysis/session_combine; python - <<'E'
import json
nb=json.load(open('manuscript_figures/F_ephys_behavior_action&outcome.ipynb'))
for i,c in enumerate(nb['cells']):
    s=''.join(c['source'])
    if not s.strip(): continue
    print(f'##### {i} {c["cell_type"]}'); print(s)
    for o in c.get('outputs',[]):
        t=''.join(o.get('text',[])) if o.get('output_type')=='stream' else ''.join(o.get('data',{}).get('text/plain',[]))
        if t.strip(): print('--> OUT:',t[:700])
E
```

```
<persisted-output>
Output too large (113KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6643535e-346b-4079-957c-c1302fb2c6bf/tool-results/bnujsd44z.txt

Preview (first 2KB):
##### 0 markdown
# F_ephys_behavior_action&outcome.ipynb

## Purpose
The primary neural coding notebook. Analyzes how single units encode behavioral variables related to actions and outcomes during the task. This notebook performs GLM-based analysis to identify neurons tuned to specific task variables including outcome, chosen action (Q-value), and policy updates.

## Prerequisites
- `manuscript_fig_prep/waveforms_np/combined_features.csv` — waveform features (spike width, peak-to-trough ratio) for all units
- `manuscript_fig_prep/basic_ephys/basic_ephys.pkl` — basic electrophysiology metrics (firing rates, ISI violations, presence ratios)
- `manuscript_fig_prep/combined_unit_tbl/combined_unit_tbl.pkl` — combined unit table with tagging information
- `manuscript_fig_prep/combined_session_tbl/combined_session_tbl.pkl` — session-level quality control table
- `manuscript_fig_prep/outcome_regressions/model_combined_beh_all.csv` — GLM regression results encoding outcome, Q-values, choice, and policy updates
- `manuscript_fig_prep/response_regression/response_ratio_beh_all_go_cue.csv` — go-cue response regression results
- `data/LC_percentile_meshes/core_mesh.obj` — LC core mesh for anatomical mapping
- `manuscript_fig/F_photometry/compare_params/scatter_data_hit_svs.csv` — fiber photometry data for comparison

[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/aind-beh-ephys-analysis/code/beh_ephys_analysis/session_combine; python - <<'E'
import json
for f in ['F_behavior_w_FP','F_hit_miss','F_basic_ephys','F_spont_choice_lick_neuron']:
    nb=json.load(open(f'manuscript_figures/{f}.ipynb'))
    print('\n@@@@@@@@@@',f)
    for i,c in enumerate(nb['cells']):
        s=''.join(c['source'])
        if not s.strip(): continue
        print(f'##### {i} {c["cell_type"]}'); print(s[:6000])
        for o in c.get('outputs',[]):
            t=''.join(o.get('text',[])) if o.get('output_type')=='stream' else ''.join(o.get('data',{}).get('text/plain',[]))
            if t.strip(): print('--> OUT:',t[:500])
E
```

```
<persisted-output>
Output too large (84.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6643535e-346b-4079-957c-c1302fb2c6bf/tool-results/b44am0i28.txt

Preview (first 2KB):
@@@@@@@@@@ F_behavior_w_FP
##### 0 markdown
# F_behavior_w_FP.ipynb

## Purpose
Behavioral analysis restricted to sessions with simultaneous fiber photometry (FP) recordings. Fits choice-history GLMs, visualizes behavioral performance distributions, plots fitted RL model parameters, and examines lick-rate modulation by reward prediction error.

## Prerequisites
- `combined_beh_sessions.pkl` — combined session table with per-session behavioral metrics and fitted Q-learning parameters (`manuscript_fig_prep_dir/combined_session_tbl/`)
- `beh_only.json` — behavioral quality-control criteria (`code/beh_ephys_analysis/session_combine/metrics/`)
- Per-session NWB files — accessed via `makeSessionDF()` / `get_history_from_nwb()` for each quality-controlled session
- Per-session lick data — accessed via `load_licks()` for post-outcome lick-rate computation

## Figure Panels
- **Figure4c**: Choice-history logistic regression coefficients (errorbar plot)
- **Figure5e**: Switch-vs-stay dependence on reward and choice history (errorbar plot)
[... 22 more lines not kept]
```

**Agent calls Bash**

```bash
T=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6643535e-346b-4079-957c-c1302fb2c6bf/tool-results; sed -n '60,1000p' $T/b2cllw5uw.txt | head -c 29000
```

```
import re

import matplotlib.gridspec as gridspec
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from aind_ephys_utils import align
from joblib import Parallel, delayed
from utils.beh_functions import (
    get_session_tbl,
    get_unit_tbl,
    session_dirs,
)
from utils.capsule_migration import CAPSULE_ROOT, capsule_directories
from utils.combine_tools import apply_qc, to_str_intlike
from utils.ephys_functions import *

capsule_dirs = capsule_directories()
# %%
criteria_name = 'beh_all'
[... 658 more lines not kept]
```

**Agent calls Bash**

```bash
T=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6643535e-346b-4079-957c-c1302fb2c6bf/tool-results; tail -c +2000 $T/bnujsd44z.txt | head -c 29000
```

```
nd distribution in space (histogram, scatter)
- **Figure6e**: Chosen-value versus outcome effects on spike rates (scatter)
- **Figure6f**: Regression coefficient angle distribution for LC-NE neurons (polar histogram)
- **Figure6g**: Average activity of reward- and no-reward-excited neurons versus RPE (errorbar plot)
- **Figure6h**: Behavioral choice-change versus neuron activity (errorbar plots)
- **FigureE12a**: Respond-vs-ignore decoding by auROC (heatmap)
- **FigureE12b**: Switch-vs-stay decoding by auROC (heatmap)
- **FigureE12c**: Reward-vs-no-reward decoding by auROC (heatmap)
- **FigureE12e**: Baseline-response activity correlation distribution (histogram)
- **FigureE12f_bottom**: Respond-vs-ignore baseline regression versus tonic modulation strength (scatter)
- **FigureE12f_top**: Lick-response spike increase versus tonic modulation strength (scatter)
- **FigureE14i_left**: Baseline axonal activity in PL for lick-response (histogram)
- **FigureE14i_right**: Baseline single neuron activity for lick-response (histogram, scatter)
##### 1 code
import os

# Resolve code/beh_ephys_analysis (the folder containing `utils`) relative to this
# file's location, so imports work no matter where the repo is checked out.
import pathlib
import sys
[... 596 more lines not kept]
```

**Agent calls Bash**

```bash
T=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6643535e-346b-4079-957c-c1302fb2c6bf/tool-results; tail -c +31000 $T/bnujsd44z.txt | head -c 29000
```

```
ar for mean and standard deviation
    mean_0_bl_mean = np.nanmean(mean_0_baseline)
    mean_1_bl_mean = np.nanmean(mean_1_baseline)
    sd_0 = np.nanstd(mean_0_baseline)
    sd_1 = np.nanstd(mean_1_baseline)
    axes[2].errorbar(mean_0_bl_mean, mean_1_bl_mean, xerr=sd_0, yerr=sd_1, fmt='o', color='red', ecolor='black', elinewidth=2, capsize=4)
    max_val = max(np.nanmax(mean_0_baseline), np.nanmax(mean_1_baseline))
    axes[2].plot([0, max_val], [0, max_val], "k--", alpha=0.5)
    axes[2].set_xlabel(f"Mean baseline rate ({cat_col}=0)")
    axes[2].set_ylabel(f"Mean baseline rate ({cat_col}=1)")
    axes[2].set_title("Baseline firing rate")

    axes[3].scatter(mean_0_response, mean_1_response, alpha=1, edgecolors="white", s=30)
    # add errorbar for mean and standard deviation
    mean_0_resp_mean = np.nanmean(mean_0_response)
    mean_1_resp_mean = np.nanmean(mean_1_response)
    sd_0 = np.nanstd(mean_0_response)
    sd_1 = np.nanstd(mean_1_response)
    axes[3].errorbar(mean_0_resp_mean, mean_1_resp_mean, xerr=sd_0, yerr=sd_1, fmt='o', color='red', ecolor='black', elinewidth=2, capsize=4)
    max_val = max(np.nanmax(mean_0_response), np.nanmax(mean_1_response))
[... 639 more lines not kept]
```

**Agent calls Bash**

```bash
T=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6643535e-346b-4079-957c-c1302fb2c6bf/tool-results; tail -c +60000 $T/bnujsd44z.txt | head -c 29000
```

```
5.4, -0.45])  # in mm
planes = {'sag': [ap, dv], 'hor': [ml, ap], 'cor': [ml, dv]}
norm = Normalize(vmin=0, vmax=1)


mesh = load_mesh(mesh_file)
mesh_vertices = np.array(mesh.vertices)
mesh_vertices = mesh_vertices/1000
if 'scratch' in mesh_file:
    mesh_vertices = (mesh_vertices - np.array([216, 18, 228]))*25/1000
    mesh_vertices_lps = pir_to_lps(mesh_vertices) # convert to lps
    mesh_vertices_mm = mesh_vertices_lps
else:
    mesh_vertices_mm = mesh_vertices.copy()
    mesh_vertices_mm[:, 2] = -mesh_vertices_mm[:, 2]
    mesh_vertices_mm[:, 0] = -mesh_vertices_mm[:, 0]
    mesh_vertices_mm = mesh_vertices_mm - bregma_LPS_mm
mesh_vertices_mm[:, ml] = np.abs(mesh_vertices_mm[:, ml])
##### 43 code
ml, ap, dv = 0, 1, 2
[... 611 more lines not kept]
```

**Agent calls Bash**

```bash
T=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6643535e-346b-4079-957c-c1302fb2c6bf/tool-results; tail -c +89000 $T/bnujsd44z.txt | head -c 29000
```

```
n
mask = (
    ~np.isnan(x_data) &
    ~np.isnan(y_data) &
    ~np.isnan(c_data)
)

# Correlations
r_x, p_x = pearsonr(x_data[mask], c_data[mask])
r_y, p_y = pearsonr(y_data[mask], c_data[mask])

# Axis labeling with significance coloring
plt.xlabel(
    f'{x_val} (r={r_x:.2f}, p={p_x:.2e})',
    color='red' if p_x < 0.05 else 'black'
)

plt.ylabel(
    f'{y_val} (r={r_y:.2f}, p={p_y:.2e})',
    color='red' if p_y < 0.05 else 'black'
[... 552 more lines not kept]
```

**Agent calls Bash**

```bash
T=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6643535e-346b-4079-957c-c1302fb2c6bf/tool-results; tail -c +2000 $T/b44am0i28.txt | head -c 29000
```

```
# script mode
except NameError:
    try:
        _here = pathlib.Path(__vsc_ipynb_file__).resolve().parent  # VS Code notebook
    except NameError:
        _here = pathlib.Path(os.getcwd())                    # other Jupyter fallback

_beh_ephys_root = str((_here / '../..').resolve())
if _beh_ephys_root not in sys.path:
    sys.path.insert(0, _beh_ephys_root)
import json
import pickle
import warnings

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
import statsmodels.api as sm
from scipy.stats import zscore
[... 600 more lines not kept]
```

**Agent calls Bash**

```bash
T=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6643535e-346b-4079-957c-c1302fb2c6bf/tool-results; tail -c +31000 $T/b44am0i28.txt | head -c 29000
```

```
s not None:
        save_panels(fig, target_folder, f'{plot_col}_{cate_col}_scatter_animal_color', panels, exts=('pdf',))
        save_panel_csv(plot_df, target_folder, f'{plot_col}_{cate_col}_scatter_animal_color', panels)
    else:
        plt.savefig(os.path.join(target_folder, f'{plot_col}_{cate_col}_scatter_animal_color.pdf'))
    print(f'Saved figure to {target_folder} as {plot_col}_{cate_col}_scatter_animal_color.pdf')
##### 37 markdown
## Lick Latency: Switch vs Stay

Compare post-outcome lick latency between switch trials and stay trials. Each session is a point; points above the diagonal indicate longer lick latency on switch trials. Animal identity is color-coded to reveal individual differences.
##### 38 code
plot_scatter_by_category('lick_lat', 'svs')
--> OUT: Saved figure to /root/capsule/scratch/results/manuscript/figures/F_beh as lick_lat_svs_scatter_animal_color.pdf

--> OUT: <Figure size 600x600 with 1 Axes>
##### 39 code
plot_scatter_by_category('lick_lat', 'svs')
--> OUT: Saved figure to /root/capsule/scratch/results/manuscript/figures/F_beh as lick_lat_svs_scatter_animal_color.pdf

--> OUT: <Figure size 600x600 with 1 Axes>
[... 530 more lines not kept]
```

**Agent calls Bash**

```bash
T=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6643535e-346b-4079-957c-c1302fb2c6bf/tool-results; tail -c +60000 $T/b44am0i28.txt | head -c 29000
```

```
left=True,
    labelleft=True
)

# compute correlation and add to title
corr_coef, p_value = pearsonr(features_combined[mask][x_val], features_combined[mask][y_val])
g.fig.suptitle(f'Pearson r: {corr_coef:.2f}, p-value: {p_value:.3e}', fontsize=16)
plt.tight_layout()
save_panels(g.fig, target_folder, f'joint_plot_{x_val}_{y_val}_{criteria_name}', ['Figure4h'], exts=('svg',), dpi=300, bbox_inches='tight')
# ---- panel CSV (rule 1 scatter) ----
_m = features_combined['be_filter'].values
save_panel_csv(columns_to_df(**{x_val: features_combined[x_val][_m].values, y_val: features_combined[y_val][_m].values}), target_folder, f'joint_plot_{x_val}_{y_val}_{criteria_name}', ['Figure4h'])

##Figure4h##
--> OUT: ['/root/capsule/scratch/results/manuscript/figures/F_basic_ephys/Figure4h_joint_plot_bl_response_corr_short_response_rate_mean_basic_ephys_all.csv']
--> OUT: <Figure size 600x600 with 3 Axes>

@@@@@@@@@@ F_spont_choice_lick_neuron
##### 0 markdown
# F_spont_choice_lick_neuron.ipynb
[... 492 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/aind-beh-ephys-analysis/code/beh_ephys_analysis; python - <<'E'
import json
def show(f,skip=(),lim=3500,out=600):
    nb=json.load(open(f'session_combine/manuscript_figures/{f}.ipynb'))
    print('\n@@@@@@@@@@',f)
    for i,c in enumerate(nb['cells']):
        s=''.join(c['source'])
        if not s.strip() or i in skip or c['cell_type']=='markdown' and i>0: continue
        print(f'##### {i}'); print(s[:lim])
        for o in c.get('outputs',[]):
            t=''.join(o.get('text',[])) if o.get('output_type')=='stream' else ''.join(o.get('data',{}).get('text/plain',[]))
            if t.strip() and '<Figure' not in t: print('--> OUT:',t[:out])
show('F_photometry_tuning_psth',lim=4500)
E
```

```
<persisted-output>
Output too large (31.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6643535e-346b-4079-957c-c1302fb2c6bf/tool-results/bb1gnys68.txt

Preview (first 2KB):
@@@@@@@@@@ F_photometry_tuning_psth
##### 0
# F_photometry_tuning_psth.ipynb

## Purpose
Computes tuning curves and PSTHs for prelimbic cortex (PL) fiber photometry signals, and visualizes GLM coefficient distributions for outcome, chosen-value, hit, and switch/stay regressors.

## Prerequisites
- `hopkins_FP_session_assets.csv` — session inventory for all fiber photometry recordings (`code/data_management/`)
- Per-session photometry data via `get_FP_data` and behavioral tables via `get_session_tbl`
- `population_GLM_session-wise_PL_G_tri-exp_mc_choice_time_win2_thresh0.5_formula_1_outcomexipsi_Qchosen_iso.pkl` — session-wise GLM results (`manuscript_fig_prep_dir/photometry_regressions/`)
- `population_GLM_animal-wise_PL_G_tri-exp_mc_choice_time_win2_thresh0.5_formula_1_outcomexipsi_Qchosen_iso.pkl` — animal-wise GLM results (`manuscript_fig_prep_dir/photometry_regressions/`)
- `population_GLM_session-wise_PL_G_tri-exp_mc_goCue_start_time_win2_thresh0.5_formula_1_hit.pkl` (`manuscript_fig_prep_dir/photometry_regressions/`)
- `population_GLM_session-wise_PL_G_tri-exp_mc_goCue_start_time_win0.75_thresh0.5_formula_1_svs_outcome.pkl` (`manuscript_fig_prep_dir/photometry_regressions/`)
- `population_GLM_animal-wise_PL_G_tri-exp_mc_goCue_start_time_win2_thresh0.5_formula_1_hit.pkl` (`manuscript_fig_prep_dir/photometry_regressions/`)
- `population_GLM_animal-wise_PL_G_tri-exp_mc_goCue_start_time_win0.75_thresh0.5_formula_1_svs_outcome.pkl` (`manuscript_fig_prep_dir/photometry_regressions/`)
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/aind-beh-ephys-analysis/code/beh_ephys_analysis; python - <<'E'
import json
def show(f,lim=3500,out=900):
    nb=json.load(open(f'session_combine/manuscript_figures/{f}.ipynb'))
    print('\n@@@@@@@@@@',f)
    for i,c in enumerate(nb['cells']):
        s=''.join(c['source'])
        if not s.strip() or c['cell_type']=='markdown' and i>0: continue
        print(f'##### {i}'); print(s[:lim])
        for o in c.get('outputs',[]):
            t=''.join(o.get('text',[])) if o.get('output_type')=='stream' else ''.join(o.get('data',{}).get('text/plain',[]))
            if t.strip() and '<Figure' not in t: print('--> OUT:',t[:out])
show('F_spatial-axis-comparison',lim=2600)
E
```

```
@@@@@@@@@@ F_spatial-axis-comparison
##### 0
# F_spatial-axis-comparison.ipynb

## Purpose
Integrates three datasets to compare cellular organization axes: electrophysiology waveform features, MERFISH spatial transcriptomics (~2,300 cells, 315 genes), and retrograde tracing from 37 brains. Fits a primary spatial axis to each dataset using CCA (waveform, gene expression) or LDA (projection targets) and compares principal spatial gradients across data modalities. Projects LC neuron coordinates onto all three axes to test whether functional behavioral tuning is spatially organized.

## Prerequisites

Required input files:
- `{manuscript_fig_prep_dir}/combined_unit_tbl/combined_unit_tbl.pkl` — combined unit table with CCF coordinates and session/unit IDs
- `{manuscript_fig_prep_dir}/waveforms_np/combined_features.csv` — waveform PC features per unit
- `{data_dir}/LC_percentile_meshes/core_mesh.obj` — LC core mesh for anatomical overlays
- `{data_dir}/merfish_data/adata_mer_subset_2_2k.h5ad` — MERFISH spatial transcriptomics (~2,300 cells, 315 genes)
- `{data_dir}/LC_retro/manual_proofread_ccf_37brains.csv` — manually proofread retrograde tracing CCF coordinates (37 brains)
- `{manuscript_fig_dir}/F_ephys_beh_action&outcome/features_combined_beh_all.pkl` — combined behavioral feature table

## Figure Panels

- **Figure5d**: Respond-vs-ignore encoding along axonal-projection and gene-expression axes (scatter, regression)
[... 528 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/aind-beh-ephys-analysis/code/beh_ephys_analysis; sed -n 60,420p session_combine/figure_preparation/beh_combined_outcome_generation.py; grep -n "def hit_glm_all_trial" -A95 utils/beh_functions.py | head -150; grep -n "def _build_hit_glm_session_df" -A60 utils/beh_functions.py
```

```
sys.path.insert(0, _beh_ephys_root)
import json
import pickle
import warnings

import matplotlib.gridspec as gridspec
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from aind_ephys_utils import align
from scipy.stats import zscore
from utils.beh_functions import (
    get_unit_tbl,
    makeSessionDF,
    session_dirs,
)
from utils.capsule_migration import CAPSULE_ROOT, capsule_directories
from utils.combine_tools import apply_qc, merge_df_with_suffix, to_str_intlike
from utils.ephys_functions import *

[... 463 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/aind-beh-ephys-analysis/code/beh_ephys_analysis; grep -n "def makeSessionDF" -A230 utils/beh_functions.py; grep -n "def spatial_dependence_summary" -A170 utils/combine_tools.py
```

```
1243:def makeSessionDF(session, cut = [0, np.nan], model_name = None, cut_interruptions = False, load_glm = False):
1244-    capsule_dirs = capsule_directories()
1245-    session_dir = session_dirs(session)
1246-    tblTrials = get_session_tbl(session)
1247-
1248-    if model_name is not None:
1249-        model_dv, cut = load_model_dv(session, model_name)
1250-    if cut is not None:
1251-        if np.isnan(cut[1]):
1252-            tblTrials = tblTrials.iloc[cut[0]:].copy()
1253-        else:
1254-            tblTrials = tblTrials.iloc[cut[0]:cut[1]].copy()
1255-        
1256-    # tblTrials.reset_index(inplace=True)
1257-    trialStarts = tblTrials.loc[tblTrials['animal_response']!=2, 'goCue_start_time'].values
1258-    responseTimes = tblTrials[tblTrials['animal_response']!=2]
1259-    responseTimes = responseTimes['reward_outcome_time'].values
1260-
1261-    # responseInds
1262-    responseInds = tblTrials['animal_response']!=2
[... 472 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/aind-beh-ephys-analysis/code/beh_ephys_analysis; python - <<'E'
import json
def show(f,lim=2500,out=700):
    nb=json.load(open(f'session_combine/manuscript_figures/{f}.ipynb'))
    print('\n@@@@@@@@@@',f)
    for i,c in enumerate(nb['cells']):
        s=''.join(c['source'])
        if not s.strip() or c['cell_type']=='markdown' and i>0: continue
        print(f'##### {i}'); print(s[:lim])
        for o in c.get('outputs',[]):
            t=''.join(o.get('text',[])) if o.get('output_type')=='stream' else ''.join(o.get('data',{}).get('text/plain',[]))
            if t.strip() and '<Figure' not in t: print('--> OUT:',t[:out])
show('F_waveform_space')
show('F_cross_correlation')
E
```

```
<persisted-output>
Output too large (88.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6643535e-346b-4079-957c-c1302fb2c6bf/tool-results/bp5moeiz6.txt

Preview (first 2KB):
@@@@@@@@@@ F_waveform_space
##### 0
# F_waveform_space.ipynb

## Purpose

Characterizes action potential waveform morphology across the LC unit population (silicon probe recordings). Extracts quantitative waveform shape features, reduces dimensionality via PCA, maps feature values and PC scores onto CCF anatomical coordinates with brain mesh overlays, and tests spatial dependence statistics. Opto-tagged units are overlaid to reveal waveform-type identity.

## Prerequisites

Required input files:
- `combined_unit_tbl.pkl` — filtered unit table with CCF coordinates (`manuscript_fig_prep_dir/combined_unit_tbl/`)
- `waveform_all.json` — quality-control criteria (`code/beh_ephys_analysis/session_combine/metrics/`)
- `combined_antidromic_results.pkl` — antidromic stimulation results (`manuscript_fig_prep_dir/antidromic_analysis/PrL_S1/`)
- `combined_features.csv` — pre-computed waveform shape features (`manuscript_fig_prep_dir/waveforms_np/`)
- `core_mesh.obj` — LC core mesh for anatomical overlays (`data_dir/LC_percentile_meshes/`)
[... 25 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/aind-beh-ephys-analysis/code/beh_ephys_analysis; python - <<'E'
import json
def show(f,lim=2500,out=700):
    nb=json.load(open(f'session_combine/manuscript_figures/{f}.ipynb'))
    print('\n@@@@@@@@@@',f)
    for i,c in enumerate(nb['cells']):
        s=''.join(c['source'])
        if not s.strip() or c['cell_type']=='markdown' and i>0: continue
        print(f'##### {i}'); print(s[:lim])
        for o in c.get('outputs',[]):
            t=''.join(o.get('text',[])) if o.get('output_type')=='stream' else ''.join(o.get('data',{}).get('text/plain',[]))
            if t.strip() and '<Figure' not in t: print('--> OUT:',t[:out])
show('F_pupil_beh_ephys')
show('F_lick_train_analysis',lim=2200)
E
```

```
<persisted-output>
Output too large (46.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6643535e-346b-4079-957c-c1302fb2c6bf/tool-results/bohffbxlt.txt

Preview (first 2KB):
@@@@@@@@@@ F_pupil_beh_ephys
##### 0
# F_pupil_beh_ephys.ipynb

## Purpose
This notebook analyzes the relationship between pupil dilation dynamics and neural activity during the dynamic foraging task. It examines cross-correlations between pupil size and firing rates, identifies temporal dynamics of pupil-neural coupling, and relates these features to behavioral performance and neural response properties.

## Prerequisites
- `code/data_management/hopkins_session_assets.csv` — session list
- `{session}_unit_pupil_correlation_results.pickle` — per-session unit-level pupil cross-correlation and auto-correlation results (from ephys_processed_dir_curated)
- `{session}_pupil_lm_results.pkl` — per-session pupil linear model fits with T-statistics for behavioral regressors (from beh_fig_dir)
- `manuscript_fig_prep_dir/waveforms_tt/combined_features.csv` — waveform shape features per unit
- `manuscript_fig_prep_dir/basic_ephys/basic_ephys.pkl` — basic ephys metrics (firing rates, response properties, quality filters)
- `manuscript_fig_prep_dir/combined_unit_tbl/combined_unit_tbl.pkl` — combined unit table with CCF coordinates and quality flags
- `code/beh_ephys_analysis/session_combine/metrics/beh_all.json` and `beh_all_beh.json` — QC constraint definitions
- `manuscript_fig_prep_dir/outcome_regressions/model_combined_beh_all.csv` — outcome/value regression coefficients per unit
[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/aind-beh-ephys-analysis/code/beh_ephys_analysis; grep -n "def population_GLM" -A150 utils/photometry_combine.py | head -330; sed -n 60,330p session_combine/figure_preparation/basic_ephys_generation.py
```

```
324:def population_GLM(
325-        session_list, region, 
326-        channel='G_tri-exp_mc', formula='spikes ~ 1 + outcome + choice + Qchosen', align='CSon',
327-        window_size = 500, thresh = 0.5, pre_time = 2000, post_time = 3000, polar_regressors = ['outcome', 'Qchosen'], step_size=100):
328-    all_T = []
329-    all_P = []
330-    all_E = []
331-    results = Parallel(n_jobs=-4)(delayed(process_session)(
332-        session, region, channel, formula, align,
333-        window_size=window_size, thresh=thresh, pre_time=pre_time, post_time=post_time, step_size=step_size
334-    ) for session in session_list)
335-
336-    # results = []
337-    # for session in session_list:
338-    #     regressors, TvCurrU, PvCurrU, EvCurrU, session = process_session(
339-    #         session, region, channel, formula, align,
340-    #         window_size=window_size, thresh=thresh, pre_time=pre_time, post_time=post_time, step_size=step_size
341-    #     )
342-    #     results.append((regressors, TvCurrU, PvCurrU, EvCurrU, session))
343-    regressors,all_T, all_P, all_E, processed_sessions = zip(*results)
[... 494 more lines not kept]
```

## Prompt

This session is being continued from a previous conversation that ran out of context. The summary below covers the earlier portion of the conversation.


Summary:
1. **Primary Request and Intent**

   I am the **reader** for paper `su-2026` (doi:10.1038/s41586-026-11026-0) in the reproduction registry checked out at ` (branch `attempt/su-2026`). The job is to write **one claims file for the paper, `claims/su-2026.yaml`**, across its two datasets (`001893` and `001950`), following steps 1 to 4 of the "Reader" section of `docs/protocol.md`. The full user message is in section 6. The requirements:
   - Write from the full text, never from the abstract. Stop only if the full text, the Methods or a needed supplement is missing. The version of record is complete (see section 5), so writing may proceed.
   - Give each claim `datasets:`, the folder names of the datasets it rests on.
   - Reuse ids from `claims/su-2026/001893.yaml` and `claims/su-2026/001950.yaml` where the finding is the same, so outcomes can be compared.
   - Every part of a criterion's method comes from the paper or its code, cited. Details that are not fixed are named as open, with the readings the paper allows.
   - Check every quote with `python tools/claims_check.py claims/su-2026.yaml paper/10.1038-s41586-026-11026-0.txt`. Fix the quote, never the checker.
   - The opening comment carries the provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-28, protocol as stated in docs/protocol.md (version `pilot-14`).
   - Prose is plain: no em dashes, never the word "rather". YAML plain scalars must not contain ": ".
   - The final message is a concise report: text read (version, supplement); number of claims and how many have quotes, statistics and criteria; open details and the readings named for each; anything missing from the paper that a claim needed.

2. **Key Technical Concepts**
   - Claims schema `schemas/claims.schema.json` (schema_version 2):
     - Top-level keys are `schema_version`, `paper`, `claims`, optional `checks`. A paper-level file **leaves out** `dataset`.
     - Claim keys: id, statement, source, kind (finding/link), quote XOR inferred, expected (object or list of quantity/value/tolerance/unit), statistics (each entry needs `p` or `ci`; also about, test, statistic, p_relation "=", "<", ">", corrected, n), criterion, depends_on, data (dataset/with_labels/with_inputs/elsewhere), `where` (required for elsewhere), `datasets` (list of strings, e.g. `"001893"`). No other keys are allowed.
     - ids match `^[a-z0-9]+(-[a-z0-9]+)*$`.
     - No existing `claims/*.yaml` uses `datasets:`, so there is no example. A claim on data in neither dataset is `data: elsewhere` with `where`.
   - Protocol rules:
     - Tolerance is the paper's own uncertainty, otherwise 10%. Reported ranges are widened by 10% of each bound.
     - Statistics record results, not selection thresholds.
     - Absence claims are judged on the paper's test alone, and the several-readings rule does not apply to them.
     - Where Methods and code disagree, the Methods are the main reading and the code is the variant. Where the Methods are silent, follow the code and say so.
     - Link claims are normally added by the author.
   - Sources: figure panel, or section plus paragraph.

3. **Files and Code Sections**

   Nothing has been created or modified in the repository. `claims/su-2026.yaml` does not exist yet.

   **Read in full:** `docs/protocol.md` lines 1 to 340; `claims/fouke-2025.yaml` (format); both old claims files; the paper text (267 lines, the article body is all on line 268 region, use Grep with `-o` and context to find passages); `papers/datasets/su-2026.yaml`; the schema.

   **Not opened, on purpose:** `attempts/su-2026-01.yaml` and `questions/su-2026/`. They may show results from the data, which the reader must not see.

   **`paper/`** holds only `10.1038-s41586-026-11026-0.txt` (stored 2026-10-21, Crossref plus publisher HTML; no PDF). It has main text, Methods, legends and Extended Data (ED) Fig. 1 to 15 legends. Supplementary Tables 1 to 3 (injection coordinates and volumes, model priors) are not in it; no result rests on them.

   **Old `001893.yaml`** (30 claims) was read from the version of record, so its quotes and numbers already match this text. Ids: patchseq-sample, patchseq-ne-identity, patchseq-transcriptome-link (link, author-added), tau-table-link (link, author-added), patchseq-ap-waveform-spinal-vs-cortex, patchseq-ap-waveform-spinal-vs-cerebellum, patchseq-tau-cortex-vs-spinal, patchseq-tau-cortex-vs-cerebellum, lc-definition, axon-density, axon-length-and-branching, single-neuron-primary-targets, markov-renewal-model, mapseq-consistent, dorsal-ventral-projection-targets, retrograde-dorsal-cortex-ventral-spinal, snrnaseq-single-cluster, pseudospace-graded-genes, merfish-pseudospace-dorsal-ventral, retroseq-projection-gene-space, projection-and-expression-axes, behaviour-history-dependence, go-cue-response, ventral-respond-ignore, dorsal-switch-stay, cortex-input-switch, outcome-responses-spatial, rpe-predicts-choice-change, outcome-coefficients-cluster, frontal-axons-rpe, extracellular-waveform-spatial.

   **Old `001950.yaml`** was read from the bioRxiv **preprint** v1, so its quotes, figure numbers and several values must be redone from the version of record. Ids: lc-definition-counts, fig1-dense-axon-distribution, axon-length-and-branching, fig2c-primary-targets, fig2ef-dorsal-ventral-projections, fig3a-gene-expression-continuum, fig3c-pseudospace-dorsal-ventral, fig3d-retroseq-targets, fig3e-axes-separated, figs14k-patchseq-by-target, figs12-trials-per-session, iti-mean, fig4c-choice-history, fig5a-engagement-reward-history, fig5e-switch-history, fig6c-choice-change-rpe, fig4g-go-cue-excitation, fig4h-tonic-phasic-anticorrelation, figs15f-tonic-modulation-vs-engagement, fig5b-baseline-predicts-ignore, fig5c-ignore-ventral, fig5d-ignore-on-anatomy-axes, fig5g-switch-dorsal, fig5h-switch-on-anatomy-axes, fig5k-cortical-input-switch, figs17i-baseline-axons-vs-spiking, fig6-outcome-responsive-fraction, fig6a-outcome-space, figs18d-outcome-not-on-anatomy-axes, fig6f-outcome-angles-nonuniform, fig6f-cortex-projecting-rpe-biased, fig6g-rpe-vs-no-reward-populations, fig6h-opposing-behavior, fig6i-axons-rpe, fig6j-cortical-input-more-positive, figs14-waveform-space, figs15q-spontaneous-vs-task-licks, figs15t-crosscorrelogram-outcome-axis, figs16-pupil-spiking.

   Several findings have an id in both files (for example lc-definition and lc-definition-counts), and the 001893 physiology ids are coarser than the 001950 ones. My working idea was: Patch-seq ids from 001893 (datasets `"001893"`), in vivo ids from 001950 (datasets `"001950"`), and one id each for anatomy and expression claims (`elsewhere`).

   **Version-of-record values that differ from the old 001950 file**
   - Preprint figure S12 to S18 = ED Fig. 9 to 15. (S12→9, S13→10, S14→11, S15→12, S16→13, S17→14, S18→15.)
   - Results section titles are "LC-NE projections are spatially organized", "LC-NE neurons have graded gene expression in space", "LC-NE activity during action-outcome learning", "Frontal cortex LC-NE activity correlates with RPE".
   - Paragraphs, per the old 001893 check against the publisher HTML (the stored text has no breaks). In "LC-NE activity...": task and trial counts 2, choice history 3, extracellular waveform 4, Patch-seq 5, go cue 6, respond/ignore 7, switch/stay 8, cortex input 9. In "Frontal cortex...": outcome fraction, RL model and Fig. 6c, d 1; outcome space, clustering, 6g, 6h 2; axons 3.
   - Axons: 132 cells, 4 mice, 34.20 ± 12.83 cm, longest 70.32 cm, 17.7 branches/cm (R2 0.72, P 3.6e-38) against 1,549 neurons at 32.6 (R2 0.45, P 3.6e-201), ANCOVA P 3.9e-160.
   - snRNA-seq: 4,743 cells; pseudospace variance 0.46, first 10 PCs 0.80. MERFISH: 2,308 cells. Axes 20° apart, chi2(2) = 29.9; Fig. 3e prints P = 1e-4, ED Fig. 15c prints p = 3.25e-7 for the same value (inconsistency to note).
   - Trials per session: mean 342, range 94 to **800**.
   - Fig. 4c: 259 sessions, 32 mice, R2 0.60, prediction 0.88, exponential fit coefficient **1.50**. Methods equations now readable: **10 lags** for the choice, engagement and switch models, fit "for each mouse".
   - Fig. 5a: 345 sessions, 34 mice, mean ± 95% CI. Fig. 5b: 208 neurons, 15 mice. Fig. 5f: 241 neurons, 19 mice.
   - Fig. 5c: 103 cells, 15 mice, kNN R2 5.57e-2 P 8.4e-3, linear R2 0.152 P 1.4e-3. Fig. 5g: 114 cells, 15 mice, kNN R2 -4.96e-2 P 0.15, linear R2 0.168 P 3.0e-4.
   - Fig. 5d: r = **0.36** P 2.0e-4 (projection axis), r = **0.36** P 2.2e-4 (expression axis). Fig. 5h: r = **0.37** P 4.4e-5, r = **0.35** P 1.3e-4.
   - Fig. 5k Fisher P 7.8e-5. Fig. 6: 76.8% of cells; 6a P 3.0e-4; 6b success rate 0.87, log likelihood -0.24; 6c rho 0.84 P 0.0; 6f Rayleigh z 19.53 P 2.3e-9, Watson-Wheeler W 0.04 P 0.01; 6i 7 mice; 6j 67 sessions, 7 mice; 6k W 0.1 P 2.0e-4; Fisher for 6j/k **P 5.7e-3**. 6h legend: "Higher activity of neurons excited by reward correlated with larger change in choice likelihood".
   - Fig. 4g 240 of 241, 19 mice; 4h r -0.38 P 8.3e-11.
   - ED 9h Pearson r 0.39 p 1.54e-10, 9i Spearman r -0.17 p 7.5e-4 (lick preference; no old claim). ED 11b post-trough slope kNN p 0.59, linear 4.0e-3; 11c slope symmetry both 5.0e-4; 11d PC1 kNN 0.014, linear 2.0e-4. ED 12f r -0.59 p 4.63e-21 (top panel only; no r is printed for the bottom panel). ED 12j reaction-time t-statistics, 104 neurons, 15 mice. ED 12q r 0.49 p < 0.001.
   - ED 12t p-values: waveform **0.0025**, respond/ignore **0.146**, switch/stay **0.291**, reward **0.0005**. So the waveform axis is significant and the old statement (not waveform) is wrong for this version.
   - ED 14i: 4.2e-4 (Fisher, permutation), 6.7e-2 (Welch), 8.8e-2 (Fisher). ED 15d: r **0.05** p 0.61, r **0.09** p 0.32; which axes is not stated.
   - ED 13/Methods: tau mean 3.37, s.d. 1.03. ITI mean 4.83 s, range 1.1 to 20 s.
   - Methods now say Fisher's exact test is the one reported in the main text; the two-proportion z-test and label permutation are in the accompanying code. kNN uses k = 20 for behaviour and **k = 30 for waveforms**; 5,000 permutations; 5 folds; analyses only with at least 100 valid samples; CCA test uses 10,000 permutations.
   - Methods, photometry: isosbestic signal is a regressor in the linear models; 2 s window after outcome; 0.75 s after go cue for switch; 2 s before go cue for engagement; quality threshold 0.5 z-scored dF/F.
   - Data availability: the GitHub index, NeMO col-p9d5w39, Code Ocean collection 9cf044ce-93c7-4c7e-bfa1-5d8c37aa42ec. Methods name `aind_stan_fit_sim`, `LC-beh-physiology-analysis` and `JeremiahYCohenLab/sueAnalysis` (pupillometry; not cloned).

   **Code cloned to `$TMPDIR/code/`:** index `locus_coeruleus_norepinephrine_neurons` 43f7083 (lists 16 capsules, usable for `where`); `LCNE-patchseq-figures` 79fa20a; `aind-beh-ephys-analysis` 971c1ca, identical to `LC-beh-physiology-analysis` 971c1ca; `aind_stan_fit_sim` 89371ee. Paths below are under `aind-beh-ephys-analysis/code/beh_ephys_analysis/session_combine/`.

   **Code facts established**
   - `metrics/beh_all.json`: ISI violations ≤0.1, or ≤0.2 for tier_1 (cortex-projecting); p_max ≥0.55; latency 2 to 20 ms; eu ≤0.35; corr ≥0.95; sd (slow drift) ≤0.3; trial count 100 to 2000; also qc_pass, in_df, y_loc. It gives 297 units. With `beh_only.json` (session_len ≥90, p_sw_L ≥0.04, aN ≥0.15, diff_1 ≥0, bias within ±1.25; 345 sessions to 259, 32 mice) it gives **241 units, 19 mice, 106 sessions**; 115 with CCF, 15 mice, 33 sessions.
   - `response_tstats_generation.py`: OLS; all-trial formula `hit + amp + 1 + svs`, responded-trial formula `amp + svs + ipsi + ipsi:svs + 1`. Baseline -2 to -0.01 s, response 0.01 to 0.5 s from the go cue. `svs` = 1 only when this and the immediately previous trial are both responses with different sides. `hit` is dropped when fewer than 2 ignored trials. Drift cuts applied, `cut_interruptions=True`. Defined coefficients among the 241: 216 respond/ignore, 240 switch, 241 outcome.
   - `F_ephys_behavior_action&outcome.ipynb`: Fig. 5b (cell 27) uses `hit_clean`, which sets **rewarded trials to missing**, so ignored trials are compared with responded unrewarded trials, window -2 to 0.01 s, at least 3 trials per class. Fig. 5f (cell 29) defines switch against the previous **responded** trial, window 0.001 to 0.3 s. Fig. 4g counts p < 0.05 (prints 240 significant, 1 not). Spatial tests (cells 48, 49) use k = 20, 5 folds, 10,000 permutations, seed 42, FDR over six features; the figure prints uncorrected p. ML is mirrored by absolute value. Fig. 6e/f (cell 55): theta = arctan2(Qchosen coefficient, outcome coefficient), columns `_com_mc`, tier_1 against the remaining units, 5,000 permutations; photometry against all units for 6k, from `glm_coeff_theta_start_0.7.csv`. Rayleigh prints z 19.527, p 2.285e-9.
   - Cell 57: tier_1 against others, Welch and binary shift. Cell 61: photometry sessions against all selected units, for respond/ignore and switch/stay, Fisher plus z-test plus Welch.
   - Fig. 6g (cells 69 to 74): groups by sign of the outcome T (also `be_filter` and selected), **6 equal-width RPE bins split at zero**, window = auROC lag ± 0.75 s from outcome time, z-scored across bins. Fig. 6h (cells 76 to 82): groups with outcome p < 0.05 by sign, **8 quantile bins of spike rate**, target `policy_glm_change_log_odd`. The old file's "binning not stated" is therefore settled by the code.
   - auROC windows: Neuropixels early 0.736 s, late 1.782 s; tetrodes early 1.274 s, late 0.996 s. The window with the larger |T| is kept.
   - ED 12f: x is `bl_response_corr_short`; top y is `response_diff`, bottom y is `T_baseline_hit_all`; Pearson over the 241.
   - `F_basic_ephys.ipynb` Fig. 4h: population `basic_ephys_all.json` (p_max ≥0.6) with be_filter, **274 units, 21 mice**; y = (response_fr - bl_mean)/bl_mean; Pearson.
   - `F_behavior_w_FP.ipynb`: Fig. 4c and 5e pool trials of all 259 sessions, max_lag 10, statsmodels Logit; 4c uses reward side plus choice history; 5e uses no-reward side and choice history, each times previous choice. Trials are choices only (makeSessionDF). Fig. 6c_version2: 9 equal-width RPE bins per session, averaged over sessions; no rank correlation computed.
   - `F_hit_miss.ipynb` Fig. 5a: pools all 345 sessions, **15 lags** (Methods say 10), 95% CI.
   - `F_spont_choice_lick_neuron.ipynb` ED 12q: beh_all units (not cut to the 241), in-trial = 0 to 1.5 s after the go cue, 0.2 s bins, 0.05 s steps, peak within -1 to 0.5 s, video licks where available, Pearson.
   - `photometry_generation.py`: outcome formula `1+outcome*ipsi+Qchosen+iso`, aligned to **choice_time**, window 2 s, threshold 0.5, region PL, channel `G_tri-exp_mc`, session-wise and animal-wise. This includes the isosbestic signal, contrary to the old file. Engagement formula `1+hit`, go cue, window 2 s, no isosbestic. The switch/stay part of the script was cut off in my view.
   - `LCNE-patchseq-figures` README confirms the old Patch-seq criteria: 96 NWB files, dandiset version 0.260817.1647, rheobase protocols X3LP_Rheo_DA_0 and X5LP_Rheo_DA_0, -10 mV crossings, PC1 by SVD, Welch t-tests at cell level, tau from a frozen table missing for 14 of 96 cells. It says the NeMO collection is not used for manuscript figures.

   **Not yet read, each bearing on a criterion:** `beh_combined_outcome_generation.py` and `outcome_window_generation_parallel.py` (outcome regression); `basic_ephys_generation.py` (go-cue windows and test); the tail of `photometry_generation.py`, `utils/photometry_combine.py`, `F_photometry_tuning_psth.ipynb` (switch formula, 6i to 6l); `F_spatial-axis-comparison.ipynb` (axis vectors; the old file cites cell 25, b_z = [0.024, 0.332, 0.943] retrograde and b_y = [-0.248, 0.499, 0.830] MERFISH, but the r values have since changed; also which axes ED 15d uses); `F_cross_correlation.ipynb` (ED 12t); `F_waveform_space.ipynb` (ED 11, k); `F_pupil_beh_ephys.ipynb` (ED 13); `hit_glm_all_trial` in `utils/beh_functions.py`; `plot_glm_session_results` (R2 measure, exponential fit); `utils/combine_tools.py`.

4. **Errors and fixes**
   - `ls claims/su-2026.yaml` failed because the file does not exist yet; expected.
   - Large notebook dumps were truncated on screen. I read them in 29 kB slices from the saved outputs under `/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6643535e-346b-4079-957c-c1302fb2c6bf/tool-results/` (`b2cllw5uw.txt`, `bnujsd44z.txt`, `b44am0i28.txt`).
   - Cloning the repositories was slow (two are 2.1 GB). A system message followed: make slow commands finish sooner, still run every check, run independent parts at the same time in one call, keep scripts to about a minute, do not overload the machine or harm the project, look at anything I did not create before deleting it and ask if it holds something unmentioned, and still ask for authorization when I normally would.

5. **Problem Solving**
   - Completeness: the stored text is the version of record with Methods and all ED legends, so claims can be written. The old 001950 file's note that the version of record held only the abstract no longer applies.
   - Checks run: none on a claims file. `tools/claims_check.py` was only run with `--help`. It validates the schema, checks quotes word for word (fragments split on "...", in order), and looks up recorded p-values and interval bounds.
   - Quote quirks: the stored text keeps LaTeX and spacing, such as `\(p < 0.01\)`, `1.4 × 10 −3`, `Fig. 5c ;`, and curly apostrophes, so copy quotes from the file.
   - Files changed that I did not create: none. The only things created are the clones in `$TMPDIR/code`.

6. **All user messages**
   - One message (the task), after an automatic git status and attribution context. Verbatim in its essentials:

     "You are the reader for paper `su-2026` in the reproduction registry; its data are in DANDI:001893 and DANDI:001950. The paper's data are in 2 datasets (`001893`, `001950`): give each claim `datasets:`, the folder names of the ones it rests on (docs/protocol.md, "Reader"). The repository is checked out in the current directory. Read docs/protocol.md, the "Reader" section, first: it is the whole method for this run. Look at claims/fouke-2025.yaml for the file format.

     Paper: doi:10.1038/s41586-026-11026-0, "su-2026". Its full text is under `paper/`: a `.txt` file per paper (main text, Methods and supplement, with a header saying where it came from), and the PDF where there is one. Read the text; open a PDF page only to read a figure or a table that the text garbles. If the full text, the Methods, or a supplement the results rest on is missing, stop and say what is missing: write no claims. Never write claims from the abstract. You may read the code the paper links to. Do not look at the dataset's data or its files; its title and description on the archive are enough to know which experiments it is meant to hold.

     Claims were read for this paper before, one file per dataset: `claims/su-2026/001893.yaml`, `claims/su-2026/001950.yaml`. Write one claims file for the paper, `claims/su-2026.yaml`, across all its datasets, from the full text; reuse those files' ids where a finding is the same, so the outcomes can be compared.

     Write the claims file as steps 1 to 4 of the Reader section say. Every part of every criterion's method comes from the paper or its code, cited; a detail none of them fixes is named as open, with the readings the paper allows. Check every quote with `python tools/claims_check.py claims/su-2026.yaml paper/<text>.txt` and fix the quote, never the checker. Do not commit or push: the workflow commits your changes. Only `claims/su-2026.yaml` is kept.

     Provenance for the opening comment: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-28, protocol as stated in docs/protocol.md.

     Write prose plainly: no em dashes, never the word "rather". YAML plain scalars must not contain ": " (colon space).

     Your final message is a report: the text read (version, supplement), the number of claims and how many have quotes, statistics and criteria; the details the paper leaves open and the readings named for each; anything missing from the paper that a claim needed. Be concise.

     Run every command in the foreground and wait for it to finish."
   - Constraints from the user to keep: "Do not look at the dataset's data or its files"; "Do not commit or push: the workflow commits your changes"; "fix the quote, never the checker"; "Run every command in the foreground and wait for it to finish."

7. **Pending Tasks**
   - Read the remaining code listed in section 3 that bears on criteria.
   - Write `claims/su-2026.yaml`, with an opening comment covering the text read, code read with commits, the data the paper used per dataset, open details and paper inconsistencies.
   - Run the quote checker and fix quotes until it passes; confirm any value it flags by reading.
   - Give the final report.

8. **Current Work**

   I had just finished reading the paper, the protocol, both old claims files, the regression and photometry scripts, and four notebooks (`F_ephys_behavior_action&outcome`, `F_behavior_w_FP`, `F_hit_miss`, `F_basic_ephys`, plus `F_spont_choice_lick_neuron`). No claims have been written.

9. **Optional Next Step**

   Read the remaining code in parallel calls (sources and short printed outputs only), then write `claims/su-2026.yaml` and check it. This follows directly from the request: "Write one claims file for the paper, `claims/su-2026.yaml`, across all its datasets, from the full text; reuse those files' ids where a finding is the same, so the outcomes can be compared."

If you need specific details from before compaction (like exact code snippets, error messages, or content you generated), read the full transcript at: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6643535e-346b-4079-957c-c1302fb2c6bf.jsonl
Continue the conversation from where it left off without asking the user any further questions. Resume directly — do not acknowledge the summary, do not recap what was happening, do not preface with "I'll continue" or similar. Pick up the last task as if the break never happened.

The messages after this summary are the most recent messages from before compaction, kept verbatim. The summary was written without seeing them, so something it says has not happened yet may already have happened in them.

**Agent calls Bash**

```bash
D=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6643535e-346b-4079-957c-c1302fb2c6bf/tool-results; tail -c +2000 $D/bb1gnys68.txt | head -c 29000
```

```
t-go-cue isosbestic versus GCaMP change across experiments (scatter)
- **FigureE14h_right**: Population trial activity for lick-response effects (filled PSTH)
##### 3
# Resolve code/beh_ephys_analysis (the folder containing `utils`) relative to this
# file's location, so imports work no matter where the repo is checked out.
import os
import pathlib
import sys

import numpy as np
import pandas as pd

# Resolve code/beh_ephys_analysis (the folder containing `utils`) relative to this
# file's location, so imports work no matter where the repo is checked out.
try:
    _here = pathlib.Path(__file__).resolve().parent          # script mode
except NameError:
    try:
        _here = pathlib.Path(__vsc_ipynb_file__).resolve().parent  # VS Code notebook
    except NameError:
[... 686 more lines not kept]
```

**Agent calls Bash**

```bash
D=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6643535e-346b-4079-957c-c1302fb2c6bf/tool-results; grep -nE "OUT:|spatial_dependence|k_neighbors|permut|ttest|ks_|pearson|spearman|lda|LDA|CCA|cca|p_value|query|p=|bins? ?=|xcorr|zscore|#####|@@@" $D/bp5moeiz6.txt | cut -c1-260 | head -230
```

```
2:@@@@@@@@@@ F_waveform_space
3:##### 0
26:##### 2
57:from scipy.stats import rankdata, zscore
65:from utils.combine_tools import apply_qc, spatial_dependence_summary
72:from scipy.stats import pearsonr
73:from sklearn.cross_decomposition import CCA
77:##### 3
84:##### 5
90:##### 6
93:--> OUT: Applying bounds for isi_violations: [0.0, 0.5]
107:##### 7
111:##### 8
119:--> OUT: Animals count: 18
124:##### 9
144:p_max_bins = np.linspace(0, 1, 30)
145:y_bins = np.linspace(combined_tagged_units_plot[combined_tagged_units['selected_qc_only']][y_col].min(), combined_tagged_units[combined_tagged_units['selected_qc_only']][y_col].max(), 30)
150:    ax.hist(subset[x_col], bins=p_max_bins, color=color, alpha=0.5, edgecolor='none', density='True')
154:    ax.hist(subset[y_col], bins=y_bins, color=color, alpha=0.5, edgecolor='none', density='True',  orientation='horizontal')
159:##### 11
[... 210 more lines not kept]
```

**Agent calls Bash**

```bash
D=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6643535e-346b-4079-957c-c1302fb2c6bf/tool-results; grep -nE "OUT:|permut|ttest|pearson|spearman|wilcox|binom|p_value|p=|zscore|tau|lag|#####|@@@" $D/bohffbxlt.txt | cut -c1-240 | head -200; cd $TMPDIR/code/aind-beh-ephys-analysis/code/beh_ephys_analysis; grep -nE "bl_len|post_cue_len" session_combine/figure_preparation/basic_ephys_generation.py | head; tail -90 session_combine/figure_preparation/photometry_generation.py; sed -n 420,470p session_combine/figure_preparation/beh_combined_outcome_generation.py
```

```
2:@@@@@@@@@@ F_pupil_beh_ephys
3:##### 0
15:- `manuscript_fig_prep_dir/combined_unit_tbl/combined_unit_tbl.pkl` — combined unit table with CCF coordinates and quality flags
22:- **FigureE13d**: Distribution of pupil autocorrelation time constants (histogram of `decay_tau`)
25:- **FigureE13h**: Peak cross-correlation values and lags (histogram of `peak_value`, `peak_lag`)
29:##### 2
79:from scipy.stats import pearsonr
85:from scipy.stats import zscore
88:##### 4
91:##### 5
99:##### 6
161:##### 8
171:##### 9
183:##### 10
198:##### 11
210:--> OUT: Applying conditional bounds for isi_violations
227:--> OUT: Canvas(toolbar=Toolbar(toolitems=[('Home', 'Reset original view', 'home', 'home'), ('Back', 'Back to previous …
228:##### 13
262:##### 14
264:##### 15
[... 268 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/aind-beh-ephys-analysis/code/beh_ephys_analysis; python - <<'E'
import json
nb=json.load(open('session_combine/manuscript_figures/F_spatial-axis-comparison.ipynb'))
for i in range(33,len(nb['cells'])):
    c=nb['cells'][i]; print('####',i); print(''.join(c['source'])[-5200:])
    for o in c.get('outputs',[]):
        t=''.join(o.get('text',[])) or ''.join(o.get('data',{}).get('text/plain',[]))
        print('OUT',t[:800])
E
grep -n "def process_session(" -A75 utils/photometry_combine.py; grep -n "def compare_bootstrap_directions" -A60 utils/axis_comparison.py; grep -n "def plot_glm_session_results" -A70 -r utils/ | cut -c1-200 | head -110
```

```
#### 33
features = feature_map.keys()
ccfs = beh_data[['x_ccf', 'y_ccf', 'z_ccf']].values
bregma_LPS_mm = np.array([-5.7, 5.4, -0.45])  # in mm
ccfs = ccfs - bregma_LPS_mm
ccfs[:, ml] = np.abs(ccfs[:, ml])  # mirror ML to left hemisphere
ccf_centered = ccfs - np.mean(mesh_vertices_mm, axis=0)

fig, axes = plt.subplots(len(features), 3, figsize=(15, 5 * len(features)))
for i, feature in enumerate(features):
    feature_values = beh_data[feature].values
    # project to b_x
    proj_x = np.dot(ccf_centered, res_boot_x["axis_unit"])
    proj_y = np.dot(ccf_centered, res_boot_y["axis_unit"])
    proj_z = np.dot(ccf_centered, res_boot_z["axis_unit"])

    ax = axes[i, 0]
    scplt = ax.scatter(proj_x, feature_values, c=feature_values, cmap=feature_map[feature], edgecolor='w', alpha=1)

    # correlation
[... 210 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/su-2026/001893.yaml
```

```
<persisted-output>
Output too large (43.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6643535e-346b-4079-957c-c1302fb2c6bf/tool-results/bnfq4hlfg.txt

Preview (first 2KB):
# Claims for Su, Kosillo, Jung et al. (2026), "Topographic structure and function of locus
# coeruleus noradrenaline neurons", Nature, doi:10.1038/s41586-026-11026-0, on dandiset 001893.
#
# Provenance. Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub
# Actions"), 2026-11-04, under docs/protocol.md version pilot-13 (Reader). The reader did not
# look at the dataset's data or files; only its title and description on the archive.
#
# Text read. The version of record, as served by Crossref from the publisher's HTML (stored
# 2026-10-21): main text, Methods, figure legends and Extended Data Fig. 1 to 15 legends. The
# Supplementary Tables 1 to 3 (a PDF) are not in the text; the paper cites them only for
# injection coordinates and volumes (Tables 1 and 2) and model priors (Table 3), and no result
# rests on them. The bioRxiv preprint (doi:10.64898/2026.04.10.717727, version 1) was also
# read, only to compare. It differs in places used here. Its Figure S14k legend names "paired
# t-tests" where the version of record (Extended Data Fig. 11k) names two-sided Welch's
# t-tests, and its Figure S15t p-values differ from Extended Data Fig. 12t. The version of
# record is followed.
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/su-2026/001950.yaml | head -c 60000
```

```
<persisted-output>
Output too large (54.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6643535e-346b-4079-957c-c1302fb2c6bf/tool-results/bsiqd0ym4.txt

Preview (first 2KB):
# Claims for "Topographic structure and function of locus coeruleus noradrenaline neurons"
# (Nature, doi:10.1038/s41586-026-11026-0) on dandiset 001950.
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"),
# 2026-11-04, protocol as stated in docs/protocol.md.
#
# Text read: the version of record text under paper/ holds only the abstract and the
# reference list, so the claims are read from the bioRxiv preprint, version 1
# (doi:10.64898/2026.04.10.717727, JATS XML flattened): Results, Methods and the legends of
# the main and supplementary figures (S1 to S18), which the preprint carries inline. The
# preprint's equations and Table 3 (model priors) are lost in the flattened text. Figure,
# section and quote references below are to the preprint; the Nature version may number
# the supplementary figures as Extended Data (the code calls S12 to S17 "E9" to "E14").
# No PDF was available. No supplementary data table is cited by the claims.
#
# Code read (linked from the preprint's Methods and Data and code availability):
# github.com/AllenNeuralDynamics/aind-beh-ephys-analysis at commit 971c1ca (in vivo spiking,
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
cat schemas/claims.schema.json; grep -n "Reader" docs/protocol.md; sed -n 60,340p docs/protocol.md
```

```
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "Claims proposed for one target (a dataset and one of its papers)",
  "description": "Draft. To be revised after the pilot.",
  "type": "object",
  "additionalProperties": false,
  "required": [
    "schema_version",
    "paper",
    "claims"
  ],
  "properties": {
    "schema_version": {
      "const": 2
    },
    "dataset": {
      "description": "Before the cutover to paper-first records, the dataset a per-dataset claims file was read for. A paper's own claims file (claims/<paper>.yaml) leaves it out.",
      "type": "object",
      "additionalProperties": false,
      "required": [
[... 616 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 29500 claims/su-2026/001893.yaml
```

```
# Claims for Su, Kosillo, Jung et al. (2026), "Topographic structure and function of locus
# coeruleus noradrenaline neurons", Nature, doi:10.1038/s41586-026-11026-0, on dandiset 001893.
#
# Provenance. Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub
# Actions"), 2026-11-04, under docs/protocol.md version pilot-13 (Reader). The reader did not
# look at the dataset's data or files; only its title and description on the archive.
#
# Text read. The version of record, as served by Crossref from the publisher's HTML (stored
# 2026-10-21): main text, Methods, figure legends and Extended Data Fig. 1 to 15 legends. The
# Supplementary Tables 1 to 3 (a PDF) are not in the text; the paper cites them only for
# injection coordinates and volumes (Tables 1 and 2) and model priors (Table 3), and no result
# rests on them. The bioRxiv preprint (doi:10.64898/2026.04.10.717727, version 1) was also
# read, only to compare. It differs in places used here. Its Figure S14k legend names "paired
# t-tests" where the version of record (Extended Data Fig. 11k) names two-sided Welch's
# t-tests, and its Figure S15t p-values differ from Extended Data Fig. 12t. The version of
# record is followed.
#
# Code read. (1) github.com/AllenNeuralDynamics/locus_coeruleus_norepinephrine_neurons at
# 43f7083 (the index the paper's Code availability links), which lists one capsule per
# analysis. (2) Capsule 13, github.com/AllenNeuralDynamics/LCNE-patchseq-figures at 79fa20a,
[... 449 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29501 claims/su-2026/001893.yaml
```

```
space, paragraph 3; Fig. 3d
  quote: Cortex-projecting neurons shared gene expression with dorsal LC-NE neurons, spinal
    cord-projecting neurons with ventral neurons, and cerebellum-projecting neurons were in
    between.
  data: elsewhere
  where: NeMO collection col-p9d5w39 (https://assets.nemoarchive.org/col-p9d5w39)
  statistics:
  - test: Kruskal-Wallis
    p: 0.001
    p_relation: "<"
  criterion: Projection targets imputed onto snRNA-seq cells by 10 nearest retro-seq
    neighbours with at least 8 agreeing (Methods, Projection site imputations for snRNA-seq
    data). Reproduced when pseudospace differs between imputed targets (Kruskal-Wallis p <
    0.001) in the order cortex, cerebellum, spinal cord.
- id: projection-and-expression-axes
  statement: The primary spatial axes explaining axonal projections (retrograde tracing) and
    gene expression (MERFISH) both run dorsal-ventral, about 20 degrees apart, and differ
    significantly.
  source: Results, LC-NE neurons have graded gene expression in space, paragraph 4; Fig. 3e
  quote: Primary axes that explain axonal projections (black, from retrograde tracing) and gene
[... 247 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 29500 claims/su-2026/001950.yaml
```

```
# Claims for "Topographic structure and function of locus coeruleus noradrenaline neurons"
# (Nature, doi:10.1038/s41586-026-11026-0) on dandiset 001950.
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"),
# 2026-11-04, protocol as stated in docs/protocol.md.
#
# Text read: the version of record text under paper/ holds only the abstract and the
# reference list, so the claims are read from the bioRxiv preprint, version 1
# (doi:10.64898/2026.04.10.717727, JATS XML flattened): Results, Methods and the legends of
# the main and supplementary figures (S1 to S18), which the preprint carries inline. The
# preprint's equations and Table 3 (model priors) are lost in the flattened text. Figure,
# section and quote references below are to the preprint; the Nature version may number
# the supplementary figures as Extended Data (the code calls S12 to S17 "E9" to "E14").
# No PDF was available. No supplementary data table is cited by the claims.
#
# Code read (linked from the preprint's Methods and Data and code availability):
# github.com/AllenNeuralDynamics/aind-beh-ephys-analysis at commit 971c1ca (in vivo spiking,
# photometry, pupil, licks and spatial analyses; its README says all physiology and behavior
# sessions are on DANDI:001950, one NWB file per session), github.com/AllenNeuralDynamics/
# aind_stan_fit_sim at commit 89371ee (hierarchical Stan Q-learning model with learning rates
# for reward and no reward, forgetting rate, inverse temperature and side bias), and the index
[... 470 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29501 claims/su-2026/001950.yaml
```

```
re activity (negative t, in the code's
    sign) ventrally, with R2 within tolerance; the kNN result is reported.
  depends_on:
  - fig5b-baseline-predicts-ignore
- id: fig5d-ignore-on-anatomy-axes
  statement: Respond-versus-ignore t-statistics vary along the primary spatial axes of axonal
    projections and gene expression (r = 0.23 for each).
  source: Figure 5d legend; Results, Spatial variation of LC-NE activity, paragraph 7
  quote: Respond vs. ignore t -statistics projected onto the primary spatial axes from axonal
    projections and gene expression ( Figure 3e ; left, r = 0.23, p = 6.1 × 10 −3 ; right, r = 0.23,
    p = 5.8 × 10 −3 )
  statistics:
  - about: retrograde-tracing axis
    test: Pearson correlation
    statistic: r = 0.23
    p: 6.1e-3
  - about: MERFISH gene expression axis
    test: Pearson correlation
    statistic: r = 0.23
    p: 5.8e-3
[... 401 more lines not kept]
```

**Agent calls Bash**

```bash
wc -c paper/10.1038-s41586-026-11026-0.txt; head -c 29500 paper/10.1038-s41586-026-11026-0.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +29501 paper/10.1038-s41586-026-11026-0.txt | head -c 29500
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +59001 paper/10.1038-s41586-026-11026-0.txt | head -c 29500
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +88501 paper/10.1038-s41586-026-11026-0.txt | head -c 29500
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +118001 paper/10.1038-s41586-026-11026-0.txt | head -c 29500
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +147501 paper/10.1038-s41586-026-11026-0.txt | head -c 29500
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +177001 paper/10.1038-s41586-026-11026-0.txt | head -c 29500
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +206501 paper/10.1038-s41586-026-11026-0.txt | head -c 29500
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
D=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6643535e-346b-4079-957c-c1302fb2c6bf/tool-results; cd $TMPDIR/code/aind-beh-ephys-analysis/code/beh_ephys_analysis; python - <<'E'
import json
nb=json.load(open('session_combine/manuscript_figures/F_cross_correlation.ipynb'))
for i in list(range(4,18))+list(range(27,len(nb['cells']))):
    c=nb['cells'][i]; s=''.join(c['source'])
    if s.strip(): print('####',i,'\n',s[:2300])
E
```

```
#### 4 
 criteria_name = 'basic_ephys'
target_folder = os.path.join(capsule_dirs["manuscript_fig_dir"], 'F_cross_corr')
if not os.path.exists(target_folder):
    os.makedirs(target_folder)
with open(os.path.join(capsule_dirs["manuscript_fig_prep_dir"], 'combined_unit_tbl', 'combined_unit_tbl.pkl'), 'rb') as f:
    combined_tagged_units = pickle.load(f)

with open(os.path.join(CAPSULE_ROOT + '/code/beh_ephys_analysis/session_combine/metrics', f'{criteria_name}.json'), 'r') as f:
    constraints = json.load(f)

combined_tagged_units_filtered, combined_tagged_units, fig, axes = apply_qc(combined_tagged_units, constraints)
#### 5 
 combined_tagged_units_filtered['unit_id'] = combined_tagged_units_filtered['unit'].apply(lambda x: to_str_intlike(x))
#### 6 
 ## Load Auto-Correlation Data for All Units

Standardize unit IDs, then load pre-computed auto-correlation traces (long and short no-go windows) for every QC-passing unit in parallel. Units with recording durations shorter than 1000 s are dropped from subsequent analyses.
#### 7 
 # loop trough all unit and load auto corr
[... 562 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/aind-beh-ephys-analysis/code/beh_ephys_analysis; grep -nE "^(bl_len|post_cue|bl_len_short|binSize|post_event)|= ?(0\.3|2|0\.5) *$" session_combine/figure_preparation/basic_ephys_generation.py; grep -rn "def plot_glm\|def prepare_glm\|curve_fit\|pseudo\|prsquared\|r2" utils/beh_functions.py | head -30; python - <<'E'
import json
nb=json.load(open('session_combine/manuscript_figures/F_behavior_w_FP.ipynb'))
for i,c in enumerate(nb['cells']):
    s=''.join(c['source'])
    if any(k in s for k in ['R2','R²','exp','Figure4c','Figure5e','session_len']): 
        print('####',i,'\n',s[:3500])
        for o in c.get('outputs',[]):
            t=''.join(o.get('text',[])); print('OUT',t[:500])
nb=json.load(open('session_combine/manuscript_figures/F_waveform_space.ipynb'))
for i in (5,6,8,12,14,18,19):
    c=nb['cells'][i]; print('#### WF',i,'\n',''.join(c['source'])[:1800])
nb=json.load(open('session_combine/manuscript_figures/F_pupil_beh_ephys.ipynb'))
for i in (4,5,6,8,25,26,27,31,33,34,35):
    c=nb['cells'][i]; print('#### PU',i,'\n',''.join(c['source'])[:1500])
E
```

```
262:                go_inds = session_df_go_cue_curr['animal_response'].values != 2
263:                no_go_inds = session_df_go_cue_curr['animal_response'].values == 2
400:post_event = 3
401:binSize = 0.5
402:bl_len = 2
403:bl_len_short = 0.5
404:post_cue_len = 0.3
407:window_length = 2
38:from sklearn.metrics import r2_score
332:            Laser2Power = np.nan
356:            Laser2Power=float(eval(_get_field(obj, field_list=[f'TP_Laser2_power_{Sc}',f'TP_LaserPowerRight_{Sc}'],index=i,default='[np.nan,np.nan]'))[1]) 
421:        'laser_2_power' : Laser2Power,
1515:    # R-squared calculation (pseudo R-squared)
1516:    rsq = glm_result.pseudo_rsquared(kind="cs")
#### 0 
 # F_behavior_w_FP.ipynb

## Purpose
Behavioral analysis restricted to sessions with simultaneous fiber photometry (FP) recordings. Fits choice-history GLMs, visualizes behavioral performance distributions, plots fitted RL model parameters, and examines lick-rate modulation by reward prediction error.

[... 428 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +235800 paper/10.1038-s41586-026-11026-0.txt | head -c 14000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/code/aind-beh-ephys-analysis/code/beh_ephys_analysis; python - <<'E'
import json
nb=json.load(open('session_combine/manuscript_figures/F_behavior_w_FP.ipynb'))
s=''.join(nb['cells'][9]['source']); print(s[3300:12500])
for i in (10,11): print('####',i,''.join(nb['cells'][i]['source'])[:1500], [''.join(o.get('text',[]))[:600] for o in nb['cells'][i].get('outputs',[])])
nb=json.load(open('session_combine/manuscript_figures/F_pupil_beh_ephys.ipynb'))
for i in (27,):
    for o in nb['cells'][i]['outputs']: print(''.join(o.get('data',{}).get('text/plain',[])))
nb=json.load(open('session_combine/manuscript_figures/F_spatial-axis-comparison.ipynb'))
for o in nb['cells'][25]['outputs']: print(''.join(o.get('text',[]))[800:2500])
E
sed -n 560,640p utils/photometry_combine.py; cat session_combine/metrics/waveform_all.json session_combine/metrics/basic_ephys.json; grep -n "stepwise_glm" -A70 utils/ephys_functions.py | sed -n 1,95p
```

```
repared])
    all_choices_prev = np.hstack([x['choices_prev'] for x in prepared])

    # 1) choice ~ reward side + choice history
    X = np.hstack([all_reward_side_hist_mat, all_choice_hist_mat])
    X = sm.add_constant(X, has_constant='add')
    model = sm.Logit(all_choices, X, missing='drop')
    result_rwd_choice = model.fit(**fit_kwargs)

    # 2) choice ~ reward side + no-reward side
    X = np.hstack([all_reward_side_hist_mat, all_noreward_side_hist_mat])
    X = sm.add_constant(X, has_constant='add')
    model = sm.Logit(all_choices, X, missing='drop')
    result_rwd_norwd = model.fit(**fit_kwargs)

    # 3) switch ~ reward side*prev_choice + no-reward side*prev_choice
    all_reward_side_hist_mat_inter = all_reward_side_hist_mat * all_choices_prev[:, np.newaxis]
    all_noreward_side_hist_mat_inter = all_noreward_side_hist_mat * all_choices_prev[:, np.newaxis]
    all_choices_switch = (all_choices != all_choices_prev).astype(float)
    valid_idx = ~np.isnan(all_choices_prev)
[... 528 more lines not kept]
```

**Agent calls Bash**

```bash
cat papers/datasets/su-2026.yaml; head -c 5000 claims/fouke-2025.yaml; sed -n 1,80p tools/claims_check.py; ls $TMPDIR/code; sed -n 1,80p $TMPDIR/code/locus_coeruleus_norepinephrine_neurons/README.md; grep -rn "datasets" tools/claims_check.py tools/entry.py | head -20; git status --short claims
```

```
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.1038/s41586-026-11026-0
datasets:
- archive: dandi
  id: 001893
  relation: primary
- archive: dandi
  id: 001950
  relation: primary
# Claims for Fouke, He, Loring & Naumann (2025) on dandiset 001453.
# Source: the accepted author manuscript in PubMed Central (PMC12218792), full text, read
# from its Results, figure legends and STAR Methods. The version of record is not open access.
#
# When these criteria were written, the author had seen the data check only: the file list,
# subject metadata, frame rates, units, trial structure and stimulus codes of every file, and
# the extent of positions. No claim's analysis had been run. The author had also read the
# outputs printed in the paper's own analysis notebook (Fig1-S1.ipynb, GitLab commit 33a5c29),
# which include per-stimulus median speeds and angular velocities and its statistics.
#
[... 204 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/aind-beh-ephys-analysis/code/beh_ephys_analysis; python - <<'E'
import json
nb=json.load(open('session_combine/manuscript_figures/F_ephys_behavior_action&outcome.ipynb'))
for i in (47,48,49,50,51,56,57,58,59,60,61,62):
    c=nb['cells'][i]; s=''.join(c['source']); print('####',i,c['cell_type'],'\n',s[:3000])
    for o in c.get('outputs',[]):
        t=''.join(o.get('text',[])) or ''.join(o.get('data',{}).get('text/plain',[]))
        if '<Figure' not in t: print('OUT',t[:2200])
E
```

```
#### 47 code 
 feature_map = {
    'T_baseline_svs_hit': switch_colors,
    'T_response_svs_hit': switch_colors,
    'T_outcome_com_mc': reward_colors,
    'T_outcome_l_mc': reward_colors, 
    'T_baseline_hit_all': hit_colors, 
    'T_response_hit_all': hit_colors
    }
#### 48 code 
 # perform spatial dependence analysis for all features
mask = features_combined['selected'].values
spatial_dependence_results = {}
# 20 for default
for feature_name, _ in feature_map.items():
    values = features_combined[feature_name].values
    result = spatial_dependence_summary(
        ccfs[mask, :],
        values[mask],
        k_neighbors=20,
[... 332 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; for r in aind-LC-morphologies LC-NE_retrograde_viral_labelling_analyses LC-NE_BARseq_MAPseq_analyses LCNE_transcriptomics LCNE_transcriptomics_preprocess LC-ephys-tonguemovements LC_H2B_points_to_mesh; do (GIT_TERMINAL_PROMPT=0 timeout 100 git clone -q --depth 1 --filter=blob:limit=3m https://github.com/AllenNeuralDynamics/$r >/dev/null 2>&1; echo "$r $(git -C $r rev-parse --short HEAD 2>&1 | head -1) $(du -sh $r 2>/dev/null | cut -f1)") & done; wait; for r in aind-LC-morphologies LC-NE_retrograde_viral_labelling_analyses LC-NE_BARseq_MAPseq_analyses LCNE_transcriptomics LCNE_transcriptomics_preprocess LC-ephys-tonguemovements LC_H2B_points_to_mesh; do echo "== $r"; git -C $r ls-files 2>/dev/null | grep -Ei '\.(py|ipynb|R|Rmd|md)$' | head -25; done
```

**Agent calls Bash**

```bash
grep -rn "\"datasets\"\|'datasets'" tools/*.py | grep -i claim | head -15; grep -rln "^  datasets:" claims | head; sed -n 80,170p tools/claims_check.py
```

```
LCNE_transcriptomics_preprocess f954cab 412K
aind-LC-morphologies e3105c1 3.6M
LC-ephys-tonguemovements f6dd736 1.4M
LC_H2B_points_to_mesh d549592 420K
LCNE_transcriptomics 8a7168d 20M
LC-NE_BARseq_MAPseq_analyses 1ed502a 117M
LC-NE_retrograde_viral_labelling_analyses 36ce7ca 72M
== aind-LC-morphologies
README.md
code/LC Manuscript Figure 2 Analyses.ipynb
code/LC Manuscript Supplemental Figure A4 Analyses.ipynb
== LC-NE_retrograde_viral_labelling_analyses
README.md
code/build_soma_table_asset.py
code/cached_classifier_results/README.md
code/notebooks/FINAL_1_csv_compile_df_manually_proofed_Ai65.ipynb
code/notebooks/FINAL_2_manually_proofed_Ai65_plot_counts_densities.ipynb
code/notebooks/FINAL_3_manually_proofed_Ai65_3Dplot_somata_positions_byROI.ipynb
code/notebooks/FINAL_4_manually_proofed_Ai65_stats_regression.ipynb
code/notebooks/FINAL_5_manually_proofed_AI65_meshes_plots_H2B-LC.ipynb
[... 88 more lines not kept]
```

```
tools/build_site.py:1262:    return {"papers": paper_rows(data), "datasets": dandisets, "claims": claims, "findings": findings,
tools/build_site.py:1933:                          or k in data.get("claim_files", {}) else None} for k in p["datasets"]],
    texts = [t for p in paper_paths for t in flattenings(p.read_text(encoding="utf-8", errors="replace"))]
    problems = 0
    for err in schema("claims").iter_errors(_plain(doc)):
        print("SCHEMA", "/".join(str(x) for x in err.path) or "(top level)", err.message)
        problems += 1
    quotes = values = 0
    for c in doc.get("claims", []):
        if c.get("quote"):
            quotes += 1
            if not quote_found(c["quote"], texts):
                print("QUOTE NOT FOUND", c["id"])
                problems += 1
        for s in c.get("statistics", []):
            for v in [s.get("p")] + ([s["ci"]["low"], s["ci"]["high"]] if "ci" in s else []):
                if v is None:
                    continue
                values += 1
                if not any(f in t for f in printed_forms(v) for t in texts):
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; python - <<'E'
import json,re
def dump(p,pat,n=1500,o=700,mx=40):
    nb=json.load(open(p)); print('\n@@@@',p,len(nb['cells'])); k=0
    for i,c in enumerate(nb['cells']):
        s=''.join(c['source'])
        out=' '.join((''.join(x.get('text',[])) or ''.join(x.get('data',{}).get('text/plain',[]))) for x in c.get('outputs',[]))
        if re.search(pat,s,re.I) and k<mx:
            k+=1; print('###',i,s[:n]); 
            if out.strip() and '<Figure' not in out[:30]: print('OUT>',out[:o])
dump('aind-LC-morphologies/code/LC Manuscript Figure 2 Analyses.ipynb',r'ancova|OLS|linregress|branch|spearman|corr\(|primary|cnu',1800)
E
```

```
@@@@ aind-LC-morphologies/code/LC Manuscript Figure 2 Analyses.ipynb 24
### 8 # Projection regions to look at
sorted_rois = ["OLF","Isocortex","HPF","CTXsp","CNU","TH","HY","MB","CB","P","MY","Other"]
### 10 # Get basic features, e.g. branching and length
axon_branch_dict = {}
dend_branch_dict = {}
dend_length_dict = {}
for name in dataDF["Graph"]:
    graph = graphs[name]
    # Get axonal branches
    axon_branch_nodes = [node for node in graph.nodes() if graph.out_degree(node) > 1 and graph.nodes[node]["structure_id"] == 2]
    axon_branch_dict[name] = len(axon_branch_nodes)
    # Get dendritic branches
    dend_branch_nodes = [node for node in graph.nodes() if graph.out_degree(node) > 1 and graph.nodes[node]["structure_id"] == 3] # get dendritic branches
    dend_branch_dict[name] = len(dend_branch_nodes)
    # Get dendritic lengths
    dend_graph = graph.subgraph([node for node in graph.nodes() if (graph.nodes[node]["structure_id"] == 3) or (graph.nodes[node]["structure_id"] == 1)])
    dend_length_dict[name] = sum(dend_graph[u][v]["weight"] for u, v in dend_graph.edges) # total length

# Combine length and branching into one dataframe
[... 46 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; python - <<'E'
import json,re
def dump(p,pat,n=1500,o=700,mx=40):
    nb=json.load(open(p)); print('\n@@@@',p,len(nb['cells'])); k=0
    for i,c in enumerate(nb['cells']):
        s=''.join(c['source'])
        out=' '.join((''.join(x.get('text',[])) or ''.join(x.get('data',{}).get('text/plain',[]))) for x in c.get('outputs',[]))
        if re.search(pat,s,re.I) and k<mx:
            k+=1; print('###',i,s[:n]); 
            if out.strip() and '<Figure' not in out[:30]: print('OUT>',out[:o])
dump('LC-NE_retrograde_viral_labelling_analyses/code/notebooks/FINAL_4_manually_proofed_Ai65_stats_regression.ipynb',r'test|regress|mixedlm|anova|kruskal',1100,600,14)
dump('LCNE_transcriptomics/code/notebooks/retroseq/plot_all_retroseq_figs.ipynb',r'kruskal|mannwhit',1500,600)
dump('LCNE_transcriptomics/code/notebooks/merfish/plot_all_merfish_figs.ipynb',r'spearman|pearson|corr|pseudo',1200,500,10)
dump('LC-ephys-tonguemovements/code/tongue_kinematics_ephys_figures.ipynb',r'reaction|tval|OLS|spearman',1500,500,14)
E
grep -rlniE "kruskal" LCNE_transcriptomics/code | head; grep -rnE "FP_.*outcome|T_outcome.*FP|theta_start|glm_coeff_theta|binary_shift_X_vs_Y" aind-beh-ephys-analysis/code/beh_ephys_analysis --include=*.ipynb --include=*.py | cut -c1-260 | head -20; grep -rn "0\.768\|76\.8" aind-beh-ephys-analysis/code/beh_ephys_analysis --include=*.ipynb | cut -c1-200 | head -3
```

```
<persisted-output>
Output too large (36.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6643535e-346b-4079-957c-c1302fb2c6bf/tool-results/bdglxwh7d.txt

Preview (first 2KB):
@@@@ LC-NE_retrograde_viral_labelling_analyses/code/notebooks/FINAL_4_manually_proofed_Ai65_stats_regression.ipynb 20
### 0 import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path
import pandas as pd
import seaborn as sns
from ccf_utils import CCF

from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler
from sklearn.discriminant_analysis import LinearDiscriminantAnalysis
from sklearn.gaussian_process import GaussianProcessClassifier
from sklearn.gaussian_process.kernels import RBF, ConstantKernel as C
import plotly.graph_objects as go

from scipy import stats
[... 38 more lines not kept]
```

**Agent calls Bash**

```bash
D=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6643535e-346b-4079-957c-c1302fb2c6bf/tool-results; tail -c +5500 $D/bdglxwh7d.txt | head -c 29000
```

```
on of cross-validation scores
lr_mean = np.mean(lr_scores)
lr_std = np.std(lr_scores)
lr_pipeline_mean = np.mean(lr_pipeline_scores)
lr_pipeline_std = np.std(lr_pipeline_scores
OUT> Logistic Regression cross-validation accuracy: 0.3224 ± 0.0036
Logistic Regression with scaling cross-validation accuracy: 0.3228 ± 0.0036
Random Forest cross-validation accuracy: 0.4321 ± 0.0117
Logistic Regression mean posterior probabilities:
CB: 0.1784
CTX: 0.1500
MOB: 0.1467
PAG: 0.1653
SP: 0.2183
iontoTH: 0.1412

Logistic Regression with scaling mean posterior probabilities:
CB: 0.1783
CTX: 0.1500
MOB: 0.1468
[... 792 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; python - <<'E'
import json,re
p='aind-LC-morphologies/code/LC Manuscript Supplemental Figure A4 Analyses.ipynb'
nb=json.load(open(p))
for i,c in enumerate(nb['cells']):
    s=''.join(c['source'])
    if re.search(r'ancova|OLS|linregress|slope|mouselight|anova',s,re.I):
        print('###',i,s[:1700]); print('OUT>',' '.join((''.join(x.get('text',[])) or '') for x in c.get('outputs',[]))[:500])
E
cd aind-beh-ephys-analysis/code/beh_ephys_analysis; python - <<'E'
import json
nb=json.load(open('session_combine/manuscript_figures/F_ephys_behavior_action&outcome.ipynb'))
for i in (55,):
    print(''.join(nb['cells'][i]['source'])[:7000])
for i in range(63,69):
    print('###',i,''.join(nb['cells'][i]['source'])[:1500])
nb=json.load(open('session_combine/manuscript_figures/F_spont_choice_lick_neuron.ipynb')); print(len(nb['cells']))
E
```

```
### 1 %matplotlib inline

import os
import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt
import networkx as nx
from pathlib import Path
from collections import defaultdict
import ccf_streamlines.projection as ccfproj
import matplotlib.cm as cm
import matplotlib.colors as mcolors
from itertools import combinations

import lc_reconstruction_analysis.utils as utils
import lc_reconstruction_analysis.clustering as clustering
OUT> 
### 15 ### Get MouseLight neurons
OUT> 
[... 332 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/aind-beh-ephys-analysis/code/beh_ephys_analysis; python - <<'E'
import json
nb=json.load(open('session_combine/manuscript_figures/F_lick_train_analysis.ipynb'))
for i in (4,6,7,10,15,16,17,18,19): print('###',i,''.join(nb['cells'][i]['source'])[:2600])
nb=json.load(open('session_combine/manuscript_figures/F_behavior_w_FP.ipynb'))
for i,c in enumerate(nb['cells']):
    s=''.join(c['source'])
    if 'Figure6c' in s: print('### 6c',i,s[:3800])
E
grep -rln "rl_ratio_in" --include=*.py . | head; grep -rn "rl_ratio_in\b\|rl_ratio_out\b\|rl_ratio_rwd\|ratio_diff" --include=*.py . | cut -c1-220 | head -20
grep -n "^def bootstrap_spatial_axis_LDA" -A12 utils/axis_comparison.py; sed -n 180,240p utils/photometry_combine.py
```

```
### 4 %matplotlib inline
### 6 target_folder = str(capsule_directories()['manuscript_fig_dir']) + '/F_spontlicks'
video = True
if not os.path.exists(target_folder):
    os.makedirs(target_folder)
### 7 dfs = [pd.read_csv(CAPSULE_ROOT + '/code/data_management/session_assets.csv'),
        pd.read_csv(CAPSULE_ROOT + '/code/data_management/hopkins_session_assets.csv'),
        pd.read_csv(CAPSULE_ROOT + '/code/data_management/hopkins_FP_session_assets.csv')]
df = pd.concat(dfs)
session_list = df['session_id'].values.tolist()
ani_list = [str(session).split('_')[1] for session in session_list if str(session).startswith('behavior')]
session_list = [session for session in session_list if str(session).startswith('behavior')]
ani_session_df = pd.DataFrame({'animal': ani_list, 'session_id': session_list})
### 10 def compute_switch_stay_lat(session):
    session_tbl = get_session_tbl(session)
    if session_tbl is None:
        return [], [], np.nan, np.nan
    session_tbl_choices = session_tbl[session_tbl['animal_response'] != 2].copy()
    latencies = (
        session_tbl_choices['reward_outcome_time'].values
[... 238 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; grep -nE "corr|primary|top|DV|dors" LC-NE_BARseq_MAPseq_analyses/code/6_MAPseq_ExA-SPIM_brain3-4_combined.R | cut -c1-160 | head -30; python - <<'E'
import json,re
nb=json.load(open('aind-LC-morphologies/code/LC Manuscript Supplemental Figure A4 Analyses.ipynb'))
for i,c in enumerate(nb['cells']):
    s=''.join(c['source'])
    if i>=23: print('###',i,s[:900]); print('OUT>',' '.join((''.join(x.get('text',[])) or '') for x in c.get('outputs',[]))[:400])
nb=json.load(open('aind-LC-morphologies/code/LC Manuscript Figure 2 Analyses.ipynb'))
for i in range(17,24): print('###F2',i,''.join(nb['cells'][i]['source'])[:1200])
E
cat aind-LC-morphologies/README.md | head -40; grep -n "figure\|Fig" LC_H2B_points_to_mesh/README.md | head -20
```

```
88:top_proj_indices <- apply(normalized_mat, 1, function(x) {
93:top_proj_indices <- as.integer(top_proj_indices)
94:top_proj <- colnames(normalized_mat)[top_proj_indices]
98:top_proj_factor <- factor(top_proj, levels = region_order)
100:# Sort neurons by their top projection region
101:sorted_indices <- order(top_proj_factor)
130:corr_matrix <- cor(normalized_mat_sorted, method = "spearman", use = "pairwise.complete.obs")
131:head(corr_matrix)
167:  corr_matrix,
179:grid.text("Rank correlation", x = 0.992, y = 0.83, rot = 90, gp = gpar(fontsize = 11))
182:pdf("rank_corr_ipsi-contra.pdf", width = 8, height = 8)
185:grid.text("Rank correlation", x = 0.992, y = 0.83, rot = 90, gp = gpar(fontsize = 11))
188:# Save the correlation matrix used for the co-innervation heatmap
190:  data.frame(region = rownames(corr_matrix), corr_matrix, check.names = FALSE),
191:  "MAPseq_rank_corr_ipsi-contra_data.csv", row.names = FALSE
194:# Create a data frame with cell information and their top projections
195:cell_top_projections <- data.frame(
197:  top_projection = top_proj,
198:  top_projection_strength = apply(normalized_mat, 1, max),
202:head(cell_top_projections)
[... 330 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/aind-beh-ephys-analysis/code/beh_ephys_analysis; sed -n 66,268p session_combine/figure_preparation/licks_prep.py; python - <<'E'
import json
nb=json.load(open('session_combine/manuscript_figures/F_ephys_behavior_action&outcome.ipynb'))
for i in (69,70,71,76,77,78,79,80,81): print('###',i,''.join(nb['cells'][i]['source'])[:2200])
E
```

```
session_list = df['session_id'].values.tolist()
    ani_list = [str(session).split('_')[1] for session in session_list if str(session).startswith('behavior')]
    session_list = [session for session in session_list if str(session).startswith('behavior')]
    ani_session_df = pd.DataFrame({'animal': ani_list, 'session_id': session_list})

    video_sessions = 0
    beh_sessions = 0

    aligned_licks = []
    in_out_mask = []
    lick_len = []
    rewarded_licks = []
    session_tbl_combined = []
    rl_ratio_out = []
    rl_ratio_in = []
    rl_ratio_outvsin = []
    rl_ratio_choice = []
    rl_ratio_in_reward_choices = []
    session_used = []
    sessions = ani_session_df[ani_session_df['animal'] == animal_id]['session_id'].values.tolist()
[... 322 more lines not kept]
```

**Message**

This session is being continued from a previous conversation that ran out of context. The summary below covers the earlier portion of the conversation.


Summary:
1. **Primary Request and Intent**

   I am the **reader** for paper `su-2026` (doi:10.1038/s41586-026-11026-0) in the reproduction registry checked out at ` (branch `attempt/su-2026`). The job is to write **one claims file for the paper, `claims/su-2026.yaml`**, across its two datasets (`001893`, `001950`), following steps 1 to 4 of the "Reader" section of `docs/protocol.md`. Requirements:
   - Write from the full text, never from the abstract. Stop only if the full text, the Methods or a needed supplement is missing. The stored text is the complete version of record, so writing proceeds.
   - Give each claim `datasets:`, the folder names of the datasets it rests on.
   - Reuse ids from `claims/su-2026/001893.yaml` and `claims/su-2026/001950.yaml` where the finding is the same.
   - Every part of a criterion's method comes from the paper or its code, cited. A detail none of them fixes is named as open, with the readings the paper allows.
   - Check quotes with `python tools/claims_check.py claims/su-2026.yaml paper/10.1038-s41586-026-11026-0.txt`. Fix the quote, never the checker.
   - The opening comment carries the provenance (agent, model "claude-opus-5-6", Claude Code, runner "GitHub Actions", 2026-12-28, protocol as stated in docs/protocol.md, version `pilot-14`).
   - Plain prose: no em dashes, never the word "rather". YAML plain scalars must not contain ": ".
   - Final message is a concise report: text read (version, supplement); number of claims and how many have quotes, statistics and criteria; details left open and the readings named for each; anything missing from the paper that a claim needed.

2. **Key Technical Concepts**
   - Claims schema (`schemas/claims.schema.json`, `schema_version: 2`). Top level is `schema_version`, `paper: doi:10.1038/s41586-026-11026-0`, `claims`, optional `checks`. **Leave out `dataset`** in a paper-level file.
     - Claim keys: `id`, `statement`, `source` (required); `kind` (finding/link), `quote` XOR `inferred`, `expected` (object or list; each quantity, value, tolerance, unit), `statistics` (each needs `p` or `ci`; also about, test, statistic, p_relation "=", "<", ">", corrected, n), `criterion`, `depends_on`, `data` (dataset/with_labels/with_inputs/elsewhere), `where` (required for elsewhere), `datasets` (list of strings such as `"001893"`). No other keys.
     - ids match `^[a-z0-9]+(-[a-z0-9]+)*$`. No existing claims file uses `datasets:`.
   - Protocol rules:
     - A claim on data in neither dataset is `data: elsewhere` with `where`, and no `datasets`. `patchseq-ne-identity` is elsewhere (NeMO) but its cells are those of 001893, so listing `"001893"` is reasonable.
     - Tolerance is the paper's own spread, otherwise 10%. Reported ranges are widened by 10% of each bound.
     - Statistics are results, not selection thresholds.
     - Absence claims are judged on the paper's test alone; the several-readings rule does not apply.
     - Methods are the main reading and code the variant where they disagree. Where the Methods are silent, follow the code and say so.
     - Link claims are the only claims the **author** writes, so leave out the old `patchseq-transcriptome-link` and `tau-table-link`, drop them from `depends_on`, and say so in the header. They also rest on dataset files that a reader does not see.
     - The reader does not write `checks` (a second reader's job).
   - Checker behaviour: quote fragments split on "...", in order, case-insensitive, whitespace- and dash-normalised, NFKC. It also looks up each p-value and CI bound; p = 0 or odd forms may be flagged and are then confirmed by reading.

3. **Files and Code Sections**

   **Nothing has been created or modified in the repository. `claims/su-2026.yaml` does not exist yet.** `git status --short claims` printed nothing. Not opened, on purpose: `attempts/su-2026-01.yaml`, `questions/su-2026/`.

   **Code clones in `$TMPDIR/code/`** (I made them; not part of the repo). Cite these commits:
   - `locus_coeruleus_norepinephrine_neurons` 43f7083 (index of 16 capsules, all in Code Ocean collection 9cf044ce-93c7-4c7e-bfa1-5d8c37aa42ec)
   - `LCNE-patchseq-figures` 79fa20a; `aind-beh-ephys-analysis` 971c1ca (same as `LC-beh-physiology-analysis`); `aind_stan_fit_sim` 89371ee
   - `aind-LC-morphologies` e3105c1; `LC-NE_retrograde_viral_labelling_analyses` 36ce7ca; `LC-NE_BARseq_MAPseq_analyses` 1ed502a; `LCNE_transcriptomics` 8a7168d; `LCNE_transcriptomics_preprocess` f954cab; `LC-ephys-tonguemovements` f6dd736; `LC_H2B_points_to_mesh` d549592

   Code Ocean capsule numbers for `where`: trailmap_with_point_calls 0999722; LC_H2B_points_to_mesh 8736312; aind-LC-morphologies 5888750; its supplemental (Markov models) 7470432; retrograde analyses 6186140; BARseq/MAPseq 2195789; LCNE_10x_preprocessing_R 3246887; LCNE_transcriptomics 3929254; transcriptomics_preprocessing 8896599; patchseq-figures 7587035. Dense-label imaging has no named capsule. None is pinned by a DOI.

   **Planned claims (about 54)**, ids reused from the old files:

   *001893* (old text can be reused almost as it stands, minus the link claims): `patchseq-sample`, `patchseq-ne-identity` (elsewhere, NeMO), `patchseq-ap-waveform-spinal-vs-cortex`, `patchseq-ap-waveform-spinal-vs-cerebellum`, `patchseq-tau-cortex-vs-spinal`, `patchseq-tau-cortex-vs-cerebellum`.

   *Elsewhere* (old 001893 ids and quotes match this text; update `where` and cite code):
   - `lc-definition` (= lc-definition-counts), `axon-density` (= fig1-dense-axon-distribution), `axon-length-and-branching`, `single-neuron-primary-targets` (= fig2c-primary-targets), `markov-renewal-model`
   - NEW: cortical innervation falls with distance (ED Fig. 2e to h; Results, LC-NE projections, paragraph 4), e.g. `cortical-innervation-by-distance`
   - `mapseq-consistent`, `dorsal-ventral-projection-targets` (= fig2ef), `retrograde-dorsal-cortex-ventral-spinal`, `snrnaseq-single-cluster` (= fig3a), `pseudospace-graded-genes`, `merfish-pseudospace-dorsal-ventral` (= fig3c), `retroseq-projection-gene-space` (= fig3d), `projection-and-expression-axes` (= fig3e)

   *001950* (redo quotes and values from the version of record): `figs12-trials-per-session`, `iti-mean`, `fig4c-choice-history` (= behaviour-history-dependence), `fig5a-engagement-reward-history`, `fig5e-switch-history`, `fig6c-choice-change-rpe` (= rpe-predicts-choice-change), NEW `ed9h-spontaneous-lick-preference`, `fig4g-go-cue-excitation`, `fig4h-tonic-phasic-anticorrelation`, `figs15f-tonic-modulation-vs-engagement`, `fig5b-baseline-predicts-ignore`, `fig5c-ignore-ventral`, `fig5d-ignore-on-anatomy-axes` (with_inputs), `fig5g-switch-dorsal`, `fig5h-switch-on-anatomy-axes` (with_inputs), `fig5k-cortical-input-switch`, `figs17i-baseline-axons-vs-spiking`, `fig6-outcome-responsive-fraction`, `fig6a-outcome-space`, `figs18d-outcome-not-on-anatomy-axes` (with_inputs), `fig6f-outcome-angles-nonuniform`, `fig6f-cortex-projecting-rpe-biased`, `fig6g-rpe-vs-no-reward-populations`, `fig6h-opposing-behavior`, `fig6i-axons-rpe`, `fig6j-cortical-input-more-positive`, `figs14-waveform-space` (= extracellular-waveform-spatial), NEW ED 15c waveform axis against gene and projection axes (with_inputs), `figs15q-spontaneous-vs-task-licks`, `figs15t-crosscorrelogram-outcome-axis`, `figs16-pupil-spiking`. Say in the header which 001893 ids for the same in vivo findings were merged into the finer 001950 ids (go-cue-response, ventral-respond-ignore, dorsal-switch-stay, cortex-input-switch, outcome-responses-spatial, outcome-coefficients-cluster, frontal-axons-rpe and so on).

   No claim planned for: the 0.87 success rate and -0.24 log likelihood of Fig. 6b (they belong to the example session); reaction time, ED 12j (104 neurons, 15 mice; the paper states no finding, and the code's own population tests are null).

   **Sections and paragraphs (from the publisher's HTML, as the old check recorded them)**
   - "LC-NE projections are spatially organized": LC definition 1, dense axons 2, reconstructions 3, cortex 4, MAPseq 5, dorsal-ventral and retrograde 6.
   - "LC-NE neurons have graded gene expression in space": snRNA-seq 1, MERFISH 2, retro-seq 3, axes 4.
   - "LC-NE activity during action-outcome learning": task and trials 2, choice history 3, extracellular waveform 4, Patch-seq 5, go cue 6, respond/ignore 7, switch/stay 8, cortex input 9.
   - "Frontal cortex LC-NE activity correlates with RPE": fraction, model, 6c, 6d 1; outcome space, clustering, 6g, 6h 2; axons 3.
   - Preprint figure S12 to S18 = ED Fig. 9 to 15.

   **Quotes from the version of record (001950 claims; copy exact text from the file)**
   - "Each day, mice performed a few hundred trials (mean, 342, range, 94–800 trials; Extended Data Fig. 9 )"
   - "Inter-trial intervals were 4.83 s on average (range, 1.1–20 s, including a no-lick window"
   - "Logistic regression coefficients for choice as a function of outcome history (259 sessions, 32 mice; error bars are smaller than points). R 2 = 0.60; successful choice prediction, 0.88. Grey, exponential fit (coefficient of 1.50)."
   - "A logistic regression predicting whether mice responded to a go cue with a lick revealed a dependence on reward history (Fig. 5a )."
   - "Mice were likely to repeat choices when they received recent rewards from those lick directions (Fig. 5e )."
   - "Relationship between how choices changed on consecutive trials and RPE (rank correlation, ρ = 0.84, P = 0.0)."
   - ED 9h: "Lick preference (left/right) in spontaneous period vs. normalized reward ratios (left/right) in the task (Pearson’s \(r=0.39\) , \(p=1.54\times {10}^{-10}\) )."
   - "Nearly all LC-NE neurons showed an increase in spike rate in a 300 ms window following the go cue (paired t -tests, 240 out of 241 cells, 19 mice; Fig. 4e–h )."
   - "Change in go cue spike rate relative to baseline, normalized by baseline versus the correlation between go cue and baseline spike rates ( r = −0.38, P = 8.3 × 10 −11 )."
   - ED 12f: "Top, increase of spike rate in trials with lick responses vs. those without against tonic modulation strength from e ( \(r=-0.59\) , \(p=4.63\times {10}^{-21}\) )."
   - "LC-NE neurons had higher spike rates preceding ignored trials relative to those with a lick response ... (46.5% of neurons had P values < 0.05)."
   - Fig. 5c: "Neurons with higher activity preceding ignore versus respond trials (blue) were located more in ventral than dorsal LC (103 cells, 15 mice"
   - Fig. 5d: "Respond versus ignore t -statistics projected onto the primary spatial axes from axonal projections and gene expression"
   - Fig. 5g: "Neurons with higher activity during switch versus stay choices (magenta) were located more in dorsal than ventral LC (114 cells, 15 mice"
   - Fig. 5h: "Switch versus stay t -statistics projected onto the primary spatial axes from axonal projections and gene expression"
   - "LC-NE axonal fluorescence changes in PL and single-neuron spiking projecting to frontal cortex were significantly higher during switch versus stay choices (Fig. 5j,k , Fisher’s exact test, P = 7.8 × 10 −5 )."
   - "Axonal fluorescence vs. single-neuron spiking, Fisher’s exact test with permutation, \(p=4.2\times {10}^{-4}\) . Single neurons projecting to cortex compared to the population of single neurons, Welch test with permutation, \(p=6.7\times {10}^{-2}\) ; Fisher’s exact test with permutation, \(p=8.8\times {10}^{-2}\) ."
   - "Across the population, LC-NE neurons showed varied responses to the reward or its absence (76.8% cells with significant regressions"
   - Fig. 6a: "Neurons excited by reward (cyan) or no reward (pink) were distributed nonuniformly in space ( P = 3.0 × 10 −4 )."
   - Fig. 6f: "Polar histogram of coefficients from regressions in e shows a nonuniform distribution of activity (Rayleigh test, z = 19.53, P = 2.3 × 10 −9 )."; "Purple, neurons projecting to isocortex are RPE-biased (Watson–Wheeler test, W = 0.04, permutation P = 0.01)."
   - "Average responses of neurons of each population showed modulation by RPE or lack of reward (Fig. 6g )."; "Neurons that correlated with RPE or lack of reward had opposing correlations with choice behaviour on subsequent trials (Fig. 6h )."
   - "LC-NE axonal activity in frontal cortex 1.5 s after choice outcome correlated with RPE (Fig. 6i–l )."
   - "Regression t -statistics (Fig. 6j ) and coefficients (Fig. 6k ) were more positive than the population of single neurons (Fisher’s exact test, P = 5.7 × 10 −3 )"
   - "dorsal LC-NE neurons tended to have more symmetric spike waveforms and longer peak-to-trough times than ventral LC-NE neurons"
   - "Peak spike rate around spontaneous vs. in-trial licks ( \(r=0.49\) , \(p < 0.001\) )."
   - "Spatial analysis shows PC1 of cross-correlogram changes along axes of outcome, but not other task responses (kNN cross-validation bootstrapped \(p\) -values: waveform: 0.0025, respond vs. ignore: 0.146, switch vs. stay: 0.291, reward vs. no reward: 0.0005)."
   - "τ had a mean of 3.37 and s.d. of 1.03."
   - Cortex: "Individual cells tended to project to nearby regions, without evidence of individual cells consistently targeting spatially separated, but functionally related regions (Extended Data Fig. 2e–h )."
   - ED 15c: "Bootstrapped values, left to right: \({\chi }_{2}^{2}=7.52\) , \(p=2.32\times {10}^{-2}\) ; \({\chi }_{2}^{2}=2.46\) , \(2.91\times {10}^{-2}\) ; \({\chi }_{2}^{2}=29.9\) , \(p=3.25\times {10}^{-7}\) ."; ED 15d: "From left to right: \(r=0.05\) , \(p=0.61\) ; \(r=0.09\) , \(p=0.32\) ."

   **Values**
   - Axons: 34.20 ± 12.83 cm, longest 70.32, 17.7 branches/cm (R2 0.72, P 3.6e-38), 1,549 neurons at 32.6 (R2 0.45, P 3.6e-201), ANCOVA 3.9e-160, 132 cells, 4 mice.
   - Fig. 5c kNN R2 5.57e-2 P 8.4e-3, linear R2 0.152 P 1.4e-3. Fig. 5g kNN R2 -4.96e-2 P 0.15, linear R2 0.168 P 3.0e-4.
   - Fig. 5d r 0.36 P 2.0e-4 (projection, left), r 0.36 P 2.2e-4 (expression, right). Fig. 5h r 0.37 P 4.4e-5, r 0.35 P 1.3e-4.
   - Fig. 6k W 0.1, permutation P 2.0e-4; 67 sessions, 7 mice.
   - ED 11b post-trough slope kNN 0.59, linear 4.0e-3; 11c slope symmetry both 5.0e-4; 11d PC1 kNN 0.014, linear 2.0e-4.
   - Fig. 5a 345 sessions, 34 mice, mean ± 95% CI; 5b 208 neurons, 15 mice; 5e 259 sessions, 32 mice; 5f 241 neurons, 19 mice.
   - ED 9i Spearman -0.17, p 7.5e-4.
   - Mice in Methods: 42 behaviour (6 female), 28 electrophysiology (5 female), 14 calcium (1 female).

   **Method facts settled this session or before** (paths under `aind-beh-ephys-analysis/code/beh_ephys_analysis/`)
   - *Trials:* `makeSessionDF` keeps trials with a choice (`animal_response != 2`); session length is its rows with `cut_interruptions=True` (longest stretch without manual or extra water). Outcome time = `reward_outcome_time` + reward delay; choice time = `reward_outcome_time`.
   - *Units:* `metrics/beh_all.json` with `beh_only.json` gives 241 units, 19 mice, 106 sessions; 115 with CCF, 15 mice. Behaviour criteria give 259 sessions, 32 mice from 345. ISI ≤0.1 (≤0.2 cortex-projecting), slow drift ≤0.3, trial count 100 to 2000; optotag criteria as in the Methods.
   - *Fig. 4c, 5e* (`F_behavior_w_FP.ipynb` cells 9 to 12): 10 lags, statsmodels Logit, trials of all 259 sessions pooled (Methods say "for each mouse"). 4c uses reward side plus choice history; accuracy is pChoice_glm ≥ 0.5. Exponential fit is A*exp(-lag/tau)+C, weighted by standard errors, separately for the reward and choice curves; 1.50 is presumably tau, but which curve and parameter is not stated (open). The R2 measure is open (McFadden, or squared correlation or other pseudo-R2; an unused helper has kind="cs"). 5e uses no-reward side times previous choice and choice history (lagged one more) times previous choice.
   - *Fig. 5a* (`F_hit_miss.ipynb`, `hit_glm_all_trial`): 345 sessions pooled, 15 lags (Methods say 10), Logit of response on past rewards over all trials, 95% CI.
   - *Fig. 6c:* cell 29 bins RPE per session into 9 equal-width bins, averages over sessions, computes no rank correlation. Methods: post-outcome likelihood from the logistic model, pre-outcome likelihood from the Q-learning model, logit difference, centred per session. Open readings: Spearman over session-averaged bins, over per-session bin values, or over pooled trials.
   - *ED 9h/9i* (`F_lick_train_analysis.ipynb` cells 16 to 19, `licks_prep.py`): one point per session, Pearson of `rl_ratio_in_reward_choices` with `rl_ratio_out`, video licks. Exact definition is in `licks_prep.py` lines 79 to 346, **not yet read**; n is not stated in the paper.
   - *Fig. 4g* (`basic_ephys_generation.py`): paired t-test (`ttest_rel`) of rate 0.01 to 0.3 s after against -2 to -0.01 s before every go cue; counted at p < 0.05. *Fig. 4h:* x = Pearson over trials of the 0.5 s baseline with the 0.3 s response; y = (response - baseline)/baseline; code population 274 units, 21 mice (`basic_ephys_all.json`) against 241 (readings).
   - *Fig. 5b to d* (`response_tstats_generation.py`): OLS; all-trial formula `hit + amp + 1 + svs`; window -2 to -0.01 s; 216 of 241 have a coefficient. Fig. 5b (cell 27) sets rewarded trials to missing.
   - *Fig. 5f to h:* responded-trial formula `amp + svs + ipsi + ipsi:svs + 1`, 0.01 to 0.5 s; `svs` against the immediately previous trial. Fig. 5f plot uses the previous responded trial, 0.001 to 0.3 s.
   - *Spatial tests* (`combine_tools.spatial_dependence_summary`): OLS on x, y, z with one-sided permutation p on R2; distance-weighted kNN, 5 shuffled folds. Methods 5,000 permutations, k = 20 behaviour and 30 waveforms; code 10,000 (behaviour), 2,000 (waveform features), 5,000 (PCs). |ML| used. Code adds FDR over six features but the figure uses uncorrected p. Fig. 6a feature is `T_outcome_com_mc`; which test gives P = 3.0e-4 is not stated (open, linear or kNN).
   - *Axes* (`F_spatial-axis-comparison.ipynb`): Pearson of t with projection on unit axes, coordinates minus bregma and mesh centroid. Printed axes: b_x waveform = [0.345, 0.228, 0.910], b_y MERFISH = [-0.248, 0.499, 0.830], b_z retrograde LDA = [0.024, 0.332, 0.943] (order ML, AP, DV). Pair order in ED 15c is waveform vs gene, waveform vs target, gene vs target; the notebook gives 38.3°, 19.5°, 19.5° and W 7.76 (p 0.033 boot, 0.021 chi2), 3.03 (0.19, 0.22), 30.07 (1e-4, 2.96e-7). ED 15d uses the gene and target axes (final comment in cell 33); which r goes with which is not stated. Bootstraps: 2,000 in code, 5,000 in Methods. LDA excludes thalamus.
   - *Outcome regression* (`beh_combined_outcome_generation.py`): z-scored spike counts in 1.5 s bins centred at outcome time plus auROC lag (Neuropixels early 0.736, late 1.782 s; tetrode early 1.274, late 0.996 s); statsmodels GLM (Gaussian) on Qchosen, outcome, ipsi, outcome:ipsi, amp_abs, all forced; window with larger |t| of outcome kept; interruptions not cut. 76.8% is not computed in the code (open: outcome coefficient p < 0.05, whole-model F-test, or reward/no-reward window either significant).
   - *Fig. 6e/f* (cell 55): theta = arctan2(Qchosen coef, outcome coef) over 241 units; Rayleigh z 19.527, p 2.285e-9; Watson-Wheeler of cortex-projecting (`tier_1`) against the **remaining** units, 5,000 permutations; Fig. 6k compares **all** 241 units with photometry sessions.
   - *Group tests:* cell 57 is tier_1 against the others (Welch and Fisher); cell 61 is photometry sessions against all 241 units for respond/ignore and switch/stay (Fisher on share positive, plus z-test and Welch). **No outcome comparison (P 5.7e-3) is in the code**, so its groups and t-statistic are open: (a) sessions against all units; (b) tier_1 against the others; (c) sessions and tier_1 pooled against the others. Main text says Fisher; z-test and label permutation are variants.
   - *Fig. 6g* (cells 68 to 74): groups by sign of outcome t; 6 RPE bins split at zero (3 negative, 3 positive, equal width); window = auROC lag ± 0.75 s; z-scored across bins. *Fig. 6h* (cells 76 to 82): groups with outcome p < 0.05 by sign, 8 quantile bins of spike rate, target `policy_glm_change_log_odd`. The paper gives no test; legend 6h says "Higher activity of neurons excited by reward correlated with larger change in choice likelihood."
   - *Photometry* (`photometry_generation.py`, `photometry_combine.py`): channel `G_tri-exp_mc`, region PL, z-scored; session kept if mean go-cue change (0.1 to 1 s minus -1 to -0.1 s) > 0.5. Outcome: `1+outcome*ipsi+Qchosen+iso`, aligned to **choice time**, 2 s window, bin with centre ≥0.7 s. Engagement: `1+hit`, 2 s before the go cue, no iso. Switch: `1+svs+outcome`, 0.75 s after the go cue, no iso, previous responded trial. Methods include the isosbestic signal in all. Fig. 6i PSTH: 6 bins, choice time; 6l tuning: 6 equal-width RPE bins, window 0.2 to 2.2 s from choice time. Seven mice with 15, 12, 11, 9, 5, 7, 8 sessions (67).
   - *Waveforms* (`F_waveform_space.ipynb`, `waveform_all.json`): ISI < 0.5, peak < -50, Neuropixels 2.0 only (tetrodes in ED 11g to i), 30 kHz, latency 5 to 20 ms.
   - *ED 12q* (`F_spont_choice_lick_neuron.ipynb`): in-trial 0 to 1.5 s after go cue, 0.2 s bins, 0.05 s steps, peak -1 to 0.5 s around bout start, Pearson.
   - *ED 12t* (`F_cross_correlation.ipynb`): pairs from `basic_ephys.json` units recorded ≥1,000 s, 426 pairs; long-timescale no-trial correlogram; each lag z-scored; mirrored copies appended; PC1. Pair location is the **mean CCF position**, tetrode sessions excluded, projected on the linear-trend axis of each feature; kNN k = 30, 5 folds, 2,000 permutations. This settles what the old file left open. The waveform axis is significant (0.0025), so the old statement "not waveform" is wrong; absence covers only respond/ignore and switch/stay.
   - *ED 13* (`F_pupil_beh_ephys.ipynb` cells 25, 27): fit A exp(-t/tau)+C to the normalised autocorrelogram; the printed 3.367674 ± 1.026791 is over **106 unit entries**, one per unit, not per session (legend says "across all sessions"); both are readings. Baseline pupil and spike rate 1 s before go cue, Pearson.
   - *ED 12f:* bottom panel uses `T_baseline_hit_all`; no r is printed for it. Top y is `response_diff` (baseline-normalised response on respond minus ignore trials).
   - *Patch-seq:* as in the old 001893 criteria (dandiset version 0.260817.1647, X3LP_Rheo_DA_0 and X5LP_Rheo_DA_0, -10 mV crossings, PC1 by SVD, Welch at cell level, tau from a frozen table missing for 14 of 96 cells).
   - *Reconstructions:* linregress of axon branch nodes on axon length (cm); slopes 17.717 and 32.634 match the paper; the ANCOVA is **not** in the code. Primary target = region with most axon length. Region correlation is Spearman (12 regions, no spinal cord). Cortical distance: Spearman between areas against centroid distance.
   - *MAPseq:* Spearman 12x12, top projection by maximum. *Retro-seq:* `scipy.stats.kruskal` on pseudospace by imputed target. *MERFISH:* pseudospace imputed with k = 50; no correlation test in code. *Retrograde:* LDA only, no two-group test.
   - *LC definition:* k-NN density, core mesh plus percentile meshes.

   **Paper inconsistencies to note:** Fig. 3e prints P = 1e-4 (bootstrapped) and ED 15c p = 3.25e-7 for the same chi2 29.9 (bootstrap and chi2 p in the code). ED 15c prints 2.91e-2 for chi2(2) = 2.46, which a chi2 gives as about 0.29, so a likely misprint. Fig. 5b legend says 208 neurons where the code has 216 coefficients. ED 13c prints tau 3.67 for one example. The Methods' ITI definition ("between consecutive cue onsets") cannot give a 1.1 s minimum with a 3 s trial.

4. **Errors and fixes**
   - Long outputs were truncated on screen; read in ~29 kB slices with `head -c`/`tail -c`.
   - An earlier system message asked: make slow commands finish sooner, still run every check, run independent parts together, keep scripts to about a minute, do not overload the machine or harm the project, look at anything I did not create before deleting it and ask if it holds something unmentioned, and still ask for authorization when I normally would. The seven small repos were cloned shallowly and in parallel for that reason.
   - Tool use reminders about task lists were not relevant and not acted on.

5. **Problem Solving**
   - Completeness: version of record with Methods and all ED legends; Supplementary Tables 1 to 3 (injection coordinates and volumes, model priors) are not in the text and no result rests on them. Source Data files are listed but not read.
   - Checks run: the claims checker has **not** been run on any claims file, as none exists. `git status --short claims` showed no changes.
   - Files changed that I did not create: none. Only the clones in `$TMPDIR/code` were created.

6. **All user messages**
   - One message (the task), in its essentials verbatim:

     "You are the reader for paper `su-2026` in the reproduction registry; its data are in DANDI:001893 and DANDI:001950. The paper's data are in 2 datasets (`001893`, `001950`): give each claim `datasets:`, the folder names of the ones it rests on (docs/protocol.md, "Reader"). The repository is checked out in the current directory. Read docs/protocol.md, the "Reader" section, first: it is the whole method for this run. Look at claims/fouke-2025.yaml for the file format.

     Paper: doi:10.1038/s41586-026-11026-0, "su-2026". Its full text is under `paper/`: a `.txt` file per paper (main text, Methods and supplement, with a header saying where it came from), and the PDF where there is one. Read the text; open a PDF page only to read a figure or a table that the text garbles. If the full text, the Methods, or a supplement the results rest on is missing, stop and say what is missing: write no claims. Never write claims from the abstract. You may read the code the paper links to. Do not look at the dataset's data or its files; its title and description on the archive are enough to know which experiments it is meant to hold.

     Claims were read for this paper before, one file per dataset: `claims/su-2026/001893.yaml`, `claims/su-2026/001950.yaml`. Write one claims file for the paper, `claims/su-2026.yaml`, across all its datasets, from the full text; reuse those files' ids where a finding is the same, so the outcomes can be compared.

     Write the claims file as steps 1 to 4 of the Reader section say. Every part of every criterion's method comes from the paper or its code, cited; a detail none of them fixes is named as open, with the readings the paper allows. Check every quote with `python tools/claims_check.py claims/su-2026.yaml paper/<text>.txt` and fix the quote, never the checker. Do not commit or push: the workflow commits your changes. Only `claims/su-2026.yaml` is kept.

     Provenance for the opening comment: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-28, protocol as stated in docs/protocol.md.

     Write prose plainly: no em dashes, never the word "rather". YAML plain scalars must not contain ": " (colon space).

     Your final message is a report: the text read (version, supplement), the number of claims and how many have quotes, statistics and criteria; the details the paper leaves open and the readings named for each; anything missing from the paper that a claim needed. Be concise.

     Run every command in the foreground and wait for it to finish."
   - Constraints to keep verbatim: "Do not look at the dataset's data or its files"; "Do not commit or push: the workflow commits your changes"; "fix the quote, never the checker"; "Run every command in the foreground and wait for it to finish."

7. **Pending Tasks**
   - Optionally read `session_combine/figure_preparation/licks_prep.py` lines 79 to 346 for the ED 9h ratio definitions.
   - Write `claims/su-2026.yaml` with an opening comment: provenance, text read, code read with commits, data the paper used per dataset (reuse the old headers), merged ids, link claims left for the author, open details, paper inconsistencies.
   - Run the checker; fix quotes until it passes; confirm any flagged value by reading. Also grep for em dashes and the word "rather", and check that every `depends_on` id exists.
   - Count claims, quotes, statistics and criteria, and give the final report.

8. **Current Work**

   I had finished all planned reading (paper, protocol, schema, both old files, all physiology code, and the anatomy and expression repositories) and had fixed the claim list above. The last commands read the lick-preference, Fig. 6c, photometry-session, barcoding and cortical-distance code. No claims have been written.

9. **Optional Next Step**

   Write `claims/su-2026.yaml` (the old files supply the wording to adapt: `claims/su-2026/001893.yaml`, about 44 kB, and `claims/su-2026/001950.yaml`, about 54 kB), then run the checker. My last note to the user was: "What's left is a few unsettled test details, such as the Fig. 6a test and the Fisher groups, and the smaller anatomy and expression repositories. After that I'll write the file." The request is: "Write one claims file for the paper, `claims/su-2026.yaml`, across all its datasets, from the full text; reuse those files' ids where a finding is the same, so the outcomes can be compared."

If you need specific details from before compaction, read the full transcript at: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6643535e-346b-4079-957c-c1302fb2c6bf.jsonl

If you need specific details from before compaction (like exact code snippets, error messages, or content you generated), read the full transcript at: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6643535e-346b-4079-957c-c1302fb2c6bf.jsonl
Continue the conversation from where it left off without asking the user any further questions. Resume directly — do not acknowledge the summary, do not recap what was happening, do not preface with "I'll continue" or similar. Pick up the last task as if the break never happened.

The messages after this summary are the most recent messages from before compaction, kept verbatim. The summary was written without seeing them, so something it says has not happened yet may already have happened in them.

**Agent**

I have the last definitions I needed. Next I'm rereading the two old claims files so I can adapt their wording.

**Agent calls Read**

```json
{
 "file_path": "claims/su-2026/001893.yaml"
}
```

```
1	# Claims for Su, Kosillo, Jung et al. (2026), "Topographic structure and function of locus
2	# coeruleus noradrenaline neurons", Nature, doi:10.1038/s41586-026-11026-0, on dandiset 001893.
3	#
4	# Provenance. Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub
5	# Actions"), 2026-11-04, under docs/protocol.md version pilot-13 (Reader). The reader did not
6	# look at the dataset's data or files; only its title and description on the archive.
7	#
8	# Text read. The version of record, as served by Crossref from the publisher's HTML (stored
9	# 2026-10-21): main text, Methods, figure legends and Extended Data Fig. 1 to 15 legends. The
10	# Supplementary Tables 1 to 3 (a PDF) are not in the text; the paper cites them only for
11	# injection coordinates and volumes (Tables 1 and 2) and model priors (Table 3), and no result
12	# rests on them. The bioRxiv preprint (doi:10.64898/2026.04.10.717727, version 1) was also
13	# read, only to compare. It differs in places used here. Its Figure S14k legend names "paired
14	# t-tests" where the version of record (Extended Data Fig. 11k) names two-sided Welch's
15	# t-tests, and its Figure S15t p-values differ from Extended Data Fig. 12t. The version of
16	# record is followed.
17	#
18	# Code read. (1) github.com/AllenNeuralDynamics/locus_coeruleus_norepinephrine_neurons at
19	# 43f7083 (the index the paper's Code availability links), which lists one capsule per
20	# analysis. (2) Capsule 13, github.com/AllenNeuralDynamics/LCNE-patchseq-figures at 79fa20a,
[... 716 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/su-2026/001950.yaml"
}
```

```
1	# Claims for "Topographic structure and function of locus coeruleus noradrenaline neurons"
2	# (Nature, doi:10.1038/s41586-026-11026-0) on dandiset 001950.
3	# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"),
4	# 2026-11-04, protocol as stated in docs/protocol.md.
5	#
6	# Text read: the version of record text under paper/ holds only the abstract and the
7	# reference list, so the claims are read from the bioRxiv preprint, version 1
8	# (doi:10.64898/2026.04.10.717727, JATS XML flattened): Results, Methods and the legends of
9	# the main and supplementary figures (S1 to S18), which the preprint carries inline. The
10	# preprint's equations and Table 3 (model priors) are lost in the flattened text. Figure,
11	# section and quote references below are to the preprint; the Nature version may number
12	# the supplementary figures as Extended Data (the code calls S12 to S17 "E9" to "E14").
13	# No PDF was available. No supplementary data table is cited by the claims.
14	#
15	# Code read (linked from the preprint's Methods and Data and code availability):
16	# github.com/AllenNeuralDynamics/aind-beh-ephys-analysis at commit 971c1ca (in vivo spiking,
17	# photometry, pupil, licks and spatial analyses; its README says all physiology and behavior
18	# sessions are on DANDI:001950, one NWB file per session), github.com/AllenNeuralDynamics/
19	# aind_stan_fit_sim at commit 89371ee (hierarchical Stan Q-learning model with learning rates
20	# for reward and no reward, forgetting rate, inverse temperature and side bias), and the index
[... 891 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n -i "reader" docs/protocol.md | head -40; grep -n "pilot-1" docs/protocol.md | head; wc paper/10.1038-s41586-026-11026-0.txt; head -40 claims/fouke-2025.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  sed -n 43,168p docs/protocol.md
```

```
## Reader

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
[... 105 more lines not kept]
```

**Agent calls Bash**

```bash
cd  F=paper/10.1038-s41586-026-11026-0.txt; python3 - <<'E'
import re
t=open('paper/10.1038-s41586-026-11026-0.txt').read()
def p(a,n,b=0):
    i=t.find(a); print('>>>',a[:40],i); print(t[max(0,i-b):i+n]); print()
p('Many neurons had long axons',1500)
p('Neurons in more dorsal LC had primary',900,200)
p('A single cluster best explained',1500,500)
p('Gene expression pseudospace aligned',600,500)
p('Primary axes that explain axonal',500)
p('Individual cells tended to project to nearby',400,500)
E
grep -n "Extended Data Fig. 2" $F | cut -c1-150 | tail -5
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  python3 - <<'E'
t=open('paper/10.1038-s41586-026-11026-0.txt').read()
def p(a,n,b=0,k=0):
    i=-1
    for _ in range(k+1): i=t.find(a,i+1)
    print('>>>',a[:40],i); print(t[max(0,i-b):i+n]); print()
p('LC-NE neurons had higher spike rates preceding',700)
p('Neurons with higher activity during switch choices tended',500,100)
p('Neurons with higher activity preceding ignore versus',800)
p('Neurons with higher activity during switch versus stay choices (magenta)',900)
p('Across the population, LC-NE neurons showed varied',400)
p('Neurons with increased activity in response to reward tended',1800,200)
p('LC-NE axonal activity in frontal cortex 1.5 s',700)
p('dorsal LC-NE neurons tended to have more',600,500)
p('Lick preference (left/right)',500,300)
p('Bootstrapped values, left to right',600,500)
p('Relationship between how choices changed',2800)
p('τ had a mean',300,900)
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import re
t=open('paper/10.1038-s41586-026-11026-0.txt').read()
for n in (2,3,6,9,11,12,13,14,15):
    for m in re.finditer(r'Extended Data Fig\. %d[ :.]'%n,t):
        s=t[m.start():m.start()+90].replace('\n',' ')
        if m.start()>len(t)*0.6: print(n,m.start(),s)
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  python3 - <<'E'
t=open('paper/10.1038-s41586-026-11026-0.txt').read()
def p(a,n,b=0,k=0):
    i=-1
    for _ in range(k+1): i=t.find(a,i+1)
    print('>>>',a[:40],i); print(t[max(0,i-b):i+n]); print()
print(t[224981:226900]);print();print(t[226691:228300]);print();print(t[229552:231000]);print()
print(t[231867:233900]);print();print(t[235604:239700]);print();print(t[239704:241900]);print();print(t[241931:243700])
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  python3 - <<'E'
t=open('paper/10.1038-s41586-026-11026-0.txt').read()
def p(a,n,b=0,k=0):
    i=-1
    for _ in range(k+1): i=t.find(a,i+1)
    print('>>>',a[:40],i); print(t[max(0,i-b):i+n]); print()
p('Fig. 1: ',1900)
p('Fig. 2: ',1900)
p('Fig. 3: ',1500)
p('Fig. 4: ',2300)
p('Fig. 5: ',900)
p('Fig. 6: ',900)
p('We defined LC in the CCF',900)
p('We found a high density of LC-NE axons',700)
p('Each day, mice performed',2200)
p('Inter-trial intervals were',500)
p('Many neurons',10)
p('Cortex-projecting neurons shared',900,300)
p('Both axes',300,400)
p('Nearly all LC-NE neurons',300)
p('LC-NE axonal fluorescence changes in PL',500)
E
cat papers/datasets/su-2026.yaml; cat tools/claims_check.py | head -60
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  python3 - <<'E'
t=open('paper/10.1038-s41586-026-11026-0.txt').read()
i=t.find('Analyses and models of behaviour',140000); print(t[i:i+6500]); 
i=t.find('Linear regression models of spike rates',160000); print('=====',t[i-200:i+4500])
i=t.find('Linear regression models of axonal GCaMP',160000); print('=====',t[i:i+5500])
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  python3 - <<'E'
t=open('paper/10.1038-s41586-026-11026-0.txt').read()
i=t.find('Global linear trend test for single features using linear regression'); print(t[i:i+11500])
i=t.find('Comparison between single',160000); print('=====',t[i:i+2200])
try:
    from scipy import stats
    import math
    def p(r,n):
        x=abs(r)*math.sqrt((n-2)/(1-r*r)); return 2*stats.t.sf(x,n-2)
    for r,target in ((.38,8.3e-11),(.59,4.63e-21),(.39,1.54e-10),(.17,7.5e-4),(.36,2e-4),(.37,4.4e-5),(.05,.61),(.09,.32)):
        for d in (-.005,0,.005):
            print(r+d, target, min(range(10,3000), key=lambda n: abs(math.log(p(r+d,n)/target))))
except ImportError as e: print(e)
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'E'
import math
def sf2(t,v):
    c=math.exp(math.lgamma((v+1)/2)-math.lgamma(v/2))/math.sqrt(v*math.pi)
    N=4000;b=t+40;h=(b-t)/N
    f=lambda x:c*(1+x*x/v)**(-(v+1)/2)
    return 2*h/3*sum((1 if i in(0,N) else 4 if i%2 else 2)*f(t+i*h) for i in range(N+1))
def p(r,n): return sf2(r*math.sqrt((n-2)/(1-r*r)),n-2)
for r,T,ns in ((.38,8.3e-11,range(200,320)),(.59,4.63e-21,range(120,300)),(.39,1.54e-10,range(180,400)),(.17,7.5e-4,range(250,600,5))):
    ok=[n for n in ns if p(r-.005,n)>=T>=p(r+.005,n)]
    print(r,T,ok[0] if ok else None,ok[-1] if ok else None)
E
cd $TMPDIR/code/aind-beh-ephys-analysis/code/beh_ephys_analysis; python3 - <<'E'
import json,glob,re
for f in glob.glob('session_combine/manuscript_figures/*.ipynb'):
    nb=json.load(open(f))
    for i,c in enumerate(nb['cells']):
        s=''.join(c['source'])
        if re.search('tonic|baseline_hit_all|rl_ratio_out',s,re.I) and c['cell_type']=='code': print(f.split('/')[-1],i,[l.strip()[:150] for l in s.split('\n') if re.search('pearson|tonic|dropna|isnan|rl_ratio',l)][:9])
E
```

```
0.38 8.3e-11 266 280
0.59 4.63e-21 206 214
0.39 1.54e-10 245 257
0.17 0.00075 370 410
F_ephys_behavior_action&outcome.ipynb 25 []
F_ephys_behavior_action&outcome.ipynb 28 []
F_ephys_behavior_action&outcome.ipynb 37 []
F_ephys_behavior_action&outcome.ipynb 47 []
F_ephys_behavior_action&outcome.ipynb 51 ["_m54 = (features_combined['selected'].values > 0) & ~np.isnan(ccfs[:, 0])", 'curr_filter = ~np.isnan(features_combined[_feat].values)']
F_ephys_behavior_action&outcome.ipynb 52 ['print(f\'Baseline hit: {np.sum(~np.isnan(features_combined["p_baseline_hit_all"].values[mask]))}\')', 'print(f\'Response svs: {np.sum(~np.isnan(features_combined["p_response_svs_hit"].values[mask]))}\')', 'print(f\'Outcome com: {np.sum(~np.isnan(features_combined["p_outcome_com_mc"].values[mask]))}\')']
F_ephys_behavior_action&outcome.ipynb 58 []
F_ephys_behavior_action&outcome.ipynb 61 ["_svs_mask = _flt&~np.isnan(features_combined['T_response_svs_hit'].values)", "_hit_mask = _flt&~np.isnan(features_combined['T_baseline_hit_all'].values)"]
F_ephys_behavior_action&outcome.ipynb 62 ['~np.isnan(x_data) &', '~np.isnan(y_data) &', '~np.isnan(c_data)', 'r_x, p_x = pearsonr(x_data[mask], c_data[mask])', 'r_y, p_y = pearsonr(y_data[mask], c_data[mask])', 'r_xy, p_xy = pearsonr(x_data[mask], y_data[mask])']
F_spatial-axis-comparison.ipynb 28 []
F_spatial-axis-comparison.ipynb 33 ['valid_mask = ~np.isnan(proj_x) & ~np.isnan(feature_values)', 'r, p = pearsonr(proj_x[valid_mask], feature_values[valid_mask])', 'valid_mask = ~np.isnan(proj_y) & ~np.isnan(feature_values)', 'r, p = pearsonr(proj_y[valid_mask], feature_values[valid_mask])', 'valid_mask = ~np.isnan(proj_z) & ~np.isnan(feature_values)', 'r, p = pearsonr(proj_z[valid_mask], feature_values[valid_mask])', 'filter = np.isnan(_proj_gene ) | np.isnan(_proj_target) | np.isnan(beh_data[_feat].values)']
F_lick_train_analysis.ipynb 16 ["variables_collect = ['in_out_ratio', 'rl_ratio_out', 'rl_ratio_in', 'rl_ratio_outvsin', 'session_ids', 'rl_ratio_choi
[... 4 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat > claims/su-2026.yaml <<'EOF'
# Claims for Su, Kosillo, Jung et al. (2026), "Topographic structure and function of locus
# coeruleus noradrenaline neurons", Nature, doi:10.1038/s41586-026-11026-0, across its two
# datasets, dandisets 001893 (Patch-seq) and 001950 (in vivo physiology and behaviour).
#
# Provenance. Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub
# Actions"), 2026-12-28, protocol as stated in docs/protocol.md (version pilot-14, Reader). The
# reader did not look at the datasets' data or files, only at their titles and descriptions.
#
# Text read. The version of record, from the publisher's HTML (paper/10.1038-s41586-026-11026-0.txt,
# stored 2026-10-21): main text, Methods, figure legends and the legends of Extended Data (ED)
# Fig. 1 to 15. Supplementary Tables 1 to 3 (a PDF) are not in the text. The paper cites them
# for injection coordinates and volumes (1 and 2) and model priors (3), and no result rests on
# them. The Source Data files are listed there and were not read. Paragraph numbers follow the
# publisher's HTML, as the earlier check recorded them, since the stored text has no paragraph
# breaks.
#
# Code read, from the index the paper's Code availability links,
# github.com/AllenNeuralDynamics/locus_coeruleus_norepinephrine_neurons at 43f7083, which lists
# 16 Code Ocean capsules in collection 9cf044ce-93c7-4c7e-bfa1-5d8c37aa42ec. All repositories are
# under github.com/AllenNeuralDynamics.
#   aind-beh-ephys-analysis at 971c1ca, all in vivo physiology, behaviour, photometry, pupil and
#     spatial tests ("the physiology code" below; paths are under code/beh_ephys_analysis, and
#     notebooks under session_combine/manuscript_figures)
#   aind_stan_fit_sim at 89371ee, the Q-learning model
#   LCNE-patchseq-figures at 79fa20a, ED Fig. 11j,k
#   aind-LC-morphologies at e3105c1, reconstructions
#   LC-NE_retrograde_viral_labelling_analyses at 36ce7ca
#   LC-NE_BARseq_MAPseq_analyses at 1ed502a
#   LCNE_transcriptomics at 8a7168d and LCNE_transcriptomics_preprocess at f954cab
#   LC_H2B_points_to_mesh at d549592, the LC mesh
#   LC-ephys-tonguemovements at f6dd736, reaction times
#
# Data the paper used, dandiset 001893. Whole-cell current-clamp recordings in acute coronal or
# sagittal slices of LC from Dbh-Cre;Ai65 mice (50 to 74 days old, both sexes) whose LC-NE
# neurons were retrogradely labelled with AAVrg-DIO-FLPo about 21 days before. 96 cells, 28 mice;
# frontal cortex 27 cells, 8 mice; cerebellar cortex 15 cells, 7 mice; spinal cord 54 cells, 13
# mice. Signals were Bessel filtered at 10 kHz and digitized at 50 kHz, uncorrected for a -14 mV
# liquid junction potential. Measured variables are membrane voltage and injected current per
# sweep (long-square steps, including rheobase protocols). Nuclei were extracted for SMART-Seq v4.
#
# Data the paper used, dandiset 001950. Heterozygous Dbh-Cre mice; 42 mice (6 female) for
# behaviour, 28 (5 female) for electrophysiology, 14 (1 female) for axonal calcium. Head-fixed
# mice in a dynamic foraging task, with a 0.5 s go cue, a free left or right lick, and water after
# a 300 ms delay (200 ms for photometry) at probabilities from {0.1, 0.5, 0.9} in blocks of 20 to
# 35 trials per spout. Spiking in LC with tetrodes or Neuropixels probes; LC-NE neurons
# identified by optogenetic tagging, some as projecting to cortex by antidromic stimulation with
# collision tests; 241 LC-NE neurons from 19 mice in the task, 103 to 115 of them (15 mice) with
# CCF locations in the spatial tests. Fibre photometry of axonal GCaMP in prelimbic cortex (PL)
# with an isosbestic channel (67 sessions, 7 mice). Pupil and tongue video, lick times, trial
# events, and per-trial variables of the Q-learning model.
#
# Elsewhere. The anatomy (light-sheet imaging, 132 reconstructions, MAPseq/BARseq, retrograde
# tracing), snRNA-seq, retro-seq and MERFISH are in neither dataset as their descriptions read;
# these claims are `elsewhere` and list no dataset. The paper's Data availability names the
# GitHub index, NeMO collection col-p9d5w39 and the Code Ocean collection without saying which
# data each holds. No capsule is pinned by a DOI in the paper.
#
# How open details are marked. "Readings of the number" are ways to read a reported number; the
# claim is reproduced when any of them matches (protocol, Reader, step 3). An "open method" is a
# detail neither the paper nor its code fixes, or a place where the Methods and the code differ;
# each reading is run, and the outcome is the one they give together, or, where they differ, the
# one the paper best supports, marked as resting on an assumption. Where the Methods and the code
# disagree the Methods' choice is the main reading and the code's the variant. "Standard choice"
# marks a decision rule the paper does not give.
#
# Settings shared by the 001950 claims (physiology code at 971c1ca, where the Methods are silent)
#   Units. session_combine/metrics/beh_all.json (ISI violation ratio at most 0.1, or 0.2 for
#     cortex-projecting units, slow drift at most 0.3, 100 to 2000 trials, optotagging criteria as
#     in the Methods) with the session criteria of metrics/beh_only.json. These give 241 units, 19
#     mice, 106 sessions, of which 115 units from 15 mice have CCF locations. The session criteria
#     alone keep 259 sessions, 32 mice, of 345 sessions.
#   Windows. They start 0.01 s after or end 0.01 s before the aligning event.
#   Regressions. Ordinary least squares, with the mean spike amplitude around each trial as the
#     drift regressor (Methods and code).
#   Spatial tests. Methods, Analysing relationships with space. Medial-lateral coordinate as
#     absolute value; linear trend by OLS on x, y, z with a one-sided permutation p on R2 (5,000
#     permutations; the code uses 10,000 for behaviour and 2,000 for waveform features);
#     distance-weighted kNN with 5 shuffled folds, k = 20 for behaviour and 30 for waveforms, with
#     a permutation p. The code also computes an FDR correction over six features, but the figures
#     and the paper use the uncorrected p.
#
# Ids. Kept from claims/su-2026/001893.yaml and claims/su-2026/001950.yaml where the finding is
# the same. Where both files had it, one id is kept, as follows (kept = dropped).
#   lc-definition = lc-definition-counts; axon-density = fig1-dense-axon-distribution;
#   single-neuron-primary-targets = fig2c-primary-targets;
#   dorsal-ventral-projection-targets and retrograde-dorsal-cortex-ventral-spinal =
#   fig2ef-dorsal-ventral-projections; snrnaseq-single-cluster = fig3a-gene-expression-continuum;
#   merfish-pseudospace-dorsal-ventral = fig3c-pseudospace-dorsal-ventral;
#   retroseq-projection-gene-space = fig3d-retroseq-targets; projection-and-expression-axes =
#   fig3e-axes-separated; the four patchseq-ap-waveform and patchseq-tau claims =
#   figs14k-patchseq-by-target; fig4c-choice-history = behaviour-history-dependence;
#   fig4g-go-cue-excitation and fig4h-tonic-phasic-anticorrelation = go-cue-response;
#   fig5b-baseline-predicts-ignore, fig5c-ignore-ventral and fig5d-ignore-on-anatomy-axes =
#   ventral-respond-ignore; fig5g-switch-dorsal and fig5h-switch-on-anatomy-axes =
#   dorsal-switch-stay; fig5k-cortical-input-switch = cortex-input-switch;
#   fig6-outcome-responsive-fraction and fig6a-outcome-space = outcome-responses-spatial;
#   fig6c-choice-change-rpe = rpe-predicts-choice-change; fig6f-outcome-angles-nonuniform and
#   fig6f-cortex-projecting-rpe-biased = outcome-coefficients-cluster; fig6i-axons-rpe and
#   fig6j-cortical-input-more-positive = frontal-axons-rpe; figs14-waveform-space =
#   extracellular-waveform-spatial.
# The old 001950 file was read from the preprint, so its ids carry the preprint's figure numbers
# (S12 to S18 are ED Fig. 9 to 15), and many of its values differ from those here. New ids are
# cortical-innervation-by-distance, ed9h-spontaneous-lick-preference and
# ed15c-waveform-axis-vs-gene-and-projection.
# The two link claims of the 001893 file (patchseq-transcriptome-link, tau-table-link) were
# written by the author and rest on the dataset's files, which a reader does not see. They are
# left for the author to add again, and no claim here depends on them.
#
# Not given a claim. The 0.87 success rate and -0.24 log likelihood of Fig. 6b, which belong to
# one example session; the reaction-time regressions (ED Fig. 12g to n), for which the paper
# states no finding.
#
# Inconsistencies in the paper. (1) Fig. 3e prints bootstrapped P = 10^-4 and ED Fig. 15c p =
# 3.25 x 10^-7 for the same chi-squared of 29.9; the code prints both, as the bootstrap and the
# chi-squared p. (2) ED Fig. 15c prints 2.91 x 10^-2 beside a chi-squared(2) of 2.46, which has a
# p of about 0.29; a misprint is likely. (3) Fig. 5b's legend counts 208 neurons; the code has a
# respond-versus-ignore coefficient for 216. (4) ED Fig. 13 calls tau's distribution one "across
# all sessions"; the code's mean of 3.37 is over 106 unit entries. (5) The Methods' inter-trial
# interval cannot be a full cue-to-cue time, since its minimum of 1.1 s is shorter than a trial.
# (6) ED Fig. 9h and 9i, from the same sessions by the text, have r and p values that imply about
# 250 and about 390 sessions.
schema_version: 2
paper: doi:10.1038/s41586-026-11026-0
claims:
# Patch-seq (001893).
- id: patchseq-sample
  datasets:
  - "001893"
  statement: Whole-cell patch-clamp recordings were made from 96 LC-NE neurons in brain slices
    from 28 mice, retrogradely labelled from frontal cortex (27 cells, 8 mice), cerebellar cortex
    (15 cells, 7 mice) or spinal cord (54 cells, 13 mice).
  source: Results, LC-NE activity during action-outcome learning, paragraph 5
  quote: we made whole-cell patch clamp recordings from LC-NE neurons in brain slices (96 cells,
    28 mice). We retrogradely labelled neurons from frontal cortex (27 cells, 8 mice), cerebellar
    cortex (15 cells, 7 mice) or spinal cord (54 cells, 13 mice)
  expected:
  - quantity: Patch-seq cells
    value: 96
    tolerance: 0
  - quantity: mice
    value: 28
    tolerance: 0
  - quantity: cells labelled from frontal cortex
    value: 27
    tolerance: 0
  - quantity: mice, frontal cortex
    value: 8
    tolerance: 0
  - quantity: cells labelled from cerebellar cortex
    value: 15
    tolerance: 0
  - quantity: mice, cerebellar cortex
    value: 7
    tolerance: 0
  - quantity: cells labelled from spinal cord
    value: 54
    tolerance: 0
  - quantity: mice, spinal cord
    value: 13
    tolerance: 0
  criterion: A cell is one recorded neuron (one ephys_roi_id, one NWB file, as
    LCNE-patchseq-figures at 79fa20a reads them), a mouse is one donor, and the group is the
    injection target. The tolerance is zero because these are counts of the recorded cells
    themselves, and the paper's code reads exactly 96. Reproduced when every count matches;
    partially reproduced when the total is within 10% (87 to 105 cells) but a count differs.
    A cell deposited twice is counted once. Cells that fail the Methods' inclusion rule (seal
    above 1 GOhm before break-in, initial access resistance below 20 MOhm and below 15% of input
    resistance; Methods, Patch-seq recordings) are reported where the files hold those values.
- id: patchseq-ne-identity
  datasets:
  - "001893"
  statement: The RNA sequenced from each recorded cell's nucleus confirmed that every recorded
    cell was a noradrenergic neuron.
  source: Results, LC-NE activity during action-outcome learning, paragraph 5; Methods, cDNA and
    sequencing
  quote: At the end of the recording, we extracted the nucleus for RNA sequencing 41 and
    confirmed the identity of each cell as a noradrenergic neuron.
  data: elsewhere
  where: NeMO collection col-p9d5w39 (https://assets.nemoarchive.org/col-p9d5w39), named in the
    paper's Data availability; the README of LCNE-patchseq-figures (79fa20a) names it for the
    Patch-seq transcriptomes. The cells are those recorded in dandiset 001893
  depends_on:
  - patchseq-sample
  criterion: Gene counts as CPM of exonic plus intronic reads (Methods, cDNA and sequencing).
    Neither the paper nor its code says how identity was confirmed. The markers the paper uses
    for noradrenergic identity elsewhere are Dbh, Th, Slc6a2 and Slc18a2 (Methods, Identification
    of noradrenergic cells; ED Fig. 6c). Open method, with readings (a) Dbh detected (CPM above 0);
    (b) all four markers detected; (c) the transcriptome maps to the LC-NE (Dbh) type, as the
    LCNE-patchseq-analysis diagram shows with MapMyCells. Reproduced when all cells with a
    transcriptome pass; partially reproduced when at least 90% pass (standard choice). The
    number of the 96 cells with a transcriptome is reported.
- id: patchseq-ap-waveform-spinal-vs-cortex
  datasets:
  - "001893"
  statement: The intracellular action potential waveforms of LC-NE neurons projecting to the
    spinal cord differ significantly from those of neurons projecting to isocortex (two-sided
    Welch's t-test, p < 0.01).
  source: ED Fig. 11k, left; Results, LC-NE activity during action-outcome learning, paragraph 5
  quote: Neurons projecting to spinal cord had significantly different action potential
    waveforms than those projecting to isocortex or cerebellum.
  statistics:
  - test: two-sided Welch's t-test
    p: 0.01
    p_relation: "<"
    n: cells projecting to spinal cord against cells projecting to isocortex (54 and 27 cells)
  depends_on:
  - patchseq-sample
  criterion: The legend names no waveform measure, so the method is the code's
    (LCNE-patchseq-figures at 79fa20a, code/spikes.py and code/generate_S14jk.py). For each cell,
    take the long-square rheobase sweeps (protocols X3LP_Rheo_DA_0 and X5LP_Rheo_DA_0) whose main
    pulse lasts at least 0.8 s, and choose the one of lowest absolute amplitude with at least one
    spike during the pulse. Detect spike peaks as the voltage maximum between paired upward and
    downward crossings of -10 mV, and average the raw voltage from -5 to 10 ms around every peak
    of that sweep. Min-max normalize each average over -2 to 4 ms, keep -3 to 6 ms, mean-centre
    across all cells, and take PC1 by SVD (its sign is arbitrary). Compare PC1 between groups with
    a two-sided Welch t-test at the cell level. The Methods give a sweep inclusion rule (bridge
    balance below 20 MOhm and 15% of input resistance, bias current within 100 pA, RMS noise below
    0.07 mV over 1.5 ms and 0.5 mV over 500 ms; Methods, Patch-seq recordings) that the code does
    not apply. The main reading applies it before choosing the rheobase sweep, where the files
    hold the values; the variant is the code's, with no such rule. Reproduced when p < 0.01;
    partially reproduced when 0.01 <= p < 0.05. Group means, t, degrees of freedom and p are
    reported.
- id: patchseq-ap-waveform-spinal-vs-cerebellum
  datasets:
  - "001893"
  statement: The intracellular action potential waveforms of LC-NE neurons projecting to the
    spinal cord differ significantly from those of neurons projecting to cerebellum (two-sided
    Welch's t-test, p < 0.05).
  source: ED Fig. 11k, left; Results, LC-NE activity during action-outcome learning, paragraph 5
  quote: Intracellular action potential waveforms (left; two-sided Welch’s \(t\) -tests, spinal
    cord vs. cortex, \(p < 0.01\) , spinal cord vs. cerebellum, \(p < 0.05\) )
  statistics:
  - test: two-sided Welch's t-test
    p: 0.05
    p_relation: "<"
    n: cells projecting to spinal cord against cells projecting to cerebellum (54 and 15 cells)
  depends_on:
  - patchseq-sample
  criterion: The waveform PC1 of patchseq-ap-waveform-spinal-vs-cortex, with the same main reading
    (the Methods' sweep rule) and variant (the code's). Compare spinal cord and cerebellum cells
    with a two-sided Welch t-test at the cell level. Reproduced when p < 0.05. Group means, t,
    degrees of freedom and p are reported.
- id: patchseq-tau-cortex-vs-spinal
  datasets:
  - "001893"
  statement: LC-NE neurons projecting to isocortex have significantly longer membrane time
    constants than neurons projecting to the spinal cord (two-sided Welch's t-test, p < 0.001).
  source: ED Fig. 11k, right; Results, LC-NE activity during action-outcome learning, paragraph 5
  quote: Neurons projecting to isocortex had significantly longer membrane time constants than
    those projecting to cerebellum or spinal cord
  statistics:
  - test: two-sided Welch's t-test
    p: 0.001
    p_relation: "<"
    n: cells projecting to spinal cord against cells projecting to isocortex with a time constant
  depends_on:
  - patchseq-sample
  criterion: The Methods say the features were computed with the IPFX package (Methods, Patch-seq
    recordings). The code (LCNE-patchseq-figures at 79fa20a) reads IPFX's tau, in ms, from a
    frozen table and does not compute it; it is missing for 14 of 96 cells. Main reading, compute
    tau per cell with IPFX's long-square subthreshold analysis at its default settings
    (exponential fits to hyperpolarizing long-square responses, averaged over qualifying sweeps),
    with the Methods' sweep inclusion rule where the files hold its values. Variant, the frozen
    values in code/data/LCNE_patchseq_S14_cell_table.csv, keyed by ephys_roi_id (an outside
    input). Compare groups with a two-sided Welch t-test at the cell level
    (code/generate_S14jk.py). Reproduced when p < 0.001 and the cortex mean exceeds the spinal
    cord mean; partially reproduced when p < 0.05 with cortex longer. Cells with a time constant
    per group, group means, t and p are reported for each reading.
- id: patchseq-tau-cortex-vs-cerebellum
  datasets:
  - "001893"
  statement: LC-NE neurons projecting to isocortex have significantly longer membrane time
    constants than neurons projecting to cerebellum (two-sided Welch's t-test, p < 0.001).
  source: ED Fig. 11k, right; Results, LC-NE activity during action-outcome learning, paragraph 5
  quote: membrane time constants (right; two-sided Welch’s \(t\) -tests, spinal cord vs. cortex,
    \(p < 0.001\) , cerebellum vs. cortex, \(p < 0.001\) ) showed differences by projection
    target
  statistics:
  - test: two-sided Welch's t-test
    p: 0.001
    p_relation: "<"
    n: cells projecting to cerebellum against cells projecting to isocortex with a time constant
  depends_on:
  - patchseq-sample
  criterion: The time constant of patchseq-tau-cortex-vs-spinal (IPFX on the recordings, main; the
    code's frozen table, variant). Compare cortex and cerebellum cells with a two-sided Welch
    t-test at the cell level. Reproduced when p < 0.001 and the cortex mean exceeds the cerebellum
    mean; partially reproduced when p < 0.05 with cortex longer. Cells per group, means, t and p
    are reported for each reading.
# Anatomy (elsewhere).
- id: lc-definition
  statement: LC, defined in the CCF as the region at the 67th density percentile of pontine Dbh+
    nuclei, is a small dorsal region of 0.13 mm3 holding 1,507 +- 55 noradrenergic neurons per
    mouse, with 367 +- 95 more in sub-coeruleus.
  source: Results, LC-NE projections are spatially organized, paragraph 1; Fig. 1a,b
  quote: We defined LC in the CCF as a small dorsal region (0.13 mm 3 in volume) containing
    approximately two-thirds of all pontine noradrenergic neurons (67th density percentile,
    1,507 ± 55, mean ± s.d.). Additional noradrenergic neurons were found in sub-coeruleus
  data: elsewhere
  where: Code Ocean collection 9cf044ce-93c7-4c7e-bfa1-5d8c37aa42ec, capsules
    trailmap_with_point_calls (0999722) and LC_H2B_points_to_mesh (8736312); not pinned by a DOI
  expected:
  - quantity: LC volume
    value: 0.13
    tolerance: 0.013
    unit: mm3
  - quantity: LC-NE neurons per mouse in LC, mean (tolerance is the s.d.)
    value: 1507
    tolerance: 55
    unit: cells
  - quantity: noradrenergic neurons in sub-coeruleus per mouse, mean (tolerance is the s.d.)
    value: 367
    tolerance: 95
    unit: cells
  criterion: Methods, Definition of LC-NE neurons. Dbh-Cre;H2B-GFP nuclei detected in SmartSPIM
    volumes (8 mice), registered to CCFv3, restricted to caudal midbrain and dorsal pons and
    reflected into one hemisphere; local density by nearest neighbours; LC is the mesh at the 67th
    density percentile (LC_H2B_points_to_mesh at d549592). Reproduced when the three values are
    within tolerance.
- id: axon-density
  statement: LC-NE axons from one hemisphere reach a high density in all CNS regions except the
    striatum; projections to the telencephalon are mainly ipsilateral and those to other regions
    bilateral.
  source: Results, LC-NE projections are spatially organized, paragraph 2; Fig. 1c-e
  quote: We found a high density of LC-NE axons in all CNS regions other than the striatum, with
    varying densities across regions (Fig. 1c–e and Extended Data Fig. 1 ). Projections to the
    telencephalon were predominantly ipsilateral
  data: elsewhere
  where: The dense-labelling light-sheet volumes; neither the paper nor the index names a capsule
    for them within Code Ocean collection 9cf044ce-93c7-4c7e-bfa1-5d8c37aa42ec
  criterion: From unilateral dense labelling imaged by SPIM after expansion (Results, paragraph 2).
    Neither the paper nor the code read gives a density measure, a threshold or the set of regions
    compared. Open method, with readings (a) the level-2 CCF regions, the level the paper uses for
    the reconstructions (Results, paragraph 3); (b) the coarse regions of Methods, Models of
    single-neuron axonal distributions, with striatum split out of cerebral nuclei. Density is
    axon-positive volume over region volume (standard choice). Reproduced when the striatum has
    the lowest density of the regions and the telencephalon's ipsilateral density exceeds its
    contralateral density.
- id: axon-length-and-branching
  statement: Reconstructed LC-NE neurons (132 cells, 4 mice) have long axons (34.20 +- 12.83 cm,
    longest 70.32 cm) that branch little (17.7 branches per cm), significantly less than 1,549
    other CNS neurons (32.6 branches per cm; ANCOVA).
  source: Results, LC-NE projections are spatially organized, paragraph 3; ED Fig. 2b
  quote: Many neurons had long axons (34.20 ± 12.83 cm, mean ± s.d.; Extended Data Fig. 2b ),
    with the largest neurons reaching 70.32 cm of total length ... LC-NE neurons branched
    significantly less (ANCOVA (analysis of covariance), P = 3.9 × 10 −160 )
  data: elsewhere
  where: Code Ocean capsule aind-LC-morphologies (5888750; collection
    9cf044ce-93c7-4c7e-bfa1-5d8c37aa42ec) and the MouseLight database (ref. 34); not pinned by a DOI
  statistics:
  - about: branches against axon length, LC-NE neurons
    test: linear regression
    statistic: R2 = 0.72
    p: 3.6e-38
    n: 132 neurons
  - about: branches against axon length, MouseLight neurons
    test: linear regression
    statistic: R2 = 0.45
    p: 3.6e-201
    n: 1,549 neurons
  - about: LC-NE against other CNS neurons, branches per length
    test: ANCOVA
    p: 3.9e-160
  expected:
  - quantity: mean total axon length (tolerance is the s.d.)
    value: 34.20
    tolerance: 12.83
    unit: cm
  - quantity: longest total axon length
    value: 70.32
    tolerance: 7.03
    unit: cm
  - quantity: LC-NE branches per cm (regression slope)
    value: 17.7
    tolerance: 1.77
  - quantity: MouseLight branches per cm (regression slope)
    value: 32.6
    tolerance: 3.26
  criterion: Linear regression of the number of axon branch nodes on total axon length in cm
    (aind-LC-morphologies at e3105c1). The ANCOVA is not in the code, and the paper does not say
    whether it tests the slopes (group by length interaction) or the group means adjusted for
    length; both are readings of an open method. Reproduced when the values are within tolerance
    and the ANCOVA finds fewer branches per length for LC-NE neurons at p < 0.05.
- id: single-neuron-primary-targets
  statement: Most LC-NE neurons have primary targets, and neurons projecting to the forebrain
    tend to avoid the brainstem and spinal cord, and the reverse.
  source: Results, LC-NE projections are spatially organized, paragraph 3; Fig. 2c
  quote: Consistent with largely non-overlapping pathways, neurons with forebrain projections
    tended to project to other regions in the forebrain but not the brainstem or spinal cord
    (Fig. 2c ).
  data: elsewhere
  where: Code Ocean capsule aind-LC-morphologies (5888750; collection
    9cf044ce-93c7-4c7e-bfa1-5d8c37aa42ec); not pinned by a DOI
  criterion: Fraction of each neuron's axon length in each coarse region, and the rank correlation
    across neurons between region pairs (Fig. 2c legend; Spearman in aind-LC-morphologies at
    e3105c1, which has 12 regions and no spinal cord column). The paper gives no test or
    threshold. Reproduced when forebrain regions (OLF, CTX, HPF, CTXsp, CNU) correlate positively
    with each other on average and their mean correlation with P and MY is below zero (standard
    choice).
- id: markov-renewal-model
  statement: A model in which axons grow as a random walk between brain regions with a renewal
    process that depends on axon length captures the structure of LC-NE projections.
  source: Results, LC-NE projections are spatially organized, paragraph 3; ED Fig. 2d; Methods,
    Models of single-neuron axonal distributions
  quote: A simple model that assumes axons grow as a random walk with a renewal process that
    depends on the length of the axons captured fundamental structural features of LC-NE
    projections (Extended Data Fig. 2d ).
  data: elsewhere
  where: Code Ocean capsules aind-LC-morphologies (5888750) and its supplement with the Markov
    models (7470432), collection 9cf044ce-93c7-4c7e-bfa1-5d8c37aa42ec; not pinned by a DOI
  depends_on:
  - single-neuron-primary-targets
  criterion: Model as in Methods, Models of single-neuron axonal distributions (10-um steps,
    transitions counted after 2 mm in the new region, minimum length 10 mm, Weibull renewal fit
    with incomplete spinal neurons censored). The legend claims only a qualitative likeness and
    gives no measure. Reproduced when the model's region correlation matrix has the data's signs
    within the forebrain and between forebrain and hindbrain (as in single-neuron-primary-targets)
    and the shuffled model's does not (standard choice).
- id: cortical-innervation-by-distance
  statement: Within isocortex, single LC-NE neurons tend to innervate nearby areas, the
    correlation of axon length between two areas falling with the distance between them.
  source: Results, LC-NE projections are spatially organized, paragraph 4; ED Fig. 2e-h
  quote: Individual cells tended to project to nearby regions, without evidence of individual
    cells consistently targeting spatially separated, but functionally related regions (Extended
    Data Fig. 2e–h ).
  data: elsewhere
  where: Code Ocean capsule aind-LC-morphologies (5888750; collection
    9cf044ce-93c7-4c7e-bfa1-5d8c37aa42ec); not pinned by a DOI
  criterion: Spearman correlation across neurons of axon length between pairs of cortical areas,
    against the distance between the areas' centroids (ED Fig. 2f,g; aind-LC-morphologies at
    e3105c1). The paper gives no test of the decrease. Reproduced when the pairwise correlation
    falls with centroid distance (Spearman rho below zero, permutation of area labels p < 0.05;
    standard choice). The paper gives no test for functionally related areas, so that half of the
    sentence is reported and not judged.
- id: mapseq-consistent
  statement: MAPseq/BARseq barcoding finds LC-NE neurons projecting across the CNS, with soma and
    axon distributions consistent with the single-neuron reconstructions.
  source: Results, LC-NE projections are spatially organized, paragraph 5; ED Fig. 3
  quote: We found LC-NE neurons with projections across the CNS, with distributions of somata
    and axons consistent with our single-neuron morphologies (Extended Data Fig. 3 ).
  data: elsewhere
  where: Code Ocean capsule LC-NE_BARseq_MAPseq_analyses (2195789; collection
    9cf044ce-93c7-4c7e-bfa1-5d8c37aa42ec); not pinned by a DOI
  depends_on:
  - single-neuron-primary-targets
  - dorsal-ventral-projection-targets
  criterion: Methods, BARseq and MAPseq (1-mismatch barcode matching, 12 coarse regions,
    row-normalized fractions); Spearman correlation between regions, and each neuron's top region
    by maximum (LC-NE_BARseq_MAPseq_analyses at 1ed502a). The paper gives no measure of
    consistency and points to three comparisons (ED Fig. 3f to h with Fig. 2c and 2e). Reproduced
    when the region correlations meet the criterion of single-neuron-primary-targets and somata by
    top region that of dorsal-ventral-projection-targets (standard choice).
- id: dorsal-ventral-projection-targets
  statement: LC-NE neurons in dorsal LC have primary projections to the forebrain (olfactory
    bulb, isocortex, hippocampus) and neurons in ventral LC to the hindbrain (pons, medulla,
    spinal cord).
  source: Results, LC-NE projections are spatially organized, paragraph 6; Fig. 2d,e
  quote: Neurons in more dorsal LC had primary projections to the forebrain (olfactory bulb,
    isocortex and hippocampus), whereas neurons in more ventral LC had primary projections to
    the hindbrain (pons, medulla and spinal cord).
  data: elsewhere
  where: Code Ocean capsule aind-LC-morphologies (5888750; collection
    9cf044ce-93c7-4c7e-bfa1-5d8c37aa42ec); not pinned by a DOI
  criterion: Soma CCF dorsal-ventral position of each reconstructed neuron against its primary
    target, the region with the most axon length (aind-LC-morphologies at e3105c1). The paper
    reports no test. Reproduced when the median soma position of forebrain-primary neurons is
    dorsal to that of hindbrain-primary neurons (standard choice).
- id: retrograde-dorsal-cortex-ventral-spinal
  statement: Retrograde tracing confirms that noradrenergic neurons projecting to cortex lie
    preferentially in dorsal LC and those projecting to the spinal cord in ventral LC.
  source: Results, LC-NE projections are spatially organized, paragraph 6; Fig. 2f; ED Fig. 5
  quote: somata of noradrenergic neurons with projections to cortex were preferentially in
    dorsal LC and noradrenergic neurons with projections to the spinal cord were in ventral LC
  data: elsewhere
  where: Code Ocean capsule LC-NE_retrograde_viral_labelling_analyses (6186140; collection
    9cf044ce-93c7-4c7e-bfa1-5d8c37aa42ec); not pinned by a DOI
  criterion: AAVrg-DIO-FLPo in Dbh-Cre;Ai65 mice, labelled somata registered to the CCF (Methods,
    Retrograde tracing). Neither the paper nor the code (36ce7ca, LDA only) has a two-group test.
    Reproduced when the median dorsal-ventral CCF coordinate of cortex-labelled somata is dorsal to
    that of spinal cord-labelled somata (standard choice).
# Gene expression (elsewhere).
- id: snrnaseq-single-cluster
  statement: LC-NE gene expression from snRNA-seq (4,743 Dbh+ neurons, 40 mice) is best
    described by a single cluster with smooth, graded variation.
  source: Results, LC-NE neurons have graded gene expression in space, paragraph 1; ED Fig. 6e
  quote: A single cluster best explained the data (Extended Data Fig. 6e ), although gene
    expression varied smoothly across the LC-NE neuron population.
  data: elsewhere
  where: NeMO collection col-p9d5w39 (https://assets.nemoarchive.org/col-p9d5w39), the
    sequencing archive named in the paper's Data availability; Code Ocean capsules
    LCNE_10x_preprocessing_R (3246887) and LCNE_transcriptomics (3929254), not pinned by a DOI
  expected:
  - quantity: LC-NE nuclei after quality control
    value: 4743
    tolerance: 474
  criterion: Methods, Cluster quality analysis. Silhouette scores for K = 1 to 15 with Gaussian
    mixture models in 10-dimensional PCA space and with MMIDAS, five seeds each. Reproduced when
    the mean silhouette score is highest with a single cluster under both methods, as the Methods
    report.
- id: pseudospace-graded-genes
  statement: Many genes vary smoothly along the pseudospace axis of LC-NE gene expression, some
    related pairs in opposing gradients (Epha6 against Epha7, Col18a1 against Col6a5).
  source: Results, LC-NE neurons have graded gene expression in space, paragraph 1; Fig. 3a,b
  quote: In some cases, two related genes were expressed in opposing gradients ... Epha6 versus
    Epha7 and Col18a1 versus Col6a5
  data: elsewhere
  where: NeMO collection col-p9d5w39 (https://assets.nemoarchive.org/col-p9d5w39); Code Ocean
    capsule LCNE_transcriptomics (3929254), not pinned by a DOI
  depends_on:
  - snrnaseq-single-cluster
  expected:
  - quantity: variance explained by the first 10 PCs
    value: 0.80
    tolerance: 0.08
  - quantity: variance explained by the pseudospace curve
    value: 0.46
    tolerance: 0.046
  criterion: Pseudospace as in Methods, Pseudospace analysis (cubic polynomial in the first 10 PCs
    of 1,500 highly variable genes after scVI, cells projected to the nearest of 10,000 curve
    points, scaled 0 to 1). The paper gives no test for a gene's gradient. Reproduced when the
    values are within tolerance and Epha6 and Epha7, and Col18a1 and Col6a5, have rank
    correlations with pseudospace of opposite sign (standard choice).
- id: merfish-pseudospace-dorsal-ventral
  statement: Pseudospace imputed onto 2,308 MERFISH LC-NE neurons registered to the CCF aligns
    with the dorsal-ventral axis of LC.
  source: Results, LC-NE neurons have graded gene expression in space, paragraph 2; Fig. 3c
  quote: Gene expression pseudospace aligned with the dorsal–ventral axis of the LC (Fig. 3c and
    Extended Data Fig. 7 )
  data: elsewhere
  where: MERFISH data of ref. 39 (Nardone et al. 2024) with snRNA-seq in NeMO collection
    col-p9d5w39; Code Ocean capsule LCNE_transcriptomics (3929254), not pinned by a DOI
  depends_on:
  - pseudospace-graded-genes
  expected:
  - quantity: MERFISH LC-NE neurons
    value: 2308
    tolerance: 231
  criterion: Methods, Analysis of MERFISH data and Pseudospace score imputations (k = 50 nearest
    snRNA-seq neighbours on shared genes). Neither the paper nor the code (LCNE_transcriptomics at
    8a7168d) tests the alignment of pseudospace itself. Reproduced when imputed pseudospace
    correlates with the CCF dorsal-ventral coordinate at p < 0.05, more strongly than with the
    other two axes (standard choice).
- id: retroseq-projection-gene-space
  statement: Neurons projecting to isocortex, cerebellum or spinal cord occupy different parts
    of gene expression space; cortex-projecting neurons resemble dorsal LC-NE neurons, spinal
    cord-projecting neurons ventral ones, and cerebellum-projecting neurons lie between.
  source: Results, LC-NE neurons have graded gene expression in space, paragraph 3; Fig. 3d
  quote: Projection target was imputed for each cell in snRNA-seq based on the similarity mapping
    from retro-seq data (Kruskal–Wallis, P < 0.001) ... Cortex-projecting neurons shared gene
    expression with dorsal LC-NE neurons, spinal cord-projecting neurons with ventral neurons, and
    cerebellum-projecting neurons were in between.
  data: elsewhere
  where: NeMO collection col-p9d5w39 (https://assets.nemoarchive.org/col-p9d5w39); Code Ocean
    capsules transcriptomics_preprocessing (8896599) and LCNE_transcriptomics (3929254), not
    pinned by a DOI
  depends_on:
  - pseudospace-graded-genes
  statistics:
  - test: Kruskal-Wallis
    p: 0.001
    p_relation: "<"
  criterion: Projection targets imputed onto snRNA-seq cells by 10 nearest retro-seq neighbours
    with at least 8 agreeing (Methods, Projection site imputations for snRNA-seq data);
    Kruskal-Wallis on pseudospace by imputed target (LCNE_transcriptomics at 8a7168d). Reproduced
    when p < 0.001 and the group medians are ordered cortex, cerebellum, spinal cord, in either
    direction of pseudospace, with the cortex end the one that lies dorsal in
    merfish-pseudospace-dorsal-ventral.
- id: projection-and-expression-axes
  statement: The primary spatial axes explaining axonal projections (retrograde tracing) and
    gene expression (MERFISH) both run dorsal-ventral, 20 degrees apart, and differ
    significantly.
  source: Results, LC-NE neurons have graded gene expression in space, paragraph 4; Fig. 3e
  quote: Primary axes that explain axonal projections (black, from retrograde tracing) and gene
    expression (grey, from MERFISH) were primarily dorsal–ventral but differed ... Both axes
    aligned with the dorsal–ventral direction, separated by 20° (Fig. 3e ).
  data: elsewhere
  where: Code Ocean capsules LC-NE_retrograde_viral_labelling_analyses (6186140) and
    LCNE_transcriptomics (3929254), collection 9cf044ce-93c7-4c7e-bfa1-5d8c37aa42ec; MERFISH data
    of ref. 39; not pinned by a DOI
  statistics:
  - test: bootstrapped Mahalanobis test of axis difference
    statistic: chi-squared(2) = 29.9
    p: 1.0e-4
  expected:
  - quantity: angle between the two axes
    value: 20
    tolerance: 2
    unit: degrees
  criterion: The projection axis by LDA on retrograde labels (the code leaves out thalamus) and the
    expression axis by CCA on MERFISH genes, with bootstrapped axes compared in the tangent plane
    (Methods, Global linear trend tests, Bootstrap estimation of spatial vector confidence
    intervals, Comparison of two primary spatial axes; 5,000 bootstraps, 2,000 in
    F_spatial-axis-comparison.ipynb). Reproduced when both axes have their largest component
    dorsal-ventral, the angle is within tolerance and the bootstrap p < 0.05. ED Fig. 15c prints
    3.25 x 10^-7 for the same chi-squared, the chi-squared p in the code; it is a variant.
# Behaviour (001950).
- id: figs12-trials-per-session
  datasets:
  - "001950"
  statement: Mice performed a few hundred trials per session (mean 342, range 94 to 800).
  source: Results, LC-NE activity during action-outcome learning, paragraph 2; ED Fig. 9a
  quote: Each day, mice performed a few hundred trials (mean, 342, range, 94–800 trials; Extended
    Data Fig. 9 )
  expected:
  - quantity: mean trials per session
    value: 342
    tolerance: 34.2
    unit: trials
  - quantity: fewest trials in a session
    value: 94
    tolerance: 9.4
    unit: trials
  - quantity: most trials in a session
    value: 800
    tolerance: 80
    unit: trials
  criterion: The Methods do not say what counts as a trial. In the code that draws the panel
    (F_behavior_w_FP.ipynb, makeSessionDF) it is a go cue with a left or right choice, counted
    over the longest stretch without manual or extra water (cut_interruptions=True). The paper does
    not say which sessions are counted. Readings of the number (a) sessions that pass the
    behaviour criteria (metrics/beh_only.json; 259 sessions, 32 mice in the code); (b) all 345
    task sessions, the number in Fig. 5a; (c) the 106 sessions of the recorded neurons; each with
    and without the interruption cut, and with ignored go cues counted or not. Reproduced when the
    mean is within tolerance and the range lies within 94 to 800 widened by 10% of each bound,
    under one reading.
- id: iti-mean
  datasets:
  - "001950"
  statement: Inter-trial intervals averaged 4.83 s (range 1.1 to 20 s).
  source: Methods, Behavioural task
  quote: Inter-trial intervals were 4.83 s on average (range, 1.1–20 s, including a no-lick window
  expected:
  - quantity: mean inter-trial interval
    value: 4.83
    tolerance: 0.483
    unit: s
  criterion: The time from the end of a trial to the next cue onset, since a full cue-to-cue time
    cannot be as short as the reported 1.1 s with a trial of about 3 s (Methods, Behavioural
    task), over all task sessions. Readings of the number, whether no-go cues count as cue onsets
    or as part of the interval (the Methods treat them as part of it), and whether the sessions are
    all of them or those that pass the behaviour criteria. Reproduced when the mean is within
    tolerance and the range lies within 1.1 to 20 s widened by 10% of each bound, under one reading.
- id: fig4c-choice-history
  datasets:
  - "001950"
  statement: Mice used reward and choice history to guide choices; a logistic regression of choice
    on outcome history has R2 = 0.60 and predicts 0.88 of choices, with coefficients that decay
    over past trials (exponential fit coefficient 1.50).
  source: Fig. 4c; Results, LC-NE activity during action-outcome learning, paragraph 3
  quote: Logistic regression coefficients for choice as a function of outcome history (259
    sessions, 32 mice; error bars are smaller than points). R 2 = 0.60; successful choice
    prediction, 0.88. Grey, exponential fit (coefficient of 1.50).
  expected:
  - quantity: R2 of the choice regression
    value: 0.60
    tolerance: 0.06
  - quantity: fraction of choices predicted
    value: 0.88
    tolerance: 0.088
  - quantity: exponential fit coefficient
    value: 1.50
    tolerance: 0.15
  criterion: Methods, Analyses and models of behaviour. Rightward choice regressed on rewarded side
    (right minus left) and choice side over the past 10 trials, over the 259 sessions that pass
    the behaviour criteria. The Methods fit each mouse and the code pools the trials of all
    sessions (F_behavior_w_FP.ipynb, statsmodels Logit); the pooled fit is the variant. A choice is
    predicted when the fitted probability of the side chosen is at least 0.5 (code). The
    exponential is A exp(-lag/tau) + C, weighted by standard errors and fitted separately to the
    reward and the choice coefficients (code). Readings of the numbers (a) R2 as McFadden's
    pseudo-R2, Cox and Snell's, or the squared correlation of predicted probability and choice; (b)
    1.50 as tau in trials of the reward curve or of the choice curve, or as another parameter of
    the fit. Reproduced when the reward coefficients are positive and decay with lag and the three
    values are within tolerance; partially reproduced when the pattern holds and one or two do.
- id: fig5a-engagement-reward-history
  datasets:
  - "001950"
  statement: Whether mice respond to a go cue depends on reward history.
  source: Fig. 5a; Results, LC-NE activity during action-outcome learning, paragraph 7
  quote: A logistic regression predicting whether mice responded to a go cue with a lick revealed
    a dependence on reward history (Fig. 5a ).
  criterion: Methods, Analyses and models of behaviour, engagement model. Response against ignore
    regressed on reward, whatever its direction, over the past 10 trials (the code,
    F_hit_miss.ipynb, uses 15), all trials included; 345 sessions, 34 mice. The Methods fit each
    mouse (main); the code pools all sessions (variant). The paper reports no p-value; the figure
    shows 95% confidence intervals. Reproduced when the coefficient of the last trial's reward has
    a 95% CI that excludes zero, across mice in the main reading and from the pooled fit in the
    variant. All lags are shown.
- id: fig5e-switch-history
  datasets:
  - "001950"
  statement: Mice were likely to repeat choices that had recently been rewarded, as shown by a
    logistic regression of switch against stay on no-reward and choice history.
  source: Fig. 5e; Results, LC-NE activity during action-outcome learning, paragraph 8
  quote: Mice were likely to repeat choices when they received recent rewards from those lick
    directions (Fig. 5e ).
  criterion: Methods, Analyses and models of behaviour, switch model. Switch regressed over 10 lags
    on no-reward history (1 for an unrewarded choice on the side of the last choice, -1 for an
    unrewarded choice on the other side, 0 for a rewarded one) and on choice history relative to
    the last choice, lagged one more; 259 sessions, 32 mice. Per mouse in the Methods (main),
    pooled in the code (F_behavior_w_FP.ipynb, variant). The paper gives no test; error bars are
    smaller than the points. Reproduced when the lag-1 no-reward coefficient is positive, so that
    an unrewarded last choice raises the probability of switching, with a 95% CI that excludes
    zero (standard choice).
- id: ed9h-spontaneous-lick-preference
  datasets:
  - "001950"
  statement: The side preference of spontaneous licks follows the side preference of rewards in
    the task across sessions (Pearson r = 0.39).
  source: ED Fig. 9h
  quote: Lick preference (left/right) in spontaneous period vs. normalized reward ratios
    (left/right) in the task (Pearson’s \(r=0.39\) , \(p=1.54\times {10}^{-10}\) ).
  statistics:
  - test: Pearson correlation
    statistic: r = 0.39
    p: 1.54e-10
    n: sessions, number not given (r and p imply 245 to 257)
  expected:
  - quantity: Pearson r across sessions
    value: 0.39
    tolerance: 0.039
  criterion: The Methods do not define the two ratios, so the code does
    (session_combine/figure_preparation/licks_prep.py, F_lick_train_analysis.ipynb). One point per
    session. x is the number of rewarded right choices minus rewarded left choices over their sum;
    y is the same contrast for lick bouts outside trials. Licks are those detected by video, with
    lick-sensor times where a session has no video (code). Lick bouts are separated by more than
    0.5 s (Methods, Lick bout detection); the code passes 1,000 ms, a variant. The sessions are
    not stated; readings of the number (a) those that pass the behaviour criteria (259); (b) all
    task sessions. Reproduced when r is positive with p < 0.05 and within tolerance under one
    reading.
- id: fig6c-choice-change-rpe
  datasets:
  - "001950"
  statement: Changes of choice on consecutive trials correlate with the model's RPE (rank
    correlation 0.84).
  source: Fig. 6c; Results, Frontal cortex LC-NE activity correlates with RPE, paragraph 1
  quote: Relationship between how choices changed on consecutive trials and RPE (rank correlation,
    ρ = 0.84, P = 0.0).
  statistics:
  - test: rank correlation
    statistic: rho = 0.84
    p: 0
  expected:
  - quantity: rank correlation of choice-likelihood change with RPE
    value: 0.84
    tolerance: 0.084
  criterion: RPE from the hierarchical Q-learning model with separate learning rates, forgetting and
    bias (Methods; aind_stan_fit_sim at 89371ee), as the dataset holds it or refitted. The change
    is the logit of the likelihood of repeating the choice on the next trial, from the logistic
    model of fig4c-choice-history, minus the logit of the likelihood of the choice made, from the
    Q-learning model, centred per session (Methods, Analyses and models of behaviour). The code
    (F_behavior_w_FP.ipynb) computes no rank correlation; it averages 9 equal-width RPE bins per
    session and then over sessions. Readings of the number, Spearman over (a) all trials pooled;
    (b) the bin values of every session; (c) the session-averaged bins. A match only under (c) is
    recorded as resting on nine points. Reproduced when rho is within tolerance under one reading.
  depends_on:
  - fig4c-choice-history
# Go cue (001950).
- id: fig4g-go-cue-excitation
  datasets:
  - "001950"
  statement: Nearly all LC-NE neurons (240 of 241, 19 mice) increased their spike rate in the 300
    ms after the go cue.
  source: Results, LC-NE activity during action-outcome learning, paragraph 6; Fig. 4g
  quote: Nearly all LC-NE neurons showed an increase in spike rate in a 300 ms window following
    the go cue (paired t -tests, 240 out of 241 cells, 19 mice; Fig. 4e–h ).
  expected:
  - quantity: neurons with a significant go-cue response, of 241
    value: 240
    tolerance: 24
    unit: cells
  criterion: Per neuron, a paired t-test over all go cues of the rate 0.01 to 0.3 s after the cue
    against the rate 2 to 0.01 s before it (Fig. 4g legend; basic_ephys_generation.py), in the 241
    units. The code counts p < 0.05 without a condition on the sign. Readings of the number (a) p <
    0.05; (b) p < 0.05 with a higher rate after the cue, as "increase" says. Where the number of
    units differs from 241, the fraction is compared (0.996, tolerance 0.0996). Reproduced when the
    count is within tolerance and most significant responses are increases.
- id: fig4h-tonic-phasic-anticorrelation
  datasets:
  - "001950"
  statement: Neurons whose go-cue rate is more anticorrelated with their baseline rate have larger
    go-cue responses relative to baseline (r = -0.38).
  source: Fig. 4h
  quote: Change in go cue spike rate relative to baseline, normalized by baseline versus the
    correlation between go cue and baseline spike rates ( r = −0.38, P = 8.3 × 10 −11 ).
  statistics:
  - test: correlation
    statistic: r = -0.38
    p: 8.3e-11
    n: not given for the panel (r and p imply 266 to 280 neurons)
  expected:
  - quantity: Pearson r across neurons
    value: -0.38
    tolerance: 0.038
  criterion: x is the correlation over trials (Pearson in the code) of the rate in the 0.5 s before
    the go cue with the rate in the 0.3 s after it (Methods, Comparison of phasic and tonic
    responses); y is the go-cue rate minus the 2 s baseline rate, over the baseline rate
    (F_basic_ephys.ipynb); r is Pearson across neurons. Readings of the number, the population (a)
    the 241 neurons of Fig. 4g; (b) the code's basic_ephys_all.json (274 units, 21 mice), which
    fits the printed r and p. Reproduced when r is negative with p < 0.05 and within tolerance
    under one reading.
- id: figs15f-tonic-modulation-vs-engagement
  datasets:
  - "001950"
  statement: Neurons whose go-cue rate is more anticorrelated with their baseline rate gain more
    spikes on trials with a lick response than on trials without (r = -0.59).
  source: ED Fig. 12f, top
  quote: Top, increase of spike rate in trials with lick responses vs. those without against tonic
    modulation strength from e ( \(r=-0.59\) , \(p=4.63\times {10}^{-21}\) ).
  statistics:
  - test: correlation
    statistic: r = -0.59
    p: 4.63e-21
    n: not given for the panel (r and p imply 206 to 214 neurons)
  expected:
  - quantity: Pearson r across neurons
    value: -0.59
    tolerance: 0.059
  criterion: x is the baseline and go-cue correlation of fig4h-tonic-phasic-anticorrelation (ED Fig.
    12e, 0.5 s and 0.3 s windows). y is the go-cue response, normalized to baseline, on respond
    minus ignore trials (response_diff in the physiology code; the legend does not mention the
    normalization, so the raw rate difference is a variant). Pearson across the task neurons with
    ignored trials. Reproduced when r is negative with p < 0.05 and within tolerance. The bottom
    panel, the respond-versus-ignore t-statistics of fig5b-baseline-predicts-ignore against the
    same x, has no printed value; its r is reported and not judged.
# Engagement and choice, spiking (001950).
- id: fig5b-baseline-predicts-ignore
  datasets:
  - "001950"
  statement: LC-NE neurons had higher spike rates before ignored go cues than before responded
    ones; rates in the 2 s before the go cue predicted the response in 46.5% of neurons.
  source: Results, LC-NE activity during action-outcome learning, paragraph 7; Fig. 5b
  quote: LC-NE neurons had higher spike rates preceding ignored trials relative to those with a
    lick response ... (46.5% of neurons had P values < 0.05).
  expected:
  - quantity: neurons with p < 0.05 for respond against ignore
    value: 46.5
    tolerance: 4.65
    unit: percent
  criterion: Per neuron, OLS of the rate 2 to 0.01 s before each go cue on respond against ignore,
    with the drift regressor (Methods, Linear regression models of spike rates). The code
    (response_tstats_generation.py) adds switch against stay as a regressor; that is the variant.
    Readings of the number, the denominator (a) neurons with a defined coefficient (216 in the
    code, 208 in the Fig. 5b legend); (b) all 241 neurons. Reproduced when the fraction is within
    tolerance under one reading and the mean over neurons of the rate before ignored trials
    exceeds that before responded trials (Fig. 5b). The paper gives no test for this direction; a
    paired t-test across neurons is reported. The code leaves rewarded trials out of the Fig. 5b
    traces, a variant.
- id: fig5c-ignore-ventral
  datasets:
  - "001950"
  statement: Neurons with higher activity before ignored than before responded go cues lie more
    ventral in LC (103 cells, 15 mice; linear model R2 = 0.152).
  source: Fig. 5c; Results, LC-NE activity during action-outcome learning, paragraph 7
  quote: Neurons with higher activity preceding ignore versus respond trials (blue) were located
    more in ventral than dorsal LC (103 cells, 15 mice
  statistics:
  - about: kNN cross-validated spatial predictability
    test: permutation test
    statistic: R2 = 5.57e-2
    p: 8.4e-3
    n: 103 cells, 15 mice
  - about: linear spatial trend
    test: permutation test of linear regression
    statistic: R2 = 0.152
    p: 1.4e-3
    n: 103 cells, 15 mice
  expected:
  - quantity: linear model R2
    value: 0.152
    tolerance: 0.0152
  criterion: The respond-versus-ignore t-statistics of fig5b-baseline-predicts-ignore for neurons
    with CCF locations, with the linear and kNN tests of Methods, Analysing relationships with
    space (header, spatial tests). Reproduced when the linear p < 0.05, the fitted gradient puts
    higher activity before ignored cues ventrally, and R2 is within tolerance; partially
    reproduced when the first two hold and R2 does not. The kNN R2 (0.0557) depends on the fold
    assignment, whose seed the paper does not give, so it is reported and not judged.
  depends_on:
  - fig5b-baseline-predicts-ignore
- id: fig5d-ignore-on-anatomy-axes
  datasets:
  - "001950"
  statement: Respond-versus-ignore t-statistics vary along the primary spatial axes of axonal
    projections and of gene expression (r = 0.36 for each).
  source: Fig. 5d; Results, LC-NE activity during action-outcome learning, paragraph 7
  quote: Respond versus ignore t -statistics projected onto the primary spatial axes from axonal
    projections and gene expression
  data: with_inputs
  statistics:
  - about: axonal projection (retrograde tracing) axis
    test: Pearson correlation
    statistic: r = 0.36
    p: 2.0e-4
  - about: gene expression (MERFISH) axis
    test: Pearson correlation
    statistic: r = 0.36
    p: 2.2e-4
  expected:
  - quantity: r along the projection axis
    value: 0.36
    tolerance: 0.036
  - quantity: r along the gene expression axis
    value: 0.36
    tolerance: 0.036
  criterion: Each neuron's CCF coordinate projected on the unit axis by dot product and correlated
    (Pearson) with its t-statistic (Methods, Relating behavioural features to spatial axes). The
    axes come from outside the dataset, by LDA on retrograde labels and CCA on MERFISH genes. The
    code prints them (F_spatial-axis-comparison.ipynb, order ML, AP, DV) as [0.024, 0.332, 0.943]
    for the projection axis and [-0.248, 0.499, 0.830] for the expression axis, and subtracts a
    constant from the coordinates, which does not change r. Reproduced when both r are positive
    with p < 0.05 and within tolerance.
  depends_on:
  - fig5b-baseline-predicts-ignore
  - projection-and-expression-axes
- id: fig5g-switch-dorsal
  datasets:
  - "001950"
  statement: Neurons with higher activity in the 500 ms after the go cue on switch than on stay
    choices lie more dorsal in LC (114 cells, 15 mice; linear model R2 = 0.168).
  source: Fig. 5g; Results, LC-NE activity during action-outcome learning, paragraph 8
  quote: Neurons with higher activity during switch versus stay choices (magenta) were located
    more in dorsal than ventral LC (114 cells, 15 mice
  statistics:
  - about: kNN cross-validated spatial predictability
    test: permutation test
    statistic: R2 = -4.96e-2
    p: 0.15
    n: 114 cells, 15 mice
  - about: linear spatial trend
    test: permutation test of linear regression
    statistic: R2 = 0.168
    p: 3.0e-4
    n: 114 cells, 15 mice
  expected:
  - quantity: linear model R2
    value: 0.168
    tolerance: 0.0168
  criterion: Per neuron, OLS of the rate 0.01 to 0.5 s after the go cue on switch against stay over
    responded trials, with the drift regressor (Methods, Linear regression models of spike rates).
    The code (response_tstats_generation.py) adds choice side and its interaction with switch, the
    variant. Open method, a switch is defined (a) against the immediately preceding trial (this
    regression's code); (b) against the preceding responded trial (the code of Fig. 5f and of the
    photometry). Spatial tests as in fig5c-ignore-ventral. Reproduced when the linear p < 0.05 with
    switch-preferring neurons dorsal and R2 is within tolerance; partially reproduced when the
    first two hold and R2 does not. The kNN result, not significant in the paper, is reported.
- id: fig5h-switch-on-anatomy-axes
  datasets:
  - "001950"
  statement: Switch-versus-stay t-statistics vary along the primary spatial axes of axonal
    projections (r = 0.37) and gene expression (r = 0.35).
  source: Fig. 5h; Results, LC-NE activity during action-outcome learning, paragraph 8
  quote: Switch versus stay t -statistics projected onto the primary spatial axes from axonal
    projections and gene expression
  data: with_inputs
  statistics:
  - about: axonal projection (retrograde tracing) axis
    test: Pearson correlation
    statistic: r = 0.37
    p: 4.4e-5
  - about: gene expression (MERFISH) axis
    test: Pearson correlation
    statistic: r = 0.35
    p: 1.3e-4
  expected:
  - quantity: r along the projection axis
    value: 0.37
    tolerance: 0.037
  - quantity: r along the gene expression axis
    value: 0.35
    tolerance: 0.035
  criterion: As fig5d-ignore-on-anatomy-axes, with the same two outside axes, on the t-statistics of
    fig5g-switch-dorsal under each of its readings. Reproduced when both r are positive with p <
    0.05 and within tolerance.
  depends_on:
  - fig5g-switch-dorsal
  - projection-and-expression-axes
# Engagement and choice, cortical input (001950).
- id: fig5k-cortical-input-switch
  datasets:
  - "001950"
  statement: LC-NE axonal fluorescence in prelimbic cortex and spiking of LC-NE neurons projecting
    to cortex are higher on switch than on stay choices.
  source: Results, LC-NE activity during action-outcome learning, paragraph 9; Fig. 5j,k
  quote: LC-NE axonal fluorescence changes in PL and single-neuron spiking projecting to frontal
    cortex were significantly higher during switch versus stay choices (Fig. 5j,k , Fisher’s exact
    test, P = 7.8 × 10 −5 ).
  statistics:
  - test: Fisher's exact test
    p: 7.8e-5
  criterion: Photometry sessions in PL whose go-cue increase exceeds 0.5 z-scored dF/F (Methods;
    photometry_combine.py). Per session, OLS of dF/F in the 0.75 s after the go cue on switch
    against stay with the isosbestic signal (Methods, Linear regression models of axonal GCaMP);
    the code (photometry_generation.py) uses outcome and no isosbestic signal, the variant, and
    defines a switch against the preceding responded trial. Neurons as in fig5g-switch-dorsal.
    Fisher's exact test on counts of positive and non-positive switch t-statistics. Open method,
    the groups the paper's P compares, with readings (a) photometry sessions against all 241
    neurons (F_ephys_behavior_action&outcome.ipynb cell 61); (b) neurons identified as projecting
    to cortex against the other neurons (cell 57); (c) sessions and cortex-projecting neurons
    pooled against the others. Reproduced when the positive share is above one half for the
    sessions and for the cortex-projecting neurons and p < 0.05 with the larger share in the
    cortical group. The Methods' two-proportion z-test and label permutation are variants.
  depends_on:
  - fig5g-switch-dorsal
- id: figs17i-baseline-axons-vs-spiking
  datasets:
  - "001950"
  statement: Before go cues, axonal fluorescence in cortex differs from single-neuron spiking in
    how it relates to responding, while cortex-projecting neurons do not differ significantly from
    the population of single neurons.
  source: ED Fig. 14i
  quote: Axonal fluorescence vs. single-neuron spiking, Fisher’s exact test with permutation,
    \(p=4.2\times {10}^{-4}\) . Single neurons projecting to cortex compared to the population of
    single neurons, Welch test with permutation, \(p=6.7\times {10}^{-2}\) ; Fisher’s exact test
    with permutation, \(p=8.8\times {10}^{-2}\) .
  statistics:
  - about: photometry sessions against single neurons, sign of respond-versus-ignore t-statistics
    test: Fisher's exact test with permutation
    p: 4.2e-4
  - about: cortex-projecting neurons against the population, t-statistics
    test: Welch test with permutation
    p: 6.7e-2
  - about: cortex-projecting neurons against the population, sign of t-statistics
    test: Fisher's exact test with permutation
    p: 8.8e-2
  criterion: Respond-versus-ignore t-statistics over the 2 s before the go cue, for neurons
    (fig5b-baseline-predicts-ignore) and for photometry sessions that pass the threshold of
    fig5k-cortical-input-switch (with the isosbestic signal in the Methods, without it in the code,
    the variant). Sessions are compared with all neurons, and cortex-projecting neurons with the
    other neurons (F_ephys_behavior_action&outcome.ipynb cells 61 and 57), by Fisher's exact test on
    positive against non-positive counts and by a two-sided Welch test, each with 5,000 label
    permutations (legend; Methods, Comparison between single-neuron activity and axonal GCaMP).
    Reproduced when sessions against neurons gives p < 0.05 and, for the absence, cortex-projecting
    against other neurons gives p >= 0.05 in both of the paper's tests. Partially reproduced when
    only one half holds. Effect sizes are reported.
  depends_on:
  - fig5b-baseline-predicts-ignore
# Outcome, spiking (001950).
- id: fig6-outcome-responsive-fraction
  datasets:
  - "001950"
  statement: 76.8% of LC-NE neurons had significant regressions of outcome-period activity.
  source: Results, Frontal cortex LC-NE activity correlates with RPE, paragraph 1; Fig. 6a; ED Fig.
    12c
  quote: Across the population, LC-NE neurons showed varied responses to the reward or its absence
    (76.8% cells with significant regressions
  expected:
  - quantity: neurons with significant outcome regressions
    value: 76.8
    tolerance: 7.68
    unit: percent
  criterion: Per neuron, regression of spike counts on outcome, choice side, their interaction and
    chosen value Q, with the drift regressor, in a reward and in a no-reward window, keeping the
    window with the larger absolute t of outcome (Methods, Linear regression models of spike
    rates). In the code (beh_combined_outcome_generation.py) counts are z-scored and the windows are
    1.5 s wide, centred at outcome time plus the lags in auc_windows.json (Neuropixels 0.736 and
    1.782 s, tetrodes 1.274 and 0.996 s). Q as in fig6c-choice-change-rpe. The 76.8% is not computed
    in the code. Readings of the number, over the 241 neurons (a) outcome coefficient p < 0.05 in
    the kept window; (b) the same in either window; (c) whole-model F-test p < 0.05. Reproduced
    when the fraction is within tolerance under one reading.
- id: fig6a-outcome-space
  datasets:
  - "001950"
  statement: Neurons excited by reward lie more dorsal and anterior in LC than neurons excited by
    no reward; their distribution in space is nonuniform (p = 3.0e-4).
  source: Fig. 6a; Results, Frontal cortex LC-NE activity correlates with RPE, paragraph 2
  quote: Neurons excited by reward (cyan) or no reward (pink) were distributed nonuniformly in
    space ( P = 3.0 × 10 −4 ). ... Neurons with increased activity in response to reward tended to
    lie more dorsal and anterior in LC than neurons with increased activity in response to no
    reward
  statistics:
  - about: spatial distribution of outcome t-statistics
    test: not named
    p: 3.0e-4
  criterion: The outcome t-statistics of fig6-outcome-responsive-fraction for neurons with CCF
    locations, tested as in fig5c-ignore-ventral. The code (F_ephys_behavior_action&outcome.ipynb)
    runs the linear and the kNN test on this feature, and neither it nor the paper says which gives
    P = 3.0 x 10^-4. Readings of the number (a) linear; (b) kNN. Reproduced when one of them gives p
    < 0.05 and the linear gradient has its dorsal and its anterior component towards positive
    (reward-excited) t-statistics; partially reproduced when only the dorsal component agrees.
  depends_on:
  - fig6-outcome-responsive-fraction
- id: figs18d-outcome-not-on-anatomy-axes
  datasets:
  - "001950"
  statement: Reward-versus-no-reward t-statistics are not correlated with neuron position along the
    primary axes of gene expression and axonal projection (r = 0.05 and 0.09).
  source: ED Fig. 15d
  inferred: The legend gives r = 0.05, p = 0.61 and r = 0.09, p = 0.32 without stating the absence
    in words; the statement is read from those values. That the two axes are the gene expression
    and the projection axis comes from the code.
  data: with_inputs
  statistics:
  - about: first panel
    test: Pearson correlation
    statistic: r = 0.05
    p: 0.61
  - about: second panel
    test: Pearson correlation
    statistic: r = 0.09
    p: 0.32
  criterion: A claim of absence, judged on the paper's test, the Pearson correlation of outcome
    t-statistics (fig6-outcome-responsive-fraction) with position along each axis, at p < 0.05.
    The two axes are those of fig5d-ignore-on-anatomy-axes (F_spatial-axis-comparison.ipynb cell
    33); which r belongs to which is not stated and does not affect the outcome. Reproduced when
    neither correlation reaches p < 0.05. Both r are reported.
  depends_on:
  - fig6-outcome-responsive-fraction
  - projection-and-expression-axes
- id: fig6f-outcome-angles-nonuniform
  datasets:
  - "001950"
  statement: The angles of the outcome and chosen-value coefficients cluster across LC-NE neurons
    (Rayleigh z = 19.53), with some neurons following RPE and others excited by lack of reward.
  source: Fig. 6e,f; Results, Frontal cortex LC-NE activity correlates with RPE, paragraph 2
  quote: Polar histogram of coefficients from regressions in e shows a nonuniform distribution of
    activity (Rayleigh test, z = 19.53, P = 2.3 × 10 −9 ).
  statistics:
  - test: Rayleigh test
    statistic: z = 19.53
    p: 2.3e-9
  expected:
  - quantity: Rayleigh z
    value: 19.53
    tolerance: 1.953
  criterion: Angle arctan2(chosen-value coefficient, outcome coefficient) per neuron from the
    regressions of fig6-outcome-responsive-fraction, over the 241 neurons, with a Rayleigh test
    (Methods; F_ephys_behavior_action&outcome.ipynb cell 55). Reproduced when p < 0.05 and z is
    within tolerance; partially reproduced when p < 0.05 and z is not.
  depends_on:
  - fig6-outcome-responsive-fraction
- id: fig6f-cortex-projecting-rpe-biased
  datasets:
  - "001950"
  statement: LC-NE neurons identified as projecting to isocortex are biased towards RPE coding
    (Watson-Wheeler W = 0.04, permutation p = 0.01).
  source: Fig. 6e,f
  quote: Purple, neurons projecting to isocortex are RPE-biased (Watson–Wheeler test, W = 0.04,
    permutation P = 0.01).
  statistics:
  - test: Watson-Wheeler test, permutation
    statistic: W = 0.04
    p: 0.01
  criterion: Angles of fig6f-outcome-angles-nonuniform for cortex-projecting neurons (antidromic
    stimulation and collision tests, Methods) against the remaining neurons
    (F_ephys_behavior_action&outcome.ipynb cell 55), by the rank-based Mardia-Watson-Wheeler
    statistic with 5,000 label permutations (Methods, Circular distribution comparison).
    Reproduced when p < 0.05 and the mean angle of the cortex-projecting neurons is closer than
    that of the others to the RPE direction (positive outcome, negative chosen value). W and the
    number of neurons are reported.
  depends_on:
  - fig6f-outcome-angles-nonuniform
- id: fig6g-rpe-vs-no-reward-populations
  datasets:
  - "001950"
  statement: Averaged over each population, neurons excited by reward are modulated by RPE, and
    neurons excited by no reward respond to lack of reward.
  source: Fig. 6g; Results, Frontal cortex LC-NE activity correlates with RPE, paragraph 2
  quote: Average responses of neurons of each population showed modulation by RPE or lack of reward
    (Fig. 6g ).
  criterion: The paper gives no test. As in the code (F_ephys_behavior_action&outcome.ipynb cells 68
    to 74), neurons are split by the sign of the outcome t-statistic (the Methods define the
    response sign by auROC above or below 0.5, the main reading), trials into six RPE bins, three
    of equal width on each side of zero, and rates in the 1.5 s outcome window are z-scored across
    bins and averaged over neurons. Reproduced when, in the reward-excited group, the mean rate
    rises with RPE over the six bins (Spearman rho above zero, p < 0.05), and in the
    no-reward-excited group the mean over the negative bins exceeds that over the positive bins
    (paired t-test across neurons, p < 0.05). Both rules are standard choices. The slope of the
    second group within unrewarded trials is reported.
  depends_on:
  - fig6-outcome-responsive-fraction
- id: fig6h-opposing-behavior
  datasets:
  - "001950"
  statement: Neurons that correlate with RPE and neurons excited by lack of reward have opposing
    correlations with choice behaviour on subsequent trials.
  source: Fig. 6h; Results, Frontal cortex LC-NE activity correlates with RPE, paragraph 2
  quote: Neurons that correlated with RPE or lack of reward had opposing correlations with choice
    behaviour on subsequent trials (Fig. 6h ).
  criterion: The paper gives no test. As in the code (F_ephys_behavior_action&outcome.ipynb cells 76
    to 82), the groups are neurons with outcome p < 0.05 and a positive or a negative
    t-statistic, trials are put in eight quantile bins of the rate in the 1.5 s outcome window, and
    the change of choice likelihood (fig6c-choice-change-rpe) is averaged per bin and over neurons.
    Reproduced when the group curves have opposite slopes, positive for the reward-excited group as
    the legend says ("Higher activity of neurons excited by reward correlated with larger change in
    choice likelihood"), and the per-neuron slopes differ between groups (Welch t-test p < 0.05,
    standard choice).
  depends_on:
  - fig6-outcome-responsive-fraction
  - fig6c-choice-change-rpe
# Outcome, cortical input (001950).
- id: fig6i-axons-rpe
  datasets:
  - "001950"
  statement: LC-NE axonal activity in prelimbic cortex after the choice outcome correlates with
    RPE, with regression angles that differ from those of the single-neuron population
    (Watson-Wheeler W = 0.1; 67 sessions, 7 mice).
  source: Fig. 6i-l; Results, Frontal cortex LC-NE activity correlates with RPE, paragraph 3
  quote: LC-NE axonal activity in frontal cortex 1.5 s after choice outcome correlated with RPE
    (Fig. 6i–l ).
  statistics:
  - about: axonal angles against single-neuron angles
    test: Watson-Wheeler test, permutation
    statistic: W = 0.1
    p: 2.0e-4
    n: 67 sessions, 7 mice, against 241 neurons
  criterion: Per photometry session that passes the threshold of fig5k-cortical-input-switch, OLS of
    dF/F on outcome, choice side, their interaction, chosen value and the isosbestic signal
    (Methods, Linear regression models of axonal GCaMP; the same in photometry_generation.py). Open
    method, the 2 s window (a) starts at the outcome (Methods); (b) is the code's, aligned to the
    choice time with its centre at least 0.7 s later; (c) is centred 1.5 s after the outcome
    (Results). Angles as in fig6f-outcome-angles-nonuniform; sessions against all 241 neurons with
    5,000 permutations (code). Reproduced when the mean outcome coefficient over sessions is
    positive and the mean chosen-value coefficient negative, and the comparison of angles gives p
    < 0.05. Means per mouse, as Fig. 6j shows them, are reported.
  depends_on:
  - fig6f-outcome-angles-nonuniform
- id: fig6j-cortical-input-more-positive
  datasets:
  - "001950"
  statement: Outcome-period regressions of cortex-projecting neurons and of axonal fluorescence are
    more positive than those of the population of single neurons (Fisher's exact test).
  source: Results, Frontal cortex LC-NE activity correlates with RPE, paragraph 3; Fig. 6j,k
  quote: Regression t -statistics (Fig. 6j ) and coefficients (Fig. 6k ) were more positive than the
    population of single neurons (Fisher’s exact test, P = 5.7 × 10 −3 ) and consistent with
    modulation by RPE.
  statistics:
  - test: Fisher's exact test
    p: 5.7e-3
  criterion: Fisher's exact test on counts of positive and non-positive t-statistics
    (fig6-outcome-responsive-fraction for neurons, fig6i-axons-rpe for sessions). The code has no
    such test for the outcome period, and the paper does not name the t-statistic; the outcome one
    is taken, since "consistent with modulation by RPE" asks for a positive outcome and a negative
    chosen-value coefficient, and the chosen-value counts are reported. Open method, the groups,
    with readings (a) photometry sessions against all neurons; (b) cortex-projecting neurons
    against the other neurons; (c) sessions and cortex-projecting neurons pooled against the
    others. Reproduced when the cortical group has the larger positive share with p < 0.05. The
    Methods' two-proportion z-test and label permutation are variants.
  depends_on:
  - fig6i-axons-rpe
# Waveforms, spike correlations, pupil (001950).
- id: figs14-waveform-space
  datasets:
  - "001950"
  statement: Dorsal LC-NE neurons have more symmetric extracellular spike waveforms and longer
    peak-to-trough times than ventral neurons, and the waveform features are spatially organized.
  source: Results, LC-NE activity during action-outcome learning, paragraph 4; ED Fig. 11b-d
  quote: dorsal LC-NE neurons tended to have more symmetric spike waveforms and longer
    peak-to-trough times than ventral LC-NE neurons
  statistics:
  - about: post-trough slope, kNN
    test: kNN cross-validated permutation test
    p: 0.59
  - about: post-trough slope, linear model
    test: permutation test of linear regression
    p: 4.0e-3
  - about: slope symmetry, kNN
    test: kNN cross-validated permutation test
    p: 5.0e-4
  - about: slope symmetry, linear model
    test: permutation test of linear regression
    p: 5.0e-4
  - about: waveform PC1, kNN
    test: kNN cross-validated permutation test
    p: 0.014
  - about: waveform PC1, linear model
    test: permutation test of linear regression
    p: 2.0e-4
  criterion: Waveforms as in Methods, Spike waveform extraction, for optotagged units with ISI
    violation ratio below 0.5, peak below -50 uV and Neuropixels 2.0 probes (waveform_all.json,
    F_waveform_space.ipynb; tetrode units only in ED Fig. 11g to i). If the dataset holds only mean
    waveforms, these are used and the difference is a deviation. Spatial tests as in
    fig5c-ignore-ventral with k = 30. Reproduced when slope symmetry and PC1 both have a linear p
    < 0.05 with more symmetric waveforms dorsally, and peak-to-trough time rises dorsally (sign of
    the fitted dorsal-ventral slope; the paper prints no test for it). The kNN and post-trough slope
    results are reported.
- id: ed15c-waveform-axis-vs-gene-and-projection
  datasets:
  - "001950"
  statement: Spatial variation of extracellular waveforms mirrors that of axonal projections and
    gene expression, while the primary axis of the waveforms differs from that of gene expression
    (chi-squared(2) = 7.52).
  source: Results, LC-NE activity during action-outcome learning, paragraph 4; ED Fig. 15a-c
  quote: Variation in extracellular action potential waveforms mirrored spatial variation in axonal
    projections and gene expression (Extended Data Fig. 11 ) ... \({\chi }_{2}^{2}=7.52\) ,
    \(p=2.32\times {10}^{-2}\) ; \({\chi }_{2}^{2}=2.46\) , \(2.91\times {10}^{-2}\)
  data: with_inputs
  statistics:
  - about: first comparison, waveform against gene expression axis by the code's order
    test: bootstrapped Mahalanobis test of axis difference
    statistic: chi-squared(2) = 7.52
    p: 2.32e-2
  - about: second comparison, waveform against projection axis by the code's order; the printed p
      does not fit the statistic
    test: bootstrapped Mahalanobis test of axis difference
    statistic: chi-squared(2) = 2.46
    p: 2.91e-2
  criterion: The waveform axis by CCA of waveform features on CCF position, its bootstrap (5,000
    iterations in the Methods, 2,000 in the code) and the comparison of two axes as in
    projection-and-expression-axes (Methods; F_spatial-axis-comparison.ipynb). The expression and
    projection axes and their bootstrap samples come from outside the dataset. The legend does not
    name the pairs; the code's order is waveform against expression, waveform against projection,
    expression against projection. Reproduced when the waveform axis has its largest component
    dorsal-ventral and its comparison with the expression axis gives p < 0.05. The comparison with
    the projection axis is reported and not judged, because its printed statistic and p disagree
    (about 0.29 for chi-squared(2) = 2.46).
  depends_on:
  - figs14-waveform-space
  - projection-and-expression-axes
- id: figs15q-spontaneous-vs-task-licks
  datasets:
  - "001950"
  statement: LC-NE peak spike rates around spontaneous licks correlate with those around in-trial
    licks across neurons (r = 0.49).
  source: ED Fig. 12q
  quote: Peak spike rate around spontaneous vs. in-trial licks ( \(r=0.49\) , \(p < 0.001\) ).
  statistics:
  - test: Pearson correlation (from the code; the legend does not name it)
    statistic: r = 0.49
    p: 0.001
    p_relation: "<"
  expected:
  - quantity: Pearson r across neurons
    value: 0.49
    tolerance: 0.049
  criterion: Lick bouts separated by more than 0.5 s (Methods, Lick bout detection). The rest is
    the code's (F_spont_choice_lick_neuron.ipynb), as the Methods are silent. In-trial bouts start
    0 to 1.5 s after a go cue; rates in 0.2 s bins stepped by 0.05 s; the peak is taken from -1 to
    0.5 s around bout start; Pearson across neurons. Reproduced when r is positive with p < 0.001
    and within tolerance; partially reproduced when positive with p < 0.05.
- id: figs15t-crosscorrelogram-outcome-axis
  datasets:
  - "001950"
  statement: The first PC of cross-correlograms between simultaneously recorded LC-NE neurons
    varies along the spatial axis of outcome responses (and of waveforms), but not of
    respond-versus-ignore or switch-versus-stay.
  source: ED Fig. 12t
  quote: 'Spatial analysis shows PC1 of cross-correlogram changes along axes of outcome, but not
    other task responses (kNN cross-validation bootstrapped \(p\) -values: waveform: 0.0025,
    respond vs. ignore: 0.146, switch vs. stay: 0.291, reward vs. no reward: 0.0005).'
  statistics:
  - about: waveform axis
    test: kNN cross-validation, bootstrapped
    p: 0.0025
  - about: respond-versus-ignore axis
    test: kNN cross-validation, bootstrapped
    p: 0.146
  - about: switch-versus-stay axis
    test: kNN cross-validation, bootstrapped
    p: 0.291
  - about: reward-versus-no-reward axis
    test: kNN cross-validation, bootstrapped
    p: 0.0005
  criterion: Methods, Spike count cross-correlations, with details from the code
    (F_cross_correlation.ipynb). Pairs of units recorded together for at least 1,000 s (426 pairs),
    tetrode sessions left out of the spatial test; the long-timescale correlogram without trial
    periods, each lag z-scored, mirrored copies appended, then PCA. A pair is placed at the mean CCF
    position of its two neurons, projected on the linear-trend axis of each feature. Then kNN
    regression of PC1 on that projection (k = 30, 5 folds, 2,000 permutations). Reproduced when the
    outcome axis gives p < 0.05 and, for the absence, respond-versus-ignore and switch-versus-stay
    give p >= 0.05 in this test. The waveform axis is reported.
  depends_on:
  - fig6a-outcome-space
  - fig5c-ignore-ventral
  - fig5g-switch-dorsal
- id: figs16-pupil-spiking
  datasets:
  - "001950"
  statement: LC-NE spiking correlates with pupil size; pupil autocorrelation decays with a time
    constant of 3.37 +- 1.03 s.
  source: ED Fig. 13, title and panels d and j; Methods, Pupil auto-correlogram
  quote: τ had a mean of 3.37 and s.d. of 1.03. ... LC-NE neuron spiking correlates with pupil size.
  expected:
  - quantity: pupil autocorrelation time constant, mean (tolerance is the s.d.)
    value: 3.37
    tolerance: 1.03
    unit: s
  criterion: Exponential fit, A exp(-t/tau) + C, to the autocorrelogram of pupil diameter over the
    whole session, computed with a 0.5 s sliding window and without periods of poor time alignment
    or edge detection (Methods, Pupil auto-correlogram). Readings of the number, the mean over (a)
    sessions, as the legend says; (b) recorded units, each carrying its session's pupil trace, as in
    F_pupil_beh_ephys.ipynb (106 entries). For spiking, per neuron, Pearson correlation over trials
    of spike rate and pupil diameter in the 1 s before the go cue (Methods, Pupil correlation with
    neuron activity). The paper gives no population test. Reproduced when the mean tau is within
    tolerance and more neurons have a significant positive than a significant negative correlation
    (binomial test p < 0.05, standard choice).
EOF
python tools/claims_check.py claims/su-2026.yaml paper/10.1038-s41586-026-11026-0.txt; echo "exit $?"
grep -nP '\x{2014}|\brather\b' -i claims/su-2026.yaml
python - <<'E'
import yaml
d=yaml.safe_load(open('claims/su-2026.yaml'));C=d['claims'];ids=[c['id'] for c in C]
assert len(ids)==len(set(ids))
print('bad deps',[(c['id'],x) for c in C for x in c.get('depends_on',[]) if x not in ids])
print(len(C),*[(k,sum(k in c for c in C)) for k in('quote','inferred','statistics','expected','criterion','datasets')])
from collections import Counter
print(Counter((c.get('data','dataset'),tuple(c.get('datasets',[]))) for c in C))
old=set()
for f in('001893','001950'): old|={c['id'] for c in yaml.safe_load(open(f'claims/su-2026/{f}.yaml'))['claims']}
print('new',[i for i in ids if i not in old]);print('dropped',sorted(old-set(ids)))
E
git status --short claims
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  python - <<'E'
import re
t=open('paper/10.1038-s41586-026-11026-0.txt').read()
for a in (r'p=1.54\times {10}^{-10}',r'p=4.2\times {10}^{-4}',r'p=6.7\times {10}^{-2}',r'p=8.8\times {10}^{-2}',r'p=2.32\times {10}^{-2}',r'2.91\times {10}^{-2}'): print(a,t.count(a))
for a in ('Lick bout detection','consecutive cue','No-go','no-go cue','GCaMP measurements were','Comparison between single'):
    for m in list(re.finditer(a,t))[:2]: print('>>',a,m.start(),t[max(0,m.start()-200):m.start()+650].replace('\n',' '),'\n')
p='claims/su-2026.yaml';s=open(p).read()
s=s.replace("    n: 67 sessions, 7 mice, against 241 neurons\n","    n: 67 sessions, 7 mice\n")
s=s.replace("(6) ED Fig. 9h and 9i, from the same sessions by the text, have","(6) ED Fig. 9h and 9i, both over sessions, have")
s=s.replace("the code prints both, as the bootstrap and the\n# chi-squared p.","the code gives a bootstrap and\n# a chi-squared p, close to these two.")
open(p,'w').write(s)
E
sed -n '/^def load_licks_video/,/^def /p' $(grep -rl "def load_licks_video" $TMPDIR/code/aind-beh-ephys-analysis --include=*.py | head -1) | grep -n "inter_train\|interval" | head
grep -rn "video=\|inter_train_interval=" $TMPDIR/code/aind-beh-ephys-analysis --include=*.py | head
python tools/claims_check.py claims/su-2026.yaml paper/10.1038-s41586-026-11026-0.txt | tail -1; awk 'length>102' claims/su-2026.yaml | head; git status --short claims
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  python - <<'E'
p='claims/su-2026.yaml';s=open(p).read()
s=s.replace("# a chi-squared p, close to these two. (2) ED Fig. 15c prints 2.91 x 10^-2 beside a chi-squared(2) of 2.46, which has a\n# p of about 0.29; a misprint is likely.","# a chi-squared p, close to these two. (2) ED Fig. 15c prints 2.91 x 10^-2 beside a\n# chi-squared(2) of 2.46, which has a p of about 0.29; a misprint is likely.")
open(p,'w').write(s)
E
python tools/claims_check.py claims/su-2026.yaml paper/10.1038-s41586-026-11026-0.txt | tail -1; sed -n 128,146p claims/su-2026.yaml; grep -niP '\x{2014}|\brather\b' claims/su-2026.yaml; git status --short claims
```

Result: not kept, because it reads the paper's text.

**Agent**

I've written `claims/su-2026.yaml`: 51 claims across both datasets, and every quote matches the paper. `claims_check.py` still exits non-zero. It flags six p-values in ED (Extended Data) Fig. 9h, 14i and 15c because they are printed in LaTeX form, such as `4.2\times {10}^{-4}`. I confirmed all six by reading the text.

## Text and code read
- **Paper:** the version of record, with main text, Methods and all figure and ED legends.
- **Supplement:** Supplementary Tables 1–3 (injection details, model priors) are not in the stored text. No result rests on them.
- **Code:** the paper's linked repositories. The commits are in the file's opening comment.

## Claims

| | Count |
|---|---|
| Total | 51 |
| With a quote / `inferred` | 50 / 1 (ED Fig. 15d) |
| With statistics | 27 |
| With expected values | 24 |
| With a criterion | 51 |
| Resting on `001893` | 6 (one uses transcriptomes held at NeMO) |
| Resting on `001950` | 31 (four need anatomy or gene expression axes from outside) |
| In neither dataset (`elsewhere`) | 14 |

- **Ids:** 48 are reused and 3 are new: `cortical-innervation-by-distance`, `ed9h-spontaneous-lick-preference` and `ed15c-waveform-axis-vs-gene-and-projection`. The opening comment maps the merged ids.
- **Changed values:** the old `001950` file was read from the preprint, so many of its numbers differ from the ones here.
- **Link claims:** I left out `patchseq-transcriptome-link` and `tau-table-link`. They rest on dataset files, so the author would need to add them again.

## Details left open, with the readings named
- **Trials and intervals:** which sessions count, whether ignored cues count, whether the interruption cut applies, and whether no-go cues end an interval.
- **Fig. 4c:** the R² measure (McFadden, Cox and Snell, or squared correlation), and which curve or parameter the 1.50 describes.
- **Fig. 4h:** 241 or 274 neurons; the printed r and p fit 274.
- **ED Fig. 9h:** which sessions are used (259 or all).
- **Fig. 5b:** the denominator of 46.5% (neurons with a coefficient, or all 241).
- **Fig. 5g,h:** whether a switch is judged against the previous trial or the previous responded trial.
- **Fig. 5k and 6j:** which groups the Fisher tests compare (axon sessions, cortex-projecting neurons, or both pooled). The outcome-period test is not in the code.
- **Fig. 6 (main text):** what counts as significant in the 76.8% (outcome coefficient in the kept window, in either window, or the whole model).
- **Fig. 6a:** whether the linear or the kNN test gives P = 3.0 × 10⁻⁴.
- **Fig. 6c:** whether the rank correlation is over trials, per-session bins or session-averaged bins.
- **Fig. 6i:** where the 2 s window sits.
- **Pupil time constant:** averaged over sessions or over units.
- **Anatomy and expression:** how noradrenergic identity was confirmed, which regions the axon density comparison covers, and the form of the ANCOVA.

Where the Methods and the code disagree, the Methods are the main reading and the code is the variant.

## Missing from the paper
- **No test reported:** several findings have none, including Fig. 2c, 2e, 2f, 5e, 6g and 6h. Their decision rules are marked as standard choices.
- **Likely misprint:** ED Fig. 15c gives p = 2.91 × 10⁻² for χ²(2) = 2.46, which should be about 0.29. That comparison is reported but not judged.
- **Other inconsistencies:** these are listed in the opening comment.

## End of run

83 turns, 13 minutes, $9.76 at API prices, result: success.
