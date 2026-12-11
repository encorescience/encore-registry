# millman-2020 · author-revise-1 · run 48696185862

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; ls entries/millman-2020 transcripts/millman-2020; cat transcripts/millman-2020/verifier-1-report.md
```

```
Fri Dec 11 02:20:44 UTC 2026
LICENSE
LICENSE-data
README.md
attempts
bunfig.toml
claims
docs
entries
executed
n-desk.png
n-phone.png
n-phone2.png
node_modules
ov-papers-rows.png
package-lock.json
package.json
paper
papers
pnpm-lock.yaml
[... 89 more lines not kept]
```

**Agent calls Bash**

```bash
cat docs/protocol.md | head -c 60000 | wc -c; grep -n "^#" docs/protocol.md
```

```
50016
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
[... 2 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 199,
 "limit": 480
}
```

```
199	## Author
200	
201	The workflow puts the paper under `paper/`, as for the reader. Read it to
202	understand the claims, their data and their figures. The claims file still
203	decides what is tested: do not change a claim's statement, expected values or
204	criterion. A method detail the claims file lacks is taken from the paper
205	(step 6).
206	
207	**Time.** An author run is stopped five hours after it starts, and whatever
208	is not recorded by then is lost. The prompt says when the run started and the
209	time by which to finish. Check the clock (`date -u`) between steps. When that
210	time comes, stop analysing and finish: record each claim not yet tested as
211	blocked, `too_large` where the computation is what stopped it, saying how far
212	it got, then write the attempt record and run the entry's checks. A record
213	with some claims blocked for time is worth more than a run that is cut off.
214	
215	### 1. Establish what can be tested
216	
217	Do this before any analysis.
218	
[... 460 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 1,
 "limit": 42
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
[... 22 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 766
}
```

```
766	## Verifier
767	
768	Be skeptical. Do not assume the analysis is right.
769	
770	### Round 1: without the author's conclusions
771	
772	1. Read the notebook, the helper module and the claims file. The paper is
773	   under `paper/`; the claims file decides what is tested and how, and a place
774	   where it misreads the paper is reported, not corrected.
775	2. Check the code: that every number derives from the loaded data; that
776	   every method choice is the one the claim's criterion gives or, for a
777	   detail the criterion lacks, the one the passage cited in the notebook or
778	   the helper gives, and none is the author's own unless stated as an
779	   assumption; that
780	   a detail the paper leaves open, where it could change the outcome, was
781	   run under every reading the paper allows; that each assumption is
782	   stated and reasonable, given the paper, the
783	   methods it cites, the code it links and the field's practice (an
784	   unreasonable one is a problem that affects a conclusion, and the author
785	   revises it); that selection, conditions and analysis windows follow the
[... 35 more lines not kept]
```

**Agent calls Bash**

```bash
ls attempts | grep millman; wc -l attempts/millman-2020-02.yaml entries/millman-2020/*; cat entries/millman-2020/entry.yaml; ls executed/millman-2020; cat transcripts/millman-2020/author-report.md
```

```
millman-2020-02.yaml
   509 attempts/millman-2020-02.yaml
    66 entries/millman-2020/README.md
    26 entries/millman-2020/entry.yaml
   459 entries/millman-2020/millman.py
  2044 entries/millman-2020/reproduce_millman_2020.ipynb
     8 entries/millman-2020/requirements.in
  1137 entries/millman-2020/requirements.lock.txt
    87 entries/millman-2020/ssn.py
   439 entries/millman-2020/ssn_model.ipynb
  4775 total
schema_version: 1
name: millman-2020
type: reproduction
title: VIP interneurons and contrast tuning in mouse V1 (Millman et al. 2020)
description: Tests the findings of Millman et al. (2020) on dandiset 000039, which holds the
  two-photon imaging (events, dF/F and running speed) of the Allen Institute's contrast tuning
  experiments in six Cre lines. It tests responsiveness, the direction bias and contrast preference
  of VIP, SST and pyramidal populations, suppression by contrast, the effect of running, and the
  Poisson GLMs of Figure 4 on the files, and runs the paper's network model for Figure 5.
[... 89 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/millman-2020-02.yaml
```

```
<persisted-output>
Output too large (31.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e73f86e3-4c44-4885-a296-84635723cca1/tool-results/bw0lbquvp.txt

Preview (first 2KB):
schema_version: 3
id: millman-2020-02
datasets:
- archive: dandi
  id: 000039
  version: 0.230223.1216
  doi: 10.48324/dandi.000039/0.230223.1216
  relation: primary
paper: doi:10.7554/elife.55130
date: '2026-12-10'
entry: millman-2020
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 28 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e73f86e3-4c44-4885-a296-84635723cca1/tool-results/bw0lbquvp.txt"
}
```

```
1	schema_version: 3
2	id: millman-2020-02
3	datasets:
4	- archive: dandi
5	  id: 000039
6	  version: 0.230223.1216
7	  doi: 10.48324/dandi.000039/0.230223.1216
8	  relation: primary
9	paper: doi:10.7554/elife.55130
10	date: '2026-12-10'
11	entry: millman-2020
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-5
19	    protocol: pilot-20
20	  runner:
[... 490 more lines not kept]
```

**Agent calls Bash**

```bash
ls claims/ | grep millman; ls questions | grep millman; wc -l claims/millman-2020.yaml
```

```
millman-2020.yaml
598 claims/millman-2020.yaml
```

**Agent calls Read**

```json
{
 "file_path": "claims/millman-2020.yaml"
}
```

```
1	# Claims for Millman, Ocker, Caldejon, Kato, Larkin, Lee, Luviano, Nayan, Nguyen, North, Seid,
2	# White, Lecoq, Reid, Buice & de Vries (2020), eLife 9:e55130, on dandiset 000039.
3	# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-08,
4	# protocol pilot-20 as stated in docs/protocol.md. The writer did not look at the dandiset's data or
5	# files; only its title and description on the archive (as recorded in papers/match/000039.yaml)
6	# were read.
7	#
8	# Text read: the version of record (open access), full text as served by Europe PMC (PMC7591255,
9	# JATS flattened): main text, Materials and methods, all figure and figure supplement legends. The
10	# paper has no separate supplement beyond its figure supplements, whose legends are in the text.
11	# No PDF was available, so values shown only inside figures (the fractions of Figure 2a, 2d and 2e,
12	# the p-values printed on Figure 2e, and the table Figure 1, source data 1) could not be read; no
13	# claim takes an expected value from them.
14	#
15	# Code read. The paper links github.com/AllenInstitute/Contrast_Analysis, archived at Software
16	# Heritage as swh:1:rev:c7ddda11647093e8a0173dbd2a1986ac6239c821 (commit c7ddda1, "added
17	# license"). That commit holds contrast_analysis.py (Figures 1 to 3 as first numbered),
18	# contrast_metrics.py, contrast_running.py, chisq_categorical.py, contrast_utils.py and
19	# SSN_flexible_size.py. The one later commit, 2994d41 (2020-11-25, "updated to python 3.7"), adds
20	# contrast_model_selection.py (Figure 2e fits), contrast_GLM.py (Figure 4), contrast_decoder.py
[... 579 more lines not kept]
```

**Agent calls Bash**

```bash
ls paper; grep -o -i ".\{300\}family-wise.\{300\}" paper/* | head; grep -o ".\{400\}G *( *x.\{600\}" paper/* | head -5
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd paper; grep -o -i ".\{200\}Response significance by stimulus.\{1500\}" *.txt | head -3; echo ----; grep -o -i ".\{100\}Fourier.\{900\}" *.txt | head -3; echo ----; grep -o -i ".\{300\}E-E stability.\{500\}" *.txt | head -8
```

```
----
spect to a spatially homogenous perturbation of the inputs. The stability matrix is, in the spatial Fourier domain, J x , n = g i x W i j G i j ( x , n ) where x is the postsynaptic location in degrees, n is the spatial frequency corresponding to the orientation difference between the presynaptic and postsynaptic cells, g i ( x ) is the postsynaptic gain at its steady-state rate, W is the weight matrix and G i j ( x , n ) is the Fourier transform of the wrapped Gaussian connectivity profile: G x , n = 30 2 π e - 2 n π σ e 2 e - 2 n π σ b 2 e - 2 n π σ b 2 e - 2 n π σ b 2 e - 2 n π σ b 2 e - 2 n π σ e 2 e - 2 n π σ b 2 e - 2 n π σ e 2 e - 2 n π σ b 2 e - 2 n π σ b 2 e - 2 n π σ e 2 e - 2 n π σ b 2 e - 2 n π σ b 2 e - 2 n π σ e 2 e - 2 n π σ b 2 e - 2 n π σ e 2 where σ e = 30 degrees is the projection width for E→E, E→VIP and VIP projections and σ b = 100 degrees is the projection width for the remaining inhibitory projections. If E E s t a b i l i t y = J 00 x , n - 1 is greater than zero, the
----
al neurons receive from other pyramidal neurons, rather than inhibitory neurons, decreases as external input strength increases. This shows the relative dominance of inhibition over excitation in the network. ( g ) The linear stability of the E-E subnetwork shows a transition from non-ISN dynamics (E-E stability < 0) to ISN dynamics (E-E stability > 0) at an external input strength of ~55 for networks with connection weight from VIP to SST neurons below a critical value (W VIP→SST≈ -0.6). Above the critical value, the E-E subnetwork is highly unstable for all external input strengths greater than ~20. ( h ) The firing rates of all four neuron types remain similar below the critical value of W VIP→SST , except VIP neurons which increase substantially with increasing W VIP→SST but remain most active at w
al neurons receive from other pyramidal neurons, rather than inhibitory neurons, decreases as external input strength increases. This shows the relative dominance of in
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat entries/millman-2020/ssn.py; python -c "
import json
nb=json.load(open('executed/millman-2020/ssn_model.ipynb'))
for i,c in enumerate(nb['cells']):
    src=''.join(c['source'])
    print('=== cell',i,c['cell_type'],c.get('metadata',{}).get('tags'))
    print(src)
    for o in c.get('outputs',[]):
        t=o.get('text') or o.get('data',{}).get('text/plain')
        if t: print('--> ', ''.join(t)[:3000])
"
```

```
<persisted-output>
Output too large (30.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e73f86e3-4c44-4885-a296-84635723cca1/tool-results/bhu5fke7s.txt

Preview (first 2KB):
"""Runs of the paper's stabilized supralinear network (SSN) model, Figure 5.

The model is the paper's own code, SSN_flexible_size.py of github.com/AllenInstitute/Contrast_Analysis
at commit 2994d41e793a06b293a0e8fcecd6722ad2fd3585 (claims file, `where`), fetched at that commit and
run unchanged, with two shims: `np.float` and `np.int`, removed from NumPy since the code was
written, are set to the builtins they aliased. Its printing is silenced.

Where parameters come from:
- Inputs 0 to 80 a.u. in steps of 0.1, stimulus directions 0, 30, 60, 90, -60, -30, get_W and
  init_net defaults: code run_main_condition. VIP-to-SST scales 0 to 1.5 in 16 steps: code
  VIP_SST_scale. PV/(PV+SST) ratios 0 to 1 in 21 steps: code PV_SST_ratio, which steps the input by
  0.01; here by 0.1, as run_main_condition and VIP_SST_scale do (a choice for run time; the ratio
  grid, which locates the bifurcation, is the code's).
- E-E stability. The code at this commit plots a stability matrix but holds no function that
  computes it. It is computed here from the Methods (Stabilized supralinear network model): for a
  spatially homogeneous perturbation (n = 0) the E-E element of the linear response matrix is
[... 20 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e73f86e3-4c44-4885-a296-84635723cca1/tool-results/bhu5fke7s.txt"
}
```

```
1	"""Runs of the paper's stabilized supralinear network (SSN) model, Figure 5.
2	
3	The model is the paper's own code, SSN_flexible_size.py of github.com/AllenInstitute/Contrast_Analysis
4	at commit 2994d41e793a06b293a0e8fcecd6722ad2fd3585 (claims file, `where`), fetched at that commit and
5	run unchanged, with two shims: `np.float` and `np.int`, removed from NumPy since the code was
6	written, are set to the builtins they aliased. Its printing is silenced.
7	
8	Where parameters come from:
9	- Inputs 0 to 80 a.u. in steps of 0.1, stimulus directions 0, 30, 60, 90, -60, -30, get_W and
10	  init_net defaults: code run_main_condition. VIP-to-SST scales 0 to 1.5 in 16 steps: code
11	  VIP_SST_scale. PV/(PV+SST) ratios 0 to 1 in 21 steps: code PV_SST_ratio, which steps the input by
12	  0.01; here by 0.1, as run_main_condition and VIP_SST_scale do (a choice for run time; the ratio
13	  grid, which locates the bifurcation, is the code's).
14	- E-E stability. The code at this commit plots a stability matrix but holds no function that
15	  computes it. It is computed here from the Methods (Stabilized supralinear network model): for a
16	  spatially homogeneous perturbation (n = 0) the E-E element of the linear response matrix is
17	  g_E W_EE G_EE(0), with g_E = 2 k I the gain of the rectified quadratic at the steady-state input I
18	  of the 0-degree pyramidal cell, W_EE the code's W[0, 0], and G_EE(0) the summed connection
19	  profile, which the code normalises to the same value for every cell (normed_sum in
20	  get_connection_matrix); E-E stability is that element minus 1 (an assumption on how the flattened
[... 428 more lines not kept]
```

**Agent calls Bash**

```bash
python -c "
import json
nb=json.load(open('executed/millman-2020/reproduce_millman_2020.ipynb'))
for i,c in enumerate(nb['cells']):
    src=''.join(c['source'])
    m=c.get('metadata',{})
    print('=== cell',i,c['cell_type'],m.get('tags'), m.get('execution',{}).get('iopub.execute_input','')[11:19], m.get('execution',{}).get('shell.execute_reply','')[11:19])
    print(src[:300])
"
```

```
<persisted-output>
Output too large (29.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e73f86e3-4c44-4885-a296-84635723cca1/tool-results/bvkb5yk9y.txt

Preview (first 2KB):
=== cell 0 markdown None  
# Reproducing Millman et al. (2020) from dandiset 000039

Paper: Millman, Ocker, Caldejon, ... Buice & de Vries (2020), "VIP interneurons in mouse primary
visual cortex selectively enhance responses to weak but specific stimuli", eLife 9:e55130,
doi:10.7554/elife.55130. The claims file (`claims/mill
=== cell 1 code None 01:00:45 01:00:50
import time, zlib, resource
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from concurrent.futures import ThreadPoolExecutor
from scipy.stats import wilcoxon
from sklearn.svm import SVC
from sklearn.model_selection import cross_val_score, StratifiedKFold
import millman as M
[... 27 more lines not kept]
```

**Agent calls Bash**

```bash
grep -E "^=== cell" /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e73f86e3-4c44-4885-a296-84635723cca1/tool-results/bvkb5yk9y.txt
```

```
=== cell 0 markdown None  
=== cell 1 code None 01:00:45 01:00:50
=== cell 2 markdown None  
=== cell 3 code ['meta'] 01:00:50 01:04:48
=== cell 4 code ['sanity'] 01:04:48 01:04:48
=== cell 5 code ['finding-area-mismatch'] 01:04:48 01:04:48
=== cell 6 code ['finding-genotype-two-rows'] 01:04:48 01:04:48
=== cell 7 code None 01:04:48 01:04:48
=== cell 8 code ['load'] 01:04:48 01:11:11
=== cell 9 code ['sanity'] 01:11:11 01:11:11
=== cell 10 code ['finding-epoch-units'] 01:11:11 01:11:13
=== cell 11 code ['finding-event-series'] 01:11:13 01:14:55
=== cell 12 markdown None  
=== cell 13 code ['sanity'] 01:14:55 01:15:21
=== cell 14 markdown None  
=== cell 15 code ['claim:manifest-sessions'] 01:15:21 01:15:21
=== cell 16 markdown None  
=== cell 17 markdown None  
=== cell 18 code None 01:15:21 01:17:47
=== cell 19 markdown None  
[... 77 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/millman-2020/millman.py
```

```
"""Loading and measures for Millman et al. (2020), eLife 9:e55130, on DANDI:000039.

Each NWB file of the dandiset is streamed from the archive's S3 store at the pinned version
(VERSION). Nothing is written to disk.

Where parameters come from:
- The trial response is the mean of the cell's L0 event series over the frames of the trial,
  from the epoch's start frame to its stop frame (claims file, shared method; paper, Results
  paragraph 2, "mean event magnitude per second"; code 2994d41 load_mean_sweep_events). The
  code reads `l0_events/true_false_events`, which holds the event magnitudes despite its name;
  `dff_events` holds a dense signal with negative values (see the notebook's finding cells).
- The epoch table's start_time and stop_time are frame indices into the imaging series, as the
  code uses them (load_mean_sweep_events takes int(Start) as a frame), although the table says
  seconds.
- Running trials: mean running speed over the trial frames >= 1 cm/s (Methods, Stimulus tuning
  conditioned on locomotion behavior).
- Responsiveness: the chi-square test of the Methods (Statistical test for responsiveness), with
  O the mean response per condition and E the grand mean per presentation, p against shuffles
  drawn with replacement across all presentations, p < 0.01; the code's variant sums responses
  per condition with E scaled to the trial count and uses 1000 shuffles (chisq_categorical.py).
[... 439 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'EOF'
import json
nb=json.load(open('entries/millman-2020/reproduce_millman_2020.ipynb'))
for i,c in enumerate(nb['cells']):
    if i<7: continue
    src=''.join(c['source'])
    print('=== cell',i,c['cell_type'],c.get('metadata',{}).get('tags'))
    print(src)
EOF
```

```
<persisted-output>
Output too large (65.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e73f86e3-4c44-4885-a296-84635723cca1/tool-results/bltj6gyzw.txt

Preview (first 2KB):
=== cell 7 code None
# The analysed sessions: VISp sessions of the six lines in the code's de-duplicated manifest
# (code get_sessions).
qc_p = qc[qc.targeted_structure == "VISp"]
analysed = []
for line in M.LINES:
    ids = qc_p[qc_p.genotype_name == M.CRE[line]].ophys_session_id.astype(int)
    analysed += [(line, s) for s in sorted(ids)]
sel = pd.DataFrame(analysed, columns=["line", "session"]).merge(
    meta.drop(columns="line"), on="session")
print(sel.groupby("line").agg(sessions=("session", "size"), mice=("subject", "nunique"),
                              cells_in_files=("n_cells", "sum"), depths=("depth", lambda d: sorted(set(d)))))
=== cell 8 code ['load']
t = time.time()


[... 25 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e73f86e3-4c44-4885-a296-84635723cca1/tool-results/bltj6gyzw.txt"
}
```

```
1	=== cell 7 code None
2	# The analysed sessions: VISp sessions of the six lines in the code's de-duplicated manifest
3	# (code get_sessions).
4	qc_p = qc[qc.targeted_structure == "VISp"]
5	analysed = []
6	for line in M.LINES:
7	    ids = qc_p[qc_p.genotype_name == M.CRE[line]].ophys_session_id.astype(int)
8	    analysed += [(line, s) for s in sorted(ids)]
9	sel = pd.DataFrame(analysed, columns=["line", "session"]).merge(
10	    meta.drop(columns="line"), on="session")
11	print(sel.groupby("line").agg(sessions=("session", "size"), mice=("subject", "nunique"),
12	                              cells_in_files=("n_cells", "sum"), depths=("depth", lambda d: sorted(set(d)))))
13	=== cell 8 code ['load']
14	t = time.time()
15	
16	
17	def _load(r):
18	    d = dup[dup.session_ID == r.session].sort_values("cell_idx")
19	    mask = d.is_duplicate.values.astype(bool) if len(d) else None
20	    return r.session, M.load_session(r.url, dff_window=(r.line == "Vip"), duplicate=mask)
[... 714 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e73f86e3-4c44-4885-a296-84635723cca1/tool-results/bltj6gyzw.txt",
 "offset": 735,
 "limit": 400
}
```

```
735	def peak_curves(v):
736	    i = np.arange(len(v["run"]))
737	    return v["run"][i, v["pdir"], :], v["stat"][i, v["pdir"], :]
738	=== cell 65 markdown None
739	## fig3-running-increases-activity
740	
741	> VIP, SST, layer 2/3 and layer 4 pyramidal neurons have higher activity during grating
742	> presentations when the mouse is running than when it is stationary.
743	=== cell 66 code ['claim:fig3-running-increases-activity']
744	rows = []
745	for (line, s250, col), v in F3.items():
746	    with np.errstate(all="ignore"):
747	        a_run, a_stat = np.nanmean(v["run"]), np.nanmean(v["stat"])
748	        pr, ps = peak_curves(v)
749	        b_run, b_stat = np.nanmean(np.nanmean(pr, 1)), np.nanmean(np.nanmean(ps, 1))
750	        per_cell = np.nanmean((v["run"] - v["stat"]).reshape(len(v["run"]), -1), 1)
751	    ok = np.isfinite(per_cell)
752	    w = wilcoxon(per_cell[ok]) if ok.sum() > 0 else None
753	    rows.append(dict(line=line, sst250=s250, cells=col, n=len(v["run"]), a_run=a_run, a_stat=a_stat, b_run=b_run, b_stat=b_stat,
754	                     cells_run_higher=f"{int((per_cell[ok] > 0).sum())}/{int(ok.sum())}", wilcoxon_p=w.pvalue if w else np.nan))
[... 359 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; curl -s https://api.github.com/repos/AllenInstitute/Contrast_Analysis/git/trees/2994d41e793a06b293a0e8fcecd6722ad2fd3585 | python -c "import json,sys; print([t['path'] for t in json.load(sys.stdin)['tree']])"; for f in chisq_categorical.py contrast_metrics.py contrast_model_selection.py contrast_GLM.py contrast_analysis.py; do curl -s https://raw.githubusercontent.com/AllenInstitute/Contrast_Analysis/2994d41e793a06b293a0e8fcecd6722ad2fd3585/$f -o $TMPDIR/$f; done; grep -n "^def " $TMPDIR/*.py | grep -E "chisq|SbC|blank_subtracted|direction_bias|model_by_cre|GLM|fit_regular|calc_OSI|calc_DSI"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; sed -n 1,60p chisq_categorical.py; sed -n 180,232p chisq_categorical.py; sed -n 185,230p contrast_metrics.py
```

```
#!/usr/bin/env python2
# -*- coding: utf-8 -*-
"""
Created on Wed Jun  5 15:52:22 2019

@author: dan
"""

import numpy as np

def chisq_from_stim_table(stim_table,
                          columns,
                          mean_sweep_events,
                          num_shuffles=1000,
                          verbose=False):
    #  stim_table is a pandas DataFrame with len = num_sweeps
    #  columns is a list of column names that define the categories (e.g. ['Ori','Contrast'])
    #  mean_sweep_events is a numpy array with shape (num_sweeps,num_cells)
    
    sweep_categories = stim_table_to_categories(stim_table,columns,verbose=verbose)
[... 140 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'EOF'
import json
nb=json.load(open('entries/millman-2020/reproduce_millman_2020.ipynb'))
for i in [0,1,3,4]:
    print('=== cell',i); print(''.join(nb['cells'][i]['source']))
EOF
cat entries/millman-2020/README.md
```

```
=== cell 0
# Reproducing Millman et al. (2020) from dandiset 000039

Paper: Millman, Ocker, Caldejon, ... Buice & de Vries (2020), "VIP interneurons in mouse primary
visual cortex selectively enhance responses to weak but specific stimuli", eLife 9:e55130,
doi:10.7554/elife.55130. The claims file (`claims/millman-2020.yaml`) was written from the version
of record (Europe PMC full text, PMC7591255) and the paper's code, github.com/AllenInstitute/Contrast_Analysis.

Dataset: DANDI:000039, version 0.230223.1216, streamed from the archive. The paper cites the
dandiset without a version. Two versions are published, 0.210902.2328 and 0.230223.1216; both
hold the same 100 files (same paths and sizes, compared in the data check below), so the most recent
published version is pinned, as the protocol asks when the paper cites none.

Outside inputs (`with_labels`): the code's `targeted_manifest.csv` (sessions, Cre line, area,
depth) and `duplicate_rois.csv` (ROIs imaged in an earlier session), read from the paper's
repository at commit 2994d41e793a06b293a0e8fcecd6722ad2fd3585. The model claims (Figure 5) run the
paper's `SSN_flexible_size.py` at the same commit, in the notebook `ssn_model.ipynb`.

Claims tested here and where:

[... 145 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; grep -n "^def " contrast_model_selection.py; grep -n "fit_regularized\|maxiter" contrast_GLM.py; curl -s https://raw.githubusercontent.com/AllenInstitute/Contrast_Analysis/2994d41e793a06b293a0e8fcecd6722ad2fd3585/SSN_flexible_size.py -o SSN.py; grep -n "^def \|normed\|stab" SSN.py | head -50
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; sed -n 71,180p SSN.py; sed -n 300,340p SSN.py; sed -n 751,790p SSN.py
```

```
def VIP_SST_scale(W,net,savepath,steps_per_input=10):
    
    Max_input = 80.0
    N_input_steps= int(steps_per_input*Max_input)
    input_strengths = np.linspace(0., Max_input, N_input_steps+1)
    
    VIP_SST_scale = np.round(np.linspace(0.0,1.5,num=16),decimals=3)
    
    if os.path.isfile(savepath+'VIP_SST_scale_pyr_rates.npy'):
        pyr_rates_mat = np.load(savepath+'VIP_SST_scale_pyr_rates.npy')
        pv_rates_mat = np.load(savepath+'VIP_SST_scale_pv_rates.npy')
        sst_rates_mat = np.load(savepath+'VIP_SST_scale_sst_rates.npy')
        vip_rates_mat = np.load(savepath+'VIP_SST_scale_vip_rates.npy')
        
    else:
    
        pyr_rates_mat = np.zeros((len(input_strengths),len(VIP_SST_scale)))
        pv_rates_mat = np.zeros((len(input_strengths),len(VIP_SST_scale)))
        sst_rates_mat = np.zeros((len(input_strengths),len(VIP_SST_scale)))
        vip_rates_mat = np.zeros((len(input_strengths),len(VIP_SST_scale)))
[... 172 more lines not kept]
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "entries/millman-2020/millman.py",
 "old_string": "        exceed += (chi > obs[None, :]).sum(0)\n        done += b\n    return exceed / n_shuffles",
 "new_string": "        exceed += (chi > obs[None, :]).sum(0)\n        done += b\n    p = exceed / n_shuffles\n    # a cell with no event in any trial has an undefined statistic (0/0 in every condition); the\n    # code's compute_chi sets it to 0, so every shuffle ties and p is 0. Such a cell shows no\n    # response at all and is not counted as responsive (p = 1).\n    p[~(X != 0).any(axis=0)] = 1.0\n    return p"
}
```

```
The file entries/millman-2020/millman.py has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "entries/millman-2020/millman.py",
 "old_string": "  interval contains 0.01).\n- Duplicate ROIs",
 "new_string": "  interval contains 0.01). A cell with no event in any trial is given p = 1 (not responsive); the\n  code's compute_chi gives it p = 0 (see chisq_pvalues).\n- Duplicate ROIs"
}
```

```
The file entries/millman-2020/millman.py has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cat >> entries/millman-2020/millman.py <<'EOF'


def poisson_l1_check(X, y, w, alpha):
    """Objective of poisson_l1 at w and its largest violation of the optimality (KKT) conditions:
    for a zero weight the gradient must lie within plus or minus alpha, for a non-zero weight it must
    equal -alpha times the weight's sign. 0 at the optimum."""
    eta = np.clip(X @ w, -50, 50)
    obj = np.mean(np.exp(eta) - y * eta) + alpha * np.abs(w).sum()
    g = X.T @ (np.exp(eta) - y) / len(y)
    viol = np.where(w == 0, np.maximum(np.abs(g) - alpha, 0), np.abs(g + alpha * np.sign(w)))
    return obj, viol.max()
EOF
```

```
(Bash completed with no output)
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/dev; cat > $TMPDIR/dev/nbedit.py <<'EOF'
import json, sys
P = sys.argv[1]
nb = json.load(open(P))
def src(i): return ''.join(nb['cells'][i]['source'])
def setsrc(i, s):
    nb['cells'][i]['source'] = s.splitlines(keepends=True)
def rep(i, old, new, count=1):
    s = src(i)
    assert s.count(old) == count, (i, old[:60], s.count(old))
    setsrc(i, s.replace(old, new))
def code(s, tags=None):
    c = {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": s.splitlines(keepends=True)}
    if tags: c["metadata"]["tags"] = tags
    return c
def md(s):
    return {"cell_type": "markdown", "metadata": {}, "source": s.splitlines(keepends=True)}
def save():
    json.dump(nb, open(P, "w"), indent=1, ensure_ascii=False)
    open(P, "a").write("\n")
EOF
python -c "import json;print(json.load(open('entries/millman-2020/reproduce_millman_2020.ipynb')).get('metadata'), open('entries/millman-2020/reproduce_millman_2020.ipynb').read()[:300])"
```

```
{'kernelspec': {'display_name': 'Python 3', 'language': 'python', 'name': 'python3'}} {
 "cells": [
  {
   "cell_type": "markdown",
   "id": "ae593b8c",
   "metadata": {},
   "source": [
    "# Reproducing Millman et al. (2020) from dandiset 000039\n",
    "\n",
    "Paper: Millman, Ocker, Caldejon, ... Buice & de Vries (2020), \"VIP interneurons in mouse primary\n",
    "visual cort
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev && python - <<'EOF'
s=open('nbedit.py').read()
s=s.replace('c = {"cell_type": "code",','import uuid\n    c = {"id": uuid.uuid4().hex[:8], "cell_type": "code",')
s=s.replace('return {"cell_type": "markdown",','import uuid\n    return {"id": uuid.uuid4().hex[:8], "cell_type": "markdown",')
open('nbedit.py','w').write(s)
EOF
cat nbedit.py | head -20
```

```
import json, sys
P = sys.argv[1]
nb = json.load(open(P))
def src(i): return ''.join(nb['cells'][i]['source'])
def setsrc(i, s):
    nb['cells'][i]['source'] = s.splitlines(keepends=True)
def rep(i, old, new, count=1):
    s = src(i)
    assert s.count(old) == count, (i, old[:60], s.count(old))
    setsrc(i, s.replace(old, new))
def code(s, tags=None):
    import uuid
    c = {"id": uuid.uuid4().hex[:8], "cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": s.splitlines(keepends=True)}
    if tags: c["metadata"]["tags"] = tags
    return c
def md(s):
    import uuid
    return {"id": uuid.uuid4().hex[:8], "cell_type": "markdown", "metadata": {}, "source": s.splitlines(keepends=True)}
def save():
    json.dump(nb, open(P, "w"), indent=1, ensure_ascii=False)
[... 1 more lines not kept]
```

**Agent**

Now the main notebook edits (cells 18 through 92).

**Agent calls Bash**

```bash
cp entries/millman-2020/reproduce_millman_2020.ipynb $TMPDIR/dev/orig_main.ipynb; cat > $TMPDIR/dev/edit_main.py <<'PYEOF'
exec(open(__import__('os').environ['TMPDIR'] + '/dev/nbedit.py').read())

# B4: cells with no events, and sparse cells
rep(18, '''CR = {s: M.condition_responses(data[s]["mse"], data[s]["trials"]) for s in data}''',
'''CR = {s: M.condition_responses(data[s]["mse"], data[s]["trials"]) for s in data}
# cells with no event in any trial get p = 1 (helper chisq_pvalues; the code's compute_chi gives
# them p = 0); cells with events in only a few trials, and their p values
cells["trials_with_events"] = np.concatenate([(data[s]["mse"] > 0).sum(0) for s in sel.session])
print("cells with no event in any trial, by line:", cells[cells.trials_with_events == 0].groupby("line").size().to_dict(),
      "| total", int((cells.trials_with_events == 0).sum()))
few = cells[(cells.trials_with_events > 0) & (cells.trials_with_events <= 3)]
print("cells with events in 1 to 3 trials:", len(few), "| responsive (Methods):", int(few.resp_m.sum()),
      "| p range", (round(few.p_methods.min(), 4), round(few.p_methods.max(), 4)) if len(few) else None)
print(few.groupby("trials_with_events")[["p_methods", "p_code"]].agg(["min", "max", "size"]).round(4).to_string())''')

# B9 and B5: fig2s1a
rep(32, '''res = pd.DataFrame(res)''', '''res = pd.DataFrame(res)
res["defined"] = res.r > 1e-9  # a sum of length 0 has no direction''')
rep(32, '''print("per seed:", res.groupby("seed").apply(lambda x: int((x.angle.abs() <= 45).sum())).to_dict())''',
'''print("per seed:", res.groupby("seed").apply(lambda x: int((x.angle.abs() <= 45).sum())).to_dict())
print("sessions with a defined direction:", int(r0.defined.sum()), "| of these within 45 deg:", int((r0.defined & (r0.angle.abs() <= 45)).sum()))
# O1 variant: the code's responsive cells
rc = []
rng = np.random.default_rng(seed("fig2s1a-vip-bias-consistent", 1))
for s in sel[sel.line == "Vip"].session:
    df = cells[(cells.session == s) & cells.resp_c]
    pdir, _ = M.peak_conditions(CR[s][0][df.cell.values], rng)
    ang, r = M.vector_sum(np.bincount(pdir, minlength=8).astype(float))
    rc.append(dict(session=s, n=len(df), angle=ang, r=r, defined=r > 1e-9))
rc = pd.DataFrame(rc)
print("code's responsive cells (O1 variant):")
print(rc.round(3).to_string(index=False))
print("within 45 deg of 0:", int((rc.defined & (rc.angle.abs() <= 45)).sum()), "of", len(rc))''')

# B3: fig2d family-wise corrected legend reading
rep(38, '''print("criterion holds, code reading:", sbc_holds("sbc_code", tab), "| legend reading:", sbc_holds("sbc_legend", tab))''',
'''print("criterion holds, code reading:", sbc_holds("sbc_code", tab), "| legend reading:", sbc_holds("sbc_legend", tab))
# the legend's family-wise error < 0.05, over the cells of each line: Bonferroni and Holm
leg_p = np.concatenate([SBC[s][:, 8] for s in sel.session])
fw = {}
for line in M.LINES:
    m = (cells.line == line).values
    p = leg_p[m]
    n = len(p)
    srt = np.sort(p)
    holm_k = np.argmax(srt >= 0.05 / (n - np.arange(n))) if (srt >= 0.05 / (n - np.arange(n))).any() else n
    fw[line] = dict(n=n, bonferroni=float((p < 0.05 / n).mean()), holm=holm_k / n, smallest_p=float(srt[0]))
fw = pd.DataFrame(fw).T
print("legend reading with family-wise error < 0.05 over each line's cells (fractions suppressed):")
print(fw.round(4).to_string())
print("criterion holds, Bonferroni:", sbc_holds("bonferroni", fw), "| Holm:", sbc_holds("holm", fw))
print("bootstrap resolution 1/200,000 = 5e-6; smallest Bonferroni threshold", round(0.05 / fw.n.max(), 6))''')

# B5: selectivity with the code's responsive cells
rep(55, '''selt = pd.DataFrame''', '''SELV_C = {}
rng_c = np.random.default_rng(seed("fig2-sst-weak-selectivity", 2))
for line in M.LINES:
    for s250 in [True, False]:
        df, cr, _ = line_cells(line, "resp_c", sst250=s250)
        pdir, pcon = M.peak_conditions(cr, rng_c)
        g2, g1, dsi = M.selectivity(cr, pdir, pcon)
        SELV_C[(line, s250)] = dict(n=len(df), gOSI_2theta=np.nanmedian(g2), gOSI_theta=np.nanmedian(g1), DSI=np.nanmedian(dsi),
                                    pdir=pdir, nan=int(np.isnan(dsi).sum()))
selt = pd.DataFrame''')
rep(55, '''print(selt.to_string())''', '''print(selt.to_string())
print("code's responsive cells (O1 variant):")
print(pd.DataFrame({l: {k: v for k, v in SELV_C[(l, True)].items() if k != "pdir"} for l in M.LINES}).T.to_string())''')
rep(56, '''print("Sst high contrast preferring (fig2e):", vs_fracs(MS))''', '''print("Sst high contrast preferring (fig2e):", vs_fracs(MS))
# O1 variant: the code's responsive cells
for s250 in [True, False]:
    sst = SELV_C[("Sst", s250)]
    below = {k: all(sst[k] < SELV_C[(p, True)][k] for p in PYR) for k in ["gOSI_2theta", "gOSI_theta", "DSI"]}
    vtc = VT[("resp_c", s250)]
    nc = int(vtc[vtc.line == "Sst"].n.iloc[0])
    bc = M.null_bound(nc, np.random.default_rng(seed("fig2-sst-weak-selectivity", 3 if s250 else 4)))
    hi = vtc[(vtc.line == "Sst") & vtc.contrast.isin([60, 80])]
    print(f"code's cells, Sst with 250 um session {s250}: n {nc}, medians below all pyramidal lines {below}; vector sums at 60/80%",
          hi.r.round(3).tolist(), "angles", hi.angle.round(1).tolist(), "bound", round(bc, 3), "exceeds", (hi.r > bc).tolist())''')
rep(58, '''for p in PYR:
    fr = np.bincount(SELV[(p, True)]["pdir"], minlength=8) / SELV[(p, True)]["n"]
    print(p, "fraction per peak direction:", dict(zip(M.DIRECTIONS.tolist(), fr.round(3))), "| all >= 2%:", bool((fr >= 0.02).all()))''',
'''for p in PYR:
    fr = np.bincount(SELV[(p, True)]["pdir"], minlength=8) / SELV[(p, True)]["n"]
    print(p, "fraction per peak direction:", dict(zip(M.DIRECTIONS.tolist(), fr.round(3))), "| all >= 2%:", bool((fr >= 0.02).all()))
print("code's responsive cells (O1 variant):")
for k in ["gOSI_2theta", "gOSI_theta", "DSI"]:
    print(k, {p: round(SELV_C[(p, True)][k], 3) for p in PYR}, "| Vip", round(SELV_C[("Vip", True)][k], 3), "| Sst", round(SELV_C[("Sst", True)][k], 3),
          "| every pyramidal line above both:", all(SELV_C[(p, True)][k] > max(SELV_C[("Vip", True)][k], SELV_C[("Sst", True)][k]) for p in PYR))
for p in PYR:
    fr = np.bincount(SELV_C[(p, True)]["pdir"], minlength=8) / SELV_C[(p, True)]["n"]
    print(p, "smallest fraction per peak direction:", round(fr.min(), 3), "| all >= 2%:", bool((fr >= 0.02).all()))''')

# B5 and B8: Figure 3 with the code's responsive cells; count sessions and cells that contribute
rep(64, '''        for col in ["resp_m", "all"]:''', '''        for col in ["resp_m", "all", "resp_c"]:''')
rep(64, '''                c_resp = cells[(cells.session == s) & cells.resp_m].cell.values''',
'''                c_resp = cells[(cells.session == s) & cells[col if col != "all" else "resp_m"]].cell.values''')
rep(64, '''                peak.append(pdir[idx])
                ses_used += 1''', '''                peak.append(pdir[idx])
                ses_used += int(np.isfinite(r).any())  # a session counts when one condition has four trials of each state''')
rep(64, '''for k, v in F3.items():
    print(k, "cells", len(v["run"]), "sessions", v["sessions"], "| conditions without enough trials (of 48):",
          int(np.isnan(v["run"][:, :, :].reshape(len(v["run"]), -1)).all(0).sum()))''',
'''for k, v in F3.items():
    with_data = int(np.isfinite(v["run"].reshape(len(v["run"]), -1)).any(1).sum())
    print(k, "cells", len(v["run"]), "of which with any condition of four running and four stationary trials", with_data,
          "| sessions contributing", v["sessions"], "| conditions without enough trials (of 48):",
          int(np.isnan(v["run"][:, :, :].reshape(len(v["run"]), -1)).all(0).sum()))''')
rep(66, '''main = f3t[(f3t.cells == "resp_m") & f3t.sst250]
print("lines with running above stationary, reading (a):", int((main.a_run > main.a_stat).sum()), "| reading (b):", int((main.b_run > main.b_stat).sum()))''',
'''for col in ["resp_m", "resp_c"]:
    main = f3t[(f3t.cells == col) & f3t.sst250]
    print(col, "lines with running above stationary, reading (a):", int((main.a_run > main.a_stat).sum()), "| reading (b):", int((main.b_run > main.b_stat).sum()))''')
rep(69, '''for col in ["resp_m", "all"]:''', '''for col in ["resp_m", "all", "resp_c"]:''')
rep(72, '''for s250 in [True, False]:
    mr, ms_, er, es = pop_maps(F3[("Sst", s250, "resp_m")])''', '''for s250, col in [(True, "resp_m"), (False, "resp_m"), (True, "resp_c"), (False, "resp_c")]:
    mr, ms_, er, es = pop_maps(F3[("Sst", s250, col)])
    print(col, end=" ")''')
rep(75, '''LH = {line: low_high(F3[(line, True, "resp_m")]) for line in F3_LINES}''',
'''LH = {line: low_high(F3[(line, True, "resp_m")]) for line in F3_LINES}
LH_C = {line: low_high(F3[(line, True, "resp_c")]) for line in F3_LINES}  # O1 variant''')
rep(76, '''o2, ld2 = low_high(F3[("Cux2", True, "all")])''', '''oc, ldc = LH_C["Cux2"]
print("code's responsive cells:", {r_: {k: round(x, 4) for k, x in v.items()} for r_, v in oc.items()}, "| low by direction all > 0:", bool((ldc > 0).all()))
o2, ld2 = low_high(F3[("Cux2", True, "all")])''')
rep(78, '''out, _ = LH["Rorb"]
for r_, v in out.items():''', '''for r_, v in [(f"{r_} {name}", v) for name, lh in [("Methods' cells", LH), ("code's cells", LH_C)] for r_, v in lh["Rorb"][0].items()]:''')
rep(81, '''enh = {}
for line in F3_LINES:
    v = LH[line][0]["b"]
    enh[line] = dict(diff=v["low_run"] - v["low_stat"], ratio=v["low_run"] / v["low_stat"], low_run=v["low_run"], low_stat=v["low_stat"])
et = pd.DataFrame(enh).T
print(et.round(4).to_string())
for m in ["diff", "ratio"]:
    ok = all(et.loc[a, m] > et.loc[b, m] for a in ["Cux2", "Vip"] for b in ["Sst", "Rorb"])
    print(f"reading {m}: Cux2 and Vip each above Sst and Rorb: {ok}")''',
'''for name, lh in [("Methods' cells", LH), ("code's cells (O1 variant)", LH_C)]:
    enh = {}
    for line in F3_LINES:
        v = lh[line][0]["b"]
        enh[line] = dict(diff=v["low_run"] - v["low_stat"], ratio=v["low_run"] / v["low_stat"], low_run=v["low_run"], low_stat=v["low_stat"])
    et = pd.DataFrame(enh).T
    print(name)
    print(et.round(4).to_string())
    for m in ["diff", "ratio"]:
        ok = all(et.loc[a, m] > et.loc[b, m] for a in ["Cux2", "Vip"] for b in ["Sst", "Rorb"])
        print(f"reading {m}: Cux2 and Vip each above Sst and Rorb: {ok}")''')

# B6 and B7: Sst GLM without the 250 um session; statsmodels' convergence
rep(84, '''GLM = {}
t = time.time()
for line in GLM_LINES:
    sessions = list(sel[sel.line == line].session)''', '''GLM = {}
t = time.time()
GLM_MODELS = [(line, list(sel[sel.line == line].session)) for line in GLM_LINES]
GLM_MODELS.insert(2, ("Sst no 250 um", [s for s in sel[sel.line == "Sst"].session if s != 788395529]))  # O2
for line, sessions in GLM_MODELS:''')
rep(84, '''            sm_w = np.asarray(fit(X, y, lam).params) if not per_trial else None  # statsmodels at the same penalty
        GLM[(line, per_trial, wbr)] = dict(lam=lam, w=w, params=params, ci=ci, names=term_names(wbr), rows=len(y), sm_w=sm_w)''',
'''            sm_w = np.asarray(fit(X, y, lam).params) if not per_trial else None  # statsmodels at the same penalty
        conv = {"converged solver": M.poisson_l1_check(X, y, w, lam)}
        if sm_w is not None:
            conv["statsmodels maxiter 200"] = M.poisson_l1_check(X, y, sm_w, lam)
        GLM[(line, per_trial, wbr)] = dict(lam=lam, w=w, params=params, ci=ci, names=term_names(wbr), rows=len(y), sm_w=sm_w, conv=conv)''')
rep(84, '''print(f"GLMs done in {time.time() - t:.0f} s")''', '''print(f"GLMs done in {time.time() - t:.0f} s")
print("objective and largest violation of the optimality conditions (0 at the optimum) at the chosen penalty:")
for key, g in GLM.items():
    print(key, {k: (round(o, 5), round(v, 5)) for k, (o, v) in g["conv"].items()})''')
rep(87, '''combo = gt.groupby(["response", "columns", "nonzero"]).apply(lambda x: bool((x.in_range & x.few_interactions).all() and len(x) == 3))
print("\\ncombinations where all three lines hold:")
print(combo.to_string())''', '''for sst_name in ["Sst", "Sst no 250 um"]:
    g3 = gt[gt.line.isin(["Vip", sst_name, "Cux2"])]
    combo = g3.groupby(["response", "columns", "nonzero"]).apply(lambda x: bool((x.in_range & x.few_interactions).all() and len(x) == 3))
    print(f"\\ncombinations where all three lines hold ({sst_name}):")
    print(combo.to_string())''')
rep(92, '''for key in [k for k in TS if k[0] == "Sst"]:''', '''for key in [k for k in TS if k[0].startswith("Sst")]:''')
rep(92, '''print("Sst model without the 250 um session is not fitted (the claim's O2 variant); see the record.")\n''', '')
save()
PYEOF
python $TMPDIR/dev/edit_main.py entries/millman-2020/reproduce_millman_2020.ipynb && echo ok
```

```
Exit code 1
Traceback (most recent call last):
  File "/tmp/claude-1001/dev/edit_main.py", line 175, in <module>
    rep(92, '''print("Sst model without the 250 um session is not fitted (the claim's O2 variant); see the record.")\n''', '')
    ~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "<string>", line 9, in rep
AssertionError: (92, 'print("Sst model without the 250 um session is not fitted (t', 0)
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev && python - <<'EOF'
s=open('edit_main.py').read()
s=s.replace('''rep(92, \'\'\'print("Sst model without the 250 um session is not fitted (the claim's O2 variant); see the record.")\\n\'\'\', \'\')''',
'''rep(92, \'\'\'\\nprint("Sst model without the 250 um session is not fitted (the claim's O2 variant); see the record.")\'\'\', \'\')''')
open('edit_main.py','w').write(s)
EOF
grep -n "rep(92" edit_main.py; cd ~/work/encore-registry/encore-registry && python $TMPDIR/dev/edit_main.py entries/millman-2020/reproduce_millman_2020.ipynb && echo ok
```

```
174:rep(92, '''for key in [k for k in TS if k[0] == "Sst"]:''', '''for key in [k for k in TS if k[0].startswith("Sst")]:''')
175:rep(92, '''\nprint("Sst model without the 250 um session is not fitted (the claim's O2 variant); see the record.")''', '')
ok
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/edit_main2.py <<'PYEOF'
exec(open(__import__('os').environ['TMPDIR'] + '/dev/nbedit.py').read())
assert src(96).startswith("## Summary")
nb['cells'][96:96] = [md('''## The paper's code beside the ports

The functions of the paper's code (commit 2994d41) that the helper ports, printed from the
repository so that each port in `millman.py` and this notebook can be compared with them: the
chi-square test (`chisq_pvalues`, `chisq_methods`), suppression by contrast
(`blank_subtracted_percentiles`, `sbc_percentiles`), the vector sums per session, the hierarchical
bootstrap (`hier_boot`), the selectivity indices (`selectivity`), the model selection
(`fit_contrast_models`) and the GLM calls (`fit`, `cv_lambda`).'''),
code('''import ast


def code_functions(path, names):
    """Source of the named functions of one file of the paper's code, at commit 2994d41."""
    text = M._get(f"{M.CODE_RAW}/{path}").decode()
    tree = ast.parse(text)
    lines = text.splitlines()
    out = {}
    for node in tree.body:
        if isinstance(node, ast.FunctionDef) and node.name in names:
            out[node.name] = "\\n".join(lines[node.lineno - 1:node.end_lineno])
    return out


PORTS = {"chisq_categorical.py": ["compute_chi_shuffle", "compute_observed", "compute_expected", "compute_chi"],
         "contrast_metrics.py": ["test_SbC", "compute_blank_subtracted_NLL", "calc_OSI", "calc_DSI"],
         "contrast_analysis.py": ["direction_bias_across_sessions", "model_by_cre_CI_plot"],
         "contrast_model_selection.py": ["select_over_initial_conditions", "bootstrap_likelihood", "bootstrap_chi", "AIC"],
         "contrast_GLM.py": ["model_GLM", "K_session_cross_validation", "condition_y_separate"]}
for path, names in PORTS.items():
    found = code_functions(path, names)
    for name in names:
        print(f"# ---- {path}: {name}")
        print(found.get(name, "(not found)"))
        print()''', tags=["code-ports"])]
save()
PYEOF
python $TMPDIR/dev/edit_main2.py entries/millman-2020/reproduce_millman_2020.ipynb && echo ok
```

```
ok
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/run.py <<'PYEOF'
import json, sys, os, pickle, time, traceback
import matplotlib; matplotlib.use("Agg")
os.chdir("entries/millman-2020")
sys.path.insert(0, ".")
nb = json.load(open("reproduce_millman_2020.ipynb"))
mode = sys.argv[1]
ck = os.environ["TMPDIR"] + "/dev/state.pkl"
skip = {11, 20}
if mode == "stage1":
    ns = {}
    cells = range(0, 19)
else:
    ns = {}
    exec("import time, zlib, resource\nimport numpy as np\nimport pandas as pd\nimport matplotlib.pyplot as plt\nfrom concurrent.futures import ThreadPoolExecutor\nfrom scipy.stats import wilcoxon\nfrom sklearn.svm import SVC\nfrom sklearn.model_selection import cross_val_score, StratifiedKFold\nimport millman as M", ns)
    ns.update(pickle.load(open(ck, "rb")))
    a, b = int(sys.argv[2]), int(sys.argv[3])
    cells = range(a, b)
for i in cells:
    c = nb["cells"][i]
    if c["cell_type"] != "code" or i in skip:
        continue
    t = time.time()
    print(f"######## cell {i}", flush=True)
    try:
        exec(compile("".join(c["source"]), f"cell{i}", "exec"), ns)
    except Exception:
        traceback.print_exc()
        break
    print(f"######## cell {i} took {time.time()-t:.0f} s", flush=True)
if mode == "stage1":
    keep = {}
    for k, v in ns.items():
        if k.startswith("_") or k in ("M",):
            continue
        try:
            pickle.dumps(v); keep[k] = v
        except Exception:
            pass
    pickle.dump(keep, open(ck, "wb"))
    print("saved", sorted(keep))
PYEOF
date -u; cd $TMPDIR/dev && timeout 3000 python run.py stage1 2>&1 | tail -80
```

```
Fri Dec 11 02:25:21 UTC 2026
Traceback (most recent call last):
  File "/tmp/claude-1001/dev/run.py", line 2, in <module>
    import matplotlib; matplotlib.use("Agg")
    ^^^^^^^^^^^^^^^^^
ModuleNotFoundError: No module named 'matplotlib'
Shell cwd was reset to
```

**Agent calls Bash**

```bash
grep -n "venv\|uv \|\"uv\"" tools/entry.py | head -20; ls ~/.cache 2>/dev/null; ls -d /tmp/*venv* $TMPDIR/*venv* 2>/dev/null
```

```
Exit code 2
538:    r = subprocess.run(["uv", "pip", "compile", "--quiet", "--generate-hashes", "--python-version", version,
609:        if any(part in ("__pycache__", ".ipynb_checkpoints", ".venv") or part.endswith(".pyc") for part in rel.parts):
645:    venv = (output_dir / ".venv").resolve()
646:    python = venv / "bin" / "python"
650:    for cmd in (["uv", "venv", "--quiet", "--clear", "--python", python_of(entry_dir), str(venv)],
651:                ["uv", "pip", "install", "--quiet", "--python", str(python),
653:                [str(python), "-m", "ipykernel", "install", "--prefix", str(venv), "--name", kernel]):
667:            env={**os.environ, "JUPYTER_PATH": str(venv / "share" / "jupyter")})
```

**Agent calls Bash**

```bash
ls -a executed/millman-2020/; ls executed/millman-2020/.venv/bin/python 2>/dev/null || (uv venv --quiet --python 3.13 $TMPDIR/venv && uv pip install --quiet --python $TMPDIR/venv/bin/python -r entries/millman-2020/requirements.lock.txt && echo built)
```

```
.
..
.clean-run.json
.venv
reproduce_millman_2020.ipynb
result.json
ssn_model.ipynb
executed/millman-2020/.venv/bin/python
```

**Agent calls Bash**

```bash
date -u; cd $TMPDIR/dev && OMP_NUM_THREADS=4 timeout 3000 executed/millman-2020/.venv/bin/python run.py stage1 2>&1 | grep -v Warning | tail -60; date -u
```

```
Fri Dec 11 02:25:29 UTC 2026
2     Vip  696742747  0.95  1.10  1.28   2.21   2.43   2.49  1.65  1.14
3     Vip  697383979  1.01  0.96  1.00   1.62   1.74   1.61  1.44  1.06
4     Vip  698273664  0.96  1.05  1.19   2.44   2.66   2.37  1.41  1.00
5     Vip  698783832  0.92  1.06  1.28   2.33   2.67   2.89  1.74  1.05
6     Sst  694856258  0.85  0.88  5.69  12.70  12.92  12.64  1.13  0.97
7     Sst  774223572  0.84  0.90  6.55  15.39  15.77  16.09  1.18  0.88
8     Sst  774835587  0.83  1.02  4.77  17.61  16.92  14.43  1.15  0.98
9     Sst  785370795  1.34  1.14  3.53   9.12   9.45   7.92  1.42  1.30
10    Sst  788395529  0.95  0.89  5.57  14.05  14.42  11.23  1.29  1.28
11    Sst  791373133  0.99  0.92  8.99  21.36  22.37  19.06  1.23  0.96
12    Sst  791556785  0.91  0.98  8.16  18.66  16.62  14.94  1.22  0.99
13    Sst  792319003  1.00  1.08  5.29  13.90  13.76  12.29  1.79  1.05
14   Cux2  724712005  0.98  0.99  1.29   2.49   2.77   2.41  1.29  1.01
15   Cux2  727153911  0.97  0.99  1.31   2.46   2.38   1.99  1.22  1.08
16   Cux2  728188287  0.97  0.99  1.12   2.16   2.30   1.96  1.21  0.98
17   Cux2  762656639  1.01  0.99  1.22   2.74   2.82   2.29  1.20  1.04
18   Cux2  763196272  0.94  1.02  1.39   2.91   2.68   1.87  1.11  0.95
19   Cux2  790636906  0.98  0.98  1.60   3.02   3.16   2.72  1.25  1.01
20   Cux2  791869626  1.00  1.01  1.54   3.65   3.77   2.55  1.26  1.02
[... 43 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev && OMP_NUM_THREADS=4 timeout 3000 executed/millman-2020/.venv/bin/python run.py stage2 21 99 2>&1 | grep -v "Warning\|warn" > stage2.log; date -u; grep -n "########\|Error\|Traceback" stage2.log | head -80
```

```
Fri Dec 11 02:30:37 UTC 2026
1:######## cell 23
2:Traceback (most recent call last):
7:NameError: name 'seed' is not defined
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev && python - <<'EOF'
s=open('run.py').read()
s=s.replace('''    ns.update(pickle.load(open(ck, "rb")))''','''    exec("".join(nb["cells"][1]["source"]), ns)
    ns.update(pickle.load(open(ck, "rb")))''')
open('run.py','w').write(s)
EOF
OMP_NUM_THREADS=4 timeout 3000 executed/millman-2020/.venv/bin/python run.py stage2 21 99 2>&1 | grep -v "Warning\|warn" > stage2.log; date -u; grep -n "########\|Error\|Traceback" stage2.log | head -80
```

```
Fri Dec 11 02:41:07 UTC 2026
1:######## cell 23
9:######## cell 23 took 3 s
10:######## cell 26
27:######## cell 26 took 0 s
28:######## cell 27
50:######## cell 27 took 0 s
51:######## cell 29
74:######## cell 29 took 2 s
75:######## cell 32
96:######## cell 32 took 0 s
97:######## cell 35
123:######## cell 35 took 59 s
124:######## cell 38
152:######## cell 38 took 112 s
153:######## cell 41
160:######## cell 41 took 0 s
161:######## cell 44
181:######## cell 44 took 53 s
182:######## cell 46
[... 44 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; sed -n 75,96p stage2.log; sed -n 124,152p stage2.log; sed -n 212,259p stage2.log
```

```
######## cell 32
 seed   session     mouse  n   angle     r  defined
    0 691862168 669165768  5 -30.361 0.560     True
    0 695640480 669165768  3   0.000 1.000     True
    0 696742747 678530120  9 -47.176 0.857     True
    0 697383979 678530120  2  90.000 0.000    False
    0 698273664 673647168 11 -21.918 0.588     True
    0 698783832 673647168  4 -63.435 0.791     True
Vip sessions: 6 | mice: 3
sessions within 45 deg of 0: 3 of 6
per seed: {0: 3, 1000: 3, 2000: 3, 3000: 3, 4000: 3}
sessions with a defined direction: 5 | of these within 45 deg: 3
code's responsive cells (O1 variant):
  session  n   angle     r  defined
691862168  5 -30.361 0.560     True
695640480  3   0.000 1.000     True
696742747  9 -47.176 0.857     True
697383979  2  90.000 0.000    False
698273664 12 -14.280 0.577     True
698783832  5 -78.690 0.721     True
[... 80 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; sed -n 270,331p stage2.log; sed -n 332,345p stage2.log; sed -n 366,372p stage2.log; sed -n 400,448p stage2.log
```

```
######## cell 64
('Vip', True, 'resp_m') cells 32 of which with any condition of four running and four stationary trials 18 | sessions contributing 5 | conditions without enough trials (of 48): 0
('Vip', True, 'all') cells 57 of which with any condition of four running and four stationary trials 26 | sessions contributing 5 | conditions without enough trials (of 48): 0
('Vip', True, 'resp_c') cells 57 of which with any condition of four running and four stationary trials 26 | sessions contributing 5 | conditions without enough trials (of 48): 0
('Sst', True, 'resp_m') cells 63 of which with any condition of four running and four stationary trials 49 | sessions contributing 7 | conditions without enough trials (of 48): 0
('Sst', True, 'all') cells 66 of which with any condition of four running and four stationary trials 52 | sessions contributing 7 | conditions without enough trials (of 48): 0
('Sst', True, 'resp_c') cells 66 of which with any condition of four running and four stationary trials 52 | sessions contributing 7 | conditions without enough trials (of 48): 0
('Sst', False, 'resp_m') cells 53 of which with any condition of four running and four stationary trials 39 | sessions contributing 6 | conditions without enough trials (of 48): 0
('Sst', False, 'all') cells 54 of which with any condition of four running and four stationary trials 40 | sessions contributing 6 | conditions without enough trials (of 48): 0
('Sst', False, 'resp_c') cells 54 of which with any condition of four running and four stationary trials 40 | sessions contributing 6 | conditions without enough trials (of 48): 0
('Cux2', True, 'resp_m') cells 231 of which with any condition of four running and four stationary trials 148 | sessions contributing 7 | conditions without enough trials (of 48): 0
('Cux2', True, 'all') cells 338 of which with any condition of four running and four stationary trials 210 | sessions contributing 7 | conditions without enough trials (of 48): 0
('Cux2', True, 'r
[... 120 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/edit_main3.py <<'PYEOF'
exec(open(__import__('os').environ['TMPDIR'] + '/dev/nbedit.py').read())
rep(64, '''idx = c_resp if col == "resp_m" else np.arange(d["mse"].shape[1])''', '''idx = c_resp if col != "all" else np.arange(d["mse"].shape[1])''')
# seed check of the family-wise reading of fig2d: cells near their line's Bonferroni threshold are drawn again
rep(38, '''near = {s: np.where((np.abs(SBC[s][:, :8].max(1) - 0.05) < 0.02) | (np.abs(SBC[s][:, 8] - 0.05) < 0.02))[0] for s in SBC}''',
'''line_n = cells.groupby("line").size()
bthr = {s: 0.05 / line_n[sel.set_index("session").line[s]] for s in SBC}
near = {s: np.where((np.abs(SBC[s][:, :8].max(1) - 0.05) < 0.02) | (np.abs(SBC[s][:, 8] - 0.05) < 0.02)
                    | ((SBC[s][:, 8] > bthr[s] / 3) & (SBC[s][:, 8] < bthr[s] * 3)))[0] for s in SBC}''')
rep(38, '''    cc = pd.DataFrame({"line": cells.line, "code": np.concatenate([pc[s][:, :8].max(1) for s in sel.session]) < 0.05,
                       "legend": np.concatenate([pc[s][:, 8] for s in sel.session]) < 0.05}).groupby("line").mean()
    print(off, cc.loc[M.LINES].round(3).T.to_dict("split")["data"], sbc_holds("code", cc), sbc_holds("legend", cc))''',
'''    cc = pd.DataFrame({"line": cells.line, "code": np.concatenate([pc[s][:, :8].max(1) for s in sel.session]) < 0.05,
                       "legend": np.concatenate([pc[s][:, 8] for s in sel.session]) < 0.05,
                       "bonferroni": np.concatenate([pc[s][:, 8] < bthr[s] for s in sel.session])}).groupby("line").mean()
    print(off, "code, legend, Bonferroni:", cc.loc[M.LINES].round(3).T.to_dict("split")["data"], sbc_holds("code", cc), sbc_holds("legend", cc), sbc_holds("bonferroni", cc))''')
rep(38, '''print("bootstrap resolution 1/200,000 = 5e-6; smallest Bonferroni threshold", round(0.05 / fw.n.max(), 6))''',
'''print("bootstrap resolution 1/200,000 = 5e-6; smallest Bonferroni threshold", round(0.05 / fw.n.max(), 6))
pooled = leg_p < 0.05 / len(cells)  # the family taken as all cells of the six lines
print("Bonferroni over all", len(cells), "cells:", cells.assign(x=pooled).groupby("line").x.mean().loc[M.LINES].round(4).to_dict())''')
save()
PYEOF
python $TMPDIR/dev/edit_main3.py entries/millman-2020/reproduce_millman_2020.ipynb && cd $TMPDIR/dev && OMP_NUM_THREADS=4 executed/millman-2020/.venv/bin/python run.py stage2 21 82 2>&1 | grep -v "Warning\|warn" > stage2b.log; grep -n -A32 "cell 38$" stage2b.log | tail -14; grep -A16 "cell 66$" stage2b.log; grep -A3 "cells resp_c" stage2b.log; grep -A12 "cell 72$" stage2b.log | grep resp_c -A1; grep "code's" -A3 stage2b.log | grep -v "^--" | sed -n 1,40p | grep -i "rorb\|reading\|code's"
```

```
143-Rbp4    91.0      0.0110  0.0220      0.0001
144-Ntsr1  297.0      0.0135  0.0135      0.0000
145-criterion holds, Bonferroni: True | Holm: True
146-bootstrap resolution 1/200,000 = 5e-6; smallest Bonferroni threshold 7.8e-05
147-Bonferroni over all 1495 cells: {'Vip': 0.0476, 'Sst': 0.0152, 'Cux2': 0.0059, 'Rorb': 0.0031, 'Rbp4': 0.0, 'Ntsr1': 0.0101}
148-cells near the threshold: 92
149-1000 code, legend, Bonferroni: [[0.19, 0.015, 0.098, 0.042, 0.033, 0.027], [0.381, 0.015, 0.16, 0.078, 0.154, 0.084], [0.111, 0.015, 0.018, 0.005, 0.011, 0.013]] False False True
150-2000 code, legend, Bonferroni: [[0.19, 0.015, 0.098, 0.042, 0.033, 0.027], [0.397, 0.015, 0.16, 0.077, 0.154, 0.084], [0.111, 0.015, 0.015, 0.005, 0.011, 0.013]] False False True
151-3000 code, legend, Bonferroni: [[0.19, 0.015, 0.095, 0.042, 0.033, 0.027], [0.381, 0.015, 0.16, 0.077, 0.154, 0.084], [0.111, 0.015, 0.015, 0.006, 0.011, 0.013]] True False True
152-4000 code, legend, Bonferroni: [[0.19, 0.015, 0.098, 0.042, 0.033, 0.027], [0.397, 0.015, 0.16, 0.078, 0.154, 0.084], [0.111, 0.015, 0.015, 0.006, 0.011, 0.013]] False False True
153-######## cell 38 took 115 s
154-######## cell 41
155-Vip cells: 63
156-a5: response mean 0.1488, SE 0.0243, cells above 0: 61
######## cell 66
    line  sst250   cells    n     a_run    a_stat     b_run    b_stat cells_run_higher    wilcoxon_p
0    Vip    True  resp_m   32 -0.006129 -0.002096  0.000590 -0.001017            10/18  4.171143e-01
1    Vip    True     all   57 -0.003955 -0.002733  0.000972 -0.001767            17/26  7.643943e-01
2    Vip    True  resp_c   34 -0.005474 -0.002510  0.000706 -0.001487            12/20  6.742229e-01
3    Sst    True  resp_m   63  0.007397  0.001688  0.018881  0.005484            47/49  1.122018e-10
[... 38 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; sed -n '/cell 84$/,/cell 85$/p' stage2.log; sed -n '/cell 87$/,/cell 87 took/p' stage2.log | grep -v "a weight:" ; sed -n '/cell 92$/,/cell 92 took/p' stage2.log
```

```
######## cell 84
Vip condition means 127 columns rows 98, lambda 0.134, non-zero 24 (statsmodels 15) 11 s
Vip condition means 128 columns rows 98, lambda 0.134, non-zero 24 (statsmodels 15) 10 s
Vip per-trial 127 columns rows 4320, lambda 0.241, non-zero 19  52 s
Sst condition means 127 columns rows 98, lambda 0.0815, non-zero 23 (statsmodels 17) 16 s
Sst condition means 128 columns rows 98, lambda 0.0815, non-zero 23 (statsmodels 17) 15 s
Sst per-trial 127 columns rows 8952, lambda 0.113, non-zero 16  108 s
Sst no 250 um condition means 127 columns rows 98, lambda 0.113, non-zero 21 (statsmodels 16) 11 s
Sst no 250 um condition means 128 columns rows 98, lambda 0.113, non-zero 21 (statsmodels 16) 11 s
Sst no 250 um per-trial 127 columns rows 7776, lambda 0.113, non-zero 16  85 s
Cux2 condition means 127 columns rows 98, lambda 0.113, non-zero 11 (statsmodels 7) 5 s
Cux2 condition means 128 columns rows 98, lambda 0.113, non-zero 11 (statsmodels 7) 5 s
Cux2 per-trial 127 columns rows 8232, lambda 0.113, non-zero 11  38 s
GLMs done in 365 s
objective and largest violation of the optimality conditions (0 at the optimum) at the chosen penalty:
('Vip', False, False) {'converged solver': (np.float64(-26.82576), np.float64(0.0)), 'statsmodels maxiter 200': (np.float64(-26.67742), np.float64(0.29874))}
('Vip', False, True) {'converged solver': (np.float64(-26.82576), np.float64(0.0)), 'statsmodels maxiter 200': (np.float64(-26.67742), np.float64(0.29874))}
('Vip', True, False) {'converged solver': (np.float64(-26.57871), np.float64(0.0))}
('Sst', False, False) {'converged solver': (np.float64(-46.7872), np.float64(0.0)), 'statsmodels maxiter 200': (np.float64(-46.16492), np.float64(0.61936))}
('Sst', False, True) {'converged solver': (np.float64(-46.7872), np.float64(0.0)), 'statsmodels maxiter 200': (np.float64(-46.16492), np.float64(0.61936))}
[... 101 more lines not kept]
```

**Agent calls Bash**

```bash
cp entries/millman-2020/ssn_model.ipynb $TMPDIR/dev/orig_ssn.ipynb; cat > $TMPDIR/dev/edit_ssn.py <<'PYEOF'
exec(open(__import__('os').environ['TMPDIR'] + '/dev/nbedit.py').read())
rep(1, '''jobs = ([dict(vip_scale=1.0, ori=o) for o in ORIS[1:]] + [dict(vip_scale=s) for s in SCALES]
        + [dict(pv_ratio=r) for r in RATIOS])''', '''# finer grids, to locate the critical scale between 1.0 and 1.1 and to tell a jump of the rates
# from a steep but continuous change between ratios 0.70 and 1.0 (not in the code)
FINE_SCALES = np.round(np.arange(1.01, 1.095, 0.01), 3)
FINE_RATIOS = np.array([q for q in np.round(np.arange(0.70, 0.995, 0.01), 3) if not np.isclose(RATIOS, q).any()])
jobs = ([dict(vip_scale=1.0, ori=o) for o in ORIS[1:]] + [dict(vip_scale=s) for s in SCALES]
        + [dict(pv_ratio=r) for r in RATIOS] + [dict(vip_scale=s) for s in FINE_SCALES] + [dict(pv_ratio=r) for r in FINE_RATIOS])''')
rep(1, '''RA = {o["pv_ratio"]: o for o in out[5 + len(SCALES):]}''', '''RA = {o["pv_ratio"]: o for o in out[5 + len(SCALES):5 + len(SCALES) + len(RATIOS)]}
SCF = {**SC, **{o["vip_scale"]: o for o in out[5 + len(SCALES) + len(RATIOS):5 + len(SCALES) + len(RATIOS) + len(FINE_SCALES)]}}
RAF = {**{q: RA[q] for q in RATIOS if q >= 0.695}, **{o["pv_ratio"]: o for o in out[5 + len(SCALES) + len(RATIOS) + len(FINE_SCALES):]}}
SCF, RAF = dict(sorted(SCF.items())), dict(sorted(RAF.items()))''')

# fig5g
rep(12, '''the 0-degree pyramidal cell's steady-state input I; the readings of G_EE(0) are the code's summed
profile (30 sqrt(2 pi), which the code normalises every row to), 30 / sqrt(2 pi) and 30 / (2 pi).''',
'''the 0-degree pyramidal cell's steady-state input I; the readings of the flattened "30 2 π" as G_EE(0)
are 30 sqrt(2 pi) (the code's summed profile, which it normalises every row to: its profile is
30/sigma times a Gaussian of width sigma, whose sum is 30 sqrt(2 pi)), 30 / sqrt(2 pi), 30 / (2 pi) and
30 sqrt(2 / pi) (the fourth reading the verifier of round 1 named).''')
rep(13, '''G0 = {"summed profile 30*sqrt(2pi)": ssn.normed_sum(), "30/sqrt(2pi)": 30 / np.sqrt(2 * np.pi), "30/(2pi)": 30 / (2 * np.pi)}''',
'''G0 = {"summed profile 30*sqrt(2pi)": ssn.normed_sum(), "30/sqrt(2pi)": 30 / np.sqrt(2 * np.pi), "30/(2pi)": 30 / (2 * np.pi),
      "30*sqrt(2/pi)": 30 * np.sqrt(2 / np.pi)}''')
rep(13, '''for s in SCALES:
    o = SC[s]''', '''for s, o in SCF.items():''')
rep(13, '''print("critical scale (rate regime):", crit, "| effective weight", round(SC[crit]["w_vip_sst"], 3),
      "| last scale below it:", round(SC[t5g[t5g.scale < crit].scale.max()]["w_vip_sst"], 3))''',
'''crit_code = t5g[t5g.scale.isin(SCALES) & (t5g.diverged | (t5g.vip_peak_input == X[-1]))].scale.min()  # on the code's grid
crit = crit_code
print("critical scale (rate regime) on the code's grid:", crit_code, "| on the finer grid:", t5g[t5g.diverged | (t5g.vip_peak_input == X[-1])].scale.min(),
      "| effective weight there", round(SCF[t5g[t5g.diverged | (t5g.vip_peak_input == X[-1])].scale.min()]["w_vip_sst"], 3),
      "| last scale below it:", round(SCF[t5g[~(t5g.diverged | (t5g.vip_peak_input == X[-1]))].scale.max()]["w_vip_sst"], 3))
crit_f = t5g[t5g.diverged | (t5g.vip_peak_input == X[-1])].scale.min()
for name, g in G0.items():
    c = f"ISN from ({name})"
    below = t5g[t5g.scale < crit_f][c]
    above = []
    for s in t5g[t5g.scale >= crit_f].scale:
        o = SCF[s]
        st = W00 * g * 2 * 0.04 * np.clip(o["total"], 0, None) - 1
        above.append(bool(((st > 0) | o["diverged"])[X > 20].all()))
    print(f"{name}: transition input below the critical scale {below.min()} to {below.max()} (within 45 to 60.5 at every scale: {bool(below.between(45, 60.5).all())})"
          f" | above it, positive for every input above 20 at every scale: {all(above)}")
I1 = np.clip(SC[1.0]["total"], 0, None)
print("total input I to the 0-degree pyramidal cell at scale 1, at inputs 20, 40, 50, 52.5, 55, 60, 80:", [round(I1[at(x)], 2) for x in [20, 40, 50, 52.5, 55, 60, 80]])
print("E-E stability at scale 1 under 30*sqrt(2/pi), same inputs:", [round(W00 * G0["30*sqrt(2/pi)"] * 0.08 * I1[at(x)] - 1, 3) for x in [20, 40, 50, 52.5, 55, 60, 80]])''')
# fig5i uses crit on the code's grid and SC; unchanged

# fig5jl
rep(18, '''The transition input per ratio (under each reading of the E-E stability, as for fig5g), the
pyramidal rate at a few inputs and divergence. A discontinuous change of the rate profile is read as
a change of the pyramidal rate at input 20 or 80 by more than a factor of two between adjacent ratios,
and of the transition input as a jump of more than 10 a.u. (an operational reading of the
criterion's "changes discontinuously", stated as an assumption).''',
'''The transition input per ratio (under each reading of the E-E stability, as for fig5g), the
pyramidal rate at a few inputs and divergence, on the code's 21 ratios. Whether a change between two
of the code's ratios is a jump or a steep continuous change is decided on a grid five times finer
(steps of 0.01 from 0.70 to 0.99): a continuous change spreads over the five finer steps, while a
discontinuous one stays in one of them. A change counts as discontinuous when one finer step carries
more than 80% of the change over its 0.05 interval and that change is more than 10% of the rate
(the pyramidal rate at input 20 or 80), or when the transition input appears, vanishes or moves by
more than 5 a.u. in one finer step. This replaces the factor-of-two rule of the first version, which
the verifier found too coarse; it is an operational reading of the criterion's "changes
discontinuously", stated as an assumption.''')
rep(19, '''jump = (np.abs(np.log(t5j.pyr_at_20 / t5j.pyr_at_20.shift())) > np.log(2)) | (np.abs(np.log(t5j.pyr_at_80 / t5j.pyr_at_80.shift())) > np.log(2))
bif = t5j.ratio[jump].min()
inst = t5j.ratio[t5j.diverged].min()
print("bifurcation (first discontinuous change of the rates):", bif, "| instability (first divergence):", inst)''',
'''inst = t5j.ratio[t5j.diverged].min()
# the finer grid
rows = []
for q, o in RAF.items():
    ok = ~o["diverged"]
    rows.append(dict(ratio=q, diverged_from=X[np.argmax(o["diverged"])] if o["diverged"].any() else np.nan,
                     pyr_at_20=o["rates"][at(20), 0] if ok[at(20)] else np.nan, pyr_at_80=o["rates"][at(80), 0] if ok[at(80)] else np.nan,
                     **{f"ISN from ({name})": (lambda p: X[p[0]] if len(p) else np.nan)(np.where((W00 * g * 2 * 0.04 * np.clip(o["total"], 0, None) - 1 > 0) & ok)[0]) for name, g in G0.items()}))
tf = pd.DataFrame(rows)
print("finer grid:")
print(tf.round(3).to_string(index=False))
steps = []
for i in range(1, len(tf)):
    a, b = tf.iloc[i - 1], tf.iloc[i]
    lo = np.floor(round(a.ratio / 0.05, 6)) * 0.05
    w = tf[(tf.ratio >= lo - 1e-9) & (tf.ratio <= lo + 0.05 + 1e-9)]
    row = dict(step=f"{a.ratio:.2f}-{b.ratio:.2f}")
    for c in ["pyr_at_20", "pyr_at_80"]:
        d = abs(b[c] - a[c])
        tot = abs(w[c].iloc[-1] - w[c].iloc[0])
        row[f"{c} share of 0.05 change"] = d / tot if tot > 0 else np.nan
        row[f"{c} jump"] = bool(tot > 0 and d / tot > 0.8 and d > 0.1 * min(a[c], b[c]))
    for name in G0:
        c = f"ISN from ({name})"
        row[f"{name} jump"] = bool((np.isnan(a[c]) != np.isnan(b[c])) or abs(b[c] - a[c]) > 5)
    steps.append(row)
steps = pd.DataFrame(steps)
print(steps.round(3).to_string(index=False))
jcols = [c for c in steps if c.endswith("jump")]
first = {c: (steps.step[steps[c]].iloc[0] if steps[c].any() else None) for c in jcols}
print("first step with a discontinuous change, by measure:", first)
rate_jump = steps[steps["pyr_at_20 jump"] | steps["pyr_at_80 jump"]]
bif = float(rate_jump.step.iloc[0].split("-")[1]) if len(rate_jump) else np.nan
print("bifurcation (first discontinuous change of the rates, finer grid):", bif, "| instability (first divergence, code's grid):", inst,
      "| first divergence on the finer grid:", tf.ratio[tf.diverged_from.notna()].min())''')
save()
PYEOF
python $TMPDIR/dev/edit_ssn.py entries/millman-2020/ssn_model.ipynb && echo ok; python -c "
import json;nb=json.load(open('entries/millman-2020/ssn_model.ipynb'));print(''.join(nb['cells'][19]['source'])[-900:])"
```

```
ok
= {c: (steps.step[steps[c]].iloc[0] if steps[c].any() else None) for c in jcols}
print("first step with a discontinuous change, by measure:", first)
rate_jump = steps[steps["pyr_at_20 jump"] | steps["pyr_at_80 jump"]]
bif = float(rate_jump.step.iloc[0].split("-")[1]) if len(rate_jump) else np.nan
print("bifurcation (first discontinuous change of the rates, finer grid):", bif, "| instability (first divergence, code's grid):", inst,
      "| first divergence on the finer grid:", tf.ratio[tf.diverged_from.notna()].min())
pre = t5j[t5j.ratio < bif] if np.isfinite(bif) else t5j
for name in G0:
    c = f"ISN from ({name})"
    tj = t5j[c].diff().abs()
    print(name, "| first ratio where the transition input jumps by more than 10:", t5j.ratio[tj > 10].min(),
          "| decreasing below the bifurcation:", bool((np.diff(pre[c].dropna()) <= 0).all()))
print(f"run time {time.time() - T0:.0f} s")
```

**Agent calls Bash**

```bash
python - <<'EOF'
import json
p='entries/millman-2020/ssn_model.ipynb'
nb=json.load(open(p))
s=''.join(nb['cells'][19]['source'])
old='''"| decreasing below the bifurcation:", bool((np.diff(pre[c].dropna()) <= 0).all()))'''
assert s.count(old)==1
s=s.replace(old,'''"| decreasing below the bifurcation:", bool((np.diff(pre[c].dropna()) <= 0).all()),
          "| finite values below it:", int(pre[c].notna().sum()))''')
nb['cells'][19]['source']=s.splitlines(keepends=True)
json.dump(nb,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write("\n")
EOF
cat > $TMPDIR/dev/run_ssn.py <<'EOF'
import json, sys, os, time, traceback
import matplotlib; matplotlib.use("Agg")
os.chdir("entries/millman-2020")
sys.path.insert(0, ".")
nb = json.load(open("ssn_model.ipynb"))
ns = {"__name__": "__main__"}
for i, c in enumerate(nb["cells"]):
    if c["cell_type"] != "code": continue
    print(f"######## cell {i}", flush=True)
    try:
        exec(compile("".join(c["source"]), f"cell{i}", "exec"), ns)
    except Exception:
        traceback.print_exc(); break
EOF
date -u; cd $TMPDIR/dev && executed/millman-2020/.venv/bin/python run_ssn.py > ssn.log 2>&1; date -u; grep -n "Traceback\|Error" ssn.log; grep -c . ssn.log
```

```
Fri Dec 11 02:46:52 UTC 2026
Fri Dec 11 02:55:17 UTC 2026
201
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; sed -n '/cell 1$/,/cell 2$/p' ssn.log; sed -n '/cell 13$/,/cell 16$/p' ssn.log; sed -n '/cell 16$/,$p' ssn.log
```

```
######## cell 1
75 runs in 504 s; runs with inputs that did not reach a steady state: {}
effective VIP-to-SST weight at scale 1 (W[2,3] times the summed profile): -0.61
default PV/(PV+SST) ratio: 0.5
######## cell 2
######## cell 13
 scale  w_vip_sst  diverged  vip_peak_input  pyr_at_20  sst_at_80  vip_at_80  ISN from (summed profile 30*sqrt(2pi))  ISN from (30/sqrt(2pi))  ISN from (30/(2pi))  ISN from (30*sqrt(2/pi))
  0.00     -0.000     False             3.7      3.291       26.5      0.000                                     5.1                      NaN                  NaN                      54.0
  0.10     -0.061     False             3.9      3.303       26.5      0.000                                     4.9                      NaN                  NaN                      54.0
  0.20     -0.122     False             4.2      3.316       26.5      0.000                                     4.7                      NaN                  NaN                      54.0
  0.30     -0.183     False             4.4      3.329       26.5      0.000                                     4.5                      NaN                  NaN                      54.0
  0.40     -0.244     False             4.7      3.344       26.5      0.000                                     4.3                      NaN                  NaN                      54.0
  0.50     -0.305     False             5.1      3.360       26.5      0.000                                     4.1                      NaN                  NaN                      54.0
  0.60     -0.366     False             5.5      3.377       26.5      0.000                                     3.8                      NaN                  NaN                      54.0
  0.70     -0.427     False             6.0      3.396       26.5      0.000                                     3.6                      NaN                  NaN                      54.0
  0.80     -0.488     False             6.6      3.417       26.5 
[... 134 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/edit_main4.py <<'PYEOF'
exec(open(__import__('os').environ['TMPDIR'] + '/dev/nbedit.py').read())
rep(38, '''print("Bonferroni over all", len(cells), "cells:", cells.assign(x=pooled).groupby("line").x.mean().loc[M.LINES].round(4).to_dict())''',
'''pt = cells.assign(pooled=pooled).groupby("line")[["pooled"]].mean().loc[M.LINES]
print("Bonferroni over all", len(cells), "cells:", pt.pooled.round(4).to_dict(), "| criterion holds:", sbc_holds("pooled", pt))''')
save()
for i, c in enumerate(nb['cells']):
    if c['cell_type'] == 'markdown' and src(i).startswith('**Result'):
        print(i, src(i)[:70])
PYEOF
python $TMPDIR/dev/edit_main4.py entries/millman-2020/reproduce_millman_2020.ipynb
```

```
16 **Result: reproduced.** All 35 VISp sessions of the six lines in the c
21 **Result: reproduced.** By the Methods' test 0.645 of 1495 cells are r
24 **Result: not reproduced.** Of 34 responsive Vip cells, 24 (0.706) hav
28 **Result: partially reproduced.** Vip has the largest vector sum of th
30 **Result: partially reproduced.** The Cux2 vector sum exceeds the null
33 **Result: not reproduced.** The dandiset holds 6 Vip sessions from 3 m
36 **Result: reproduced.** Decoding the direction from running speed give
39 **Result: partially reproduced.** Vip has the largest fraction of cell
42 **Result: reproduced.** Over all 63 Vip cells, at each cell's peak dir
47 **Result: reproduced.** With all six contrasts, 0.941 of 34 responsive
50 **Result: partially reproduced.** The fraction of high contrast prefer
53 **Result: reproduced.** Of 448 responsive Rorb cells, 0.290 are low an
57 **Result: partially reproduced.** The Sst medians (gOSI 0.381 with 2 t
59 **Result: partially reproduced.** With the code's gOSI (2 theta) every
62 **Result: reproduced.** The largest change between adjacent contrasts 
67 **Result: reproduced.** On the Figure 3c curves at each cell's peak di
70 **Result: reproduced.** The running population map peaks at 0 degrees 
73 **Result: partially reproduced.** Running raises the Sst response at 6
77 **Result: reproduced.** Under both readings the low contrast response 
79 **Result: not reproduced.** Under reading (a) the low to high ratio is
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/edit_main5.py <<'PYEOF'
exec(open(__import__('os').environ['TMPDIR'] + '/dev/nbedit.py').read())
def setmd(i, start, text):
    assert src(i).startswith(start), (i, src(i)[:50])
    setsrc(i, text)
rep(21, "and five of the six lines are above 0.5 (Ntsr1 0.444, Vip 0.540).",
    "and five of the six lines are above 0.5 (Ntsr1 0.444, Vip 0.540). No cell lacks events: every cell has events in more than three trials, so the rule that gives a cell without events p = 1 changes nothing.")
setmd(28, "**Result: partially", "**Result: not reproduced.** Vip has the largest vector sum of the six lines under every reading (0.583 at 5%, 0.528 at 10%; the next is Sst at 0.365 at 80% and Cux2 at 0.222 at 5%), but its direction is -26.3 degrees at 5% and -42.7 degrees at 10%, between 0 and 315 degrees and outside the criterion's 22.5 degrees of 0, so the criterion is not met under any reading. The same holds with the code's test and without the Sst 250 um session. The criterion has no partial case; the greatest-bias part of the statement holds and the front-to-back part misses.")
rep(33, "and one session with 2 responsive cells has a sum of length 0. The same under all five seeds.",
    "and one session with 2 responsive cells has a sum of length 0, whose direction is undefined (printed as 90); of the 5 sessions with a defined direction, 3 lie within 45 degrees, so the outcome does not rest on that session. The same under all five seeds, and with the code's responsive cells (3 of 6; -14.3 and -78.7 degrees in the two sessions whose cells change).")
setmd(39, "**Result: partially", "**Result: reproduced.** Under the legend's reading with the family-wise error it states (Bonferroni over each line's cells), Vip has the largest fraction of cells suppressed by contrast (0.111 of 63), at least twice each other line's (Sst 0.015, Cux2 0.018, Rorb 0.006, Rbp4 0.011, Ntsr1 0.013), and no other line exceeds 10%; Holm's correction gives the same, and so does Bonferroni over all 1495 cells (Vip 0.048, the others 0 to 0.015). This holds under all five seeds. Without the correction (0.05 per cell) Cux2 (0.160) and Rbp4 (0.154) exceed 10%; under the code's reading Vip (0.190) is 1.94 times Cux2 (0.098) under the claim's seed, short of twice, and twice it under one of the four other seeds (Cux2 0.095).")
setmd(50, "**Result: partially", "**Result: not reproduced.** The fraction of high contrast preferring cells rises with depth (Cux2 0.433, Rorb 0.629, Rbp4 0.714, Ntsr1 0.811 with six contrasts), Cux2 is the lowest and lies between 0.2 and 0.8, and it is below Rbp4 (bootstrap p 0.0051 to 0.0070 over seeds) and Ntsr1 (p < 0.0001). But Rbp4 and Ntsr1 are below the 0.9 the criterion sets for \"almost exclusively\" (0.696 and 0.833 without 60%), under both readings, so the criterion is not met. The criterion has no partial case; the progression holds and its end point does not.")
setmd(57, "**Result: partially", "**Result: not reproduced.** The Sst medians (gOSI 0.381 with 2 theta and 0.215 with theta, DSI 0.360) are below those of all four pyramidal lines, and Sst cells are high contrast preferring (0.968), but the Sst vector sum exceeds the null bound at 60% (0.317 against 0.272) and 80% (0.365), and also without the 250 um session (0.392 and 0.458 against 0.296), so \"varied direction preference\" does not hold as the criterion reads it. The code's responsive cells give the same (bounds 0.273 and 0.301). The criterion has no partial case.")
setmd(59, "**Result: partially", "**Result: not reproduced.** With the code's gOSI (2 theta) every pyramidal median (0.515 to 0.739) exceeds those of Vip (0.359) and Sst (0.381), and in every pyramidal line each of the eight directions is the peak of at least 3.6% of cells. But the Rbp4 median DSI (0.468) is below that of Vip (0.494), so the DSI part fails for one of four lines (with theta, the Rbp4 gOSI 0.303 is also below Vip's 0.311). With the code's responsive cells the same parts fail (DSI Rbp4 0.467 against Vip 0.486; gOSI with theta 0.300 against 0.311). The criterion has no partial case.")
rep(67, "and in 10 of 18 Vip cells (p = 0.42).",
    "and in 10 of 18 Vip cells (p = 0.42): only 18 of the 32 responsive Vip cells of the included sessions have a condition with four running and four stationary trials. With the code's responsive cells the counts are the same: four lines under reading (b), three under (a).")
rep(70, "and no other stationary condition exceeds zero by more than two standard errors.",
    "and no other stationary condition exceeds zero by more than two standard errors. With the code's responsive cells the same holds (running 0.0091 at 0 degrees and 5%, stationary 0.0011).")
setmd(73, "**Result: partially", "**Result: not reproduced.** Running raises the Sst response at 60 to 80% (0.0181 against 0.0045 averaged over directions), and the running tuning peaks at 0 degrees (0.0268), but the weakest direction (180 degrees, 0.0125) is 0.468 of the peak, under the half the criterion requires. Without the 250 um session the peak moves to 45 degrees (0.0271 against 0.0268 at 0) and the weakest is 0.399 of it. The code's responsive cells give the same Sst cells and the same values. The criterion has no partial case.")
rep(77, "and the low contrast running response is above zero at all eight directions (0.0011 to 0.0039).",
    "and the low contrast running response is above zero at all eight directions (0.0011 to 0.0039). The code's responsive cells give the same.")
rep(79, "Neither reading meets all three bounds.",
    "Neither reading meets all three bounds, and neither does either reading with the code's responsive cells (enhancement ratio -0.651 and 1.926).")
rep(82, "under both readings Cux2 and Vip each exceed Sst and Rorb.",
    "under both readings Cux2 and Vip each exceed Sst and Rorb. With the code's responsive cells the same holds (difference Vip 0.0090, Cux2 0.0055, Rorb 0.0026, Sst 0.0006).")
setmd(88, "**Result: partially", "**Result: not reproduced.** The models are sparse (5 to 23 non-zero terms of 126 across lines and readings) and most keep fewer than half of their terms as interactions, but no combination of readings puts all three lines in 10.8 to 16.5, with either Sst model: Cux2 has 5 to 10 non-zero terms under every reading. Vip is in range only with statsmodels' weights (14), and Sst with statsmodels' weights (16, 12 of them interactions; 15 without the 250 um session) and with the per-trial response (15 and 14, also without that session). statsmodels' fit at maxiter 200 has not converged: its objective is above the converged solver's for every model (Vip -26.68 against -26.83, Sst -46.16 against -46.79, Cux2 -5.603 against -5.614), and its largest violation of the optimality conditions is 0.04 to 0.85, where the converged solver's is 0. The criterion has no partial case.")
setmd(93, "**Result: partially", "**Result: partially reproduced.** With statsmodels' weights all three groups hold (40, 60 and 80% contrast, direction 0, and all 8 running by direction terms), but running by contrast terms (40% +0.67) outweigh the direction 0 term (+0.35), so the named terms are not the largest. With the converged solver and with the interval reading 0 to 3 running by direction terms are non-zero, and the contrast and direction 0 groups hold. Without the 250 um session the pattern is the same (statsmodels: all 8 running by direction terms, direction 0 +0.26 below con40xrun +0.73). Two of the three groups hold under every combination, the criterion's partial case.")
save()
PYEOF
python $TMPDIR/dev/edit_main5.py entries/millman-2020/reproduce_millman_2020.ipynb && echo ok; grep -A3 "cell 29$" $TMPDIR/dev/stage2b.log | head -3; grep "code's responsive cells:" $TMPDIR/dev/stage2b.log | head -2
```

```
ok
######## cell 29
contrast     5      10     20     40     60     80
line                                              
code's responsive cells: {'cux2_5': np.True_, 'cux2_10': np.False_, 'cux2_high_clear': True, 'deep_exceed': 0}
code's responsive cells: {'a': {'vip_LP': np.float64(0.944), 'sst_HP': np.float64(0.952), 'sst_HP_no250': np.float64(0.962)}, 'b': {'vip_LP': np.float64(0.944), 'sst_HP': np.float64(0.952), 'sst_HP_no250': np.float64(0.981)}}
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/edit_main6.py <<'PYEOF'
exec(open(__import__('os').environ['TMPDIR'] + '/dev/nbedit.py').read())
i = 98
assert src(i).startswith("## Summary")
s = src(i)
for claim, old, new in [("fig2c-vip-greatest-bias", "partially reproduced", "not reproduced"),
                        ("fig2d-vip-suppressed-by-contrast", "partially reproduced", "reproduced"),
                        ("fig2e-pyramidal-layer-progression", "partially reproduced", "not reproduced"),
                        ("fig2-sst-weak-selectivity", "partially reproduced", "not reproduced"),
                        ("fig2-pyramidal-selective-tile-directions", "partially reproduced", "not reproduced"),
                        ("fig3-sst-running-high-contrast", "partially reproduced", "not reproduced"),
                        ("fig4-glm-sparse-weights", "partially reproduced", "not reproduced")]:
    o = f"| {claim} | {old} |"
    assert s.count(o) == 1, claim
    s = s.replace(o, f"| {claim} | {new} |")
old = "not quantify. Sessions and cells follow the code's manifest and duplicate list."
assert old in s
s = s.replace(old, """not quantify. Sessions and cells follow the code's manifest and duplicate list. A cell without
events would be given p = 1 in the responsiveness test, where the code gives it p = 0; there is none.
The code's responsive cells (O1 variant) are run for every claim that uses responsive cells, and the
Sst GLM is fitted with and without the 250 um session (O2).

Changed after the first verification: the legend's reading of suppression by contrast is now run with
the family-wise error the legend states (it was run at 0.05 per cell), which makes
fig2d-vip-suppressed-by-contrast reproduced; claims whose criterion has no partial case and whose
criterion fails are now not reproduced (fig2c-vip-greatest-bias, fig2e-pyramidal-layer-progression,
fig2-sst-weak-selectivity, fig2-pyramidal-selective-tile-directions, fig3-sst-running-high-contrast,
fig4-glm-sparse-weights).""")
setsrc(i, s)
save()
PYEOF
python $TMPDIR/dev/edit_main6.py entries/millman-2020/reproduce_millman_2020.ipynb && echo ok
```

```
ok
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/edit_ssn2.py <<'PYEOF'
exec(open(__import__('os').environ['TMPDIR'] + '/dev/nbedit.py').read())
def setmd(i, start, text):
    assert src(i).startswith(start), (i, src(i)[:50])
    setsrc(i, text)
setmd(8, "**Result: partially", "**Result: not reproduced.** Model VIP neurons are most active at input 9.5 (within 10 +- 1), and removing the VIP-to-SST weight lowers the rates there (Pyr 2.615 to 1.594, PV 2.305 to 1.101, VIP 11.507 to 3.351) and the gains (Pyr 0.225 to 0.170, PV 0.167 to 0.103). But the pyramidal and PV gains are largest at inputs 5.6 and 5.7, 3.8 to 3.9 a.u. from the VIP peak, not within the 1 a.u. the criterion requires. The criterion has no partial case.")
setmd(14, "**Result: blocked", """**Result: blocked (methods underspecified).** The code at 2994d41 computes no E-E stability, and the Methods' formula for G is garbled in the text ("30 2 π"). The four readings of G_EE(0) give different outcomes. Under 30 sqrt(2 pi), the sum of the code's own connection profile, the 0-degree pyramidal cell turns ISN at inputs 3.0 to 5.1 below the critical scale, not near 50. Under 30/sqrt(2 pi) and 30/(2 pi) it never does below input 80. Under 30 sqrt(2/pi) it turns ISN at 54.0 at every scale below the critical one, within 45 to 60.5, and above it at 21.9 (stability -0.012 at input 52.5 and +0.009 at 55 at scale 1). The rate regime changes between scales 1.03 and 1.04 on the finer grid (effective VIP-to-SST weight -0.629 and -0.635, within -0.6 +- 0.06): from there VIP rises to 293 at input 80 and SST falls to 0; no run diverges. Only the 30 sqrt(2/pi) reading matches the figure, and nothing in the paper or the code supports it over the code's own summed profile except that match, so no reading is adopted and the question stays with the paper's authors.""")
setmd(17, "**Result: partially", "**Result: not reproduced.** At every scale below the critical one on the code's grid (0.1 to 1.0) the pyramidal gain increase over the network without VIP-to-SST is largest at weak input (0.4 to 0.9 a.u., within 10 a.u. of the VIP peak at 3.9 to 9.5) and zero at 60 to 80. But the peak gain increase does not grow at every step: it rises from 0.037 to 0.434 at scale 0.6 and then falls to 0.219 at scale 1.0. The criterion has no partial case. (On the finer grid the critical scale is 1.04; no scale of the code's grid lies between 1.0 and 1.04.)")
setmd(20, "**Result: partially", "**Result: not reproduced.** Rates first diverge at W_PV/(W_PV+W_SST) = 1.0 (from input 22), within the tolerance of 0.95 (on the finer grid too). On the finer grid the pyramidal rate changes continuously up to 0.96: no 0.01 step carries more than 0.42 of the change over its 0.05 interval, and the rate at input 20 rises smoothly from 5.0 at 0.80 to 14.8 at 0.96. It falls discontinuously between 0.96 and 0.97 (14.8 to 3.8), so the first discontinuous change is at 0.97, outside 0.8 +- 0.08. The transition input jumps first at 0.94 under 30/sqrt(2 pi) and at 0.98 under 30 sqrt(2/pi), and never under the two other readings, also outside the tolerance. Below the bifurcation the transition input rises with the ratio under the summed-profile reading (2.0 to 4.7), and under 30 sqrt(2/pi) it falls from 70.3 at 0 to 18.1 at 0.91 and then rises; the other two readings have at most one finite value, so their test is empty. The reading of \"changes discontinuously\" is an assumption, stated above.")
s = src(21)
for old, new in [("| fig5d-vip-sst-ablation-gain | partially reproduced |", "| fig5d-vip-sst-ablation-gain | not reproduced |"),
                 ("| fig5i-gain-enhancement-low-input | partially reproduced |", "| fig5i-gain-enhancement-low-input | not reproduced |"),
                 ("| fig5jl-pv-sst-ratio-robust | partially reproduced (rests on an assumption) |", "| fig5jl-pv-sst-ratio-robust | not reproduced (rests on an assumption) |")]:
    assert s.count(old) == 1, old
    s = s.replace(old, new)
old = """The model is the paper's code, run unchanged. The differences: E-E stability, which the code does
not compute, is computed under three readings of the Methods; PV_SST_ratio is run with input steps
of 0.1 in place of the code's 0.01; the critical scale and the bifurcation are read from the rates by
rules stated above."""
assert old in s
s = s.replace(old, """The model is the paper's code, run unchanged. The differences: E-E stability, which the code does
not compute, is computed under four readings of the Methods; PV_SST_ratio is run with input steps
of 0.1 in place of the code's 0.01; the critical scale and the bifurcation are read from the rates by
rules stated above, on grids of VIP-to-SST scales and PV ratios finer than the code's.

Changed after the first verification: a fourth reading of G_EE(0), 30 sqrt(2/pi), is run; the
bifurcation is located on a finer ratio grid by a rule for discontinuity in place of the factor-of-two
rule; fig5d, fig5i and fig5jl, whose criteria have no partial case, are now not reproduced.""")
setsrc(21, s)
save()
PYEOF
python $TMPDIR/dev/edit_ssn2.py entries/millman-2020/ssn_model.ipynb && echo ok
```

```
ok
```

**Agent calls Bash**

```bash
python - <<'EOF'
import json
p='entries/millman-2020/ssn_model.ipynb'
nb=json.load(open(p))
s=''.join(nb['cells'][20]['source']); assert "(2.0 to 4.7)" in s
nb['cells'][20]['source']=s.replace("(2.0 to 4.7)","(2.0 to 4.6 on the code's ratios)").splitlines(keepends=True)
json.dump(nb,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write("\n")
p='entries/millman-2020/ssn.py'
s=open(p).read()
old="""  get_connection_matrix); E-E stability is that element minus 1 (an assumption on how the flattened
  formula of the Methods reads, stated in the notebook)."""
assert old in s
s=s.replace(old,"""  get_connection_matrix); E-E stability is that element minus 1 (an assumption on how the flattened
  formula of the Methods reads, stated in the notebook, which also runs three other readings of G_EE(0)).
- Finer grids of VIP-to-SST scales (1.01 to 1.09) and PV ratios (0.70 to 0.99 in steps of 0.01) are
  not in the code; they locate the critical scale and tell a jump of the rates from a steep change.""")
open(p,'w').write(s)
EOF
date -u
```

```
Fri Dec 11 02:56:46 UTC 2026
```

**Agent calls Bash**

```bash
python - <<'EOF'
p='entries/millman-2020/README.md'
s=open(p).read()
reps=[("| VIP neurons have the greatest direction bias, front-to-back | Partially reproduced |","| VIP neurons have the greatest direction bias, front-to-back | Not reproduced |"),
("| High contrast suppresses many VIP neurons, rarely others | Partially reproduced |","| High contrast suppresses many VIP neurons, rarely others | Reproduced |"),
("| Contrast preference shifts to high with depth | Partially reproduced |","| Contrast preference shifts to high with depth | Not reproduced |"),
("| SST neurons are weakly selective with varied preferences | Partially reproduced |","| SST neurons are weakly selective with varied preferences | Not reproduced |"),
("| Pyramidal neurons are selective and tile the directions | Partially reproduced |","| Pyramidal neurons are selective and tile the directions | Not reproduced |"),
("| Running raises SST high contrast responses, broadly tuned | Partially reproduced |","| Running raises SST high contrast responses, broadly tuned | Not reproduced |"),
("| GLMs keep 12 to 15 of 126 terms | Partially reproduced |","| GLMs keep 12 to 15 of 126 terms | Not reproduced |"),
("| Model: VIP-to-SST ablation reduces low-input gain | Partially reproduced |","| Model: VIP-to-SST ablation reduces low-input gain | Not reproduced |"),
("| Model: gain increase at weak input, growing with the weight | Partially reproduced |","| Model: gain increase at weak input, growing with the weight | Not reproduced |"),
("| Model: robust to the PV/SST weight ratio until 0.8 and 0.95 | Partially reproduced |","| Model: robust to the PV/SST weight ratio until 0.8 and 0.95 | Not reproduced |"),
("the GLM cross-validation.\n- `ssn_model.ipynb`: the paper's network model of Figure 5, run from its code. About 16 minutes.",
 "the GLM cross-validation.\n- `ssn_model.ipynb`: the paper's network model of Figure 5, run from its code. About 10 minutes.")]
for a,b in reps:
    assert s.count(a)==1,a
    s=s.replace(a,b)
open(p,'w').write(s)
p='entries/millman-2020/entry.yaml'
s=open(p).read(); assert "runtime_minutes: 16" in s
open(p,'w').write(s.replace("runtime_minutes: 16","runtime_minutes: 10"))
EOF
grep -n "VIP, SST GLM" entries/millman-2020/README.md
```

```
34:| VIP, SST GLM terms | Partially reproduced |
```

**Agent calls Bash**

```bash
date -u; python tools/entry.py all entries/millman-2020 > $TMPDIR/dev/all.log 2>&1; echo exit $?; date -u; tail -30 $TMPDIR/dev/all.log
```

```
Fri Dec 11 02:56:57 UTC 2026
exit 0
Fri Dec 11 03:34:22 UTC 2026
Installed kernelspec registry-millman-2020 in executed/millman-2020/.venv/share/jupyter/kernels/registry-millman-2020
0 error(s)
pass  reproduce_millman_2020.ipynb  (1720 s)
pass  ssn_model.ipynb  (514 s)
```

**Agent calls Bash**

```bash
python - <<'EOF' > $TMPDIR/dev/exec_out.txt
import json
for nbn in ["reproduce_millman_2020.ipynb","ssn_model.ipynb"]:
    nb=json.load(open('executed/millman-2020/'+nbn))
    for i,c in enumerate(nb['cells']):
        if c['cell_type']!='code': continue
        print('=== ',nbn,i,c.get('metadata',{}).get('tags'))
        for o in c.get('outputs',[]):
            t=o.get('text') or o.get('data',{}).get('text/plain')
            if o.get('output_type')=='error': print('ERROR', o.get('ename'), o.get('evalue'))
            if t: print(''.join(t))
EOF
grep -n "ERROR" $TMPDIR/dev/exec_out.txt; grep -n "pooled fraction\|cells with no event\|criterion holds\|Bonferroni over all\|1000 code\|2000 code\|3000 code\|4000 code" $TMPDIR/dev/exec_out.txt
```

```
229:cells with no event in any trial, by line: {} | total 0
272:pooled fraction under the five seeds: {0: np.float64(0.6448), 1000: np.float64(0.6448), 2000: np.float64(0.6448), 3000: np.float64(0.6441), 4000: np.float64(0.6455)}
273:pooled fraction 0.645; lines above 0.5: 5 of 6
412:criterion holds, code reading: False | legend reading: False
421:criterion holds, Bonferroni: True | Holm: True
423:Bonferroni over all 1495 cells: {'Vip': 0.0476, 'Sst': 0.0152, 'Cux2': 0.0059, 'Rorb': 0.0031, 'Rbp4': 0.0, 'Ntsr1': 0.0101} | criterion holds: True
426:1000 code, legend, Bonferroni: [[0.19, 0.015, 0.098, 0.042, 0.033, 0.027], [0.381, 0.015, 0.16, 0.078, 0.154, 0.084], [0.111, 0.015, 0.018, 0.005, 0.011, 0.013]] False False True
428:2000 code, legend, Bonferroni: [[0.19, 0.015, 0.098, 0.042, 0.033, 0.027], [0.397, 0.015, 0.16, 0.077, 0.154, 0.084], [0.111, 0.015, 0.015, 0.005, 0.011, 0.013]] False False True
430:3000 code, legend, Bonferroni: [[0.19, 0.015, 0.095, 0.042, 0.033, 0.027], [0.381, 0.015, 0.16, 0.077, 0.154, 0.084], [0.111, 0.015, 0.015, 0.006, 0.011, 0.013]] True False True
432:4000 code, legend, Bonferroni: [[0.19, 0.015, 0.098, 0.042, 0.033, 0.027], [0.397, 0.015, 0.16, 0.078, 0.154, 0.084], [0.111, 0.015, 0.015, 0.006, 0.011, 0.013]] False False True
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; sed -n 225,235p exec_out.txt; sed -n 412,422p exec_out.txt; grep -n "statsmodels maxiter\|within 45 deg\|code's cells, Sst\|resp_c lines\|cells resp_c\|reading (. code's cells)" exec_out.txt | head -20; grep -n "critical scale\|transition input below\|E-E stability at scale\|bifurcation (first\|first step with" exec_out.txt
```

```
===  reproduce_millman_2020.ipynb 18 None
chi-square done in 96 s; cells run to 200,000 shuffles: 53
cells: 1495 | responsive (Methods): 964 | (code): 967 | both agree on 0.982
cells with no event in any trial, by line: {} | total 0
cells with events in 1 to 3 trials: 0 | responsive (Methods): 0 | p range None
Empty DataFrame
Columns: [(p_methods, min), (p_methods, max), (p_methods, size), (p_code, min), (p_code, max), (p_code, size)]
Index: []

===  reproduce_millman_2020.ipynb 20 ['claim:fig2a-majority-responsive']
criterion holds, code reading: False | legend reading: False
legend reading with family-wise error < 0.05 over each line's cells (fractions suppressed):
           n  bonferroni    holm  smallest_p
Vip     63.0      0.1111  0.1111      0.0000
Sst     66.0      0.0152  0.0152      0.0000
Cux2   338.0      0.0178  0.0178      0.0000
Rorb   640.0      0.0062  0.0062      0.0000
Rbp4    91.0      0.0110  0.0220      0.0001
Ntsr1  297.0      0.0135  0.0135      0.0000
criterion holds, Bonferroni: True | Holm: True
[... 27 more lines not kept]
```

**Agent calls Bash**

```bash
ls schemas; grep -n "verifications" -A60 schemas/attempt*.json | grep -v "^\s*$" | head -120
```

```
attempt.schema.json
claims.schema.json
entry.schema.json
paper-match.schema.json
record.schema.json
400:    "verifications": {
401-      "type": "array",
402-      "items": {
403-        "type": "object",
404-        "additionalProperties": false,
405-        "required": [
406-          "date",
407-          "kind",
408-          "by",
409-          "results"
410-        ],
411-        "properties": {
412-          "date": {
413-            "type": "string",
414-            "format": "date"
[... 46 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 460,520p schemas/attempt.schema.json; grep -l "verifications:" attempts/*.yaml | head -3; f=$(grep -l "verifications:" attempts/*.yaml | head -1); sed -n '/^verifications:/,/^[a-z]/p' $f | head -40; head -30 transcripts/millman-2020/verifier-1.md | cut -c1-300
```

```
}
          },
          "reviewed": {
            "description": "What was reviewed, e.g. a commit, when the attempt changed afterwards.",
            "type": "string"
          },
          "findings": {
            "description": "From protocol pilot-18, in round 2: what the verifier said of each finding the record rates `critical` (docs/protocol.md, the attempt record).",
            "type": "array",
            "items": {
              "type": "object",
              "additionalProperties": false,
              "required": [
                "finding",
                "agrees"
              ],
              "properties": {
                "finding": {
                  "description": "The finding's number in this record's `findings`, from 1.",
                  "type": "integer",
[... 114 more lines not kept]
```

**Agent calls Bash**

```bash
python -c "import yaml; print(yaml.__version__)"; grep -n "^verifications\|^findings\|^outcomes\|^inputs" attempts/millman-2020-02.yaml
```

```
6.0.4
23:inputs:
30:outcomes:
434:findings:
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/record.py <<'PYEOF'
import yaml
P = "attempts/millman-2020-02.yaml"
R = yaml.safe_load(open(P))
O = {o["claim"]: o for o in R["outcomes"]}

def outcome(c, new, notes=None):
    O[c]["outcome"] = new
    if notes: O[c]["notes"] = notes

NOPART = " The criterion has no partial case, so a failed part makes the outcome not reproduced (changed from partially reproduced after the first verification)."

O["fig2a-majority-responsive"]["notes"] += (" No cell is without events, and none has events in only 1 to 3 trials, so the rule that"
    " gives a cell without events p = 1 changes nothing.")
O["fig2a-majority-responsive"]["deviations"].append("A cell with no event in any trial is given p = 1 (not responsive); the code's compute_chi"
    " sets its statistic to 0, so every shuffle ties and p is 0. There is no such cell in the 35 sessions.")

outcome("fig2c-vip-greatest-bias", "not_reproduced", O["fig2c-vip-greatest-bias"]["notes"] + NOPART)

O["fig2s1a-vip-bias-consistent"]["notes"] += (" Of the 5 sessions with a defined direction, 3 lie within 45 degrees. With the code's"
    " responsive cells (O1 variant) also 3 of 6 (two sessions change, to -14.3 and -78.7 degrees).")

O["fig2d-vip-suppressed-by-contrast"].update(
    outcome="reproduced",
    notes=("Fractions of all cells suppressed by contrast. Legend reading with the family-wise error < 0.05 it states,"
           " Bonferroni over each line's cells: Vip 0.111 (63 cells), Sst 0.015, Cux2 0.018, Rorb 0.006, Rbp4 0.011, Ntsr1"
           " 0.013, so Vip is the largest, at least twice each other line (6.2 times Cux2) and no other line exceeds 10%."
           " Holm over each line gives the same (Rbp4 0.022), and Bonferroni over all 1495 cells too (Vip 0.048, others 0 to"
           " 0.015). The same under all five seeds (Cux2 0.015 to 0.018). Without the correction (0.05 per cell, as the first"
           " version ran the legend reading) Vip 0.397, Cux2 0.160 and Rbp4 0.154, which fails. Code reading (every"
           " direction at 80% below the 5th percentile): Vip 0.190, Cux2 0.098, short of twice under the claim's seed;"
           " under the seed plus 3000 Cux2 is 0.095 and the code reading holds too. By Vip mouse (code) 0.105, 0.318, 0.136."
           " Changed from partially reproduced after the first verification, which pointed out that the legend's"
           " family-wise correction had not been applied."),
    deviations=["The legend's family is taken as the cells of each line (Bonferroni; Holm shown); Bonferroni over all cells"
                " gives the same outcome. The legend does not name the family; with one test per cell, the cells are the"
                " only family it can mean.",
                "For the four other seeds, only the 92 cells whose percentile lies within 0.02 of 0.05, or within a factor"
                " of three of their line's Bonferroni threshold, are drawn again.",
                "The threshold is the claims file's, fixed by the reader for a word the paper does not quantify; the"
                " outcome rests on it."])

outcome("fig2e-pyramidal-layer-progression", "not_reproduced", O["fig2e-pyramidal-layer-progression"]["notes"] + NOPART)
outcome("fig2-sst-weak-selectivity", "not_reproduced", O["fig2-sst-weak-selectivity"]["notes"] +
        " The code's responsive cells give the same (vector sums 0.317 and 0.365 against 0.273; 0.392 and 0.458 against 0.301"
        " without the 250 um session)." + NOPART)
outcome("fig2-pyramidal-selective-tile-directions", "not_reproduced",
        O["fig2-pyramidal-selective-tile-directions"]["notes"].replace(" Three of four lines meet the\n    selectivity part.", "").replace(" Three of four lines meet the selectivity part.", "") +
        " With the code's responsive cells (36 Vip cells) the same parts fail: DSI Rbp4 0.467 against Vip 0.486, gOSI (theta)"
        " 0.300 against 0.311." + NOPART)

O["fig3-running-increases-activity"]["notes"] += (" Of the 32 responsive Vip cells of the included sessions, 18 have a condition"
    " with four running and four stationary trials (Sst 49 of 63, Cux2 148 of 231, Rorb 308 of 448); a session now counts as"
    " included only when it contributes such a condition (Vip 5, Sst 7, Cux2 7, Rorb 4). With the code's responsive cells (O1"
    " variant) four lines under reading (b) and three under (a), as with the Methods' cells.")
O["fig3-vip-running-front-to-back"]["notes"] += (" With the code's responsive cells the same holds: running peak 0.0091 at 0 degrees"
    " and 5%, stationary 0.0011 there, no other stationary condition above two standard errors.")
outcome("fig3-sst-running-high-contrast", "not_reproduced",
        O["fig3-sst-running-high-contrast"]["notes"].replace("just below the half", "below the half") +
        " The code's responsive cells are the same Sst cells for the included sessions and give the same values." + NOPART)
O["fig3-cux2-low-over-high"]["notes"] += " The code's responsive cells give the same under both readings."
O["fig3-rorb-comparable-across-contrast"]["notes"] += (" With the code's responsive cells: (a) 2.319, 1.112, -0.651; (b) 1.026,"
    " 0.701, 1.926; no reading meets all three bounds.")
O["fig3-low-contrast-enhancement-specific"]["notes"] += (" With the code's responsive cells the same (difference Vip 0.0090,"
    " Cux2 0.0055, Rorb 0.0026, Sst 0.0006; ratio Vip 7.33, Cux2 3.00, Sst 2.73, Rorb 1.91).")

g = O["fig4-glm-sparse-weights"]
outcome("fig4-glm-sparse-weights", "not_reproduced", g["notes"].replace(
    " The models are sparse and keep running, direction and contrast\n    terms, so the statement holds in part.", "").replace(
    " The models are sparse and keep running, direction and contrast terms, so the statement holds in part.", "") +
    " The Sst model without the 250 um session (O2) keeps 20, 15 (statsmodels) and 8 terms on condition means and 15 and 14"
    " per trial; no combination holds with it either. statsmodels' fit at maxiter 200 has not converged: its objective is"
    " higher than the converged solver's for every model (Vip -26.68 against -26.83, Sst -46.16 against -46.79, Sst without"
    " 250 um -48.44 against -49.24, Cux2 -5.603 against -5.614) and its largest violation of the optimality conditions is"
    " 0.30, 0.62, 0.85 and 0.04, where the converged solver's is 0." + NOPART)
g["deviations"] = [d for d in g["deviations"] if not d.startswith("The per-trial reading uses only")]
g["deviations"].append("The per-trial reading uses only the 127-column design.")

c = O["fig4c-sst-glm-terms"]
c["notes"] += (" Without the 250 um session (O2) the pattern is the same: with statsmodels' weights all 8 running by direction terms"
    " and direction 0 (+0.26) are non-zero but con40xrun (+0.73) and con60xrun (+0.65) outweigh direction 0; with the"
    " converged solver 2 or 3 running by direction terms, with the interval reading 1 or 2.")
c["deviations"] = ["As fig4-glm-sparse-weights; the Sst model is fitted with and without the 250 um session."]

outcome("fig5d-vip-sst-ablation-gain", "not_reproduced", O["fig5d-vip-sst-ablation-gain"]["notes"] + NOPART)

O["fig5g-isn-transition-and-critical-weight"]["notes"] = (
    "The code at 2994d41 holds no function that computes E-E stability, and the Methods' formula for G(x, n) is garbled in"
    " the text (\"30 2 π\"). Four readings of G_EE(0) were run, with E-E stability = W_EE G_EE(0) 2k I - 1 at the 0-degree"
    " pyramidal cell. 30 sqrt(2 pi), the sum of the code's own profile (30/sigma times a Gaussian of width sigma), gives a"
    " transition at inputs 3.0 to 5.1 at every scale; 30/sqrt(2 pi) and 30/(2 pi) give none below input 80 below the"
    " critical scale; 30 sqrt(2/pi), the reading the verifier of round 1 added, gives 54.0 at every scale below it"
    " (stability -0.012 at input 52.5 and +0.009 at 55 at scale 1) and 21.9 above it. On a finer grid of scales the rate"
    " regime changes between 1.03 and 1.04 (effective weights -0.629 and -0.635, within -0.6 +- 0.06): from 1.04 VIP reaches"
    " 293 at input 80 and SST 0; no run diverges. The readings give different outcomes: only 30 sqrt(2/pi) matches the"
    " legend's transition and critical value, and nothing in the paper or the code supports it over the code's summed"
    " profile except that match, so no reading is adopted. The question is recorded for the paper's authors.")

outcome("fig5i-gain-enhancement-low-input", "not_reproduced", O["fig5i-gain-enhancement-low-input"]["notes"] +
        " On a finer grid the critical scale is 1.04; no scale of the code's grid lies between 1.0 and 1.04." + NOPART)

j = O["fig5jl-pv-sst-ratio-robust"]
j.update(outcome="not_reproduced", measured=[0.97, 1.0], notes=(
    "Rates first diverge at W_PV/(W_PV+W_SST) = 1.0 (from input 22.0), within the tolerance of 0.95, on the code's grid and on"
    " a grid of 0.01 steps from 0.70 to 0.99. On the finer grid the pyramidal rate changes continuously up to 0.96 (no 0.01"
    " step carries more than 0.42 of the change over its 0.05 interval; the rate at input 20 rises from 5.02 at 0.80 to"
    " 14.81 at 0.96) and falls in one step between 0.96 and 0.97 (14.81 to 3.79), so the first discontinuous change of the"
    " rates is at 0.97, outside 0.8 +- 0.08. The transition input jumps first at 0.94 under 30/sqrt(2 pi) and at 0.98 under"
    " 30 sqrt(2/pi), and never under the two other readings of E-E stability, also outside the tolerance. Below the"
    " bifurcation the transition input rises with the ratio under the summed-profile reading (2.0 to 4.6) and under"
    " 30 sqrt(2/pi) falls from 70.3 at 0 to 18.1 at 0.91 and then rises; under the two other readings it has at most one"
    " finite value, so that test is empty. Measured gives the first discontinuous change of the rates (0.97) and the first"
    " divergence (1.0). Changed from partially reproduced after the first verification: the criterion has no partial case,"
    " and the bifurcation is now located by a finer rule."))
j["deviations"] = [
    "A discontinuous change is located on a grid of ratios five times finer than the code's (0.70 to 0.99 in steps of 0.01):"
    " the rate profile (pyramidal rate at input 20 or 80) changes discontinuously at a step that carries more than 80% of"
    " the change over its 0.05 interval, when that change is more than 10% of the rate; the transition input does when it"
    " appears, vanishes or moves by more than 5 a.u. in one step. The claims file says only changes discontinuously; this"
    " rule replaces the factor-of-two rule of the first version, which the verifier found too coarse for a 0.05 grid.",
    "PV_SST_ratio is run with input steps of 0.1, as run_main_condition and VIP_SST_scale, in place of the code's 0.01; the"
    " 21 ratios are the code's, and the finer ratios are added.",
    "Only the runs with the VIP-to-SST connection are made; the code's second set without it serves the gain plot of"
    " Figure 5l."]

F = R["findings"]
assert F[7]["kind"] == "code_mismatch"
F[7]["statement"] = ("The Methods describe the GLM cost as squared error plus an L1 penalty fitted by iteratively reweighted"
    " least squares; the code fits a Poisson likelihood with statsmodels' elastic net (L1 weight 1) with maxiter 200, at which"
    " the fit stops before convergence. At the cross-validated penalty statsmodels keeps 14, 16 and 6 terms for Vip, Sst and"
    " Cux2, and a converged solver of the same objective keeps 23, 22 and 10; statsmodels' objective is higher for every"
    " model and its largest violation of the optimality conditions is 0.04 to 0.85, where the converged solver's is 0. The"
    " number of non-zero terms the paper reports depends on the iteration limit.")
assert F[5]["kind"] == "methods_unavailable"
F[5]["statement"] = ("Question for the authors: how was the E-E stability of Figure 5g and 5j computed? The code at commit"
    " 2994d41 plots a stability matrix but holds no function that computes it, and the formula for the Fourier transform"
    " G(x, n) of the connection profile is garbled in the published text (\"30 2 π\"). Taking E-E stability as"
    " g_E W_EE G_EE(0) - 1 with g_E = 2kI, G_EE(0) = 30 sqrt(2 pi), the sum of the code's own profile, gives a transition"
    " at inputs of 3 to 5 a.u.; 30/sqrt(2 pi) or 30/(2 pi) gives none below 80; 30 sqrt(2/pi) gives 54, as the figure shows."
    " Which normalisation of G, and which gain, did the figure use?")
F[6]["statement"] = ("Question for the authors: how was the bifurcation near W_PV/(W_PV+W_SST) = 0.8 in Figure 5j to 5l"
    " identified? Running PV_SST_ratio of the published code on ratios 0.01 apart, the pyramidal rate rises continuously"
    " from 0.65 (3.75 at input 20) to 0.96 (14.8), falls in one step at 0.97 (3.8), and the rates diverge first at 1.0; the"
    " attempt found no discontinuous change near 0.8 under any of four readings of the E-E stability.")
yaml.safe_dump(R, open(P, "w"), sort_keys=False, allow_unicode=True, width=110)
PYEOF
python $TMPDIR/dev/record.py && grep -n "Three of four\|holds in part\|just below" attempts/millman-2020-02.yaml
```

```
Exit code 1
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/verif.py <<'PYEOF'
import yaml
P = "attempts/millman-2020-02.yaml"
R = yaml.safe_load(open(P))
res = []
def add(claim, agrees, outcome, reason, response):
    res.append(dict(claim=claim, agrees=agrees, outcome=outcome, reason=reason, response=response))
NC = "No change."
add("manifest-sessions", True, "reproduced", "Cell 15: all 35 of 35 manifest VISp sessions are found with matching genotype and depth. Mouse counts match per line (Vip 3, Sst 5, Cux2 4, Rorb 3, Rbp4 3, Ntsr1 4).", NC)
add("fig2a-majority-responsive", True, "reproduced", "Cell 19: the pooled fraction is 0.645 under the Methods test and 0.647 under the code's. 5 of 6 lines are above 0.5 (Ntsr1 0.444). Stable across the five seeds. (Problem 4) A cell with no events gets obs = 0, and every shuffle is 0, so p = 0 and the cell counts as responsive; the strict \">\" with tied statistics also pushes p down for very sparse cells. The notebook never reports how many cells have no events.",
    "A cell with no event in any trial is now given p = 1 (millman.py chisq_pvalues). The notebook prints the cells without events (none) and those with events in only 1 to 3 trials (none), so the outcome and every number are unchanged.")
add("fig2b-vip-low-contrast-front-to-back", True, "not_reproduced", "Cell 21: 0.706 of 34 responsive Vip cells count (0.667 with the code's test), below the 75% floor. No responsive Vip cell peaks at 45°. The variant gives 0.882, which is reported only.", NC)
add("fig2c-vip-greatest-bias", False, "not_reproduced", "Cell 24: Vip has the largest r_bias under every reading. Its direction is −26.3° at 5% and −42.7° at 10%, outside the criterion's 22.5° bound under every reading and both O1/O2 variants.",
    "Changed to not reproduced: the criterion has no partial case and its direction part fails under every reading. The notes say the greatest-bias part holds.")
add("fig2s1a-vip-bias-consistent", True, "not_reproduced", "Cell 27: the counts match (6 sessions, 3 mice). Only 3 of 6 session vector sums lie within 45° (−47°, −63°, and an undefined angle with r=0 from n=2). Partial needs 5 of 6. (Problem 5) The O1 code variant was not run; the claim hangs on sessions of 2 to 5 cells. (Problem 9) One session's angle (90°, r = 0, n = 2) is undefined but is counted as a failure.",
    "Added the code's responsive cells (3 of 6 within 45 degrees) and the count over the 5 sessions with a defined direction (3 of 5). Outcome unchanged.")
add("fig2s1b-running-not-direction-selective", True, "reproduced", "Cell 29: the Vip mean is 0.124 under reading (a) and 0.125 under (b), against chance 0.125 with balanced classes, so within 0.05. Same for all seeds and all lines.", NC)
add("fig2d-vip-suppressed-by-contrast", False, "not_reproduced", "Cell 31: Vip has the largest fraction under both readings. Code reading: Vip 0.190 is short of 2 × Cux2 (0.098). Legend reading: Cux2 0.160 and Rbp4 0.154 exceed 10%. (Problem 3) The legend asks for family-wise error < 0.05. The legend reading uses an uncorrected per-cell 0.05. A corrected threshold could flip the outcome and was not run.",
    "Ran the legend reading at the family-wise error the legend states: Bonferroni over each line's cells gives Vip 0.111 and the other lines 0.006 to 0.018, so the criterion holds; Holm per line and Bonferroni over all 1495 cells give the same, under all five seeds. Changed to reproduced.")
add("fig2s2-vip-fluorescence-suppression", True, "reproduced", "Cell 33: n = 63 (expected 63 ± 6.3). Reading (a): +0.149 ± 0.024 at 5% and −0.042 ± 0.012 at 80%. Reading (b) passes as well.", NC)
add("fig2e-vip-low-sst-high", True, "reproduced", "Cell 37: Vip LP 0.941. Sst HP 0.952 to 0.968 under both readings, all seeds and both O2 variants.", NC)
add("fig2e-pyramidal-layer-progression", False, "not_reproduced", "Cell 39: Cux2 HP 0.433 is the lowest and p < 0.05 against both deep lines. But Rbp4 (0.714) and Ntsr1 (0.811) are below the 90% \"almost exclusively\" threshold under both readings.",
    "Changed to not reproduced: the criterion has no partial case. The notes say the progression holds and its end point does not.")
add("fig2e-layer4-both-preferences", True, "reproduced", "Cell 41: Rorb LP 0.290 and HP 0.629 under (a); 0.310 and 0.614 under (b).", NC)
add("fig2c-l23-bias-low-contrast", True, "partially_reproduced", "Cell 25: Cux2 exceeds the bound at 5% (6.8°) and 10%, but the 10% angle is 24.9° (> 22.5°). No exceedance at 20 to 80%, and no deep line exceeds the main (2994d41) bound. This is the \"one of 5% and 10% only\" clause.", NC)
add("fig2-sst-weak-selectivity", False, "not_reproduced", "Cells 43 and 44: Sst median gOSI and DSI are below all four pyramidal lines. But the Sst vector sum exceeds the null bound at 60% (0.317 vs 0.272) and 80% (0.365), with and without the 250 µm session. (Problem 5) The O1 code variant was not run.",
    "Changed to not reproduced: the criterion has no partial case. Added the code's responsive cells, which give the same (bounds 0.273 and 0.301).")
add("fig2-pyramidal-selective-tile-directions", False, "not_reproduced", "Cell 45: tiling holds. Median DSI of Rbp4 (0.468) is below Vip (0.494). (Problem 5) The pyramidal claim fails on margins that the code's set (36 Vip cells instead of 34) could reverse: DSI Rbp4 0.468 vs Vip 0.494, and gOSI(θ) 0.303 vs 0.311.",
    "Changed to not reproduced: the criterion has no partial case. Added the code's responsive cells: DSI Rbp4 0.467 against Vip 0.486 and gOSI (theta) 0.300 against 0.311, so the margins do not reverse.")
add("fig2-transition-near-20-percent", True, "reproduced", "Cell 47: 5 of 6 lines have their largest change at 10–20 or 20–40%. Vip's is at 5–10%.", NC)
add("fig3-running-increases-activity", True, "reproduced", "Cell 51: running exceeds stationary in all 4 lines under reading (b), but only 3 under (a), where Vip reverses. The Vip difference is not significant (Wilcoxon p = 0.42, 18 cells with data). (Problem 8) Sessions with no condition meeting the 4 running / 4 stationary rule still count toward sessions. Only 18 of 32 Vip cells contribute, which is not stated. (Problem 5) The O1 code variant was not run for the Figure 3 claims.",
    "A session now counts only when it contributes a condition, and the notebook prints the cells with data per line (Vip 18 of 32); the result text says so. Added the code's responsive cells (four lines under reading b). Outcome unchanged.")
add("fig3-vip-running-front-to-back", True, "reproduced", "Cell 53, responsive cells: the running peak is 0°/5% (0.0103). Stationary there is 0.0020, above 0 and below running. No other stationary condition exceeds 2 SE. The all-cells variant peaks at 315°.",
    "Added the code's responsive cells, which give the same. Outcome unchanged.")
add("fig3-sst-running-high-contrast", False, "not_reproduced", "Cell 55: running exceeds stationary at high contrast. With the 250 µm session the tuning peaks at 0°, but min/peak is 0.468 (< 0.5). Without it the peak is at 45°.",
    "Changed to not reproduced: the criterion has no partial case. Added the code's responsive cells, which give the same Sst values.")
add("fig3-cux2-low-over-high", True, "reproduced", "Cell 58: low > high, running and stationary, under both readings. All 8 directions are above 0 at low contrast while running.", "Added the code's responsive cells, which give the same.")
add("fig3-rorb-comparable-across-contrast", True, "not_reproduced", "Cell 59: (a) ratios are 2.20, 1.11 and −0.52; (b) 1.00, 0.71 and 1.80. Neither reading has all three in 0.67–1.5.", "Added the code's responsive cells, which also fail. Outcome unchanged.")
add("fig3-low-contrast-enhancement-specific", True, "reproduced", "Cell 61: Vip and Cux2 enhancement each exceed Sst and Rorb under both the difference and the ratio.", "Added the code's responsive cells, which give the same.")
add("fig4-glm-sparse-weights", False, "not_reproduced", "Cell 66: no combination of readings passes for all three lines. Cux2 has 5 to 10 non-zero terms everywhere, below 10.8. (Problem 7) The penalty is chosen with the notebook's own proximal solver but then applied to statsmodels (maxiter 200). The two disagree a lot. The statsmodels fit is probably not converged; the term sets are solver-dependent.",
    "Changed to not reproduced: the criterion has no partial case. Added the objective and the largest violation of the optimality conditions at the chosen penalty: statsmodels' fit is not converged (violation 0.04 to 0.85, objective higher than the converged solver's for every model). Added the Sst model without the 250 um session; no combination holds with it either.")
add("fig4b-vip-glm-terms", True, "partially_reproduced", "Cell 68: 7 or 8 of the 8 groups are non-zero under every reading. The named terms are the largest only in the statsmodels fit, which has 7 of 8 groups.", NC)
add("fig4c-sst-glm-terms", True, "partially_reproduced", "Cell 69: the high-contrast and dir0 terms are non-zero everywhere. At least 6 running × direction terms appear only in the statsmodels fit, and there the named terms are never the largest. The O2 variant was not run (Problem 6).",
    "Fitted the Sst model without the 250 um session; the pattern is the same (statsmodels: all 8 running by direction terms, con40xrun +0.73 above direction 0 +0.26). Outcome unchanged.")
add("fig4d-cux2-glm-terms", True, "not_reproduced", "Cell 70: at most 3 of 8 direction terms are non-zero under every reading, so even the partial clause fails.", NC)
add("fig5c-model-reproduces-tuning", True, "reproduced", "ssn cell 4: VIP at input 80 is below its zero-input rate for all 6 directions. The VIP maximum is at 0° and input 9.5, below the SST peak input (80).", NC)
add("fig5d-vip-sst-ablation-gain", False, "not_reproduced", "ssn cell 6: the VIP peak at 9.5 is within 10 ± 1, and the ablation lowers Pyr, PV and VIP. But Pyr and PV gain peak at 5.6 and 5.7, more than 1 a.u. from the VIP peak.",
    "Changed to not reproduced: the criterion has no partial case.")
add("fig5e-pv-weak-sst-strong-inhibition", True, "reproduced", "ssn cell 8: PV dominates at 0.1 and SST at 80 (crossover at 13). From 15 to 80, the added inhibition is 0.967 of the added external input.", NC)
add("fig5g-isn-transition-and-critical-weight", True, "blocked", "ssn cell 10: the critical scale lies between 1.0 (−0.61, stable) and 1.1 (−0.672), consistent with the paper normalising the critical value to 1.0. The ISN transition depends on G(0), which is garbled in the text. None of the three readings run lands near 52.5, but a fourth, untried reading probably does. (Problem 1) 30·√(2/π) ≈ 23.94 fits the flattened text as well as 30/√(2π) does; it gives 0.0709 per unit input against the 0.0717 needed, and I reaches 14.11 near input 54. This could move fig5g to reproduced and change the transition-input part of fig5jl.",
    "Ran the fourth reading: the transition is at 54.0 at every scale below the critical one and at 21.9 above it, and a finer grid of scales puts the critical weight between -0.629 and -0.635. Kept blocked: the four readings give different outcomes, and 30 sqrt(2pi), the sum of the code's own connection profile, gives a transition at 3 to 5; only the match with the figure supports 30 sqrt(2/pi). The question to the authors now names all four readings.")
add("fig5i-gain-enhancement-low-input", False, "not_reproduced", "ssn cell 12: the peak gain difference rises to scale 0.6 (0.434) and then falls (0.219 at scale 1.0), so it is not monotonic.",
    "Changed to not reproduced: the criterion has no partial case.")
add("fig5jl-pv-sst-ratio-robust", False, "not_reproduced", "ssn cell 14: instability at ratio 1.0 is within tolerance (0.855 to 1.045). No bifurcation is found near 0.8: the first rate jump is at 1.0. The rule for \"discontinuous\" is the author's own, and the result could change under B1. (Problem 2) A factor-2 rate jump between neighbouring ratios is too coarse for a 0.05 grid. The \"decreasing below the bifurcation\" check is also vacuous for two of the readings, which have at most one finite value.",
    "Changed to not reproduced: the criterion has no partial case. Replaced the factor-of-two rule: ratios 0.70 to 0.99 are run 0.01 apart and a change counts as discontinuous when it stays in one fine step. The rates change continuously up to 0.96 and jump at 0.97; the transition input jumps first at 0.94 or 0.98 depending on the reading; none is near 0.8. The fourth reading was added, and the notebook prints how many finite values each reading's decreasing test has.")
R["verifications"] = [dict(
    date="2026-12-11", kind="agent",
    by="Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)",
    reviewed=("Round 1. The first executed notebooks with the conclusion cells and the summary removed, the helper modules"
              " millman.py and ssn.py, and the claims file, with the paper's full text. The verifier tested chisq_pvalues on"
              " synthetic input and checked the dandiset's file list. It had no attempt record. Its report is"
              " transcripts/millman-2020/verifier-1-report.md. It also asked for the ported functions to be printed beside the"
              " paper's code; the main notebook now prints them (cell tagged code-ports)."),
    results=res)]
yaml.safe_dump(R, open(P, "w"), sort_keys=False, allow_unicode=True, width=110)
print(len(res))
PYEOF
python $TMPDIR/dev/verif.py; python tools/entry.py check entries/millman-2020 2>&1 | tail -15; date -u
```

```
31
0 error(s)
Fri Dec 11 03:36:18 UTC 2026
```

**Agent calls Bash**

```bash
ls tools; grep -n "def cmd_\|add_parser\|subparsers" tools/entry.py | head -20
```

```
__pycache__
agent_run.py
api_schemas
archive_transcripts.sh
archives
author_notes.py
authors.py
backfill_summaries.py
blind.sh
build_dryad_targets.py
build_ebrains_targets.py
build_figshare_targets.py
build_openneuro_targets.py
build_osf_targets.py
build_physionet_targets.py
build_reuse_targets.py
build_site.py
build_sparc_targets.py
build_targets.py
build_zenodo_targets.py
[... 34 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "attempts/\|attempt.schema\|def check" tools/entry.py | head -20; python - <<'EOF'
import json, yaml, jsonschema
s=json.load(open('schemas/attempt.schema.json'))
r=yaml.safe_load(open('attempts/millman-2020-02.yaml'))
v=jsonschema.Draft202012Validator(s) if '2020' in s.get('$schema','') else jsonschema.Draft7Validator(s)
errs=list(v.iter_errors(r)); print(len(errs)); [print(e.message[:200]) for e in errs[:5]]
EOF
```

```
182:def check(entry_dir: Path) -> Report:
0
```

**Agent calls Bash**

```bash
ls tests | head -30; grep -rln "attempts" tests | head
```

```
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
test_run_requests.py
test_runner.py
tests/test_build_site.py
tests/test_readme_row.py
tests/test_runner.py
tests/test_intake.py
```

**Agent calls Bash**

```bash
sed -n 182,200p tools/entry.py; grep -n "outcome\|verification\|em dash\|rather" tools/entry.py | head -30
```

```
def check(entry_dir: Path) -> Report:
    report = Report()
    rel = entry_dir.relative_to(ROOT)
    entry = validate(report, entry_dir / "entry.yaml", "entry")
    if entry is None:
        return report
    if entry.get("name") != entry_dir.name:
        report.error(rel / "entry.yaml", f"name {entry.get('name')!r} must match the directory name")

    listed = [n["path"] for n in entry.get("notebooks", [])]
    present = sorted(p.name for p in entry_dir.glob("*.ipynb"))
    for name in sorted(set(present) - set(listed)):
        report.error(rel / name, "notebook is not listed in entry.yaml")
    for name in sorted(set(listed) - set(present)):
        report.error(rel / "entry.yaml", f"listed notebook {name!r} does not exist")
    helpers = entry.get("helpers", [])
    for name in helpers:
        if not (entry_dir / name).is_file():
            report.error(rel / "entry.yaml", f"listed helper {name!r} does not exist")
317:        recorded = [o.get("claim") for o in attempt.get("outcomes", [])]
[... 29 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "—\|rather" attempts/millman-2020-02.yaml entries/millman-2020/README.md entries/millman-2020/*.py | head; python - <<'EOF'
import json
for n in ["reproduce_millman_2020.ipynb","ssn_model.ipynb"]:
    nb=json.load(open('entries/millman-2020/'+n))
    for i,c in enumerate(nb['cells']):
        s=''.join(c['source'])
        if '—' in s or 'rather' in s: print(n,i)
EOF
git status --short 2>/dev/null | head
```

```
(Bash completed with no output)
```

**Agent**

Round 1 is done. Ten outcomes changed. The entry re-ran cleanly with `python tools/entry.py all entries/millman-2020`: the main notebook took 1720 s and the model notebook 514 s, and `check` reports 0 errors. I checked the executed outputs against every revised conclusion and the record, and they match.

**Outcomes that changed**
- **fig2d-vip-suppressed-by-contrast: partially reproduced → reproduced.** The verifier was right that the legend reading had been run without the family-wise correction the legend asks for. With a Bonferroni correction over each line's cells, Vip is 0.111 and the other lines are 0.006 to 0.018, so the criterion holds. Holm's correction and Bonferroni over all 1495 cells give the same answer, and so do all five seeds. The verifier had marked this claim not reproduced.
- **Partially reproduced → not reproduced:** fig2c-vip-greatest-bias, fig2e-pyramidal-layer-progression, fig2-sst-weak-selectivity, fig2-pyramidal-selective-tile-directions, fig3-sst-running-high-contrast, fig4-glm-sparse-weights, fig5d, fig5i and fig5jl. None of these criteria defines a partial case, and each fails, so I took the verifier's reading. Each claim's notes say which parts still hold.
- **fig5g stays blocked.** I ran the fourth reading of G(0) the verifier suggested, 30·√(2/π). It puts the transition at 54 at every scale below the critical one, and a finer scale grid puts the critical weight at −0.629 to −0.635. But 30·√(2π), which is the sum of the code's own connection profile, puts the transition at 3 to 5. The only thing favouring the new reading is that it matches the figure, so I adopted neither. The question for the authors now lists all four readings.

**Added or corrected**
- **Cells with no events:** these now get p = 1. Neither the 35 sessions nor the 1495 cells include one without events or with events in only 1 to 3 trials, so no number changed.
- **The code's responsive cells** are now run for fig2s1a, both selectivity claims and all Figure 3 claims. No outcome changes. The margins the verifier thought could flip did not: Rbp4's median DSI is 0.467 against Vip's 0.486.
- **Undefined angle in fig2s1a:** the session with a vector sum of length 0 is now marked. Excluding it gives 3 of 5 sessions within 45°, still a fail.
- **Figure 3 counts:** a session now counts only if it contributes at least one condition. The notebook prints how many cells have data, for example 18 of 32 Vip cells.
- **Sst GLM without the 250 µm session** is now fitted. The pattern is the same.
- **statsmodels convergence:** the notebook now shows that statsmodels' fit at maxiter 200 has not converged. Its objective is higher than the converged solver's for every model, and its largest violation of the optimality conditions is 0.04 to 0.85, against 0. I added these numbers to the existing GLM finding.
- **fig5jl bifurcation rule:** the factor-of-two rule is replaced by a 0.01-step ratio grid. The rates change smoothly up to 0.96 and first jump at 0.97, far from the paper's 0.8. The notebook also shows how many finite values each reading's "decreasing" test has, so an empty test is visible.
- **Paper's code beside the ports:** the main notebook has a new cell (tagged `code-ports`) that prints the paper's original functions so they can be compared with the ports.
- The round is recorded under `verifications` with all 31 claims. The two "question for the authors" findings (Figure 5g and 5j to 5l) are updated. Conclusions, summaries, the README and `ssn.py` are updated to match.

**Not done**
- No questions went to `questions/millman-2020.yaml`, because the verifier reported no place where the claims file misreads the paper.
- No critical findings exist, so there was no findings review to record.
- `runtime_minutes` for the main notebook still says 54, although this run took 29 minutes. Changing it now would force the next run to execute again; the model notebook's value is updated to 10.
- Nothing is committed.

## End of run

66 turns, 76 minutes, $5.55 at API prices, result: success.
