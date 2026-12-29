# boran-2019 · author-revise-1 · run 52208748361

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/boran-2019/verifier-1-report.md; ls -la entries/boran-2019 paper transcripts/boran-2019 questions/boran-2019.yaml; wc docs/protocol.md
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
<persisted-output>
Output too large (37.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/314f728d-69a0-4b9a-b596-602e43f95af6/tool-results/bu00zclmn.txt

Preview (first 2KB):
# Protocol for an attempt

Version: `pilot-14`. Record this version in the attempt's provenance.

This is what agents, or people, do to attempt a target and deposit the
result. A target is a dataset in a public archive and a paper it names. How
each archive's datasets are named, versioned and read is in
[archives.md](archives.md); the examples here are from DANDI, the first. It is written from the pilot attempts
([pilot notes](pilot-notes.md)); the reasons for the rules are there.

An attempt has three roles, each a separate run with a separate context:

- The **reader** reads the paper and writes the claims file: every finding,
  and how each is to be tested, taken from the paper. A second reader checks
  it against the paper. Readers never see the dataset's data.
- The **author** tests the claims on the dataset. It reads the paper to
[... 19 more lines not kept]
```

```
Mon Dec 28 02:41:56 UTC 2026
## A. Outcomes

These are my own readings of the notebook outputs. "Provisional" means a problem in part B could change the outcome.

| Claim | Outcome | Reason |
|---|---|---|
| behavior-accuracy-set-size | reproduced | IN 90.3, OUT 93.1, set sizes 98.4/90.5/85.1%. F(2,72) = 37.28 is inside 40.25 ± 4.03, P = 0.0002. There are 37 sessions, not 36. |
| behavior-capacity | reproduced | Reading (c) gives K = 6.67 (6.8 ± 0.68). The other three readings (5.53, 6.01, 4.71) miss. |
| behavior-rt-workload | reproduced | 1676 trials; slope 47.0 ms (i) and 48.7 ms (ii); P = 0.0002. |
| behavior-rt-correct-incorrect | reproduced | 1.361 against 1.894 s, P = 0.0005. The paired reading agrees. |
| electrode-labels-gin | reproduced | 502 of 502 contacts match, with identical labels and 0 mm coordinate difference. |
| neurons-recorded | partially_reproduced | All four exact counts fail (1487 total; 640/421/398). The per-session mean over sessions with units is 51.3 (paper 51). |
| spike-sorting-quality | partially_reproduced | Rate 2.57 Hz and ISI 1.75% are within tolerance. SNR 5.34 is outside 3.28 ± 1.56 in both readings, so the "all three" rule fails. |
| fig2b-maintenance-neurons-hippocampus | reproduced | Hippocampus 20.0% (a) or 20.5% (b), the highest area. Chi-square 45.6 or 47.9; count above null at P = 0.001. |
| fig2c-load-dependent-maintenance-neurons | reproduced | Unpaired selection with t test: 22 neurons, P = 0.001; entorhinal P = 0.32, amygdala P = 0.12. In the other three selection/test combinations amygdala is also significant. |
| fig3e-probe-neurons-entorhinal | reproduced | Window (b), unpaired: entorhinal highest, 44 neurons, chi-square P = 0.0002, above null. Chi-square is 13.8, not 23.2. |
| fig3-probe-onset-not-movement | reproduced (literal, fragile) | Holds only for probe neurons selected with window (a): 7.72 against 6.04 Hz, P = 0.0005. See B10. |
| fig3-probe-neurons-few-task-specific | partially_reproduced | IN/OUT count 
[... 120 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 40
}
```

```
40	on DANDI and `<archive>-<id>` otherwise ([archives.md](archives.md)). The
41	pipeline is described in [pipeline.md](pipeline.md).
42	
43	## Reader
44	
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
[... 589 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/boran-2019/{README.md,entry.yaml,requirements.in,requirements.lock.txt,sternberg.py} questions/boran-2019.yaml
```

```
<persisted-output>
Output too large (41.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/314f728d-69a0-4b9a-b596-602e43f95af6/tool-results/bq35e5ak7.txt

Preview (first 2KB):
# Boran, Fedele, Klaver, Hilfiker, Stieglitz, Grunwald & Sarnthein (2019) from dandiset 000574

Tests the findings of [Boran et al. (2019)](https://doi.org/10.1126/sciadv.aav3687) on
[DANDI:000574](https://dandiarchive.org/dandiset/000574/0.250815.1108), which holds the trials,
sorted units, scalp EEG, macroelectrode iEEG and microwire LFP of nine epilepsy patients doing a
modified Sternberg task (37 sessions, 8 s stored per trial).

| Claim | Outcome |
|---|---|
| Behavior: accuracy by set size, capacity, RT and workload, RT of errors (4 claims) | Reproduced |
| Electrode labels match the G-Node deposit (link) | Reproduced |
| 1526 neurons, 676 / 449 / 401 by region | Not reproduced |
| Spike sorting quality | Partially reproduced |
| Hippocampal maintenance neurons (Fig. 2B) and their load dependence (Fig. 2C) | Reproduced |
| Entorhinal probe neurons (Fig. 3E); probe-aligned peaks above button-aligned | Reproduced |
| Few probe neurons task specific | Partially reproduced |
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
grep -rl boran --include=* . 2>/dev/null | grep -v '^./.git/' | head -30; cat transcripts/boran-2019/author-report.md transcripts/boran-2019/author-answers-report.md
```

```
./executed/boran-2019/result.json
./executed/boran-2019/reproduce_boran_2019_sfc.ipynb
./executed/boran-2019/.venv/lib/python3.13/site-packages/zmq/eventloop/__pycache__/__init__.cpython-313.pyc
./executed/boran-2019/.venv/lib/python3.13/site-packages/zmq/eventloop/__pycache__/zmqstream.cpython-313.pyc
./executed/boran-2019/.venv/lib/python3.13/site-packages/zmq/__pycache__/asyncio.cpython-313.pyc
./executed/boran-2019/.venv/lib/python3.13/site-packages/zmq/__pycache__/error.cpython-313.pyc
./executed/boran-2019/.venv/lib/python3.13/site-packages/zmq/__pycache__/constants.cpython-313.pyc
./executed/boran-2019/.venv/lib/python3.13/site-packages/zmq/__pycache__/__init__.cpython-313.pyc
./executed/boran-2019/.venv/lib/python3.13/site-packages/zmq/__pycache__/_typing.cpython-313.pyc
./executed/boran-2019/.venv/lib/python3.13/site-packages/zmq/__pycache__/_future.cpython-313.pyc
./executed/boran-2019/.venv/lib/python3.13/site-packages/zmq/sugar/__pycache__/socket.cpython-313.pyc
./executed/boran-2019/.venv/lib/python3.13/site-packages/zmq/sugar/__pycache__/attrsettr.cpython-313.pyc
./executed/boran-2019/.venv/lib/python3.13/site-packages/zmq/sugar/__pycache__/stopwatch.cpython-313.pyc
./executed/boran-2019/.venv/lib/python3.13/site-packages/zmq/sugar/__pycache__/context.cpython-313.pyc
./executed/boran-2019/.venv/lib/python3.13/site-packages/zmq/sugar/__pycache__/version.cpython-313.pyc
./executed/boran-2019/.venv/lib/python3.13/site-packages/zmq/sugar/__pycache__/__init__.cpython-313.pyc
./executed/boran-2019/.venv/lib/python3.13/site-packages/zmq/sugar/__pycache__/poll.cpython-313.pyc
./executed/boran-2019/.venv/lib/python3.13/site-packages/zmq/sugar/__pycache__/tracker.cpython-313.pyc
./executed/boran-2019/.venv/lib/python3.13/site-packages/zmq/sugar/__pycache__/frame.cpython-313.pyc
./executed/boran-2019/.venv/lib/python3.13/site-packages/zmq/backend/__pycache__/select.cpython-313.pyc
[... 123 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "entries/boran-2019/sternberg.py"
}
```

```
1	"""Loading and measures for dandiset 000574 (human MTL units, scalp EEG and iEEG, Sternberg task).
2	
3	Boran, Fedele, Klaver, Hilfiker, Stieglitz, Grunwald & Sarnthein (2019), Science Advances 5,
4	eaav3687, doi:10.1126/sciadv.aav3687. Files are streamed from the archive at the pinned
5	version with remfile and h5py; nothing is written to disk.
6	
7	Each NWB file holds one session of 50 trials. Only the 8 s of each trial are stored (trial
8	start = fixation onset, probe onset at +6 s, trial end at +8 s), so all times here are made
9	relative to probe onset, as in the paper ("Times are relative to probe onset"). Trial periods
10	are from the paper (Methods, Task): fixation [-6, -5] s, encoding [-5, -3] s, maintenance
11	[-3, 0] s, probe at 0 s.
12	
13	Where the parameters come from:
14	
15	- Regions of units: the units' `electrodes` column points at macroelectrode rows of the
16	  electrodes table; the microwire bundle is named by that row's label without its contact
17	  number (AHL, PHR, ECL, AL...). The claims file (neurons-recorded criterion, as amended after
18	  the question of 2026-10-30) takes the region of a unit from the tip contact of its
19	  electrode, where the microwires protrude: (a) its anatomical label as updated after visual
20	  inspection of MRI, (b) its Brainnetome label. That contact 1 is the tip is established from
[... 707 more lines not kept]
```

**Agent calls Bash**

```bash
cat questions/boran-2019.yaml entries/boran-2019/entry.yaml; tail -n +35 entries/boran-2019/README.md; ls -la attempts/boran* claims/boran* executed/boran-2019; wc attempts/boran* claims/boran*; nproc; free -g; git log --oneline | head -3
```

```
dandiset: "000574"
paper: doi:10.1126/sciadv.aav3687
questions:
- claim: neurons-recorded
  asked: 2026-10-30
  question: >-
    The criterion assigns units to regions by the name of their electrode (AH and PH
    hippocampus, EC entorhinal cortex, A amygdala, from Table 1 of the data descriptor). Does the
    paper assign them that way, or by the atlas location of the recording site, as its Methods
    describe for the electrode contacts? If the latter, should the region of a unit be the
    Brainnetome label of the contact nearest the microwires (contact 1)?
  passage: >-
    "The contact positions were normalized to the MNI space and assigned to a brain region using
    the Brainnetome Atlas" (Methods, Depth electrode localization); "Location of the
    microelectrodes at the tip of the depth electrodes in MNI's MNI152 space ... color-coded
    (cyan, hippocampus; magenta, entorhinal cortex; yellow, amygdala)" (Fig. 1D legend).
  why: >-
    By electrode name the dataset's 1487 units split 446 hippocampus, 456 entorhinal cortex and
    585 amygdala (paper 676, 449, 401); by the atlas label of each bundle's contact 1 they split
    640, 421 and 398, with 28 under fusiform gyrus. Several electrodes named for amygdala or
[... 89 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/boran-2019.yaml"
}
```

```
1	# Claims for Boran, Fedele, Klaver, Hilfiker, Stieglitz, Grunwald & Sarnthein (2019), Science
2	# Advances 5, eaav3687, on dandiset 000574.
3	# Written by an agent (model "claude-opus-5-5", Claude Code in GitHub Actions), 2026-10-23,
4	# protocol pilot-10 as stated in docs/protocol.md.
5	#
6	# Text read: the version of record as served by Europe PMC (PMC6436923), in
7	# paper/10.1126-sciadv.aav3687.txt, with its Results, figure legends and Methods, and the
8	# supplement aav3687_SM.pdf (figs. S1 to S6, table S1 and table S2, the statistics checklist)
9	# extracted into the same file. Table S1 is garbled by the extraction; it was read by its column
10	# order (subject, diagnosis, age, hemisphere of the hippocampal electrode with maximal PLV,
11	# tissue SOZ or non-SOZ, scalp electrode with maximal PLV, PLV peak frequency, individual PLV
12	# band, maximal PLV, PLV workload dependent and its band, PLV maintenance against encoding,
13	# EEG workload dependent, iEEG workload dependent, then the median band limits), and the
14	# medians it prints (6.0 to 11.5 Hz, 7.8 to 10.0 Hz) were recomputed from the rows to confirm
15	# the reading. The supplement PDF page could not be rendered in this run. Movie S1 was not read.
16	# The data descriptor for the deposit (Boran et al. 2020, Sci Data 7, 30,
17	# doi:10.1038/s41597-020-0364-3, paper/10.1038-s41597-020-0364-3.txt) was read for the
18	# description of the deposited data; it repeats the behavior and spike sorting numbers.
19	#
20	# Code read: the paper links no analysis code ("Additional data related to this paper may be
[... 1181 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,560p attempts/boran-2019-01.yaml
```

```
<persisted-output>
Output too large (35.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/314f728d-69a0-4b9a-b596-602e43f95af6/tool-results/bx6bcmwie.txt

Preview (first 2KB):
schema_version: 3
id: boran-2019-01
datasets:
- archive: dandi
  id: '000574'
  version: 0.250815.1108
  doi: 10.48324/dandi.000574/0.250815.1108
  relation: primary
paper: doi:10.1126/sciadv.aav3687
date: '2026-10-30'
entry: boran-2019
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 49 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 560,880p attempts/boran-2019-01.yaml
```

```
with a zero-phase filter before the spectra (standard choice; it cannot change spectra below 40 Hz).
    Trials pooled over each subject's sessions, artifact-marked trials left out.
- claim: fig6-plv-all-subjects
  outcome: partially_reproduced
  notebook: reproduce_boran_2019.ipynb
  output: claim:fig6-plv-all-subjects
  measured:
  - 9
  - 4.0
  - 9.5
  assumed: true
  notes: >-
    All nine subjects have a significant hippocampal-scalp pair under every reading, but the median band
    limits are 4.0 to 9.5 Hz (correct trials, 4 to 30 Hz), 7.0 to 17.0, 5.5 to 17.5 and 7.5 to 18.0 Hz
    under the other readings, none within the paper's 6.0 +/- 0.6 to 11.5 +/- 1.15 Hz. Almost every pair
    is significant somewhere, as the per-bin threshold is uncorrected over bins. With per-taper PLV the
    pairs change and the values halve (0.20 to 0.44).
  deviations:
  - >-
    PLV as FieldTrip computes it (cross-spectra averaged over tapers within each trial, then normalized
[... 294 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dump.py <<'E'
import json,sys
nb=json.load(open(sys.argv[1])); a,b=int(sys.argv[2]),int(sys.argv[3])
for i,c in enumerate(nb['cells'][a:b],a):
    print(f"\n#### [{i}] {c['cell_type']} {c['metadata'].get('tags','')}")
    print(''.join(c['source']))
    for o in c.get('outputs',[]):
        t=o.get('text') or o.get('data',{}).get('text/plain') or o.get('traceback','')
        print('>>',''.join(t)[:6000])
E
python3 $TMPDIR/dump.py executed/boran-2019/reproduce_boran_2019.ipynb 0 36
```

```
<persisted-output>
Output too large (52.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/314f728d-69a0-4b9a-b596-602e43f95af6/tool-results/b9htj25ye.txt

Preview (first 2KB):
#### [0] markdown 
# Reproducing Boran et al. (2019) from dandiset 000574

Paper: Boran, Fedele, Klaver, Hilfiker, Stieglitz, Grunwald & Sarnthein (2019), "Persistent
hippocampal neural firing and hippocampal-cortical coupling predict verbal working memory
load", Science Advances 5, eaav3687, doi:10.1126/sciadv.aav3687.

Dataset: [DANDI:000574](https://dandiarchive.org/dandiset/000574/0.250815.1108), version
0.250815.1108 (doi:10.48324/dandi.000574/0.250815.1108). The paper cites no version of the
dandiset (it predates it and points to the authors on request), so the most recent published
version is pinned. Version 0.250610.0938 holds the same 37 assets (identical asset ids). The
earlier version 0.231010.1809 held 45 files, with sessions of subjects 2, 5, 7 and 9 deposited
more than once under `obj-` names; it matches the claims file's description no better.

Claims file: `claims/000574/10.1126-sciadv.aav3687.yaml`, written from the version of record
(Europe PMC, PMC6436923) with its supplement, and the data descriptor (Boran et al. 2020,
[... 21 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/314f728d-69a0-4b9a-b596-602e43f95af6/tool-results/b9htj25ye.txt"
}
```

```
1	
2	#### [0] markdown 
3	# Reproducing Boran et al. (2019) from dandiset 000574
4	
5	Paper: Boran, Fedele, Klaver, Hilfiker, Stieglitz, Grunwald & Sarnthein (2019), "Persistent
6	hippocampal neural firing and hippocampal-cortical coupling predict verbal working memory
7	load", Science Advances 5, eaav3687, doi:10.1126/sciadv.aav3687.
8	
9	Dataset: [DANDI:000574](https://dandiarchive.org/dandiset/000574/0.250815.1108), version
10	0.250815.1108 (doi:10.48324/dandi.000574/0.250815.1108). The paper cites no version of the
11	dandiset (it predates it and points to the authors on request), so the most recent published
12	version is pinned. Version 0.250610.0938 holds the same 37 assets (identical asset ids). The
13	earlier version 0.231010.1809 held 45 files, with sessions of subjects 2, 5, 7 and 9 deposited
14	more than once under `obj-` names; it matches the claims file's description no better.
15	
16	Claims file: `claims/000574/10.1126-sciadv.aav3687.yaml`, written from the version of record
17	(Europe PMC, PMC6436923) with its supplement, and the data descriptor (Boran et al. 2020,
18	Sci Data 7, 30). Its `neurons-recorded` criterion was amended on 2026-10-30, after a question
19	to a reader (`questions/000574.yaml`): the region of a unit is that of the tip contact of its
20	depth electrode, (a) by the anatomical label updated after visual inspection of MRI, (b) by the
[... 863 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/314f728d-69a0-4b9a-b596-602e43f95af6/tool-results/bx6bcmwie.txt"
}
```

```
1	schema_version: 3
2	id: boran-2019-01
3	datasets:
4	- archive: dandi
5	  id: '000574'
6	  version: 0.250815.1108
7	  doi: 10.48324/dandi.000574/0.250815.1108
8	  relation: primary
9	paper: doi:10.1126/sciadv.aav3687
10	date: '2026-10-30'
11	entry: boran-2019
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-5
19	    protocol: pilot-12
20	  runner:
[... 541 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/dump.py executed/boran-2019/reproduce_boran_2019.ipynb 36 72 > $TMPDIR/m2.txt; python3 $TMPDIR/dump.py executed/boran-2019/reproduce_boran_2019.ipynb 72 140 > $TMPDIR/m3.txt; python3 $TMPDIR/dump.py executed/boran-2019/reproduce_boran_2019_sfc.ipynb 0 40 > $TMPDIR/s.txt; python3 $TMPDIR/dump.py executed/boran-2019/reproduce_boran_2019_regions_b.ipynb 0 60 > $TMPDIR/b.txt; wc -c $TMPDIR/*.txt; echo $TMPDIR
```

```
37405 /tmp/claude-1001/b.txt
 97515 /tmp/claude-1001/m2.txt
 65925 /tmp/claude-1001/m3.txt
 15903 /tmp/claude-1001/s.txt
216748 total
/tmp/claude-1001
```

**Agent**

I've read the report, protocol, claims, record and the first third of the notebook. Reading the rest of the analysis code next, before I plan the fixes.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/m2.txt",
 "limit": 760
}
```

```
1	
2	#### [36] code ['claim:fig2c-load-dependent-maintenance-neurons']
3	rng = np.random.default_rng(202)
4	R = 1000
5	res2c = {}
6	for k in ["paired", "unpaired"]:
7	    for reading in ["a_ttest", "b_cluster"]:
8	        obs_sel, null_s = [], []
9	        for i in np.where(UN["maint_" + k])[0]:
10	            u = units[i]
11	            c = u["correct"]
12	            g = u["set_size"][c] >= 6
13	            Gr = np.array([rng.permutation(g) for _ in range(R)])
14	            if reading == "a_ttest":
15	                x = win_rate(u, S.MAINT)[c][:, None]
16	                t_ref = S.t_groups(x, S.random_masks(int(g.sum()), len(g), 2000, rng))[:, 0]
17	                t0 = S.t_groups(x, g[None])[0, 0]
18	                tr_ = S.t_groups(x, Gr)[:, 0]
19	                obs_sel.append(bool(S.perm_p(t0, t_ref) < 0.05 and t0 > 0))
20	                null_s.append((S.perm_p(tr_, t_ref) < 0.05) & (tr_ > 0))
[... 740 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/m3.txt"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s.txt"
}
```

```
1	
2	#### [0] markdown 
3	# Spike-field coherence, Boran et al. (2019), dandiset 000574
4	
5	Second notebook of the entry: the claim `sfc-maintenance-over-encoding`, kept apart because
6	it streams the microwire LFP (32 kHz). Dataset version 0.250815.1108 (see the first notebook's
7	header for why). It repeats the selection of hippocampal maintenance neurons of the first
8	notebook (paired permutation t test, maintenance against fixation, correct trials) with the
9	same generator. Regions are those of the claims file (`neurons-recorded` criterion, amended
10	2026-10-30): the tip contact of the unit's electrode, (a) by its updated anatomical label (the
11	dandiset's `location` of contact 1, main), (b) by its Brainnetome label, which leaves out the
12	units of the four tip contacts the G-Node deposit flags as labelled by hand (link claim
13	`electrode-labels-gin` in the first notebook). Reading (b) is the subset of the (a) neurons
14	not on those contacts, so it needs no further LFP.
15	
16	#### [1] code ['setup']
17	import time
18	import numpy as np
19	import pandas as pd
20	import sternberg as S
[... 185 more lines not kept]
```

```
1	
2	#### [72] markdown 
3	### fig5-subject1-neurons-workload
4	
5	> In subject 1, the average firing rate of the five hippocampal maintenance neurons was higher
6	> for high workload (set size 8 against 4) during encoding and maintenance.
7	
8	Hippocampal maintenance neurons of subject 1 (fig2b, each reading) with more than 100 spikes in
9	encoding and more than 100 in maintenance (summed over correct trials). Rate in 500 ms windows
10	at 20 ms steps (centres -4.75 to -0.25 s), set size 8 against 4, correct trials,
11	cluster-based permutation test (1000 permutations). Unit of the test: (a) trials, the rate
12	averaged over the neurons of the session (subject 1's neurons come from two sessions, so trials
13	of both sessions are pooled), (b) neuron-trial pairs.
14	
15	#### [73] code ['claim:fig5-subject1-neurons-workload']
16	rng = np.random.default_rng(607)
17	for k in ["paired", "unpaired"]:
18	    for regcol in ["region_atlas", "region_atlas_b", "region_bundle"]:
19	        idx = [i for i in np.where((UN.subject == "01") & (UN[regcol] == "hippocampus") & UN["maint_" + k])[0]]
20	        keep = [i for i in idx if win_counts(units[i], S.ENC)[units[i]["correct"]].sum() > 100
[... 940 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/b.txt"
}
```

```
1	
2	#### [0] markdown 
3	# Unit regions by reading (b): decoding and dPCA claims, Boran et al. (2019), dandiset 000574
4	
5	Third notebook of the entry. The claims file (`neurons-recorded` criterion, amended 2026-10-30)
6	takes the region of a unit from the tip contact of its depth electrode, (a) by the anatomical
7	label updated after visual inspection of MRI, (b) by the Brainnetome label, for every claim
8	that groups neurons by region. The first notebook runs reading (a) for every claim and reading
9	(b) for the selection claims; this notebook reruns the decoding and dPCA claims under reading
10	(b), which would take the first notebook over its time limit. Dataset version 0.250815.1108
11	(see the first notebook's header for why).
12	
13	Reading (b) differs from (a) only for units on the four tip contacts whose label the G-Node
14	deposit (doi:10.12751/g-node.d76994, commit 0b27b34) flags as entered by hand: their
15	Brainnetome label is in neither deposit, so they are left out (link claim `electrode-labels-gin`
16	in the first notebook). Each section reruns the main reading of its claim with the same code
17	as the first notebook, with its own generator; the outcomes are judged in the first notebook
18	and the attempt record, which say whether reading (b) changes them.
19	
20	| Claim | Run here |
[... 647 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/m2.txt",
 "offset": 745
}
```

```
745	#### [55] code ['claim:tables1-plv-per-subject']
746	TS1 = pd.DataFrame({"subject": [f"{i:02d}" for i in range(1, 10)],
747	                    "scalp": ["Pz", "F3", "F3", "F3", "P3", "O1", "O1", "O1", "O1"],
748	                    "peak_f": [10.5, 7, 12, 14, 5.5, 7.5, 7.5, 11.5, 8],
749	                    "plv": [0.72, 0.40, 0.43, 0.85, 0.60, 0.50, 0.64, 0.57, 0.69],
750	                    "hemi": ["L"] * 6 + ["R"] * 3})
751	for which, fr in READINGS:
752	    rows = []
753	    for r in TS1.itertuples():
754	        b = PAIRS[(which, fr, r.subject)]
755	        if b is None:
756	            rows.append({"subject": r.subject, "match": False})
757	            continue
758	        same_e = b["scalp"] == r.scalp
759	        same_h = b["hipp"][-1] == r.hemi
760	        in_tol = abs(b["plv"] - r.plv) <= 0.1 * r.plv
761	        rows.append({"subject": r.subject, "scalp": b["scalp"], "paper_scalp": r.scalp, "hipp": b["hipp"],
762	                     "paper_hemi": r.hemi, "plv": round(b["plv"], 3), "paper_plv": r.plv,
763	                     "peak_f": b["peak_f"], "paper_f": r.peak_f, "electrode": same_e, "hemisphere": same_h,
764	                     "plv_in_tol": in_tol, "match": bool(same_e and same_h and in_tol)})
[... 570 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; grep -n -i -E "Phase-locking value|kernel|dPCA|Gaussian|tapers|individual frequency band|spike-field|PPC|z-score|demix" paper/*.txt | cut -c1-900 | head -80; sed -n 1,80p tools/entry.py; ls attempts | head; grep -ln "verifications:" attempts/*.yaml | head -3; cat executed/boran-2019/result.json; which python python3; python -V
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/ctx.py <<'E'
import re
t=open('paper/10.1126-sciadv.aav3687.txt').read()
def show(a,n,before=0):
    for m in re.finditer(a,t):
        print('-----',m.start()); print(t[max(0,m.start()-before):m.start()+n])
i=t.find('Depth electrode localization'); print(t[i-1500:i+20000])
E
python3 $TMPDIR/ctx.py; sed -n 385,620p paper/10.1126-sciadv.aav3687.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'E'
import yaml
for f in ['attempts/boran-2022-01.yaml','attempts/ashworth-2025-01.yaml']:
    d=yaml.safe_load(open(f)); print(f, d['provenance']); print(yaml.safe_dump(d.get('verifications'),sort_keys=False)[:5000])
E
grep -n "verifications" -A60 schemas/attempt.schema.json | head -120; sed -n '/def.*verif/,/^def /p' tools/entry.py | head -90; cat docs/agents/author-revise* 2>/dev/null | head -60; ls docs/agents; grep -n "MINUTES\|max-minutes" tools/entry.py | head
```

```
attempts/boran-2022-01.yaml {'kind': 'agent', 'accountable': {'name': 'CatalystNeuro'}, 'agent': {'harness': 'Claude Code', 'model': 'claude-opus-5-5', 'protocol': 'pilot-12'}, 'runner': {'platform': 'GitHub Actions', 'url': 'https://github.com/catalystneuro/encore/actions/runs/41115883209'}}
- date: 2026-10-30
  kind: agent
  by: Independent agent run by CatalystNeuro (same harness, separate context, did
    not write the notebook)
  reviewed: The executed notebook of the run after author-answers with the conclusion
    cells and the summary removed, the helper module and the claims file, with the
    paper's full text. The verifier tested the decode and perm_ttest helpers on synthetic
    data and checked the archive's asset list. Report in transcripts/000575/verifier-1-report.md.
  results:
  - claim: behavior-accuracy-by-set-size
    agrees: true
    outcome: reproduced
    reason: Cell 17, pooled 97.8/97.9/84.3/72.6%, all 88.2%, all within tolerance;
      order holds. F(3,45) = 89.78 against the paper's 89.79, permutation p = .0002.
    response: No change.
  - claim: behavior-capacity
    agrees: true
    outcome: reproduced
    reason: "Cell 19, reading (a)(i), KP median 3.23 (range 2.25\u20135.00), KC median\
[... 250 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 620,900p paper/10.1126-sciadv.aav3687.txt | tr '\n' ' ' ; python3 - <<'E'
t=open('paper/10.1126-sciadv.aav3687.txt').read()
for k in ['individual frequency band','spike-field','Fig. 5 ','Fig. 6 ','Fig. 4 ','tips, i.e','PLV peak','subset of maintenance']:
    import re
    for m in re.finditer(re.escape(k),t):
        print('\n-----',k,m.start(), t[max(0,m.start()-500):m.start()+700].replace('\n',' '))
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
P=executed/boran-2019/.venv/bin/python; $P -V; df -h . | tail -1; mkdir -p $TMPDIR/dev; cat > $TMPDIR/dev/load.py <<'E'
import sys,time,pickle,os
sys.path.insert(0,'entries/boran-2019')
import sternberg as S
if __name__=='__main__':
    t=time.time(); out=os.environ['TMPDIR']+'/dev/'
    A=S.assets(); D=S.load_all(A,workers=16); print('tables',time.time()-t,flush=True)
    pickle.dump((A,D),open(out+'AD.pkl','wb'))
    try:
        GE=S.gin_electrodes(); pickle.dump(GE,open(out+'GE.pkl','wb')); print('gin',time.time()-t,flush=True)
    except Exception as e: print('gin failed',repr(e))
E
$P $TMPDIR/dev/load.py; ls -la $TMPDIR/dev
```

```
Python 3.13.18
/dev/root       145G   61G   85G  42% 
tables 40.858482837677
gin 150.67234086990356
total 15316
drwxr-xr-x 2 runner runner     4096 Dec 28 02:45 .
drwx------ 7 runner runner     4096 Dec 28 02:42 ..
-rw-r--r-- 1 runner runner 15624113 Dec 28 02:43 AD.pkl
-rw-r--r-- 1 runner runner    41874 Dec 28 02:45 GE.pkl
-rw-r--r-- 1 runner runner      473 Dec 28 02:42 load.py
```

**Agent calls Bash**

```bash
python3 - <<'E'
t=open('paper/10.1126-sciadv.aav3687.txt').read()
i=t.find('Electrophysiology of cortico-hippocampal functional coupling'); print(t[i:i+9500])
j=t.find('Attractors in neural population dynamics'); print('=======');print(t[j:j+4500])
j=t.find('Recordings in the epileptogenic zone'); print('=======');print(t[j:j+1500])
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
P=executed/boran-2019/.venv/bin/python; cat > $TMPDIR/dev/tips.py <<'E'
import os,pickle,re,sys
sys.path.insert(0,'entries/boran-2019')
import pandas as pd
A,D=pickle.load(open(os.environ['TMPDIR']+'/dev/AD.pkl','rb'))
units=pd.Series([(d['subject'],u['bundle']) for d in D for u in d['units']]).value_counts()
seen=set(); rows=[]
for d in D:
    if d['subject'] in seen: continue
    seen.add(d['subject']); e=d['electrodes']; e=e[e.group_name=='ieeg']
    lab=dict(zip(e.label,e.location))
    for b in sorted({re.sub(r'\d+$','',l) for l in e.label}):
        rows.append((d['subject'],b,*[lab.get(b+str(k),'-').split(',')[0] for k in (1,2,3)],int(units.get((d['subject'],b),0)), -float(e[e.label==b+'1'].x.iloc[0]) if (e.label==b+'1').any() else None, bool(e[e.label==b+'1'].is_inside_soz.any())))
R=pd.DataFrame(rows,columns='s b c1 c2 c3 units y soz'.split()); pd.set_option('display.max_rows',300)
print(R.to_string())
h=R[R.c1=='Hipp']; print('tip Hipp',len(h),'name',R.b.str.match(r'^(AH|PH)[LR]$').sum())
print(R[(R.c1=='Hipp')!=R.b.str.match(r'^(AH|PH)[LR]$')])
E
$P $TMPDIR/dev/tips.py
```

```
s    b    c1          c2          c3  units          y    soz
0   01  AHL  Hipp        Hipp  unspecific     29 -12.875392  False
1   01   AL  Amyg        Amyg  unspecific      0  -5.362512  False
2   01  ECL  Amyg        Amyg  unspecific     14  -1.664054  False
3   01   LR  Amyg        Amyg  unspecific      0  -6.086531   True
4   01  PHL  Hipp  unspecific  unspecific      0 -28.767325  False
5   01  PHR  Hipp  unspecific  unspecific     25 -31.490641  False
6   02  AHL  Hipp         FuG  unspecific     33 -11.602885  False
7   02  AHR   FuG         FuG  unspecific     28 -12.254697   True
8   02   AL  Amyg  unspecific  unspecific     42  -2.565175  False
9   02   AR  Amyg        Amyg  unspecific     76  -1.799957  False
10  02  ECL   PhG  unspecific  unspecific     13  -0.257136  False
11  02  ECR   PhG         PhG  unspecific     65  -2.629252  False
12  02  PHL  Hipp  unspecific  unspecific     22 -23.288000  False
13  02  PHR  Hipp         FuG  unspecific     20 -20.972434   True
14  03  AHL  Hipp        Hipp        Hipp      2 -10.889811   True
15  03  AHR  Hipp        Hipp        Hipp     45 -11.082429  False
16  03   AL  Amyg        Amyg  unspecific     12   0.481477  False
17  03  ECL   PhG         PhG         FuG      0   0.163790  False
18  03  PHL  Hipp        Hipp         FuG      0 -28.851149   True
[... 52 more lines not kept]
```

**Agent calls Bash**

```bash
P=executed/boran-2019/.venv/bin/python; cat > $TMPDIR/dev/sig.py <<'E'
# caches decimated EEG and every depth electrode's bipolar contact 1-2 for all sessions
import sys,time,pickle,os
sys.path.insert(0,'entries/boran-2019')
import sternberg as S, re, numpy as np
from concurrent.futures import ProcessPoolExecutor
from scipy.signal import decimate
def one(a):
    p,i=a
    with S.open_asset(i) as f:
        L=S._str(f['general/extracellular_ephys/electrodes/label'][:])
        e=f['acquisition/ecephys.eeg']; el=list(L[e['electrodes'][:]]); eeg=e['data'][:].astype('f4')
        ie=f['acquisition/ecephys.ieeg']; il=L[ie['electrodes'][:]]
        B=[b for b in sorted({re.sub(r'\d+$','',l) for l in il}) if b+'1' in il and b+'2' in il]
        X=ie['data'][:]; x=np.stack([X[:,np.where(il==b+'1')[0][0]]-X[:,np.where(il==b+'2')[0][0]] for b in B],1)
        n=len(f['intervals/trials/start_time'])
    return p,{'eeg':eeg.reshape(n,1600,-1).transpose(0,2,1),'eeg_labels':el,'b':B,'ieeg':decimate(x.reshape(n,16000,-1).transpose(0,2,1),10,axis=-1,zero_phase=True).astype('f4')}
if __name__=='__main__':
    t=time.time(); A,D=pickle.load(open(os.environ['TMPDIR']+'/dev/AD.pkl','rb'))
    with ProcessPoolExecutor(12) as ex: R=dict(ex.map(one,[(r.path,r.asset_id) for r in A.itertuples()]))
    pickle.dump(R,open(os.environ['TMPDIR']+'/dev/SIG.pkl','wb')); print(time.time()-t,'s')
E
$P $TMPDIR/dev/sig.py; ls -la $TMPDIR/dev; free -g | head -2
```

```
292.0657913684845 s
total 240760
drwxr-xr-x 2 runner runner      4096 Dec 28 02:50 .
drwx------ 7 runner runner      4096 Dec 28 02:45 ..
-rw-r--r-- 1 runner runner  15624113 Dec 28 02:43 AD.pkl
-rw-r--r-- 1 runner runner     41874 Dec 28 02:45 GE.pkl
-rw-r--r-- 1 runner runner 230846457 Dec 28 02:50 SIG.pkl
-rw-r--r-- 1 runner runner       473 Dec 28 02:42 load.py
-rw-r--r-- 1 runner runner      1315 Dec 28 02:45 sig.py
-rw-r--r-- 1 runner runner      1000 Dec 28 02:45 tips.py
               total        used        free      shared  buff/cache   available
Mem:              15           1          10           0           3          14
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/edit1.py <<'E'
p='entries/boran-2019/sternberg.py'; s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:60]); s=s.replace(a,b)

# ---- hippocampal channels
rep('''        bundles = sorted({re.sub(r"\\d+$", "", l) for l in ilab if re.match(r"^(AH|PH)[LR]\\d+$", l)})
        chans, cols = [], []
        for b in bundles:
            c1 = np.where(ilab == b + "1")[0]
            c2 = np.where(ilab == b + "2")[0]
            if len(c1) and len(c2):
                chans.append(b)
                cols += [int(c1[0]), int(c2[0])]
''','''        loc = dict(zip(labels, _str(el["location"][:])))
        chans, seconds, by_name, by_label, cols = [], [], [], [], []
        for b in sorted({re.sub(r"\\d+$", "", l) for l in ilab}):
            named = bool(re.match(r"^(AH|PH)[LR]$", b))
            tip = loc.get(b + "1", "?").split(",")[0] == "Hipp"
            others = sorted(int(l[len(b):]) for l in ilab if re.fullmatch(re.escape(b) + r"\\d+", l) and l != b + "1")
            if not (named or tip) or b + "1" not in ilab or not others:
                continue
            chans.append(b)
            seconds.append(others[0])
            by_name.append(named)
            by_label.append(tip)
            cols += [int(np.where(ilab == b + "1")[0][0]), int(np.where(ilab == f"{b}{others[0]}")[0][0])]
''')
rep('''    meta = {"eeg_labels": list(labels[erows]), "hipp_channels": chans,
            "hipp_soz": [bool(soz[lab_rows[c + "1"]] or soz[lab_rows[c + "2"]]) for c in chans],
            "hipp_xyz1": [xyz[lab_rows[c + "1"]] for c in chans],
            "hipp_xyz12": [(xyz[lab_rows[c + "1"]] + xyz[lab_rows[c + "2"]]) / 2 for c in chans],
''','''    pairs = [(lab_rows[c + "1"], lab_rows[f"{c}{k}"]) for c, k in zip(chans, seconds)]
    meta = {"eeg_labels": list(labels[erows]), "hipp_channels": chans, "hipp_second": seconds,
            "hipp_by_name": by_name, "hipp_by_label": by_label,
            "hipp_soz": [bool(soz[i] or soz[j]) for i, j in pairs],
            "hipp_xyz1": [xyz[i] for i, j in pairs],
            "hipp_xyz12": [(xyz[i] + xyz[j]) / 2 for i, j in pairs],
''')
rep('''    (contact 1 minus contact 2 of each AH and PH macroelectrode, decimated to 200 Hz with a
    zero-phase filter) of every session, from -6 to +2 s around probe onset. Read in parallel
    processes (h5py serializes threads)."""
''','''    (contact 1 minus the next deposited contact, decimated to 200 Hz with a zero-phase filter)
    of every session, from -6 to +2 s around probe onset. Channels are the macroelectrodes named
    AH or PH (`hipp_by_name`) and those whose contact 1 is labelled hippocampus
    (`hipp_by_label`); `channel_set` picks a reading. Read in parallel processes (h5py
    serializes threads)."""
''')
rep('''# ---- pseudopopulation decoding (Methods''','''# Which macroelectrodes are hippocampal. The Results say "We included the electrode contacts that
# targeted the hippocampus" (Cortico-hippocampal low-frequency coupling, paragraph 1), which is the
# implantation target, the electrode name; the Methods assign contacts to regions by their atlas
# label (Depth electrode localization). Contact 2 of subject 8's AHL is not deposited, so its
# deepest deposited pair is contacts 1 and 3.
CHANNEL_SETS = {"name": "named AH or PH, contacts 1 and 2",
                "name+": "named AH or PH, with subject 8 AHL from contacts 1 and 3",
                "label": "contact 1 labelled hippocampus, with subject 8 AHL from contacts 1 and 3"}


def channel_set(meta, reading):
    """Indices of the hippocampal channels of one session or subject under a reading of CHANNEL_SETS."""
    return [i for i, (n, l, k) in enumerate(zip(meta["hipp_by_name"], meta["hipp_by_label"], meta["hipp_second"]))
            if (l if reading == "label" else n and (k == 2 or reading == "name+"))]


# The PLV depends on a pair of channels only through one unit vector per trial and frequency
# (taper-averaged cross-spectrum, normalized: `per_taper` False, as in `plv`) or through the mean over
# tapers of one unit vector per taper (`per_taper` True, as in `plv_tapers`). The two functions
# below work on those vectors, which makes the permutation tests of the Methods fast.

def pair_vectors(Fi, Fe, per_taper=False):
    """Vectors v (trials x freqs) of a pair from coefficients (tapers x trials x freqs), with
    PLV = |mean of v over trials|."""
    if per_taper:
        return (Fi / np.abs(Fi) * np.conj(Fe / np.abs(Fe))).mean(0)
    c = (Fi * np.conj(Fe)).mean(0)
    return c / np.abs(c)


def cross_vectors(Fi, Fe, per_taper=False):
    """The same for every trial of channel i with every trial of channel j (trials x trials x
    freqs): entry [n, perm[n]] gives the PLV with the trials of j permuted."""
    if per_taper:
        Fi, Fe = Fi / np.abs(Fi), Fe / np.abs(Fe)
    c = np.einsum("knf,kmf->nmf", Fi, np.conj(Fe), optimize=True) / Fi.shape[0]
    return c if per_taper else c / np.abs(c)


def plv_surrogates(C, perms):
    """PLVs (perms x freqs) with the trials of the second channel permuted, from `cross_vectors`."""
    n = C.shape[0]
    return np.abs(C[np.arange(n)[None], perms].mean(1))


def plv_difference(va, vb, rng, n_perm=200, extra=0):
    """PLV(a) - PLV(b) from `pair_vectors` and the 95th percentile of `n_perm` differences with the
    epochs randomly assigned to the two conditions (Methods, Phase-locking value). With `extra`,
    also that many further differences under random assignment (for the test's false-positive rate)."""
    v = np.concatenate([va, vb])
    na, n = len(va), len(va) + len(vb)
    G = random_masks(na, n, n_perm + extra, rng).astype(float)
    null = np.abs(G @ v) / na - np.abs((1 - G) @ v) / (n - na)
    d = np.abs(va.mean(0)) - np.abs(vb.mean(0))
    return d, np.percentile(null[:n_perm], 95, axis=0), null[n_perm:]


# ---- pseudopopulation decoding (Methods''')

# ---- smoothing, lambda
rep('''def _svd(M):''','''def smooth_rates(counts, bin_s, sd_s, half_s):
    """Rates (Hz) of spike counts (trials x bins) smoothed with a Gaussian of SD `sd_s` cut at
    +/- `half_s`. The kernel is renormalized over the bins inside the stored trial, so a constant
    rate stays constant at the trial's edges (a plain convolution pads with zeros and halves it)."""
    from scipy.ndimage import convolve1d
    h = int(round(half_s / bin_s))
    k = np.exp(-0.5 * (np.arange(-h, h + 1) * bin_s / sd_s) ** 2)
    x = convolve1d(np.asarray(counts, float), k, axis=1, mode="constant")
    w = convolve1d(np.ones((1, counts.shape[1])), k, axis=1, mode="constant")
    return x / w / bin_s


# "smoothed the rates in a window of 1000 ms with a Gaussian kernel" (Methods, dPCA of firing
# rates) does not give the kernel's width. Readings, as (SD, half width) in s: the window as +/- 3 SD;
# the window as MATLAB's smoothdata and gausswin take it (SD a fifth of the window; the toolboxes the
# Methods name are MATLAB ones); a quarter; and 1000 ms as the full width at half maximum.
DPCA_KERNELS = {"SD 167 ms": (1 / 6, 0.5), "SD 200 ms": (0.2, 0.5), "SD 250 ms": (0.25, 0.5),
                "FWHM 1000 ms": (1 / 2.3548, 3 / 2.3548)}


def _svd(M):''')
rep('''def cumulative_ev(comps, Xf, total, k):''','''def cv_lambda(trials, z, rng, n_rep=10, n_comp=10, lambdas=None):
    """Cross-validated regularization of the dPCA toolbox (dpca_optimizeLambda; Kobak et al. 2016,
    Materials and methods, Regularization), for neurons not recorded together: one trial per neuron and set size
    is held out, dPCA is fitted to the average of the others, and lambda minimizes the error of
    reconstructing each marginalization of the training averages from the held-out trials.
    trials: per neuron a list of 3 arrays (trials x times); z: per neuron (mean, SD)."""
    lambdas = 1e-7 * 1.5 ** np.arange(26) if lambdas is None else lambdas
    err = np.zeros((n_rep, len(lambdas)))
    for r in range(n_rep):
        tr, te = [], []
        for ts, (m, sd) in zip(trials, z):
            a, b = [], []
            for x in ts:
                j = rng.integers(len(x))
                b.append(x[j])
                a.append((x.sum(0) - x[j]) / (len(x) - 1))
            tr.append((np.array(a) - m) / sd)
            te.append((np.array(b) - m) / sd)
        tr, te = np.array(tr), np.array(te)
        mu = tr.mean(axis=(1, 2), keepdims=True)
        T, E = tr - mu, (te - mu).reshape(len(te), -1)
        Mt = np.broadcast_to(T.mean(1, keepdims=True), T.shape).reshape(len(T), -1)
        marg = {"time": Mt, "set size": T.reshape(len(T), -1) - Mt}
        for i, lam in enumerate(lambdas):
            comps, _, tot = dpca(tr, 2 * n_comp, lam, per_marg=n_comp)
            e = 0.0
            for name, X in marg.items():
                F = np.array([c["encoder"] for c in comps if c["marg"] == name]).T
                W = np.array([c["decoder"] for c in comps if c["marg"] == name])
                e += np.sum((X - F @ (W @ E)) ** 2)
            err[r, i] = e / tot
    m = err.mean(0)
    return float(lambdas[np.argmin(m)]), lambdas, m


def cumulative_ev(comps, Xf, total, k):''')
rep('''def dpca(X, n_comp=15, lam=0.0):''','''def dpca(X, n_comp=15, lam=0.0, per_marg=None):''')
rep('''        for k in range(min(n_comp, U.shape[1])):''','''        for k in range(min(per_marg or n_comp, U.shape[1])):''')

# ---- PPC
i=s.index('def ppc2(Z, trial_of):'); s=s[:i]+'''def ppc(Z, trial_of, weighting="trial pairs"):
    """Pairwise phase consistency of Vinck et al. (2012) per frequency, from the spikes' phases Z
    (spikes x freqs; NaN where a spike's window leaves the trial, which leaves the spike out at that
    frequency alone). Only pairs of spikes from different trials count. `weighting` "trial
    pairs" is P-hat-2 (the Methods' estimator, FieldTrip's ppc2): the mean over pairs of trials of
    the mean over their spike pairs. "spike pairs" is P-hat-1: all spike pairs pooled."""
    with np.errstate(divide="ignore", invalid="ignore"):
        Z = Z / np.abs(Z)
    ok = np.isfinite(Z)
    tr = np.unique(trial_of, return_inverse=True)[1]
    M = tr.max() + 1
    order = np.argsort(tr, kind="stable")
    first = np.searchsorted(tr[order], np.arange(M))
    Sm = np.add.reduceat(np.where(ok, Z, 0)[order], first, axis=0)
    Nm = np.add.reduceat(ok[order].astype(float), first, axis=0)
    if weighting == "trial pairs":
        with np.errstate(divide="ignore", invalid="ignore"):
            Sm = np.where(Nm > 0, Sm / Nm, 0)
        Nm = (Nm > 0).astype(float)
    num = np.abs(Sm.sum(0)) ** 2 - (np.abs(Sm) ** 2).sum(0)
    den = Nm.sum(0) ** 2 - (Nm ** 2).sum(0)
    with np.errstate(divide="ignore", invalid="ignore"):
        return np.where(den > 0, num / den, np.nan)
'''
open(p,'w').write(s)
E
python3 $TMPDIR/dev/edit1.py
cat > $TMPDIR/dev/t1.py <<'E'
import sys; sys.path.insert(0,'entries/boran-2019'); import numpy as np, sternberg as S
r=np.random.default_rng(0)
# PLV equivalence
Fi=r.normal(size=(7,30,9))+1j*r.normal(size=(7,30,9)); Fe=Fi*.5+r.normal(size=(7,30,9))+1j*r.normal(size=(7,30,9))
for pt,fn in [(0,S.plv),(1,S.plv_tapers)]:
    v=S.pair_vectors(Fi,Fe,pt); p=r.permutation(30)
    print(np.allclose(np.abs(v.mean(0)),fn(Fi,Fe)),np.allclose(S.plv_surrogates(S.cross_vectors(Fi,Fe,pt),p[None])[0],fn(Fi,Fe[:,p])))
# PPC brute force, unequal counts, some NaN
tr=np.repeat([0,1,2,3],[1,8,3,5]); Z=np.exp(1j*r.normal(0,1,(17,3))); Z[2,0]=np.nan
def brute(z,t,k):
    ok=np.isfinite(z); z,t=z[ok],t[ok]; D=(z[:,None]*z[None].conj()).real; a=[];
    ps=[D[np.ix_(t==i,t==j)] for i in np.unique(t) for j in np.unique(t) if i!=j]
    return np.mean([p.mean() for p in ps]) if k else np.concatenate([p.ravel() for p in ps]).mean()
print(np.allclose(S.ppc(Z,tr),[brute(Z[:,f],tr,1) for f in range(3)]),np.allclose(S.ppc(Z,tr,'spike pairs'),[brute(Z[:,f],tr,0) for f in range(3)]))
x=np.full((2,400),3.); print([np.ptp(S.smooth_rates(x,.02,*k)) for k in S.DPCA_KERNELS.values()])
E
executed/boran-2019/.venv/bin/python $TMPDIR/dev/t1.py
```

```
True True
True True
True True
[np.float64(8.526512829121202e-14), np.float64(5.684341886080802e-14), np.float64(5.684341886080802e-14), np.float64(8.526512829121202e-14)]
```

**Agent calls Bash**

```bash
for u in "https://elifesciences.org/articles/10989" "https://raw.githubusercontent.com/machenslab/dPCA/master/matlab/dpca_optimizeLambda.m" "https://raw.githubusercontent.com/fieldtrip/fieldtrip/master/ft_connectivityanalysis.m" "https://raw.githubusercontent.com/fieldtrip/fieldtrip/master/contrib/spike/ft_spiketriggeredspectrum_stat.m"; do f=$TMPDIR/dev/$(basename $u).txt; curl -sL -m 25 -o $f -w "%{http_code} %{size_download} $u\n" $u; done; cd $TMPDIR/dev; grep -n -i "simultaneous\|training\|lambdas =\|errors(" dpca_optimizeLambda.m.txt | head -40; grep -n "plv" ft_connectivityanalysis.m.txt | head -30; grep -n -i "ppc2" ft_spiketriggeredspectrum_stat.m.txt | head
```

```
200 3038 https://elifesciences.org/articles/10989
200 10904 https://raw.githubusercontent.com/machenslab/dPCA/master/matlab/dpca_optimizeLambda.m
200 58195 https://raw.githubusercontent.com/fieldtrip/fieldtrip/master/ft_connectivityanalysis.m
200 20956 https://raw.githubusercontent.com/fieldtrip/fieldtrip/master/contrib/spike/ft_spiketriggeredspectrum_stat.m
52:%                        'training'   - use test data to reconstruct training
57:% 'simultaneous'    - if the dataset is simultaneously recorded (true) or
72:                 'method',         'training',          ...
73:                 'simultaneous',   false,               ...
99:% Note (12 Jul 2016): the function was updating the noise cov for the training
100:% data without recomputing it. It's tricky to implement for simultaneous
110:        'simultaneous', options.simultaneous);
115:    % Note (12 Jul 2016): the function was updating the noise cov for the training
116:    % data without recomputing it. It's tricky to implement for simultaneous
126:                      'simultaneous', options.simultaneous, 'type', options.noiseCovType);
165:            elseif strcmp(options.method, 'training')
187:        errors(l,rep) = cumError / sum(margVar_toNormalize);
203:optimalLambdas = options.lambdas(indm);
206:    lambdas = options.lambdas;
31:%     'plv',       phase-locking value, support for freq and freqmvar data
65:%                     partialized out, support for method 'coh', 'csd', 'plv'
[... 16 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; sed -n 20,36p ft_spiketriggeredspectrum_stat.m.txt; sed -n 236,300p ft_spiketriggeredspectrum_stat.m.txt; echo =====DPCA; sed -n 60,205p dpca_optimizeLambda.m.txt; echo ====FT; sed -n 284,300p ft_connectivityanalysis.m.txt; sed -n 545,575p ft_connectivityanalysis.m.txt; sed -n 686,712p ft_connectivityanalysis.m.txt
```

```
%              spike pairs (Vinck et al., 2010).
%     -'ppc1': computes the pairwise-phase consistency across all available
%              spike pairs with exclusion of spike pairs in the same trial.
%              This avoids history effects within spike-trains to influence
%              phase lock statistics.
%     -'ppc2': computes the PPC across all spike pairs with exclusion of
%              spike pairs in the same trial, but applies a normalization
%              for every set of trials. This estimator has more variance but
%              is more robust against dependencies between spike phase and
%              spike count.
%         
% cfg.timwin  = double or 'all' (default)
%   - double: indicates we compute statistic with a
%            sliding window of cfg.timwin, i.e. time-resolved analysis.
%   - 'all': we compute statistic over all time-points,
%            i.e. in non-time resolved fashion.
%
     out  = rayleightest(spike.fourierspctrm); % the rayleigh test
    case 'ppc0'
     out  = ppc(spike.fourierspctrm);
[... 286 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/loadsig.py <<'E'
import sys,os,pickle,time; sys.path.insert(0,'entries/boran-2019'); import sternberg as S
if __name__=='__main__':
    A,D=pickle.load(open(os.environ['TMPDIR']+'/dev/AD.pkl','rb')); t=time.time()
    SIG=S.load_signals(A,workers=20); pickle.dump(SIG,open(os.environ['TMPDIR']+'/dev/SIG2.pkl','wb')); print(time.time()-t)
    seen=set(); tot={k:0 for k in S.CHANNEL_SETS}
    for d in D:
        if d['subject'] in seen: continue
        seen.add(d['subject']); m=SIG[d['path']]; 
        for k in tot: tot[k]+=len(S.channel_set(m,k))
        print(d['subject'],m['hipp_channels'],m['hipp_second'],{k:S.channel_set(m,k) for k in tot})
    print(tot)
E
executed/boran-2019/.venv/bin/python $TMPDIR/dev/loadsig.py
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/dp.py <<'E'
import sys,os,pickle,time; sys.path.insert(0,'entries/boran-2019'); import sternberg as S, numpy as np
A,D=pickle.load(open(os.environ['TMPDIR']+'/dev/AD.pkl','rb')); t0=time.time()
E=np.round(np.arange(-6,2+1e-9,.02),4); T=[];ATL=S.ATLAS_REGION
U=[]
for d in D:
    tr=d['trials']; lab=dict(zip(d['electrodes'].label,d['electrodes'].location))
    for u in d['units']:
        r=S.tip_regions(d['subject'],u['bundle'],lab,set())[0]
        if r=='other': continue
        c=tr.correct.to_numpy(); al=S.aligned_spikes(u['spikes'],tr.probe.to_numpy())
        U.append((S.binned(al,E)[c],tr.set_size.to_numpy()[c],r))
print(len(U),time.time()-t0,flush=True)
TT=np.arange(-6,2,.02)+.01; mt=(TT>=-3)&(TT<0)
for kn,(sd,h) in S.DPCA_KERNELS.items():
    X=[];tri=[];z=[]
    for b,s,_ in U:
        r=S.smooth_rates(b,.02,sd,h); f=b[:,:50].sum(1)/1.0; m=f.mean(); sd_=f.std(ddof=1) or 1.
        ts=[r[s==v] for v in (4,6,8)]; tri.append(ts); z.append((m,sd_)); X.append((np.array([t.mean(0) for t in ts])-m)/sd_)
    X=np.array(X); t=time.time()
    lam,L,err=S.cv_lambda(tri,z,np.random.default_rng(1),n_rep=2); tc=time.time()-t
    for l in (0.,lam):
        c,Xf,tot=S.dpca(X,15,l); ss=[k for k in c if k['marg']=='set size'][:2]
        P=np.array([[q['z'][i][mt].mean() for q in ss] for i in range(3)]); v=P-P.mean(0); a=np.sort(np.degrees(np.arctan2(v[:,1],v[:,0]))); a=np.sort(np.diff(np.r_[a,a[0]+360]))
        # vertex angles
        print(kn,'lam %.2g'%l,'ev3 %.1f ev15 %.1f'%(S.cumulative_ev(c,Xf,tot,3),S.cumulative_ev(c,Xf,tot,15)),[q['marg'][0] for q in c[:6]],a.round(1),'cv %.1fs'%tc,flush=True)
    t=time.time(); rng=np.random.default_rng(3); PER={'fix':(-6,-5),'enc':(-5,-3),'mnt':(-3,0),'ret':(0,1),'ret2':(0,2)}; O=[]
    for i in range(40):
        c=S.dpca(X[rng.integers(0,len(X),len(X)//5)],15,0.)[0]; Z=np.array([[q['z'][s] for q in c] for s in range(3)])
        V=np.sqrt((np.diff(Z,axis=2)**2).sum(1)).mean(0)/15/.02; Dd=np.mean([np.sqrt(((Z[i]-Z[j])**2).sum(0)) for i,j in ((0,1),(0,2),(1,2))],0)
        O.append([V[((TT>=a)&(TT<b))[1:]].mean() for a,b in PER.values()]+[Dd[(TT>=a)&(TT<b)].mean() for a,b in PER.values()])
    print('   V',np.mean(O,0)[:5].round(2),'D',np.mean(O,0)[5:].round(2),'%.2fs/run'%((time.time()-t)/40),flush=True)
E
executed/boran-2019/.venv/bin/python $TMPDIR/dev/dp.py
```

```
93.08523440361023
01 ['AHL', 'PHL', 'PHR'] [2, 2, 2] {'name': [0, 1, 2], 'name+': [0, 1, 2], 'label': [0, 1, 2]}
02 ['AHL', 'AHR', 'PHL', 'PHR'] [2, 2, 2, 2] {'name': [0, 1, 2, 3], 'name+': [0, 1, 2, 3], 'label': [0, 2, 3]}
03 ['AHL', 'AHR', 'PHL'] [2, 2, 2] {'name': [0, 1, 2], 'name+': [0, 1, 2], 'label': [0, 1, 2]}
04 ['AHL', 'AHR', 'PHL', 'PHR'] [2, 2, 2, 2] {'name': [0, 1, 2, 3], 'name+': [0, 1, 2, 3], 'label': [0, 1, 2, 3]}
05 ['AHL', 'AL', 'PHR'] [2, 2, 2] {'name': [0, 2], 'name+': [0, 2], 'label': [0, 1, 2]}
06 ['AHL', 'AHR', 'AR', 'ECL', 'PHL', 'PHR'] [2, 2, 2, 2, 2, 2] {'name': [0, 1, 4, 5], 'name+': [0, 1, 4, 5], 'label': [0, 1, 2, 3, 4, 5]}
07 ['AHL', 'AHR', 'ECL', 'PHL', 'PHR'] [2, 2, 2, 2, 2] {'name': [0, 1, 3, 4], 'name+': [0, 1, 3, 4], 'label': [0, 1, 2, 3, 4]}
08 ['AHL', 'AHR', 'AR', 'PHL', 'PHR'] [3, 2, 2, 2, 2] {'name': [1, 3, 4], 'name+': [0, 1, 3, 4], 'label': [0, 1, 2, 3, 4]}
09 ['AHL', 'AHR', 'PHL', 'PHR'] [2, 2, 2, 2] {'name': [0, 1, 2, 3], 'name+': [0, 1, 2, 3], 'label': [0, 1, 2, 3]}
{'name': 31, 'name+': 32, 'label': 36}
```

```
1459 2.0939083099365234
SD 167 ms lam 0 ev3 31.6 ev15 63.0 ['t', 's', 't', 't', 't', 's'] [ 76.7 137.5 145.8] cv 96.8s
SD 167 ms lam 0.0025 ev3 31.6 ev15 63.0 ['t', 's', 't', 't', 't', 's'] [ 76.7 137.5 145.8] cv 96.8s
   V [0.53 0.93 0.75 1.43 1.07] D [4.2  7.5  7.55 5.64 5.78] 0.18s/run
SD 200 ms lam 0 ev3 34.4 ev15 67.9 ['t', 's', 't', 't', 't', 's'] [ 77.6 137.  145.4] cv 97.5s
SD 200 ms lam 0.0025 ev3 34.4 ev15 67.9 ['t', 's', 't', 't', 't', 's'] [ 77.6 137.  145.4] cv 97.5s
   V [0.46 0.82 0.63 1.22 0.92] D [4.3  7.36 7.44 5.55 5.74] 0.15s/run
SD 250 ms lam 0 ev3 37.5 ev15 72.8 ['t', 's', 't', 't', 't', 's'] [ 78.5 136.5 145. ] cv 98.2s
SD 250 ms lam 0.0025 ev3 37.5 ev15 72.8 ['t', 's', 't', 't', 't', 's'] [ 78.5 136.5 145. ] cv 98.2s
   V [0.42 0.73 0.56 1.04 0.79] D [4.5  7.23 7.33 5.5  5.75] 0.14s/run
FWHM 1000 ms lam 0 ev3 49.8 ev15 88.9 ['t', 's', 't', 't', 's', 't'] [ 81.7 135.5 142.9] cv 97.5s
FWHM 1000 ms lam 0.0017 ev3 49.8 ev15 88.9 ['t', 's', 't', 't', 's', 't'] [ 81.7 135.5 142.9] cv 97.5s
   V [0.27 0.44 0.33 0.56 0.44] D [5.25 6.64 6.83 5.23 5.6 ] 0.15s/run
```

**Agent calls Bash**

```bash
python3 - <<'E'
p='entries/boran-2019/sternberg.py'; s=open(p).read()
a='''    reconstructing each marginalization of the training averages from the held-out trials.
    trials: per neuron a list of 3 arrays (trials x times); z: per neuron (mean, SD)."""'''
b='''    reconstructing each marginalization of the training averages from the held-out trials. The
    toolbox's noise covariance term is left out. Lambda is relative to the norm of the data, so it can be
    found on thinned time points of the smoothed rates.
    trials: per neuron a list of 3 arrays (trials x times); z: per neuron (mean, SD)."""'''
assert a in s; s=s.replace(a,b).replace("rng, n_rep=10, n_comp=10, lambdas=None","rng, n_rep=10, n_comp=25, lambdas=None"); open(p,'w').write(s)
E
cat > $TMPDIR/dev/dp2.py <<'E'
import sys,os,pickle,time
for k in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS'): os.environ[k]='1'
sys.path.insert(0,'entries/boran-2019'); import sternberg as S, numpy as np
from concurrent.futures import ProcessPoolExecutor
E=np.round(np.arange(-6,2+1e-9,.02),4); TT=np.arange(-6,2,.02)+.01; mt=(TT>=-3)&(TT<0)
def pairs(Z,m): return [float(np.sqrt(((Z[i]-Z[j])**2).sum(0))[m].mean()) for i,j in ((0,1),(0,2),(1,2))]
def job(kn):
    sd,h=S.DPCA_KERNELS[kn]; U=pickle.load(open(os.environ['TMPDIR']+'/dev/U.pkl','rb')); out=[kn]
    SM=[]
    for b,s in U:
        f=b[:,:50].sum(1)/1.0; SM.append((S.smooth_rates(b,.02,sd,h),s,f.mean(),f.std(ddof=1) or 1.))
    mk=lambda p=None:np.array([(np.array([r[(s if p is None else p.permutation(s))==0].mean(0)]) if 0 else (lambda q:(np.array([r[q==v].mean(0) for v in (4,6,8)])-m)/d)(s if p is None else p.permutation(s))) for r,s,m,d in SM])
    X=mk(); t=time.time(); lam=S.cv_lambda([[r[s==v][:,2::5] for v in (4,6,8)] for r,s,_,_ in SM],[(m,d) for _,_,m,d in SM],np.random.default_rng(1),n_rep=5)[0]; out.append('lam %.2g %.0fs'%(lam,time.time()-t))
    c,Xf,tot=S.dpca(X,15,lam); out.append('ev %.1f %.1f'%(S.cumulative_ev(c,Xf,tot,3),S.cumulative_ev(c,Xf,tot,15)))
    rng=np.random.default_rng(2); Zs=lambda c,n:np.array([[q['z'][s] for q in c[:n]] for s in range(3)])
    o15,o3=pairs(Zs(c,15),mt),pairs(Zs(c,3),mt); N=[S.dpca(mk(rng),15,0.)[0] for _ in range(20)]
    n15=np.array([pairs(Zs(q,15),mt) for q in N]); n3=np.array([pairs(Zs(q,3),mt) for q in N])
    out+=['d15',np.round(o15,1),'null max',n15.max(0).round(1),'P',((n15>=o15).sum(0)+1)/21,'d3',np.round(o3,1),n3.max(0).round(1),((n3>=o3).sum(0)+1)/21]
    PER={'fix':(-6,-5),'fix.5':(-5.5,-5),'enc':(-5,-3),'mnt':(-3,0),'ret':(0,1),'ret2':(0,2)};O=[]
    for i in range(60):
        c=S.dpca(X[rng.integers(0,len(X),len(X)//5)],15,0.)[0]; Z=Zs(c,15)
        V=np.sqrt((np.diff(Z,axis=2)**2).sum(1)).mean(0)/15/.02; Dd=np.mean([np.sqrt(((Z[i]-Z[j])**2).sum(0)) for i,j in ((0,1),(0,2),(1,2))],0)
        O.append([V[((TT>=a)&(TT<b))[1:]].mean() for a,b in PER.values()]+[Dd[(TT>=a)&(TT<b)].mean() for a,b in PER.values()])
    O=np.array(O); return out+['\n  V',O.mean(0)[:6].round(3),'sd',O.std(0)[:6].round(3),'D',O.mean(0)[6:].round(2),'sd',O.std(0)[6:].round(2)]
if __name__=='__main__':
    A,D=pickle.load(open(os.environ['TMPDIR']+'/dev/AD.pkl','rb')); U=[]
    for d in D:
        tr=d['trials']; lab=dict(zip(d['electrodes'].label,d['electrodes'].location)); c=tr.correct.to_numpy()
        for u in d['units']:
            if S.tip_regions(d['subject'],u['bundle'],lab,set())[0]!='other': U.append((S.binned(S.aligned_spikes(u['spikes'],tr.probe.to_numpy()),E)[c],tr.set_size.to_numpy()[c]))
    pickle.dump(U,open(os.environ['TMPDIR']+'/dev/U.pkl','wb')); t=time.time()
    with ProcessPoolExecutor(4) as ex:
        for r in ex.map(job,S.DPCA_KERNELS): print(*r,flush=True)
    print(time.time()-t)
E
executed/boran-2019/.venv/bin/python $TMPDIR/dev/dp2.py
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/gin.py <<'E'
import sys,os,io,time; sys.path.insert(0,'entries/boran-2019'); import sternberg as S,h5py
from concurrent.futures import ThreadPoolExecutor
def f(a):
    s,k=a; r=S._gin_request("GET",S.GIN+f"Data_Subject_{s:02d}_Session_{k:02d}.h5",1800); 
    with h5py.File(io.BytesIO(r.content),'r') as h:
        g=h['data'][list(h['data'])[0]]; da=list(g['data_arrays']); g2=list(g['groups']) if 'groups' in g else None
        return a,len(r.content)/1e6,[x for x in da if 'pike' in x][:4],sum('pike' in x for x in da),g2,sorted({x.split('_')[0]+'_'+'_'.join(x.split('_')[1:3]) for x in da})[:12]
t=time.time()
with ThreadPoolExecutor(3) as ex:
    for r in ex.map(f,[(1,3),(6,3),(3,1)]): print(*r,flush=True)
print(time.time()-t)
E
executed/boran-2019/.venv/bin/python $TMPDIR/dev/gin.py
```

```
SD 167 ms lam 0.0025 53s ev 31.6 63.0 d15 [16.9 18.2 15.9] null max [14.2 14.1 18. ] P [0.04761905 0.04761905 0.52380952] d3 [14.5 13.9  3.6] [0. 0. 0.] [0.04761905 0.04761905 0.04761905] 
  V [0.524 0.571 0.946 0.774 1.421 1.047] sd [0.045 0.056 0.084 0.132 0.222 0.121] D [4.21 4.24 7.57 7.9  5.9  5.91] sd [0.59 0.62 0.64 1.57 0.77 0.49]
SD 200 ms lam 0.0025 54s ev 34.4 67.9 d15 [16.9 18.2 15.4] null max [13.9 13.8 17.3] P [0.04761905 0.04761905 0.52380952] d3 [14.5 14.   3.3] [0. 0. 0.] [0.04761905 0.04761905 0.04761905] 
  V [0.454 0.53  0.829 0.642 1.212 0.9  ] sd [0.037 0.047 0.073 0.097 0.18  0.1  ] D [4.28 4.34 7.41 7.78 5.77 5.89] sd [0.59 0.57 0.64 1.55 0.73 0.48]
SD 250 ms lam 0.0025 54s ev 37.5 72.8 d15 [16.9 18.1 14.9] null max [13.6 14.1 16.6] P [0.04761905 0.04761905 0.52380952] d3 [14.5 14.   3. ] [0. 0. 0.] [0.04761905 0.04761905 0.04761905] 
  V [0.423 0.517 0.746 0.568 1.028 0.782] sd [0.029 0.039 0.067 0.079 0.142 0.082] D [4.49 4.58 7.29 7.69 5.73 5.91] sd [0.6  0.57 0.61 1.51 0.69 0.46]
FWHM 1000 ms lam 0.0025 55s ev 49.8 88.9 d15 [16.9 17.1 13.2] null max [12.7 12.7 15.1] P [0.04761905 0.04761905 0.66666667] d3 [14.3 14.   1.7] [0. 0. 0.] [0.04761905 0.04761905 0.04761905] 
  V [0.26  0.35  0.45  0.338 0.566 0.451] sd [0.023 0.028 0.043 0.04  0.07  0.042] D [5.25 5.23 6.68 7.19 5.42 5.71] sd [0.33 0.28 0.55 1.4  0.58 0.34]
182.62973546981812
```

```
(1, 3) 350.69122 [] 0 ['iEEG data', 'Scalp EEG data', 'Trial events single tags iEEG', 'Trial events single tags scalp EEG', 'Spike times', 'Spike waveforms', 'Trial events single tags spike times', 'Spike times multitags', 'iEEG electrode information', 'Scalp EEG electrode information'] ['Scalp_EEG_Data', 'Scalp_EEG_Electrode', 'Scalp_Electrode_EEGLAB', 'iEEG_Data_Trial', 'iEEG_Electrode_MNI', 'iEEG_Electrode_Manual', 'iEEG_Electrode_Map']
(6, 3) 498.87103 ['Spike_Times_Unit_1_uAHL_2_Trial_01', 'Spike_Times_Unit_1_uAHL_2_Trial_02', 'Spike_Times_Unit_1_uAHL_2_Trial_03', 'Spike_Times_Unit_1_uAHL_2_Trial_04'] 1950 ['iEEG data', 'Scalp EEG data', 'Trial events single tags iEEG', 'Trial events single tags scalp EEG', 'Spike times', 'Spike waveforms', 'Trial events single tags spike times', 'Spike times multitags', 'iEEG electrode information', 'Scalp EEG electrode information'] ['Scalp_EEG_Data', 'Scalp_EEG_Electrode', 'Scalp_Electrode_EEGLAB', 'Spike_Times_Unit', 'Spike_Waveform_Unit', 'iEEG_Data_Trial', 'iEEG_Electrode_MNI', 'iEEG_Electrode_Manual', 'iEEG_Electrode_Map']
(3, 1) 296.073321 ['Spike_Times_Unit_1_uAHL_8_Trial_01', 'Spike_Times_Unit_1_uAHL_8_Trial_02', 'Spike_Times_Unit_1_uAHL_8_Trial_03', 'Spike_Times_Unit_1_uAHL_8_Trial_04'] 768 ['iEEG data', 'Scalp EEG data', 'Trial events single tags iEEG', 'Trial events single tags scalp EEG', 'Spike times', 'Spike waveforms', 'Trial events single tags spike times', 'Spike times multitags', 'iEEG electrode information', 'Scalp EEG electrode information'] ['Scalp_EEG_Data', 'Scalp_EEG_Electrode', 'Scalp_Electrode_EEGLAB', 'Spike_Times_Unit', 'Spike_Waveform_Unit', 'iEEG_Data_Trial', 'iEEG_Electrode_MNI', 'iEEG_Electrode_Manual', 'iEEG_Electrode_Map']
207.04501581192017
```

**Agent calls Bash**

```bash
python3 - <<'E'
p='entries/boran-2019/sternberg.py'; s=open(p).read()
a='''    U0, S0, Vt0 = _svd(Xf)
    keep = S0 > 1e-10 * S0[0]
    U0, S0, Vt0 = U0[:, keep], S0[keep], Vt0[keep]
    mu = (lam * np.sqrt(total)) ** 2
    comps = []
    for name, Xm in margs.items():
        B = ((Xm @ Vt0.T) * (S0 / (S0 ** 2 + mu))) @ U0.T
        U, s, Vt = _svd(B @ Xf)
        for k in range(min(per_marg or n_comp, U.shape[1])):
            enc = U[:, k]
            dec = U[:, k] @ B
'''
b='''    # With mu > 0 the same solution comes faster from X X' (Cholesky) and the leading eigenvectors of
    # (B X)(B X)', which are the left singular vectors of B X.
    mu = (lam * np.sqrt(total)) ** 2
    k_max = min(per_marg or n_comp, N)
    if lam > 0:
        from scipy.linalg import cho_factor, cho_solve, eigh
        XXt = Xf @ Xf.T
        cf = cho_factor(XXt + mu * np.eye(N))
    else:
        U0, S0, Vt0 = _svd(Xf)
        keep = S0 > 1e-10 * S0[0]
        U0, S0, Vt0 = U0[:, keep], S0[keep], Vt0[keep]
    comps = []
    for name, Xm in margs.items():
        if lam > 0:
            B = cho_solve(cf, Xf @ Xm.T).T
            U = eigh(B @ XXt @ B.T, subset_by_index=[N - k_max, N - 1])[1][:, ::-1]
        else:
            B = ((Xm @ Vt0.T) * (S0 / S0 ** 2)) @ U0.T
            U = _svd(B @ Xf)[0]
        for k in range(min(k_max, U.shape[1])):
            enc = U[:, k]
            dec = U[:, k] @ B
'''
assert a in s; s=s.replace(a,b); open(p,'w').write(s)
E
cat > $TMPDIR/dev/dp3.py <<'E'
import sys,os,pickle,time
for k in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS'): os.environ[k]='1'
sys.path.insert(0,'entries/boran-2019'); import sternberg as S, numpy as np
TT=np.arange(-6,2,.02)+.01; mt=(TT>=-3)&(TT<0); LAM=.0025
U=pickle.load(open(os.environ['TMPDIR']+'/dev/U.pkl','rb'))
def plane(c):
    q=[k for k in c if k['marg']=='set size'][:2]; Z=np.array([[k['z'][s] for k in q] for s in range(3)])
    return [float(np.sqrt(((Z[i]-Z[j])**2).sum(0))[mt].mean()) for i,j in ((0,1),(0,2),(1,2))]
sd,h=S.DPCA_KERNELS['SD 200 ms']; SM=[]
for b,s in U:
    f=b[:,:50].sum(1)*1.; SM.append((S.smooth_rates(b,.02,sd,h),s,f.mean(),f.std(ddof=1) or 1.))
def mk(p=None):
    o=[]
    for r,s,m,d in SM:
        q=s if p is None else p.permutation(s); o.append((np.array([r[q==v].mean(0) for v in (4,6,8)])-m)/d)
    return np.array(o)
X=mk(); t=time.time(); c,Xf,tot=S.dpca(X,15,LAM); t1=time.time()-t
c0=S.dpca(X,15,1e-9 if 0 else 0.)[0]; print('ev',S.cumulative_ev(c,Xf,tot,3),S.cumulative_ev(c,Xf,tot,15),'t %.2f svd %.2f'%(t1,time.time()-t-t1),[abs(a['ev']-b['ev']) for a,b in zip(c,c0)][:4],flush=True)
rng=np.random.default_rng(2); o=plane(c); N=np.array([plane(S.dpca(mk(rng),15,LAM)[0]) for _ in range(20)]); print('plane',o,'null mean',N.mean(0),'max',N.max(0),'P',((N>=o).sum(0)+1)/21)
sub=X[rng.integers(0,len(X),len(X)//5)]; t=time.time(); [S.dpca(sub,15,LAM) for _ in range(10)]; print('sub run',(time.time()-t)/10)
E
cat > $TMPDIR/dev/plvgrid.py <<'E'
import sys,os,pickle,time
for k in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS'): os.environ[k]='1'
sys.path.insert(0,'entries/boran-2019'); import sternberg as S, numpy as np, pandas as pd
A,D=pickle.load(open(os.environ['TMPDIR']+'/dev/AD.pkl','rb')); SIG=pickle.load(open(os.environ['TMPDIR']+'/dev/SIG2.pkl','rb'))
SUBJ={}
for d in D:
    s=SIG[d['path']]; j=SUBJ.setdefault(d['subject'],dict(eeg=[],ieeg=[],tr=[],m=s)); j['eeg'].append(s['eeg']); j['ieeg'].append(s['ieeg']); j['tr'].append(d['trials'])
for j in SUBJ.values():
    e=np.concatenate(j['eeg']); L=j['m']['eeg_labels']; e=e-(e[:,[L.index('A1')]]+e[:,[L.index('A2')]])/2; j['eeg']=e; j['ieeg']=np.concatenate(j['ieeg']); j['tr']=pd.concat(j['tr'],ignore_index=True); j['scalp']=[i for i,l in enumerate(L) if l not in('A1','A2')]
f=np.fft.rfftfreq(400,1/200); FK=f<=40; f=f[FK]; L2=slice(800,1200); EN=slice(200,600)
def mask(j,w,ss):
    t=j['tr']; m=~t.artifact.to_numpy()&t.set_size.isin(ss).to_numpy(); return m&t.correct.to_numpy() if w=='correct' else m
F={}
def co(sid,w,ss,per):
    k=(sid,w,ss,per)
    if k not in F:
        j=SUBJ[sid]; m=mask(j,w,ss); F[k]=tuple(S.mt_fourier(x[m][:,:,per],200.)[0][...,FK] for x in (j['ieeg'],j['eeg']))
    return F[k]
t=time.time(); rng=np.random.default_rng(1); T={}
import collections
fp=collections.Counter(); nfp=0
for sid,j in SUBJ.items():
  for w in ('correct','all'):
    Fi,Fe=co(sid,w,(8,),L2); n=Fi.shape[1]; P=np.array([rng.permutation(n) for _ in range(205)])
    for tp in (False,True):
        for h in range(Fi.shape[2]):
            for e in j['scalp']:
                C=S.cross_vectors(Fi[:,:,h],Fe[:,:,e],tp); s=S.plv_surrogates(C,P); T[sid,w,tp,h,e]=(np.abs(np.einsum('nnf->nf',C).mean(0)),np.percentile(s[:200],95,axis=0))
                if w=='correct': fp[tp]+=((s[200:]>T[sid,w,tp,h,e][1])[:,(f>=4)&(f<=30)]).any(1).sum(); nfp+=5
print('pairs',time.time()-t,'false pos',{k:v/(nfp/2) for k,v in fp.items()},flush=True)
pickle.dump(T,open(os.environ['TMPDIR']+'/dev/T.pkl','wb'))
def run(sig,k):
    a=b=k
    while a>0 and sig[a-1]: a-=1
    while b<len(sig)-1 and sig[b+1]: b+=1
    return a,b
PAP=dict(zip(sorted(SUBJ),[('Pz','L',.72),('F3','L',.40),('F3','L',.43),('F3','L',.85),('P3','L',.60),('O1','L',.50),('O1','R',.64),('O1','R',.57),('O1','R',.69)]))
for tp in (False,True):
 for cs in S.CHANNEL_SETS:
  for w in ('correct','all'):
   for fr in ((4,30),(1,40)):
    fs=(f>=fr[0])&(f<=fr[1]); B={}
    for sid,j in SUBJ.items():
        best=None
        for h in S.channel_set(j['m'],cs):
            for e in j['scalp']:
                p,th=T[sid,w,tp,h,e]; sg=(p>th)&fs
                if sg.any():
                    k=np.argmax(np.where(sg,p,-1))
                    if best is None or p[k]>best[0]: best=(p[k],h,e,k,run(sg,k))
        B[sid]=best
    wl=0;en=[0,0];en2=[0,0];wb=[];m=[0]*4;pairs=[]
    for sid,(p,h,e,k,(a,b)) in B.items():
        j=SUBJ[sid]; hn=j['m']['hipp_channels'][h]; en_=j['m']['eeg_labels'][e]; pe=PAP[sid]; q=(en_==pe[0],hn[-1]==pe[1],abs(p-pe[2])<=.1*pe[2]); m=[x+int(y) for x,y in zip(m,(*q,all(q)))]; pairs.append(f'{hn}-{en_}@{f[k]:g}')
        V=lambda ss,per:S.pair_vectors(*[X[:,:,c] for X,c in zip(co(sid,w,ss,per),(h,e))],tp)
        d,t95,_=S.plv_difference(V((8,),L2),V((4,),L2),rng); sg=d>t95; ib=np.zeros(len(f),bool); ib[a:b+1]=1; wbm=ib
        if (sg&ib).any():
            wl+=1; r=run(sg,np.argmax(np.where(sg&ib,d,-9))); wb.append((f[r[0]],f[r[1]])); wbm=np.zeros(len(f),bool); wbm[r[0]:r[1]+1]=1
        for i,ss in enumerate(((8,),(4,6,8))):
            d,t95,_=S.plv_difference(V(ss,L2),V(ss,EN),rng); en[i]+=((d>t95)&ib).any(); en2[i]+=((d>t95)&wbm).any()
    lo=np.median([f[x[4][0]] for x in B.values()]);hi=np.median([f[x[4][1]] for x in B.values()]); wb=np.array(wb)
    print('taper' if tp else 'avg',cs,w,fr,'band %.2f-%.2f'%(lo,hi),'S1 el/hem/plv/all',m,'WL',wl,np.median(wb,0),wb.min(),wb.max(),'ENC',en,en2,' '.join(pairs),flush=True)
print(time.time()-t)
E
P=executed/boran-2019/.venv/bin/python; $P $TMPDIR/dev/dp3.py > $TMPDIR/dev/dp3.out 2>&1 & 
P=executed/boran-2019/.venv/bin/python; $P $TMPDIR/dev/plvgrid.py; wait; cat $TMPDIR/dev/dp3.out
```

```
entries/boran-2019/sternberg.py:575: RuntimeWarning: invalid value encountered in divide
  return c if per_taper else c / np.abs(c)
entries/boran-2019/sternberg.py:573: RuntimeWarning: invalid value encountered in divide
  Fi, Fe = Fi / np.abs(Fi), Fe / np.abs(Fe)
pairs 17.13181781768799 false pos {False: np.float64(0.6706467661691542), True: np.float64(0.7129353233830846)}
Traceback (most recent call last):
  File "/tmp/claude-1001/dev/plvgrid.py", line 53, in <module>
    for sid,(p,h,e,k,(a,b)) in B.items():
            ^^^^^^^^^^^^^^^
TypeError: cannot unpack non-iterable NoneType object
ev 34.43294750844586 67.89734108801878 t 1.60 svd 2.69 [np.float64(0.0014856193082124491), np.float64(0.0016716546060475679), np.float64(0.00035117238766879666), np.float64(0.00020819985351305803)]
plane [15.5416184026251, 14.437976499200037, 8.756204666538396] null mean [7.92205137 8.34097612 9.70202701] max [10.07425045 10.13398092 13.03785646] P [0.04761905 0.04761905 0.76190476]
sub run 0.03637111186981201
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/flat.py <<'E'
import os,pickle,numpy as np
A,D=pickle.load(open(os.environ['TMPDIR']+'/dev/AD.pkl','rb')); SIG=pickle.load(open(os.environ['TMPDIR']+'/dev/SIG2.pkl','rb'))
for d in D:
    s=SIG[d['path']]
    for k,L in (('eeg',s['eeg_labels']),('ieeg',s['hipp_channels'])):
        x=s[k]; fl=(np.ptp(x[:,:,800:1200],axis=2)==0)|(np.ptp(x[:,:,200:600],axis=2)==0); nn=~np.isfinite(x).all(2)
        if fl.any() or nn.any(): print(d['subject'],d['session'],k,{L[i]:int(fl[:,i].sum()) for i in range(len(L)) if fl[:,i].any()},'nan',{L[i]:int(nn[:,i].sum()) for i in range(len(L)) if nn[:,i].any()},'of',len(x),'artifact',int((d['trials'].artifact.to_numpy()&(fl|nn).any(1)).sum()),'trials',(fl|nn).any(1).sum())
E
executed/boran-2019/.venv/bin/python $TMPDIR/dev/flat.py
```

```
08 05 eeg {'F3': 49, 'F4': 49, 'C3': 49, 'C4': 49, 'P3': 49, 'P4': 49, 'O1': 49, 'O2': 49, 'F7': 49, 'F8': 49, 'T3': 49, 'T4': 49, 'T5': 49, 'T6': 49, 'Fz': 49, 'Cz': 49, 'Pz': 49, 'A1': 49, 'A2': 49} nan {} of 49 artifact 0 trials 49
08 05 ieeg {'AHL': 49, 'AHR': 49, 'AR': 49, 'PHL': 49, 'PHR': 49} nan {} of 49 artifact 0 trials 49
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/raw85.py <<'E'
import sys,os,pickle,io; sys.path.insert(0,'entries/boran-2019'); import sternberg as S,numpy as np,h5py
A,D=pickle.load(open(os.environ['TMPDIR']+'/dev/AD.pkl','rb'))
d=[d for d in D if d['path'].startswith('sub-08/sub-08_ses-05')][0]
with S.open_asset(d['asset_id']) as f:
    for k in ('eeg','ieeg'):
        x=f[f'acquisition/ecephys.{k}/data']; y=x[:16000*3]; print(k,x.shape,x.dtype,dict(x.attrs),'unique',np.unique(y)[:5],'end',np.unique(x[-16000:])[:5])
    x=f['acquisition/ecephys.lfp/data']; print('lfp',x.shape,x[:32000,:4].std(0), x[-32000:,:4].std(0))
r=S._gin_request("GET",S.GIN+"Data_Subject_08_Session_05.h5",1800)
with h5py.File(io.BytesIO(r.content),'r') as h:
    g=h['data'][list(h['data'])[0]]['data_arrays']; K=[k for k in g if k.startswith(('iEEG_Data','Scalp_EEG_Data'))]; print(len(r.content)/1e6,K[:2],K[-2:])
    for k in (K[0],K[1],K[-2],K[-1]): y=g[k]['data'][:]; print(k,y.shape,y.std(),np.unique(y)[:4])
E
executed/boran-2019/.venv/bin/python $TMPDIR/dev/raw85.py
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/gin2.py <<'E'
import sys,os,io,time,re; sys.path.insert(0,'entries/boran-2019'); import sternberg as S,h5py,collections
from concurrent.futures import ThreadPoolExecutor
def f(a):
    s,k=a; r=S._gin_request("GET",S.GIN+f"Data_Subject_{s:02d}_Session_{k:02d}.h5",1800)
    with h5py.File(io.BytesIO(r.content),'r') as h:
        da=list(h['data'][list(h['data'])[0]]['data_arrays']); U={re.sub(r'_Trial_\d+$','',x) for x in da if x.startswith('Spike_Times_Unit_')}
        return a,len(r.content)//10**6,len(U),dict(collections.Counter(re.search(r'_u([A-Z]+)_',x).group(1) for x in U))
t=time.time()
with ThreadPoolExecutor(4) as ex:
    for r in ex.map(f,[(1,4),(6,3),(6,4),(6,5),(6,6),(6,7),(7,1)]): print(*r,flush=True)
print(time.time()-t)
E
executed/boran-2019/.venv/bin/python $TMPDIR/dev/gin2.py
```

```
eeg (78400, 19) float64 {'conversion': np.float64(1.0), 'offset': np.float64(0.0), 'resolution': np.float64(-1.0), 'unit': 'volts'} unique [-0.] end [-0.]
ieeg (784000, 62) float64 {'conversion': np.float64(1.0), 'offset': np.float64(0.0), 'resolution': np.float64(-1.0), 'unit': 'volts'} unique [0.] end [-0.]
lfp (12544000, 62) [6.41562674 6.62554753 6.4895711  8.9831053 ] [5.01024637 4.21627868 4.51202354 5.7483881 ]
575.211229 ['iEEG_Data_Trial_01', 'iEEG_Data_Trial_02'] ['Scalp_EEG_Data_Trial_48', 'Scalp_EEG_Data_Trial_49']
iEEG_Data_Trial_01 (62, 16000) 0.0 [0.]
iEEG_Data_Trial_02 (62, 16000) 0.0 [0.]
Scalp_EEG_Data_Trial_48 (19, 1600) 0.0 [-0.]
Scalp_EEG_Data_Trial_49 (19, 1600) 0.0 [-0.]
```

```
(1, 4) 350 0 {}
(6, 3) 498 39 {'ECL': 12, 'AR': 3, 'AHL': 20, 'AL': 3, 'PHR': 1}
(6, 4) 446 0 {}
(6, 5) 446 0 {}
(6, 6) 446 0 {}
(6, 7) 446 0 {}
(7, 1) 436 0 {}
50.03054666519165
```

**Agent calls Bash**

```bash
python3 - <<'E'
p='entries/boran-2019/sternberg.py'; s=open(p).read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:70]); s=s.replace(a,b)
rep('''            "hipp_soz": [bool(soz[i]''','''            "flat": (np.ptp(eeg_ep, axis=2) == 0).all(1) | (np.ptp(bip_ep, axis=2) == 0).all(1),
            "hipp_soz": [bool(soz[i]''')
rep('''(`hipp_by_label`); `channel_set` picks a reading. Read''','''(`hipp_by_label`); `channel_set` picks a reading. `flat` marks trials whose EEG or iEEG is
    constant in every channel (nothing recorded). Read''')
rep('''def tip_regions(subject,''','''def _gin_units(sk):
    import io
    s, k = sk
    r = _gin_request("GET", GIN + f"Data_Subject_{s:02d}_Session_{k:02d}.h5", 1800)
    with h5py.File(io.BytesIO(r.content), "r") as f:
        names = {re.sub(r"_Trial_\\d+$", "", n) for n in f[f"data/Data_Subject_{s:02d}_Session_{k:02d}/data_arrays"]
                 if n.startswith("Spike_Times_Unit_")}
    return [{"subject": f"{s:02d}", "session": f"{k:02d}", "unit": n, "bundle": re.search(r"_u([A-Z]+)_\\d+$", n).group(1)}
            for n in sorted(names)]


def gin_units(sessions, workers=4):
    """Sorted units the G-Node deposit holds for the given (subject, session) pairs, one row per
    unit with its microwire bundle (arrays named Spike_Times_Unit_<unit>_u<bundle>_<wire>_Trial_<trial>)."""
    _gin_check()
    with ThreadPoolExecutor(workers) as ex:
        rows = [r for rs in ex.map(_gin_units, sessions) for r in rs]
    return pd.DataFrame(rows, columns=["subject", "session", "unit", "bundle"])


def tip_regions(subject,''')
open(p,'w').write(s)
q=__import__('os').environ['TMPDIR']+'/dev/plvgrid.py'; t=open(q).read()
t=t.replace("j['tr'].append(d['trials'])","j['tr'].append(d['trials'].assign(artifact=d['trials'].artifact|(np.ptp(s['eeg'],axis=2)==0).all(1)))")
open(q,'w').write(t)
E
executed/boran-2019/.venv/bin/python $TMPDIR/dev/plvgrid.py; date -u
```

```
pairs 16.217217683792114 false pos {False: np.float64(0.8557213930348259), True: np.float64(0.8995024875621891)}
avg name correct (4, 30) band 5.00-9.50 S1 el/hem/plv/all [1, 4, 2, 0] WL 5 [7.  7.5] 4.0 15.0 ENC [np.int64(4), np.int64(2)] [np.int64(3), np.int64(1)] PHL-O2@9 PHR-F4@15 AHR-F4@30 AHR-O2@4.5 AHL-T5@4 PHL-Fp1@4 AHR-O2@7 PHL-Cz@15 PHL-O1@5
avg name correct (1, 40) band 7.00-17.00 S1 el/hem/plv/all [0, 4, 2, 0] WL 8 [11.5  13.75] 1.0 33.5 ENC [np.int64(5), np.int64(6)] [np.int64(4), np.int64(2)] PHL-O2@9 PHR-F4@15 AHR-F4@32.5 PHR-O2@2.5 PHR-F4@33 PHL-Fp1@4 AHR-O2@7 PHL-Cz@15 PHR-C4@32.5
avg name all (4, 30) band 5.50-18.00 S1 el/hem/plv/all [0, 6, 3, 0] WL 5 [6.  7.5] 4.0 14.5 ENC [np.int64(4), np.int64(4)] [np.int64(2), np.int64(0)] PHL-F7@15 PHR-F4@15 AHR-F4@30 AHL-O1@4 AHL-T5@4 PHL-Fp1@4 AHR-O2@7 PHL-Cz@14.5 PHR-F4@30
avg name all (1, 40) band 7.00-19.00 S1 el/hem/plv/all [0, 5, 2, 0] WL 8 [10.25 11.  ] 1.5 34.0 ENC [np.int64(6), np.int64(6)] [np.int64(3), np.int64(3)] PHL-F7@15 PHR-F4@15 AHR-F4@32.5 AHL-O1@4 PHR-F4@33 PHL-Fp1@4 AHR-O2@7 PHL-Cz@14.5 PHR-F4@32
avg name+ correct (4, 30) band 5.00-9.50 S1 el/hem/plv/all [1, 4, 2, 0] WL 4 [7.75 9.5 ] 4.0 15.0 ENC [np.int64(4), np.int64(2)] [np.int64(3), np.int64(1)] PHL-O2@9 PHR-F4@15 AHR-F4@30 AHR-O2@4.5 AHL-T5@4 PHL-Fp1@4 AHR-O2@7 PHL-Cz@15 PHL-O1@5
avg name+ correct (1, 40) band 7.00-17.00 S1 el/hem/plv/all [0, 4, 2, 0] WL 8 [11.5  13.75] 1.0 33.5 ENC [np.int64(5), np.int64(6)] [np.int64(3), np.int64(1)] PHL-O2@9 PHR-F4@15 AHR-F4@32.5 PHR-O2@2.5 PHR-F4@33 PHL-Fp1@4 AHR-O2@7 PHL-Cz@15 PHR-C4@32.5
avg name+ all (4, 30) band 5.50-18.00 S1 el/hem/plv/all [0, 6, 3, 0] WL 5 [6.  7.5] 4.0 14.5 ENC [np.int64(4), np.int64(3)] [np.int64(2), np.int64(1)] PHL-F7@15 PHR-F4@15 AHR-F4@30 AHL-O1@4 AHL-T5@4 PHL-Fp1@4 AHR-O2@7 PHL-Cz@14.5 PHR-F4@30
avg name+ all (1, 40) band 7.00-19.00 S1 el/hem/plv/all [0, 5, 2, 0] WL 8 [10.25 11.  ] 1.5 33.5 ENC [np.int64(6), np.int64(5)] [np.int64(3), np.int64(1)] PHL-F7@15 PHR-F4@15 A
[... 18 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/edit2.py <<'E'
p='entries/boran-2019/sternberg.py'; s=open(p).read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:70]); s=s.replace(a,b)
rep('''        c1, c2 = np.flatnonzero(il == bundle + "1"), np.flatnonzero(il == bundle + "2")
''','''        c1 = np.flatnonzero(il == bundle + "1")
        nxt = sorted(int(l[len(bundle):]) for l in il if re.fullmatch(re.escape(bundle) + r"\\d+", l) and l != bundle + "1")
        c2 = np.flatnonzero(il == f"{bundle}{nxt[0]}") if nxt else []     # contact 2; 3 for subject 8 AHL
''')
s+='''

def spike_field_sums(U, idx, tri, n_trials):
    """Sums of unit phase vectors of the spikes of trial n read from the field of trial m
    (n x m x freqs), and the number of spikes counted (n x freqs). U: unit phases (trials x
    samples x freqs, NaN where the window leaves the trial, the same samples in every trial);
    idx, tri: sample and trial of each spike. The diagonal n = m is the data; [n, perm[n]] gives
    the spike trains assigned to permuted trials."""
    Sm = np.zeros((n_trials, n_trials, U.shape[2]), complex)
    Nm = np.zeros((n_trials, U.shape[2]))
    for n in range(n_trials):
        z = U[:, idx[tri == n]]
        ok = np.isfinite(z)
        Sm[n] = np.where(ok, z, 0).sum(1)
        Nm[n] = ok[n].sum(0)
    return Sm, Nm


def ppc_from_sums(Sm, Nm, perms, weighting="trial pairs"):
    """P-hat-2 ("trial pairs") or P-hat-1 ("spike pairs") as in `ppc`, for each assignment of field
    trials to spike trials in `perms` (perms x trials), from `spike_field_sums`."""
    V = Sm[np.arange(len(Nm))[None], perms]                  # perms x trials x freqs
    N = Nm
    with np.errstate(divide="ignore", invalid="ignore"):
        if weighting == "trial pairs":
            V = np.where(N > 0, V / N, 0)
            N = (N > 0).astype(float)
        num = np.abs(V.sum(1)) ** 2 - (np.abs(V) ** 2).sum(1)
        den = N.sum(0) ** 2 - (N ** 2).sum(0)
        return np.where(den > 0, num / den, np.nan)
'''
# dPCA pipeline shared by the notebooks
rep('''# ---- spike-field coherence ---''','''DPCA_T = np.round(np.arange(-6.0, 2.0, 0.02) + 0.01, 4)      # centres of the 20 ms bins
DPCA_PERIODS = {"fixation": (-6, -5), "fixation, kernel inside": (-5.5, -5), "encoding": (-5, -3), "maintenance": (-3, 0),
                "retrieval_a": (0, 1), "retrieval_b": (0, 2)}


def dpca_rates(units, kernel, scale="a"):
    """Smoothed rates of each neuron's correct trials with their set sizes and the mean and SD of its
    z-score. units: dicts with `bins` (trials x 20 ms bins), `correct`, `set_size`. The mean is the
    fixation rate's (Methods, dPCA of firing rates); the SD (a) over trials of the fixation
    rate, (b) of the trial-averaged rate over the whole trial."""
    out = []
    for u in units:
        c = u["correct"]
        r = smooth_rates(u["bins"][c], 0.02, *DPCA_KERNELS[kernel])
        fix = u["bins"][c][:, :50].sum(1) / 1.0
        sd = fix.std(ddof=1) if scale == "a" else r.mean(0).std()
        out.append((r, u["set_size"][c], fix.mean(), sd if sd > 0 else 1.0))
    return out


def dpca_input(rates, rng=None):
    """Neurons x set sizes x times, z-scored; with `rng` the set sizes are shuffled over each neuron's trials."""
    out = []
    for r, s, m, sd in rates:
        q = s if rng is None else rng.permutation(s)
        out.append((np.array([r[q == v].mean(0) for v in (4, 6, 8)]) - m) / sd)
    return np.array(out)


def dpca_lambda(rates, rng, n_rep=10):
    """`cv_lambda` on the rates thinned to every fifth 20 ms bin."""
    return cv_lambda([[r[s == v][:, 2::5] for v in (4, 6, 8)] for r, s, _, _ in rates], [(m, sd) for _, _, m, sd in rates],
                     rng, n_rep=n_rep)


def set_size_distances(Z):
    """Distance (Methods, equation 1) of each pair of set sizes (4-6, 4-8, 6-8) over time; Z set sizes x components x times."""
    return np.array([np.sqrt(((Z[i] - Z[j]) ** 2).sum(0)) for i, j in [(0, 1), (0, 2), (1, 2)]])


def separation(comps):
    """Mean maintenance distance of each pair of set sizes in the first 15 components and in the
    plane of the first two set-size components (fig. S3b: dPC2 and dPC3 are the stimulus-dependent
    ones)."""
    m = (DPCA_T >= -3) & (DPCA_T < 0)
    Z = lambda cs: np.array([[c["z"][s] for c in cs] for s in range(3)])
    plane = [c for c in comps if c["marg"] == "set size"][:2]
    return np.concatenate([set_size_distances(Z(comps[:15]))[:, m].mean(1), set_size_distances(Z(plane))[:, m].mean(1)])


def set_size_angles(c1, c2):
    """The three angles at the centroid between the maintenance means of set sizes 4, 6 and 8 in the plane of two components."""
    m = (DPCA_T >= -3) & (DPCA_T < 0)
    P = np.array([[c1["z"][s][m].mean(), c2["z"][s][m].mean()] for s in range(3)])
    a = np.sort(np.degrees(np.arctan2(*(P - P.mean(0)).T[::-1])))
    return np.sort(np.diff(np.r_[a, a[0] + 360]))


def speed_distance(comps):
    """Speed (Methods, equation 2, step 20 ms, averaged over set sizes) and distance (equation 1,
    averaged over pairs) in the first 15 components, averaged over each period."""
    Z = np.array([[c["z"][s] for c in comps[:15]] for s in range(3)])
    V = (np.sqrt((np.diff(Z, axis=2) ** 2).sum(1)) / Z.shape[1] / 0.02).mean(0)
    Dd = set_size_distances(Z).mean(0)
    out = {}
    for k, (a, b) in DPCA_PERIODS.items():
        m = (DPCA_T >= a) & (DPCA_T < b)
        out["V_" + k], out["D_" + k] = V[m[1:]].mean(), Dd[m].mean()
    return out


def _dpca_job(args):
    kind, seed, n = args
    rng = np.random.default_rng(seed)
    X, rates, lam = _DEC["dpca"]
    if kind == "shuffled":
        return [separation(dpca(dpca_input(rates, rng), 15, lam)[0]) for _ in range(n)]
    return [speed_distance(dpca(X[rng.integers(0, len(X), int(round(0.2 * len(X))))], 15, lam)[0]) for _ in range(n)]


def dpca_repeat(kind, X, rates, lam, n, rng, workers=4):
    """`kind` "shuffled": `separation` of n dPCA runs on label-shuffled trials. "subsampled":
    `speed_distance` of n runs on 20% of the neurons drawn with replacement (Methods)."""
    from concurrent.futures import ProcessPoolExecutor
    import multiprocessing as mp
    _DEC["dpca"] = (X, rates, lam)
    size = 5 if kind == "shuffled" else 50
    jobs = [(kind, int(s), min(size, n - i * size)) for i, s in enumerate(rng.integers(0, 2 ** 31, -(-n // size)))]
    with ProcessPoolExecutor(workers, mp_context=mp.get_context("fork")) as ex:
        res = [r for rs in ex.map(_dpca_job, jobs) for r in rs]
    return np.array(res) if kind == "shuffled" else pd.DataFrame(res)


# ---- spike-field coherence ---''')
open(p,'w').write(s)
E
python3 $TMPDIR/dev/edit2.py
cat > $TMPDIR/dev/common.py <<'E'
import sys,os,pickle,time
for k in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS'): os.environ[k]='1'
sys.path.insert(0,'entries/boran-2019'); import sternberg as S, numpy as np, pandas as pd
DEV=os.environ['TMPDIR']+'/dev/'
A,D=pickle.load(open(DEV+'AD.pkl','rb')); GE=pickle.load(open(DEV+'GE.pkl','rb'))
EDGES=np.round(np.arange(-6,2+1e-9,.02),4); units=[]
for d in D:
    tr=d['trials']; lab=dict(zip(d['electrodes'].label,d['electrodes'].location))
    for u in d['units']:
        al=S.aligned_spikes(u['spikes'],tr.probe.to_numpy()); r=S.tip_regions(d['subject'],u['bundle'],lab,set())
        units.append(dict(sub=d['subject'],sess=d['subject']+d['session'],d=d,u=u,reg=r[0],loc=r[2],aligned=al,bins=S.binned(al,EDGES).astype('i2'),correct=tr.correct.to_numpy(),set_size=tr.set_size.to_numpy(),is_in=tr.is_in.to_numpy(),rt=tr.rt.to_numpy()))
REG=['hippocampus','entorhinal','amygdala']
def wr(u,w): a,b=[int(round((x+6)/.02)) for x in w]; return u['bins'][:,a:b].sum(1)/(w[1]-w[0])
E
cat > $TMPDIR/dev/sfcload.py <<'E'
from common import *
from concurrent.futures import ProcessPoolExecutor
if __name__=='__main__':
    rng=np.random.default_rng(701); sel=[]
    for i,x in enumerate(units):
        if x['reg']=='other' and x['loc']!='FuG': continue
        c=x['correct']; d_=wr(x,S.MAINT)[c]-wr(x,S.FIX)[c]; tr=S.t_paired_rows(rng.choice([-1.,1.],(2000,len(d_)))*d_); t0=S.t_paired_rows(d_[None])[0]
        if S.perm_p(t0,tr)<.05 and t0>0:
            n=[wr(x,w)[c].sum()*(w[1]-w[0]) for w in (S.LAST2,S.MAINT,S.ENC)]
            sel.append((i,x['reg'],x['loc'],*n))
    R=pd.DataFrame(sel,columns='i reg loc last2 maint enc'.split()); print(len(R)); 
    for k in ('last2','maint'): q=R[(R[k]>=100)&(R.enc>=100)]; print(k,len(q),q.reg.value_counts().to_dict(),q['loc'].value_counts().to_dict())
    q=R[(R.last2>=100)&(R.enc>=100)]; w=sorted({(units[i]['d']['asset_id'],units[i]['u']['electrode_row'],units[i]['u']['bundle']) for i in q.i}); print('wires',len(w),flush=True)
    def scalp(a): d=[d for d in D if d['asset_id']==a][0]; return 'Pz' if 'Pz' in list(d['electrodes'].label) else 'O1'
    t=time.time(); W=dict(zip(w,S.load_wires([(a,r,b,scalp(a)) for a,r,b in w],workers=14))); print('loaded',time.time()-t); pickle.dump((list(q.i),W),open(DEV+'W.pkl','wb'))
E
cat > $TMPDIR/dev/dec.py <<'E'
from common import *
if __name__=='__main__':
    def bld(ix,z=None):
        F,L=[],[]
        for i in ix:
            u=units[i]; k=u['correct']&(u['rt']<=2.); y=u['is_in'].astype(int)
            if min(np.bincount(y[k],minlength=2))<10: continue
            F.append((np.array([np.sum((s>=r-.5)&(s<r)) for s,r in zip(u['aligned'],u['rt'])])/.5)[k][:,None]); L.append(y[k])
        return F,L
    P={r:[i for i,u in enumerate(units) if u['reg']==r] for r in REG}; fug=[i for i,u in enumerate(units) if u['loc']=='FuG']; P['ent+FuG']=P['entorhinal']+fug; P['all']=sum((P[r] for r in REG),[]); P['all+FuG']=P['all']+fug
    for z in (True,False):
        for r,ix in P.items():
            t=time.time(); rng=np.random.default_rng(406); F,L=bld(ix); a=S.decode(F,L,10,500,rng,zscore=z); n=S.decode(F,L,10,500,rng,scramble=True,zscore=z); m=np.median(a.mean(1)); p=((n.mean(1)>=m).sum()+1)/501
            print('4f z',z,r,len(F),'median %.1f mean %.1f p %.4f bonf %.3f'%(100*m,100*a.mean(),p,min(1,12*p)),'%.0fs'%(time.time()-t),flush=True)
E
P=executed/boran-2019/.venv/bin/python; $P $TMPDIR/dev/sfcload.py > $TMPDIR/dev/sfcload.out 2>&1 & 
executed/boran-2019/.venv/bin/python $TMPDIR/dev/dec.py; wait; cat $TMPDIR/dev/sfcload.out; date -u
```

```
4f z True hippocampus 640 median 70.0 mean 70.5 p 0.1018 bonf 1.000 26s
4f z True entorhinal 421 median 65.0 mean 65.3 p 0.1737 bonf 1.000 20s
4f z True amygdala 398 median 65.0 mean 64.6 p 0.1816 bonf 1.000 19s
4f z True ent+FuG 449 median 70.0 mean 69.9 p 0.0938 bonf 1.000 22s
4f z True all 1459 median 80.0 mean 78.1 p 0.0259 bonf 0.311 49s
4f z True all+FuG 1487 median 80.0 mean 79.1 p 0.0200 bonf 0.240 53s
4f z False hippocampus 640 median 50.0 mean 50.1 p 0.5928 bonf 1.000 27s
4f z False entorhinal 421 median 65.0 mean 65.3 p 0.1916 bonf 1.000 20s
4f z False amygdala 398 median 60.0 mean 61.6 p 0.2914 bonf 1.000 21s
4f z False ent+FuG 449 median 70.0 mean 70.3 p 0.1477 bonf 1.000 23s
4f z False all 1459 median 60.0 mean 61.2 p 0.3293 bonf 1.000 51s
4f z False all+FuG 1487 median 65.0 mean 63.3 p 0.1996 bonf 1.000 51s
199
last2 122 {'hippocampus': 73, 'entorhinal': 31, 'amygdala': 17, 'other': 1} {'Hipp': 73, 'PhG': 31, 'Amyg': 17, 'FuG': 1}
maint 124 {'hippocampus': 74, 'entorhinal': 31, 'amygdala': 18, 'other': 1} {'Hipp': 74, 'PhG': 31, 'Amyg': 18, 'FuG': 1}
wires 91
concurrent.futures.process._RemoteTraceback: 
"""
Traceback (most recent call last):
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/concurrent/futures/process.py", line 255, in _process_worker
[... 34 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/lfp25.py <<'E'
from common import *
d=[d for d in D if d['path'].startswith('sub-02/sub-02_ses-05')][0]
with S.open_asset(d['asset_id']) as f:
    l=f['acquisition/ecephys.lfp']; print(list(l)); print(l['data'].shape,l['data'].chunks)
    if 'timestamps' in l:
        ts=l['timestamps']; b=ts[::256000] if 0 else np.array([ts[i*256000] for i in range(ts.shape[0]//256000)]); e=np.array([ts[(i+1)*256000-1] for i in range(ts.shape[0]//256000)])
        st=f['intervals/trials/start_time'][:]; print(len(st),len(b),'dur',np.unique((e-b).round(3))); print('missing trials',[i for i,s in enumerate(st) if np.abs(b-s).min()>.01],'max offset',max(np.abs(st-x).min() for x in b))
        ie=f['acquisition/ecephys.ieeg']['timestamps']; print('ieeg n',ie.shape[0]/16000)
    print('units in session',len(d['units']),[ (u['bundle'],u['label']) for u in d['units']][:3], 'obs_intervals',len(d['units'][0]['obs']))
E
executed/boran-2019/.venv/bin/python $TMPDIR/dev/lfp25.py
```

```
['data', 'electrodes', 'timestamps']
(11264000, 64) (22000, 1)
46 44 dur [8.]
missing trials [44, 45] max offset 0.0
ieeg n 46.0
units in session 18 [('AHL', 'AHL4'), ('AHL', 'AHL7'), ('AHR', 'AHR4')] obs_intervals 46
```

**Agent calls Bash**

```bash
python3 - <<'E'
p='entries/boran-2019/sternberg.py'; s=open(p).read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:70]); s=s.replace(a,b)
rep('''        n_tr = len(f["intervals/trials/start_time"][:])
    lfp = decimate(decimate(x.reshape(n_tr, -1), 8, axis=-1, zero_phase=True), 4, axis=-1, zero_phase=True)
    out = {"lfp": lfp.astype(np.float32)}
''','''        starts = f["intervals/trials/start_time"][:]
        n_tr, n_s = len(starts), int(8 * LFP_FS)
        n_lfp = len(x) // n_s                                   # subject 2 session 5 holds fewer LFP trials
        first = np.array([lf["timestamps"][k * n_s] for k in range(n_lfp)])
        if len(x) % n_s or np.abs(first - starts[:n_lfp]).max() > 1e-3:
            raise RuntimeError(f"LFP of {asset_id} is not the first {n_lfp} trials")
    lfp = np.full((n_tr, int(8 * SFC_FS)), np.nan)
    lfp[:n_lfp] = decimate(decimate(x.reshape(n_lfp, -1), 8, axis=-1, zero_phase=True), 4, axis=-1, zero_phase=True)
    out = {"lfp": lfp.astype(np.float32)}
''')
rep('''    """One microwire LFP column, its bundle's deepest bipolar iEEG pair and the scalp EEG of one
    session, as trials x samples, the LFP decimated to 1 kHz with zero-phase filters."""''','''    """One microwire LFP column, its bundle's deepest bipolar iEEG pair and the scalp EEG of one
    session, as trials x samples, the LFP decimated to 1 kHz with zero-phase filters. Trials for
    which the file holds no LFP are NaN."""''')
open(p,'w').write(s)
E
cat > $TMPDIR/dev/probe.py <<'E'
from common import *
from scipy import stats
rng=np.random.default_rng(5)
def rates(u,rd):
    if rd=='a': return wr(u,(0,1))
    e=np.minimum(u['rt'],2.); return np.array([np.sum((s>=0)&(s<x)) for s,x in zip(u['aligned'],e)])/e
def sel(P,E,M,pair):
    for o in (E,M):
        t,p=(stats.ttest_rel if pair else lambda a,b:stats.ttest_ind(a,b,equal_var=False))(P,o)
        if not (p<.05 and t>0): return False
    return True
cen=np.round(np.arange(.1,.9+1e-9,.02),4)
def peaks(u,k):
    X=np.array([[np.sum((s>=c-.1)&(s<c+.1)) for c in cen] for s in [u['aligned'][i] for i in k]])/.2
    Y=np.array([[np.sum((s-r>=c-.1)&(s-r<c+.1))/.2 if c+.1+r<=2 else np.nan for c in cen] for s,r in [(u['aligned'][i],u['rt'][i]) for i in k]])
    return X.mean(0).max(),np.nanmax(np.nanmean(Y,0))
import warnings; warnings.simplefilter('ignore')
for rd in 'ab':
    for pair in (True,False):
        o=[];full=0
        for u in units:
            if u['reg']=='other': continue
            c=np.flatnonzero(u['correct']); P,E,M=rates(u,rd),wr(u,S.ENC),wr(u,S.MAINT)
            for h in (0,1):
                a,b=c[h::2],c[1-h::2]
                if sel(P[a],E[a],M[a],pair): o.append(peaks(u,b))
        o=np.array(o); o=o[np.isfinite(o).all(1)]; t,p=S.perm_t(o[:,0],o[:,1],2000,True,rng); print('window',rd,'paired' if pair else 'unp','held-out n',len(o),o.mean(0).round(2),'t %.2f P %.4f'%(t,p),flush=True)
# FuG region tables
for pair in (True,False):
    m=np.array([(lambda a,b:(lambda t,p:p<.05 and t>0)(*(stats.ttest_rel(a,b) if pair else stats.ttest_ind(a,b,equal_var=False))))(wr(u,S.MAINT)[u['correct']],wr(u,S.FIX)[u['correct']]) for u in units])
    q=np.array([sel(rates(u,'b')[u['correct']],wr(u,S.ENC)[u['correct']],wr(u,S.MAINT)[u['correct']],pair) for u in units])
    q0=np.array([sel(rates(u,'a')[u['correct']],wr(u,S.ENC)[u['correct']],wr(u,S.MAINT)[u['correct']],pair) for u in units])
    F=np.array([u['loc']=='FuG' for u in units]); E=np.array([u['reg']=='entorhinal' for u in units]); print(pair,'maint FuG',m[F].sum(),'ent',m[E].sum(),'probe b FuG',q[F].sum(),'ent',q[E].sum(),'probe a FuG',q0[F].sum(),q0[E].sum())
E
P=executed/boran-2019/.venv/bin/python; $P $TMPDIR/dev/probe.py > $TMPDIR/dev/probe.out 2>&1 & $P $TMPDIR/dev/sfcload.py; wait; cat $TMPDIR/dev/probe.out; date -u; ls -la $TMPDIR/dev/W.pkl
```

```
199
last2 122 {'hippocampus': 73, 'entorhinal': 31, 'amygdala': 17, 'other': 1} {'Hipp': 73, 'PhG': 31, 'Amyg': 17, 'FuG': 1}
maint 124 {'hippocampus': 74, 'entorhinal': 31, 'amygdala': 18, 'other': 1} {'Hipp': 74, 'PhG': 31, 'Amyg': 18, 'FuG': 1}
wires 91
loaded 437.98135781288147
window a paired held-out n 126 [8.38 6.41] t 5.95 P 0.0005
window a unp held-out n 116 [8.68 6.55] t 6.26 P 0.0005
window b paired held-out n 127 [8.35 7.01] t 3.38 P 0.0015
window b unp held-out n 115 [8.28 6.89] t 3.39 P 0.0010
True maint FuG 4 ent 44 probe b FuG 13 ent 46 probe a FuG 15 49
False maint FuG 4 ent 42 probe b FuG 12 ent 45 probe a FuG 13 47
Mon Dec 28 03:29:14 UTC 2026
-rw-r--r-- 1 runner runner 315834936 Dec 28 03:29 /tmp/claude-1001/dev/W.pkl
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/sfc.py <<'E'
from common import *
from concurrent.futures import ProcessPoolExecutor
import multiprocessing as mp
sel,W=pickle.load(open(DEV+'W.pkl','rb')); FR=np.arange(1,41)
def job(a):
    i,seed=a; x=units[i]; w=W[(x['d']['asset_id'],x['u']['electrode_row'],x['u']['bundle'])]; rng=np.random.default_rng(seed); out={}
    for nm,fs in (('lfp',1000.),('ieeg',1000.),('eeg',200.)):
        if nm not in w: continue
        s=w[nm]; c=np.flatnonzero(x['correct']&np.isfinite(s).all(1)&(np.ptp(s,axis=1)>0))
        if len(c)<10: continue
        P=np.array([rng.permutation(len(c)) for _ in range(200)]); I=np.arange(len(c))[None]; sp={}
        for per,(lo,hi) in (('m',S.LAST2),('e',S.ENC)):
            q=[x['aligned'][k] for k in c]; q=[y[(y>=lo)&(y<hi)] for y in q]; sp[per]=(np.minimum(np.concatenate([np.round((y+6)*fs).astype(int) for y in q]),s.shape[1]-1),np.repeat(np.arange(len(c)),[len(y) for y in q]))
        nmin=min(len(v[0]) for v in sp.values())
        if nmin<2: continue
        for cy in (3,5):
            Z=S.spike_phases_setup(s[c].astype(float),fs,FR,cy); Z=Z/np.abs(Z)
            for per,(ix,tr) in sp.items():
                Sm,Nm=S.spike_field_sums(Z,ix,tr,len(c))
                for wt in ('trial pairs','spike pairs'):
                    o=S.ppc_from_sums(Sm,Nm,I,wt)[0]; out[nm,cy,wt,per]=o>np.nanpercentile(S.ppc_from_sums(Sm,Nm,P,wt),95,axis=0)
                out[nm,cy,'n',per]=Nm.sum(0)
                k=np.sort(rng.choice(len(ix),nmin,replace=False)); Sm,Nm=S.spike_field_sums(Z,ix[k],tr[k],len(c)); o=S.ppc_from_sums(Sm,Nm,I)[0]; out[nm,cy,'matched',per]=o>np.nanpercentile(S.ppc_from_sums(Sm,Nm,P),95,axis=0)
    return i,out
if __name__=='__main__':
    t=time.time(); import warnings; warnings.simplefilter('ignore')
    with ProcessPoolExecutor(4,mp_context=mp.get_context('fork')) as ex: R=dict(ex.map(job,[(i,100+i) for i in sel],chunksize=4))
    print('time',time.time()-t)
    for grp,ix in (('all',[i for i in sel if units[i]['reg']!='other']),('hipp',[i for i in sel if units[i]['reg']=='hippocampus'])):
        for nm in ('lfp','ieeg','eeg'):
            for cy in (3,5):
                for wt in ('trial pairs','spike pairs','matched'):
                    q=[R[i] for i in ix if (nm,cy,wt,'m') in R[i]]; M,E=[np.mean([r[nm,cy,wt,p] for r in q],0)*100 for p in 'me']
                    print(grp,nm,cy,wt,len(q),*[f'{a}-{b}Hz: {int((M>E)[a-1:b].sum())}/{b-a+1} m {M[a-1:b].mean():.1f} e {E[a-1:b].mean():.1f} max {M[a-1:b].max():.0f} fails {FR[a-1:b][(M<=E)[a-1:b]].tolist()}' for a,b in ((4,30),(1,40))])
    n=np.array([[R[i]['lfp',cy,'n',p][[0,3,9]] for cy in (3,5) for p in 'me'] for i in sel]); print('median spikes kept at 1,4,10Hz: m3 e3 m5 e5',np.median(n,0).tolist())
E
executed/boran-2019/.venv/bin/python $TMPDIR/dev/sfc.py; date -u
```

```
time 118.94541764259338
all lfp 3 trial pairs 121 4-30Hz: 27/27 m 44.6 e 36.3 max 58 fails [] 1-40Hz: 39/40 m 46.1 e 39.4 max 59 fails [39]
all lfp 3 spike pairs 121 4-30Hz: 27/27 m 55.9 e 43.8 max 73 fails [] 1-40Hz: 39/40 m 56.4 e 46.4 max 73 fails [2]
all lfp 3 matched 121 4-30Hz: 25/27 m 41.5 e 35.8 max 57 fails [5, 13] 1-40Hz: 35/40 m 43.5 e 38.8 max 59 fails [1, 5, 13, 33, 34]
all lfp 5 trial pairs 121 4-30Hz: 25/27 m 36.0 e 30.4 max 53 fails [16, 18] 1-40Hz: 33/40 m 37.1 e 32.9 max 53 fails [1, 16, 18, 37, 38, 39, 40]
all lfp 5 spike pairs 121 4-30Hz: 27/27 m 45.6 e 37.0 max 64 fails [] 1-40Hz: 34/40 m 46.6 e 39.8 max 64 fails [1, 36, 37, 38, 39, 40]
all lfp 5 matched 121 4-30Hz: 23/27 m 33.7 e 30.5 max 49 fails [4, 16, 18, 22] 1-40Hz: 31/40 m 35.0 e 32.5 max 49 fails [1, 4, 16, 18, 22, 31, 38, 39, 40]
all ieeg 3 trial pairs 116 4-30Hz: 26/27 m 18.4 e 14.6 max 27 fails [5] 1-40Hz: 36/40 m 17.0 e 13.8 max 29 fails [1, 5, 33, 35]
all ieeg 3 spike pairs 116 4-30Hz: 23/27 m 23.9 e 17.6 max 36 fails [19, 26, 27, 30] 1-40Hz: 32/40 m 21.7 e 16.7 max 36 fails [19, 26, 27, 30, 31, 32, 33, 34]
all ieeg 3 matched 116 4-30Hz: 25/27 m 18.0 e 14.1 max 26 fails [5, 6] 1-40Hz: 36/40 m 16.9 e 13.6 max 28 fails [1, 5, 6, 35]
all ieeg 5 trial pairs 116 4-30Hz: 21/27 m 15.5 e 12.4 max 23 fails [5, 6, 13, 16, 18, 20] 1-40Hz: 31/40 m 14.1 e 10.8 max 24 fails [5, 6, 13, 16, 18, 20, 36, 37, 40]
all ieeg 5 spike pairs 116 4-30Hz: 25/27 m 20.3 e 15.6 max 27 fails [5, 6] 1-40Hz: 38/40 m 18.2 e 13.6 max 27 fails [5, 6]
all ieeg 5 matched 116 4-30Hz: 21/27 m 14.6 e 12.5 max 21 fails [5, 6, 12, 13, 16, 18] 1-40Hz: 32/40 m 13.8 e 10.9 max 24 fails [1, 5, 6, 12, 13, 16, 18, 40]
all eeg 3 trial pairs 116 4-30Hz: 7/27 m 6.4 e 8.2 max 16 fails [9, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30] 1-40Hz: 10/40 m 5.9 e 7.7 max 16 fails [9, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40]
all eeg 3 spike
[... 24 more lines not kept]
```

## Prompt

This session is being continued from a previous conversation that ran out of context. The summary below covers the earlier portion of the conversation.


Summary:
## 1. Primary Request and Intent

The user (one message, the task prompt) made me the **author of reproduction attempt `boran-2019-01`** (entry `entries/boran-2019`) and asked me to do the **round-1 revision** (author-revise-1) after the independent verifier's report `transcripts/boran-2019/verifier-1-report.md`, following `docs/protocol.md` step 6 and the rules it refers to:

- For each point in the report: fix what it found, or say why not. Add any output it asked for. Where it disagrees with an outcome, either change the outcome and say why, or keep it and record the disagreement. (This is round 1, so outcomes MAY change. The "no outcome may change / `proposed`" rule is for round 2.)
- Re-run with `python tools/entry.py all entries/boran-2019` and make every conclusion match the new numbers.
- Record the round under `verifications` in `attempts/boran-2019-01.yaml`: for each claim, whether the verifier agreed, the outcome it would give, its reason in its own words (quote/close paraphrase, do not add), and what I changed under `response`.
- **Do not commit or push: the workflow commits.**
- Claims file decides what is tested; do not change a claim's statement, expected values or criterion. Take missing method details from the paper (`paper/`), citing the passage. Where the verifier reports the claims file misreads the paper, add a question to `questions/boran-2019.yaml` (do not change the claim). Where an assumption is unreasonable, adopt a better-supported choice, or block as `methods_underspecified`.
- Prose: plain, **no em dashes, never the word "rather"**. YAML plain scalars must not contain ": ".
- Final message: a short report of what changed in outcomes, what was added/corrected, and anything not done and why.
- **Run every command in the foreground and wait** (nothing left in the background at the end). Time subsets before long commands.
- **Time**: run started 02:29 UTC, is killed at **07:29 UTC**; at **06:44 UTC stop analysing and finish** (record, checks). Check `date -u` between steps. Last clock reading: **03:29:14 UTC**.

Standing constraints from system messages: bash sandbox (write only in repo and `$TMPDIR`=/tmp/claude-1001; use `$TMPDIR`, not /tmp directly); no `dangerouslyDisableSandbox` unless evidence of sandbox failure; never put the user's private/project details in requests to outside services; untrusted downloads kept in their own directory; never stage/commit/delete sandbox placeholder files. Use they/them for people. System asked repeatedly: **make slow commands finish sooner** (split independent parts and run them in parallel in one tool call; check scripts about a minute unless longer is needed for reliability), while still running all tests/checks and not overloading the machine (4 CPUs, 15 GB). Before deleting something not created by me, look at it first. If a commit were ever made, attribution would be `Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>` (but no commits are wanted).

## 2. Key Technical Concepts

- Protocol version `pilot-14` (docs/protocol.md); record says `pilot-12`, model claude-opus-5-5 (original author). Outcomes: reproduced / partially_reproduced / not_reproduced / blocked; `assumed: true` with a deviation; readings: criterion-named readings match under any = reproduced; author-found open details run under every reading, adopt best-supported as an assumption; absence claims judged on one test. `methods_unavailable` findings ask the paper's authors. Notebook conclusions begin `**Result: ...**`; cells tagged `claim:<id>`, `sanity`; if any not/partially reproduced, README and notebook summary must carry the sentence "A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method."
- `tools/entry.py`: lock/check/run/all/handover; 60 min limit per notebook (aim well below 40); notebooks committed WITHOUT outputs; executed copies in `executed/boran-2019/` (previous runs: main 1470 s, sfc 671 s, regions_b 822 s). New notebooks must be listed in `entry.yaml`, each needs a `sanity` cell and must name dataset id+version (or via helper), no >200-number literals, no local paths.
- Entry venv for development: `executed/boran-2019/.venv/bin/python` (3.13).
- PLV via FieldTrip per-trial taper-averaged cross-spectra vs per-taper normalisation; PPC P-hat-1/P-hat-2; dPCA (Kobak 2016) with CV lambda; NDT pseudopopulation SVM decoding; cluster permutation tests.
- Table S1 of the paper (subject: hemisphere, SOZ, scalp, peak Hz, PLV band, max PLV, workload band, maint>enc, EEG workload, iEEG workload): 1 left Pz 10.5, 7.5-12.0, .72, 9.0-12.0, incr, incr, incr; 2 left F3 7, 6.0-11.5, .40, 7.0-10.5, incr, no, no; 3 left SOZ F3 12, 10.0-14.0, .43, n.s., incr, no, no; 4 left SOZ F3 14, 11.5-17.5, .85, 12.5-15.5, not sig, no, no; 5 left P3 5.5, 4.5-9.5, .60, 5.5-9.5, incr, no, no; 6 left O1 7.5, 5.0-10.0, .50, 6.0-6.5, incr, no, increase; 7 right O1 7.5, 5.5-9.5, .64, 7.0-8.0, incr, no, no; 8 right O1 11.5, 9.5-17.0, .57, 12.5-16.5, incr, no, no; 9 right O1 8, 6.0-9.5, .69, 8.5-9.5, incr, decrease, no. Medians 6.0-11.5 ("Individual PLV frequency band") and 7.8-10.0 ("PLV Workload dependence frequency band").

## 3. Files and Code Sections

**Read, unchanged so far:** `docs/protocol.md`, `claims/boran-2019.yaml` (36 claims), `questions/boran-2019.yaml` (fields per question: `claim, asked, question, passage, why, answered, answer`; one answered question on neurons-recorded), `attempts/boran-2019-01.yaml` (873 lines; no `verifications` yet; see `boran-2022-01.yaml`/`ashworth-2025-01.yaml` for the format: list item with `date, kind: agent, by, reviewed, results:[{claim, agrees, outcome, reason, response}]`), `entries/boran-2019/{README.md,entry.yaml,requirements*}`, the three notebooks, paper text. Dumps of executed notebooks with cell indices: `$TMPDIR/m2.txt`, `m3.txt`, `s.txt`, `b.txt`; dump script `$TMPDIR/dump.py <nb> <from> <to>`.

**Modified (only file changed in the repo so far): `entries/boran-2019/sternberg.py`** (scripts `$TMPDIR/dev/edit1.py`, `edit2.py` + inline edits):
- `_load_signals`/`load_signals`: channels = macroelectrodes named AH/PH or with contact 1 labelled "Hipp", bipolar contact 1 minus next deposited contact; meta now has `hipp_channels, hipp_second, hipp_by_name, hipp_by_label, flat, hipp_soz, hipp_xyz1, hipp_xyz12`. `CHANNEL_SETS` {"name" (31 ch), "name+" (32), "label" (36)}, `channel_set(meta, reading)`.
- `pair_vectors`, `cross_vectors`, `plv_surrogates`, `plv_difference(va,vb,rng,n_perm=200,extra=0)` (fast PLV tests, `per_taper` flag).
- `smooth_rates(counts,bin_s,sd_s,half_s)` edge-normalised; `DPCA_KERNELS` {"SD 167 ms","SD 200 ms" (MATLAB smoothdata/gausswin convention),"SD 250 ms","FWHM 1000 ms"}; `cv_lambda` (dpca_optimizeLambda, n_comp=25, noise covariance omitted); `dpca(X,n_comp,lam,per_marg)` with fast Cholesky/eigh path for lam>0; `DPCA_T`, `DPCA_PERIODS` (includes "fixation, kernel inside" = -5.5..-5), `dpca_rates(units,kernel,scale)`, `dpca_input(rates,rng)`, `dpca_lambda`, `set_size_distances`, `separation(comps)` (15-dPC distances 4-6,4-8,6-8 then plane of first two set-size components), `set_size_angles(c1,c2)`, `speed_distance`, `dpca_repeat(kind "shuffled"/"subsampled", X, rates, lam, n, rng, workers=4)`.
- `ppc(Z,trial_of,weighting)` replaces `ppc2` (P-hat-2 = "trial pairs", P-hat-1 = "spike pairs"; spikes excluded per frequency); `spike_field_sums(U,idx,tri,n_trials)` and `ppc_from_sums(Sm,Nm,perms,weighting)` for fast permutation (NOT yet tested against `ppc`).
- `_load_wire`: iEEG second contact = next deposited; LFP trials checked against timestamps, missing trials NaN.
- `gin_units(sessions)` counts sorted units in G-Node files. 
- Module docstring still needs updating (hippocampal iEEG, PLV variant, dPCA, PPC, units with FuG, `gin_units`). SFC notebook still calls removed `S.ppc2` and must be changed.

**Dev caches in `$TMPDIR/dev/`:** `AD.pkl` (A,D), `GE.pkl`, `SIG2.pkl` (new load_signals output, but without `flat` key; made before it was added), `U.pkl` (binned counts, set sizes of 1459 units), `T.pkl` (pair PLVs), `W.pkl` (list of selected unit indices into `common.units`, dict of 91 wires keyed (asset_id, electrode_row, bundle) with lfp 1 kHz/ieeg 1 kHz/eeg 200 Hz), `common.py` (builds `units` with keys sub,sess,d,u,reg,loc,aligned,bins,correct,set_size,is_in,rt; `wr(u,window)`), scripts dp.py, dp2.py, dp3.py, plvgrid.py, dec.py, probe.py, sfcload.py, gin.py, gin2.py.

## 4. Errors and fixes

- dPCA CV was slow (97 s for 2 reps): fixed by thinning time points and Cholesky/eigh path.
- PLV grid crashed on NaN: cause is **subject 8 session 5 EEG and iEEG all zeros** (49 trials). PLV code had dropped them by nanmean, but the original **power tests wrongly counted 49 zero-power trials for subject 8** (a bug in main notebook; also SFC iEEG/EEG for that session counted as non-significant). Fix: exclude `flat` trials in every EEG/iEEG mask; SFC must skip/return None for flat signals.
- SFC load crashed on subject 2 session 5: LFP has only 44 of 46 trials (last two, indices 44 and 45, missing). Loader now pads with NaN.
- Original loader silently omitted subject 8 AHL (contact 2 not deposited; contacts 1 and 3 available).
- In probe.py held-out test each neuron can enter twice (once per half): for the notebook, average halves per neuron or report halves separately.

## 5. Problem Solving: checks run and results

- **Helper tests (pass):** pair_vectors/plv_surrogates equal S.plv/S.plv_tapers; `ppc` equals brute force for P-hat-1 and P-hat-2 with unequal counts and NaN; smooth_rates keeps a constant rate flat (<1e-13). Fast dPCA matches the SVD version (EV differences <0.002 points). Checked against public source: FieldTrip `ft_spiketriggeredspectrum_stat` (ppc2 = mean per trial, dof(dof-1)), `ft_connectivityanalysis` (plv normalises the cross-spectrum per replicate), dPCA `dpca_optimizeLambda` (method 'training', simultaneous false, lambdas 1e-7*1.5^[0:25], 10 reps, 25 comps, noise covariance 'pooled' by default).
- **B11 units:** G-Node subject 6 session 3 holds **39 units** (ECL 12, AR 3, AHL 20, PHR 1 = 36 hippocampal; AL 3 amygdala); G-Node sessions 1-3, 1-4, 6-4, 6-5, 6-6, 6-7, 7-1 hold 0. So 1487+39 = 1526, and with the 28 FuG units (subject 2 AHR) as entorhinal the regions are exactly 676/449/401. The dandiset conversion dropped that session's units (data_missing finding; replaces "about one session seems missing"; updates the methods_unavailable question on regions).
- **B7 channels:** tips labelled hippocampus but not named so: 05 AL, 06 AR, 06 ECL, **07 ECL**, 08 AR; 02 AHR is fusiform. Gives 36 channels by label (35 without 08 AHL), not 34. Paper text "We included the electrode contacts that targeted the hippocampus" supports the name reading. Channel set does not change any subject's maximal pair.
- **PLV grid (flat trials removed; taper x channel set x trials x range):** taper-averaged: median bands 5.0-9.5 (correct, 4-30), 7.0-17.0, 5.5-18.0, 7.0-19.0; S1 match all = 0 everywhere (per-taper electrode matches 2-3, hemisphere 5-6, PLV 0); workload counts 4-6 (4-30 Hz) and 8 (1-40 Hz, median bands 11.5-13.75 or 10.25-11.0, range 1-34 Hz); maintenance>encoding in PLV band 2-6; in workload band 0-4. Per-taper: bands 4.5-12.0, 5.5-13.5, 5.5-13.5, 3.5-12.0; workload 6-8; encoding 2-5, but 7 of 9 with all trials 1-40 Hz (6-7; partial by criterion); subject 1 PHL-Pz at 10.5 Hz, subject 7 O1 7.5, subject 3 F3 (4-30 correct). Per-taper PLV magnitudes 0.20-0.44 do not fit table S1 (0.40-0.85), taper-averaged (0.47-0.88) do, which with FieldTrip code supports keeping taper averaging as the assumption. Surrogate pairs with at least one "significant" bin in 4-30 Hz: 86% (avg), 90% (per-taper). Grid runs in about 40 s.
- **dPCA (B2-B4), edge-corrected:** EV first 3/first 15: 31.6/63.0 (SD 167), 34.4/67.9 (SD 200), 37.5/72.8 (SD 250), 49.8/88.9 (FWHM 1000); none meets both 44.7±4.47 and 79±7.9. CV lambda about 0.0025 (no effect on EV). Angles from first two set-size components about 77/137/145 (not 120). Set sizes 6 and 8 not separated from shuffles: 15 dPCs P≈0.52-0.67, set-size plane P=0.76; the first-3-dPC null is degenerate (0). fig4a stays not_reproduced. **fig4b:** fixation speed (0.52, or 0.57 with kernel fully inside; SD 167) is below maintenance (0.77) under every kernel (e.g. SD 200: .45/.53 vs .64), retrieval or encoding highest, so maintenance is no longer lowest and the outcome should change from partially_reproduced to **not_reproduced**. **fig4c:** maintenance distance largest under all kernels in 60 runs (e.g. 7.9 vs 7.57; 7.78 vs 7.41), needs 200 and 2000 runs. A subsampled run takes 0.036 s, a full run 1.6 s single-threaded.
- **fig4f with 500+500 runs:** z-scored: hipp 70 (P .10), ent 65 (.17), amyg 65 (.18), ent+FuG 70 (.094), all 80 (P .026, corrected .31), all+FuG 80 (corr .24); unnormalised: hipp 50, ent 65, amyg 60, ent+FuG 70, all 60 (P .33), all+FuG 65; all n.s. corrected. Stays not_reproduced. Times 20-53 s per population.
- **fig3-probe-onset circularity (B10):** neurons selected on half the trials, peaks measured on the other half (0 to 1 s): window a paired 8.38 vs 6.41 P .0005; a unpaired 8.68 vs 6.55 P .0005; b paired 8.35 vs 7.01 P .0015; b unpaired 8.28 vs 6.89 P .001. So the effect survives held-out selection, including for window (b); supports keeping reproduced.
- **FuG-as-entorhinal variant (t-distribution tests):** maintenance neurons FuG 4 (ent 44 paired/42 unpaired); probe window b FuG 13/12 (ent 46/45), window a FuG 15/13 (49/47), so fig3e's entorhinal count would exceed 41±4.1 under it; variant only.
- **SFC population (B6):** all-area maintenance neurons with ≥100 spikes in last 2 s and encoding: 121 (73 hipp, 31 ent, 17 amyg) + 1 FuG, on 91 wires (paper 94±9.4); with full maintenance window 124. LFP of 91 wires streams in 438 s with 14 workers. With 3 or 5 cycles at ≥4 Hz no window leaves the trial, so per-frequency exclusion removes the B1 bias there. Corrected PPC results not yet computed.

## 6. All user messages

- The single task prompt, whose requirements are given in full in section 1 (author revision of `boran-2019-01` after verifier round 1; do not commit or push; do not change claims; foreground commands; writing rules; time limits 02:29/06:44/07:29 UTC; short final report). It included context reminders (git status; attribution lines). No other user messages. Constraints stated by the user to preserve verbatim: "Do not commit or push: the workflow commits your changes." and "do not change a claim's statement, expected values or criterion."

## 7. Pending Tasks

1. Test `ppc_from_sums` against `ppc`; run corrected SFC on `W.pkl`: P-hat-2 (and P-hat-1 variant), per-frequency exclusion, spikes kept per period, matched-count variant, all-area population (hippocampus-only, FuG and reading (b) as subsets), LFP/iEEG/EEG, 3 and 5 cycles, both ranges, skip flat/NaN trials; parallelise over neurons. Decide outcome.
2. Edit **main notebook** `reproduce_boran_2019.ipynb`: fix stale paths in cell 0 (`claims/000574/...` to `claims/boran-2019.yaml`, `questions/000574.yaml` to `questions/boran-2019.yaml`), claims table and mention of new notebook; add `region_fug` variant (c) to neurons-recorded, fig2b, fig2c, fig3e, fig3 claims, decoding, dPCA/figs3d; G-Node unit count cell; held-out probe selection; restrict SIG to the "name" set and exclude flat trials (affects cells 50+, all power/PLV numbers for subject 8); EEG power test at table S1 electrodes (F3,F3,F3,P3,O1,O1,O1,O1) for subjects 2-9 as the main test (B5); fig4f unnormalised and 500/500 runs (more runs for fig4d/4e main readings if time allows; B12, B13); replace dPCA cells (108, 111, 115) with helper pipeline over kernels, CV lambda and none, both z-scores, angles, separation, 200/2000 runs; figs3d signed loadings have arbitrary sign (print both signs); update summary and conclusions.
3. New notebook (e.g. `reproduce_boran_2019_plv.ipynb`): full PLV reading grid (tapers, channel sets, trials, range, individual band = PLV band or workload band) for fig5-plv, fig6-*, tables1, fig6i, left-right, SOZ; tip labels of every depth electrode; PLV spectrum/workload/encoding tests at table S1 electrode and hemisphere; chance rates for selection, workload and encoding tests (B9).
4. Update `reproduce_boran_2019_regions_b.ipynb` dPCA cells to the corrected pipeline, and `reproduce_boran_2019_sfc.ipynb`.
5. Outcome decisions: neurons-recorded not_reproduced to partially_reproduced (agree with verifier; per-session mean holds); fig4b likely to not_reproduced; fig6-power-unchanged: verifier says partial; criterion says "not reproduced otherwise", so likely keep not_reproduced and record the disagreement after rerun; recheck fig4c, fig5-eeg, sfc, fig6 claims with new numbers. fig3-probe-onset stays reproduced. hfo stays blocked (verifier agrees; note the 2 kHz iEEG is present).
6. Questions to add to `questions/boran-2019.yaml`: individual band definition (Methods "The edges of this individual frequency band (black bar in Fig. 5E) are presented in table S1, and further analysis focused on this individual frequency band" vs Results "we used the frequency bins of significant PLV to define an individual frequency band"), affecting the encoding, power and gradient claims; fig2c 15±1.5% listed but not judged; figs3d first-three-ranks exception not judged.
7. Update `attempts/boran-2019-01.yaml`: notes, measured, deviations, assumptions, findings (missing 39 units of subject 6 session 3; subject 8 session 5 EEG/iEEG all zero in both archives; subject 2 session 5 LFP lacks the last two trials, correcting the "30,609 samples per second" statement; subject 8 AHL contact 2 not deposited), fix truncated behavior-capacity note ("67 (paper..." should start "Reading (c) ... 6.67"), add `verifications`. Also update README table/runtime text (it still says "Not reproduced" for neurons) and `entry.yaml` (new notebook, runtimes), helper docstring.
8. Run `python tools/entry.py check` and then `python tools/entry.py all entries/boran-2019`, compare every conclusion with the executed numbers, strip outputs from committed notebooks, build the handover if appropriate (`tools/entry.py handover`), re-check. Finish by 07:29 UTC.

## 8. Current Work

I had just finished the dev run that loaded the 91 LFP wires into `$TMPDIR/dev/W.pkl` and tested held-out probe selection and the FuG variant (results above). Only `entries/boran-2019/sternberg.py` has been changed in the repo; no notebook, record, README, entry.yaml or questions file has been edited yet, and nothing has been committed. No background process is running.

## 9. Optional Next Step

Verify `ppc_from_sums` against `ppc`, run the corrected SFC analysis on `W.pkl` (parallel over neurons), then write the notebook edits (main, new PLV notebook, SFC, regions_b) and run the entry. This follows the task's words: "For each point in the report: fix what it found, or say why not. Add any output it asked for." and "Re-run the entry with `python tools/entry.py all entries/boran-2019` and make every conclusion match the new numbers."

If you need specific details from before compaction (like exact code snippets, error messages, or content you generated), read the full transcript at: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/314f728d-69a0-4b9a-b596-602e43f95af6.jsonl
Continue the conversation from where it left off without asking the user any further questions. Resume directly — do not acknowledge the summary, do not recap what was happening, do not preface with "I'll continue" or similar. Pick up the last task as if the break never happened.

The messages after this summary are the most recent messages from before compaction, kept verbatim. The summary was written without seeing them, so something it says has not happened yet may already have happened in them.

**Agent calls Bash**

```bash
cd  grep -n -A22 'sfc' claims/boran-2019.yaml | head -80; cat > $TMPDIR/src.py <<'E'
import json,sys
nb=json.load(open(sys.argv[1])); a,b=int(sys.argv[2]),int(sys.argv[3])
for i,c in enumerate(nb['cells'][a:b],a): print(f"=== {i} {c['cell_type']} {c.get('metadata',{}).get('tags','')} {c.get('id')}\n"+''.join(c['source']))
E
python3 $TMPDIR/src.py entries/boran-2019/reproduce_boran_2019_sfc.ipynb 0 99; date -u
```

```
1143:- id: sfc-maintenance-over-encoding
1144-  statement: >-
1145-    Maintenance neurons showed significant spike-field coherence to the local field potential,
1146-    but not to the iEEG or scalp EEG, and for all frequency bins the percentage of neurons with
1147-    spike-field coherence was higher during maintenance than during encoding.
1148-  source: Results, Spike-field coherence, paragraph 1; fig. S6b; Figure 5J
1149-  quote: >-
1150-    We found significant spike-field coherence to the LFP but not to the iEEG or the scalp EEG.
1151-    For all frequency bins, the percentage of neurons with spike-field coherence was higher
1152-    during maintenance than during encoding (fig. S6).
1153-  expected:
1154-    quantity: maintenance neurons with at least 100 spikes in maintenance and in encoding
1155-    value: 94
1156-    tolerance: 9.4
1157-  depends_on:
1158-  - fig2b-maintenance-neurons-hippocampus
1159-  data: with_labels
1160-  criterion: >-
1161-    Maintenance neurons of fig2b-maintenance-neurons-hippocampus with at least 100 spikes in
1162-    both periods (fig. S6b legend gives N = 94). Pairwise phase consistency, the P-hat-2
[... 161 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat transcripts/boran-2019/verifier-1-report.md
```

```
## A. Outcomes

These are my own readings of the notebook outputs. "Provisional" means a problem in part B could change the outcome.

| Claim | Outcome | Reason |
|---|---|---|
| behavior-accuracy-set-size | reproduced | IN 90.3, OUT 93.1, set sizes 98.4/90.5/85.1%. F(2,72) = 37.28 is inside 40.25 ± 4.03, P = 0.0002. There are 37 sessions, not 36. |
| behavior-capacity | reproduced | Reading (c) gives K = 6.67 (6.8 ± 0.68). The other three readings (5.53, 6.01, 4.71) miss. |
| behavior-rt-workload | reproduced | 1676 trials; slope 47.0 ms (i) and 48.7 ms (ii); P = 0.0002. |
| behavior-rt-correct-incorrect | reproduced | 1.361 against 1.894 s, P = 0.0005. The paired reading agrees. |
| electrode-labels-gin | reproduced | 502 of 502 contacts match, with identical labels and 0 mm coordinate difference. |
| neurons-recorded | partially_reproduced | All four exact counts fail (1487 total; 640/421/398). The per-session mean over sessions with units is 51.3 (paper 51). |
| spike-sorting-quality | partially_reproduced | Rate 2.57 Hz and ISI 1.75% are within tolerance. SNR 5.34 is outside 3.28 ± 1.56 in both readings, so the "all three" rule fails. |
| fig2b-maintenance-neurons-hippocampus | reproduced | Hippocampus 20.0% (a) or 20.5% (b), the highest area. Chi-square 45.6 or 47.9; count above null at P = 0.001. |
| fig2c-load-dependent-maintenance-neurons | reproduced | Unpaired selection with t test: 22 neurons, P = 0.001; entorhinal P = 0.32, amygdala P = 0.12. In the other three selection/test combinations amygdala is also significant. |
| fig3e-probe-neurons-entorhinal | reproduced | Window (b), unpaired: entorhinal highest, 44 neurons, chi-square P = 0.0002, above null. Chi-square is 13.8, not 23.2. |
| fig3-probe-onset-not-movement | reproduced (literal, fragile) | Holds only for probe neurons selected with window (a): 7.72 against 6.04 Hz, P = 0.0005. See B10. |
| fig3-probe-neurons-few-task-specific | partially_reproduced | IN/OUT count is 8 in one reading (b/paired
[... 81 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat entries/boran-2019/sternberg.py
```

```
<persisted-output>
Output too large (48.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/314f728d-69a0-4b9a-b596-602e43f95af6/tool-results/bsox4ktlp.txt

Preview (first 2KB):
"""Loading and measures for dandiset 000574 (human MTL units, scalp EEG and iEEG, Sternberg task).

Boran, Fedele, Klaver, Hilfiker, Stieglitz, Grunwald & Sarnthein (2019), Science Advances 5,
eaav3687, doi:10.1126/sciadv.aav3687. Files are streamed from the archive at the pinned
version with remfile and h5py; nothing is written to disk.

Each NWB file holds one session of 50 trials. Only the 8 s of each trial are stored (trial
start = fixation onset, probe onset at +6 s, trial end at +8 s), so all times here are made
relative to probe onset, as in the paper ("Times are relative to probe onset"). Trial periods
are from the paper (Methods, Task): fixation [-6, -5] s, encoding [-5, -3] s, maintenance
[-3, 0] s, probe at 0 s.

Where the parameters come from:

- Regions of units: the units' `electrodes` column points at macroelectrode rows of the
  electrodes table; the microwire bundle is named by that row's label without its contact
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 1160,1180p claims/boran-2019.yaml; sed -n 30,330p entries/boran-2019/sternberg.py
```

```
criterion: >-
    Maintenance neurons of fig2b-maintenance-neurons-hippocampus with at least 100 spikes in
    both periods (fig. S6b legend gives N = 94). Pairwise phase consistency, the P-hat-2
    estimator of Vinck et al. 2012 (FieldTrip ppc2), between each neuron's spikes and the LFP
    of the same microwire; maintenance is the last 2 s (fig. S6a), encoding -5 to -3 s.
    Significance per frequency bin against the 95th percentile of 200 PPCs with the spike
    trials permuted (Methods, Spike-field coherence). Open, the frequency range; readings
    (a) 4 to 30 Hz, (b) 1 to 40 Hz. Open, the spectral estimate around each spike; the
    reading is FieldTrip's spike-triggered spectrum with a window of a fixed number of cycles,
    and the cycle number is a further open detail, run at 3 and 5 cycles. Reproduced when,
    under one reading, the maintenance percentage exceeds the encoding percentage in every
    frequency bin and the percentages for iEEG and scalp EEG are no higher than the 5%
    expected by chance (the paper does not say how "not to the iEEG or the scalp EEG" was
    judged; this is the reading of its per-bin 95th percentile threshold); partially reproduced when the maintenance percentage is higher in most
    bins. The LFP of the microwires is not among the data listed by the data descriptor; if
    the dataset lacks it, the LFP parts are blocked and the iEEG and scalp EEG parts are run.
checks:
- date: 2026-10-23
  kind: agent
  model: "claude-opus-5-5"
[... 302 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 330,900p entries/boran-2019/sternberg.py
```

```
def tstat2(xa, xb):
            va = xa.var(axis=-1, ddof=1)
            vb = xb.var(axis=-1, ddof=1)
            se = np.sqrt(va / xa.shape[-1] + vb / xb.shape[-1])
            with np.errstate(divide="ignore", invalid="ignore"):
                return np.where(se > 0, (xa.mean(axis=-1) - xb.mean(axis=-1)) / se, 0.0)
        t0 = tstat2(a, b)
        perms = np.argsort(rng.random((n_perm, x.size)), axis=1)
        xp = x[perms]
        tn = tstat2(xp[:, :na], xp[:, na:])
    p = (np.sum(np.abs(tn) >= abs(t0)) + 1) / (n_perm + 1)
    return float(t0), float(p)


# ---- spectra and PLV ---------------------------------------------------------------------

def mt_fourier(x, fs, nw=4.0, k=7):
    """Multitaper Fourier coefficients of epochs x (... x samples): tapers x ... x freqs.
    Each epoch is demeaned first (as FieldTrip does by default for mtmfft with demean)."""
    x = np.asarray(x, float)
[... 549 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 $TMPDIR/src.py entries/boran-2019/reproduce_boran_2019.ipynb 0 38 | cut -c1-900
```

```
<persisted-output>
Output too large (35KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/314f728d-69a0-4b9a-b596-602e43f95af6/tool-results/bx4kmu9a1.txt

Preview (first 2KB):
=== 0 markdown  e585bc1d
# Reproducing Boran et al. (2019) from dandiset 000574

Paper: Boran, Fedele, Klaver, Hilfiker, Stieglitz, Grunwald & Sarnthein (2019), "Persistent
hippocampal neural firing and hippocampal-cortical coupling predict verbal working memory
load", Science Advances 5, eaav3687, doi:10.1126/sciadv.aav3687.

Dataset: [DANDI:000574](https://dandiarchive.org/dandiset/000574/0.250815.1108), version
0.250815.1108 (doi:10.48324/dandi.000574/0.250815.1108). The paper cites no version of the
dandiset (it predates it and points to the authors on request), so the most recent published
version is pinned. Version 0.250610.0938 holds the same 37 assets (identical asset ids). The
earlier version 0.231010.1809 held 45 files, with sessions of subjects 2, 5, 7 and 9 deposited
more than once under `obj-` names; it matches the claims file's description no better.

Claims file: `claims/000574/10.1126-sciadv.aav3687.yaml`, written from the version of record
(Europe PMC, PMC6436923) with its supplement, and the data descriptor (Boran et al. 2020,
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 $TMPDIR/src.py entries/boran-2019/reproduce_boran_2019.ipynb 38 78 | cut -c1-1500
```

```
<persisted-output>
Output too large (41.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/314f728d-69a0-4b9a-b596-602e43f95af6/tool-results/bfc3a82or.txt

Preview (first 2KB):
=== 38 markdown  e5b64d1d
### fig3e-probe-neurons-entorhinal

> Neurons firing specifically after the probe letter (probe neurons) occurred in all areas,
> most prominently in entorhinal cortex, where 9% of neurons (41) were probe neurons.

Correct trials. Probe rate higher than encoding (-5 to -3 s) and than maintenance (-3 to 0 s),
each by a permutation t test (2000 permutations) at P < 0.05. Probe windows: (a) 0 to 1 s
after probe onset; (b) probe onset to the button press; (c) -500 to 0 ms before the press.
The files store only 2 s after probe onset, so (b) is cut at 2 s and (c) uses the trials whose
press falls within those 2 s. The null shuffles the three period labels within each trial and
reruns the selection (500 times). In the null repetitions the P of each test is taken from
the t distribution instead of 2000 permutations (to keep the run short); the agreement of the
two on the observed data is printed.
=== 39 code ['claim:fig3e-probe-neurons-entorhinal'] 170cd816
rng = np.random.default_rng(301)
[... 34 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 $TMPDIR/src.py entries/boran-2019/reproduce_boran_2019.ipynb 78 140 | cut -c1-1500
```

**Agent calls Bash**

```bash
cd  python3 $TMPDIR/src.py entries/boran-2019/reproduce_boran_2019_regions_b.ipynb 0 99 | cut -c1-1500
```

```
<persisted-output>
Output too large (35.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/314f728d-69a0-4b9a-b596-602e43f95af6/tool-results/bqzcp4duv.txt

Preview (first 2KB):
=== 78 markdown  91433898
### fig6i-plv-posterior-gradient

> Across subjects, maximal PLV increased from the anterior to the posterior end of the
> hippocampal axis (34 electrode pairs, R2 = 0.118), and PLV to posterior sites (y < -20 mm)
> was higher than to anterior sites.

Per subject, the scalp electrode of the maximal pair with every hippocampal bipolar channel;
the maximal PLV in the individual band (set size 8, last 2 s), against the anterior-posterior
coordinate. The files give coordinates with +x posterior; MNI y is taken as -x (assumption:
the axes are described in the electrodes table, and AH contacts lie at x 11 to 21 mm, PH at 22
to 30 mm, see the data check). Coordinate of a channel: (a) contact 1, (b) midpoint of
contacts 1 and 2. Fit P from 2000 permutations of the PLV values over positions (two-sided on
the slope); posterior against anterior by an unpaired permutation t test.
=== 79 code ['claim:fig6i-plv-posterior-gradient'] 1f576a18
rng = np.random.default_rng(609)
[... 20 more lines not kept]
```

```
=== 0 markdown  7240f4ec
# Unit regions by reading (b): decoding and dPCA claims, Boran et al. (2019), dandiset 000574

Third notebook of the entry. The claims file (`neurons-recorded` criterion, amended 2026-10-30)
takes the region of a unit from the tip contact of its depth electrode, (a) by the anatomical
label updated after visual inspection of MRI, (b) by the Brainnetome label, for every claim
that groups neurons by region. The first notebook runs reading (a) for every claim and reading
(b) for the selection claims; this notebook reruns the decoding and dPCA claims under reading
(b), which would take the first notebook over its time limit. Dataset version 0.250815.1108
(see the first notebook's header for why).

Reading (b) differs from (a) only for units on the four tip contacts whose label the G-Node
deposit (doi:10.12751/g-node.d76994, commit 0b27b34) flags as entered by hand: their
Brainnetome label is in neither deposit, so they are left out (link claim `electrode-labels-gin`
in the first notebook). Each section reruns the main reading of its claim with the same code
as the first notebook, with its own generator; the outcomes are judged in the first notebook
and the attempt record, which say whether reading (b) changes them.

| Claim | Run here |
|---|---|
[... 475 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 $TMPDIR/src.py entries/boran-2019/reproduce_boran_2019.ipynb 0 200 > $TMPDIR/main_src.txt; wc $TMPDIR/main_src.txt; grep -n '^=== ' $TMPDIR/main_src.txt | tr '\n' ';' ; cat entries/boran-2019/entry.yaml; date -u
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/main_src.txt",
 "limit": 620
}
```

```
1909  15715 114985 /tmp/claude-1001/main_src.txt
1:=== 0 markdown  e585bc1d;28:=== 1 markdown  4701d00a;72:=== 2 code ['setup'] 9af1351e;84:=== 3 code ['load'] 6e3445d1;88:=== 4 markdown  e9fa5281;93:=== 5 code ['sanity'] 29e559ec;115:=== 6 code ['sanity'] 27dfedfa;132:=== 7 code ['sanity'] 0ec77601;153:=== 8 code ['sanity'] 422b4c52;179:=== 9 markdown  66ad62d2;196:=== 10 code ['claim:electrode-labels-gin'] bdc6088e;221:=== 11 markdown  039523cc;223:=== 12 markdown  6ae70258;237:=== 13 code ['claim:behavior-accuracy-set-size'] d6ac3b6e;272:=== 14 markdown  c46c3be7;274:=== 15 markdown  f8a09072;278:=== 16 code ['claim:behavior-capacity'] e3ed545c;291:=== 17 markdown  fc587224;293:=== 18 markdown  52cecb3a;298:=== 19 code ['claim:behavior-rt-workload'] 9b075f6d;323:=== 20 markdown  1752aac6;325:=== 21 markdown  66000113;330:=== 22 code ['claim:behavior-rt-correct-incorrect'] 06c95962;341:=== 23 markdown  b8f087a9;343:=== 24 markdown  cfd6730e;360:=== 25 code ['prep'] 18f7c245;403:=== 26 markdown  577dadea;408:=== 27 code ['claim:neurons-recorded'] 65ca3577;427:=== 28 markdown  4a947262;429:=== 29 markdown  27768249;435:=== 30 code ['claim:spike-sorting-quality'] eee8b9ff;455:=== 31 markdown  2097deaa;457:=== 32 markdown  536b9bae;468:=== 33 code ['claim:fig2b-maintenance-neurons-hippocampus'] 33723906;534:=== 34 markdown  02847aa8;536:=== 35 markdown  13df2063;548:=== 36 code ['claim:fig2c-load-dependent-maintenance-neurons'] 7da3aafc;586:=== 37 markdown  9606e27f;588:=== 38 markdown  e5b64d1d;602:=== 39 code ['claim:fig3e-probe-neurons-entorhinal'] 170cd816;671:=== 40 markdown  847906d6;673:=== 41 markdown  cda08aeb;685:=== 42 code ['claim:fig3-probe-onset-not-movement'] f1c288d7;720:=== 43 markdown  19acf6e4;722:=== 44 markdown  4c3fc0a4;732:=== 45 code ['claim:fig3-probe-neurons-few-task-specific'] 87cc3de7;755:=== 46 markdown  b3ab516c;757:=== 47 markdown  4ea7b37e;768:=== 48 code ['load'] 08114cd7;774:=== 49 code ['sanity'] 62cbd8dc;792:=== 50 code ['prep'] 24d
[... 30 more lines not kept]
```

```
1	=== 0 markdown  e585bc1d
2	# Reproducing Boran et al. (2019) from dandiset 000574
3	
4	Paper: Boran, Fedele, Klaver, Hilfiker, Stieglitz, Grunwald & Sarnthein (2019), "Persistent
5	hippocampal neural firing and hippocampal-cortical coupling predict verbal working memory
6	load", Science Advances 5, eaav3687, doi:10.1126/sciadv.aav3687.
7	
8	Dataset: [DANDI:000574](https://dandiarchive.org/dandiset/000574/0.250815.1108), version
9	0.250815.1108 (doi:10.48324/dandi.000574/0.250815.1108). The paper cites no version of the
10	dandiset (it predates it and points to the authors on request), so the most recent published
11	version is pinned. Version 0.250610.0938 holds the same 37 assets (identical asset ids). The
12	earlier version 0.231010.1809 held 45 files, with sessions of subjects 2, 5, 7 and 9 deposited
13	more than once under `obj-` names; it matches the claims file's description no better.
14	
15	Claims file: `claims/000574/10.1126-sciadv.aav3687.yaml`, written from the version of record
16	(Europe PMC, PMC6436923) with its supplement, and the data descriptor (Boran et al. 2020,
17	Sci Data 7, 30). Its `neurons-recorded` criterion was amended on 2026-10-30, after a question
18	to a reader (`questions/000574.yaml`): the region of a unit is that of the tip contact of its
19	depth electrode, (a) by the anatomical label updated after visual inspection of MRI, (b) by the
20	Brainnetome label, for every claim that groups neurons by region. The link claim
[... 600 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/main_src.txt",
 "offset": 620,
 "limit": 640
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/main_src.txt",
 "offset": 1260,
 "limit": 650
}
```

```
620	def ttest_p(a, b, paired):
621	    if paired:
622	        t, p = stats.ttest_rel(a, b, axis=-1)
623	    else:
624	        t, p = stats.ttest_ind(a, b, axis=-1, equal_var=False)
625	    return np.nan_to_num(t), np.nan_to_num(p, nan=1.0)
626	
627	
628	probe_sel = {}
629	agree = []
630	for reading in ["a", "b", "c"]:
631	    for k in ["paired", "unpaired"]:
632	        obs, nul = [], []
633	        for u in units:
634	            pr, ok = probe_rates(u, reading, None)
635	            c = u["correct"] & ok
636	            P_, E_, M_ = pr[c], win_rate(u, S.ENC)[c], win_rate(u, S.MAINT)[c]
637	            n = len(P_)
638	            sel_ = True
639	            for other in (E_, M_):
[... 620 more lines not kept]
```

```
1260	    Fi4, Fe4 = coeffs(sj, m4, I_LAST2)
1261	    FiE, FeE = coeffs(sj, m8, I_ENC)
1262	    a = lambda F, c: F[:, :, c][..., FK]
1263	    dW, tW, sW = plv_diff_test(a(Fi8, hi), a(Fe8, ei), a(Fi4, hi), a(Fe4, ei), rng)
1264	    dM, tM, sM = plv_diff_test(a(Fi8, hi), a(Fe8, ei), a(FiE, hi), a(FeE, ei), rng)
1265	    return sW, sM, S.plv(a(Fi8, hi), a(Fe8, ei))
1266	
1267	
1268	def bins_in(sig, lo, hi):
1269	    return bool((sig & (f40 >= lo) & (f40 <= hi)).any())
1270	
1271	
1272	def sig_ranges(sig):
1273	    out, i = [], 0
1274	    while i < len(sig):
1275	        if sig[i]:
1276	            j = i
1277	            while j < len(sig) and sig[j]:
1278	                j += 1
1279	            out.append((float(f40[i]), float(f40[j - 1])))
[... 630 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python tools/entry.py --help | tail -30; python tools/entry.py run --help | tail -12; ls -la executed/boran-2019 $TMPDIR/dev; python3 - <<'E'
import json,glob
from datetime import datetime as D
p=lambda s:D.fromisoformat(s.replace('Z','+00:00'))
for f in sorted(glob.glob('executed/boran-2019/*.ipynb')):
    nb=json.load(open(f)); print(f)
    for i,c in enumerate(nb['cells']):
        e=c.get('metadata',{}).get('execution') or {}
        if 'iopub.execute_input' in e:
            t=(p(e['shell.execute_reply'])-p(e['iopub.execute_input'])).total_seconds()
            if t>8: print('  ',i,c['metadata'].get('tags'),round(t))
E
grep -n 'notebook\|\.ipynb' attempts/boran-2019-01.yaml | head -60; cat $TMPDIR/dev/common.py $TMPDIR/dev/dec.py
```

```
copy. `run` asked again with nothing changed since reuses those copies and says
so, without executing anything; --fresh executes all the same.

`handover` builds what a verifier is given in its first round
(docs/protocol.md): the executed notebooks with the conclusions removed (every
markdown cell that begins "**Result:" and everything from the "## Summary"
heading on), the helper modules and the claims files, in
executed/<name>/handover/. Run the entry first.

Requires `uv` on PATH, and `pyyaml`, `jsonschema` and `nbformat` to run this
script itself. The entry's own dependencies come only from its lock file.

positional arguments:
  {lock,check,run,all,handover,upgrade-python,hash}
  entry                 the entry directory, e.g.
                        entries/000582-sargolini-2006; `check` takes several

options:
  -h, --help            show this help message and exit
  --output-dir OUTPUT_DIR
[... 190 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat attempts/boran-2019-01.yaml | cut -c1-1200
```

```
<persisted-output>
Output too large (53.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/314f728d-69a0-4b9a-b596-602e43f95af6/tool-results/bkt69yfiu.txt

Preview (first 2KB):
schema_version: 3
id: boran-2019-01
datasets:
- archive: dandi
  id: '000574'
  version: 0.250815.1108
  doi: 10.48324/dandi.000574/0.250815.1108
  relation: primary
paper: doi:10.1126/sciadv.aav3687
date: '2026-10-30'
entry: boran-2019
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 49 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat $TMPDIR/dev/plvgrid.py $TMPDIR/dev/probe.py $TMPDIR/dev/dp3.py; grep -n -A14 'criterion' claims/boran-2019.yaml | grep -n '' | sed -n '/fig5\|fig6/p' | head
```

```
import sys,os,pickle,time
for k in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS'): os.environ[k]='1'
sys.path.insert(0,'entries/boran-2019'); import sternberg as S, numpy as np, pandas as pd
A,D=pickle.load(open(os.environ['TMPDIR']+'/dev/AD.pkl','rb')); SIG=pickle.load(open(os.environ['TMPDIR']+'/dev/SIG2.pkl','rb'))
SUBJ={}
for d in D:
    s=SIG[d['path']]; j=SUBJ.setdefault(d['subject'],dict(eeg=[],ieeg=[],tr=[],m=s)); j['eeg'].append(s['eeg']); j['ieeg'].append(s['ieeg']); j['tr'].append(d['trials'].assign(artifact=d['trials'].artifact|(np.ptp(s['eeg'],axis=2)==0).all(1)))
for j in SUBJ.values():
    e=np.concatenate(j['eeg']); L=j['m']['eeg_labels']; e=e-(e[:,[L.index('A1')]]+e[:,[L.index('A2')]])/2; j['eeg']=e; j['ieeg']=np.concatenate(j['ieeg']); j['tr']=pd.concat(j['tr'],ignore_index=True); j['scalp']=[i for i,l in enumerate(L) if l not in('A1','A2')]
f=np.fft.rfftfreq(400,1/200); FK=f<=40; f=f[FK]; L2=slice(800,1200); EN=slice(200,600)
def mask(j,w,ss):
    t=j['tr']; m=~t.artifact.to_numpy()&t.set_size.isin(ss).to_numpy(); return m&t.correct.to_numpy() if w=='correct' else m
F={}
def co(sid,w,ss,per):
    k=(sid,w,ss,per)
    if k not in F:
        j=SUBJ[sid]; m=mask(j,w,ss); F[k]=tuple(S.mt_fourier(x[m][:,:,per],200.)[0][...,FK] for x in (j['ieeg'],j['eeg']))
    return F[k]
t=time.time(); rng=np.random.default_rng(1); T={}
import collections
[... 106 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import yaml
c=yaml.safe_load(open('claims/boran-2019.yaml'))
for x in c['claims']:
    if x['id'].startswith(('fig4a','fig4b','fig4c','fig4f','figs3d','fig5','fig6','table','soz','fig3')): print('##',x['id'],'\n',x['criterion'],'\n')
E
```

```
## fig3e-probe-neurons-entorhinal 
 Correct trials. A probe neuron has a higher firing rate after the probe than in encoding (-5 to -3 s) and than in maintenance (-3 to 0 s), each by a permutation t test at P < 0.05 (Results, same paragraph). The probe window is not given; readings (a) 0 to 1 s after probe onset, (b) probe onset to the button press of each trial (the probe is shown until the response, Methods, Task), (c) -500 to 0 ms relative to the button press, the window used for retrieval decoding (Fig. 4F legend). Paired and unpaired as in the opening comment. Null and chi-square readings as in fig2b-maintenance-neurons-hippocampus, with entorhinal cortex against the other two areas. Reproduced when, under one reading, entorhinal cortex has the highest percentage, its count is within tolerance, the chi-square has P < 0.05 and the entorhinal count exceeds the null at P < 0.05. 

## fig3-probe-onset-not-movement 
 All probe neurons of fig3e-probe-neurons-entorhinal (76 by the reported degrees of freedom and by 8 neurons being 10.5%). Per neuron, the maximum of the trial-averaged rate in 200 ms bins at 20 ms steps (Fig. 3 legend) after each alignment; the tolerances are the SDs the paper gives; paired permutation t test over neurons (Methods, Statistics). Open, the window of the maximum; readings (a) 0 to 1 s after the alignment event, (b) 1 s before to 1 s after it. Reproduced when, under one reading, the probe-aligned peak is higher with P < 0.05 and both means are within tolerance; partially reproduced when the direction and test hold but a mean is outside tolerance. 

## fig3-probe-neurons-few-task-specific 
 Probe neurons from fig3e-probe-neurons-entorhinal. IN against OUT, and set size 4 against 6 and 8, by a cluster-based nonparametric permutation test at P < 0.05 on the rate in 200 ms bins at 20 ms steps after probe onset (Fig. 3A and 3C legends). The time range tested is not given; readings (a) 0 to 1 s after probe onset, (b) 0 to 2 s. Reproduced when, un
[... 51 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n '^def \|^SFC\|^class' entries/boran-2019/sternberg.py | tail -22; sed -n '/^# ---- spike-field/,$p' entries/boran-2019/sternberg.py; cat $TMPDIR/dev/sfcload.py; ls entries/boran-2019; date -u
```

```
668:def decode(feats, labels, n_splits, n_runs, rng, scramble=False, zscore=True, per_class=None, workers=4):
686:def smooth_rates(counts, bin_s, sd_s, half_s):
706:def _svd(M):
716:def dpca(X, n_comp=15, lam=0.0, per_marg=None):
763:def cv_lambda(trials, z, rng, n_rep=10, n_comp=25, lambdas=None):
800:def cumulative_ev(comps, Xf, total, k):
813:def dpca_rates(units, kernel, scale="a"):
828:def dpca_input(rates, rng=None):
837:def dpca_lambda(rates, rng, n_rep=10):
843:def set_size_distances(Z):
848:def separation(comps):
858:def set_size_angles(c1, c2):
866:def speed_distance(comps):
879:def _dpca_job(args):
888:def dpca_repeat(kind, X, rates, lam, n, rng, workers=4):
904:SFC_FS = 1000.0
907:def _load_wire(args):
944:def load_wires(jobs, workers=20):
950:def spike_phases_setup(x, fs, freqs, cycles):
971:def ppc(Z, trial_of, weighting="trial pairs"):
[... 150 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/dev/edit3.py <<'E'
p='entries/boran-2019/sternberg.py'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:60]); s=s.replace(a,b)
r('''- Hippocampal iEEG: one bipolar signal per hippocampal macroelectrode from its two deepest
  contacts, contact 1 minus contact 2 (Methods,''','''- Hippocampal iEEG: one bipolar signal per hippocampal macroelectrode from its two deepest
  deposited contacts, contact 1 minus contact 2 (3 for subject 8's AHL, whose contact 2 is not
  deposited; Methods,''')
r('''is an assumption from the coordinates (contact 1 is nearest the midline, checked in the
  notebook).
''','''is an assumption from the coordinates (contact 1 is nearest the midline, checked in the
  notebook). Which macroelectrodes are hippocampal has readings, by electrode name and by the
  label of contact 1 (`CHANNEL_SETS`).
''')
r('''standard path). `plv_tapers`, normalizing each taper on its own, is shown as a variant.
''' if 'standard path). `plv_tapers`' in s else '''  path). `plv_tapers`, normalizing each taper on its own, is shown as a variant.
''','''  path). `plv_tapers`, normalizing each taper on its own, is a variant, run for every PLV claim.
- Spike-field coherence: P-hat-2 of Vinck et al. (2012), FieldTrip's ppc2 (`ppc`), P-hat-1 as a
  variant. A spike whose window leaves the stored trial is left out at that frequency alone.
- dPCA: rates smoothed with a kernel renormalized at the edges of the stored trial
  (`smooth_rates`), the kernel's width read four ways (`DPCA_KERNELS`), and the toolbox's
  cross-validated regularization (`cv_lambda`).
- Units of the G-Node files (`gin_units`) are counted for the sessions the dandiset holds none for.
''')
s=s.rstrip('\n')+'''


def _sfc_job(args):
    """Significance per frequency of one neuron's coherence to each signal, see `sfc_significance`."""
    i, seed = args
    units, W, freqs, cycles, n_perm = _DEC["sfc"]
    x, rng, out = units[i], np.random.default_rng(seed), {}
    for name, fs in (("lfp", SFC_FS), ("ieeg", SFC_FS), ("eeg", EEG_FS)):
        sig = W[x["wire"]].get(name)
        if sig is None:
            continue
        c = np.flatnonzero(x["correct"] & np.isfinite(sig).all(1) & (np.ptp(sig, axis=1) > 0))
        if len(c) < 10:                                   # nothing recorded in this session
            continue
        perms = np.array([rng.permutation(len(c)) for _ in range(n_perm)])
        same = np.arange(len(c))[None]
        spikes = {}
        for per, (lo, hi) in (("maintenance", LAST2), ("encoding", ENC)):
            s = [x["aligned"][k] for k in c]
            s = [v[(v >= lo) & (v < hi)] for v in s]
            idx = np.minimum(np.round((np.concatenate(s) + PROBE_OFFSET) * fs).astype(int), sig.shape[1] - 1)
            spikes[per] = idx, np.repeat(np.arange(len(c)), [len(v) for v in s])
        n_min = min(len(v[0]) for v in spikes.values())
        if n_min < 2:
            continue
        for cy in cycles:
            Z = spike_phases_setup(sig[c].astype(float), fs, freqs, cy)
            Z = Z / np.abs(Z)
            for per, (idx, tri) in spikes.items():
                k = np.sort(rng.choice(len(idx), n_min, replace=False))
                for est, weighting, q in (("P-hat-2", "trial pairs", slice(None)), ("P-hat-1", "spike pairs", slice(None)),
                                          ("P-hat-2, matched counts", "trial pairs", k)):
                    if est != "P-hat-1":
                        sums = spike_field_sums(Z, idx[q], tri[q], len(c))
                    if est == "P-hat-2":
                        full = sums
                    use = full if est == "P-hat-1" else sums
                    obs = ppc_from_sums(*use, same, weighting)[0]
                    out[name, cy, est, per] = obs > np.nanpercentile(ppc_from_sums(*use, perms, weighting), 95, axis=0)
                out[name, cy, "spikes", per] = full[1].sum(0)
    return out


def sfc_significance(units, W, rng, freqs, cycles=(3, 5), n_perm=200, workers=4):
    """Per neuron a dict (signal, cycles, estimator, period) -> whether its pairwise phase consistency
    exceeds the 95th percentile of `n_perm` with the spike trains assigned to permuted trials
    (Methods, Spike-field coherence), per frequency; estimator "spikes" holds the number of spikes
    kept. "matched counts" draws the same number of spikes in both periods. units: dicts with
    `aligned`, `correct` and `wire`, the key of its signals in W. Trials without signal are left out."""
    from concurrent.futures import ProcessPoolExecutor
    import multiprocessing as mp
    _DEC["sfc"] = (units, W, np.asarray(freqs), cycles, n_perm)
    seeds = rng.integers(0, 2 ** 31, len(units))
    with ProcessPoolExecutor(workers, mp_context=mp.get_context("fork")) as ex:
        return list(ex.map(_sfc_job, [(i, int(s)) for i, s in enumerate(seeds)], chunksize=4))
'''
open(p,'w').write(s)
E
python3 $TMPDIR/dev/edit3.py && sed -n 28,75p entries/boran-2019/sternberg.py
cat > $TMPDIR/dev/runnb.py <<'E'
# runs a notebook's code cells in one namespace with cached loads; output per cell to <nb>.out
import sys,os,pickle,time,json,io,contextlib,traceback
for k in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS'): os.environ.setdefault(k,'1')
sys.path.insert(0,'entries/boran-2019'); import numpy as np, sternberg as S, matplotlib; matplotlib.use('Agg')
DEV=os.environ['TMPDIR']+'/dev/'; L=lambda f:pickle.load(open(DEV+f,'rb'))
A,D=L('AD.pkl'); S.assets=lambda:A; S.load_all=lambda *a,**k:D; GE=L('GE.pkl'); S.gin_electrodes=lambda *a,**k:GE
def ls(*a,**k):
    X=L('SIG2.pkl')
    for v in X.values(): v['flat']=(np.ptp(v['eeg'],axis=2)==0).all(1)|(np.ptp(v['ieeg'],axis=2)==0).all(1)
    return X
S.load_signals=ls
def lw(jobs,workers=0):
    W=L('W.pkl')[1]; return [W[(a,r,b)] for a,r,b,_ in jobs]
S.load_wires=lw
g0=S.gin_units
def gu(x,workers=4):
    f=DEV+'GU.pkl'
    if not os.path.exists(f): pickle.dump(g0(x,workers),open(f,'wb'))
    return pickle.load(open(f,'rb'))
S.gin_units=gu
nb=json.load(open('entries/boran-2019/'+sys.argv[1])); only=set(sys.argv[2].split(',')) if len(sys.argv)>2 else None
out=open(DEV+sys.argv[1].replace('.ipynb','.out'),'w'); ns={'__name__':'__main__'}; T0=time.time()
import __main__
for i,c in enumerate(nb['cells']):
    if c['cell_type']!='code': continue
    tags=c['metadata'].get('tags',[])
    if only and not ({'setup','load','prep'}&set(tags) or any(o in t for t in tags for o in only)): continue
    b=io.StringIO(); t=time.time()
    try:
        with contextlib.redirect_stdout(b): exec(compile(''.join(c['source']),f'cell{i}','exec'),__main__.__dict__)
        e=''
    except Exception: e=traceback.format_exc()
    out.write(f'=== {i} {tags} {time.time()-t:.0f}s\n{b.getvalue()}{e}\n'); out.flush()
    if e: print(i,e[-1500:]); break
print(sys.argv[1],'done',round(time.time()-T0),'s')
E
```

```
data descriptor).
- IN/OUT: `response_type` holds 51 (IN) and 52 (OUT) on correct trials and 1 (IN) and 2 (OUT)
  on incorrect ones. The meaning is read from the data: with `solution`, every correct trial
  has 51 when the probe was in the set, and every incorrect trial has 1 when it was not
  (checked in the notebook). The codes are not described in the files.
- Spike times are sorted on loading; some units store them unsorted (counted in the notebook).
- Hippocampal iEEG: one bipolar signal per hippocampal macroelectrode from its two deepest
  deposited contacts, contact 1 minus contact 2 (3 for subject 8's AHL, whose contact 2 is not
  deposited; Methods, Recording setup, "Only one bipolar signal from a
  pair involving the deepest contacts of each macroelectrode"). That contact 1 is the deepest
  is an assumption from the coordinates (contact 1 is nearest the midline, checked in the
  notebook). Which macroelectrodes are hippocampal has readings, by electrode name and by the
  label of contact 1 (`CHANNEL_SETS`).
- Multitaper spectra: +/- 2 Hz smoothing with seven tapers on 2-s epochs (Methods, Frequency
  spectra). FieldTrip's mtmfft takes tapers = 2 * T * W - 1 = 7 for T = 2 s and W = 2 Hz, so
  DPSS with NW = 4 and K = 7; the frequency resolution is 0.5 Hz.
- PLV: Methods equation 3. How the tapers enter is not stated. `plv` follows FieldTrip (cited
  by the Methods for the spectra and the PLV): the cross-spectrum of each trial is averaged
  over tapers, then normalized and averaged over trials (assumption, the toolbox's standard
  path). `plv_tapers`, normalizing each taper on its own, is a variant, run for every PLV claim.
[... 28 more lines not kept]
```

**Agent calls Bash**

```bash
cd  mkdir -p $TMPDIR/dev/orig; for n in "" _sfc _regions_b; do git show HEAD:entries/boran-2019/reproduce_boran_2019$n.ipynb > $TMPDIR/dev/orig/m$n.ipynb; done
cat > $TMPDIR/dev/build.py <<'E'
import json,copy,os,hashlib,re,sys
DEV=os.environ['TMPDIR']+'/dev/'; OUT='entries/boran-2019/'
sys.path.insert(0,DEV)
L=lambda n:json.load(open(DEV+'orig/'+n)); M,F,B=L('m.ipynb'),L('m_sfc.ipynb'),L('m_regions_b.ipynb')
src=lambda c:''.join(c['source'])
def cell(base,i,subs=(),new=None):
    c=copy.deepcopy(base['cells'][i]); s=src(c) if new is None else new
    for a,b in subs:
        assert s.count(a)>=1,(i,a[:70]); s=s.replace(a,b)
    c['source']=s.splitlines(True)
    if c['cell_type']=='code': c['outputs']=[]; c['execution_count']=None
    return c
def new(kind,s,tags=(),seed=''):
    s=s.strip('\n'); c={'cell_type':kind,'id':hashlib.md5((seed+s[:200]).encode()).hexdigest()[:8],'metadata':{'tags':list(tags)} if tags else {},'source':s.splitlines(True)}
    if kind=='code': c['outputs']=[]; c['execution_count']=None
    return c
md=lambda s:new('markdown',s); code=lambda s,*t:new('code',s,t)
from concl import C      # conclusions, by claim id (and notebook)
def res(k): return md('**Result: '+C[k]) if k in C else md('**Result: TODO.** '+k)
def save(name,cells):
    nb=copy.deepcopy(M); nb['cells']=cells; ids=set()
    for c in cells:
        while c['id'] in ids: c['id']=hashlib.md5((c['id']+'x').encode()).hexdigest()[:8]
        ids.add(c['id'])
    json.dump(nb,open(OUT+name,'w'),indent=1,ensure_ascii=False); open(OUT+name,'a').write('\n')
FUGMAP=('        reg_a, reg_b, _ = S.tip_regions(d["subject"], u["bundle"], lab, MANUAL_TIPS)\n','        reg_a, reg_b, loc1 = S.tip_regions(d["subject"], u["bundle"], lab, MANUAL_TIPS)\n')
FUG=[FUGMAP,('"region_atlas": reg_a, "region_atlas_b": reg_b,','"region_atlas": reg_a, "region_atlas_b": reg_b,\n                      "region_fug": "entorhinal" if loc1 == "FuG" else reg_a,'),
     ('"region_atlas", "region_atlas_b")}','"region_atlas", "region_atlas_b", "region_fug")}'),
     ('UN.region_atlas_b.value_counts().to_dict())','UN.region_atlas_b.value_counts().to_dict(),\n      "; variant, fusiform tip read as entorhinal", UN.region_fug.value_counts().to_dict())')]
RG=('["region_atlas", "region_atlas_b", "region_bundle"]','["region_atlas", "region_atlas_b", "region_fug", "region_bundle"]')
from texts import *

# ---------------------------------------------------------------- main
m=[cell(M,0,new=MAIN_HEAD),cell(M,1,new=MAIN_CLAIMS)]
m+=[cell(M,i) for i in range(2,13)]
m+=[cell(M,i) for i in range(13,24)]
m+=[cell(M,24,[('cortex, A amygdala) is a variant.','cortex, A amygdala) is a variant, and so is counting the 28 fusiform units as entorhinal\n(`region_fug`; one bundle, AHR of subject 2, whose tip lies next to the parahippocampal gyrus).')]),
    cell(M,25,FUG),cell(M,26),
    cell(M,27,[('print("variant, electrode name:"','cnt_f = UN.region_fug.value_counts()\nprint("variant, fusiform tip read as entorhinal:", cnt_f.to_dict())\nprint("variant, electrode name:"'),
               ('("electrode name", cnt_n)]','("fusiform as entorhinal", cnt_f), ("electrode name", cnt_n)]')]),
    md(GIN_MD),code(GIN_CODE,'claim:neurons-recorded'),res('neurons-recorded'),
    cell(M,29),cell(M,30),cell(M,31),
    cell(M,32),cell(M,33,[RG]),res('fig2b'),cell(M,35),cell(M,36,[RG]),res('fig2c'),cell(M,38),cell(M,39,[RG]),res('fig3e'),
    cell(M,41),cell(M,42),md(HELD_MD),code(HELD_CODE,'claim:fig3-probe-onset-not-movement'),res('fig3-probe-onset'),cell(M,44),cell(M,45),cell(M,46),
    cell(M,47,[('(AH and PH; contact 1 minus contact 2,','(named AH or PH; contact 1 minus contact 2; other readings in\n`reproduce_boran_2019_plv.ipynb`;'),
               ('left out (Methods, EEG preprocessing).','left out (Methods, EEG preprocessing), and so are the trials for which the files hold only zeros.')]),
    cell(M,48),
    cell(M,49,[('"hipp": ",".join(s["hipp_channels"])}','"flat_trials": int(s["flat"].sum()),\n                     "hipp": ",".join(s["hipp_channels"][i] for i in S.channel_set(s, "name"))}')]),
    cell(M,50,[('"hipp": s["hipp_channels"], "soz": s["hipp_soz"],','"hipp": [s["hipp_channels"][i] for i in S.channel_set(s, "name")],\n                                        "soz": [s["hipp_soz"][i] for i in S.channel_set(s, "name")],'),
               ('"xyz1": s["hipp_xyz1"], "xyz12": s["hipp_xyz12"]})','"xyz1": [s["hipp_xyz1"][i] for i in S.channel_set(s, "name")],\n                                        "xyz12": [s["hipp_xyz12"][i] for i in S.channel_set(s, "name")]})'),
               ('and sj["hipp"] == s["hipp_channels"]','and sj["hipp"] == [s["hipp_channels"][i] for i in S.channel_set(s, "name")]'),
               ('sj["ieeg"].append(s["ieeg"])','sj["ieeg"].append(s["ieeg"][:, S.channel_set(s, "name")])'),
               ('tr.assign(session=d["session"])','tr.assign(session=d["session"], flat=s["flat"])'),
               ('m = ~t.artifact.to_numpy() &','m = ~t.artifact.to_numpy() & ~t.flat.to_numpy() &'),
               ('def select_pair(sj, which, frange, rng, n_perm=200, fn=S.plv):','def select_pair(sj, which, frange, rng, n_perm=200):'),
               ('p = fn(Fi[:, :, hi], Fe[:, :, ei])','p = S.plv(Fi[:, :, hi], Fe[:, :, ei])'),
               ('''null = fn(Fi[:, :, hi][:, :, None, :], Fe[:, perms, ei].transpose(0, 2, 1, 3)) if fn is S.plv else \\
                np.array([fn(Fi[:, :, hi], Fe[:, pp, ei]) for pp in perms])''','null = S.plv(Fi[:, :, hi][:, :, None, :], Fe[:, perms, ei].transpose(0, 2, 1, 3))')]),
    cell(M,51,[('200 trial permutations per pair.','200 trial permutations per pair. The PLV with each taper\nnormalized on its own and the other channel readings are in `reproduce_boran_2019_plv.ipynb`,\nfor this and the following PLV claims.')])]
c52=src(M['cells'][52]).split('# Variant: PLV with each taper')[0].rstrip('\n')
m+=[cell(M,52,new=c52),res('fig6-plv'),cell(M,54),cell(M,55),res('tables1'),cell(M,57),cell(M,58),res('workload'),cell(M,60),cell(M,61),res('encoding'),
    cell(M,63),cell(M,64),res('power'),cell(M,66,new=EEG_MD),cell(M,67,EEG_SUBS),res('eeg'),
    cell(M,69),cell(M,70),res('hipp-power'),cell(M,72),cell(M,73),res('neurons-workload'),cell(M,75),cell(M,76),res('plv-pz'),
    cell(M,78),cell(M,79),res('gradient'),cell(M,81),cell(M,82),res('leftright'),cell(M,84),cell(M,85),res('soz'),
    md(OTHER_MD),cell(M,120,new=MAIN_SUMMARY)]
save('reproduce_boran_2019.ipynb',m)

# ---------------------------------------------------------------- decoding
P=[cell(B,1),cell(B,2),cell(B,3),cell(B,4,FUG+[('print(len(units), "units','UN["region_name"] = UN.region_bundle\nprint(len(units), "units')])]
sel=[cell(B,6,new=SEL_MD),cell(B,7,[('under (b), by region:','by region, reading (a):'),('region_atlas_b")[["maint','region_atlas")[["maint')])]
d=[md(DEC_HEAD)]+P+sel+[cell(M,87,new=DEC_MD),cell(M,88),
   cell(M,89),code(DEC_4E,'claim:fig4e-maintenance-decodes-workload'),res('fig4e'),
   cell(M,92),code(DEC_4D,'claim:fig4d-encoding-decodes-correct'),res('fig4d'),
   cell(M,95,[('without the hippocampal units','under readings (a) and (b) of the regions,\nwithout the hippocampal units')]),code(DEC_LOSO,'claim:fig4e-workload-decoding-leave-one-subject-out'),res('loso'),
   cell(M,98),code(DEC_CARRY,'claim:fig4e-maintenance-neurons-carry-workload'),res('carry'),
   cell(M,101),code(DEC_68,'claim:fig4e-no-decoding-6-vs-8'),res('6v8'),
   cell(M,104,[('10 splits.','10 splits. Every population is run\nwith and without the z-score, 500 runs and 500 null runs each.')]),code(DEC_4F,'claim:fig4f-retrieval-decodes-response'),res('fig4f'),md(DEC_SUMMARY)]
save('reproduce_boran_2019_decoding.ipynb',d)

# ---------------------------------------------------------------- dPCA
q=[md(DP_HEAD)]+[copy.deepcopy(c) for c in P]+[md(DP_KERN_MD),code(DP_CHECK,'sanity'),code(DP_FIT,'prep'),md(DP_A_MD),code(DP_A,'claim:fig4a-dpca-workload-separation'),code(DP_A2,'claim:fig4a-dpca-workload-separation'),res('fig4a'),
   cell(M,110,new=DP_BC_MD),code(DP_BC,'claim:fig4b-speed-lowest-maintenance','claim:fig4c-distance-largest-maintenance'),res('fig4c'),res('fig4b'),
   cell(M,114,new=DP_S3_MD),code(DP_S3,'claim:figs3d-hippocampus-loadings'),res('figs3d'),md(DP_SUMMARY)]
save('reproduce_boran_2019_dpca.ipynb',q)

# ---------------------------------------------------------------- PLV grid
g=[md(PLV_HEAD),code(PLV_SETUP,'setup'),code('A = S.assets()\nD = S.load_all(A, workers=16)\nSIG = S.load_signals(A, workers=20)\nprint(len(A), "assets read at version", S.DANDISET_VERSION)','load'),
   md(PLV_TIPS_MD),code(PLV_TIPS,'sanity'),code(PLV_PREP,'prep'),code(PLV_PAIRS,'prep'),md(PLV_CHANCE_MD),code(PLV_CHANCE,'sanity'),
   md(PLV_GRID_MD),code(PLV_GRID,'prep'),
   md(PLV_SEL_MD),code(PLV_SEL,'claim:fig6-plv-all-subjects','claim:tables1-plv-per-subject'),res('g-sel'),
   md(PLV_TEST_MD),code(PLV_TEST,'claim:fig6-plv-workload-eight-of-nine','claim:fig6-plv-maintenance-over-encoding','claim:fig6-power-unchanged-individual-band'),res('g-test'),
   md(PLV_POS_MD),code(PLV_POS,'claim:fig6i-plv-posterior-gradient','claim:fig6i-no-left-right-difference','claim:soz-plv-no-difference'),res('g-pos'),
   md(PLV_S1_MD),code(PLV_S1,'claim:tables1-plv-per-subject','claim:fig6-plv-workload-eight-of-nine','claim:fig6-plv-maintenance-over-encoding'),res('g-s1'),
   md(PLV_PZ_MD),code(PLV_PZ,'claim:fig5-subject1-plv-hippocampus-pz'),res('g-pz'),md(PLV_SUMMARY)]
save('reproduce_boran_2019_plv.ipynb',g)

# ---------------------------------------------------------------- SFC
s=[cell(F,0,new=SFC_HEAD),cell(F,1),cell(F,2),
   cell(F,3,[('        reg_a, reg_b, _ =','        reg_a, reg_b, loc1 ='),('"atlas": reg_a, "atlas_b": reg_b})','"atlas": reg_a, "atlas_b": reg_b, "loc1": loc1,\n                      "wire": (d["asset_id"], u["electrode_row"], u["bundle"])})'),
             ('d["shapes"]["lfp"][0] / (8 * len(d["trials"])))','round(d["shapes"]["lfp"][0] / (8 * len(d["trials"])), 1))')]),
   cell(F,4,new=SFC_SEL_MD),cell(F,5,new=SFC_SEL),cell(F,6,new=SFC_LOAD_MD),cell(F,7),md(SFC_CHECK_MD),code(SFC_CHECK,'sanity'),
   cell(F,8,new=SFC_MD),cell(F,9,new=SFC_RUN),res('sfc'),cell(F,11,new=SFC_SUMMARY)]
save('reproduce_boran_2019_sfc.ipynb',s)
if os.path.exists(OUT+'reproduce_boran_2019_regions_b.ipynb'): os.remove(OUT+'reproduce_boran_2019_regions_b.ipynb')
E
echo 'C={}' > $TMPDIR/dev/concl.py
```

```
(Bash completed with no output)
```

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/dev/texts.py <<'E'
import json,os
_M=json.load(open(os.environ['TMPDIR']+'/dev/orig/m.ipynb')); _s=lambda i:''.join(_M['cells'][i]['source'])
from summ import MAIN_SUMMARY,DEC_SUMMARY,DP_SUMMARY,PLV_SUMMARY,SFC_SUMMARY
MAIN_HEAD=_s(0).replace('claims/000574/10.1126-sciadv.aav3687.yaml','claims/boran-2019.yaml').replace('questions/000574.yaml','questions/boran-2019.yaml').replace(
 '''Every number below is computed from the streamed NWB files and, for the manual-entry flags of
the link claim, the G-Node files read into memory.''','''The entry has five notebooks: this one, and `reproduce_boran_2019_decoding.ipynb`,
`reproduce_boran_2019_dpca.ipynb`, `reproduce_boran_2019_plv.ipynb` (the open details of the phase
locking claims) and `reproduce_boran_2019_sfc.ipynb`.

Every number below is computed from the streamed NWB files and, for the manual-entry flags of
the link claim and the count of units the dandiset lacks, the G-Node files read into memory.''')
_c=_s(1)
for k in ('fig4d-encoding-decodes-correct','fig4e-maintenance-decodes-workload','fig4e-workload-decoding-leave-one-subject-out','fig4e-maintenance-neurons-carry-workload','fig4e-no-decoding-6-vs-8','fig4f-retrieval-decodes-response'): _c=_c.replace(f'| {k} | yes |',f'| {k} | yes, in reproduce_boran_2019_decoding.ipynb |')
for k in ('fig4a-dpca-workload-separation','fig4b-speed-lowest-maintenance','fig4c-distance-largest-maintenance','figs3d-hippocampus-loadings'): _c=_c.replace(f'| {k} | yes |',f'| {k} | yes, in reproduce_boran_2019_dpca.ipynb |')
for k in ('fig5-subject1-plv-hippocampus-pz','fig6-plv-all-subjects','tables1-plv-per-subject','fig6-plv-workload-eight-of-nine','fig6-plv-maintenance-over-encoding','fig6-power-unchanged-individual-band','fig6i-plv-posterior-gradient','fig6i-no-left-right-difference','soz-plv-no-difference'): _c=_c.replace(f'| {k} | yes |',f'| {k} | yes; more readings in reproduce_boran_2019_plv.ipynb |')
MAIN_CLAIMS=_c.split('\nReading (b) of the unit regions')[0].rstrip('\n')
GIN_MD='''Eight sessions of the dandiset hold no units. The G-Node deposit (doi:10.12751/g-node.d76994) keeps
one array per unit and trial, so the cell below counts the sorted units its files hold for those
sessions, with the region of each unit's tip contact by reading (a).'''
GIN_CODE='''NO_UNITS = [tuple(int(v) for v in s.split("-")) for s in per_sess[per_sess == 0].index]
GU = S.gin_units(NO_UNITS)
print("G-Node units in the sessions without units in the dandiset:",
      {f"{s:02d}-{k:02d}": int(((GU.subject == f"{s:02d}") & (GU.session == f"{k:02d}")).sum()) for s, k in NO_UNITS})
tip = {(r.subject, r.label): r.location for r in ds.itertuples()}
GU["region"] = [S.ATLAS_REGION.get(tip[(r.subject, r.bundle + "1")].split(",")[0], "other") for r in GU.itertuples()]
print("their bundles and regions:", GU.groupby(["subject", "session", "bundle", "region"]).size().to_dict())
add = GU.region.value_counts()
for name, cnt in [("(a)", cnt_a), ("(b)", cnt_b), ("fusiform as entorhinal", cnt_f), ("electrode name", cnt_n)]:
    print(f"dandiset plus these units, {name}: total {len(UN) + len(GU)} (paper 1526);",
          {r: f"{int(cnt.get(r, 0) + add.get(r, 0))} (paper {p})" for r, p in [("hippocampus", 676), ("entorhinal", 449), ("amygdala", 401)]}
          if name != "electrode name" else "regions of the added units are by label, so not compared")
n_with = (per_sess > 0).sum() + GU.groupby(["subject", "session"]).ngroups
print(f"units per session over the {n_with} sessions that then have units: {(len(UN) + len(GU)) / n_with:.1f} (paper 51)")'''
HELD_MD='''The neurons above were selected for high firing after the probe, on the same trials that give the
peaks, which favors the probe-aligned peak. As a check, the neurons are selected on every second
correct trial (t tests at P < 0.05, P from the t distribution) and the peaks measured on the
other trials, for both halves; a neuron selected in both enters once, with the mean of its peaks.'''
HELD_CODE='''rng = np.random.default_rng(304)
for reading in ("a", "b"):
    for k in ("paired", "unpaired"):
        got = {}
        for i in np.where(UN.region_atlas.isin(REG))[0]:
            u = units[i]
            c = np.where(u["correct"])[0]
            pr = probe_rates(u, reading, None)[0]
            others = [win_rate(u, S.ENC), win_rate(u, S.MAINT)]
            for h in (0, 1):
                a, b = c[h::2], c[1 - h::2]
                tests = [ttest_p(pr[a], o[a], k == "paired") for o in others]
                if all(t > 0 and p < 0.05 for t, p in tests):
                    mask = np.zeros(len(u["correct"]), bool)
                    mask[b] = True
                    got[(i, h)] = peak_rates({**u, "correct": mask}, 0.1, 0.9)[:2]
        H = pd.DataFrame([(i, h, *v) for (i, h), v in got.items()], columns=["i", "half", "probe", "button"]).dropna()
        for name, x in [("both halves", H.groupby("i")[["probe", "button"]].mean()), ("half 1", H[H.half == 0]), ("half 2", H[H.half == 1])]:
            t, p = S.perm_t(x.probe, x.button, n_perm=2000, paired=True, rng=rng)
            print(f"probe window ({reading}), {k}, selected on one half and measured on the other, {name}: {len(x)} neurons, "
                  f"probe-aligned {x.probe.mean():.2f} Hz, button-aligned {x.button.mean():.2f} Hz, t = {t:.2f}, P = {p:.4f}")'''
EEG_MD=_s(66)+'''

For the other subjects the criterion names the scalp electrode of each subject's maximal PLV in
table S1 (F3, F3, F3, P3, O1, O1, O1, O1 for subjects 2 to 9), which is the main test here. The
electrode of the maximal PLV found by this attempt, Pz and Fz are variants.'''
EEG_SUBS=[('''        b = PAIRS[(which, fr, sid)]
        cl, _, _ = power_clusters(sj, which, "eeg", b["ei"], fr, rng)
        cln, _, _ = power_clusters(sj, which, "eeg", b["ei"], fr, rng, sign=-1)
        r = {"subject": sid, "electrode": b["scalp"], "increase": [c for c in cl if c[3] < 0.05],
             "decrease": [c for c in cln if c[3] < 0.05]}
        for el in ("Pz", "Fz"):
            if el in sj["eeg_labels"]:
                c2, _, _ = power_clusters(sj, which, "eeg", sj["eeg_labels"].index(el), fr, rng)
                r[f"{el}_increase"] = [c for c in c2 if c[3] < 0.05]
''','''        r = {"subject": sid}
        own = PAIRS[(which, fr, sid)]["scalp"]
        for name, el in [("tableS1", TS1.scalp[TS1.subject == sid].iloc[0]), ("own", own), ("Pz", "Pz"), ("Fz", "Fz")]:
            if name in ("tableS1", "own"):
                r[name] = el
            if el not in sj["eeg_labels"]:
                continue
            ei = sj["eeg_labels"].index(el)
            r[f"{name}_increase"] = [c for c in power_clusters(sj, which, "eeg", ei, fr, rng)[0] if c[3] < 0.05]
            if name == "tableS1":
                r["tableS1_decrease"] = [c for c in power_clusters(sj, which, "eeg", ei, fr, rng, sign=-1)[0] if c[3] < 0.05]
'''),('''subjects 2 to 9 with a significant increase at the maximal-PLV electrode: "
          f"{int((R.increase.map(len) > 0).sum())}")''','''subjects 2 to 9 with a significant increase at the table S1 electrode "
          f"{int((R.tableS1_increase.map(len) > 0).sum())}, at the maximal-PLV electrode of this attempt {int((R.own_increase.map(len) > 0).sum())}; "
          f"with a decrease at the table S1 electrode {int((R.tableS1_decrease.map(len) > 0).sum())}")''')]
OTHER_MD='''## Claims tested in the other notebooks, and one blocked

The decoding claims (fig4d, fig4e, fig4f) are in `reproduce_boran_2019_decoding.ipynb`, the dPCA
claims (fig4a to fig4c, figs3d) in `reproduce_boran_2019_dpca.ipynb`, and
sfc-maintenance-over-encoding in `reproduce_boran_2019_sfc.ipynb`.

### hfo-rates-unaffected (blocked, methods underspecified)

> The rates of clinically relevant high-frequency oscillations were not affected by performing the task.

The claims file blocks this claim until the HFO detector of reference 27 (Fedele et al. 2017) is supplied; neither the detector nor the comparison is given in the paper. The data are not the obstacle: the files hold the iEEG at 2 kHz, during the 8 s of each trial.'''
SEL_MD='''## Maintenance neurons

The selection of fig2b (paired and unpaired permutation t test, maintenance against fixation,
correct trials), run with the first notebook's code and generator so that the same neurons are
selected. `fig4e-maintenance-neurons-carry-workload` uses it.'''
DEC_HEAD='''# Population decoding claims, Boran et al. (2019), dandiset 000574

Second notebook of the entry: the claims on decoding workload, later correctness and the response
from firing rates (fig4d, fig4e, fig4f). Dataset version 0.250815.1108 (see the first notebook's header for why).

Regions of units, as in the first notebook: the tip contact of the unit's electrode, (a) by its
updated anatomical label (main), (b) by its Brainnetome label, which leaves out the 25 units of the tip
contacts the G-Node deposit flags as labelled by hand. Two variants: the 28 units under fusiform
gyrus counted as entorhinal (`region_fug`), which gives the paper's entorhinal count, and the electrode name.'''
DEC_MD='''## Decoder

Pseudopopulation decoding as in the Methods (Neural decoding of firing rates) with the NDT
defaults the Methods leave open (see `sternberg.decode`). Features: rates in a 1500 ms window
at 250 ms steps; reading (a) a boxcar (the main reading), (b) a Gaussian with SD 250 ms
(the window as +/- 3 SD; standard choice). Normalization: (a) z-score on training data,
(b) none. Neurons enter when they have enough trials of each class for the draws. Accuracy:
reading (a) per run the mean over the steps inside the period, then the median over runs
(main), (b) median over runs and steps together. P against the null runs with scrambled
labels, (k + 1) / (n + 1), then times 12 (Bonferroni, Methods). The main tests use the
500 resampling runs and 500 null runs of the Methods (smallest corrected P 12/501 = 0.024). Variants
marked so use 100 and 250, to keep the notebook within its time limit (smallest corrected P 0.048).'''
DEC_4E='''rng = np.random.default_rng(401)
FULL, SHORT = (500, 500), (100, 250)      # resampling runs, null runs (Methods: 500 and 500)
lab_load = lambda u: ((u["set_size"] >= 6).astype(int), u["correct"])


def test(F, L, splits, runs, rng, n_tests=12, **kw):
    acc = S.decode(F, L, splits, runs[0], rng, **kw)
    null = S.decode(F, L, splits, runs[1], rng, scramble=True, **kw)
    return summarize(acc, null, n_tests)


def show(name, used, sm, runs):
    print(f"{name}: {len(used)} neurons, {runs[0]} and {runs[1]} null runs;", {k: round(v, 4) for k, v in sm.items()})


DEC4E = {}
for regcol, r, runs in [("region_atlas", "hippocampus", FULL), ("region_atlas", "entorhinal", FULL), ("region_atlas", "amygdala", FULL),
                        ("region_atlas_b", "hippocampus", FULL), ("region_fug", "entorhinal", FULL),
                        ("region_name", "hippocampus", SHORT), ("region_name", "entorhinal", SHORT), ("region_name", "amygdala", SHORT)]:
    F, L, used = build(region_idx(r, regcol), lab_load, {0: 10, 1: 10}, CENTERS["maintenance"])
    DEC4E[(regcol, r)] = test(F, L, 10, runs, rng)
    show(f"{regcol} {r}", used, DEC4E[(regcol, r)], runs)
print("variants, hippocampus (a):")
for name, kind, z, pc, need in [("Gaussian, z-scored", "gauss", True, None, {0: 10, 1: 10}),
                                ("boxcar, not normalized", "boxcar", False, None, {0: 10, 1: 10}),
                                ("boxcar, z-scored, 10:20 trials", "boxcar", True, {0: 10, 1: 20}, {0: 10, 1: 20})]:
    F, L, used = build(region_idx("hippocampus"), lab_load, need, CENTERS["maintenance"], kind)
    show("  " + name, used, test(F, L, 10, SHORT, rng, zscore=z, per_class=pc), SHORT)'''
DEC_4D='''rng = np.random.default_rng(402)
lab_corr = lambda u: (u["correct"].astype(int), u["set_size"] >= 6)
for regcol, r, kind, z, runs in [("region_atlas", "hippocampus", "boxcar", True, FULL), ("region_atlas", "entorhinal", "boxcar", True, FULL),
                                 ("region_atlas", "amygdala", "boxcar", True, FULL), ("region_atlas_b", "hippocampus", "boxcar", True, FULL),
                                 ("region_fug", "entorhinal", "boxcar", True, FULL),
                                 ("region_atlas", "hippocampus", "gauss", True, SHORT), ("region_atlas", "hippocampus", "boxcar", False, SHORT)]:
    F, L, used = build(region_idx(r, regcol), lab_corr, {0: 5, 1: 5}, CENTERS["encoding"], kind)
    show(f"{regcol} {r}, {kind}, z-scored {z}, {UN.sess.iloc[used].nunique()} sessions", used, test(F, L, 5, runs, rng, zscore=z), runs)'''
DEC_LOSO='''rng = np.random.default_rng(403)
for regcol in ("region_atlas", "region_atlas_b"):
    loso = {}
    for sid in sorted(UN.subject.unique()):
        F, L, used = build(region_idx("hippocampus", regcol, extra=(UN.subject != sid)), lab_load, {0: 10, 1: 10}, CENTERS["maintenance"])
        acc = S.decode(F, L, 10, 100, rng)
        loso[sid] = (100 * np.median(acc.mean(1)), 100 * np.median(acc), len(used))
    L_ = pd.DataFrame(loso, index=["median_a", "median_b", "neurons"]).T
    print(regcol)
    print(L_.round(2).to_string())
    print("range, accuracy reading (a): %.1f to %.1f%%; reading (b): %.1f to %.1f%%"
          % (L_.median_a.min(), L_.median_a.max(), L_.median_b.min(), L_.median_b.max()))'''
DEC_CARRY='''rng = np.random.default_rng(404)
for regcol, runs in [("region_atlas", FULL), ("region_atlas_b", SHORT)]:
    all_h = DEC4E[(regcol, "hippocampus")]
    print("%s, all hippocampal neurons: median (a) %.1f%%, (b) %.1f%%" % (regcol, all_h["median_a"], all_h["median_b"]))
    for k in ["paired", "unpaired"]:
        for name, extra in [("(i) maintenance neurons only", UN["maint_" + k]), ("(ii) without maintenance neurons", ~UN["maint_" + k])]:
            F, L, used = build(region_idx("hippocampus", regcol, extra=extra), lab_load, {0: 10, 1: 10}, CENTERS["maintenance"])
            sm = test(F, L, 10, runs, rng)
            show(f"{regcol}, fig2b {k}, {name}, difference from all {sm['median_a'] - all_h['median_a']:+.1f} points", used, sm, runs)'''
DEC_68='''rng = np.random.default_rng(405)
lab_68 = lambda u: ((u["set_size"] == 8).astype(int), u["correct"] & (u["set_size"] >= 6))
for regcol in ("region_atlas", "region_atlas_b"):
    F, L, used = build(region_idx("hippocampus", regcol), lab_68, {0: 10, 1: 10}, CENTERS["maintenance"])
    show(f"{regcol} hippocampus, set size 6 against 8", used, test(F, L, 10, FULL, rng, n_tests=1), FULL)'''
_b=_s(105); DEC_4F=_b.split('for regcol in ["region_atlas"]:')[0].rstrip('\n')+'''


for z in (True, False):
    for regcol, r in [("region_atlas", x) for x in REG + ["all"]] + [("region_atlas_b", "hippocampus"), ("region_atlas_b", "all"),
                                                                     ("region_fug", "entorhinal"), ("region_fug", "all")]:
        F, L, used = build_retrieval(region_idx(r, regcol))
        show(f"{regcol} {r}, z-scored {z}", used, test(F, L, 10, FULL, rng, zscore=z), FULL)'''
DP_HEAD='''# Population state space (dPCA) claims, Boran et al. (2019), dandiset 000574

Third notebook of the entry: the demixed principal component claims (fig4a, fig4b, fig4c, figs3d).
Dataset version 0.250815.1108 (see the first notebook's header for why).

Regions of units, as in the first notebook: the tip contact of the unit's electrode, (a) by its
updated anatomical label (main), (b) by its Brainnetome label, which leaves out 25 units; and as a
variant the 28 units under fusiform gyrus counted as entorhinal (`region_fug`).'''
DP_KERN_MD='''## Rates and dPCA

Trial-averaged rates per set size of all neurons of the three areas, correct trials, -6 to +2 s at
20 ms steps (the 20 ms bins replace the Methods' 2 ms bins, which cannot change a rate smoothed over
1 s), z-scored to fixation: (a) by the mean and SD over trials of the fixation rate, (b) by the fixation
mean and the SD of the trial-averaged rate over the whole trial.

The Methods say the rates were smoothed "in a window of 1000 ms with a Gaussian kernel", without the
kernel's width. Four readings are run: SD 167 ms (the window as +/- 3 SD), SD 200 ms (a fifth of the
window, the convention of MATLAB's `smoothdata` and `gausswin`), SD 250 ms, and a full width at half
maximum of 1000 ms. SD 200 ms is the adopted one, because the toolboxes the Methods name are MATLAB
toolboxes. The kernel is renormalized at the edges of the stored trial, so that a constant rate stays
constant there (checked below).

Regularization: (a) the dPCA toolbox's cross-validated lambda (`sternberg.cv_lambda`), (b) none.'''
DP_CHECK='''flat = np.full((3, 400), 2)
for name, (sd, half) in S.DPCA_KERNELS.items():
    r = S.smooth_rates(flat, 0.02, sd, half)
    k = np.exp(-0.5 * (np.arange(-25, 26) * 0.02 / sd) ** 2)
    pad = np.convolve(flat[0], k / k.sum(), mode="same") / 0.02
    print(f"{name}: constant 100 Hz after smoothing, first bin {r[0, 0]:.4f}, middle {r[0, 200]:.4f}, last {r[0, -1]:.4f}; "
          f"with zero padding the first bin would be {pad[0]:.1f}")'''
DP_FIT='''rng = np.random.default_rng(501)
ADOPTED = ("SD 200 ms", "a", "cross-validated")
usable = np.where(UN.region_fug.isin(REG))[0]
POPS = {"(a)": np.where(UN.region_atlas[usable].isin(REG))[0], "(b)": np.where(UN.region_atlas_b[usable].isin(REG))[0],
        "fusiform as entorhinal": np.arange(len(usable))}      # rows of `usable`
XIN, LAM, FIT = {}, {}, {}
for kernel in S.DPCA_KERNELS:
    for scale in ("a", "b"):
        t0 = time.time()
        rates = S.dpca_rates([units[i] for i in usable], kernel, scale)
        XIN[kernel, scale] = S.dpca_input(rates)
        lam, lams, err = S.dpca_lambda([rates[i] for i in POPS["(a)"]], rng)
        LAM[kernel, scale] = lam
        for reg, l in (("cross-validated", lam), ("none", 0.0)):
            FIT[kernel, scale, reg] = S.dpca(XIN[kernel, scale][POPS["(a)"]], 15, l)
        if (kernel, scale) == ADOPTED[:2]:
            RATES = rates
        print(f"{kernel}, z-score ({scale}): cross-validated lambda {lam:.2g}, error at it {err.min():.4f}, at the smallest lambda {err[0]:.4f} ({time.time() - t0:.0f} s)")
print({k: len(v) for k, v in POPS.items()}, "neurons")'''
DP_A_MD='''### fig4a-dpca-workload-separation

> The first three demixed principal components of the population firing rates explained 44.7%
> of the variance and separated set sizes 4, 6 and 8, with three angles of 120 degrees in the
> dPC2-dPC3 plane; the first 15 components explained 79%.

The criterion's plane is dPC2 and dPC3, and fig. S3b says both are stimulus-dependent. Where the
second or third component by variance is a time component, all set sizes share it and the angles
in that plane are 0, 180 and 180 degrees by construction, so the angles are also given in the plane
of the first two set-size components. The separation of the set sizes is compared with dPCA runs on
set-size labels shuffled across each neuron's trials, in the first 15 components (as in fig4c) and in
the plane of the first two set-size components.'''
DP_A='''rows = []
for (kernel, scale, reg), (comps, Xf, tot) in FIT.items():
    ss = [c for c in comps if c["marg"] == "set size"][:2]
    rows.append({"kernel": kernel, "z": scale, "lambda": reg, "first3": S.cumulative_ev(comps, Xf, tot, 3), "first15": S.cumulative_ev(comps, Xf, tot, 15),
                 "dPC1-3": "/".join(c["marg"] for c in comps[:3]), "ranks of set-size dPCs": [i + 1 for i, c in enumerate(comps) if c["marg"] == "set size"][:2],
                 "angles dPC2-3": np.round(S.set_size_angles(comps[1], comps[2])).astype(int).tolist(),
                 "angles set-size plane": np.round(S.set_size_angles(*ss)).astype(int).tolist()})
EV = pd.DataFrame(rows)
EV["both variances in tolerance"] = (EV["first3"] - 44.7).abs().le(4.47) & (EV["first15"] - 79).abs().le(7.9)
print("paper: first three 44.7 +/- 4.47%, first 15 79 +/- 7.9%, angles 120 +/- 12")
print(EV.round(1).to_string(index=False))
for pop in ("(b)", "fusiform as entorhinal"):
    comps, Xf, tot = S.dpca(XIN[ADOPTED[:2]][POPS[pop]], 15, LAM[ADOPTED[:2]])
    FIT[pop] = (comps, Xf, tot)
    print(f"adopted reading, regions {pop}: first 3 {S.cumulative_ev(comps, Xf, tot, 3):.1f}%, first 15 {S.cumulative_ev(comps, Xf, tot, 15):.1f}%, dPC1-3 {[c['marg'] for c in comps[:3]]}")'''
DP_A2='''rng = np.random.default_rng(502)
SEP = ["15 dPCs 4-6", "15 dPCs 4-8", "15 dPCs 6-8", "plane 4-6", "plane 4-8", "plane 6-8"]


def separation_test(name, rates, X, lam, n):
    obs = S.separation(S.dpca(X, 15, lam)[0])
    null = S.dpca_repeat("shuffled", X, rates, lam, n, rng)
    p = (np.sum(null >= obs, axis=0) + 1) / (n + 1)
    print(f"{name}, {n} shuffles: " + "; ".join(f"{s} {o:.2f} (null 95% {q:.2f}, P = {pp:.3f})" for s, o, q, pp in zip(SEP, obs, np.percentile(null, 95, axis=0), p)))


for kernel, scale, n in [("SD 200 ms", "a", 200), ("SD 167 ms", "a", 60), ("SD 250 ms", "a", 60), ("FWHM 1000 ms", "a", 60), ("SD 200 ms", "b", 60)]:
    rates = RATES if (kernel, scale) == ADOPTED[:2] else S.dpca_rates([units[i] for i in usable], kernel, scale)
    separation_test(f"{kernel}, z-score ({scale})", [rates[i] for i in POPS["(a)"]], XIN[kernel, scale][POPS["(a)"]], LAM[kernel, scale], n)
separation_test("adopted reading, regions (b)", [RATES[i] for i in POPS["(b)"]], XIN[ADOPTED[:2]][POPS["(b)"]], LAM[ADOPTED[:2]], 60)'''
DP_BC_MD='''### fig4b-speed-lowest-maintenance

> In the dPCA state space, the speed of the population trajectory was highest during encoding
> and lowest during maintenance, lower than in each other trial period, including fixation.

First 15 dPCs, speed by Methods equation 2 (step 20 ms), averaged over set sizes and over each
period; dPCA rerun on neurons subsampled at 20% with replacement, (i) 200 runs, (ii) 2000
runs. Retrieval (a) 0 to 1 s, (b) 0 to 2 s. Permutation t test (2000 permutations) of the per-run
maintenance speeds against each other period. The smoothing windows of the first 0.5 s of fixation
reach before the stored trial, so the fixation speed is also given for -5.5 to -5 s.

### fig4c-distance-largest-maintenance

> The pairwise distance between the trajectories of different set sizes was larger during
> maintenance than during encoding, and the largest of the trial periods.

Distance by Methods equation 1 between each pair of set-size trajectories in the first 15
dPCs, averaged over pairs and periods, from the same runs.'''
DP_BC='''rng = np.random.default_rng(503)
for kernel, scale, reg, pop in [("SD 200 ms", "a", "cross-validated", "(a)"), ("SD 167 ms", "a", "cross-validated", "(a)"),
                                ("SD 250 ms", "a", "cross-validated", "(a)"), ("FWHM 1000 ms", "a", "cross-validated", "(a)"),
                                ("SD 200 ms", "b", "cross-validated", "(a)"), ("SD 200 ms", "a", "none", "(a)"),
                                ("SD 200 ms", "a", "cross-validated", "(b)"), ("SD 200 ms", "a", "cross-validated", "fusiform as entorhinal")]:
    lam = LAM[kernel, scale] if reg == "cross-validated" else 0.0
    RS = S.dpca_repeat("subsampled", XIN[kernel, scale][POPS[pop]], None, lam, 2000, rng)
    print(f"== {kernel}, z-score ({scale}), lambda {reg}, regions {pop}")
    for n_runs in (200, 2000):
        R = RS.iloc[:n_runs]
        for kind, what in (("V", "speed"), ("D", "distance")):
            means = {p: R[f"{kind}_{p}"].mean() for p in S.DPCA_PERIODS}
            res = {o: S.perm_t(R[f"{kind}_maintenance"], R[f"{kind}_{o}"], n_perm=2000, rng=rng) for o in S.DPCA_PERIODS if o != "maintenance"}
            order = {ret: sorted(["fixation", "encoding", "maintenance", ret], key=means.get) for ret in ("retrieval_a", "retrieval_b")}
            print(f"  {n_runs} runs, {what}: " + ", ".join(f"{p} {v:.3f}" for p, v in means.items()))
            print("     maintenance against " + "; ".join(f"{o} t = {t:.1f}, P = {p:.4f}" for o, (t, p) in res.items())
                  + f"; lowest {order['retrieval_a'][0]} (a), {order['retrieval_b'][0]} (b); highest {order['retrieval_a'][-1]} (a), {order['retrieval_b'][-1]} (b)")'''
DP_S3_MD='''### figs3d-hippocampus-loadings

> Ranking the first 200 neurons of each region by their dPCA loading, hippocampal neurons had
> higher loadings than entorhinal and amygdala neurons at each rank except the first three,
> where entorhinal neurons had the highest loading.

Component (a) dPC2, (b) dPC3, of the adopted dPCA; also the first two set-size components, which
fig. S3b makes dPC2 and dPC3 in the paper. Loading (i) the absolute decoder weight, (ii) the signed
weight; the sign of a component is arbitrary, so (ii) is shown for both signs. Per region the 200
largest, sorted; paired Wilcoxon signed-rank test of hippocampus against entorhinal cortex over the ranks.'''
DP_S3='''def loadings(name, fit, regs):
    comps = fit[0]
    ss = [i for i, c in enumerate(comps) if c["marg"] == "set size"][:2]
    for comp_name, ci in [("(a) dPC2", 1), ("(b) dPC3", 2), (f"set-size component 1 (dPC{ss[0] + 1})", ss[0]), (f"set-size component 2 (dPC{ss[1] + 1})", ss[1])]:
        w = comps[ci]["decoder"]
        for lname, f_ in [("absolute", np.abs), ("signed", lambda x: x), ("signed, component flipped", lambda x: -x)]:
            top = {r: np.sort(f_(w[regs == r]))[::-1][:200] for r in REG}
            h, e, a = (top[r] for r in REG)
            order = ["hippocampus", "entorhinal", "amygdala"]
            print(f"{name}, {comp_name} [{comps[ci]['marg']}], {lname}: hippocampus above entorhinal at {int(np.sum(h > e))} of 200 ranks "
                  f"(Wilcoxon P = {stats.wilcoxon(h, e).pvalue:.2g}), above amygdala at {int(np.sum(h > a))}; highest at ranks 1 to 3: "
                  f"{[order[int(np.argmax([h[k], e[k], a[k]]))] for k in range(3)]}")


reg_of = lambda col, pop: UN[col].to_numpy()[usable][POPS[pop]]
loadings("SD 200 ms, regions (a)", FIT[ADOPTED], reg_of("region_atlas", "(a)"))
loadings("SD 200 ms, regions (b)", FIT["(b)"], reg_of("region_atlas_b", "(b)"))
loadings("SD 200 ms, fusiform as entorhinal", FIT["fusiform as entorhinal"], reg_of("region_fug", "fusiform as entorhinal"))
for kernel in ("SD 167 ms", "SD 250 ms", "FWHM 1000 ms"):
    loadings(f"{kernel}, regions (a)", FIT[kernel, "a", "cross-validated"], reg_of("region_atlas", "(a)"))'''
PLV_HEAD='''# Phase locking under every open detail, Boran et al. (2019), dandiset 000574

Fourth notebook of the entry. The first notebook tests the phase locking (PLV) claims with one set of
choices (its adopted reading); this one reruns them over the choices the paper leaves open, together:

- Tapers: the cross-spectrum of a trial averaged over tapers and then normalized ("average", as in
  FieldTrip's `ft_connectivityanalysis`, adopted), or each taper normalized on its own ("per taper").
- Hippocampal channels: electrodes named AH or PH with contacts 1 and 2 (adopted; 31 channels), the
  same with subject 8's AHL from contacts 1 and 3 (32), or every electrode whose contact 1 is labelled
  hippocampus (36). The paper has 34.
- Trials (correct, or all without artifacts) and frequency range (4 to 30 Hz, or 1 to 40 Hz), as in the claims file.
- Individual band: the run of significant PLV bins around the peak (claims file, from the Results, "we used
  the frequency bins of significant PLV to define an individual frequency band"), or the workload band inside
  it, because the Methods (Phase-locking value) give that name to the band where the PLV differs between
  set sizes ("The edges of this individual frequency band ... are presented in table S1, and further
  analysis focused on this individual frequency band").

It also gives the tip label of every depth electrode, the rate at which the tests are passed without
any phase locking, and the tests at the paper's own electrode pairs (table S1). Dataset version
0.250815.1108 (see the first notebook's header for why).'''
PLV_SETUP='''import re
import time
import warnings
import numpy as np
import pandas as pd
from scipy import stats
import sternberg as S
warnings.filterwarnings("ignore", category=RuntimeWarning)
pd.set_option("display.width", 220)
pd.set_option("display.max_columns", 30)
pd.set_option("display.max_rows", 300)'''
PLV_TIPS_MD='''## Channels and trials'''
PLV_TIPS='''first = {d["subject"]: d for d in reversed(D)}
rows = []
for sid in sorted(first):
    e = first[sid]["electrodes"]
    e = e[e.group_name == "ieeg"]
    for b in sorted({re.sub(r"\\d+$", "", l) for l in e.label}):
        tip = e[e.label == b + "1"]
        rows.append({"subject": sid, "electrode": b, "tip": tip.location.iloc[0] if len(tip) else "not deposited"})
TIPS = pd.DataFrame(rows)
print("label of contact 1 of every depth electrode:")
print(TIPS.groupby("subject").apply(lambda g: "; ".join(f"{b} {t}" for b, t in zip(g.electrode, g.tip))).to_string())
named, lab = TIPS.electrode.str.match(r"^(AH|PH)[LR]$"), TIPS.tip.str.startswith("Hipp")
print("named AH or PH:", int(named.sum()), "; tip labelled hippocampus:", int(lab.sum()),
      "; labelled hippocampus but not named so:", (TIPS.subject + " " + TIPS.electrode)[lab & ~named].tolist(),
      "; named so but labelled otherwise:", (TIPS.subject + " " + TIPS.electrode + " (" + TIPS.tip + ")")[named & ~lab].tolist())
meta = {sid: SIG[first[sid]["path"]] for sid in sorted(first)}
for cs, text in S.CHANNEL_SETS.items():
    print(f"channel set {cs!r} ({text}): {sum(len(S.channel_set(m, cs)) for m in meta.values())} channels (paper 34)")
print("trials whose EEG or iEEG holds only one value in every channel, left out below:",
      {f"{d['subject']}-{d['session']}": f"{int(SIG[d['path']]['flat'].sum())} of {len(d['trials'])}" for d in D if SIG[d["path"]]["flat"].any()})'''
PLV_PREP='''FS = 200.0
SUBJ = {}
for d in D:
    s = SIG[d["path"]]
    j = SUBJ.setdefault(d["subject"], {"eeg": [], "ieeg": [], "trials": [], "meta": s, "labels": s["eeg_labels"], "hipp": s["hipp_channels"]})
    assert j["labels"] == s["eeg_labels"] and j["hipp"] == s["hipp_channels"]
    j["eeg"].append(s["eeg"])
    j["ieeg"].append(s["ieeg"])
    j["trials"].append(d["trials"].assign(flat=s["flat"]))
for j in SUBJ.values():
    x, l = np.concatenate(j["eeg"]), j["labels"]
    j["eeg"] = x - (x[:, [l.index("A1")]] + x[:, [l.index("A2")]]) / 2      # averaged mastoids (Methods)
    j["ieeg"] = np.concatenate(j["ieeg"])
    j["trials"] = pd.concat(j["trials"], ignore_index=True)
    j["scalp"] = [i for i, v in enumerate(l) if v not in ("A1", "A2")]
fr_all = np.fft.rfftfreq(400, 1 / FS)
FK = fr_all <= 40
f = fr_all[FK]
LAST2, ENC = slice(int((6 + S.LAST2[0]) * FS), int((6 + S.LAST2[1]) * FS)), slice(int((6 + S.ENC[0]) * FS), int((6 + S.ENC[1]) * FS))
COEF = {}


def coef(sid, which, sizes, period):
    """Multitaper coefficients (hippocampal, scalp) of a subject's trials, tapers x trials x channels x freqs."""
    key = (sid, which, sizes, period.start)
    if key not in COEF:
        t = SUBJ[sid]["trials"]
        m = ~t.artifact.to_numpy() & ~t.flat.to_numpy() & t.set_size.isin(sizes).to_numpy()
        if which == "correct":
            m &= t.correct.to_numpy()
        COEF[key] = tuple(S.mt_fourier(SUBJ[sid][k][m][:, :, period], FS)[0][..., FK] for k in ("ieeg", "eeg"))
    return COEF[key]


def vectors(sid, which, sizes, period, h, e, per_taper):
    Fi, Fe = coef(sid, which, sizes, period)
    return S.pair_vectors(Fi[:, :, h], Fe[:, :, e], per_taper)


def run_of(sig, k):
    """Mask of the contiguous run of True bins around bin k."""
    a = b = k
    while a > 0 and sig[a - 1]:
        a -= 1
    while b < len(sig) - 1 and sig[b + 1]:
        b += 1
    out = np.zeros(len(sig), bool)
    out[a:b + 1] = True
    return out


edges = lambda band: (float(f[band][0]), float(f[band][-1]))
TS1 = {s: v for s, v in zip(sorted(SUBJ), [("Pz", "L", 0.72, 10.5, (7.5, 12)), ("F3", "L", 0.40, 7, (6, 11.5)), ("F3", "L", 0.43, 12, (10, 14)),
       ("F3", "L", 0.85, 14, (11.5, 17.5)), ("P3", "L", 0.60, 5.5, (4.5, 9.5)), ("O1", "L", 0.50, 7.5, (5, 10)), ("O1", "R", 0.64, 7.5, (5.5, 9.5)),
       ("O1", "R", 0.57, 11.5, (9.5, 17)), ("O1", "R", 0.69, 8, (6, 9.5))])}      # table S1: electrode, hemisphere, PLV, peak, band'''
PLV_PAIRS='''# PLV of every hippocampal-scalp pair (set size 8, last 2 s) and the 95th percentile of 200 PLVs with
# the trials of the scalp channel permuted; five further permutations are tested against it as data
rng = np.random.default_rng(801)
t0 = time.time()
PAIR, CH = {}, {}
for sid, j in SUBJ.items():
    for which in ("correct", "all"):
        Fi, Fe = coef(sid, which, (8,), LAST2)
        n = Fi.shape[1]
        perms = np.array([rng.permutation(n) for _ in range(205)])
        for tap in (False, True):
            hits = []
            for h in range(Fi.shape[2]):
                for e in j["scalp"]:
                    Cx = S.cross_vectors(Fi[:, :, h], Fe[:, :, e], tap)
                    sur = S.plv_surrogates(Cx, perms)
                    thr = np.percentile(sur[:200], 95, axis=0)
                    PAIR[sid, which, tap, h, e] = np.abs(np.einsum("nnf->nf", Cx).mean(0)), thr
                    hits.append(sur[200:] > thr)
            CH[sid, which, tap] = np.array(hits)            # pairs x 5 x freqs
print(f"{len(PAIR)} pair spectra in {time.time() - t0:.0f} s")'''
PLV_CHANCE_MD='''## How often a pair passes without phase locking

The threshold is per bin, without a correction over bins. With the trials of one channel permuted there is
no phase locking to find; the share of such pairs that still have a significant bin is the chance rate.'''
PLV_CHANCE='''for tap in (False, True):
    for which in ("correct", "all"):
        for fr in ((4, 30), (1, 40)):
            k = (f >= fr[0]) & (f <= fr[1])
            sur = np.concatenate([CH[s, which, tap][..., k].any(-1).ravel() for s in SUBJ])
            obs = np.concatenate([[bool((PAIR[s, which, tap, h, e][0] > PAIR[s, which, tap, h, e][1])[k].any()) for h in S.channel_set(SUBJ[s]["meta"], "name") for e in SUBJ[s]["scalp"]] for s in SUBJ])
            print(f"{'per taper' if tap else 'average'}, {which}, {fr} Hz: pairs with a significant bin {100 * obs.mean():.0f}%, with permuted trials {100 * sur.mean():.0f}%")'''
PLV_GRID_MD='''## The grid

Per reading: the pair and band of the highest significant PLV; the workload test (set size 8 minus 4) and the
maintenance minus encoding test, each against the 95th percentile of 200 differences with the epochs randomly
assigned; the power tests of the two channels (cluster-based, 1000 permutations, either sign, set size 8 against
4, over the band). The chance rate of the two PLV tests is the share of 200 further random assignments with a
significant bin in the band. "Workload band" is the significant run with the largest difference inside
the PLV band; subjects without one keep the PLV band.'''
PLV_GRID='''rng = np.random.default_rng(802)
t0 = time.time()
GRID = [(tap, cs, which, fr) for tap in (False, True) for cs in S.CHANNEL_SETS for which in ("correct", "all") for fr in ((4, 30), (1, 40))]
power = {}


def spec(sid, which, size, kind, c):
    key = (sid, which, size, kind, c)
    if key not in power:
        power[key] = (np.abs(coef(sid, which, (size,), LAST2)[kind][:, :, c]) ** 2).mean(0)
    return power[key]


def power_same(sid, which, kind, c, band):
    X = np.concatenate([spec(sid, which, 8, kind, c), spec(sid, which, 4, kind, c)])[:, band]
    g = np.arange(len(X)) < len(spec(sid, which, 8, kind, c))
    return min(S.cluster_test(X, g, 1000, rng, sign=1), S.cluster_test(X, g, 1000, rng, sign=-1)) >= 0.05


rows = []
for tap, cs, which, fr in GRID:
    k = (f >= fr[0]) & (f <= fr[1])
    for sid, j in SUBJ.items():
        best = None
        for h in S.channel_set(j["meta"], cs):
            for e in j["scalp"]:
                p, thr = PAIR[sid, which, tap, h, e]
                sig = (p > thr) & k
                if sig.any():
                    i = int(np.argmax(np.where(sig, p, -1)))
                    if best is None or p[i] > best[0]:
                        best = (float(p[i]), h, e, i, run_of(sig, i))
        plv, h, e, i, band = best
        v = lambda sizes, per: vectors(sid, which, sizes, per, h, e, tap)
        v8 = v((8,), LAST2)
        d, thr, ex = S.plv_difference(v8, v((4,), LAST2), rng, extra=200)
        sig = d > thr
        load = bool((sig & band).any())
        wband = run_of(sig, int(np.argmax(np.where(sig & band, d, -9)))) if load else band
        row = {"tapers": "per taper" if tap else "average", "channels": cs, "trials": which, "range": fr, "subject": sid, "hipp": j["hipp"][h],
               "scalp": j["labels"][e], "h": h, "e": e, "plv": plv, "peak": float(f[i]), "band": band, "load": load, "wband": wband,
               "load_chance": float((ex > thr)[:, band].any(1).mean())}
        for nm, sizes in (("enc8", (8,)), ("encall", (4, 6, 8))):
            d, thr, ex = S.plv_difference(v(sizes, LAST2), v(sizes, ENC), rng, extra=200)
            row[nm], row[nm + "_w"] = bool(((d > thr) & band).any()), bool(((d > thr) & wband).any())
            row[nm + "_chance"] = float((ex > thr)[:, band].any(1).mean())
        for nm, bd in (("", band), ("_w", wband)):
            row["ieeg_same" + nm] = power_same(sid, which, 0, h, bd)
            row["eeg_same" + nm] = power_same(sid, which, 1, e, bd)
        rows.append(row)
G = pd.DataFrame(rows)
KEYS = ["tapers", "channels", "trials", "range"]
print(f"{len(GRID)} readings in {time.time() - t0:.0f} s; every subject has a significant pair in each")'''
PLV_SEL_MD='''### fig6-plv-all-subjects and tables1-plv-per-subject

> All subjects showed a significant hippocampal-scalp PLV peak during maintenance (set size
> 8), with individual frequency bands whose lower bound lay in the theta-alpha range and which
> extended up to 17.5 Hz (median band limits 6.0 to 11.5 Hz).

> Table S1 gives for each subject the scalp electrode of maximal PLV, its peak frequency and
> the maximal PLV, with the hippocampal electrode in the left hemisphere for subjects 1 to 6 and the
> right for 7 to 9.'''
PLV_SEL='''G["el"] = [s == TS1[i][0] for s, i in zip(G.scalp, G.subject)]
G["hemi"] = [h[-1] == TS1[i][1] for h, i in zip(G.hipp, G.subject)]
G["plv_ok"] = [abs(p - TS1[i][2]) <= 0.1 * TS1[i][2] for p, i in zip(G.plv, G.subject)]
G["match"] = G.el & G.hemi & G.plv_ok
G["lo"], G["hi"] = [edges(b)[0] for b in G.band], [edges(b)[1] for b in G.band]
T_ = G.groupby(KEYS, sort=False).agg(median_lo=("lo", "median"), median_hi=("hi", "median"), max_hi=("hi", "max"), plv_min=("plv", "min"), plv_max=("plv", "max"),
                                     electrode=("el", "sum"), hemisphere=("hemi", "sum"), plv_in_tol=("plv_ok", "sum"), match=("match", "sum")).reset_index()
T_["medians_ok"] = (T_.median_lo - 6).abs().le(0.6) & (T_.median_hi - 11.5).abs().le(1.15)
print("paper: medians 6.0 to 11.5 Hz, PLV 0.40 to 0.85; the last columns count subjects that match table S1")
print(T_.round(2).to_string(index=False))
for tap in ("average", "per taper"):
    print(f"maximal pairs, {tap}, channels by name:")
    for (w, r), g in G[(G.tapers == tap) & (G.channels == "name")].groupby(["trials", "range"], sort=False):
        print(f"  {w}, {r}: " + "; ".join(f"{x.subject} {x.hipp}-{x.scalp} {x.peak:g} Hz {x.plv:.2f}" for x in g.itertuples()))
base = G[G.channels == "name"].set_index(["tapers", "trials", "range", "subject"])
for cs in ("name+", "label"):
    o = G[G.channels == cs].set_index(["tapers", "trials", "range", "subject"])
    print(f"subjects and readings where channel set {cs!r} changes the maximal pair: {int(((o.hipp != base.hipp) | (o.scalp != base.scalp)).sum())} of {len(o)}")'''
PLV_TEST_MD='''### fig6-plv-workload-eight-of-nine, fig6-plv-maintenance-over-encoding and fig6-power-unchanged-individual-band

> During maintenance, PLV in the individual frequency band was higher for set size 8 than set
> size 4 in eight of nine subjects (range 5.5 to 16.5 Hz, median band limits 7.8 to 10 Hz).

> The PLV during the last 2 s of maintenance exceeded the PLV during encoding in eight of nine
> subjects, so hippocampal-cortical connectivity in the theta-alpha range increased
> specifically during maintenance.

> In the majority of subjects, iEEG and EEG power in the individual frequency band did not
> differ during maintenance, which suggests that the PLV differences came from phase
> consistency.

Columns: subjects (of 9) that pass each test, and the number expected to pass by chance.'''
PLV_TEST='''def tests(g):
    w = g[g.load]
    lo, hi = [edges(b)[0] for b in w.wband], [edges(b)[1] for b in w.wband]
    return pd.Series({"load": int(g.load.sum()), "by_chance": g.load_chance.sum(), "w_median": f"{np.median(lo):.2f}-{np.median(hi):.2f}", "w_range": f"{min(lo):g}-{max(hi):g}",
                      "enc8": int(g.enc8.sum()), "enc8_chance": g.enc8_chance.sum(), "encall": int(g.encall.sum()), "encall_chance": g.encall_chance.sum(),
                      "enc8_w": int(g.enc8_w.sum()), "encall_w": int(g.encall_w.sum()), "eeg_same": int(g.eeg_same.sum()), "ieeg_same": int(g.ieeg_same.sum()),
                      "eeg_same_w": int(g.eeg_same_w.sum()), "ieeg_same_w": int(g.ieeg_same_w.sum())})


Q = G.groupby(KEYS, sort=False).apply(tests).reset_index()
print("paper: 8 of 9 with workload, medians 7.8-10.0, range 5.5-16.5; 8 of 9 above encoding; power the same in 7 of 9 for EEG and for iEEG")
print("(enc8: set size 8 trials, encall: all set sizes; _w: in the workload band)")
print(Q.round(1).to_string(index=False))
print("readings with at least 5 subjects without a difference in both EEG and iEEG power: PLV band", int(((Q.eeg_same >= 5) & (Q.ieeg_same >= 5)).sum()),
      "of", len(Q), "; workload band", int(((Q.eeg_same_w >= 5) & (Q.ieeg_same_w >= 5)).sum()), "of", len(Q))'''
PLV_POS_MD='''### fig6i-plv-posterior-gradient, fig6i-no-left-right-difference and soz-plv-no-difference

> Across subjects, maximal PLV increased from the anterior to the posterior end of the
> hippocampal axis (34 electrode pairs, R2 = 0.118), and PLV to posterior sites (y < -20 mm)
> was higher than to anterior sites.

> There was no evidence that the PLV differed between left and right hippocampus.

> The increase in PLV did not differ significantly between hippocampal channels inside and
> outside the seizure onset zone.

Coordinate of a channel: contact 1; the first notebook also runs the midpoint of the two contacts.
The other tests are as there.'''
PLV_POS='''rng = np.random.default_rng(803)
rows = []
for key, g in G.groupby(KEYS, sort=False):
    tap, cs, which, fr = key
    for bname in ("band", "wband"):
        ch = []
        for x in g.itertuples():
            m, band = SUBJ[x.subject]["meta"], getattr(x, bname)
            for h in S.channel_set(m, cs):
                amp = lambda sizes, per: np.abs(vectors(x.subject, which, sizes, per, h, x.e, tap == "per taper").mean(0))
                p8 = amp((8,), LAST2)
                ch.append({"plv": p8[band].max(), "y": -float(m["hipp_xyz1"][h][0]), "side": m["hipp_channels"][h][-1], "soz": m["hipp_soz"][h], "max": h == x.h,
                           "inc_load": (p8 - amp((4,), LAST2))[band].max(), "inc_period": (p8 - amp((8,), ENC))[band].max()})
        Z = pd.DataFrame(ch)
        y, pv = Z.y.to_numpy(), Z.plv.to_numpy()
        fit = stats.linregress(-y, pv)
        yc = -y - (-y).mean()
        null = np.array([rng.permutation(pv) for _ in range(2000)]) @ yc
        tt = lambda a, b: S.perm_t(a, b, n_perm=2000, rng=rng)[1]
        soz = [tt(q[q.soz][inc], q[~q.soz][inc]) for q in (Z, Z[Z["max"]]) for inc in ("inc_load", "inc_period") if min(q.soz.sum(), (~q.soz).sum()) >= 2]
        rows.append({"tapers": tap, "channels": cs, "trials": which, "range": fr, "band": "PLV" if bname == "band" else "workload", "pairs": len(Z), "slope": fit.slope,
                     "R2": fit.rvalue ** 2, "P_fit": (np.sum(np.abs(null) >= abs(pv @ yc)) + 1) / 2001, "post-ant": pv[y < -20].mean() - pv[y >= -20].mean(),
                     "P_post": tt(pv[y < -20], pv[y >= -20]), "left-right": Z.plv[Z.side == "L"].mean() - Z.plv[Z.side == "R"].mean(),
                     "P_lr": tt(Z.plv[Z.side == "L"], Z.plv[Z.side == "R"]), "SOZ tests": len(soz), "min_P_soz": min(soz)})
Y = pd.DataFrame(rows)
print("paper: 34 pairs, R2 0.118 with a positive slope, posterior above anterior")
print(Y.round(4).to_string(index=False))
for col in ("P_fit", "P_post", "P_lr", "min_P_soz"):
    print(f"{col} below 0.05 in {int((Y[col] < 0.05).sum())} of {len(Y)} readings (channels by name: {int((Y[col] < 0.05)[Y.channels == 'name'].sum())} of {int((Y.channels == 'name').sum())})")'''
PLV_S1_MD='''### The paper's own pairs (table S1)

For each subject the scalp electrode of table S1 with every hippocampal channel (by name or label) of the hemisphere
of table S1, taking the channel with the highest PLV inside the paper's band. Its PLV peak there, whether a bin in the
paper's band is significant, and the workload and maintenance minus encoding tests in that band.'''
PLV_S1='''rng = np.random.default_rng(804)
rows = []
for tap in (False, True):
    for which in ("correct", "all"):
        for sid, (el, side, plv0, pk0, bd) in TS1.items():
            j = SUBJ[sid]
            band = (f >= bd[0]) & (f <= bd[1])
            e = j["labels"].index(el)
            hs = [h for h in sorted(set(S.channel_set(j["meta"], "name+")) | set(S.channel_set(j["meta"], "label"))) if j["hipp"][h][-1] == side]
            h = max(hs, key=lambda h: PAIR[sid, which, tap, h, e][0][band].max())
            p, thr = PAIR[sid, which, tap, h, e]
            i = int(np.argmax(np.where(band, p, -1)))
            v = lambda sizes, per: vectors(sid, which, sizes, per, h, e, tap)
            dW, tW, xW = S.plv_difference(v((8,), LAST2), v((4,), LAST2), rng, extra=200)
            dE, tE, xE = S.plv_difference(v((8,), LAST2), v((8,), ENC), rng, extra=200)
            rows.append({"tapers": "per taper" if tap else "average", "trials": which, "subject": sid, "pair": f"{j['hipp'][h]}-{el}", "plv": p[i], "paper_plv": plv0,
                         "peak": f[i], "paper_peak": pk0, "significant": bool(((p > thr) & band).any()), "plv_ok": abs(p[i] - plv0) <= 0.1 * plv0,
                         "load": bool(((dW > tW) & band).any()), "enc": bool(((dE > tE) & band).any()),
                         "load_chance": (xW > tW)[:, band].any(1).mean(), "enc_chance": (xE > tE)[:, band].any(1).mean()})
R = pd.DataFrame(rows)
print(R.round(2).to_string(index=False))
print(R.groupby(["tapers", "trials"], sort=False)[["significant", "plv_ok", "load", "load_chance", "enc", "enc_chance"]].sum().round(1).to_string())'''
PLV_PZ_MD='''### fig5-subject1-plv-hippocampus-pz

> In subject 1, the task increased the phase locking value (PLV) between hippocampal iEEG and
> scalp EEG at Pz in the alpha band during the last 2 s of maintenance; this PLV was higher
> for set size 8 than 4 (9.0 to 12.0 Hz) and maximal at occipitoparietal electrodes. The PLV
> to Fz was also higher for set size 8 (8.5 to 10 Hz).

The parts of the criterion, under both taper readings, for the left hippocampal channel PHL (channels by name).'''
PLV_PZ='''rng = np.random.default_rng(805)
j = SUBJ["01"]
h = j["hipp"].index("PHL")
POST = {"P3", "P4", "Pz", "O1", "O2", "Oz", "T5", "T6"}
inside = lambda sig, lo, hi: bool((sig & (f >= lo) & (f <= hi)).any())
for tap in (False, True):
    for which in ("correct", "all"):
        v = lambda el, sizes, per: vectors("01", which, sizes, per, h, j["labels"].index(el), tap)
        mx = {r: (x.hipp + "-" + x.scalp, x.peak, round(x.plv, 3)) for r in ((4, 30), (1, 40)) for x in
              G[(G.subject == "01") & (G.channels == "name") & (G.trials == which) & (G.tapers == ("per taper" if tap else "average")) & [q == r for q in G.range]].itertuples()}
        dE, tE, _ = S.plv_difference(v("Pz", (8,), LAST2), v("Pz", (8,), ENC), rng)
        dW, tW, _ = S.plv_difference(v("Pz", (8,), LAST2), v("Pz", (4,), LAST2), rng)
        dF, tF, _ = S.plv_difference(v("Fz", (8,), LAST2), v("Fz", (4,), LAST2), rng)
        alpha = sorted(((PAIR["01", which, tap, h, e][0][(f >= 8) & (f <= 12)].max(), j["labels"][e]) for e in j["scalp"]), reverse=True)
        print(f"{'per taper' if tap else 'average'}, {which}: maximal pair by range {mx}; PHL-Pz above encoding in 8-10 Hz {inside(dE > tE, 8, 10)}; "
              f"workload in 9-12 Hz {inside(dW > tW, 9, 12)}; highest alpha PLV at {alpha[0][1]} ({alpha[0][1] in POST}), then {[a[1] for a in alpha[1:4]]}; "
              f"PHL-Fz workload in 8.5-10 Hz {inside(dF > tF, 8.5, 10)}")'''
SFC_HEAD='''# Spike-field coherence, Boran et al. (2019), dandiset 000574

Fifth notebook of the entry: the claim `sfc-maintenance-over-encoding`, kept apart because
it streams the microwire LFP (32 kHz). Dataset version 0.250815.1108 (see the first notebook's
header for why). It repeats the selection of maintenance neurons of the first
notebook (paired permutation t test, maintenance against fixation, correct trials) with its
own generator, in all three areas: the legend of fig. S6b counts "all maintenance neurons" (N = 94), and
the criterion names the maintenance neurons of fig2b, whose claim is on hippocampus. The hippocampal
neurons are shown as a second population. Regions are those of the tip contact of the unit's electrode (see the first notebook).'''
SFC_SEL_MD='''## Selection

Maintenance neurons (rate in -3 to 0 s above -6 to -5 s, paired permutation t test,
2000 sign flips, P < 0.05, correct trials), with at least 100 spikes in the last 2 s of
maintenance and in encoding (fig. S6b legend: N = 94). The paper's "at least 100 spikes
during both maintenance and encoding" is read on the windows the coherence uses; the count with the
whole 3 s of maintenance is printed too.'''
SFC_SEL='''rng = np.random.default_rng(701)
sel, full3 = [], 0
for x in units:
    if x["atlas"] == "other" and x["loc1"] != "FuG":
        continue
    c = x["correct"]
    m = S.count_in(x["aligned"], S.MAINT)[c] / 3.0
    f = S.count_in(x["aligned"], S.FIX)[c] / 1.0
    d_ = m - f
    t_ref = S.t_paired_rows(rng.choice([-1.0, 1.0], (2000, len(d_))) * d_)
    t0 = S.t_paired_rows(d_[None])[0]
    if S.perm_p(t0, t_ref) < 0.05 and t0 > 0:
        nm = S.count_in(x["aligned"], S.LAST2)[c].sum()
        ne = S.count_in(x["aligned"], S.ENC)[c].sum()
        full3 += x["atlas"] != "other" and (3 * m).sum() >= 100 and ne >= 100
        if nm >= 100 and ne >= 100:
            sel.append(x)
wires = sorted({x["wire"] for x in sel})
area = pd.Series([x["atlas"] if x["atlas"] != "other" else "fusiform (variant only)" for x in sel]).value_counts().to_dict()
print(f"selected neurons (paper 94 +/- 9.4): {sum(x['atlas'] != 'other' for x in sel)} in the three areas, {area}; on {len(wires)} microwires; "
      f"with 100 spikes counted over the whole 3 s of maintenance {full3}")
print("hippocampal neurons under reading (b) of the regions:", sum(x["atlas_b"] == "hippocampus" for x in sel))'''
SFC_LOAD_MD='''## Streaming the LFP

Each wire's LFP column is read whole and decimated to 1 kHz; the bundle's bipolar iEEG (contact
1 minus 2, 1 kHz) and one scalp EEG channel (Pz where recorded, otherwise O1, the most common
maximal-PLV electrode of table S1; an assumption, the paper does not say which) are read with it.
Trials without a recording (subject 8 session 5 for iEEG and EEG, the last two trials of subject 2
session 5 for the LFP) are left out.'''
SFC_CHECK_MD='''## Pairwise phase consistency: a check on made-up spikes

`sternberg.ppc` computes P-hat-2 of Vinck et al. (2012), the mean over pairs of trials of the mean over their
spike pairs. It is compared here with the definition written out as loops, on trials with unequal
spike counts, together with the fast version used for the permutations.'''
SFC_CHECK='''rng = np.random.default_rng(703)
n_sp = np.array([1, 7, 2, 12, 3, 5])
tri = np.repeat(np.arange(6), n_sp)
z = np.exp(1j * (rng.normal(0, 1, len(tri)) + 0.5 * (tri == 3)))
pairs = [(a, b) for a in range(6) for b in range(6) if a != b]
dots = {(a, b): np.real(np.outer(z[tri == a], np.conj(z[tri == b]))) for a, b in pairs}
print("P-hat-2: loops %.6f, ppc %.6f" % (np.mean([v.mean() for v in dots.values()]), S.ppc(z[:, None], tri)[0]),
      "; P-hat-1: loops %.6f, ppc %.6f" % (np.concatenate([v.ravel() for v in dots.values()]).mean(), S.ppc(z[:, None], tri, "spike pairs")[0]))
field = np.exp(1j * rng.uniform(-np.pi, np.pi, (6, 50, 2))).astype(np.complex64)
field[:, :10, 0] = np.nan
idx = rng.integers(0, 50, len(tri))
perm = rng.permutation(6)
Sm, Nm = S.spike_field_sums(field, idx, tri, 6)
for w in ("trial pairs", "spike pairs"):
    print(f"{w}, permuted trials: direct {S.ppc(field[perm[tri], idx], tri, w).round(6)}, fast {S.ppc_from_sums(Sm, Nm, perm[None], w)[0].round(6)}")'''
SFC_MD='''## Coherence

PPC between each neuron's spikes and the LFP of its own wire, per frequency (1 Hz steps), in the last 2 s of
maintenance and in encoding (-5 to -3 s), correct trials. Phase at each spike from a
Hanning-tapered window of 3 or 5 cycles (readings; the paper gives no window). A spike whose window
leaves the stored trial is left out at that frequency alone; the spikes kept are printed.
Significance per bin against the 95th percentile of 200 PPCs with the spike trains
assigned to permuted trials (Methods, Spike-field coherence). Frequency ranges (a) 4 to 30 Hz, (b) 1 to
40 Hz. The same for the bundle's iEEG and for scalp EEG.

Estimators: P-hat-2 (the Methods' FieldTrip ppc2; main), P-hat-2 with the same number of spikes drawn in both
periods (a test's power grows with the number of spikes), and P-hat-1 as a variant.'''
SFC_RUN='''rng = np.random.default_rng(702)
FREQS = np.arange(1, 41)
t0 = time.time()
R = S.sfc_significance(sel, W, rng, FREQS)
print(f"{len(R)} neurons in {time.time() - t0:.0f} s")
kept = {(cy, per): np.median([r["lfp", cy, "spikes", per][[0, 1, 3, 9]] for r in R], axis=0) for cy in (3, 5) for per in ("maintenance", "encoding")}
print("median spikes kept at 1, 2, 4 and 10 Hz:", {f"{cy} cycles, {per}": v.tolist() for (cy, per), v in kept.items()})
POP = {"three areas": [r for x, r in zip(sel, R) if x["atlas"] != "other"], "hippocampus": [r for x, r in zip(sel, R) if x["atlas"] == "hippocampus"]}
rows, SPEC = [], {}
for pop, rs in POP.items():
    for sig in ("lfp", "ieeg", "eeg"):
        for cy in (3, 5):
            for est in ("P-hat-2", "P-hat-2, matched counts", "P-hat-1"):
                q = [r for r in rs if (sig, cy, est, "encoding") in r]
                m, e = (100 * np.mean([r[sig, cy, est, per] for r in q], axis=0) for per in ("maintenance", "encoding"))
                SPEC[pop, sig, cy, est] = m, e
                for lo, hi in ((4, 30), (1, 40)):
                    k = (FREQS >= lo) & (FREQS <= hi)
                    rows.append({"population": pop, "signal": sig, "cycles": cy, "estimator": est, "Hz": f"{lo}-{hi}", "neurons": len(q),
                                 "bins maint > enc": f"{int((m > e)[k].sum())} of {int(k.sum())}", "mean % maint": m[k].mean(), "mean % enc": e[k].mean(),
                                 "max % maint": m[k].max(), "bins maint above 5%": int((m[k] > 5).sum())})
print(pd.DataFrame(rows).round(1).to_string(index=False))
print("three areas, P-hat-2, % of neurons per bin, 1 to 40 Hz:")
for sig in ("lfp", "ieeg", "eeg"):
    for cy in (3, 5):
        m, e = SPEC["three areas", sig, cy, "P-hat-2"]
        print(f"  {sig}, {cy} cycles, maintenance {np.round(m).astype(int).tolist()}")
        print(f"  {sig}, {cy} cycles, encoding    {np.round(e).astype(int).tolist()}")'''
E
cat > $TMPDIR/dev/summ.py <<'E'
MAIN_SUMMARY='## Summary';DEC_SUMMARY='## Summary';DP_SUMMARY='## Summary';PLV_SUMMARY='## Summary';SFC_SUMMARY='## Summary'
E
python3 $TMPDIR/dev/build.py && V=executed/boran-2019/.venv/bin/python && (time $V $TMPDIR/dev/runnb.py reproduce_boran_2019_sfc.ipynb) 2>&1 | tail -5; cat $TMPDIR/dev/reproduce_boran_2019_sfc.out; date -u
```

```
reproduce_boran_2019_sfc.ipynb done 121 s

real	2m2.644s
user	7m14.542s
sys	0m18.104s
=== 1 ['setup'] 0s

=== 2 ['load'] 0s

=== 3 ['sanity'] 1s
37 sessions, 1487 units, 640 hippocampal under (a), 615 under (b); tip contacts labelled by hand: [('01', 'PHL1'), ('05', 'PHR1'), ('07', 'PHL1'), ('09', 'PHL1')]
LFP shapes (samples x wires) and rates: [(32, 32000.0), (40, 32000.0), (62, 32000.0), (64, 30608.7), (64, 32000.0)]

=== 5 ['claim:sfc-maintenance-over-encoding'] 2s
selected neurons (paper 94 +/- 9.4): 121 in the three areas, {'hippocampus': 73, 'entorhinal': 31, 'amygdala': 17, 'fusiform (variant only)': 1}; on 91 microwires; with 100 spikes counted over the whole 3 s of maintenance 123
hippocampal neurons under reading (b) of the regions: 73

=== 7 ['load'] 0s
read 91 wires in 0 s

[... 97 more lines not kept]
```

**Agent**

The spike-field conclusion holds with the corrected estimator. Now the main, PLV and dPCA notebooks, run side by side on cached data.

**Agent calls Bash**

```bash
cd  V=executed/boran-2019/.venv/bin/python; ($V $TMPDIR/dev/runnb.py reproduce_boran_2019.ipynb > $TMPDIR/dev/r1.log 2>&1 & $V $TMPDIR/dev/runnb.py reproduce_boran_2019_plv.ipynb > $TMPDIR/dev/r2.log 2>&1 & $V $TMPDIR/dev/runnb.py reproduce_boran_2019_dpca.ipynb > $TMPDIR/dev/r3.log 2>&1 & wait); cat $TMPDIR/dev/r?.log; grep -h '^===' $TMPDIR/dev/reproduce_boran_2019{,_plv,_dpca}.out | awk '{t=$NF; sub("s","",t); if (t+0>8) print}'; free -g | head -2; date -u
```

```
Exit code 143
Command timed out after 1h 0m 0s
```

**Agent**

That command hit the one-hour limit. I'll look at where each notebook got stuck.

**Agent calls Bash**

```bash
cd  date -u; ps aux | grep -c 'runn[b]'; ps aux --sort=-%cpu | head -8 | cut -c1-150; cat $TMPDIR/dev/r?.log; grep '^===' $TMPDIR/dev/reproduce_boran_2019{,_plv,_dpca}.out | sed 's/.*out://' ; ls -la $TMPDIR/dev/*.out
```

```
Mon Dec 28 04:41:02 UTC 2026
0
USER         PID %CPU %MEM    VSZ   RSS TTY      STAT START   TIME COMMAND
runner         2 40.0  0.0  10624  6312 ?        S    04:41   0:00 /bin/bash -c exec 3<&- || exit 126; source /home/runner/.claude/shell-snapshots/sna
runner         7  0.0  0.0   9964  4168 ?        R    04:41   0:00 ps aux --sort=-%cpu
runner         8  0.0  0.0  17596  8000 ?        S    04:41   0:00 head -8
runner         9  0.0  0.0  17536  8200 ?        S    04:41   0:00 cut -c1-150
Traceback (most recent call last):
  File "/tmp/claude-1001/dev/runnb.py", line 33, in <module>
    out.write(f'=== {i} {tags} {time.time()-t:.0f}s\n{b.getvalue()}{e}\n'); out.flush()
                                                      ^^^^^^^^^^
AttributeError: 'numpy.ndarray' object has no attribute 'getvalue'
Traceback (most recent call last):
  File "/tmp/claude-1001/dev/runnb.py", line 33, in <module>
    out.write(f'=== {i} {tags} {time.time()-t:.0f}s\n{b.getvalue()}{e}\n'); out.flush()
                                                      ^^^^^^^^^^
AttributeError: 'str' object has no attribute 'getvalue'
=== 2 ['setup'] 1s
=== 3 ['load'] 0s
=== 5 ['sanity'] 0s
[... 33 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n '/=== 6/,$p' $TMPDIR/dev/reproduce_boran_2019_dpca.out
python3 - <<'E'
import os
p=os.environ['TMPDIR']+'/dev/runnb.py'; s=open(p).read()
i=s.index("nb=json.load"); body=s[i:]
body=body.replace("import __main__\n","")
s=s[:i]+"import __main__\ndef _main():\n"+''.join('    '+l+'\n' for l in body.rstrip('\n').split('\n'))+"_main()\n"
open(p,'w').write(s)
E
sed -n '/=== 29/,/=== 32/p;/=== 41/,/=== 44/p' $TMPDIR/dev/reproduce_boran_2019.out | cut -c1-260 | head -90
```

```
=== 6 ['sanity'] 0s
SD 167 ms: constant 100 Hz after smoothing, first bin 100.0000, middle 100.0000, last 100.0000; with zero padding the first bin would be 52.4
SD 200 ms: constant 100 Hz after smoothing, first bin 100.0000, middle 100.0000, last 100.0000; with zero padding the first bin would be 52.0
SD 250 ms: constant 100 Hz after smoothing, first bin 100.0000, middle 100.0000, last 100.0000; with zero padding the first bin would be 51.7
FWHM 1000 ms: constant 100 Hz after smoothing, first bin 100.0000, middle 100.0000, last 100.0000; with zero padding the first bin would be 51.2

=== 7 ['prep'] 2901s
SD 167 ms, z-score (a): cross-validated lambda 0.0025, error at it 1.1427, at the smallest lambda 1.1800 (364 s)
SD 167 ms, z-score (b): cross-validated lambda 0.0025, error at it 1.2683, at the smallest lambda 1.3103 (363 s)
SD 200 ms, z-score (a): cross-validated lambda 0.0025, error at it 1.1046, at the smallest lambda 1.1424 (364 s)
SD 200 ms, z-score (b): cross-validated lambda 0.0025, error at it 1.2753, at the smallest lambda 1.3217 (364 s)
SD 250 ms, z-score (a): cross-validated lambda 0.0025, error at it 1.0181, at the smallest lambda 1.0659 (361 s)
SD 250 ms, z-score (b): cross-validated lambda 0.0025, error at it 1.2908, at the smallest lambda 1.3437 (362 s)
FWHM 1000 ms, z-score (a): cross-validated lambda 0.0025, error at it 0.8244, at the smallest lambda 0.9188 (361 s)
FWHM 1000 ms, z-score (b): cross-validated lambda 0.0025, error at it 1.3029, at the smallest lambda 1.4636 (363 s)
{'(a)': 1459, '(b)': 1434, 'fusiform as entorhinal': 1487} neurons

=== 9 ['claim:fig4a-dpca-workload-separation'] 3s
paper: first three 44.7 +/- 4.47%, first 15 79 +/- 7.9%, angles 120 +/- 12
      kernel z          lambda  first3  first15                 dPC1-3 ranks of set-size dPCs angles dPC2-3 angles set-size plane  both variances in tolerance
[... 117 more lines not kept]
```

**Agent calls Bash**

```bash
cd  V=executed/boran-2019/.venv/bin/python; (timeout 700 $V $TMPDIR/dev/runnb.py reproduce_boran_2019.ipynb > $TMPDIR/dev/r1.log 2>&1 & timeout 700 $V $TMPDIR/dev/runnb.py reproduce_boran_2019_plv.ipynb > $TMPDIR/dev/r2.log 2>&1 & cat > $TMPDIR/dev/lamtest.py <<'E'
from common import *
pop=[u for u in units if u['reg']!='other']; r=S.dpca_rates(pop,'SD 200 ms','a'); rng=np.random.default_rng(1)
for n in (1,):
    t=time.time(); l,ls,e=S.dpca_lambda(r,rng,n_rep=n); print(n,l,round(time.time()-t),e.round(4).tolist())
E
timeout 600 $V $TMPDIR/dev/lamtest.py > $TMPDIR/dev/r3.log 2>&1 & wait); cat $TMPDIR/dev/r?.log; grep -h '^===' $TMPDIR/dev/reproduce_boran_2019{,_plv}.out | awk '{t=$NF; sub("s","",t); if (t+0>8) print}'; date -u
```

```
reproduce_boran_2019.ipynb done 340 s
24 Traceback (most recent call last):
  File "/tmp/claude-1001/dev/runnb.py", line 31, in _main
    with contextlib.redirect_stdout(b): exec(compile(''.join(c['source']),f'cell{i}','exec'),__main__.__dict__)
                                        ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "cell24", line 10, in <module>
    return X
    
  File "executed/boran-2019/.venv/lib/python3.13/site-packages/pandas/core/ops/common.py", line 140, in new_method
    return method(self, other)
  File "executed/boran-2019/.venv/lib/python3.13/site-packages/pandas/core/arraylike.py", line 80, in __and__
    return self._logical_method(other, operator.and_)
           ~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^
  File "executed/boran-2019/.venv/lib/python3.13/site-packages/pandas/core/series.py", line 7383, in _logical_method
    res_values = ops.logical_op(lvalues, rvalues, op)
  File "executed/boran-2019/.venv/lib/python3.13/site-packages/pandas/core/ops/array_ops.py", line 441, in logical_op
    raise TypeError(
    ...<5 lines>...
    )
TypeError: Logical ops (and, or, xor) between Pandas objects and dtype-less sequences (e.g. list, tuple) are no longer supported. Wrap the object in a Series, Index, or np.array before operating instead.
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/dev/edit4.py <<'E'
import os
p='entries/boran-2019/sternberg.py'; s=open(p).read()
a=s.index("def cv_lambda("); b=s.index("def cumulative_ev(")
s=s[:a]+'''LAMBDAS = 1e-7 * 1.5 ** np.arange(26)      # the grid of the dPCA toolbox


def _cv_job(seed):
    trials, z, n_comp, lambdas = _DEC["cv"]
    rng = np.random.default_rng(seed)
    tr, te = [], []
    for ts, (m, sd) in zip(trials, z):
        a, b = [], []
        for x in ts:
            j = rng.integers(len(x))
            b.append(x[j])
            a.append((x.sum(0) - x[j]) / (len(x) - 1))
        tr.append((np.array(a) - m) / sd)
        te.append((np.array(b) - m) / sd)
    tr, te = np.array(tr), np.array(te)
    mu = tr.mean(axis=(1, 2), keepdims=True)
    T, E = tr - mu, (te - mu).reshape(len(te), -1)
    Mt = np.broadcast_to(T.mean(1, keepdims=True), T.shape).reshape(len(T), -1)
    marg = {"time": Mt, "set size": T.reshape(len(T), -1) - Mt}
    err = []
    for lam in lambdas:
        comps, _, tot = dpca(tr, 2 * n_comp, lam, per_marg=n_comp)
        e = 0.0
        for name, X in marg.items():
            F = np.array([c["encoder"] for c in comps if c["marg"] == name]).T
            W = np.array([c["decoder"] for c in comps if c["marg"] == name])
            e += np.sum((X - F @ (W @ E)) ** 2)
        err.append(e / tot)
    return err


def cv_lambda(trials, z, rng, n_rep=10, n_comp=25, lambdas=LAMBDAS, workers=4):
    """Cross-validated regularization of the dPCA toolbox (dpca_optimizeLambda; Kobak et al. 2016,
    Materials and methods, Regularization), for neurons not recorded together: one trial per neuron and set size
    is held out, dPCA is fitted to the average of the others, and lambda minimizes the error of
    reconstructing each marginalization of the training averages from the held-out trials. The
    toolbox's noise covariance term is left out. Lambda is relative to the norm of the data, so it can be
    found on thinned time points of the smoothed rates.
    trials: per neuron a list of 3 arrays (trials x times); z: per neuron (mean, SD). Returns the
    lambda, the grid and the mean error at each of its values."""
    from concurrent.futures import ProcessPoolExecutor
    import multiprocessing as mp
    _DEC["cv"] = (trials, z, n_comp, lambdas)
    with ProcessPoolExecutor(workers, mp_context=mp.get_context("fork")) as ex:
        m = np.mean(list(ex.map(_cv_job, [int(s) for s in rng.integers(0, 2 ** 31, n_rep)])), axis=0)
    return float(lambdas[np.argmin(m)]), lambdas, m


'''+s[b:]
a=s.index("def dpca_lambda("); b=s.index("def set_size_distances(")
s=s[:a]+'''def dpca_lambda(rates, rng, n_rep=10, lambdas=LAMBDAS):
    """`cv_lambda` on the rates thinned to every fifth 20 ms bin."""
    return cv_lambda([[r[s == v][:, 2::5] for v in (4, 6, 8)] for r, s, _, _ in rates], [(m, sd) for _, _, m, sd in rates],
                     rng, n_rep=n_rep, lambdas=lambdas)


'''+s[b:]
open(p,'w').write(s)
p=os.environ['TMPDIR']+'/dev/texts.py'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:50]); s=s.replace(a,b)
r('''        lam, lams, err = S.dpca_lambda([rates[i] for i in POPS["(a)"]], rng)
''','''        main = (kernel, scale) == ADOPTED[:2]
        lam, lams, err = S.dpca_lambda([rates[i] for i in POPS["(a)"]], rng, n_rep=10 if main else 4, lambdas=S.LAMBDAS if main else S.LAMBDAS[::5])
''')
r('''        if (kernel, scale) == ADOPTED[:2]:
            RATES = rates''','''        if main:
            RATES = rates''')
r('''cross-validated lambda {lam:.2g}, error''','''cross-validated lambda {lam:.2g} (largest of the grid {lams[-1]:.2g}), error''')
r('''cross-validated lambda (`sternberg.cv_lambda`), (b) none.''','''cross-validated lambda (`sternberg.cv_lambda`; its
grid of 26 values and 10 repetitions for the adopted reading, every fifth value and 4 repetitions for the
others), (b) none.''')
r('("SD 200 ms", "a", 200), ("SD 167 ms", "a", 60), ("SD 250 ms", "a", 60), ("FWHM 1000 ms", "a", 60), ("SD 200 ms", "b", 60)','("SD 200 ms", "a", 100), ("SD 167 ms", "a", 40), ("SD 250 ms", "a", 40), ("FWHM 1000 ms", "a", 40), ("SD 200 ms", "b", 40)')
r('LAM[ADOPTED[:2]], 60)','LAM[ADOPTED[:2]], 40)')
r('& [q == r for q in G.range]]','& np.array([q == r for q in G.range])]')
open(p,'w').write(s)
E
python3 $TMPDIR/dev/edit4.py && python3 $TMPDIR/dev/build.py; V=executed/boran-2019/.venv/bin/python; (timeout 1200 $V $TMPDIR/dev/runnb.py reproduce_boran_2019_plv.ipynb > $TMPDIR/dev/r2.log 2>&1 & timeout 1200 $V $TMPDIR/dev/runnb.py reproduce_boran_2019_dpca.ipynb > $TMPDIR/dev/r3.log 2>&1 & wait); cat $TMPDIR/dev/r[23].log; grep '^===' $TMPDIR/dev/reproduce_boran_2019_dpca.out; sed -n '/=== 7/,/=== 9/p;/=== 10/,$p' $TMPDIR/dev/reproduce_boran_2019_dpca.out; date -u
```

**Agent calls Bash**

```bash
cat $TMPDIR/dev/reproduce_boran_2019_plv.out
```

**Agent calls Bash**

```bash
sed -n '/=== 44/,/=== 51/p;/=== 53/,$p' $TMPDIR/dev/reproduce_boran_2019.out | cut -c1-1200 > $TMPDIR/dev/mainout.txt; wc $TMPDIR/dev/mainout.txt; head -c 29000 $TMPDIR/dev/mainout.txt
```

```
<persisted-output>
Output too large (34KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/314f728d-69a0-4b9a-b596-602e43f95af6/tool-results/bfsz5ffrg.txt

Preview (first 2KB):
reproduce_boran_2019_plv.ipynb done 52 s
reproduce_boran_2019_dpca.ipynb done 988 s
=== 1 ['setup'] 0s
=== 2 ['load'] 0s
=== 3 ['sanity'] 0s
=== 4 ['prep'] 2s
=== 6 ['sanity'] 0s
=== 7 ['prep'] 339s
=== 9 ['claim:fig4a-dpca-workload-separation'] 3s
=== 10 ['claim:fig4a-dpca-workload-separation'] 258s
=== 13 ['claim:fig4b-speed-lowest-maintenance', 'claim:fig4c-distance-largest-maintenance'] 384s
=== 17 ['claim:figs3d-hippocampus-loadings'] 0s
=== 7 ['prep'] 339s
SD 167 ms, z-score (a): cross-validated lambda 0.0025 (largest of the grid 0.0025), error at it 1.1342, at the smallest lambda 1.1690 (25 s)
SD 167 ms, z-score (b): cross-validated lambda 0.0025 (largest of the grid 0.0025), error at it 1.2753, at the smallest lambda 1.3181 (25 s)
SD 200 ms, z-score (a): cross-validated lambda 0.0025 (largest of the grid 0.0025), error at it 1.0281, at the smallest lambda 1.0708 (179 s)
[... 11 more lines not kept]
```

```
=== 1 ['setup'] 0s

=== 2 ['load'] 0s
37 assets read at version 0.250815.1108

=== 4 ['sanity'] 0s
label of contact 1 of every depth electrode:
subject
01    AHL Hipp, Left Hippocampus rHipp, rostral hipp...
02    AHL Hipp, Left Hippocampus cHipp, caudal hippo...
03    AHL Hipp, Left Hippocampus rHipp, rostral hipp...
04    AHL Hipp, Left Hippocampus cHipp, caudal hippo...
05    AHL Hipp, Left Hippocampus cHipp, caudal hippo...
06    AHL Hipp, Left Hippocampus rHipp, rostral hipp...
07    AHL Hipp, Left Hippocampus rHipp, rostral hipp...
08    AHL Hipp, Left Hippocampus rHipp, rostral hipp...
09    AHL Hipp, Left Hippocampus rHipp, rostral hipp...
named AH or PH: 32 ; tip labelled hippocampus: 36 ; labelled hippocampus but not named so: ['05 AL', '06 AR', '06 ECL', '07 ECL', '08 AR'] ; named so but labelled otherwise: ['02 AHR (FuG, Right Fusiform Gyrus A20rv, rostroventral area 20)']
channel set 'name' (named AH or PH, contacts 1 and 2): 31 channels (paper 34)
channel set 'name+' (named AH or PH, with subject 8 AHL from contacts 1 and 3): 32 channels (paper 34)
[... 197 more lines not kept]
```

```
1001  14757 119842 /tmp/claude-1001/dev/mainout.txt
=== 44 ['claim:fig3-probe-onset-not-movement'] 22s
regions (a), probe neurons b/unpaired (n = 97 of 97), window (a) 0 to 1 s: probe-aligned 7.26 +/- 5.79 Hz, button-aligned 6.76 +/- 6.29 Hz; paired t(96) = 1.01, P = 0.3283; button windows covered 0.55
regions (b), probe neurons b/unpaired (n = 95 of 95), window (a) 0 to 1 s: probe-aligned 7.22 +/- 5.72 Hz, button-aligned 6.66 +/- 6.14 Hz; paired t(94) = 1.11, P = 0.2639; button windows covered 0.55
regions (a), probe neurons b/unpaired (n = 97 of 97), window (b) -1 to 1 s: probe-aligned 7.26 +/- 5.79 Hz, button-aligned 8.29 +/- 6.54 Hz; paired t(96) = -2.52, P = 0.0140; button windows covered 0.75
regions (b), probe neurons b/unpaired (n = 95 of 95), window (b) -1 to 1 s: probe-aligned 7.22 +/- 5.72 Hz, button-aligned 8.21 +/- 6.42 Hz; paired t(94) = -2.40, P = 0.0150; button windows covered 0.75
regions (a), probe neurons a/paired (n = 97 of 97), window (a) 0 to 1 s: probe-aligned 7.72 +/- 5.91 Hz, button-aligned 6.04 +/- 5.61 Hz; paired t(96) = 5.07, P = 0.0005; button windows covered 0.59
regions (b), probe neurons a/paired (n = 97 of 97), window (a) 0 to 1 s: probe-aligned 7.72 +/- 5.91 Hz, button-aligned 6.04 +/- 5.61 Hz; paired t(96) = 5.07, P = 0.0005; button windows covered 0.59
regions (a), probe neurons a/paired (n = 97 of 97), window (b) -1 to 1 s: probe-aligned 7.72 +/- 5.91 Hz, button-aligned 7.29 +/- 5.92 Hz; paired t(96) = 2.16, P = 0.0390; button windows covered 0.77
regions (b), probe neurons a/paired (n = 97 of 97), window (b) -1 to 1 s: probe-aligned 7.72 +/- 5.91 Hz, button-aligned 7.29 +/- 5.92 Hz; paired t(96) = 2.16, P = 0.0340; button windows covered 0.77
regions (a), probe neurons a/unpaired (n = 93 of 93), window (a) 0 to 1 s: probe-aligned 7.75 +/- 5.95 Hz, button-aligned 6.05 +/- 5.67 Hz; paired t(92) = 4.95, P = 0.0005; button windows covered 0.59
regions (b), probe neurons a/unpaired (n = 93 of 93), window (a) 0 to 1 s: probe-aligned 7
[... 254 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n '/=== 62/,$p' $TMPDIR/dev/reproduce_boran_2019.out | grep -v '^$' | cut -c1-700 | head -c 28500; grep -n -i 'absence\|any reading\|under one reading\|assumed' docs/protocol.md | cut -c1-400 | head -30
```

```
=== 62 ['claim:fig6-plv-workload-eight-of-nine'] 7s
== trials correct, range (4, 30): subjects with higher PLV for set size 8: 5 of 9; median workload band limits 5.50 to 5.50 Hz, range 4.0 to 16.0 Hz
subject    pair         band  n8  n4  max_diff_in_band  counts workload_band
     01  PHL-O2  (4.0, 11.5)  55  61             0.299    True    (5.5, 5.5)
     02  PHR-F4 (13.0, 18.0)  75 120             0.090   False          None
     03  AHR-F4 (29.5, 30.0)  38  43             0.200   False          None
     04  AHR-O2   (4.0, 6.0)  24  36             0.144   False          None
     05  AHL-T5   (4.0, 8.0)  29  52             0.344    True    (4.0, 4.0)
     06 PHL-Fp1   (4.0, 5.0)  95 140             0.050   False          None
     07  AHR-O2   (4.0, 9.5)  54  66             0.304    True    (7.0, 7.5)
     08  PHL-Cz  (7.0, 17.0)  42  60             0.252    True  (14.5, 16.0)
     09  PHL-O1   (4.0, 8.0)  27  27             0.206    True    (4.5, 5.0)
== trials correct, range (1, 40): subjects with higher PLV for set size 8: 7 of 9; median workload band limits 8.50 to 11.50 Hz, range 1.0 to 33.0 Hz
subject    pair         band  n8  n4  max_diff_in_band  counts workload_band
     01  PHL-O2  (7.0, 12.0)  55  61             0.258    True   (8.5, 11.5)
     02  PHR-F4 (13.0, 17.0)  75 120             0.003   False          None
     03  AHR-F4 (29.5, 34.0)  38  43             0.303    True  (30.5, 31.0)
     04  PHR-O2   (1.0, 6.0)  24  36             0.344    True    (1.0, 1.0)
     05  PHR-F4 (29.5, 34.0)  29  52             0.169   False          None
     06 PHL-Fp1   (1.5, 5.0)  95 140             0.207    True    (2.5, 3.0)
[... 235 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n '/=== 73/,$p' $TMPDIR/dev/reproduce_boran_2019.out | grep -v '^$' | cut -c1-900 | head -c 29000
```

```
(Bash completed with no output)
```

**Agent calls Bash**

```bash
sed -n '/=== 13/,$p' $TMPDIR/dev/reproduce_boran_2019_dpca.out | cut -c1-420 | head -c 29000; sed -n '/=== 10/,/=== 13/p' $TMPDIR/dev/reproduce_boran_2019_dpca.out | cut -c1-330
```

```
<persisted-output>
Output too large (30.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/314f728d-69a0-4b9a-b596-602e43f95af6/tool-results/bxw70ji9o.txt

Preview (first 2KB):
=== 13 ['claim:fig4b-speed-lowest-maintenance', 'claim:fig4c-distance-largest-maintenance'] 384s
== SD 200 ms, z-score (a), lambda cross-validated, regions (a)
  200 runs, speed: fixation 0.453, fixation, kernel inside 0.525, encoding 0.821, maintenance 0.634, retrieval_a 1.206, retrieval_b 0.911
     maintenance against fixation t = 24.0, P = 0.0005; fixation, kernel inside t = 13.8, P = 0.0005; encoding t = -22.0, P = 0.0005; retrieval_a t = -41.4, P = 0.0005; retrieval_b t = -28.3, P = 0.0005; lowest fixation (a), fixation (b); highest retrieval_a (a), retrieval_b (b)
  200 runs, distance: fixation 4.233, fixation, kernel inside 4.380, encoding 7.313, maintenance 7.566, retrieval_a 5.711, retrieval_b 5.868
     maintenance against fixation t = 28.5, P = 0.0005; fixation, kernel inside t = 26.9, P = 0.0005; encoding t = 2.1, P = 0.0345; retrieval_a t = 15.3, P = 0.0005; retrieval_b t = 14.7, P = 0.0005; lowest fixation (a), fixation (b); highest maintenance (a), maintenance (b)
  2000 runs, speed: fixation 0.449, fixation, kernel inside 0.520, encoding 0.823, maintenance 0.629, retrieval_a 1.204, retrieval_b 0.907
     maintenance against fixation t = 77.4, P = 0.0005; fixation, kernel inside t = 44.7, P = 0.0005; encoding t = -72.9, P = 0.0005; retrieval_a t = -135.6, P = 0.0005; retrieval_b t = -92.3, P = 0.0005; lowest fixation (a), fixation (b); highest retrieval_a (a), retrieval_b (b)
  2000 runs, distance: fixation 4.255, fixation, kernel inside 4.419, encoding 7.345, maintenance 7.544, retrieval_a 5.642, retrieval_b 5.795
     maintenance against fixation t = 91.1, P = 0.0005; fixation, kernel inside t = 85.7, P = 0.0005; encoding t = 5.5, P = 0.0005; retrieval_a t = 50.8, P = 0.0005; retrieval_b t = 49.5, P = 0.0005; lowest fi
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
cd  V=executed/boran-2019/.venv/bin/python; timeout 2100 $V $TMPDIR/dev/runnb.py reproduce_boran_2019_decoding.ipynb; cat $TMPDIR/dev/reproduce_boran_2019_decoding.out; date -u
```

```
reproduce_boran_2019_decoding.ipynb done 1602 s
=== 1 ['setup'] 0s

=== 2 ['load'] 0s
37 assets read at version 0.250815.1108 ; G-Node contacts 502

=== 3 ['sanity'] 0s
tip contacts flagged as manually entered in the G-Node deposit:
subject label                                     gin_location
     01  PHL1 Hipp, Left Hippocampus cHipp, caudal hippocampus
     05  PHR1                          Hipp, Right Hippocampus
     07  PHL1 Hipp, Left Hippocampus cHipp, caudal hippocampus
     09  PHL1 Hipp, Left Hippocampus cHipp, caudal hippocampus
their location in the dandiset: {'01 PHL1': 'Hipp, Left Hippocampus cHipp, caudal hippocampus', '05 PHR1': 'Hipp, Right Hippocampus', '07 PHL1': 'Hipp, Left Hippocampus cHipp, caudal hippocampus', '09 PHL1': 'Hipp, Left Hippocampus cHipp, caudal hippocampus'}

=== 4 ['prep'] 2s
1487 units; regions (a) {'hippocampus': 640, 'entorhinal': 421, 'amygdala': 398, 'other': 28} ; (b) {'hippocampus': 615, 'entorhinal': 421, 'amygdala': 398, 'other': 28, 'no Brainnetome label': 25} ; variant, fusiform tip read as entorhinal {'hippocampus': 640, 'entorhinal': 449, 'amygdala': 398}

=== 6 ['prep'] 9s
maintenance neurons (paired, unpaired) by region, reading (a):
[... 93 more lines not kept]
```

**Agent**

Every notebook now runs. The full entry run takes about 70 minutes, so I'm writing the conclusions, README and record first. I just need the few outputs I haven't read yet.

**Agent calls Bash**

```bash
cd $TMPDIR/dev; O=reproduce_boran_2019.out; sed -n '/=== 74/,$p' $O | tail -n +26 | grep -v '^$' | sed 's/np.float64(\([^)]*\))/\1/g' | cut -c1-620; echo; grep -A6 'regions region_fug' $O | sed -n '1,200p' | cut -c1-200
```

```
04 AHR: significant increases []
   05 AHL: significant increases [(8.0, 13.0, 24.4, 0.026973026973026972)]
   06 PHL: significant increases []
   07 AHR: significant increases []
   08 PHL: significant increases []
   09 PHL: significant increases []
=== 77 ['claim:fig5-subject1-neurons-workload'] 0s
maintenance neurons paired, regions region_atlas: 30 in subject 1 hippocampus, 14 with > 100 spikes in both periods; (a) trials (n = 70, 25 of set size 8): significant positive clusters [(-4.67, -1.57, 508.8, 0.000999000999000999)]; in encoding True, in maintenance True
maintenance neurons paired, regions region_atlas: 30 in subject 1 hippocampus, 14 with > 100 spikes in both periods; (b) neuron-trials (n = 490, 175 of set size 8): significant positive clusters [(-4.75, -1.29, 638.8, 0.000999000999000999), (-0.87, -0.25, 99.2, 0.01998001998001998)]; in encoding True, in maintenance True
maintenance neurons paired, regions region_atlas_b: 30 in subject 1 hippocampus, 14 with > 100 spikes in both periods; (a) trials (n = 70, 25 of set size 8): significant positive clusters [(-4.67, -1.57, 508.8, 0.000999000999000999)]; in encoding True, in maintenance True
maintenance neurons paired, regions region_atlas_b: 30 in subject 1 hippocampus, 14 with > 100 spikes in both periods; (b) neuron-trials (n = 490, 175 of set size 8): significant positive clusters [(-4.75, -1.29, 638.8, 0.000999000999000999), (-0.87, -0.25, 99.2, 0.012987012987012988)]; in encoding True, in maintenance True
maintenance neurons paired, regions region_bundle: 30 in subject 1 hippocampus, 14 with > 100 spikes in both periods; (a) trials (n = 70, 25 of set size 8): significant positive clusters [(-4.67, -1.57, 508.8, 0.000999000999000999)]; in encoding True, in maintenance True
maintenance neurons paired, regions region_bundle: 30 in subject 1 hippocampus, 14 with > 100 spikes in both periods; (b) neuron-trials (n = 490, 175 of set size 8): significant positive clusters [(-4.75, -1.29, 638.8, 0.00099900099
[... 134 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; O=reproduce_boran_2019_dpca.out; sed -n '/=== 13/,/=== 17/p' $O | grep -v '^     maint' | cut -c1-260; grep '     maint' $O | awk 'NR%4==2||NR%4==0' | cut -c1-330;  sed -n '/=== 17/,$p' $O | cut -c1-330; sed -n '/=== 10/,/=== 13/p' $O | cut -c1-420; grep -n "'fig2b\|region_atlas:\|maintenance neurons from the unp.*a_ttest.*atlas$" reproduce_boran_2019.out | head; date -u
```

```
<persisted-output>
Output too large (29.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/314f728d-69a0-4b9a-b596-602e43f95af6/tool-results/bpfnmh0sf.txt

Preview (first 2KB):
=== 13 ['claim:fig4b-speed-lowest-maintenance', 'claim:fig4c-distance-largest-maintenance'] 384s
== SD 200 ms, z-score (a), lambda cross-validated, regions (a)
  200 runs, speed: fixation 0.453, fixation, kernel inside 0.525, encoding 0.821, maintenance 0.634, retrieval_a 1.206, retrieval_b 0.911
  200 runs, distance: fixation 4.233, fixation, kernel inside 4.380, encoding 7.313, maintenance 7.566, retrieval_a 5.711, retrieval_b 5.868
  2000 runs, speed: fixation 0.449, fixation, kernel inside 0.520, encoding 0.823, maintenance 0.629, retrieval_a 1.204, retrieval_b 0.907
  2000 runs, distance: fixation 4.255, fixation, kernel inside 4.419, encoding 7.345, maintenance 7.544, retrieval_a 5.642, retrieval_b 5.795
== SD 167 ms, z-score (a), lambda cross-validated, regions (a)
  200 runs, speed: fixation 0.520, fixation, kernel inside 0.560, encoding 0.935, maintenance 0.751, retrieval_a 1.417, retrieval_b 1.063
  200 runs, distance: fixation 4.160, fixation, kernel inside 4.355, encoding 7.457, maintenance 7.601, retrieval_a 5.718, retrieval_b 5.825
  2000 runs, speed: fixation 0.525, fixation, kernel inside 0.566, encoding 0.936, maintenance 0.755, retrieval_a 1.417, retrieval_b 1.063
  2000 runs, distance: fixation 4.163, fixation, kernel inside 4.327, encoding 7.475, maintenance 7.661, retrieval_a 5.736, retrieval_b 5.833
== SD 250 ms, z-score (a), lambda cross-validated, regions (a)
  200 runs, speed: fixation 0.419, fixation, kernel inside 0.514, encoding 0.743, maintenance 0.557, retrieval_a 1.032, retrieval_b 0.788
  200 runs, distance: fixation 4.487, fixation, kernel inside 4.629, encoding 7.144, maintenance 7.389, retrieval_a 5.552, retrieval_b 5.771
  2000 runs, speed: fixation 0.421, fixation, kernel inside 0.517, encoding 0.739
[... 4 more lines not kept]
```

**Agent calls Bash**

```bash
f=$(ls -t /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/314f728d-69a0-4b9a-b596-602e43f95af6/tool-results/*.txt | head -1); sed -n '/== FWHM/,/=== 17/p' $f | cut -c1-235; grep '^     maint' $f | sed 's/retrieval_a t/RA t/' | cut -c25-330 | sed -n '1,40p' | cut -c1-240 | grep -n '' | awk -F: '{print}' | head -32
```

```
== FWHM 1000 ms, z-score (a), lambda cross-validated, regions (a)
  200 runs, speed: fixation 0.262, fixation, kernel inside 0.352, encoding 0.442, maintenance 0.330, retrieval_a 0.558, retrieval_b 0.444
  200 runs, distance: fixation 5.260, fixation, kernel inside 5.266, encoding 6.600, maintenance 6.910, retrieval_a 5.280, retrieval_b 5.628
  2000 runs, speed: fixation 0.262, fixation, kernel inside 0.352, encoding 0.442, maintenance 0.334, retrieval_a 0.560, retrieval_b 0.446
  2000 runs, distance: fixation 5.265, fixation, kernel inside 5.268, encoding 6.595, maintenance 6.986, retrieval_a 5.333, retrieval_b 5.660
== SD 200 ms, z-score (b), lambda cross-validated, regions (a)
  200 runs, speed: fixation 2.340, fixation, kernel inside 2.723, encoding 2.669, maintenance 2.037, retrieval_a 3.343, retrieval_b 2.777
  200 runs, distance: fixation 29.157, fixation, kernel inside 27.219, encoding 28.064, maintenance 26.254, retrieval_a 23.101, retrieval_b 25.180
  2000 runs, speed: fixation 2.331, fixation, kernel inside 2.719, encoding 2.683, maintenance 2.042, retrieval_a 3.364, retrieval_b 2.795
  2000 runs, distance: fixation 28.977, fixation, kernel inside 27.050, encoding 28.020, maintenance 26.133, retrieval_a 22.835, retrieval_b 25.048
== SD 200 ms, z-score (a), lambda none, regions (a)
  200 runs, speed: fixation 0.454, fixation, kernel inside 0.524, encoding 0.818, maintenance 0.632, retrieval_a 1.222, retrieval_b 0.919
  200 runs, distance: fixation 4.356, fixation, kernel inside 4.484, encoding 7.376, maintenance 7.519, retrieval_a 5.696, retrieval_b 5.843
  2000 runs, speed: fixation 0.451, fixation, kernel inside 0.524, encoding 0.821, maintenance 0.629, retrieval_a 1.211, retrieval_b 0.913
  2000 runs, distance: fixation 4.297, fixation, kernel inside 4.458, encoding 7.338, maintenance 7.546, retrieval_a 5.654, retrieval_b 5.808
== SD 200 ms, z-score (a), lambda cross-validated, regions (b)
  200 runs, speed: fixation 0.449, fixation, kernel inside 0.519
[... 26 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '/=== 17/,$p' $TMPDIR/dev/reproduce_boran_2019_dpca.out | sed 's/hippocampus/H/g;s/entorhinal/E/g;s/amygdala/A/g' | cut -c1-260; sed -n '/=== 10/,/=== 13/p' $TMPDIR/dev/reproduce_boran_2019_dpca.out | cut -c1-430
```

```
=== 17 ['claim:figs3d-H-loadings'] 0s
SD 200 ms, regions (a), (a) dPC2 [set size], absolute: H above E at 200 of 200 ranks (Wilcoxon P = 1.4e-34), above A at 200; highest at ranks 1 to 3: ['H', 'H', 'H']
SD 200 ms, regions (a), (a) dPC2 [set size], signed: H above E at 200 of 200 ranks (Wilcoxon P = 1.4e-34), above A at 200; highest at ranks 1 to 3: ['H', 'H', 'H']
SD 200 ms, regions (a), (a) dPC2 [set size], signed, component flipped: H above E at 200 of 200 ranks (Wilcoxon P = 1.4e-34), above A at 200; highest at ranks 1 to 3: ['H', 'H', 'H']
SD 200 ms, regions (a), (b) dPC3 [time], absolute: H above E at 158 of 200 ranks (Wilcoxon P = 3.2e-14), above A at 200; highest at ranks 1 to 3: ['H', 'E', 'E']
SD 200 ms, regions (a), (b) dPC3 [time], signed: H above E at 116 of 200 ranks (Wilcoxon P = 4.5e-06), above A at 200; highest at ranks 1 to 3: ['H', 'H', 'H']
SD 200 ms, regions (a), (b) dPC3 [time], signed, component flipped: H above E at 184 of 200 ranks (Wilcoxon P = 1.8e-21), above A at 200; highest at ranks 1 to 3: ['H', 'E', 'E']
SD 200 ms, regions (a), set-size component 1 (dPC2) [set size], absolute: H above E at 200 of 200 ranks (Wilcoxon P = 1.4e-34), above A at 200; highest at ranks 1 to 3: ['H', 'H', 'H']
SD 200 ms, regions (a), set-size component 1 (dPC2) [set size], signed: H above E at 200 of 200 ranks (Wilcoxon P = 1.4e-34), above A at 200; highest at ranks 1 to 3: ['H', 'H', 'H']
SD 200 ms, regions (a), set-size component 1 (dPC2) [set size], signed, component flipped: H above E at 200 of 200 ranks (Wilcoxon P = 1.4e-34), above A at 200; highest at ranks 1 to 3: ['H', 'H', 'H']
SD 200 ms, regions (a), set-size component 2 (dPC6) [set size], absolute: H above E at 200 of 200 ranks (Wilcoxon P = 1.4e-34), above A at 200; highest at ranks 1 to 3: ['H', 'H', 'H']
SD 200 ms, regions (a), set-size component 2 (dPC6) [set size], signed: H above E at 200 of 200 ranks (Wilcoxon P = 1.4e-34), above A at 200; highest at ranks 1 to 3: ['H', 'H', 'H']
SD 200 ms,
[... 70 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat entries/boran-2019/README.md; cat questions/boran-2019.yaml | head -60; sed -n 130,150p docs/protocol.md; sed -n 460,480p docs/protocol.md; python3 - <<'E'
import yaml
a=yaml.safe_load(open('attempts/boran-2019-01.yaml')); print([k for k in a]); 
for o in a['outcomes']:
    if o['claim'] in('fig4a-dpca-workload-separation','fig6-power-unchanged-individual-band','fig6-plv-all-subjects','sfc-maintenance-over-encoding','neurons-recorded','fig4f-retrieval-decodes-response'): print(yaml.dump(o,width=200,sort_keys=False))
for k in a:
    if k not in('outcomes',): print(k,yaml.dump(a[k],width=200,sort_keys=False)[:7000])
b=yaml.safe_load(open('attempts/boran-2022-01.yaml')); v=b['verifications'][0]; v['results']=v['results'][:3]; print(yaml.dump(v,width=200,sort_keys=False))
E
```

```
# Boran, Fedele, Klaver, Hilfiker, Stieglitz, Grunwald & Sarnthein (2019) from dandiset 000574

Tests the findings of [Boran et al. (2019)](https://doi.org/10.1126/sciadv.aav3687) on
[DANDI:000574](https://dandiarchive.org/dandiset/000574/0.250815.1108), which holds the trials,
sorted units, scalp EEG, macroelectrode iEEG and microwire LFP of nine epilepsy patients doing a
modified Sternberg task (37 sessions, 8 s stored per trial).

| Claim | Outcome |
|---|---|
| Behavior: accuracy by set size, capacity, RT and workload, RT of errors (4 claims) | Reproduced |
| Electrode labels match the G-Node deposit (link) | Reproduced |
| 1526 neurons, 676 / 449 / 401 by region | Not reproduced |
| Spike sorting quality | Partially reproduced |
| Hippocampal maintenance neurons (Fig. 2B) and their load dependence (Fig. 2C) | Reproduced |
| Entorhinal probe neurons (Fig. 3E); probe-aligned peaks above button-aligned | Reproduced |
| Few probe neurons task specific | Partially reproduced |
| dPCA variance and set-size angles (Fig. 4A) | Not reproduced |
| Speed lowest in maintenance (Fig. 4B) | Partially reproduced |
| Distance largest in maintenance (Fig. 4C); hippocampal loadings (fig. S3d) | Reproduced |
| Encoding decodes later correctness (Fig. 4D) | Not reproduced |
[... 331 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/dev/zb.py <<'E'
from common import *
pop=[u for u in units if u['reg']!='other']; rng=np.random.default_rng(1)
for k in ('SD 167 ms','SD 250 ms','FWHM 1000 ms'):
    X=S.dpca_input(S.dpca_rates(pop,k,'b')); R=S.dpca_repeat('subsampled',X,None,.0025251,300,rng); print(k,R.mean().round(3).to_dict(),flush=True)
E
timeout 300 executed/boran-2019/.venv/bin/python $TMPDIR/dev/zb.py
cat > $TMPDIR/dev/edit5.py <<'E'
import os
p=os.environ['TMPDIR']+'/dev/texts.py'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:50]); s=s.replace(a,b)
r('''for z in (True, False):
    for regcol, r in [("region_atlas", x) for x in REG + ["all"]] + [("region_atlas_b", "hippocampus"), ("region_atlas_b", "all"),
                                                                     ("region_fug", "entorhinal"), ("region_fug", "all")]:''','''MAIN4F = [("region_atlas", x) for x in REG + ["all"]]
MORE4F = [("region_atlas_b", "hippocampus"), ("region_atlas_b", "all"), ("region_fug", "entorhinal"), ("region_fug", "all")]
for z, pops in ((True, MAIN4F + MORE4F), (False, MAIN4F)):
    for regcol, r in pops:''')
r('Every population is run\\nwith and without the z-score, 500' if False else 'def show(name, used, sm, runs):\n    print(f"{name}: {len(used)} neurons, {runs[0]} and {runs[1]} null runs;", {k: round(v, 4) for k, v in sm.items()})','def show(name, used, sm, runs):\n    print(f"{name}: {len(used)} neurons, {runs[0]} and {runs[1]} null runs;", {k: round(float(v), 4) for k, v in sm.items()})')
r('''("SD 200 ms", "a", "cross-validated", "fusiform as entorhinal")]:''','''("SD 200 ms", "a", "cross-validated", "fusiform as entorhinal"),
                                ("SD 167 ms", "b", "cross-validated", "(a)"), ("SD 250 ms", "b", "cross-validated", "(a)"), ("FWHM 1000 ms", "b", "cross-validated", "(a)")]:''')
r('''print(TIPS.groupby("subject").apply(lambda g: "; ".join(f"{b} {t}" for b, t in zip(g.electrode, g.tip))).to_string())''','''for sid, g in TIPS.groupby("subject"):
    print(" ", sid, "; ".join(f"{b}: {t}" for b, t in zip(g.electrode, g.tip)))''')
r('''EEG_SUBS=[(''','''EEG_SUBS=[('round(mss, 1), p))','round(float(mss), 1), round(float(p), 4)))'),(''')
open(p,'w').write(s)
p=os.environ['TMPDIR']+'/dev/build.py'; s=open(p).read()
r("Every population is run\\nwith and without the z-score, 500 runs","The z-score is on (a) or off (b)\\nfor the populations of region reading (a), and on for the others; 500 runs")
open(p,'w').write(s)
E
python3 $TMPDIR/dev/edit5.py; date -u
```

```
SD 167 ms {'V_fixation': 2.602, 'D_fixation': 27.508, 'V_fixation, kernel inside': 2.914, 'D_fixation, kernel inside': 25.655, 'V_encoding': 2.888, 'D_encoding': 26.873, 'V_maintenance': 2.252, 'D_maintenance': 24.818, 'V_retrieval_a': 3.714, 'D_retrieval_a': 21.67, 'V_retrieval_b': 3.075, 'D_retrieval_b': 23.519}
SD 250 ms {'V_fixation': 2.242, 'D_fixation': 31.079, 'V_fixation, kernel inside': 2.688, 'D_fixation, kernel inside': 28.91, 'V_encoding': 2.587, 'D_encoding': 29.591, 'V_maintenance': 2.008, 'D_maintenance': 27.748, 'V_retrieval_a': 3.118, 'D_retrieval_a': 24.439, 'V_retrieval_b': 2.639, 'D_retrieval_b': 26.735}
FWHM 1000 ms {'V_fixation': 1.559, 'D_fixation': 39.308, 'V_fixation, kernel inside': 1.945, 'D_fixation, kernel inside': 37.004, 'V_encoding': 1.933, 'D_encoding': 35.838, 'V_maintenance': 1.617, 'D_maintenance': 35.372, 'V_retrieval_a': 2.255, 'D_retrieval_a': 31.793, 'V_retrieval_b': 1.95, 'D_retrieval_b': 35.054}
Mon Dec 28 05:32:10 UTC 2026
```

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/dev/concl.py <<'E'
C={}
C['neurons-recorded']='''Partially reproduced.** The per-session mean holds: 51.3 +/- 35.6 over the 29 sessions with units (paper 51 +/- 35; 40.2 over all 37 sessions). The exact counts do not: the dandiset holds 1487 units (paper 1526), by reading (a) 640 hippocampal, 421 entorhinal and 398 amygdalar (paper 676, 449 and 401) with 28 under fusiform gyrus, and by reading (b) 615 hippocampal, with 25 units without a deposited Brainnetome label. The electrode name gives 446, 456 and 585. The gap is explained by the G-Node deposit: its file of subject 6 session 3 holds 39 sorted units (36 on hippocampal tips, 3 on an amygdalar one) that the dandiset lacks, and no other session without units has any there. With them, and with the 28 fusiform units counted as entorhinal, the counts are the paper's exactly (1526; 676, 449 and 401), and the mean over 30 sessions is 50.9. The outcome is judged on the dandiset's own units.'''
C['fig2b']='''Reproduced.** With reading (a) of the regions and the paired test, 128 of 640 hippocampal neurons (20.0%, paper 20.6 +/- 2.06) are maintenance neurons, against 9.98% in entorhinal cortex and 5.78% in amygdala; chi-square 45.55 (paper 47.30 +/- 4.73), P = 1.5e-11; each area exceeds its scrambled null (P = 0.001 with 1000 repetitions, 0.002 with 499). Reading (b) gives 126 of 615 (20.5%) and chi-square 47.93, also within both tolerances. Counting the fusiform units as entorhinal gives chi-square 44.57 (paired). The unpaired test and the electrode-name regions give 19.2 to 22.2% in hippocampus and chi-square 40.8 to 45.0.'''
C['fig2c']='''Reproduced under the criterion.** With the unpaired selection and reading (a), 22 hippocampal maintenance neurons are load dependent (paper 21 +/- 2.1), above the null (P = 0.001), and neither entorhinal cortex (P = 0.32) nor amygdala (P = 0.12) is significant; their percentage, 17.9% of 123, is outside the 15 +/- 1.5% tolerance, which the criterion does not judge. With the paired selection, 20 of 128 (15.6%) are within both tolerances but amygdala is also significant (3 of 23, P = 0.031), which is partial under the criterion. Reading (b) of the regions changes only the hippocampal neurons: 22 of 122 load dependent with the unpaired selection (P = 0.001) and 20 of 126 with the paired one, with the same entorhinal and amygdala results, so the outcome is the same. With the fusiform units counted as entorhinal, entorhinal cortex stays without significance (P = 0.20 to 0.45).'''
C['fig3e']='''Reproduced under the criterion with window (b) and the unpaired test.** With window (b), the probe to the press, entorhinal cortex has the highest percentage (44 of 421, 10.5%; paper 41 +/- 4.1), the chi-square against the other areas is 13.79 (P = 0.0002) and every area exceeds its null (P = 0.002). The chi-square value is outside its tolerance (23.16 +/- 2.32), which the criterion does not judge. Window (a) gives 46 to 48 entorhinal probe neurons with chi-square 20.55 to 21.54; window (c) puts entorhinal cortex below amygdala. Reading (b) of the regions changes only the hippocampal counts (615 neurons); with window (b) and the unpaired test the chi-square is 14.11 (P = 0.00017). With the 28 fusiform units counted as entorhinal, windows (a) and (b) give 56 to 63 entorhinal probe neurons, above the tolerance, and window (c) with the paired test gives 45 of 449 (10.0%), the highest of the three areas, with chi-square 6.86 (P = 0.009), which also meets the criterion.'''
C['fig3-probe-onset']='''Reproduced under one reading.** With the probe neurons of fig3e window (a), paired test (97 neurons), peaks in 0 to 1 s after the event are 7.72 +/- 5.91 Hz probe-aligned against 6.04 +/- 5.61 Hz button-aligned (paper 5.47 and 4.28, both within tolerance), paired t(96) = 5.07, P = 0.0005. With the probe neurons of the fig3e reading that met its criterion (window (b), unpaired), the difference is not significant (7.26 against 6.76 Hz, P = 0.33), and with -1 to +1 s windows the button-aligned peak is the higher in four of the six readings. Reading (b) of the regions leaves out at most five probe neurons and gives the same pattern. The selection uses the firing the peaks measure. With neurons selected on half of the trials and measured on the other half, the probe-aligned peak stays the higher for all four selections (window (a) 7.49 against 5.99 Hz, paired, P = 0.0005; window (b) 7.65 against 6.58 Hz, unpaired, P = 0.0135), so the selection does not make the difference by itself. For window (b) one of the two halves alone is not significant. The stored trials cover 55 to 59% of the button-aligned windows.'''
C['fig6-plv']='''Partially reproduced, resting on an assumption.** All nine subjects have a significant hippocampal-scalp pair under every reading, but the median band limits are 4.0 to 9.5 Hz (correct trials, 4 to 30 Hz), 7.0 to 17.0, 5.5 to 18.0 and 7.0 to 18.0 Hz under the other readings, none within the paper's 6.0 +/- 0.6 to 11.5 +/- 1.15 Hz. The first part is weak evidence: the threshold is per bin, and with permuted trials 83 to 94% of pairs also have a significant bin (`reproduce_boran_2019_plv.ipynb`). Several maximal pairs lie at 29 to 38 Hz, outside the theta-alpha range.'''
C['tables1']='''Not reproduced, resting on an assumption.** No subject matches table S1 on scalp electrode, hemisphere and maximal PLV together under any reading; the electrode matches in at most 1 subject, the hemisphere in 4 to 6, and the PLV within 10% in 2 to 3. With the PLV the Methods define, values are in the paper's range (0.47 to 0.88). The per-taper PLV and the paper's own pairs are in `reproduce_boran_2019_plv.ipynb`.'''
C['workload']='''Partially reproduced, resting on an assumption.** With all trials and 1 to 40 Hz, eight of nine subjects have a higher set size 8 PLV in their individual band, as the paper says, but the workload bands (median 10.25 to 11.0 Hz, range 1.5 to 34.0 Hz) differ from the paper's (7.8 to 10 Hz, 5.5 to 16.5 Hz). Under the other readings 5 to 7 subjects count. Two to four subjects would count by chance (`reproduce_boran_2019_plv.ipynb`).'''
C['encoding']='''Not reproduced, resting on an assumption.** Maintenance PLV exceeds encoding PLV in the individual band in 3 to 6 of nine subjects under the readings (paper eight; 4 under the adopted one, correct trials, 4 to 30 Hz, set size 8). Two to three subjects would pass by chance (`reproduce_boran_2019_plv.ipynb`).'''
C['power']='''Not reproduced, resting on an assumption.** Under the adopted reading (correct trials, 4 to 30 Hz), 4 of nine subjects show no EEG power difference (five needed) and 6 no iEEG difference. With 1 to 40 Hz the counts are 6 and 7, which would reproduce the claim; with all trials 4 and 5. The claim is one of absence, judged on one test, so the reading that passes is not taken in place of the adopted one.'''
C['eeg']='''Partially reproduced.** In subject 1, set size 8 power exceeds set size 4 at Pz (cluster 8.5 to 14.5 Hz, P = 0.002) and Fz (8 to 14 Hz, P = 0.002), as the paper shows, under every reading. But another subject shows an increase too: at the scalp electrodes of table S1, subject 2 at F3 (4 to 19.5 Hz, P = 0.001) under every reading, and with 1 to 40 Hz also subject 7 at O1 (1 to 6 Hz). Table S1's decrease for subject 9 is found (4.5 to 7.5 Hz, P = 0.013). At the maximal-PLV electrodes of this attempt, 2 to 4 subjects show an increase.'''
C['hipp-power']='''Reproduced.** In subject 1 the left posterior hippocampal channel (PHL, the hippocampal channel of the maximal pair) has higher fixation-normalized power for set size 8 in 7.5 to 9.5 Hz (P = 0.033, correct trials, 4 to 30 Hz) and 7.5 to 10 Hz with all trials (P = 0.010). With correct trials and 1 to 40 Hz the P of the same cluster is 0.061 and, in a second run, 0.046. Without normalization it is significant only with all trials and 4 to 30 Hz (P = 0.047).'''
C['neurons-workload']='''Partially reproduced.** Subject 1 has 14 hippocampal maintenance neurons with more than 100 spikes in both periods (15 with the unpaired selection; paper 5, tolerance 0). Their rate is higher for set size 8 in a cluster from -4.67 to -1.57 s, which spans encoding and maintenance (P = 0.001), under every reading. Reading (b) of the regions selects the same neurons, since subject 1 has no units on its manually labelled tip contact.'''
C['plv-pz']='''Partially reproduced, resting on an assumption.** The maximal pair of subject 1 is the left hippocampal channel PHL with O2 (PLV 0.741 at 9 Hz), not Pz, which is second (mean alpha PLV 0.626 against 0.635). For PHL with Pz, maintenance PLV exceeds encoding in 8 to 11.5 Hz, the set size 8 PLV exceeds set size 4 in 8.5 to 10 Hz, the highest alpha PLV is at occipitoparietal sites (O2, Pz, O1, T6), and the PLV to Fz is higher for set size 8 in 9.5 to 10.5 Hz. With per-taper PLV (`reproduce_boran_2019_plv.ipynb`) the maximal pair is PHL with Pz at 10.5 Hz, as in table S1, but the Fz part fails, so that reading is partial too.'''
C['gradient']='''Not reproduced, resting on an assumption.** The dataset gives 31 hippocampal channels (paper 34). PLV rises toward posterior sites (slope 0.0064 per mm), but R2 = 0.045 (paper 0.118) and permutation P = 0.26; posterior sites are higher than anterior ones without significance (0.501 against 0.385, P = 0.14). No reading is significant, here or in `reproduce_boran_2019_plv.ipynb` with 32 or 36 channels.'''
C['leftright']='''Reproduced.** Left and right hippocampal channels do not differ (0.464 against 0.431, P = 0.65, correct trials, 4 to 30 Hz; P = 0.31 to 0.78 under the other readings).'''
C['soz']='''Reproduced, resting on an assumption.** No reading of the claims file finds a difference between SOZ and non-SOZ channels (differences -0.134 to +0.056, P = 0.13 to 0.95). The nine-pair readings compare 4 with 5 channels and can find only large differences. With per-taper PLV the outcome would change: some tests find a difference (`reproduce_boran_2019_plv.ipynb`).'''
C['fig4e']='''Reproduced.** Hippocampal neurons decode workload during maintenance at a median of 80.5% (paper 80 +/- 8), above the scrambled null (500 runs and 500 null runs, P = 0.002, Bonferroni 0.024); entorhinal (62.7%) and amygdala (59.5%) are not significant after correction (0.48 and 1). Reading (b) of the regions gives 80.7% in hippocampus (Bonferroni 0.024). With the fusiform units counted as entorhinal, entorhinal cortex gives 64.5% (corrected 0.34). The electrode-name regions give 81.8% for hippocampus; the variants give 71.1% (Gaussian window), 81.4% (no normalization) and 78.8% (1:2 classes).'''
C['fig4d']='''Not reproduced.** During encoding of set size 6 and 8 trials, hippocampal neurons (201 from the 10 sessions with at least five errors) decode later correctness at 52.9% (paper 80 +/- 8), at the level of the scrambled null (P = 0.45); no area, no reading of the regions and no variant is above chance.'''
C['loso']='''Reproduced.** Leaving out the hippocampal units of one subject gives medians from 71.6% (without subject 1) to 81.4% under reading (a) of the regions and 71.8 to 82.3% under reading (b), inside the widened range 63.9 to 89.1%.'''
C['carry']='''Reproduced.** The 128 hippocampal maintenance neurons alone decode workload at 81.4%, 0.9 points from all hippocampal neurons (80.5%) and above their null (corrected P = 0.024); the other 512 hippocampal neurons give 71.8% (paper 71 +/- 7.1), below all neurons. The unpaired selection gives 81.8% and 70.9%, and reading (b) of the regions 81.4% and 71.4% (paired).'''
C['6v8']='''Reproduced.** Set size 6 against 8 is decoded from hippocampal neurons at 57.3%, not above the scrambled null (P = 0.16); under reading (b) of the regions 56.4% (P = 0.18).'''
C['fig4f']='''Not reproduced.** In the 500 ms before the press, all neurons decode IN against OUT at 80% (paper 90 +/- 9, one point below the tolerance) with 500 runs and 500 null runs, uncorrected P = 0.016 and corrected P = 0.19. No single area is significant even uncorrected (hippocampus 70%, P = 0.10; entorhinal 65%, P = 0.22; amygdala 65%, P = 0.17). Without the z-score the populations give 50, 65, 65 and, for all neurons, 60%. Reading (b) of the regions and the fusiform units as entorhinal give the same picture. Only trials whose press falls within the 2 s stored after the probe can be used.'''
C['fig4a']='''Not reproduced.** With the adopted kernel (SD 200 ms), the first three dPCs explain 34.4% (paper 44.7 +/- 4.47) and the first 15 explain 67.9% (79 +/- 7.9) with the fixation-SD z-score; 20.1% and 56.0% with the other. The kernel's width decides these numbers: from SD 167 ms to a full width at half maximum of 1000 ms they run from 31.6 and 63.0% to 49.8 and 88.9%, and the paper's pair lies between the last two readings, but no kernel run here gives both within tolerance. The regularization has no effect on them. dPC3 is a time component (dPC2 for the variant with the fusiform units), so the angles in the dPC2-dPC3 plane are 0, 180 and 180 degrees by construction. In the plane of the first two set-size components they are 78, 137 and 145 degrees, not 120 +/- 12. Set size 4 is farther from 6 and from 8 during maintenance than in label-shuffled runs (P = 0.01), but 6 and 8 are not (P = 0.50 in 15 dPCs, 0.88 in the set-size plane), under every kernel, so the partial criterion is not met either.'''
C['fig4c']='''Reproduced.** With the adopted kernel and the fixation-SD z-score, the distance between set-size trajectories is largest during maintenance and larger than during encoding, with 200 runs (7.57 against 7.31, t = 2.1, P = 0.035) and with 2000 runs (7.54 against 7.35, t = 5.5, P = 0.0005). Maintenance is the largest under every kernel and both readings of the regions; the test against encoding passes with 2000 runs in all of them and with 200 runs in most (not with SD 167 ms, P = 0.22). The excess is about 3%, and the P value depends on the number of runs. With the whole-trial z-score the order is different: the distance is largest during fixation and maintenance is below encoding.'''
C['fig4b']='''Partially reproduced under one reading, resting on an assumption.** With the whole-trial SD z-score (reading (b)) speed is lowest during maintenance (2.04, against fixation 2.33, encoding 2.68 and retrieval 3.36 or 2.80; P = 0.0005 for each), but highest during retrieval, not encoding. With the fixation-SD z-score (reading (a)) maintenance is not the lowest: with the smoothing corrected at the trial's edges, the fixation speed (0.45, or 0.52 for the part whose smoothing window lies inside the trial) is below maintenance (0.63) under every kernel. That part of the earlier result came from zero padding. The kernel is assumed (SD 200 ms); with a full width at half maximum of 1000 ms reading (b) puts the whole fixation period slightly below maintenance too.'''
C['figs3d']='''Reproduced.** For dPC2, a set-size component, the hippocampal top-200 loadings exceed the entorhinal and the amygdalar ones at all 200 ranks under every loading and both readings of the regions (Wilcoxon P = 1.4e-34 against entorhinal cortex). For dPC3, a time component, hippocampus is above entorhinal cortex at 158 of 200 ranks (absolute loading, P = 3e-14) under reading (a) and at 77 under reading (b), and above amygdala at all. The exception the statement mentions, entorhinal neurons highest at the first three ranks, appears at ranks 2 and 3 for the absolute loadings of dPC3, not for the set-size components; the criterion does not judge it.'''
C['g-sel']='''Same outcomes under every reading.** The median band limits never both fall within the paper's tolerance, and no subject matches table S1 on all three points. The choice of hippocampal channels does not matter: the maximal pair is the same in all 72 cases for each other channel set. The tapers do. With each taper normalized on its own, subject 1's pair is PHL with Pz at 10.5 Hz and subject 7's O1 at 7.5 Hz, both as in table S1, and the electrode matches in 2 to 3 subjects; but the PLV values are 0.19 to 0.45, where table S1 has 0.40 to 0.85, and none matches. The averaged version gives 0.47 to 0.88. With the toolbox's code, that keeps averaging as the adopted reading.'''
C['g-test']='''The tapers matter for one claim.** Workload: 5 to 9 subjects count, eight in several readings, but no reading has the paper's range (5.5 to 16.5 Hz), so the outcome is partial under all of them; two to four subjects would pass by chance. Maintenance over encoding: with averaged tapers at most 6 subjects count (not reproduced), with per-taper PLV, all trials and 1 to 40 Hz seven do, which would be partial. Restricting the band to the workload band lowers the counts (1 to 6). Power: EEG and iEEG are both unchanged in at least five subjects in 15 of 24 readings with the PLV band and in 22 of 24 with the workload band, so the adopted reading, which fails by one subject for the EEG, is one of a minority.'''
C['g-pos']='''The gradient and left-right results do not depend on the open details; the SOZ result does.** No reading finds a posterior gradient, or a posterior-anterior or left-right difference (0 of 48 each), with 31, 32 or 36 channels. For the SOZ, no test with averaged tapers and the PLV band is below 0.05, but with per-taper PLV at least one of the four is in most readings (smallest P 0.008), so the reproduced outcome of soz-plv-no-difference rests on the taper assumption.'''
C['g-s1']='''The paper's pairs show more than the maximal pairs do.** At table S1's own electrode and hemisphere all nine subjects have a significant PLV in the paper's band, close to the paper's peak frequency (within 2.5 Hz), and with averaged tapers the PLV is within 10% of table S1 in three subjects (1, 5 and 6). There the workload test passes in 6 subjects and the maintenance over encoding test in 7 with correct trials, where chance gives about 3. So the paper's effects are partly present at the paper's pairs, and what is not recovered is the selection of those pairs as the maxima.'''
C['g-pz']='''Partial under both taper readings.** Averaged: the maximal pair is not Pz, and the other parts, with Fz, hold (correct trials). Per taper: the maximal pair is PHL with Pz at 10.5 Hz and the Pz parts hold, but the workload difference at Fz does not.'''
C['sfc']='''Partially reproduced.** 121 maintenance neurons of the three areas have at least 100 spikes in the last 2 s of maintenance and in encoding (paper 94 +/- 9.4), on 91 microwires with one more under fusiform gyrus; 73 are hippocampal. With P-hat-2 and 3-cycle windows, the percentage of neurons with significant PPC to the LFP of their own wire is higher in maintenance than in encoding in all 27 bins from 4 to 30 Hz (means 45.1% against 37.1%) and in all 40 from 1 to 40 Hz; with 5-cycle windows in 25 of 27 and 33 of 40. With the same number of spikes drawn in both periods the difference is smaller and holds in 25 of 27 bins (41.9% against 36.4%), so part of it comes from the number of spikes. Coupling to the bundle's iEEG is above the 5% chance level in every bin (maintenance means 18.1% and 14.9% over 4 to 30 Hz), so the statement's "not to the iEEG" does not hold; to scalp EEG it is near chance on average (6.0% and 6.1%), with single bins up to 13.8%. The hippocampal neurons alone give the same picture (25 of 27 bins, 46.8% against 37.8%).'''
E
cat > $TMPDIR/dev/summ.py <<'E'
import json,os
_M=json.load(open(os.environ['TMPDIR']+'/dev/orig/m.ipynb')); s=''.join(_M['cells'][120]['source'])
CAV='A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper\'s method.'
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:60]); s=s.replace(a,b)
r('| neurons-recorded | Not reproduced |','| neurons-recorded | Partially reproduced |')
NB={'fig4a-dpca-workload-separation':('Not reproduced','dpca'),'fig4b-speed-lowest-maintenance':('Partially reproduced under one reading','dpca'),'fig4c-distance-largest-maintenance':('Reproduced','dpca'),'figs3d-hippocampus-loadings':('Reproduced','dpca'),
'fig4d-encoding-decodes-correct':('Not reproduced','decoding'),'fig4e-maintenance-decodes-workload':('Reproduced','decoding'),'fig4e-workload-decoding-leave-one-subject-out':('Reproduced','decoding'),'fig4e-maintenance-neurons-carry-workload':('Reproduced','decoding'),'fig4e-no-decoding-6-vs-8':('Reproduced','decoding'),'fig4f-retrieval-decodes-response':('Not reproduced','decoding')}
out=[]
for l in s.split('\n'):
    for k,(o,n) in NB.items():
        if l.startswith(f'| {k} |'): l=f'| {k} | {o} (`{n}` notebook) |'
    if l.startswith('| sfc-'): l='| sfc-maintenance-over-encoding | Partially reproduced (`sfc` notebook) |'
    for k in ('fig5-subject1-plv-hippocampus-pz','fig6-plv-all-subjects','tables1-plv-per-subject','fig6-plv-workload-eight-of-nine','fig6-plv-maintenance-over-encoding','fig6i-plv-posterior-gradient','soz-plv-no-difference'):
        if l.startswith(f'| {k} |'): l=l[:-2]+', resting on an assumption |'
    out.append(l)
s='\n'.join(out)
a=s.index('How the analysis differs from the paper'); b=s.index('What was found about the dataset:')
s=s[:a]+'''How the analysis differs from the paper's:

- 37 sessions, where the paper has 36; 1487 units, where it has 1526. Eight sessions hold no
  units table; for one of them the G-Node deposit holds 39 units, which are counted, not analyzed.
- Regions of units: the tip contact of each unit's electrode (contact 1), as the amended
  claims file says, (a) by the updated anatomical label, which is the dandiset's `location`,
  and (b) by the Brainnetome label, which leaves out the 25 units of the manually labelled tip
  contacts. The electrode name, and the 28 fusiform units counted as entorhinal, are variants. Which
  deposited contact is the tip is read from the coordinates (contact 1 nearest the midline).
- In the null repetitions of the probe-neuron selection (500, where fig2b has 1000), the P of each t
  test comes from the t distribution (agreement with the permutation P on the observed tests printed).
- The files store only 8 s per trial (-6 to +2 s around the probe), which limits the
  retrieval and button-aligned analyses to presses within 2 s.
- The scalp EEG is re-referenced to the averaged mastoids here; the deposited EEG is not.
- PLV follows FieldTrip's taper-averaged cross-spectra (assumption); per-taper PLV, other hippocampal
  channels and the paper's own pairs are run in `reproduce_boran_2019_plv.ipynb`.
- The differences of the decoding, dPCA and spike-field analyses are listed in their notebooks. The
  HFO detector is not available.

'''+s[b:]
a=s.index('- 1487 units in 29 of 37 sessions'); b=s.index('- Units point at macroelectrode rows')
s=s[:a]+'''- The dandiset lacks the 39 sorted units that the G-Node deposit holds for subject 6 session 3. With
  them the total is the paper's 1526.
- Subject 8 session 5 holds only zeros in all EEG and iEEG channels (49 trials); those trials are left out.
'''+s[b:]
a=s.index("- Region counts by electrode name differ"); b=s.index("- The dandiset's electrode labels and coordinates are")
s=s[:a]+'''- Region counts by electrode name differ widely from the paper's. The label of each bundle's tip
  contact, with the 39 missing units and with subject 2's AHR (fusiform tip) as entorhinal, gives the
  paper's counts exactly.
'''+s[b:]
a=s.index('- In subject 2 session 5 the microwire LFP'); b=s.index('- The subject 1 description lists')
s=s[:a]+'''- In subject 2 session 5 the microwire LFP lacks the last two of the 46 trials, and contact 2 of subject
  8's AHL is not deposited.
'''+s[b:]
MAIN_SUMMARY=s
DEC_SUMMARY=f'''## Summary

| Claim | Outcome |
|---|---|
| fig4e-maintenance-decodes-workload | Reproduced |
| fig4d-encoding-decodes-correct | Not reproduced |
| fig4e-workload-decoding-leave-one-subject-out | Reproduced |
| fig4e-maintenance-neurons-carry-workload | Reproduced |
| fig4e-no-decoding-6-vs-8 | Reproduced |
| fig4f-retrieval-decodes-response | Not reproduced |

{CAV}

Differences from the paper's method: the NDT details the Methods leave open take the toolbox's defaults, in a Python
implementation with scikit-learn's support vector machine; variants marked so, and the leave-one-subject-out medians, use 100 resampling
runs (and 250 null runs) where the Methods have 500 and 500; only presses within 2 s of the probe are stored. Every claim has the
same outcome under readings (a) and (b) of the regions and with the fusiform units counted as entorhinal.'''
DP_SUMMARY=f'''## Summary

| Claim | Outcome |
|---|---|
| fig4a-dpca-workload-separation | Not reproduced |
| fig4b-speed-lowest-maintenance | Partially reproduced under one reading, resting on an assumption |
| fig4c-distance-largest-maintenance | Reproduced |
| figs3d-hippocampus-loadings | Reproduced |

{CAV}

Differences from the paper's method: 20 ms bins in place of 2 ms; the width of the smoothing kernel is not given, so four are run and SD
200 ms is adopted; the kernel is renormalized at the trial's edges; the cross-validation of the regularization leaves out the toolbox's
noise covariance and thins the time points, and picks the largest value of the toolbox's grid every time; 100 label-shuffled runs for
the adopted reading and 40 for the others.'''
PLV_SUMMARY=f'''## Summary

The outcomes are judged in the first notebook, under its adopted reading. This notebook says which of them depend on it.

| Claim | Outcome | Under the other open details |
|---|---|---|
| fig6-plv-all-subjects | Partially reproduced | the same in all |
| tables1-plv-per-subject | Not reproduced | the same in all |
| fig6-plv-workload-eight-of-nine | Partially reproduced | the same or not met |
| fig6-plv-maintenance-over-encoding | Not reproduced | partial with per-taper PLV, all trials, 1 to 40 Hz |
| fig6-power-unchanged-individual-band | Not reproduced | would be reproduced in 15 of 24 readings |
| fig6i-plv-posterior-gradient | Not reproduced | the same in all |
| fig6i-no-left-right-difference | Reproduced | the same in all |
| soz-plv-no-difference | Reproduced | not with per-taper PLV |
| fig5-subject1-plv-hippocampus-pz | Partially reproduced | partial with per-taper PLV too |

{CAV}'''
SFC_SUMMARY=f'''## Summary

| Claim | Outcome |
|---|---|
| sfc-maintenance-over-encoding | Partially reproduced |

{CAV}

Differences from the paper's method: the window around each spike (3 or 5 cycles, Hanning) is not given by the paper; the LFP is decimated to 1 kHz; the scalp EEG channel is Pz or, where Pz was not recorded, O1 (assumption); 121 neurons where the paper has 94. Regions are those of the tip contact of each unit's electrode (contact 1), as the amended claims file says. What was found about the dataset: the microwire LFP is present for all sessions, but in subject 2 session 5 it lacks the last two of the 46 trials, and the EEG and iEEG of subject 8 session 5 hold only zeros.'''
E
python3 $TMPDIR/dev/build.py
python3 - <<'E'
import re
p='entries/boran-2019/entry.yaml'; s=open(p).read()
a=s.index('notebooks:'); b=s.index('helpers:')
N=[('','Reproducing Boran et al. (2019) from dandiset 000574',12),('_decoding','Population decoding claims (Boran et al. 2019, dandiset 000574)',30),('_dpca','Population state space (dPCA) claims (Boran et al. 2019, dandiset 000574)',21),('_plv','Phase locking under every open detail (Boran et al. 2019, dandiset 000574)',4),('_sfc','Spike-field coherence of maintenance neurons (Boran et al. 2019, dandiset 000574)',12)]
s=s[:a]+'notebooks:\n'+''.join(f'- path: reproduce_boran_2019{n}.ipynb\n  title: {t}\n  runtime_minutes: {m}\n' for n,t,m in N)+s[b:]
s=s.replace('locking. Electrode labels are checked','locking and spike-field coherence. Electrode labels are checked')
open(p,'w').write(s)
p='entries/boran-2019/README.md'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
r('| 1526 neurons, 676 / 449 / 401 by region | Not reproduced |','| 1526 neurons, 676 / 449 / 401 by region, 51 per session | Partially reproduced |')
r('| Speed lowest in maintenance (Fig. 4B) | Partially reproduced |','| Speed lowest in maintenance (Fig. 4B) | Partially reproduced (under one reading) |')
r('(second notebook)','(own notebook)')
a=s.index('The dataset holds 1487 units'); 
s=s[:a]+'''The dataset holds 1487 units where the paper has 1526, and gives no region for the microwires.
As the amended claims file says, a unit's region is that of the tip contact of its electrode
(contact 1): (a) its label as updated after visual inspection of MRI, which is the dandiset's
`location`, or (b) its Brainnetome label, which is not deposited for the four tip contacts
labelled by hand (25 units). The G-Node deposit of the data descriptor flags those contacts. It also
holds 39 sorted units of subject 6 session 3 that the dandiset lacks; with them, and with the 28 units
whose tip is labelled fusiform gyrus counted as entorhinal, the paper's counts come out exactly.
The phase locking outcomes rest on an assumption about the tapers; the PLV notebook shows which of
them depend on it. The attempt record, with the reasons, the assumptions and the findings about
the dataset, is [`attempts/boran-2019-01.yaml`](../../attempts/boran-2019-01.yaml).

- `reproduce_boran_2019.ipynb`: behavior, neurons, EEG and iEEG power, phase locking. About 12 minutes.
- `reproduce_boran_2019_decoding.ipynb`: the decoding claims (Fig. 4D to 4F). About 30 minutes.
- `reproduce_boran_2019_dpca.ipynb`: the dPCA claims (Fig. 4A to 4C, fig. S3d). About 21 minutes.
- `reproduce_boran_2019_plv.ipynb`: the phase locking claims under every open detail of the method,
  with chance rates and the paper's own electrode pairs. About 4 minutes.
- `reproduce_boran_2019_sfc.ipynb`: spike-field coherence; streams the LFP of 91 microwires. About
  12 minutes.
- `sternberg.py`: loading (tables, spikes, EEG, hippocampal iEEG, LFP, G-Node electrode labels and units), the permutation and
  cluster tests, multitaper spectra and PLV, pseudopopulation decoding, dPCA and PPC. Other
  notebooks on this dandiset can import it.
'''
open(p,'w').write(s)
E
grep -n '—\|\brather\b' entries/boran-2019/*.ipynb entries/boran-2019/*.md entries/boran-2019/*.py | cut -c1-160
grep -n TODO entries/boran-2019/*.ipynb; python tools/entry.py check entries/boran-2019 2>&1 | tail -20; date -u
```

```
error: attempts/boran-2019-01.yaml: no cell tagged 'claim:fig4a-dpca-workload-separation' in reproduce_boran_2019.ipynb
error: attempts/boran-2019-01.yaml: no cell tagged 'claim:fig4b-speed-lowest-maintenance' in reproduce_boran_2019.ipynb
error: attempts/boran-2019-01.yaml: no cell tagged 'claim:fig4c-distance-largest-maintenance' in reproduce_boran_2019.ipynb
error: attempts/boran-2019-01.yaml: no cell tagged 'claim:fig4d-encoding-decodes-correct' in reproduce_boran_2019.ipynb
error: attempts/boran-2019-01.yaml: no cell tagged 'claim:fig4e-maintenance-decodes-workload' in reproduce_boran_2019.ipynb
error: attempts/boran-2019-01.yaml: no cell tagged 'claim:fig4e-workload-decoding-leave-one-subject-out' in reproduce_boran_2019.ipynb
error: attempts/boran-2019-01.yaml: no cell tagged 'claim:fig4e-maintenance-neurons-carry-workload' in reproduce_boran_2019.ipynb
error: attempts/boran-2019-01.yaml: no cell tagged 'claim:fig4e-no-decoding-6-vs-8' in reproduce_boran_2019.ipynb
error: attempts/boran-2019-01.yaml: no cell tagged 'claim:fig4f-retrieval-decodes-response' in reproduce_boran_2019.ipynb
error: attempts/boran-2019-01.yaml: no cell tagged 'claim:figs3d-hippocampus-loadings' in reproduce_boran_2019.ipynb
10 error(s)
Mon Dec 28 05:33:45 UTC 2026
```

**Agent**

The notebooks build cleanly. The check now needs the record to point to the new notebooks, so I'll write the record, verification round and questions next.

**Agent calls Bash**

```bash
cd  grep -n -i 'provenance\|model:' docs/protocol.md | head; grep -n 'verifications' -A25 docs/protocol.md | sed -n 1,90p | cut -c1-300; python3 - <<'E'
import yaml
a=yaml.safe_load(open('attempts/boran-2019-01.yaml'))
for o in a['outcomes']: print(o['claim'],o['outcome'],o.get('assumed'),o.get('measured'),[k for k in o if k not in('claim','outcome','assumed','measured','notes','deviations','notebook','output')])
seen=set()
for o in a['outcomes']:
    for d in o.get('deviations',[]):
        if d not in seen: seen.add(d); print('-',o['claim'],'|',d[:330])
E
python3 - <<'E'
import json;s=json.load(open('schemas/attempt.schema.json')) if __import__('os').path.exists('schemas/attempt.schema.json') else {}
print(json.dumps(s.get('properties',{}).get('verifications',{}))[:2500])
E
```

```
3:Version: `pilot-14`. Record this version in the attempt's provenance.
487:- **`provenance`**: who is accountable, and for an agent the harness, model
515:`verifications`, saying what was reviewed. Give the verifier's reasons in its
516-own words, and what you changed in reply under `response`. An outcome the verifier disagrees
517-with is either changed, with the reason, or left with the disagreement
518-recorded.
519-
520-After round 1 the revision may change outcomes, and round 2 reviews them.
521-From round 2 on, an outcome may not differ from the one the latest
522-verification round of that claim agreed with: `tools/entry.py check` fails
523-if it does. A verifier's result is recorded as it gave it; never change
524-`agrees` to get past this check. The final
525-revision corrects text and adds the outputs the verifier asked for. If it
526-finds that an outcome should change, it keeps the verified outcome and writes
527-the change under `proposed` on that outcome, with the analysis behind it in
528-the notebook. A third round then settles it: `verifier-3` reviews only the
529-proposed changes, and `author-revise-3` applies those it agreed with and
530-records the round. A change that needs an analysis not yet run waits for a
531-new attempt.
532-
[... 89 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/dev/edit6.py <<'E'
import os,re
p=os.environ['TMPDIR']+'/dev/concl.py'; s=open(p).read()
for k in ('fig6-plv','tables1','workload','plv-pz','gradient'):
    i=s.index(f"C['{k}']="); j=s.index('.**',i); seg=s[i:j]; assert ', resting on an assumption' in seg; s=s[:i]+seg.replace(', resting on an assumption','')+s[j:]
open(p,'w').write(s)
p=os.environ['TMPDIR']+'/dev/summ.py'; s=open(p).read()
a="('fig5-subject1-plv-hippocampus-pz','fig6-plv-all-subjects','tables1-plv-per-subject','fig6-plv-workload-eight-of-nine','fig6-plv-maintenance-over-encoding','fig6i-plv-posterior-gradient','soz-plv-no-difference')"
assert a in s; s=s.replace(a,"('fig6-plv-maintenance-over-encoding','soz-plv-no-difference')"); open(p,'w').write(s)
E
python3 $TMPDIR/dev/edit6.py
cat > $TMPDIR/dev/record.py <<'E'
import yaml,re,sys,os,subprocess,datetime
sys.path.insert(0,os.environ['TMPDIR']+'/dev'); from concl import C
P='attempts/boran-2019-01.yaml'
a=yaml.safe_load(subprocess.run(['git','show','HEAD:'+P],capture_output=True,text=True,check=True).stdout)
O={o['claim']:o for o in a['outcomes']}
t=lambda k: C[k].split('.**',1)[1].strip()
N=lambda n:f'reproduce_boran_2019{n}.ipynb'
def rep(o,old,new):
    d=O[o]['deviations']; k=[i for i,x in enumerate(d) if x.startswith(old)]; assert len(k)==1,(o,old,k); 
    if new is None: d.pop(k[0])
    else: d[k[0]]=new
REGB=' Reading (b) of this claim runs in reproduce_boran_2019_regions_b.ipynb.'
REGB1='reading (b) runs in reproduce_boran_2019_regions_b.ipynb.'
for o in O.values(): 
    o['deviations']=[d.replace(REGB,' Both readings run in the same notebook.').replace(REGB1,'both readings run in the same notebook.') for d in o.get('deviations',[])]
    if not o['deviations']: del o['deviations']
FUGD="As a variant, the 28 units of subject 2's AHR, whose tip is labelled fusiform gyrus, are counted as entorhinal, which gives the paper's entorhinal count."
M={'neurons-recorded':('neurons-recorded',''),'fig2b-maintenance-neurons-hippocampus':('fig2b',''),'fig2c-load-dependent-maintenance-neurons':('fig2c',''),'fig3e-probe-neurons-entorhinal':('fig3e',''),'fig3-probe-onset-not-movement':('fig3-probe-onset',''),
'fig4a-dpca-workload-separation':('fig4a','_dpca'),'fig4b-speed-lowest-maintenance':('fig4b','_dpca'),'fig4c-distance-largest-maintenance':('fig4c','_dpca'),'figs3d-hippocampus-loadings':('figs3d','_dpca'),
'fig4d-encoding-decodes-correct':('fig4d','_decoding'),'fig4e-maintenance-decodes-workload':('fig4e','_decoding'),'fig4e-workload-decoding-leave-one-subject-out':('loso','_decoding'),'fig4e-maintenance-neurons-carry-workload':('carry','_decoding'),'fig4e-no-decoding-6-vs-8':('6v8','_decoding'),'fig4f-retrieval-decodes-response':('fig4f','_decoding'),
'fig5-subject1-eeg-power-workload':('eeg',''),'fig5-subject1-hippocampal-power-workload':('hipp-power',''),'fig5-subject1-neurons-workload':('neurons-workload',''),'fig5-subject1-plv-hippocampus-pz':('plv-pz',''),'fig6-plv-all-subjects':('fig6-plv',''),'tables1-plv-per-subject':('tables1',''),
'fig6-plv-workload-eight-of-nine':('workload',''),'fig6-plv-maintenance-over-encoding':('encoding',''),'fig6-power-unchanged-individual-band':('power',''),'fig6i-plv-posterior-gradient':('gradient',''),'fig6i-no-left-right-difference':('leftright',''),'soz-plv-no-difference':('soz',''),'sfc-maintenance-over-encoding':('sfc','_sfc')}
for c,(k,n) in M.items(): O[c]['notes']=t(k); O[c]['notebook']=N(n)
O['neurons-recorded']['notes']+=' The outcome changed from not reproduced in the revision after verifier round 1: the criterion judges five values, and one of them, the per-session mean, is within tolerance.'
O['behavior-capacity']['notes']='Reading (c), rates pooled over set sizes times 8, gives a mean K of 6.67 (paper 6.8 +/- 0.68). Readings (a) 5.53, (b) 6.01 and (d) 4.71 are outside the tolerance.'
O['tables1-plv-per-subject']['notes']+=" At the paper's own electrode and hemisphere the PLV is within 10% of table S1 in subjects 1, 5 and 6, and its peak lies within 2.5 Hz of the paper's in all nine."
O['fig6-plv-maintenance-over-encoding']['notes']+=" With per-taper PLV, all trials and 1 to 40 Hz seven subjects count, which would be partial. At table S1's own pairs seven subjects count with correct trials."
O['fig6-power-unchanged-individual-band']['notes']+=' Over the 24 readings of the PLV notebook the five-subject rule is met in 15 with the PLV band and in 22 with the workload band.'
O['neurons-recorded']['outcome']='partially_reproduced'
O['figs3d-hippocampus-loadings']['notebook']=N('_dpca')
def setm(c,v): O[c]['measured']=v
setm('fig4a-dpca-workload-separation',[34.4,67.9,180.0]); setm('fig4d-encoding-decodes-correct',52.9); setm('fig4e-maintenance-decodes-workload',80.5); setm('fig4e-maintenance-neurons-carry-workload',71.8)
setm('fig6-plv-workload-eight-of-nine',[8,10.25,11.0]); setm('sfc-maintenance-over-encoding',121)
for c in ('fig5-subject1-plv-hippocampus-pz','fig6-plv-all-subjects','tables1-plv-per-subject','fig6-plv-workload-eight-of-nine','fig6i-plv-posterior-gradient','fig6i-no-left-right-difference','sfc-maintenance-over-encoding'): O[c].pop('assumed',None)
O['fig4b-speed-lowest-maintenance']['assumed']=True
O['neurons-recorded']['deviations'].append("The 39 units of the G-Node file of subject 6 session 3 are counted to explain the gap; the outcome is judged on the dandiset's units.")
for c in ('neurons-recorded','fig2b-maintenance-neurons-hippocampus','fig2c-load-dependent-maintenance-neurons','fig3e-probe-neurons-entorhinal','fig4a-dpca-workload-separation','fig4e-maintenance-decodes-workload','fig4f-retrieval-decodes-response'): O[c]['deviations'].append(FUGD)
O['fig3-probe-onset-not-movement'].setdefault('deviations',[]).append('Added as a check, not in the paper: neurons selected on every second correct trial and measured on the others, for both halves (P of the selection tests from the t distribution).')
O['fig3e-probe-neurons-entorhinal']['deviations'].append('The scrambled null has 500 repetitions, where fig2b has 1000 (runtime).')
KER='"smoothed the rates in a window of 1000 ms with a Gaussian kernel" (Methods, dPCA of firing rates) does not give the width of the kernel. Run with SD 167, 200 and 250 ms and with a full width at half maximum of 1000 ms; SD 200 ms is adopted (assumption), a fifth of the window, the convention of MATLAB\'s smoothdata and gausswin, since the toolboxes the Methods name are MATLAB ones.'
rep('fig4a-dpca-workload-separation','20 ms bins',"20 ms bins in place of 2 ms. The kernel is renormalized at the edges of the stored 8 s, where a plain convolution would halve the rate.")
rep('fig4a-dpca-workload-separation','The toolbox',"The toolbox's cross-validated regularization is run without its noise covariance term and on every fifth time bin; it picks the largest value of the toolbox's grid (0.0025) under every reading, and gives the same variances as no regularization.")
rep('fig4a-dpca-workload-separation','40 label','100 label-shuffled dPCA runs for the adopted reading and 40 for the others (runtime).')
O['fig4a-dpca-workload-separation']['deviations'].insert(0,KER)
O['fig4a-dpca-workload-separation']['deviations'].append('Angles are also given in the plane of the first two set-size components, because fig. S3b says dPC2 and dPC3 are both stimulus-dependent and here dPC3 is a time component. The largest angle of the dPC2-dPC3 plane is recorded as measured.')
rep('fig4b-speed-lowest-maintenance','The dPCA','The dPCA of fig4a (kernel SD 200 ms, cross-validated regularization), 20 ms steps. The z-score has two readings in the fig4a criterion; the outcome is that of reading (b), under which maintenance speed is lowest, and reading (a) would not meet the partial criterion.')
O['fig4b-speed-lowest-maintenance']['deviations'].insert(0,KER+' With the full width at half maximum of 1000 ms, reading (b) of the z-score puts the fixation speed slightly below maintenance, so the outcome rests on the kernel.')
rep('fig4c-distance-largest-maintenance','The dPCA','The dPCA of fig4a (kernel SD 200 ms, assumed there, fixation-SD z-score, cross-validated regularization). The outcome is the same under all four kernels.')
for c in ('fig4d-encoding-decodes-correct','fig4e-maintenance-decodes-workload'): rep(c,'100 resampling','500 resampling runs and 500 null runs, as in the Methods, for the three areas, region reading (b) and the fusiform variant; 100 and 250 for the other variants (runtime).')
rep('fig4e-workload-decoding-leave-one-subject-out','100 resampling','100 resampling runs per subject left out, where the Methods use 500 (runtime); no null is needed.')
rep('fig4e-maintenance-neurons-carry-workload','100 resampling','500 resampling runs and 500 null runs for region reading (a), 100 and 250 for reading (b) (runtime).')
for c in ('fig4e-no-decoding-6-vs-8','fig4f-retrieval-decodes-response'):
    O[c]['deviations']=[d for d in O[c].get('deviations',[]) if not d.startswith(('100 res','Under region reading (b) the main run'))]
    if not O[c]['deviations']: del O[c]['deviations']
PV='PLV as FieldTrip computes it (cross-spectra averaged over tapers within each trial, then normalized and averaged over trials); the Methods give equation 3 and cite FieldTrip but not how the seven tapers enter (assumption). Supported by the toolbox\'s code and by the PLV values, which are 0.47 to 0.88 here, 0.40 to 0.85 in table S1 and 0.19 to 0.45 with each taper normalized on its own. '
REST={'fig6-plv-maintenance-over-encoding':'Per-taper PLV would give a partial outcome in one combination of readings.','fig6-power-unchanged-individual-band':'Whether the claim holds depends on the reading of the PLV selection.','soz-plv-no-difference':'With per-taper PLV some tests find a difference, so the outcome rests on this.'}
CH='Hippocampal channels are the macroelectrodes named AH or PH with contacts 1 and 2 (31 channels), from "We included the electrode contacts that targeted the hippocampus" (Results). The label of contact 1 gives 36 channels and AHL of subject 8 from contacts 1 and 3 gives 32; neither changes any maximal pair (reproduce_boran_2019_plv.ipynb).'
for c,o in O.items():
    d=o.get('deviations',[])
    if any(x.startswith('PLV as FieldTrip') for x in d):
        o['deviations']=[PV+REST.get(c,'The outcome is the same with per-taper PLV (reproduce_boran_2019_plv.ipynb).') if x.startswith('PLV as FieldTrip') else x for x in d]+[CH]
    if c.startswith(('fig5','fig6','tables1','soz')) and c!='fig5-subject1-neurons-workload': o.setdefault('deviations',[]).append('The 49 trials of subject 8 session 5, whose EEG and iEEG hold only zeros, are left out.')
O['fig6-plv-maintenance-over-encoding'].setdefault('deviations',[]).append('The individual band is the run of significant PLV bins, as the claims file says; the Methods give that name to the workload-difference band, under which 1 to 6 subjects count. A question is open on this.')
O['fig6-power-unchanged-individual-band']['deviations'].append('The individual band is the run of significant PLV bins, as the claims file says; with the workload-difference band most readings would reproduce the claim. A question is open on this.')
O['fig5-subject1-eeg-power-workload']['deviations'].append("Subjects 2 to 9 are tested at the scalp electrodes of table S1 (F3, F3, F3, P3, O1, O1, O1, O1), as the criterion says; this attempt's own maximal-PLV electrodes, Pz and Fz are variants.")
s=O['sfc-maintenance-over-encoding']
rep('sfc-maintenance-over-encoding','Tested in','The neurons are the maintenance neurons of all three areas, as the legend of fig. S6b ("all maintenance neurons") says; the hippocampal ones are shown too.')
s['deviations']+=['A spike whose window leaves the stored trial is left out at that frequency alone. The result with the same number of spikes drawn in both periods, and P-hat-1 in place of P-hat-2, are shown as variants.','The two trials of subject 2 session 5 without LFP, and the EEG and iEEG of subject 8 session 5, are left out.']
# findings
F=a['findings']
def f(old,new):
    k=[i for i,x in enumerate(F) if old in x['statement']]; assert len(k)==1,(old,k); F[k[0]]['statement']=new
f('The dataset holds 37 sessions and 1487 units',"The conversion lacks the 39 sorted units of subject 6 session 3 (ECL 12, AHL 20, AR 3, PHR 1, AL 3), which the G-Node deposit holds in Data_Subject_06_Session_03.h5; the dandiset file has no units table. With them the total is 1526, the paper's number, against 1487 in the dandiset. The other seven sessions without a units table (subject 1 sessions 3 and 4, subject 6 sessions 4 to 7, subject 7 session 1) hold no units in the G-Node deposit either.")
f('AHR of subject 2 fusiform gyrus',"Electrode names and atlas labels disagree for several bundles: AR of subject 8 (186 units), AR and ECL of subject 6, AL of subject 5 and ECL of subject 7 have their deepest contact labelled hippocampus, AHR of subject 2 fusiform gyrus, and ECL of subject 1 amygdala. Counting units by bundle name gives 446, 456 and 585 in hippocampus, entorhinal cortex and amygdala; by the label of the tip contact 640, 421 and 398. With the 39 missing units and AHR of subject 2 counted as entorhinal, the labels give the paper's 676, 449 and 401 exactly. The labels are the same in the G-Node deposit, so the disagreement comes from the source data, not the conversion.")
f('In subject 2 session 5 the microwire LFP',"In subject 2 session 5 the microwire LFP lacks the last two of the 46 trials: it holds 11,264,000 samples, 44 trials of 8 s at 32 kHz, and its timestamps match the first 44 trials. The EEG and iEEG of the same file hold all 46.")
f('For the authors: the claims file now assigns',"For the authors: the paper's region counts come out exactly when a unit takes the label of its electrode's contact 1 and subject 2's AHR, whose contact 1 is labelled fusiform gyrus, is counted as entorhinal. Was that how the regions were assigned, and does the paper's count include subject 6 session 3?")
f('For the authors: how were the seven tapers','For the authors: how were the seven tapers combined in the PLV (cross-spectra averaged over tapers per trial, as FieldTrip does, or each taper normalized), what frequency range was searched for the maximal pair, were the EEG analyses run on correct trials only, and which 34 hippocampal channels were used (31 are deposited under AH and PH names with contacts 1 and 2)? This attempt assumed FieldTrip\'s taper averaging, correct trials and 4 to 30 Hz; these choices decide the outcomes of fig6-power-unchanged-individual-band, fig6-plv-maintenance-over-encoding and soz-plv-no-difference.')
F.insert(1,{'kind':'data_missing','statement':'Subject 8 session 5 holds only zeros in every EEG and iEEG channel for all 49 trials; its units and LFP are present. The G-Node deposit holds the same zeros.'})
F.insert(2,{'kind':'data_missing','statement':"Contact 2 of subject 8's AHL electrode is not deposited (contacts 1 and 3 are), so the bipolar signal of its two deepest contacts cannot be formed."})
F.append({'kind':'methods_unavailable','statement':'For the authors: what was the width of the Gaussian kernel of the dPCA (the SD, for the window of 1000 ms), and how were rates smoothed at the edges of the trial? The explained variances run from 31.6 and 63.0% to 49.8 and 88.9% over the choices tried, around the paper\'s 44.7 and 79%.'})
F.append({'kind':'methods_unavailable','statement':'For the authors: which window around each spike was used for the spike-triggered spectrum of the spike-field coherence, and which iEEG and scalp channels were paired with each neuron?'})
a['inputs'][0]['what']=a['inputs'][0]['what'].rstrip('.')+'; and the unit arrays of the eight sessions without a units table in the dandiset, which are counted'
# verification
V={}
def v(c,out,reason,resp): V[c]={'claim':c,'agrees':O[c]['_old']==out,'outcome':out,'reason':reason,'response':resp}
H={o['claim']:o['outcome'] for o in yaml.safe_load(subprocess.run(['git','show','HEAD:'+P],capture_output=True,text=True).stdout)['outcomes']}
for c in O: O[c]['_old']=H[c]
R,PR,NR='reproduced','partially_reproduced','not_reproduced'
nc='No change.'
v('behavior-accuracy-set-size',R,'IN 90.3, OUT 93.1, set sizes 98.4/90.5/85.1%. F(2,72) = 37.28 is inside 40.25 +/- 4.03, P = 0.0002. There are 37 sessions, not 36.',nc)
v('behavior-capacity',R,'Reading (c) gives K = 6.67 (6.8 +/- 0.68). The other three readings (5.53, 6.01, 4.71) miss.','No change to the result; a truncated note was completed.')
v('behavior-rt-workload',R,'1676 trials; slope 47.0 ms (i) and 48.7 ms (ii); P = 0.0002.',nc)
v('behavior-rt-correct-incorrect',R,'1.361 against 1.894 s, P = 0.0005. The paired reading agrees.',nc)
v('electrode-labels-gin',R,'502 of 502 contacts match, with identical labels and 0 mm coordinate difference.',nc)
v('neurons-recorded',PR,'All four exact counts fail (1487 total; 640/421/398). The per-session mean over sessions with units is 51.3 (paper 51). B11: the unit shortfall is not explained; the 28 left-out FuG units plus 421 make 449, exactly the paper\'s entorhinal count; the remaining gap of 39 units would fit one missing sorted session.','Outcome changed to partially reproduced. The G-Node units of the eight sessions without units are now counted: subject 6 session 3 holds 39, and with them and the FuG units as entorhinal the counts are the paper\'s exactly. The finding was rewritten, and the FuG variant runs for every claim on regions of neurons.')
v('spike-sorting-quality',PR,'Rate 2.57 Hz and ISI 1.75% are within tolerance. SNR 5.34 is outside 3.28 +/- 1.56 in both readings, so the "all three" rule fails. The paper does not define the noise SD.',nc)
v('fig2b-maintenance-neurons-hippocampus',R,'Hippocampus 20.0% (a) or 20.5% (b), the highest area. Chi-square 45.6 or 47.9; count above null at P = 0.001.','No change; the FuG variant was added and agrees.')
v('fig2c-load-dependent-maintenance-neurons',R,'Unpaired selection with t test: 22 neurons, P = 0.001; entorhinal P = 0.32, amygdala P = 0.12. In the other three selection/test combinations amygdala is also significant.','No change; the FuG variant was added. A question was added on the 15% the criterion lists and does not judge (B15).')
v('fig3e-probe-neurons-entorhinal',R,'Window (b), unpaired: entorhinal highest, 44 neurons, chi-square P = 0.0002, above null. Chi-square is 13.8, not 23.2. B14: the null uses 500 repetitions, not 1000, and t-distribution P values (98.7% agreement).','No change to the outcome; the 500 repetitions are now a deviation, and the FuG variant was added (it meets the criterion with window (c) instead of (b)).')
v('fig3-probe-onset-not-movement',R,'Reproduced (literal, fragile). Holds only for probe neurons selected with window (a): 7.72 against 6.04 Hz, P = 0.0005. B10: it depends on circular selection; with the fig3e reading that reproduced (window b, unpaired), P = 0.33 for window (a), and only 55 to 59% of button-aligned windows are covered.','Outcome kept. A held-out test was added: neurons selected on half the trials and measured on the other half keep the higher probe-aligned peak for windows (a) (P = 0.0005) and (b) (P = 0.013). The coverage is stated in the conclusion.')
v('fig3-probe-neurons-few-task-specific',PR,'IN/OUT count is 8 in one reading (b/paired, 0-2 s). Workload count is 4 to 8 everywhere, never 0 to 2.',nc)
v('fig4a-dpca-workload-separation',NR,'Provisional. 32.2% and 64.3% against 44.7% and 79%. Set sizes 6 and 8 do not separate from shuffled data (P = 0.68). B2: the smoothing pads with zeros at the trial edges. B3: the kernel width is an assumption tested at one value. B4: the angle test is degenerate, and the cross-validated lambda was replaced by a fixed 1e-2.','Rerun with edge-corrected smoothing, four kernel widths, the cross-validated lambda and angles in the plane of the first two set-size components. The outcome is unchanged: 34.4% and 67.9%, set sizes 6 and 8 still not separated (P = 0.50).')
v('fig4b-speed-lowest-maintenance',PR,'Provisional. Maintenance is lowest (P = 0.0005), but retrieval is highest, not encoding. B2: the zero padding raised the fixation speed, so "maintenance slower than fixation" cannot be trusted.','Correct: with the edges corrected, fixation is slower than maintenance under the fixation-SD z-score. Maintenance is lowest only under the criterion\'s other z-score reading, so the outcome stays partially reproduced on that reading, and is marked as resting on the kernel assumption.')
v('fig4c-distance-largest-maintenance',R,'Reproduced (weak). 2000 runs: 7.67 against 7.49, P = 0.0005, largest period. With 200 runs, P = 0.74 (a) and 0.04 (b).','Rerun with the corrected smoothing; it now holds with 200 runs (P = 0.035) and 2000 runs, and under all four kernels with 2000. The conclusion says the excess is about 3% and that the other z-score reading does not show it.')
v('fig4d-encoding-decodes-correct',NR,'Hippocampus 51.4%, P = 0.47. The Gaussian and unnormalized variants also fail.','Rerun with 500 and 500 runs (B12); 52.9%, P = 0.45. No change of outcome.')
v('fig4e-maintenance-decodes-workload',R,'Hippocampus 81.4%, corrected P = 0.048. Entorhinal 0.53, amygdala 1. B12: decoding used 100 runs and 250 null runs, so a single null exceedance removes significance.','Rerun with 500 and 500 runs: 80.5%, corrected P = 0.024.')
v('fig4e-workload-decoding-leave-one-subject-out',R,'71.6 to 81.4% (a); 71.4 to 81.8% (b).','No change of outcome.')
v('fig4e-maintenance-neurons-carry-workload',R,'Maintenance neurons only: 81.8% (+0.5 points, corrected P = 0.048). Without them: 71.6%.','Rerun with 500 and 500 runs: 81.4% (corrected P = 0.024) and 71.8%.')
v('fig4e-no-decoding-6-vs-8',R,'57.7%, P = 0.16.','Rerun with 500 and 500 runs: 57.3%, P = 0.16.')
v('fig4f-retrieval-decodes-response',NR,'No single area is significant (raw P 0.14 to 0.22). All neurons reach 80%, below the 81% bound, and corrected P passes in only 1 of 8 runs. B13: the unnormalized reading is missing.','The unnormalized reading was added and is lower (60% for all neurons); all runs use 500 and 500. The outcome is unchanged.')
v('figs3d-hippocampus-loadings',R,'Hippocampus is above entorhinal at 197 to 200 of 200 ranks and above amygdala at 200. The "first three ranks" exception in the statement is not seen.','Rerun with the corrected dPCA, both signs of the signed loading, and the set-size components. dPC2 gives 200 of 200; the exception appears only at ranks 2 and 3 of dPC3. A question was added on it.')
v('fig5-subject1-eeg-power-workload',PR,'Provisional. Subject 1 holds at Pz and Fz in every reading. Two to four other subjects show increases, but at electrodes the criterion does not name (B5).','Subjects 2 to 9 are now tested at the table S1 electrodes: subject 2 has an increase at F3 in every reading and subject 7 at O1 with 1 to 40 Hz. The outcome is unchanged.')
v('fig5-subject1-hippocampal-power-workload',R,'PHL 7.5-9.5 Hz, P = 0.033. All trials: 7.5-10 Hz, P = 0.010. One reading gives 0.061 and then 0.046 on a rerun.','No change; the conclusion now gives the two borderline values.')
v('fig5-subject1-neurons-workload',PR,'Significant clusters cover encoding and maintenance, but there are 14 or 15 neurons, not 5.',nc)
v('fig5-subject1-plv-hippocampus-pz',PR,'PHL-Pz passes the maintenance, workload, topography and Fz tests. The maximal pair is PHL-O2 or PHL-F7, not Pz. B8: per-taper PLV gives Pz at 10.5 Hz.','Run with per-taper PLV as well: the maximal pair is then PHL-Pz, but the Fz part fails, so the outcome is partial under both.')
v('fig6-plv-all-subjects',PR,'9 of 9 are significant, but no reading has both median band limits in tolerance. B9: on unrelated noise 70% of single pairs had a "significant" bin, so "9 of 9 significant" is expected by chance. B7: the channels are chosen by electrode name, while units use the tip label.','Chance rates are printed (83 to 97% of pairs with permuted trials) and stated in the conclusion. Label-based channels (36, not 34, since ECL of subject 7 also has a hippocampal tip) and per-taper PLV were run; no reading changes the outcome.')
v('tables1-plv-per-subject',NR,'0 of 9 match in every reading.','Unchanged under all 24 readings. The PLV spectra and tests at the paper\'s own electrode and hemisphere were added.')
v('fig6-plv-workload-eight-of-nine',PR,'5, 7, 5 and 8 subjects count. The reading with 8 has medians 10.75 to 11.0 Hz and a range up to 34 Hz.','Unchanged under the added taper and channel readings; the chance rate was added.')
v('fig6-plv-maintenance-over-encoding',NR,'4 to 6 of 9 in all eight combinations.','3 to 6 of 9 in the rerun. Of the added readings, per-taper PLV gives 7 in one combination, which would be partial. The outcome is kept under the adopted taper averaging and marked as resting on it.')
v('fig6-power-unchanged-individual-band',PR,'iEEG holds in all four readings (5 to 8 of 9). EEG holds in one (6 of 9) and fails in three (4 of 9). The criterion has no partial outcome and does not say how to combine readings.','Outcome kept as not reproduced, disagreement recorded. The criterion says "not reproduced otherwise" and the protocol judges a claim of absence on one test, so the adopted reading decides (EEG 4 of 9, five needed). The notes say how many of the added readings would reproduce it. The trials of subject 8 that hold only zeros, which had been counted, were removed.')
v('fig6i-plv-posterior-gradient',NR,'31 pairs, not 34. R2 is at most 0.045, and both tests have P > 0.13.','Unchanged with 32 or 36 channels and per-taper PLV.')
v('fig6i-no-left-right-difference',R,'P = 0.33 to 0.78.','Unchanged in all 48 added readings.')
v('soz-plv-no-difference',R,'All 16 tests have P >= 0.12. Power is low for the nine-pair reading (4 against 5).','Outcome kept. The low power is stated. Per-taper PLV gives some tests below 0.05, so the outcome is marked as resting on the taper assumption.')
v('hfo-rates-unaffected','blocked','methods_underspecified. The API lists 37 NWB assets, all with ElectricalSeries, and the notebook\'s own output shows 2 kHz iEEG for every session, so data are not the obstacle. The missing piece is the detector of reference 27. Nothing can be tested without choosing a detector.','No change; the notebook now says that the data are not the obstacle.')
v('sfc-maintenance-over-encoding',PR,'Provisional. LFP: maintenance is above encoding in 26 or 27 of 27 bins. The iEEG part fails (up to 41% of neurons), and N is 73, not 94. B1: ppc2 drops a spike if its window leaves the trial at any frequency, which biases the test towards maintenance, and it is P-hat-1, not P-hat-2. B6: only hippocampal neurons are kept.','P-hat-2 is now computed as defined (checked against the written-out definition), spikes are left out per frequency, and matched spike counts, the spikes kept, and the neurons of all three areas (121) were added. Maintenance is still above encoding in 27 of 27 bins (25 with matched counts), and the iEEG part still fails.')
assert set(V)==set(O),set(O)-set(V)
for o in O.values(): o.pop('_old')
a['verifications']=[{'date':datetime.date(2026,12,28),'kind':'agent','by':'Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebooks)',
 'reviewed':'Round 1. The executed notebooks with the conclusion cells and the summaries removed, the helper module, the claims file and the paper; the verifier formed its own outcomes and tested the helpers on synthetic data, without rerunning the notebooks. Its points B1 to B15 are cited by number. Report in transcripts/boran-2019/verifier-1-report.md.','results':[V[o['claim']] for o in a['outcomes']]}]
class D(yaml.SafeDumper):
    def increase_indent(self,flow=False,indentless=False): return super().increase_indent(flow,True)
D.add_representer(str,lambda d,x:d.represent_scalar('tag:yaml.org,2002:str',x,style='>' if len(x)>90 else None))
s=yaml.dump(a,Dumper=D,sort_keys=False,width=100,allow_unicode=True)
s=re.sub(r': >-?\n',': >-\n',s); s=re.sub(r'- >-?\n','- >-\n',s)
assert '—' not in s and not re.search(r'\brather\b',s), re.findall('.{40}rather.{20}',s)
b=yaml.safe_load(s); assert b==a
open(P,'w').write(s)
E
python3 $TMPDIR/dev/build.py && python3 $TMPDIR/dev/record.py && python tools/entry.py check entries/boran-2019 2>&1 | tail; git diff --stat -- attempts entries | tail -8; date -u
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/dev/record.py", line 136, in <module>
    b=yaml.safe_load(s); assert b==a
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/yaml/__init__.py", line 125, in safe_load
    return load(stream, SafeLoader)
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/yaml/__init__.py", line 81, in load
    return loader.get_single_data()
           ~~~~~~~~~~~~~~~~~~~~~~^^
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/yaml/constructor.py", line 49, in get_single_data
    node = self.get_single_node()
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/yaml/composer.py", line 36, in get_single_node
    document = self.compose_document()
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/yaml/composer.py", line 55, in compose_document
    node = self.compose_node(None, None)
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/yaml/composer.py", line 84, in compose_node
    node = self.compose_mapping_node(anchor)
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/yaml/composer.py", line 127, in compose_mapping_node
    while not self.check_event(MappingEndEvent):
              ~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/yaml/parser.py", line 98, in check_event
[... 30 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import os
p=os.environ['TMPDIR']+'/dev/record.py'; s=open(p).read()
s=s.replace("class D(yaml.SafeDumper):\n    def increase_indent(self,flow=False,indentless=False): return super().increase_indent(flow,True)\n","class D(yaml.SafeDumper): pass\n")
open(p,'w').write(s)
p='questions/boran-2019.yaml'; s=open(p).read().rstrip('\n')+'''
- claim: fig6-plv-maintenance-over-encoding
  asked: 2026-12-28
  question: >-
    The criteria of fig6-plv-maintenance-over-encoding, fig6-power-unchanged-individual-band and
    fig6i-plv-posterior-gradient use the individual frequency band of fig6-plv-all-subjects, the run
    of bins with significant PLV. The Methods give the name individual frequency band to the band in
    which the PLV differs between set sizes, and say that further analysis used it. Should the band
    be an open detail with both readings for these claims (and for the bins that count in
    fig6-plv-workload-eight-of-nine and soz-plv-no-difference)?
  passage: >-
    "The edges of this individual frequency band (black bar in Fig. 5E) are presented in table S1,
    and further analysis focused on this individual frequency band" (Methods, Phase-locking value);
    "we used the frequency bins of significant PLV to define an individual frequency band" (Results).
  why: >-
    With averaged tapers and channels by name, the maintenance test passes in 3 to 6 of nine subjects
    in the PLV band and in 1 to 4 in the workload band. EEG and iEEG power are both unchanged in at
    least five subjects in 15 of 24 combinations of the open details with the PLV band and in 22 of 24
    with the workload band, so the band can decide the outcome of the power claim. Found by the
    verifier in round 1.
- claim: fig2c-load-dependent-maintenance-neurons
  asked: 2026-12-28
  question: >-
    The claim lists 15 +/- 1.5% of hippocampal maintenance neurons as an expected value, but the
    criterion judges only the count (21 +/- 2.1) and the tests. Is the percentage meant to be judged?
  passage: >-
    "15% of hippocampal maintenance neurons (21 neurons)" (statement of the claim).
  why: >-
    The reading that reproduces the claim gives 22 neurons, within tolerance, and 17.9%, outside it.
    The reading with 15.6% (20 of 128) is partial because amygdala is significant too. Found by the
    verifier in round 1; it does not change the outcome under the criterion as written.
- claim: figs3d-hippocampus-loadings
  asked: 2026-12-28
  question: >-
    The statement excepts the first three ranks, where entorhinal neurons had the highest loading, but
    the criterion does not judge that part. Should it?
  passage: >-
    "hippocampal neurons had higher loadings than entorhinal and amygdala neurons at each rank except
    the first three, where entorhinal neurons had the highest loading" (statement of the claim).
  why: >-
    For dPC2, the reading that reproduces the claim, hippocampal neurons are highest at the first three
    ranks too, so the exception is not seen there. Found by the verifier in round 1; it does not change
    the outcome under the criterion as written.
'''
open(p,'w').write(s)
E
python3 $TMPDIR/dev/record.py && sed -n 25,75p attempts/boran-2019-01.yaml && python tools/entry.py check entries/boran-2019 2>&1 | tail; python3 -c "
import yaml;print(len(yaml.safe_load(open('questions/boran-2019.yaml'))['questions']))"; ls tools | grep -i valid; grep -n 'lock' tools/entry.py | head -5; date -u
```

```
outcome: reproduced
  notebook: reproduce_boran_2019.ipynb
  output: claim:behavior-accuracy-set-size
  measured:
  - 90.26
  - 93.12
  - 98.44
  - 90.47
  - 85.12
  - 37.28
  notes: >-
    Over the 37 sessions the mean of per-session percentages is 90.26% for IN and 93.12% for OUT trials,
    and 98.44%, 90.47% and 85.12% for set sizes 4, 6 and 8, all within tolerance; pooling trials gives
    the same within 0.4 points. The repeated-measures ANOVA gives F(2, 72) = 37.28 (paper 40.25 +/- 4.03),
    permutation P = 0.0002. The data hold 37 sessions where the paper has 36. With one session left out
    in turn, F ranges from 34.41 to 41.81.
  deviations:
  - 37 sessions and 1487 units, where the paper has 36 sessions and 1526 units.
  - >-
    The ANOVA's permutation scheme (set-size labels shuffled within session, 4999 permutations) is the
[... 39 more lines not kept]
```

**Agent**

Checks pass. Before the 70-minute run, I'll smoke-test the last cell edits with tiny run counts, so a typo can't surface an hour in.

**Agent calls Bash**

```bash
cd  V=executed/boran-2019/.venv/bin/python; python3 - <<'E'
import os
p=os.environ['TMPDIR']+'/dev/runnb.py'; s=open(p).read()
s=s.replace("import __main__\n","""import __main__
if os.environ.get('FAST'):
    d0,r0,c0=S.decode,S.dpca_repeat,S.cv_lambda
    S.decode=lambda F,L,sp,n,rng,**k:d0(F,L,sp,4,rng,**k)
    S.dpca_repeat=lambda kd,X,ra,l,n,rng,**k:r0(kd,X,ra,l,250 if kd=='subsampled' else 4,rng,**k)
    S.cv_lambda=lambda t,z,rng,**k:(0.0025251,S.LAMBDAS,np.ones(26))
""",1).replace("name','.out'","name','.out'")
s=s.replace("sys.argv[1].replace('.ipynb','.out')","sys.argv[1].replace('.ipynb','.fast' if os.environ.get('FAST') else '.out')")
open(p,'w').write(s)
E
(FAST=1 timeout 600 $V $TMPDIR/dev/runnb.py reproduce_boran_2019.ipynb gin,electrode,tables1,eeg-power,fig6-plv-all & FAST=1 timeout 600 $V $TMPDIR/dev/runnb.py reproduce_boran_2019_plv.ipynb & wait); (FAST=1 timeout 600 $V $TMPDIR/dev/runnb.py reproduce_boran_2019_decoding.ipynb;  FAST=1 timeout 600 $V $TMPDIR/dev/runnb.py reproduce_boran_2019_dpca.ipynb); tail -3 $TMPDIR/dev/reproduce_boran_2019_decoding.fast | cut -c1-300; date -u
```

```
reproduce_boran_2019_plv.ipynb done 34 s
71 Traceback (most recent call last):
  File "/tmp/claude-1001/dev/runnb.py", line 36, in _main
    with contextlib.redirect_stdout(b): exec(compile(''.join(c['source']),f'cell{i}','exec'),__main__.__dict__)
                                        ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "cell71", line 36, in <module>
    with contextlib.redirect_stdout(b): exec(compile(''.join(c['source']),f'cell{i}','exec'),__main__.__dict__)
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "cell71", line 6, in power_clusters
    A,D=L('AD.pkl'); S.assets=lambda:A; S.load_all=lambda *a,**k:D; GE=L('GE.pkl'); S.gin_electrodes=lambda *a,**k:GE
                 ^^^^^^^^^^^^
NameError: name 'power_epochs' is not defined

reproduce_boran_2019.ipynb done 95 s
reproduce_boran_2019_decoding.ipynb done 84 s
reproduce_boran_2019_dpca.ipynb done 181 s
region_atlas amygdala, z-scored False: 398 neurons, 500 and 500 null runs; {'median_a': 57.5, 'median_b': 57.5, 'null_median': 37.5, 'null_95': 66.25, 'P_a': 0.4, 'P_a_bonf': 1.0, 'P_b': 0.4, 'P_b_bonf': 1.0}
region_atlas all, z-scored False: 1459 neurons, 500 and 500 null runs; {'median_a': 60.0, 'median_b': 60.0, 'null_median': 40.0, 'null_95': 45.0, 'P_a': 0.2, 'P_a_bonf': 1.0, 'P_b': 0.2, 'P_b_bonf': 1.0}

Mon Dec 28 05:42:34 UTC 2026
```

**Message**

This session is being continued from a previous conversation that ran out of context. The summary below covers the earlier portion of the conversation.


Summary:
## 1. Primary Request and Intent

The user (one message, the task prompt) made me the **author of reproduction attempt `boran-2019-01`** (entry `entries/boran-2019`) and asked me to do the **round-1 revision** (author-revise-1) after the independent verifier's report `transcripts/boran-2019/verifier-1-report.md`, following `docs/protocol.md` step 6 and the rules it refers to:

- For each point in the report: fix what it found, or say why not. Add any output it asked for. Where it disagrees with an outcome, either change the outcome and say why, or keep it and record the disagreement. (Round 1, so outcomes MAY change; `proposed` is for round 2 on.)
- Re-run with `python tools/entry.py all entries/boran-2019` and make every conclusion match the new numbers.
- Record the round under `verifications` in `attempts/boran-2019-01.yaml` (per claim: agreed or not, the outcome it would give, its reason in its own words, what I changed under `response`).
- "Do not commit or push: the workflow commits your changes."
- "do not change a claim's statement, expected values or criterion." Where the verifier reports the claims file misreads the paper, add a question to `questions/boran-2019.yaml`. Missing method details from the paper, citing the passage; unreasonable assumptions: adopt a better-supported choice or block as `methods_underspecified`.
- Prose: plain, **no em dashes, never the word "rather"**. YAML plain scalars must not contain ": ".
- Final message: a short report of what changed in outcomes, what was added/corrected, and anything not done and why.
- **Run every command in the foreground and wait** (nothing left in the background at the end). Time subsets before long commands.
- **Time**: run started 02:29 UTC, is killed at **07:29 UTC**; at **06:44 UTC stop analysing and finish** (record, checks). Last clock reading: **05:36:14 UTC**.

Standing constraints from system messages: bash sandbox (write only in repo and `$TMPDIR`=/tmp/claude-1001; use `$TMPDIR`, not /tmp directly); no `dangerouslyDisableSandbox` unless evidence of sandbox failure; never put the user's private/project details in requests to outside services; untrusted downloads in their own directory; never stage/commit/delete sandbox placeholder files. Use they/them for people. Make slow commands finish sooner (split independent parts, run in parallel in one tool call, check scripts about a minute unless longer needed), still run all checks, do not overload the machine (4 CPUs, 15 GB). Before deleting something not created by me, look at it first. If a commit were ever made: `Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>` (no commits are wanted).

## 2. Key Technical Concepts

- Protocol `pilot-14`. Outcomes: reproduced / partially_reproduced / not_reproduced / blocked; `assumed: true` with a deviation; claims of absence judged on one test. Notebook conclusions begin `**Result: ...**`; cells tagged `claim:<id>`, `sanity`; README and notebook summaries with not/partial outcomes must carry "A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method."
- `tools/entry.py`: lock/check/run/all/handover; notebooks committed WITHOUT outputs; executed copies go to `executed/boran-2019/`; runs notebooks sequentially; 60 min limit per notebook; `run` with nothing changed reuses copies; `handover` builds the verifier's folder.
- Entry venv for dev: `executed/boran-2019/.venv/bin/python` (3.13).

## 3. Files and Code Sections

**Generated by scripts in `$TMPDIR/dev/` (edit these and rebuild, do not hand-edit notebooks/record unless simple):**
- `build.py` (reads originals in `$TMPDIR/dev/orig/`, `texts.py` for code/markdown, `concl.py` dict `C` of conclusions by key, `summ.py` summaries) writes the five notebooks. Run: `python3 $TMPDIR/dev/build.py`.
- `record.py` regenerates `attempts/boran-2019-01.yaml` from git HEAD + `concl.py` (notes = conclusion texts). Run from repo root: `python3 $TMPDIR/dev/record.py`.
- `runnb.py <notebook>`: dev run of a notebook's code cells with cached loads, output in `$TMPDIR/dev/<notebook>.out`.
- Conclusion keys in `C`: neurons-recorded, fig2b, fig2c, fig3e, fig3-probe-onset, fig6-plv, tables1, workload, encoding, power, eeg, hipp-power, neurons-workload, plv-pz, gradient, leftright, soz, fig4e, fig4d, loso, carry, 6v8, fig4f, fig4a, fig4c, fig4b, figs3d, g-sel, g-test, g-pos, g-s1, g-pz, sfc.

**Repo files changed (all by me):**
- `entries/boran-2019/sternberg.py`: helper with corrected PPC, SFC (`sfc_significance`, `_sfc_job`, `spike_field_sums`, `ppc_from_sums`), edge-normalised dPCA, parallel `cv_lambda`/`_cv_job`, `LAMBDAS`, `dpca_lambda(rates,rng,n_rep,lambdas)`, `gin_units`, channel sets, fast PLV tests, docstring updated.
- `entries/boran-2019/reproduce_boran_2019.ipynb` (main; behavior, neurons, EEG/iEEG, PLV), new `reproduce_boran_2019_decoding.ipynb`, `reproduce_boran_2019_dpca.ipynb`, `reproduce_boran_2019_plv.ipynb`, rewritten `reproduce_boran_2019_sfc.ipynb`; **`reproduce_boran_2019_regions_b.ipynb` deleted** (its content is in the decoding and dPCA notebooks).
- `entries/boran-2019/entry.yaml` (five notebooks; runtime_minutes 12/30/21/4/12), `entries/boran-2019/README.md` (table, text, notebook list).
- `attempts/boran-2019-01.yaml` (outcomes, notes, measured, deviations, assumed flags, findings, inputs, `verifications` round 1 with all 36 claims).
- `questions/boran-2019.yaml` (3 new questions: individual band definition on fig6-plv-maintenance-over-encoding; fig2c 15%; figs3d first three ranks).

## 4. Errors and fixes

- A three-notebook parallel dev run hit the 1 h tool timeout (lost 03:40 to 04:41): the dev runner's variable names collided with the notebooks' globals (fixed by wrapping it in a function) and the single-threaded dPCA CV took 2901 s (fixed: parallel repetitions, every fifth lambda and 4 reps for non-adopted readings; now 339 s).
- PLV notebook: pandas Series & list TypeError in PLV_PZ cell, fixed with np.array.
- Decoding prints showed `np.float64(...)`: fixed with float(). PLV tip-label table was truncated: now printed per subject.
- record.py YAML dump bug (custom increase_indent) fixed.
- Earlier: subject 8 session 5 zero trials wrongly counted in power tests (fixed), subject 2 session 5 LFP lacks last two trials (padded NaN).

## 5. Problem Solving: results of dev runs (all notebooks completed with these numbers; conclusions already written from them)

- dev timings with cached loads: main 340 s, decoding 1602 s, dPCA 988 s, PLV 52 s, SFC 121 s; estimated full `entry.py all` about 70 to 77 min (streaming: main loads ~5 min incl. G-Node 86 s + 69 s; SFC LFP ~7 min).
- neurons: G-Node subject 6 session 3 holds 39 units; with fusiform as entorhinal exactly 676/449/401, 1526; 50.9 per session over 30.
- fig4b: under z-score (a) fixation slower than maintenance for every kernel; under z-score (b) maintenance lowest (2.04) with SD 167, 200, 250, but not with FWHM 1000 (fixation 1.56 against 1.62): partially reproduced kept, `assumed: true`.
- fig4c reproduced (200 runs P .0345; 2000 runs P .0005). fig4a 34.4/67.9%. fig4f all neurons 80%, corrected P .19. fig4e 80.5%, corrected .024.
- SFC: 121 neurons, 27/27 bins (P-hat-2, 3 cycles), iEEG above 5%: partial.
- PLV grid: adopted reading unchanged outcomes; per-taper PLV would alter encoding (7 of 9 in one combination) and SOZ; power passes in 15 of 24 readings.
- **Outcome changes: only neurons-recorded, not_reproduced to partially_reproduced.** fig6-power kept not_reproduced (verifier: partial), disagreement recorded. `assumed: true` now only on fig6-plv-maintenance-over-encoding, fig6-power, soz, fig4b.

**After the dev runs, small code changes were made that have not been executed:** DEC_4F order/pops (unnormalized only for region (a)), DP_BC has three extra z-score (b) kernel configurations at the end (SD 167, 250, FWHM), PLV tip print, float formatting in show()/power_clusters. The earlier numbers should not shift (seeded, order preserved), but the final run must confirm.

**Checks run:** no em dash or "rather" in the entry files (grep clean); no TODO in notebooks; `python tools/entry.py check entries/boran-2019`: **0 error(s)** at 05:36 UTC after record.py; questions file parses with 4 questions; record YAML round-trips. The full `entry.py all` has NOT yet been run.

## 6. All user messages

- The single task prompt, whose requirements are given in full in section 1 (author revision of `boran-2019-01` after verifier round 1; do not commit or push; do not change claims; foreground commands; writing rules; time limits 02:29/06:44/07:29 UTC; short final report). No other user messages.

## 7. Pending Tasks

1. Run `python tools/entry.py all entries/boran-2019` now, in the foreground, with a tool timeout of up to 7200000 ms but wrapped so it cannot pass about 07:12 UTC (e.g. `timeout`), since a 1 h default would cut it off. Expected to end about 06:50 to 06:55.
2. Compare all executed numbers with conclusions, record, README (diff executed outputs against `$TMPDIR/dev/*.out`); check the new DP_BC z-score (b) kernels agree with the fig4b text, SFC and PLV streamed data equal the cached. If text needs fixing, edit `concl.py`, rerun `build.py` and `record.py` (markdown-only changes make executed copies stale; check whether `entry.py check` minds; do not rerun everything if time is short, say so in the report).
3. Adjust `runtime_minutes` in entry.yaml and README minutes if they differ much.
4. Confirm committed notebooks have no outputs; run `python tools/entry.py check entries/boran-2019`; build `python tools/entry.py handover entries/boran-2019` if appropriate; final grep for em dashes/"rather".
5. Final short report to the user.

## 8. Current Work

Just finished writing the notebooks, README, entry.yaml, questions and the record (with the verification round), and `tools/entry.py check` passed with 0 errors at 05:36:14 UTC. No background process is running. The next action is the full entry run.

## 9. Optional Next Step

Start the full run at once: "Re-run with `python tools/entry.py all entries/boran-2019` and make every conclusion match the new numbers." Then verify the conclusions against the executed outputs, recheck, and give the final short report before 07:29 UTC.

If you need specific details from before compaction, read the full transcript at: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/314f728d-69a0-4b9a-b596-602e43f95af6.jsonl

If you need specific details from before compaction (like exact code snippets, error messages, or content you generated), read the full transcript at: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/314f728d-69a0-4b9a-b596-602e43f95af6.jsonl
Continue the conversation from where it left off without asking the user any further questions. Resume directly — do not acknowledge the summary, do not recap what was happening, do not preface with "I'll continue" or similar. Pick up the last task as if the break never happened.

The messages after this summary are the most recent messages from before compaction, kept verbatim. The summary was written without seeing them, so something it says has not happened yet may already have happened in them.

**Agent**

The NameError needs checking: either the subset I picked skipped the defining cell, or it's a real bug.

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import json,re
n=json.load(open('entries/boran-2019/reproduce_boran_2019.ipynb'))
for i,c in enumerate(n['cells']):
    s=''.join(c['source'])
    if c['cell_type']=='code' and re.search('power_epochs',s): print(i,c['metadata'].get('tags'),[l for l in s.split('\n') if 'power_epochs' in l][:4])
E
diff <(sed 's/[0-9.]* s$//' $TMPDIR/dev/reproduce_boran_2019_plv.out) <(sed 's/[0-9.]* s$//' $TMPDIR/dev/reproduce_boran_2019_plv.fast) | head -20
grep -n "argparse\|add_argument\|add_parser" tools/entry.py; df -h . | tail -1; date -u
```

```
68 ['claim:fig6-power-unchanged-individual-band'] ['def power_epochs(sj, mask, chan_kind, ci, period=I_LAST2):', '    P = np.concatenate([power_epochs(sj, m8, chan_kind, ci), power_epochs(sj, m4, chan_kind, ci)])']
71 ['claim:fig5-subject1-eeg-power-workload'] ['    P8, P4 = power_epochs(sj, m8, chan_kind, ci), power_epochs(sj, m4, chan_kind, ci)']
8,17c8,16
< subject
< 01    AHL Hipp, Left Hippocampus rHipp, rostral hipp...
< 02    AHL Hipp, Left Hippocampus cHipp, caudal hippo...
< 03    AHL Hipp, Left Hippocampus rHipp, rostral hipp...
< 04    AHL Hipp, Left Hippocampus cHipp, caudal hippo...
< 05    AHL Hipp, Left Hippocampus cHipp, caudal hippo...
< 06    AHL Hipp, Left Hippocampus rHipp, rostral hipp...
< 07    AHL Hipp, Left Hippocampus rHipp, rostral hipp...
< 08    AHL Hipp, Left Hippocampus rHipp, rostral hipp...
< 09    AHL Hipp, Left Hippocampus rHipp, rostral hipp...
---
>   01 AHL: Hipp, Left Hippocampus rHipp, rostral hippocampus; AL: Amyg, Left Amygdala mAmyg, medial amygdala; ECL: Amyg, Right Amygdala mAmyg, medial amygdala; LR: Amyg, Left Amygdala mAmyg, medial amygdala; PHL: Hipp, Left Hippocampus cHipp, caudal hippocampus; PHR: Hipp, Right Hippocampus cHipp, caudal hippocampus
>   02 AHL: Hipp, Left Hippocampus cHipp, caudal hippocampus; AHR: FuG, Right Fusiform Gyrus A20rv, rostroventral area 20; AL: Amyg, Left Amygdala lAmyg, lateral amygdala; AR: Amyg, Right Amygdala mAmyg, medial amygdala; ECL: PhG, Left Parahippocampal Gyrus A35-36r, rostral area 35-36; ECR: PhG, Right Parahippocampal Gyrus A35-36r, rostral area 35-36; PHL: Hipp, Left Hippocampus cHipp, caudal hippocampus; PHR: Hipp, Right Hippocampus cHipp, caudal hippocampus
>   03 AHL: Hipp, Left Hippocampus rHipp, rostral hippocampus; AHR: Hipp, Right Hippocampus rHipp, rostral hippocampus; AL: Amyg, Left Amygdala mAmyg, medial amygdala; ECL: PhG, Left Parahippocampal Gyrus TI, area TI (temporal agranular insular cortex); PHL: Hipp, Left Hippocampus cHipp, caudal hippocampus
>   04 AHL: 
[... 17 more lines not kept]
```

**Agent**

That error came only from the subset I picked, because the cell that defines the function wasn't selected. Everything else ran, so I'm starting the full run now, capped to end by about 07:10.

**Agent calls Bash**

```bash
cd  date -u; timeout 5200 python tools/entry.py all entries/boran-2019 > $TMPDIR/dev/all.log 2>&1; echo rc $?; tail -30 $TMPDIR/dev/all.log | cut -c1-400; ls -la executed/boran-2019; date -u
```

```
Mon Dec 28 05:43:17 UTC 2026
rc 124
Installed kernelspec registry-boran-2019 in executed/boran-2019/.venv/share/jupyter/kernels/registry-boran-2019
total 404
drwxr-xr-x 3 runner runner   4096 Dec 28 06:20 .
drwxr-xr-x 3 runner runner   4096 Dec 28 02:41 ..
drwxr-xr-x 5 runner runner   4096 Dec 28 05:43 .venv
-rw-r--r-- 1 runner runner 254666 Dec 28 05:53 reproduce_boran_2019.ipynb
-rw-r--r-- 1 runner runner  47364 Dec 28 06:20 reproduce_boran_2019_decoding.ipynb
-rw-r--r-- 1 runner runner  54505 Dec 28 01:54 reproduce_boran_2019_regions_b.ipynb
-rw-r--r-- 1 runner runner  30027 Dec 28 01:41 reproduce_boran_2019_sfc.ipynb
-rw-r--r-- 1 runner runner    393 Dec 28 01:54 result.json
Mon Dec 28 07:09:57 UTC 2026
```

**Agent calls Bash**

```bash
cd  ps aux --sort=-%cpu | grep -v "ps aux" | head -5 | cut -c1-160; grep -n "^def \|nbclient\|NotebookClient\|environ\|THREAD" tools/entry.py | sed -n 1,80p; grep -n "THREAD\|environ" $TMPDIR/dev/runnb.py entries/boran-2019/sternberg.py; grep -n "def cv_lambda" -B22 -A32 entries/boran-2019/sternberg.py; cat executed/boran-2019/result.json
```

```
USER         PID %CPU %MEM    VSZ   RSS TTY      STAT START   TIME COMMAND
runner         6  0.0  0.0  17596  8336 ?        S    07:10   0:00 head -5
runner         7  0.0  0.0  17536  8420 ?        S    07:10   0:00 cut -c1-160
3:    python tools/entry.py lock  entries/<name>   # pin the environment
6:    python tools/entry.py run   entries/<name>   # execute every notebook from a clean environment
25:`run` builds a fresh virtual environment from the lock file and executes each
26:notebook through a Jupyter kernel installed in that environment, in the entry
88:def dataset_id(record: dict) -> str | None:
97:def dataset_ids(record: dict) -> list[str]:
102:def claims_paths() -> list[Path]:
108:def claims_target(data: dict) -> tuple:
113:def lookup(index: dict, attempt: dict):
122:def schema(name: str) -> Draft202012Validator:
133:def _parsed(text: str):
141:def _schema_errors(text: str, schema_name: str) -> tuple[str, ...]:
147:def load(report: Report, path: Path):
155:def validate(report: Report, path: Path, schema_name: str) -> dict | None:
164:def _plain(value):
175:def code_of(notebook_path: Path) -> str:
182:def check(entry_dir: Path) -> Report:
[... 102 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n '/^def run/,/^def /p' tools/entry.py | head -190; grep -n " s$\|cell" $TMPDIR/dev/reproduce_boran_2019_dpca.out | tail -30 | cut -c1-150
```

```
def run(entry_dir: Path, output_dir: Path, timeout: int, max_minutes: float, fresh: bool = False) -> int:
    entry = yaml.safe_load((entry_dir / "entry.yaml").read_text())
    stamp = None if fresh else reusable(entry_dir, output_dir, max_minutes)
    if stamp:
        when = time.strftime("%Y-%m-%d %H:%M UTC", time.gmtime(stamp["finished"]))
        for r in stamp["results"]:
            print(f"pass  {r['notebook']}  ({r['seconds']} s, reused)")
        print(f"reused the executed copies of {when}: nothing the run reads has changed since (hash "
              f"{stamp['hash'][:12]}). Nothing was executed and no environment was built; --fresh runs it again.")
        return 0
    (output_dir / STAMP).unlink(missing_ok=True)   # whatever is there is no longer what a run left
    output_dir.mkdir(parents=True, exist_ok=True)
    venv = (output_dir / ".venv").resolve()
    python = venv / "bin" / "python"
    # A kernel of the entry's own environment, under a name no other kernel on the machine has, so
    # nbconvert cannot pick up some other "python3" kernel (a user's or a conda install's).
    kernel = f"registry-{entry_dir.name}"
    for cmd in (["uv", "venv", "--quiet", "--clear", "--python", python_of(entry_dir), str(venv)],
                ["uv", "pip", "install", "--quiet", "--python", str(python),
                 "-r", str(entry_dir / "requirements.lock.txt"), *HARNESS],
[... 39 more lines not kept]
```

**Agent calls Bash**

```bash
cd  date -u; grep -n "^import\|^from" entries/boran-2019/sternberg.py; python3 - <<'E'
import json,glob
for f in sorted(glob.glob('entries/boran-2019/*.ipynb')):
    n=json.load(open(f)); c=[c for c in n['cells'] if c['cell_type']=='code'][0]
    print(f,repr(''.join(c['source'])[:500]))
E
grep -n "import numpy" $TMPDIR/dev/build.py $TMPDIR/dev/texts.py
```

```
Mon Dec 28 07:10:13 UTC 2026
56:from __future__ import annotations
58:import re
59:from concurrent.futures import ThreadPoolExecutor
61:import h5py
62:import numpy as np
63:import pandas as pd
64:import remfile
65:import requests
66:from scipy.signal.windows import dpss
entries/boran-2019/reproduce_boran_2019.ipynb 'import time\nimport warnings\nimport numpy as np\nimport pandas as pd\nfrom scipy import stats\nimport matplotlib.pyplot as plt\nimport sternberg as S\nwarnings.filterwarnings("ignore", category=RuntimeWarning)\npd.set_option("display.width", 200)\npd.set_option("display.max_columns", 30)\npd.set_option("display.max_rows", 200)'
entries/boran-2019/reproduce_boran_2019_decoding.ipynb 'import time\nimport warnings\nimport numpy as np\nimport pandas as pd\nfrom scipy import stats\nimport matplotlib.pyplot as plt\nimport sternberg as S\nwarnings.filterwarnings("ignore", category=RuntimeWarning)\npd.set_option("display.width", 200)\npd.set_option("display.max_columns", 30)\npd.set_option("display.max_rows", 200)'
entries/boran-2019/reproduce_boran_2019_dpca.ipynb 'import time\nimport warnings\nimport numpy as np\nimport pandas as pd\nfrom scipy import stats\nimport matplotlib.pyplot as plt\nimport sternberg as S\nwarnings.filterwarnings("ignore", category=RuntimeWarning)\npd.set_option("display.width", 200)\npd.set_option("display.max_columns", 30)\npd.set_option("display.max_rows", 200)'
entries/boran-2019/reproduce_boran_2019_plv.ipynb 'import re\nimport time\nimport warnings\nimport numpy as np\nimport pandas as pd\nfrom scipy import stats\nimport sternberg as S\nwarnings.filterwarnings("ignore", category=RuntimeWarning)\npd.set_option("display.width", 220)\npd.set_option("display.max_columns", 30)\npd.set_option("display.max_rows", 300)'
entries/boran-2019/reproduce_boran_2019_sfc.ipynb 'import time\nimport numpy as np\nimport pandas as pd\nimport sternberg as S\npd.set_option("display.width", 200)\npd.set_option("display.max_rows", 200)'
/tmp/claude-1001
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 - <<'E'
f='entries/boran-2019/reproduce_boran_2019_dpca.ipynb'
s=open(f).read()
a='"import time\\n",'
assert s.count(a)==1
i=s.index(a); ind=s[s.rfind('\n',0,i)+1:i]
s=s.replace(a,'"import os\\n",\n'+ind+'"os.environ[\\"OMP_NUM_THREADS\\"] = os.environ[\\"OPENBLAS_NUM_THREADS\\"] = \\"1\\"   # the repetitions run in parallel processes; set before numpy loads\\n",\n'+ind+a)
open(f,'w').write(s)
import json; print(''.join([c for c in json.load(open(f))['cells'] if c['cell_type']=='code'][0]['source'])[:260])
E
cat > $TMPDIR/dev/thr.py <<'E'
import sys,time; sys.path.insert(0,'entries/boran-2019')
import numpy as np, sternberg as S
r=np.random.default_rng(0)
tr=[[r.normal(size=(12,80)) for _ in range(3)] for _ in range(1400)]; z=[(0.,1.)]*1400
t=time.time(); l,_,m=S.cv_lambda(tr,z,r,n_rep=4,lambdas=S.LAMBDAS[::12]); print(sys.argv[1],round(time.time()-t,1),'s',l,m,flush=True)
E
V=$PWD/executed/boran-2019/.venv; O=$PWD/executed/boran-2019; T=$TMPDIR/dev
nb(){ s=$(date +%s); (cd entries/boran-2019; JUPYTER_PATH=$V/share/jupyter timeout 840 $V/bin/python -m jupyter nbconvert --to notebook --execute --ExecutePreprocessor.timeout=3600 --ExecutePreprocessor.kernel_name=registry-boran-2019 --output-dir $O --output $1 $1 > $T/$1.log 2>&1); echo "$1 rc $? $(( $(date +%s)-s )) s"; }
nb reproduce_boran_2019_plv.ipynb & nb reproduce_boran_2019_sfc.ipynb &
(OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 timeout 60 $V/bin/python $T/thr.py one; echo rc $?; timeout 100 $V/bin/python $T/thr.py default; echo rc $?) &
wait; date -u
```

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/dev/cmp.py <<'E'
import json,os,re,sys
T=os.environ['TMPDIR']+'/dev/'
num=lambda s:re.findall(r'-?\d+\.?\d*(?:e-?\d+)?',s)
for k in ['','_decoding','_plv','_sfc']:
    f='reproduce_boran_2019'+k+'.ipynb'
    try: n=json.load(open('executed/boran-2019/'+f))
    except Exception as e: print(f,e); continue
    src=json.load(open('entries/boran-2019/'+f))
    same=[''.join(a['source']) for a in n['cells']]==[''.join(a['source']) for a in src['cells']]
    out=''.join(''.join(o.get('text',[])) if o['output_type']=='stream' else ''.join(o.get('data',{}).get('text/plain',[])) +'\n' for c in n['cells'] if c['cell_type']=='code' for o in c['outputs'])
    dev=open(T+f.replace('.ipynb','.out')).read()
    from collections import Counter
    dl=Counter(' '.join(num(l)) for l in dev.split('\n'))
    miss=[l for l in out.split('\n') if num(l) and ' '.join(num(l)) not in dl]
    print('==',f,'source same',same,'lines',len(out.split('\n')),'not in dev',len(miss))
    for l in miss[:25]: print('   ',l[:260])
E
python3 $TMPDIR/dev/cmp.py
```

```
import os
os.environ["OMP_NUM_THREADS"] = os.environ["OPENBLAS_NUM_THREADS"] = "1"   # the repetitions run in parallel processes; set before numpy loads
import time
import warnings
import numpy as np
import pandas as pd
from scipy import stats
import matplotli
one 8.4 s 0.0016834112196028232 [1.42901586 1.4290147  1.42844525]
rc 0
rc 124
reproduce_boran_2019_plv.ipynb rc 0 161 s
reproduce_boran_2019_sfc.ipynb rc 0 610 s
Mon Dec 28 07:20:36 UTC 2026
```

```
== reproduce_boran_2019.ipynb source same True lines 1029 not in dev 49
    read 2333 MB of EEG and iEEG in 45 s (52.2 MB/s with 20 processes)
    subject 1, trials correct, range (4, 30), Pz (n8 = 55, n4 = 61): positive clusters (from, to Hz, mass, P) [(4.0, 5.0, 7.4, 0.1848), (8.5, 14.5, 41.3, 0.002), (17.5, 22.5, 31.0, 0.007), (24.5, 24.5, 2.0, 0.5045), (30.0, 30.0, 2.1, 0.4745)]; significant and over
    subject 1, trials correct, range (4, 30), Fz (n8 = 55, n4 = 61): positive clusters (from, to Hz, mass, P) [(4.0, 7.0, 15.2, 0.0689), (8.0, 14.0, 46.8, 0.002), (16.5, 16.5, 2.1, 0.5105)]; significant and overlapping (8, 12.5): True
    subject 1, trials correct, range (1, 40), Pz (n8 = 55, n4 = 61): positive clusters (from, to Hz, mass, P) [(2.5, 5.0, 14.4, 0.1089), (8.5, 14.5, 41.3, 0.005), (17.5, 22.5, 31.0, 0.016), (24.5, 24.5, 2.0, 0.6064), (30.0, 33.0, 20.2, 0.0579), (36.5, 38.5, 11.3, 
    subject 1, trials correct, range (1, 40), Fz (n8 = 55, n4 = 61): positive clusters (from, to Hz, mass, P) [(2.5, 7.0, 21.7, 0.044), (8.0, 14.0, 46.8, 0.005), (16.5, 16.5, 2.1, 0.6164), (32.0, 32.0, 2.2, 0.5275)]; significant and overlapping (8, 12.5): True
    subject 1, trials all, range (4, 30), Pz (n8 = 64, n4 = 61): positive clusters (from, to Hz, mass, P) [(4.0, 5.0, 7.3, 0.1818), (8.5, 13.0, 34.1, 0.004), (19.0, 22.5, 23.9, 0.021)]; significant and overlapping (8.5, 16): True
    subject 1, trials all, range (4, 30), Fz (n8 = 64, n4 = 61): positive clusters (from, to Hz, mass, P) [(4.0, 4.0, 2.2, 0.4316), (5.0, 7.0, 10.3, 0.1399), (8.0, 12.5, 39.8, 0.002), (13.5, 14.0, 4.9, 0.2927), (16.5, 16.5, 2.1, 0.5095)]; significant and overlappi
    subject 1, trials all, range (1, 40), Pz (n8 = 64, n4 = 61): positive clusters (from, to Hz, mass, P) [(3.0, 5.0, 11.8, 0.1708), (8.5, 13.0, 34.1, 0.021), (19.0, 22.5, 23.9, 0.049), (30.5, 33.0, 17.0, 0.1049), (37.0, 38.5, 8.3, 0.2428)]; significant and overla
    subject 1, trials all, range (1, 40), Fz (n8 = 64, n4 = 61): positi
[... 58 more lines not kept]
```

**Agent calls Bash**

```bash
cd  date -u; python3 - <<'E'
import json,os,re
T=os.environ['TMPDIR']+'/dev/'
def nums(s):
    s=re.sub(r'np\.(float|int)64\(([^)]*)\)',r'\2',s); return [float(x) for x in re.findall(r'-?\d+\.?\d*(?:e-?\d+)?',s)]
for k in ['','_decoding']:
    f='reproduce_boran_2019'+k+'.ipynb'; n=json.load(open('executed/boran-2019/'+f))
    out=''.join(''.join(o.get('text',[])) if o['output_type']=='stream' else ''.join(o.get('data',{}).get('text/plain',[]))+'\n' for c in n['cells'] if c['cell_type']=='code' for o in c['outputs'])
    dev=[nums(l) for l in open(T+f.replace('.ipynb','.out')) if nums(l)]
    bad=[]
    for l in out.split('\n'):
        a=nums(l)
        if a and not any(len(a)==len(b) and all(abs(x-y)<=0.00051+0.00001*abs(y) for x,y in zip(a,b)) for b in dev): bad.append(l)
    print(f,len(bad)); [print('  ',b[:330]) for b in bad[:14]]
E
grep -n -i "z-score (b)\|zscore b\|167\|FWHM" $TMPDIR/dev/reproduce_boran_2019_dpca.fast | cut -c1-330 | head -20
diff $TMPDIR/dev/reproduce_boran_2019_dpca.out $TMPDIR/dev/reproduce_boran_2019_dpca.fast | grep '^[<>]' | cut -c1-200 | head -40
```

```
Mon Dec 28 07:20:48 UTC 2026
reproduce_boran_2019.ipynb 2
   read 2333 MB of EEG and iEEG in 45 s (52.2 MB/s with 20 processes)
        02      F3 [(1.0, 19.5, 203.2, 0.001), (20.5, 28.0, 47.2, 0.009)]                           []  F4                          [(1.0, 37.5, 325.3, 0.001)]         NaN                       NaN
reproduce_boran_2019_decoding.ipynb 0
19:SD 167 ms: constant 100 Hz after smoothing, first bin 100.0000, middle 100.0000, last 100.0000; with zero padding the first bin would be 52.4
22:FWHM 1000 ms: constant 100 Hz after smoothing, first bin 100.0000, middle 100.0000, last 100.0000; with zero padding the first bin would be 51.2
25:SD 167 ms, z-score (a): cross-validated lambda 0.0025 (largest of the grid 0.0025), error at it 1.0000, at the smallest lambda 1.0000 (5 s)
26:SD 167 ms, z-score (b): cross-validated lambda 0.0025 (largest of the grid 0.0025), error at it 1.0000, at the smallest lambda 1.0000 (5 s)
28:SD 200 ms, z-score (b): cross-validated lambda 0.0025 (largest of the grid 0.0025), error at it 1.0000, at the smallest lambda 1.0000 (5 s)
30:SD 250 ms, z-score (b): cross-validated lambda 0.0025 (largest of the grid 0.0025), error at it 1.0000, at the smallest lambda 1.0000 (5 s)
31:FWHM 1000 ms, z-score (a): cross-validated lambda 0.0025 (largest of the grid 0.0025), error at it 1.0000, at the smallest lambda 1.0000 (6 s)
32:FWHM 1000 ms, z-score (b): cross-validated lambda 0.0025 (largest of the grid 0.0025), error at it 1.0000, at the smallest lambda 1.0000 (6 s)
38:   SD 167 ms a cross-validated    31.6     63.0     time/set size/time                 [2, 6] [0, 180, 180]        [77, 137, 146]                        False
39:   SD 167 ms a            none    31.6     63.0     time/set size/time                 [2, 6] [0, 180, 180]        [77, 137, 146]                        False
40:   SD 167 ms b cross-validated    18.3     50.9     time/set size/time                 [2, 5] [0, 180, 180]       [102, 119, 139]                       
[... 49 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n "fig4b" $TMPDIR/dev/concl.py | cut -c1-3000 | head; cat entries/boran-2019/entry.yaml; grep -n "minute\|entry.py" entries/boran-2019/README.md; git diff --stat -- entries attempts questions; grep -n "^[a-z_]*:" attempts/boran-2019-01.yaml; grep -n "entry.py all\|minutes\|dev run" attempts/boran-2019-01.yaml | cut -c1-250; git check-ignore executed; python3 -c "
import json,glob
for f in glob.glob('entries/boran-2019/*.ipynb'): print(f,sum(len(c.get('outputs',[])) for c in json.load(open(f))['cells']))"
```

```
27:C['fig4b']='''Partially reproduced under one reading, resting on an assumption.** With the whole-trial SD z-score (reading (b)) speed is lowest during maintenance (2.04, against fixation 2.33, encoding 2.68 and retrieval 3.36 or 2.80; P = 0.0005 for each), but highest during retrieval, not encoding. With the fixation-SD z-score (reading (a)) maintenance is not the lowest: with the smoothing corrected at the trial's edges, the fixation speed (0.45, or 0.52 for the part whose smoothing window lies inside the trial) is below maintenance (0.63) under every kernel. That part of the earlier result came from zero padding. The kernel is assumed (SD 200 ms); with a full width at half maximum of 1000 ms reading (b) puts the whole fixation period slightly below maintenance too.'''
schema_version: 1
name: boran-2019
type: reproduction
title: Persistent hippocampal firing and hippocampal-cortical coupling in verbal working memory (Boran et al. 2019)
description: Tests the findings of Boran, Fedele, Klaver, Hilfiker, Stieglitz, Grunwald and Sarnthein
  (2019) on dandiset 000574, which holds the units, scalp EEG, hippocampal and other iEEG and
  microwire LFP of nine epilepsy patients performing a modified Sternberg task (37 sessions). It
  tests behavior, unit counts and sorting quality, maintenance and probe neurons, population
  decoding, dPCA state space, scalp EEG and hippocampal iEEG power, and hippocampal-scalp phase
  locking and spike-field coherence. Electrode labels are checked against the G-Node deposit of the data descriptor.
license: Apache-2.0
notebooks:
- path: reproduce_boran_2019.ipynb
  title: Reproducing Boran et al. (2019) from dandiset 000574
  runtime_minutes: 12
- path: reproduce_boran_2019_decoding.ipynb
  title: Population decoding claims (Boran et al. 2019, dandiset 000574)
  runtime_minutes: 30
- path: reproduce_boran_2019_dpca.ipynb
[... 48 more lines not kept]
```

**Agent**

Decoding matches completely, and main differs in one row. I'll check that row and the new z-score (b) kernels, and find where in the record and README to state that the dPCA run is incomplete.

**Agent calls Bash**

```bash
cd  date -u; grep -n "F3 \[(1.0, 19.5" $TMPDIR/dev/reproduce_boran_2019.out; sed -n '/claim:fig4b/,$p' $TMPDIR/dev/reproduce_boran_2019_dpca.fast | grep -A12 "z-score (b)" | cut -c1-420 | head -40; sed -n 40,60p entries/boran-2019/README.md; sed -n 1047,1066p attempts/boran-2019-01.yaml; sed -n 12,22p attempts/boran-2019-01.yaml; grep -n -A14 "fig4b-speed" attempts/boran-2019-01.yaml | tail -16; python3 -c "
import json;s=json.load(open('schemas/attempt.schema.json'));print(json.dumps(s['properties']['verifications'])[:2500])"
```

```
Mon Dec 28 07:20:57 UTC 2026
979:     02      F3 [(1.0, 19.5, 203.2, 0.000999), (20.5, 28.0, 47.2, 0.008991), (30.5, 34.5, 23.4, 0.04995)]                              []  F4                             [(1.0, 37.5, 325.3, 0.000999)]         NaN                          NaN
999:     02      F3 [(1.0, 19.5, 218.2, 0.000999), (20.5, 28.5, 50.1, 0.006993)]                              []  F4                             [(1.0, 37.5, 341.2, 0.000999)]                           NaN                           NaN
== SD 200 ms, z-score (b), lambda cross-validated, regions (a)
  200 runs, speed: fixation 2.346, fixation, kernel inside 2.749, encoding 2.697, maintenance 2.050, retrieval_a 3.347, retrieval_b 2.781
     maintenance against fixation t = -17.5, P = 0.0005; fixation, kernel inside t = -32.2, P = 0.0005; encoding t = -47.2, P = 0.0005; retrieval_a t = -87.8, P = 0.0005; retrieval_b t = -59.4, P = 0.0005; lowest maintenance (a), maintenance (b); highest retrieval_a (a), retrieval_b (b)
  200 runs, distance: fixation 28.926, fixation, kernel inside 27.053, encoding 28.043, maintenance 26.257, retrieval_a 22.956, retrieval_b 25.037
     maintenance against fixation t = -14.0, P = 0.0005; fixation, kernel inside t = -4.0, P = 0.0005; encoding t = -12.1, P = 0.0005; retrieval_a t = 17.6, P = 0.0005; retrieval_b t = 7.2, P = 0.0005; lowest retrieval_a (a), retrieval_b (b); highest fixation (a), fixation (b)
  2000 runs, speed: fixation 2.328, fixation, kernel inside 2.726, encoding 2.701, maintenance 2.056, retrieval_a 3.357, retrieval_b 2.781
     maintenance against fixation t = -18.1, P = 0.0005; fixation, kernel inside t = -34.4, P = 0.0005; encoding t = -54.1, P = 0.0005; retrieval_a t = -96.7, P = 0.0005; retrieval_b t = -66.4, P = 0.0005; lowest maintenance (a), maintenance (b); highest retrieval_a (a), retrieval_b (b)
  2000 runs, distance: fixation 28.811, fixation, kernel inside 26.975, encoding 27.971, maintenance 26.246, retrieval_a 22.853, retrieval_b 24.892

[... 96 more lines not kept]
```

**Agent calls Bash**

```bash
cd  date -u; python3 - <<'E'
import re,yaml
p='entries/boran-2019/README.md'; s=open(p).read()
a="- `reproduce_boran_2019_plv.ipynb`: the phase"
assert s.count(a)==1
s=s.replace(a,"""  Its numbers come from a development run of the same analysis code on cached data. The run through
  `tools/entry.py` was stopped after about 50 minutes in this notebook, because the parallel workers
  each started several threads. The first cell now limits them to one, and the notebook has not been
  run in full since that change.
"""+a); open(p,'w').write(s)
p='attempts/boran-2019-01.yaml'; s=open(p).read(); old=yaml.safe_load(s)
h,v=s.split('\nverifications:',1)
note="The dPCA numbers come from a development run on cached data; the final run of this notebook through tools/entry.py was cut off, its thread setting was then fixed, and it has not been run in full since."
ids=[r['claim'] for r in old['verifications'][-1]['results'] if re.match(r'fig(4a|4b|4c|s3d)',r['claim'])]
print(ids)
for i in ids:
    m=re.search(r'  - claim: '+re.escape(i)+r'\n.*?(?=\n  - claim: |\Z)',v,re.S); b=m.group(0).rstrip('\n')
    k=b.index('    response:'); r=yaml.safe_load(b[k:].replace('    response','response',1))['response'].strip()
    import textwrap
    nb=b[:k]+'    response: >-\n'+textwrap.fill(r+' '+note,105,initial_indent='      ',subsequent_indent='      ',break_long_words=False,break_on_hyphens=False)
    v=v.replace(b,nb,1)
s=h+'\nverifications:'+v; new=yaml.safe_load(s)
for x,y in zip(old['verifications'][-1]['results'],new['verifications'][-1]['results']):
    if x!=y: assert y['response']==' '.join(x['response'].split())+' '+note, (x['claim'])
    
old.pop('verifications');new.pop('verifications'); assert old==new
open(p,'w').write(s)
E
timeout 120 python tools/entry.py check entries/boran-2019 | tail -8
grep -nP "\x{2014}|\brather\b" entries/boran-2019/* attempts/boran-2019-01.yaml questions/boran-2019.yaml | cut -c1-120
grep -n "0\.05" entries/boran-2019/reproduce_boran_2019.ipynb | grep -i "round\|clus\|< 0.05\|<" | cut -c1-220
grep -c "30.5, 34.5" executed/boran-2019/reproduce_boran_2019.ipynb; grep -n "34\.5\|three clusters" $TMPDIR/dev/concl.py | cut -c1-200
python3 -c "
import json
n=json.load(open('entries/boran-2019/reproduce_boran_2019_dpca.ipynb')); print([len(c.get('outputs',[])) for c in n['cells'] if c.get('outputs')])"; git status --short | grep -i "boran\|sandbox" ; date -u
```

```
Mon Dec 28 07:21:13 UTC 2026
['fig4a-dpca-workload-separation', 'fig4b-speed-lowest-maintenance', 'fig4c-distance-largest-maintenance', 'figs3d-hippocampus-loadings']
0 error(s)
grep: entries/boran-2019/__pycache__: Is a directory
788:    "test with 2000 permutations, P < 0.05 and maintenance higher; paired and unpaired readings.\n",
819:    "    sel[\"paired\"].append(bool(p0 < 0.05 and t0 > 0))\n",
820:    "    null_sel[\"paired\"].append((S.perm_p(tr_, t_ref) < 0.05) & (tr_ > 0))\n",
830:    "    sel[\"unpaired\"].append(bool(p0 < 0.05 and t0 > 0))\n",
831:    "    null_sel[\"unpaired\"].append((S.perm_p(tr_, t_ref) < 0.05) & (tr_ > 0))\n",
893:    "maintenance; 1000 permutations). Both need 6/8 higher at P < 0.05. The null shuffles set-size\n",
924:    "                obs_sel.append(bool(S.perm_p(t0, t_ref) < 0.05 and t0 > 0))\n",
925:    "                null_s.append((S.perm_p(tr_, t_ref) < 0.05) & (tr_ > 0))\n",
930:    "                obs_sel.append(bool(p0 < 0.05))\n",
931:    "                null_s.append(pe < 0.05)\n",
966:    "each by a permutation t test (2000 permutations) at P < 0.05. Probe windows: (a) 0 to 1 s\n",
1033:    "                agree.append((pp < 0.05) == (ppar < 0.05))\n",
1034:    "                sel_ = sel_ and (pp < 0.05) and (t0 > 0)\n",
1041:    "            nul.append((t1 > 0) & (p1 < 0.05) & (t2 > 0) & (p2 < 0.05))\n",
1136:    "correct trial (t tests at P < 0.05, P from the t distribution) and the peaks measured on the\n",
1161:    "                if all(t > 0 and p < 0.05 for t, p in tests):\n",
[... 28 more lines not kept]
```

**Agent**

The round-1 revision is written, but **the dPCA notebook has not completed a full run through `tools/entry.py`**. `tools/entry.py check` gives 0 errors, and nothing is committed or running.

**The run**
- **What happened:** `entry.py all` hit my time cap while in the dPCA notebook, after the main and decoding notebooks had finished. I ran the PLV and SFC notebooks separately with the same command it uses, and both finished.
- **Comparison:** those four notebooks match the numbers in the conclusions. The one difference is a cluster at P = 0.04995 in a side table, now excluded by rounding; no conclusion uses it.
- **dPCA cause:** its parallel workers each started several threads. In a small timing test, one thread per worker took 8 s, and the default had not finished after 100 s. The first cell now sets one thread.
- **What the dPCA conclusions rest on:** the numbers for Fig. 4A to 4C and fig. S3d come from a development run on cached data. A shortened run gave the same speed pattern for the added kernels. The README and the record's responses for these four claims say this.
- **Still to do:** `entry.py all` needs another run. `executed/` has no current dPCA copy and still holds an old `result.json` and regions_b copy. I did not build the handover folder.

**Outcomes**
- **Changed:** only `neurons-recorded`, from not reproduced to partially reproduced. The G-Node deposit holds 39 units that the dandiset lacks. With those, and fusiform units counted as entorhinal, the paper's counts come out exactly.
- **Kept, with the disagreement recorded:** `fig6-power-unchanged-individual-band` stays not reproduced; the verifier would say partially.
- **Fig. 4B:** still partially reproduced, but it now rests on an assumed kernel and one of the two z-score readings.

**Corrected and added**
- **Corrections:** dPCA smoothing at the trial edges, the spike-field coherence calculation, and the regularization choice for dPCA.
- **New analyses:** a PLV notebook covering the method details the paper leaves open, with chance rates. The decoding and dPCA claims now have their own notebooks, which replace `reproduce_boran_2019_regions_b.ipynb`.
- **Record:** all 36 claims have the verifier's view and my response.
- **Questions:** I added three to `questions/boran-2019.yaml`: how the individual band is defined, the 15% in Fig. 2C, and the first three ranks in fig. S3d. No claim's statement, expected values or criterion changed.

## End of run

100 turns, 280 minutes, $11.67 at API prices, result: success.
