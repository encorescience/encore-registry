# cowley-2024 · verifier-2 · run 48950015892

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  ls -la; ls paper docs 2>/dev/null; cat round-1-report.md
```

```
total 392
drwxr-xr-x 6 runner runner   4096 Dec 12 10:10 .
drwxr-xr-x 8 runner runner   4096 Dec 12 10:10 ..
crw-rw-rw- 1 nobody nogroup  1, 3 Dec 12 07:56 .bash_profile
crw-rw-rw- 1 nobody nogroup  1, 3 Dec 12 07:56 .bashrc
drwxr-xr-x 5 runner runner   4096 Dec 12 10:10 .claude
-rw-r--r-- 1 runner runner      0 Dec 12 10:10 .env
-rw-r--r-- 1 runner runner      0 Dec 12 10:10 .env.development
-rw-r--r-- 1 runner runner      0 Dec 12 10:10 .env.development.local
-rw-r--r-- 1 runner runner      0 Dec 12 10:10 .env.local
-rw-r--r-- 1 runner runner      0 Dec 12 10:10 .env.production
-rw-r--r-- 1 runner runner      0 Dec 12 10:10 .env.production.local
-rw-r--r-- 1 runner runner      0 Dec 12 10:10 .env.test
-rw-r--r-- 1 runner runner      0 Dec 12 10:10 .env.test.local
drwx------ 2 runner runner   4096 Dec 12 10:10 .git
crw-rw-rw- 1 nobody nogroup  1, 3 Dec 12 07:56 .gitconfig
crw-rw-rw- 1 nobody nogroup  1, 3 Dec 12 07:56 .github
-rw-r--r-- 1 runner runner      0 Dec 12 10:10 .gitmodules
crw-rw-rw- 1 nobody nogroup  1, 3 Dec 12 07:56 .idea
crw-rw-rw- 1 nobody nogroup  1, 3 Dec 12 07:56 .mcp.json
[... 91 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat README.md; head -50 cowley-2024.yaml; echo ----; cat cowley-2024-02.yaml
```

```
<persisted-output>
Output too large (48.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/fed076db-f641-4073-a555-978d05bab43f/tool-results/b6wxhk9hj.txt

Preview (first 2KB):
# Cowley, Calhoun, Rangarajan, Ireland, Turner, Pillow & Murthy (2024) from dandiset 000951

Tests the findings of [Cowley et al. (2024)](https://doi.org/10.1038/s41586-024-07451-8) that can
be tested on [DANDI:000951](https://dandiarchive.org/dandiset/000951/0.240418.2218), version
0.240418.2218, with the trained networks the paper released
([murthylab/one2one-mapping](https://github.com/murthylab/one2one-mapping) at commit
211e49886f74bd954866ded2474cace72187f4a6). The dandiset holds the courtship tracking, song and
reconstructed visual input of 459 pairs and 36 two-photon imaging sessions. The imaging files name
no LC type, and their stimulus image series all start at time 0 with no presentation onsets, so
the neural claims are blocked.

| Claim | Outcome |
|---|---|
| 459 courtship sessions, 75 control, counts per LC type | Reproduced |
| About 70% courtship frames in controls, 42% for LC9 | Not reproduced |
| Silencing LC10a or LC9 raises male-female distance, LC6 or LC26 lowers it | Partially reproduced |
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat README.md
```

```
# Cowley, Calhoun, Rangarajan, Ireland, Turner, Pillow & Murthy (2024) from dandiset 000951

Tests the findings of [Cowley et al. (2024)](https://doi.org/10.1038/s41586-024-07451-8) that can
be tested on [DANDI:000951](https://dandiarchive.org/dandiset/000951/0.240418.2218), version
0.240418.2218, with the trained networks the paper released
([murthylab/one2one-mapping](https://github.com/murthylab/one2one-mapping) at commit
211e49886f74bd954866ded2474cace72187f4a6). The dandiset holds the courtship tracking, song and
reconstructed visual input of 459 pairs and 36 two-photon imaging sessions. The imaging files name
no LC type, and their stimulus image series all start at time 0 with no presentation onsets, so
the neural claims are blocked.

| Claim | Outcome |
|---|---|
| 459 courtship sessions, 75 control, counts per LC type | Reproduced |
| About 70% courtship frames in controls, 42% for LC9 | Not reproduced |
| Silencing LC10a or LC9 raises male-female distance, LC6 or LC26 lowers it | Partially reproduced |
| LC10a +1.03 mm and LC6 -2.15 mm, the largest changes | Not reproduced |
| Blinding raises distance by 4.80 mm | Blocked: sessions not in the dandiset |
| Six LC types raise the proportion of sine song | Partially reproduced |
| LC10a and LC9 sing less of all three song types | Reproduced |
[... 48 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat cowley-2024-02.yaml
```

```
<persisted-output>
Output too large (40KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/fed076db-f641-4073-a555-978d05bab43f/tool-results/bq1lsq457.txt

Preview (first 2KB):
schema_version: 3
id: cowley-2024-02
datasets:
- archive: dandi
  id: 000951
  version: 0.240418.2218
  doi: 10.48324/dandi.000951/0.240418.2218
  relation: primary
paper: doi:10.1038/s41586-024-07451-8
date: 2026-12-11
entry: cowley-2024
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 36 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work--temp-work/fed076db-f641-4073-a555-978d05bab43f/tool-results/bq1lsq457.txt"
}
```

```
1	schema_version: 3
2	id: cowley-2024-02
3	datasets:
4	- archive: dandi
5	  id: 000951
6	  version: 0.240418.2218
7	  doi: 10.48324/dandi.000951/0.240418.2218
8	  relation: primary
9	paper: doi:10.1038/s41586-024-07451-8
10	date: 2026-12-11
11	entry: cowley-2024
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-5
19	    protocol: pilot-20
20	  runner:
[... 674 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -c "^- id:\|^  - id:" cowley-2024.yaml; grep -n "^ *- id:" cowley-2024.yaml | head -50; grep -c "^- claim:" cowley-2024-02.yaml; python3 - <<'E'
import json
for nb in ['01_behaviour_and_data','02_networks_on_courtship','03_networks_on_simple_stimuli','04_knockout_simulations']:
    d=json.load(open(nb+'.ipynb'))
    print(nb, len(d['cells']), [ (i,c['cell_type'],c.get('execution_count')) for i,c in enumerate(d['cells'])])
E
```

```
36
89:- id: methods-courtship-sessions
111:- id: methods-courtship-frames
138:- id: fig1e-distance-changes
165:- id: extfig1c-distance-values
188:- id: extfig1c-blind-larger
217:- id: fig1e-sine-proportion
240:- id: extfig1f-lc10a-lc9-less-song
251:- id: extfig1b-female-in-front
268:- id: extfig1g-control-years
296:- id: fig1f-behaviour-prediction
327:- id: fig1gh-mean-change-prediction
351:- id: extfig4d-ko-beats-do-nok-means
373:- id: extfig3d-ko-vs-do-nok-runs
402:- id: methods-imaging-flies
417:- id: extfig8a-reliable-combinations
447:- id: fig2-artificial-responses
471:- id: fig2e-noise-corrected-r2
498:- id: fig2e-ko-beats-other-networks
521:- id: extfig8b-all-runs
[... 22 more lines not kept]
```

**Agent**

I have the claims file (36 claims) and the attempt record (36 outcomes, no `critical` findings). Next I'm reading the notebook outputs.

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/dump.py <<'E'
import json,sys
d=json.load(open(sys.argv[1]))
for i,c in enumerate(d['cells']):
    print(f"\n##### CELL {i} [{c['cell_type']}]")
    src=''.join(c['source'])
    if c['cell_type']=='markdown': print(src)
    else:
        print("--src--"); print(src[:int(sys.argv[2]) if len(sys.argv)>2 else 600])
        for o in c.get('outputs',[]):
            if 'text' in o: print(''.join(o['text']))
            elif 'data' in o:
                print(''.join(o['data'].get('text/plain','<non-text>')))
            elif o.get('output_type')=='error': print('ERROR',o['ename'],o['evalue'])
E
python3 $TMPDIR/dump.py 01_behaviour_and_data.ipynb 300 > $TMPDIR/nb1.txt; wc -l $TMPDIR/nb1.txt
```

```
665 /tmp/claude-1001/nb1.txt
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb1.txt"
}
```

```
1	
2	##### CELL 0 [markdown]
3	# Cowley et al. (2024): courtship behaviour and the dataset's contents (dandiset 000951)
4	
5	Paper: Cowley, Calhoun, Rangarajan, Ireland, Turner, Pillow & Murthy (2024), "Mapping model units to visual neurons reveals population code for social behaviour", Nature, doi:10.1038/s41586-024-07451-8.
6	Claims: `claims/cowley-2024.yaml`, written from the version of record (Europe PMC open access text, PMC11136655) and the Supplementary Tables PDF.
7	
8	Dataset: DANDI:000951, version 0.240418.2218 (doi:10.48324/dandi.000951/0.240418.2218). The paper cites the dandiset without a version, and this is the only published version; the draft has the same 1,413 assets and was last modified before this version was published, so the published version is pinned.
9	
10	This notebook checks the dataset against its description and tests the behavioural claims. The network claims are in `02_networks_on_courtship.ipynb` and `03_networks_on_simple_stimuli.ipynb`.
11	
12	| claim | here | status |
13	|---|---|---|
14	| methods-courtship-sessions | yes | tested |
15	| methods-courtship-frames | yes | tested |
16	| fig1e-distance-changes | yes | tested |
17	| extfig1c-distance-values | yes | tested |
18	| extfig1c-blind-larger | no | blocked: the CSTul blind and control sessions are not in the dandiset, and the claims file gives no archive. Ref. 9 (Calhoun et al. 2019) deposited its courtship data in Princeton DataSpace (ark:/88435/dsp01rv042w888); whether that deposit holds the blind CSTul sessions was not checked in this attempt |
19	| fig1e-sine-proportion | yes | tested |
20	| extfig1f-lc10a-lc9-less-song | yes | tested |
[... 646 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 $TMPDIR/dump.py 02_networks_on_courtship.ipynb 300 > $TMPDIR/nb2.txt; wc -l $TMPDIR/nb2.txt
```

```
524 /tmp/claude-1001/nb2.txt
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb2.txt"
}
```

```
1	
2	##### CELL 0 [markdown]
3	# Cowley et al. (2024): the trained networks on courtship frames from dandiset 000951
4	
5	Paper: doi:10.1038/s41586-024-07451-8. Claims: `claims/cowley-2024.yaml` (version of record, PMC11136655). Dataset: DANDI:000951 version 0.240418.2218, the only published version (see `01_behaviour_and_data.ipynb`).
6	
7	The networks are the paper's released weights, github.com/murthylab/one2one-mapping at commit 211e49886f74bd954866ded2474cace72187f4a6 (`saved_models/`), an input the claims file names (`data: with_inputs`). The `.keras` files were written by Keras 2 and do not load in Keras 3, so `cowley.Net` reads the weights file and evaluates the architecture of `classes/class_model.py`; a numpy forward pass and a Keras 3 forward pass of the vision network are compared below. The network input is the dataset's own reconstructed visual input (`Reconstructed stimuli`, 64 x 256 per frame), cropped to 64 x 228 as the code does.
8	
9	Test frames (shared detail S, reading a): per session, four 3-s windows of courtship frames drawn at random within one image chunk (1,664 frames), about 6 min of test frames per type where the paper used 15 min. These frames were mostly training frames for the released weights (reading S a); retraining on a new split (reading S b) is not run.
10	
11	| claim | status |
12	|---|---|
13	| fig1f-behaviour-prediction | tested |
14	| fig1gh-mean-change-prediction | tested |
15	| extfig4d-ko-beats-do-nok-means | tested |
16	| extfig3d-ko-vs-do-nok-runs | tested |
17	| fig3a-units-respond | tested |
18	| fig3b-no-single-unit-code | tested |
19	| extfig11-one-hot | tested |
20	| fig4-single-inactivation-small | tested |
[... 505 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 $TMPDIR/dump.py 03_networks_on_simple_stimuli.ipynb 250 > $TMPDIR/nb3.txt; python3 $TMPDIR/dump.py 04_knockout_simulations.ipynb 400 > $TMPDIR/nb4.txt; wc -l $TMPDIR/nb3.txt $TMPDIR/nb4.txt
```

```
493 /tmp/claude-1001/nb3.txt
   86 /tmp/claude-1001/nb4.txt
  579 total
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb3.txt"
}
```

```
1	
2	##### CELL 0 [markdown]
3	# Cowley et al. (2024): the trained networks on the paper's simple stimulus sequences
4	
5	Paper: doi:10.1038/s41586-024-07451-8. Claims: `claims/cowley-2024.yaml`. These claims rest on the paper's code repository, github.com/murthylab/one2one-mapping at commit 211e49886f74bd954866ded2474cace72187f4a6: the saved KO, DO and noKO networks (`saved_models/`) and the three simple sequences (`stimuli/simple_seqs/`: vary size, vary position, vary rotation). The claims file marks them `data: elsewhere`; they use no data from dandiset 000951 (DANDI:000951 version 0.240418.2218 is the dataset of this entry, used in notebooks 01 and 02).
6	
7	| claim | status |
8	|---|---|
9	| fig3g-size-encoders | tested |
10	| fig3g-distributed-code | tested |
11	| fig4d-size-forward-sufficient-necessary | tested |
12	| fig4e-pslow-all-but-two | tested |
13	| fig4f-simple-stimuli-contributors | tested |
14	| extfig6d-neural-consistency | tested |
15	| extfig5c-behaviour-consistency | tested |
16	| fig3e-variance-decomposition | tested |
17	| fig3d-tuning-examples | tested |
18	| fig5bc-connectome-sharing | blocked: not attempted (see the section before the summary) |
19	
20	##### CELL 1 [code]
[... 474 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb4.txt"
}
```

```
1	
2	##### CELL 0 [markdown]
3	# Cowley et al. (2024): the knockout-training simulations of Extended Data Figure 2
4	
5	Paper: doi:10.1038/s41586-024-07451-8. Claims: `claims/cowley-2024.yaml`, claim extfig2-simulation-recovery (`data: elsewhere`). The simulations are the paper's own scripts, `code/extfig2_KO_simulations/script_linearnetwork_samebottleneck.py` (8 hidden units, all silenced) and `script_linearnetwork_diffbottleneck.py` (16 hidden units, the first 8 silenced), from github.com/murthylab/one2one-mapping at commit 211e49886f74bd954866ded2474cace72187f4a6. They use no data from dandiset 000951 (DANDI:000951 version 0.240418.2218, the dataset of this entry).
6	
7	Each script is run as published except for its random seed (`seed_index = 314159` in the script), which is replaced by the claim's seed plus 1000 k for k = 0 to 9 (the criterion asks for 10 seeds); the script's own seed is run as a variant. The scripts' printed progress is discarded; their result lists (`R2s_behavior_KO`, `R2s_behavior_noKO`, `R2s_neural_KO`, `R2s_neural_noKO`) are read.
8	
9	| claim | status |
10	|---|---|
11	| extfig2-simulation-recovery | tested |
12	
13	##### CELL 1 [code]
14	--src--
15	import os, io, zlib, contextlib, time
16	os.environ["TF_CPP_MIN_LOG_LEVEL"] = "3"
17	import matplotlib
18	matplotlib.use("Agg")
19	import numpy as np
20	import pandas as pd
[... 67 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 1,88p cowley-2024.yaml; sed -n 783,811p cowley-2024.yaml; sed -n 919,1000p cowley-2024.yaml
```

```
# Claims for Cowley, Calhoun, Rangarajan, Ireland, Turner, Pillow & Murthy (2024), Nature,
# "Mapping model units to visual neurons reveals population code for social behaviour",
# doi:10.1038/s41586-024-07451-8, on dandiset 000951 ("Dataset for Mapping model units to visual
# neurons reveals population code for social behavior"; behavioural and cell population imaging
# data of Drosophila melanogaster).
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-09,
# protocol pilot-20 as stated in docs/protocol.md (Reader, steps 1 to 4).
#
# Text read. The version of record, as the open access JATS text from Europe PMC (PMC11136655):
# main text, Methods, the legends of Figures 1 to 5 and of Extended Data Figures 1 to 12, data and
# code availability. The supplement read is the Supplementary Tables PDF (41586_2024_7451_MOESM1_ESM;
# genetic lines of the silencing and imaging experiments). The figures themselves are not under
# paper/ (no PDF of the article), so no value below is read from a figure: values shown only in a
# figure (the R2 of Figure 1f, the correlations of Figure 1g,h and Extended Data Figure 4) have no
# expected number. The reference list is not in the text read; references cited by number (for
# example ref. 59 for the noise-corrected R2) are named by number.
#
# Code read. github.com/murthylab/one2one-mapping at commit 211e49886f74bd954866ded2474cace72187f4a6
# (2025-01-10), linked in Code availability. It holds the trained weights of the 10 knockout (KO),
# 10 dropout (DO) and 10 no-knockout (noKO) networks (saved_models/, Keras), the network class
[... 162 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n -i "16 hidden\|diffbottleneck\|not silenced\|unsilenced\|contribute little\|Extended Data Fig. 2\b" paper/*.txt | head; grep -n -i -o ".\{600\}one-to-one mapping (predicting both.\{400\}" paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import json
for nb in ['01_behaviour_and_data','02_networks_on_courtship','03_networks_on_simple_stimuli','04_knockout_simulations']:
    d=json.load(open(nb+'.ipynb'))
    print(nb, json.dumps(d['metadata'])[:600])
    for c in d['cells'][:3]:
        print('  cellmeta', json.dumps(c.get('metadata'))[:300])
E
grep -n "def sample_session\|def r2\|windows\|N_WINDOWS" cowley.py | head -20
```

```
01_behaviour_and_data {"kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"}, "language_info": {"codemirror_mode": {"name": "ipython", "version": 3}, "file_extension": ".py", "mimetype": "text/x-python", "name": "python", "nbconvert_exporter": "python", "pygments_lexer": "ipython3", "version": "3.13.18"}}
  cellmeta {}
  cellmeta {"execution": {"iopub.execute_input": "2026-12-12T08:02:17.274984Z", "iopub.status.busy": "2026-12-12T08:02:17.274825Z", "iopub.status.idle": "2026-12-12T08:02:18.871619Z", "shell.execute_reply": "2026-12-12T08:02:18.870662Z"}}
  cellmeta {}
02_networks_on_courtship {"kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"}, "language_info": {"codemirror_mode": {"name": "ipython", "version": 3}, "file_extension": ".py", "mimetype": "text/x-python", "name": "python", "nbconvert_exporter": "python", "pygments_lexer": "ipython3", "version": "3.13.18"}}
  cellmeta {}
  cellmeta {"execution": {"iopub.execute_input": "2026-12-12T08:06:30.830614Z", "iopub.status.busy": "2026-12-12T08:06:30.830464Z", "iopub.status.idle": "2026-12-12T08:06:33.754357Z", "shell.execute_reply": "2026-12-12T08:06:33.753345Z"}}
  cellmeta {}
03_networks_on_simple_stimuli {"kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"}, "language_info": {"codemirror_mode": {"name": "ipython", "version": 3}, "file_extension": ".py", "mimetype": "text/x-python", "name": "python", "nbconvert_exporter": "python", "pygments_lexer": "ipython3", "version": "3.13.18"}}
  cellmeta {}
  cellmeta {"execution": {"iopub.execute_input": "2026-12-12T09:01:34.332179Z", "iopub.status.busy": "2026-12-12T09:01:34.331939Z", "iopub.status.idle": "2026-12-12T09:01:34.607949Z", "shell.execute_reply": "2026-12-12T09:01:34.606906Z"}}
  cellmeta {}
04_knockout_simulations {"kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"}, "language_info": {"codemirror_mode": {"name": "ipython", "version":
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import json
for nb in ['01_behaviour_and_data','02_networks_on_courtship','03_networks_on_simple_stimuli','04_knockout_simulations']:
    d=json.load(open(nb+'.ipynb'))
    ts=[c['metadata']['execution'] for c in d['cells'] if c['cell_type']=='code' and 'execution' in c['metadata']]
    print(nb, ts[0]['iopub.execute_input'], ts[-1]['shell.execute_reply'], len(ts), sum(c['cell_type']=='code' for c in d['cells']))
E
```

```
01_behaviour_and_data 2026-12-12T08:02:17.274984Z 2026-12-12T08:06:29.217426Z 19 19
02_networks_on_courtship 2026-12-12T08:06:30.830614Z 2026-12-12T09:01:31.539919Z 18 18
03_networks_on_simple_stimuli 2026-12-12T09:01:34.332179Z 2026-12-12T09:48:08.104576Z 19 19
04_knockout_simulations 2026-12-12T09:48:10.709828Z 2026-12-12T10:05:30.991565Z 3 3
```

**Agent calls Bash**

```bash
cd  sed -n 138,164p cowley-2024.yaml; sed -n 217,239p cowley-2024.yaml; sed -n 268,295p cowley-2024.yaml; sed -n 647,701p cowley-2024.yaml
```

```
- id: fig1e-distance-changes
  statement: >-
    Silencing LC10a or LC9 increases the session-averaged male-to-female distance (failures to
    initiate chasing), while silencing LC6 or LC26 decreases it (stronger, more persistent
    chasing).
  source: Results, A deep network model of vision to behaviour, paragraph 3; Figure 1e (top) and
    Extended Data Figure 1c
  quote: >-
    we found that silencing LC10a neurons resulted in failures to initiate chasing, as
    male-to-female distances remained large over time ... we found similar results with silencing
    LC9 ... silencing LC6 and LC26 neurons resulted in stronger and more persistent chasing, as
    male-to-female distances remained small over time
  statistics:
  - test: permutation test, two-sided, against control sessions
    p: 0.05
    p_relation: "<"
    corrected: Benjamini-Hochberg false discovery rate
    n: more than 12 sessions per LC type
  criterion: >-
    Per session, the mean over all frames of the thorax-to-thorax distance (Extended Data Figure 1c,
[... 113 more lines not kept]
```

**Agent calls Bash**

```bash
cd  for r in 296,326 373,401 566,627 702,725 745,763 834,851; do sed -n ${r}p cowley-2024.yaml | sed -n '/criterion/,$p'; echo ====; done
```

```
criterion: >-
    Inputs from the dataset's tracks through the paper's reconstruction (Methods, Visual input
    reconstruction; classes/class_reconstruct.py; the size scale per the opening comment), 10
    most recent frames at 30 Hz, courtship frames per shared detail C, the network of shared
    detail R and frames per shared detail S. Outputs as in Methods, Courtship experiments (forward
    velocity projected on the thorax-to-head axis, lateral velocity rightward positive, angular
    velocity rightward positive), z-scored on control data as in training or converted back with
    the code's constants. R2 is the coefficient of determination, over test frames of all LC types
    and control (Extended Data Figure 3c pools 459 sessions; pooled frames, or the mean of the
    per-type R2 values its dots show) and, as a variant, over control frames only (Figure 1f). The "approximately" values carry the 10% tolerance. Reproduced when all three
    are within tolerance under one reading; partially reproduced when forward velocity is.
====
  criterion: >-
    Per run (models 0 to 9) and LC type, the R2 of forward velocity on that type's held-out frames
    (shared detail S), the KO model with the type's unit knocked out, DO and noKO with none.
    The legend does not say whether "outperformed" counts runs with the asterisk. Readings: (a) a
    significant paired one-sided permutation test across the 23 types (the legend's asterisk,
    difference in means), 1,000 runs; (b) a higher mean R2 over the 23 types. The tolerance of one
    run is chosen here for counts out of 10. Reproduced when both counts are within tolerance under
    one reading.
[... 79 more lines not kept]
```

**Agent**

**Verifier report, round 2: cowley-2024-02**

The claims file has 36 claims, and the attempt record has 36 outcomes, one per claim. All four notebooks carry execution timestamps from one complete run on 2026-12-12, 08:02 to 10:05.

### 1. Outcomes

I agree with all 36 stated outcomes. Each matches its criterion and the printed numbers.

The four outcomes that changed or were disputed after round 1 are now right:

- **extfig1c-distance-values, fig3e-variance-decomposition, extfig2-simulation-recovery:** now not reproduced. None of these criteria has a partial case.
- **extfig1c-blind-larger:** blocked by "other", not "data missing". I accept this. Ref. 9 names a Princeton DataSpace deposit that the attempt did not check.

Only extfig1g-control-years has `assumed: true`. The assumption (difference of means as the test statistic) is stated in its deviations and in NB01 cell 30. It is reasonable on its own. Two outcomes rest on the same kind of choice without being marked as assumed:

- **fig1e-distance-changes** rests on the difference of medians. Under means, none of the four named types is significant (NB01 cell 19), which is not reproduced. The record says picking the better of the two is "as the claims file allows". This criterion does not say "under one reading"; only the sine criterion does.
- **fig1e-sine-proportion** rests on means. Under medians it is 0 of 6 (NB01 cell 23).

The paper used one statistic for all of these tests. Under means alone, fig1e becomes not reproduced. Under medians alone, both the sine claim and extfig1g become not reproduced (NB01 cell 29: Pfast p = 0.082). fig1e should be marked `assumed: true`, and the record and README should say the three behavioural outcomes cannot all hold under one statistic. Author question (1) asks the right thing.

### 2. Sentences the printed numbers do not support

**Notebook text**

- **NB01 cell 4:** "the values run from about 4.7 to 42.8". Cells 3 and 8 print a range of 2.13 to 42.77. The finding in the record correctly says 2.1.
- **NB01 cell 17:** "the speed criterion admits 5 to 14% for any type". The cell 16 table runs from 2.0 (LC21) and 2.3 (LC10a) to 13.8 (LPLC2).
- **NB02 cell 0:** "about 6 min of test frames per type". Cell 3 prints 2.6 min (the smallest type) to 14.8 min (control). With 360 frames per session and 13 to 24 sessions per type, LC types get 2.6 to 4.8 min.
- **NB02 cell 29 (Summary) and the fig1f deviation in the record:** "2.6 min per LC type". This is the minimum, not a per-type value (cell 3 prints only the minimum and maximum).
- **NB02 cell 29 and the fig4bc notes in the record:** "LC13 contributes to neither angular velocity nor sine song". In cell 28, LC13's raw sine change is −0.14. Under reading a, negative changes are set to 1, so LC13 does contribute to sine. The sentence holds only under reading b. The outcome is unchanged, because the angular part (0.04) fails either way.
- **NB03 cell 22:** "all six song and forward-velocity pairs". These are 12 pairs: 4 outputs on 3 sequences (cell 21). The record words it correctly.

**Attempt record**

- **fig1f deviation:** "the two evaluations agree to 3e-6". NB02 cell 4 prints 4.05e-6.
- **finding-song-label-rate:** "runs on … to 23.6 times their length". NB01 cell 9 prints 23.6 labels per behaviour frame. At two labels per frame, that is about 11.8 times the track duration. The agreement of 0.98 to 0.998 comes from one session only.
- **finding-angular-jumps:** "reaches about 180 degrees per bin … in 449 of 459 sessions". The 449 in NB01 cell 10 counts sessions with any frame above 90°/bin. The smallest per-session maximum is 832°/s (cell 3).
- **finding-imaging-unlabelled and methods-imaging-flies:** "the subject description is the same text in every file". NB01 cell 11 shows only that it is the same length (915 characters) in all 36 files.
- **Verifications note:** "stopped by the time limit during notebook 04 … notebook 02 took 64 min". In the notebooks supplied, NB04 ran to completion (09:48 to 10:05), and NB02 took 55 min.

**README**

- The run times are low: NB02 "about 45 minutes" took 55 here, NB03 "about 30 minutes" took 47 (the tuning bank alone is 2,397 s, cell 24), and NB04 "about ten minutes" took 17.

Everything else in the conclusions, the Summary sections, the README and the record notes matches the outputs.

**My round-1 reasons in the record:** they are stated faithfully in my own words, with problems 1, 2, 5, 4 and 9 folded into the fig1f, fig3e/fig3d, fig5bc and fig3a rows. One small omission: the extfig8a reason leaves out my "not attempted in any notebook".

### 3. Round-1 points

**Resolved**

- **B1 (angular wrap jumps):** NB02 cell 8. 75 frames carry 0.219 of the angular sum of squares; without them angular R2 is 0.121, still below 0.135.
- **B2 (fresh windows and courtship reading b):** NB02 cell 8. A draw from another chunk gives forward R2 of 0.422 pooled, 0.385 control. Reading b gives 0.328. No draw reaches 0.45.
- **B3 (imaging stimulus series):** NB01 cell 11 prints all 32 series. All start at 0 with no timestamps or intervals, and genotype is empty in all 36 files.
- **B4 (fig5bc):** NB03 cell 31 now has a section saying it was not attempted and why.
- **B5 (the other size scale):** NB03 cells 26 and 29. The 2× scale gives an interaction share of 44.5%, and none of the three examples holds. The coarse grid matches the full grid to 0.001.
  - Correcting my own round-1 wording: the scale that was missing was the Methods scale. The claims file makes the Methods scale the main one; the attempt runs the code scale as its main and says so. Both are now run and both fail, so this does not matter.
- **Section C, per-criterion courtship shares:** NB01 cell 16.
- **B6, B7, B8, B10, B11:** no change was needed, and the responses are correct.

**Remaining that bear on a conclusion**

- **B9 (claims file, fig3a):** reading b, nonzero variance, cannot fail. The outcome passes only through it; under reading a, position (10) and rotation (11) fall short. The attempt deferred this to its questions file. It stays open.
- **New point:** the mixed test statistic across fig1e, the sine claim and extfig1g, as in section 1.
- **fig1f:** retraining on a new split (reading S b) was not run. Because the test frames were mostly training frames, this would be expected to raise R2 if anything, so the not-reproduced outcome looks sound. It is still untested.
- **extfig6d:** reproduced but fragile. Vary position against noKO gives p = 0.048, and seed +2000 gives 2 of 3. The record marks it `seed_sensitive`.
- **Not checked by me:** I did not open the paper's repository, so the layer order and output constants rest on the helper module. I am taking the Pslow/vary-rotation pairing from the claims file.

### 4. Critical findings

No finding in the attempt record is rated `critical`.

I would keep the current ratings:

- Imaging files unlabelled: major.
- Position units given as metres but holding millimetres: minor. The values show it.
- Song-label series labelled 30 Hz but holding 60 Hz: minor. The series length shows it, even though it is a clock-label error.
- Angular velocity jumps and the empty companion files: minor.

The wording problems in the song-label and angular-jump findings are listed in section 2.

## End of run

20 turns, 3 minutes, $1.66 at API prices, result: success.
