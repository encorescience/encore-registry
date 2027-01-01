# freedberg-2020 · author-answers · run 52916002798

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; git status --short | head; ls . entries/freedberg-2020 entries/freedberg-2020/* paper 2>/dev/null | head -80; cat questions/freedberg-2020.yaml; wc docs/protocol.md
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f60ff461-7b82-4859-839c-0c221d18b59e/tool-results/bn1uz8piw.txt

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
Thu Dec 31 06:36:39 UTC 2026
?? .bash_profile
?? .bashrc
?? .gitconfig
?? .idea
?? .mcp.json
?? .profile
?? .ripgreprc
?? .vscode
?? .zprofile
?? .zshrc
entries/freedberg-2020/README.md
entries/freedberg-2020/entry.yaml
entries/freedberg-2020/judge.py
entries/freedberg-2020/reproduce_freedberg_2020.ipynb
entries/freedberg-2020/requirements.in
entries/freedberg-2020/requirements.lock.txt
entries/freedberg-2020/tep.py

.:
[... 79 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 40,
 "limit": 400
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
[... 380 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 440
}
```

```
440	  2026-11-06 an author run was killed nine times this way, each time on its
441	  full run, by a helper that read four sequencing libraries at once into
442	  lists of lines. The runner now ends the largest Python process when
443	  almost no memory is free: a command that stops with `Terminated` or
444	  `Killed` was using too much, so read less at once before running it again.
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
[... 361 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/freedberg-2020.yaml; ls attempts attempts/*freedberg* executed summaries | head -60
```

```
<persisted-output>
Output too large (33.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f60ff461-7b82-4859-839c-0c221d18b59e/tool-results/bx0wztqvg.txt

Preview (first 2KB):
# Claims for Freedberg et al. (2020), PLoS ONE, "Identifying site- and stimulation-specific
# TMS-evoked EEG potentials using a quantitative cosine similarity metric",
# doi:10.1371/journal.pone.0216185. Dataset OPENNEURO:ds001849.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-31, protocol as stated in docs/protocol.md.
#
# Text read. The version of record from PubMed Central (PMC6957143, JATS), in
# paper/10.1371-journal.pone.0216185.txt, main text, Methods and figure legends. The publisher's
# JATS file was searched for a supplement, a code link and a correction notice, and has none. No
# PDF was supplied. Figures 1, 4, 5 and 6 were viewed as images from the publisher's site. Values
# read off a figure are marked as such. The shaded bands of Figures 5 and 6 were measured in
# pixels, good to about 2 ms in Figure 6 and 3 ms in Figure 5.
#
# Code read. None. The paper links no code of its own. It names the TESA extension for EEGLAB.
#
# Data the paper used. Twenty healthy volunteers (11 F, mean age 24.3 +/- 3.1 years). Monophasic
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/freedberg-2020/entry.yaml entries/freedberg-2020/README.md; wc entries/freedberg-2020/*; ls -la; git status --short --ignored | head -40
```

```
schema_version: 1
name: freedberg-2020
type: reproduction
title: Similarity of TMS-evoked EEG potentials across sites and sham (Freedberg et al. 2020)
description: Tests the findings of Freedberg, Reeves, Hussain, Zaghloul and Wassermann (2020) on OpenNeuro
  ds001849, the EEG of 20 participants during active and sham TMS over motor, parietal and prefrontal
  cortex. It cleans the recordings with two rounds of ICA, compares the scalp patterns of the evoked
  potentials with a cosine similarity of binarized derivatives, and tests when they are repeatable and
  when they are shared between stimulation sites and between active and sham stimulation.
license: Apache-2.0
python: "3.13"
notebooks:
- path: reproduce_freedberg_2020.ipynb
  title: Reproducing Freedberg et al. (2020) from OpenNeuro ds001849
  runtime_minutes: 26
helpers:
- tep.py
- judge.py
related:
- id: openneuro:ds001849/1.0.2
[... 157 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 25,330p claims/freedberg-2020.yaml
```

```
# M1 Preprocessing (Methods, Data preprocessing). Epochs -1.5 to +3 s around each pulse; -1 to +15 ms
#    removed and filled by cubic interpolation; down-sampled to 1000 Hz; channels with full-epoch
#    kurtosis above 5 removed (on average one per participant and condition, 0 to 3); whole-epoch
#    de-meaning; FastICA (symmetric, tanh) with automated rejection by tesa_compselect; 1-100 Hz
#    zero-phase Butterworth band-pass and 58-62 Hz band-stop; a second FastICA with components
#    rejected by hand by one author; baseline correction from -100 to -10 ms; average reference.
# M2 Hjorth transform of the data before the similarity analysis (Methods, Similarity analysis).
# M3 Similarity (Methods, Similarity analysis, equation 1). For each participant, an average of
#    50 randomly selected trials per condition; the point-to-point difference in each channel set to
#    +1 (increase) or -1 (decrease); at each ms the cosine between the two vectors of channels;
#    1000 random draws of trials, averaged. Within-condition repeatability uses two
#    non-overlapping sets of 50 active trials of one site. The six between-condition comparisons are
#    active M1-PPC, M1-DLPFC and PPC-DLPFC, and active-sham at M1, PPC and DLPFC.
# M4 Epochs compared (Methods, Statistical analyses). Baseline 1500 to 500 ms before the pulse,
#    response 15 to 1015 ms after it, one curve per participant.
# M5 Cluster test (Methods, Statistical analyses). A p-value at each time point; contiguous points
#    with p < 0.05 form a cluster, its size the summed p-values; 1000 permutations, each comparing two
#    random samples of twenty epochs drawn from the pooled baseline and response epochs and keeping
#    the largest cluster; clusters larger than 95% of these are kept. The Methods say twice that the
#    summed quantity is the p-value, so that is the test. A sum of p-values is small when the effect
[... 286 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 330,700p claims/freedberg-2020.yaml; find executed | head -30; ls attempts | grep freedberg; ls docs/agents
```

```
four, comparisons overlap there.
  source: Results, Between-site and between-stimulation similarity, paragraph 1; Figure 6
  quote: no < 80 ms epochs were consistently identified across all comparisons, indicating site-specific
    patterns of activity ... Before 80 ms, an average of two, and a maximum of four, comparisons
    overlapped in their epochs of significant similarity.
  expected:
  - quantity: mean number of comparisons significant at once before 80 ms
    value: 2
    tolerance: 0.5
    unit: comparisons
  - quantity: maximum number of comparisons significant at once before 80 ms
    value: 4
    tolerance: 0.4
    unit: comparisons
  criterion: Clusters as in fig6-common-epochs. At each ms from 15 to 80 ms, the number of the six
    comparisons that are significant. The mean is printed as a whole number, so its tolerance is
    the rounding, 0.5. It can be read as (a) the mean over all time points from 15 to 80 ms or (b)
    the mean over those where at least one comparison is significant; Figure 6 gives about 1.9 and
    2.2, and a maximum of three, or four if two bands that meet near 54 ms share a time point. The finding that no epoch is common to all six is a claim of absence, judged on the
    main readings of O1 to O5. Reproduced when no time point has all six and both numbers are within
[... 197 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,330p attempts/freedberg-2020-01.yaml
```

**Agent calls Bash**

```bash
sed -n 330,900p attempts/freedberg-2020-01.yaml
```

```
preprocessing). The main reading uses the default rules in both rounds; the other adds a review by
    eye by this attempt's author, an AI agent, made before any similarity was computed.
  - Electrode positions are those of MNE's standard 10-05 template, as the dataset has none.
  - sub-07 has 101 usable active M1 pulses, where the paper gives 150. Nine markers with no pulse behind
    them, in four recordings, are left out.
  - Clusters are sized by the sum of their p-values, as the Methods say (Statistical analyses). The usual
    sum of the statistic is a variant that does not decide.
  - The outcome is that of the main readings of O1 to O5 (two-sample t test, baseline sample with the
    same index, nearest four neighbours, interpolated channels, default rules), assumed because the claims
    file gives them as the best supported. All 64 combinations are shown.
  - The random draws and permutations use the seeds of fig5-repeatability-duration (repeatability) and
    fig6-common-epochs (similarity), whose curves this claim shares, and not a seed of its own.
- claim: fig6-first-onset-by-comparison-type
  outcome: partially_reproduced
  notebook: reproduce_freedberg_2020.ipynb
  output: claim:fig6-first-onset-by-comparison-type
  measured:
  - 43.67
  - 95.67
  assumed: true
[... 287 more lines not kept]
```

```
schema_version: 3
id: freedberg-2020-01
datasets:
- archive: openneuro
  id: ds001849
  version: 1.0.2
  doi: 10.18112/openneuro.ds001849.v1.0.2
  relation: primary
paper: doi:10.1371/journal.pone.0216185
date: 2026-12-31
entry: freedberg-2020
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
sed -n 1,360p entries/freedberg-2020/tep.py
```

```
"""TMS-evoked EEG potentials from OpenNeuro ds001849, and the cosine similarity of Freedberg et al. (2020).

Everything is streamed from the pinned snapshot into memory; nothing is written to disk.

Where the parameters come from. M1 to M6 and O1 to O6 are the labels of the opening comment of
claims/freedberg-2020.yaml, which cites the paper's Methods.

From the claims file (the paper's Methods)
  EPOCH, CUT, 1000 Hz, kurtosis 5, FastICA (symmetric, tanh), 1-100 Hz and 58-62 Hz filters,
  baseline -100 to -10 ms, average reference (M1); 50 trials, 1000 draws (M3); BASE and RESP (M4);
  p < 0.05, 1000 permutations, 95% (M5); response above baseline (M6).
From the software the paper names (TESA for EEGLAB, reference 12), read at commit d9d088ee0c6a of
github.com/nigelrogasch/TESA, the newest one before the dataset's files were written (9 April 2019)
  the cubic fitted to 20 ms on each side of the gap (tesa_interpdata); the rules and default
  thresholds of tesa_compselect. TESA changed its muscle rule on 11 April 2019, after the files were
  written, so the earlier rule is used.
From EEGLAB (pop_rejchan, the function that removes channels by kurtosis)
  the kurtosis of a channel is expressed as a z score over channels, with the 10% most extreme
  values at each end left out of the mean and standard deviation. This is an ASSUMPTION: the paper
  says only "a full-epoch kurtosis measurement of 5". The notebook shows the count under both.
[... 340 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 360,700p entries/freedberg-2020/tep.py
```

```
15 dlpfcactive +0:FC6:74 +11:FP2:16
15 m1sham +1:F8:87 +11:F7:318 +7:F8:181
15 ppcsham +13:FP1:217 +9:T7:280
16 m1active -5:FC2:17 -8:CP1:31 +14:F7:82
16 ppcactive -0:FP2:18 +20:O1:21
16 m1sham +7:F8:132 +18:C3:186
16 ppcsham +0:FP2:42 +22:F3:168
17 m1active +15:FC6:35
17 ppcactive +18:FZ:31
17 dlpfcactive +8:FC6:61 +12:T8:89
17 m1sham +18:F8:353 +19:F7:204
17 ppcsham +16:FC5:18
18 m1active -2:FP1:53 -3:C3:93 +11:F3:399 +14:O1:155
18 ppcactive +12:T8:289 +14:FP2:16
18 dlpfcactive +19:FC5:82
18 m1sham +5:FP1:26
18 ppcsham +6:FP1:108 +9:FP1:18
18 dlpfcsham +10:F4:74 +11:FP2:353 +12:F4:245
19 m1active -0:CP1:110 -4:P3:18 -17:O2:219 +19:F3:34
19 ppcactive +20:FC5:290
[... 312 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/freedberg-2020/judge.py
```

```
"""Applies the criteria of claims/freedberg-2020.yaml to the similarity curves made by tep.py.

A combination is (O1 test, O2 baseline, O3 transform, O4 channels, O5 rejection). Every function
takes the kept clusters of one combination as {curve: [(start, end), ...]} in ms after the pulse,
curves 0 to 2 being repeatability (M1, PPC, DLPFC) and 3 to 8 the comparisons of tep.BETWEEN, and
returns (outcome, values). Tolerances are the claims file's.
"""
import itertools
import multiprocessing as mp
from concurrent.futures import ProcessPoolExecutor

import numpy as np

import tep

RANK = {"reproduced": 2, "partially_reproduced": 1, "not_reproduced": 0}
MAIN = ("t", "same index") + tep.MAIN
COMBOS = [MAIN] + [c for c in itertools.product(tep.TESTS, tep.BASELINES, tep.TRANSFORMS[:2], tep.CHANNELS,
                                              ["rules", "eye"]) if c != MAIN]
OUTSIDE = [c[:4] + ("pulse",) for c in COMBOS if c[4] == "rules"]     # round 1 with the pulse rule only
[... 230 more lines not kept]
```

**Agent calls Bash**

```bash
cat docs/agents/author-answers.md; grep -n -i -E "ICA|tesa|artifact" paper/*.txt | cut -c1-2500; cat executed/freedberg-2020/result.json | head -50; ls -la executed/freedberg-2020 executed/freedberg-2020/handover; git log --format='%h %ad %s' -3; ls summaries transcripts | grep freedberg; grep -rn "freedberg" --include=*.y*ml -l . 2>/dev/null | grep -v node_modules | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'E'
import json
nb=json.load(open('entries/freedberg-2020/reproduce_freedberg_2020.ipynb'))
for i,c in enumerate(nb['cells'][:24]):
    print(f"\n#### {i} {c['cell_type']} {c['metadata'].get('tags')} id={c.get('id')}");print(''.join(c['source']))
E
```

```
#### 0 markdown None id=c000
# Reproducing Freedberg et al. (2020) from OpenNeuro ds001849

**Paper.** Freedberg M, Reeves JA, Hussain SJ, Zaghloul KA, Wassermann EM (2020). Identifying site- and
stimulation-specific TMS-evoked EEG potentials using a quantitative cosine similarity metric. *PLoS ONE* 15(1): e0216185.
[doi:10.1371/journal.pone.0216185](https://doi.org/10.1371/journal.pone.0216185). The claims file was written from the
version of record in PubMed Central (PMC6957143). The paper links no code.

**Dataset.** [OPENNEURO:ds001849](https://openneuro.org/datasets/ds001849/versions/1.0.2), snapshot 1.0.2,
doi:10.18112/openneuro.ds001849.v1.0.2. The paper names the accession number and no version. 1.0.2 is the most recent
snapshot, and its CHANGES file says that 1.0.1 and 1.0.2 only added the citation. Files are read at the addresses pinned
to the snapshot, into memory.

**What it holds.** Continuous 30-channel EEG at 5000 Hz of 20 participants in six recordings each: active and sham TMS over
left M1, left posterior parietal cortex (PPC) and right dorsolateral prefrontal cortex (DLPFC). This is all the paper's EEG,
so all 16 claims are tested and none is blocked.

**Method.** The labels M1 to M6 (methods) and O1 to O6 (details the paper leaves open, with the readings it allows) are those
of the opening comment of the claims file. The first reading of each open detail is the main one. Where a criterion says
"under one combination of O1 to O5", the outcome is the best of the 64 combinations; elsewhere it is that of the main one.
[... 377 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
nb=json.load(open('entries/freedberg-2020/reproduce_freedberg_2020.ipynb'))
for i,c in enumerate(nb['cells'][24:],24):
    print(f"\n#### {i} {c['cell_type']} {c['metadata'].get('tags')} id={c.get('id')}");print(''.join(c['source']))
E
```

```
#### 24 markdown None id=c024
**Result: reproduced.** The group curves are largest at 22 ms (M1), 20 ms (PPC) and 19 ms (DLPFC), near the 20 ms of the
paper's Figure 5, and within 18 to 22 ms under every reading of O3 to O5. They then fall, with a second peak before 150 ms, so
the decay is not monotonic. Without the Hjorth transform the maximum moves to 37 ms for M1 and 136 ms for DLPFC.

#### 25 markdown None id=c025
## How long repeatability stays above baseline

`fig5-repeatability-duration`

> Repeatability is significantly above baseline from 15 ms, the end of the interpolated period, to 381 ms for M1, 318 ms for PPC and 339 ms for DLPFC active stimulation (mean 346 ms).

#### 26 code ['claim:fig5-repeatability-duration'] id=c026
show(lambda k, c, s: J.duration(k), "any")
print("\nVariant: end at the last cluster before the first gap longer than 25 ms")
for size in J.SIZES:
    print("  ", size, *rnd(J.duration(J.kept(RES[0][J.MAIN], size), gap=25)))
print("\nWhy the sum of p drops the strongest clusters: the first cluster of each site, main combination")
for j in range(3):
    c = RES[0][J.MAIN][j]["clusters"][0]
[... 336 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; python3 - <<'E'
import json
nb=json.load(open('executed/freedberg-2020/reproduce_freedberg_2020.ipynb'))
for i,c in enumerate(nb['cells']):
    if c['cell_type']!='code' or i in (5,6,7,8): continue
    t=''.join(''.join(o.get('text','')) for o in c['outputs'] if o['output_type']=='stream')
    print(f"\n#### {i} {c['metadata'].get('tags')}");print(t[:6000])
E
```

```
<persisted-output>
Output too large (50.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f60ff461-7b82-4859-839c-0c221d18b59e/tool-results/b3x7mwtmu.txt

Preview (first 2KB):
Thu Dec 31 06:37:20 UTC 2026

#### 1 None
OpenNeuro ds001849, snapshot 1.0.2: 366 files, 47.8 GB
20 participants read, cleaned and compared in 19.8 min


#### 3 ['sanity']
Recordings: 120 from 20 participants, each with ['m1active', 'ppcactive', 'dlpfcactive', 'm1sham', 'ppcsham', 'dlpfcsham']
Sampling rate (Hz): [5000] ; .fdt sizes fit the header: True ; the 30 channel names and their order fit Figure 1: True
Event types: ['R128+boundary'] ; electrode coordinates stored in any file: 0
             recordings  markers_min  markers_max  used_min  used_max  minutes  isi_median  isi_min
cond                                                                                               
m1active             20          104          152       101       150    14.94        4.99     4.25
ppcactive            20          150          152       150       150    15.22        5.04     4.25
dlpfcactive          20          150          150       150       150    15.22        5.00     4.25
[... 22 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/tesa; cd $TMPDIR/tesa; C=d9d088ee0c6a4cbec1013b374321350a6a3885c1
curl -sS -m 60 "https://api.github.com/repos/nigelrogasch/TESA/git/trees/$C?recursive=1" | python3 -I -c "import json,sys;[print(t['path'],t.get('size')) for t in json.load(sys.stdin).get('tree',[])]" | head -120
for f in tesa_compselect.m pop_tesa_compselect.m; do curl -sS -m 60 -o $f "https://raw.githubusercontent.com/nigelrogasch/TESA/$C/$f"; done; ls -la; grep -n -i -E "'off'|first round|round|example" *.m | head -60
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
C=d9d088ee0c6a4cbec1013b374321350a6a3885c1; curl -sS -m 60 "https://raw.githubusercontent.com/nigelrogasch/TESA/$C/example_script_from_manual.m"; echo; grep -n -E "Rogasch|12\." paper/*.txt | cut -c1-400 | tail -5
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
F=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f60ff461-7b82-4859-839c-0c221d18b59e/tool-results/b3x7mwtmu.txt; sed -n 40,420p $F | cut -c1-420
```

```
<persisted-output>
Output too large (30.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f60ff461-7b82-4859-839c-0c221d18b59e/tool-results/bs61lgodk.txt

Preview (first 2KB):
  participants where DLPFC (right) sham is further right than both M1 and PPC (left): 20 of 20

Channels removed per recording by the kurtosis z score: mean 1.12, 0 to 4  {0: 31, 1: 55, 2: 24, 3: 9, 4: 1}
  with raw kurtosis above 5: mean 0.65, 0 to 22   (paper: one per participant and condition, 0 to 3)
Electrodes at the amplifier's limit for over half of the time before the pulses: [(5, 'ppcactive', ['TP10']), (5, 'ppcsham', ['TP10']), (10, 'ppcactive', ['TP10']), (18, 'dlpfcsham', ['FP1', 'P3']), (19, 'ppcactive', ['FC1'])]

Components over all recordings, by tesa_compselect's rules:
              round 1  round 2
blink             377       35
electrode         394       64
eye movement      171       22
kept             1817     1540
muscle            584      110
tms-muscle        123      191
Round 2, mean rejected per recording: {'rules': 3.5, 'eye': 4.4, 'pulse': 12.1, 'of': 16.4, 'of (pulse)': 27.9}
Entries of the review by eye whose component was not found again: 0 of 185
[... 22 more lines not kept]
```

**Agent calls Bash**

```bash
F=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f60ff461-7b82-4859-839c-0c221d18b59e/tool-results/b3x7mwtmu.txt; grep -n -E "pulse|^####|main combination:|OUTCOME" $F | sed -n 20,200p | cut -c1-330
```

```
169:#### 20 ['claim:fig4-topographies-converge']
176:O4 interp    O5 pulse  (a)           0.24   0.09   0.22   0.87   0.91   0.93   0.96   0.79   0.79   0.60   reproduced
177:O4 interp    O5 pulse  (b)           0.20  -0.03   0.16   0.66   0.76   0.72   0.75   0.60   0.65   0.51   reproduced
182:O4 left out  O5 pulse  (a)           0.25   0.14   0.22   0.85   0.91   0.93   0.95   0.78   0.80   0.63   reproduced
183:O4 left out  O5 pulse  (b)           0.15   0.02   0.14   0.66   0.74   0.73   0.76   0.64   0.68   0.50   reproduced
184:Reference, correlation (a) of the same maps from 200 to 110 ms before the pulse: mean 0.51, 0.24 to 0.76
188:#### 23 ['claim:fig5-repeatability-peaks-early']
202:   ('hjorth4', 'interp', 'pulse') [22, 20, 19] reproduced   (no Hjorth transform, or outside the claims file; not judged)
203:   ('laplacian', 'interp', 'pulse') [22, 19, 18] reproduced   (no Hjorth transform, or outside the claims file; not judged)
204:   ('none', 'interp', 'pulse') [22, 123, 22] partially_reproduced   (no Hjorth transform, or outside the claims file; not judged)
205:   ('hjorth4', 'left out', 'pulse') [22, 20, 19] reproduced   (no Hjorth transform, or outside the claims file; not judged)
206:   ('laplacian', 'left out', 'pulse') [22, 19, 18] reproduced   (no Hjorth transform, or outside the claims file; not judged)
207:   ('none', 'left out', 'pulse') [22, 122, 22] partially_reproduced   (no Hjorth transform, or outside the claims file; not judged)
215:#### 26 ['claim:fig5-repeatability-duration']
217:  main combination: not_reproduced {'starts': [None, 244, None], 'ends': [None, 289, None], 'mean_end': None}
218:  64 combinations: {'not_reproduced': 64}; variant outside the claims file, 32 combinations with the pulse rule only in round 1: {'not_reproduced': 32}
228:  main combination: partially_reproduced {'starts': [15, 15, 15], 'ends': [334, 289, 425], 'mean_end': 349.33}
229:  64 combinations: {'partially_reproduced': 64}; variant outside the claims file
[... 57 more lines not kept]
```

**Agent calls Bash**

```bash
F=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f60ff461-7b82-4859-839c-0c221d18b59e/tool-results/b3x7mwtmu.txt; sed -n '/#### 14/,/#### 23/p' $F | cut -c1-300; cat executed/freedberg-2020/.clean-run.json; sed -n 1,60p tools/entry.py; grep -n "def \|clean-run\|fresh" tools/entry.py | head -80; nproc; free -g | head -2
```

```
Permission for this tool use was denied. It requires approval, and this session has no approval surface — nobody can answer a permission prompt here — so it was denied automatically. The action was NOT performed; do not claim it succeeded, and do not retry it: this action, and anything else that requires approval, will be denied the same way for the rest of this session. Tell the user what was blocked and why you needed it, then continue with the parts of the task that do not require approval. What required approval: This Bash command contains multiple operations. The following part requires approval: F=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f60ff461-7b82-4859-839c-0c221d18b59e/tool-results/b3x7mwtmu.txt; sed -n '/#### 14/,/#### 23/p' $F
```

**Agent calls Grep**

```json
{
 "pattern": "O5 (rules|eye|pulse) +\\((a|b)\\)  M1",
 "path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f60ff461-7b82-4859-839c-0c221d18b59e/tool-results/b3x7mwtmu.txt",
 "output_mode": "content"
}
```

```
135:  O4 interp    O5 rules  (a)  M1 13.0  PPC 12.3  DLPFC 25.8   partially_reproduced
136:  O4 interp    O5 rules  (b)  M1 12.3  PPC 10.0  DLPFC 22.7   partially_reproduced
137:  O4 interp    O5 eye    (a)  M1 13.2  PPC 13.0  DLPFC 26.0   partially_reproduced
138:  O4 interp    O5 eye    (b)  M1 13.3  PPC 10.6  DLPFC 22.4   partially_reproduced
139:  O4 interp    O5 pulse  (a)  M1 14.9  PPC 13.3  DLPFC 28.6   partially_reproduced   (outside the claims file)
140:  O4 interp    O5 pulse  (b)  M1 15.5  PPC 12.4  DLPFC 26.2   partially_reproduced   (outside the claims file)
141:  O4 left out  O5 rules  (a)  M1 13.7  PPC 12.7  DLPFC 26.7   partially_reproduced
142:  O4 left out  O5 rules  (b)  M1 12.2  PPC 10.5  DLPFC 24.6   partially_reproduced
143:  O4 left out  O5 eye    (a)  M1 14.2  PPC 13.4  DLPFC 26.9   partially_reproduced
144:  O4 left out  O5 eye    (b)  M1 13.3  PPC 10.9  DLPFC 24.2   partially_reproduced
145:  O4 left out  O5 pulse  (a)  M1 14.9  PPC 13.6  DLPFC 30.0   partially_reproduced   (outside the claims file)
146:  O4 left out  O5 pulse  (b)  M1 15.5  PPC 12.4  DLPFC 28.9   partially_reproduced   (outside the claims file)
154:  O4 interp    O5 rules  (a)  M1 9.3 (active 13.0)  PPC 10.9 (12.3)  DLPFC 15.9 (25.8)   partially_reproduced
155:  O4 interp    O5 rules  (b)  M1 7.8 (active 12.3)  PPC 8.6 (10.0)  DLPFC 16.8 (22.7)   partially_reproduced
156:  O4 interp    O5 eye    (a)  M1 9.3 (active 13.2)  PPC 11.1 (13.0)  DLPFC 15.9 (26.0)   partially_reproduced
157:  O4 interp    O5 eye    (b)  M1 7.9 (active 13.3)  PPC 8.8 (10.6)  DLPFC 16.8 (22.4)   partially_reproduced
158:  O4 interp    O5 pulse  (a)  M1 11.0 (active 14.9)  PPC 12.5 (13.3)  DLPFC 17.3 (28.6)   reproduced   (outside the claims file)
159:  O4 interp    O5 pulse  (b)  M1 9.7 (active 15.5)  PPC 10.4 (12.4)  DLPFC 15.6 (26.2)   partially_reproduced   (outside the claims file)
160:  O4 left out  O5 rules  (a)  M1 9.3 (active 13.7)  PPC 10.9 (12.7)  DLPFC 16.2 (26.7)   partially_reproduced
1
[... 4 more lines not kept]
```

**Agent calls Bash**

```bash
cat executed/freedberg-2020/.clean-run.json; python tools/entry.py --help; cat claims/../.gitignore | head -40; nproc; free -g
```

```
{
 "entry": "freedberg-2020",
 "hash": "3370c31740b9af01b3b0db1b544e9848236362a313bb50e207a4890502354c7b",
 "finished": 1798697158,
 "results": [
  {
   "notebook": "reproduce_freedberg_2020.ipynb",
   "ok": true,
   "seconds": 1581,
   "sha256": "decacbf1f21325a74939797b8101e36f01be42a8fd1a1dfb71be817778fdc18b"
  }
 ]
}
usage: entry.py [-h] [--output-dir OUTPUT_DIR] [--timeout TIMEOUT]
                [--max-minutes MAX_MINUTES] [--fresh] [--python PYTHON]
                [--before BEFORE]
                {lock,check,run,all,handover,upgrade-python,hash}
                entry [entry ...]

Lock, check and run one entry. This is the whole local workflow for a deposit.
[... 104 more lines not kept]
```

**Agent calls Bash**

```bash
grep -rn "assumed\|questions" tools/entry.py tools/*.py | head -40
```

```
tools/agent_run.py:205:               "questions": paper_records.questions_file(key).relative_to(ROOT).as_posix(),
tools/build_site.py:292:    """A kind of record (claims, questions) with the datasets each is about: a paper's own file,
tools/build_site.py:450:                "assumed": bool(o.get("assumed")),
tools/build_site.py:605:    (papers/manifest.yaml), each claims file's last check, and each attempt's open questions."""
tools/build_site.py:608:    checks, questions, items, paper_checks, paper_questions = {}, {}, {}, {}, {}
tools/build_site.py:610:    paper_key = lambda path: path.stem if path.parent.name in ("claims", "questions") else path.parent.name
tools/build_site.py:622:    for path, keys in record_files("questions"):
tools/build_site.py:624:        q = q.get("questions", []) if isinstance(q, dict) else q
tools/build_site.py:627:            questions[key] = n_open
tools/build_site.py:629:        paper_questions[paper_key(path)] = paper_questions.get(paper_key(path), 0) + n_open
tools/build_site.py:630:    return {"papers": {key_of_dir(str(k)): v for k, v in papers.items()}, "checks": checks, "questions": questions,
tools/build_site.py:631:            "question_items": items, "paper_checks": paper_checks, "paper_questions": paper_questions}
tools/build_site.py:916:                  ("attempt", "Attempt"), ("questions", "Questions"), ("verified", "Cross-checked")]
tools/build_site.py:958:    inputs = data.get("pipeline") or {"papers": {}, "checks": {}, "questions": {}}
tools/build_site.py:972:        open_q = inputs["questions"].get(d, 0)
tools/build_site.py:991:            "questions": ("todo", f"{open_q} open") if open_q else ("none", ""),
tools/build_site.py:1014:    manifest, checks, open_qs = inputs.get("papers", {}), inputs.get("paper_checks", {}), inputs.get("paper_questions", {})
tools/build_site.py:1087:            "questions": ("todo", f"{open_q} open") if open_q else ("none", ""),
tools/build_site.py:1130:                     "attempt": ("todo
[... 21 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/edit1.py <<'E'
import json,re
p='entries/freedberg-2020/judge.py'; s=open(p).read()
s=s.replace('''PLAIN = [MAIN[:2] + ("none",) + MAIN[3:]]                             # no Hjorth transform
''','''PLAIN = [MAIN[:2] + ("none",) + MAIN[3:]]                             # no Hjorth transform
PULSE_MAIN, PULSE_PLAIN = MAIN[:4] + ("pulse",), PLAIN[0][:4] + ("pulse",)   # the same two, pulse rule only in round 1
''')
open(p,'w').write(s)
p='entries/freedberg-2020/tep.py'; s=open(p).read()
old='''    tesa_compselect in round 1, as O5 (a) and (b) have it. 'pulse' has only its rule for TMS-evoked
    muscle there, since the paper says round 1 was "to remove large pulse-related artifacts".
'''
assert old in s
s=s.replace(old,'''    tesa_compselect in round 1, as O5 (a) and (b) have it. 'pulse' has only its rule for TMS-evoked
    muscle there. Methods, Data preprocessing: "The first round of ICA included an automated artifact
    detection algorithm (tesa_compselect) [12] to remove large pulse-related artifacts. The second round
    was performed to eliminate small artifacts not rejected during the first round." The example
    script of TESA (example_script_from_manual.m at commit d9d088ee0c6a, steps 13 and 18) does the same:
    only 'tmsMuscle' is on in its first round, and every rule in its second. A reader left O5 as
    written (questions/freedberg-2020.yaml), so 'pulse' is shown for every claim and decides none.
''')
s=s.replace('READINGS = ["rules", "eye", "pulse"]        # O5 (a), O5 (b), and a variant outside the claims file','READINGS = ["rules", "eye", "pulse"]        # O5 (a), O5 (b), and the pulse rule only in round 1 (see clean)')
open(p,'w').write(s)

p='entries/freedberg-2020/reproduce_freedberg_2020.ipynb'; raw=open(p).read(); nb=json.loads(raw)
C={c['id']:c for c in nb['cells']}
def sub(i,a,b):
    t=''.join(C[i]['source']); assert a in t,(i,a); C[i]['source']=t.replace(a,b).splitlines(True)
sub('c010','(J.OUTSIDE if k == 0 else [])','(J.OUTSIDE + [J.PULSE_PLAIN] if k == 0 else [])')
md='''## Round 1 of ICA with the pulse rule only

O5 of the claims file runs all the default rules of tesa_compselect in both rounds of ICA. The Methods (Data preprocessing) say
what each round was for: "The first round of ICA included an automated artifact detection algorithm (tesa_compselect) to
remove large pulse-related artifacts. The second round was performed to eliminate small artifacts not rejected during the first
round." A question to a reader asked whether O5 should also list the reading in which round 1 rejects by the pulse rule alone
(TMS-evoked muscle) and round 2 by all of them. The reader left O5 as written, because the paper does not say which rules were on,
and left the weighing of the reading to the author (`questions/freedberg-2020.yaml`).

For this reading: the passage above, and the example script that TESA, the toolbox the paper cites, ships at the commit used here
([example_script_from_manual.m](https://github.com/nigelrogasch/TESA/blob/d9d088ee0c6a4cbec1013b374321350a6a3885c1/example_script_from_manual.m)).
Its step 13 runs FastICA with only the TMS-evoked muscle rule on, its step 16 filters at 1 to 100 Hz, and its step 18 runs FastICA
again with every rule on. Against it: the paper does not name the rule, and the claims file gives the default rules in both rounds
as the main reading. The reading was also put forward when its sham amplitudes were already known, so adopting it now would be a
choice made after seeing the result. It therefore decides no outcome. The table gives each claim under both.
'''
code='''lab = [l for p in people for c in tep.CONDS for l in p["logs"][c]["round1"]["labels"]]
print(f"Round 1 rejects {sum(l != '' for l in lab)} of {len(lab)} components by all the default rules, {lab.count('tms-muscle')} by the pulse rule alone")
best = lambda o: max(o, key=J.RANK.get)
K = {c: J.kept(RES[0][c], "by_p") for c in J.COMBOS + J.PLAIN + J.OUTSIDE + [J.PULSE_PLAIN]}
KS = {c: J.kept(RES[0][c], "by_stat") for c in (J.MAIN, J.PULSE_MAIN)}
SETS = (("rules", J.COMBOS, J.MAIN, J.PLAIN[0], ("rules", "eye")), ("pulse", J.OUTSIDE, J.PULSE_MAIN, J.PULSE_PLAIN, ("pulse",)))
table, values = {}, {}
def add(claim, name, outcome, value):
    table.setdefault(claim, {})[name] = outcome
    values.setdefault(claim, {})[name] = value
for name, combos, main, plain, o5 in SETS:
    A = {k: v for k, v in amp.items() if k[1] in o5}
    for claim, f in (("fig1-active-amplitude", J.active_amplitude), ("fig1-sham-lower-amplitude", J.sham_amplitude)):
        add(claim, name, best(f(v) for v in A.values()), rnd(A["interp", o5[0], "a"]))
    m = J.map_similarity(GROUP["interp", o5[0]])["a"]
    add("fig4-topographies-converge", name, J.maps(m), rnd(m))
    m = CU[0][main[2:]][:, :3, 1000:].mean(0)
    add("fig5-repeatability-peaks-early", name, *J.peak(m))
    d = J.drop(m, [KS[main][j][-1][1] for j in range(3)])
    add("fig5-repeatability-drop", name, best(d[r][0] for r in "ab"), {r: (d[r][1], rnd(d[r][2])) for r in "ab"})
    for claim, f in (("fig5-repeatability-duration", lambda c: J.duration(K[c])), ("fig6-common-epochs", lambda c: J.common_epochs(K[c])),
                     ("fig6-rise-onsets", lambda c: J.rises(K[c], CU[0][c[2:]][:, :, 1000:].mean(0))),
                     ("fig6-first-onset-by-comparison-type", lambda c: J.onsets(K[c])), ("fig6-similarity-decay", lambda c: decay(K[c], c, 0)),
                     ("fig6-m1-ppc-early-similarity", lambda c: J.m1_ppc(K[c])), ("fig6-m1-dlpfc-dissimilar-until-112", lambda c: J.m1_dlpfc(K[c]))):
        o = {c: f(c) for c in combos}
        b = best(x[0] for x in o.values())
        c = next(c for c in combos if o[c][0] == b)
        add(claim, name, b, f"{sum(x[0] == b for x in o.values())} of {len(o)}, first {c}: {rnd(o[c][1])}")
    for claim, f in (("fig6-early-similarity-by-comparison", J.early), ("fig6-no-common-early-epoch", J.overlap),
                     ("early-components-site-specific", J.conclusion)):
        o, v = f(K[main])
        add(claim, name, o, rnd(v))
    lap = main[:2] + ("laplacian",) + main[3:]
    same = [sum(f(K[c])[0] == f(K[plain])[0] for f in FOUR.values()) for c in (main, lap)]
    add("hjorth-does-not-change-results", name, J.grade(same[0] == 4, same[0] in (2, 3)),
        f"same outcome with and without in {same[0]} of 4 (nearest four), {same[1]} of 4 (Laplacian)")
print("\\nTest as written, first seed. rules: O5 as the claims file has it, decides. pulse: pulse rule only in round 1, does not decide")
print(pd.DataFrame(table).T[["rules", "pulse"]].to_string())
print("claims whose outcome differs:", [c for c, v in table.items() if v["rules"] != v["pulse"]])
for c, v in values.items():
    print(f"\\n{c}\\n   rules: {v['rules']}\\n   pulse: {v['pulse']}")
print(f"\\nnotebook time {(time.time() - started) / 60:.0f} min")'''
t=''.join(C['c059']['source']); tail='''\nprint(f"\\nnotebook time {(time.time() - started) / 60:.0f} min")'''
assert t.endswith(tail); C['c059']['source']=t[:-len(tail)].splitlines(True)
i=[c['id'] for c in nb['cells']].index('c061')
nb['cells'][i:i]=[dict(cell_type='markdown',id='c062',metadata={},source=md.rstrip().splitlines(True)),
 dict(cell_type='code',id='c063',metadata={'tags':['round-1-reading']},execution_count=None,outputs=[],source=code.splitlines(True))]
ind=1 if raw[2]==' ' and raw[3]!=' ' else 2
open(p,'w').write(json.dumps(nb,indent=ind,ensure_ascii=False)+('\n' if raw.endswith('\n') else ''))
E
python3 $TMPDIR/edit1.py && git diff --stat && grep -c "outside the claims file" entries/freedberg-2020/reproduce_freedberg_2020.ipynb; ls executed/freedberg-2020/.venv/bin | head -30; python -c "import yaml,nbformat,jsonschema"; which uv
```

```
entries/freedberg-2020/judge.py                    |  1 +
 .../freedberg-2020/reproduce_freedberg_2020.ipynb  | 82 +++++++++++++++++++++-
 entries/freedberg-2020/tep.py                      |  9 ++-
 3 files changed, 87 insertions(+), 5 deletions(-)
4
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
[... 16 more lines not kept]
```

**Agent**

The claims and code paths are set. I'll test the new cell on four participants before the full run.

**Agent calls Bash**

```bash
cat > $TMPDIR/dev.py <<'E'
import json,sys,os,pickle,time
E='entries/freedberg-2020'
sys.path.insert(0,E)
import matplotlib; matplotlib.use('Agg')
if __name__=='__main__':
    nb=json.load(open(E+'/reproduce_freedberg_2020.ipynb'))
    src={c['id']:''.join(c['source']) for c in nb['cells'] if c['cell_type']=='code'}
    n=int(sys.argv[1]); g=globals()
    t0=time.time()
    exec(src['c001'].replace("(SEED_W + k, SEED_B + k) for k in STEPS]","(SEED_W + k, SEED_B + k) for k in STEPS], subs=range(1,%d)"%(n+1)),g)
    print('load',time.time()-t0)
    exec(src['c010'],g); print('tests',time.time()-t0)
    for i in ('c012','c014','c047','c056','c059','c063'):
        print('####',i); exec(src[i],g)
    import resource; print(resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss/1e6)
E
PYTHONDONTWRITEBYTECODE=1 executed/freedberg-2020/.venv/bin/python $TMPDIR/dev.py 4 > $TMPDIR/dev.log 2>&1; tail -75 $TMPDIR/dev.log | cut -c1-300; grep -E "^load|^tests" $TMPDIR/dev.log; date -u
```

```
VARIANT, sum of the statistic (does not decide)
  main combination: not_reproduced {'whole_epoch': {'ends': [162, 242, 173, None, 154, 150], 'mean': None}, 'first_500_ms': {'ends': [162, 242, 173, None, 154, 150], 'mean': None}}
  64 combinations: {'not_reproduced': 60, 'reproduced': 4}; variant outside the claims file, 32 combinations with the pulse rule only in round 1: {'not_reproduced': 27, 'reproduced': 5}
     reproduced ('t', 'mean', 'hjorth4', 'interp', 'rules') {'whole_epoch': {'ends': [164, 573, 211, 144, 154, 497], 'mean': 290.5}, 'first_500_ms': {'ends': [164, 316, 211, 144, 154, 497], 'mean': 247.67}}
     reproduced ('t', 'mean', 'hjorth4', 'left out', 'eye') {'whole_epoch': {'ends': [364, 296, 437, 144, 914, 150], 'mean': 384.17}, 'first_500_ms': {'ends': [364, 296, 437, 144, 153, 150], 'mean': 257.33}}
     reproduced ('t', 'mean', 'laplacian', 'interp', 'eye') {'whole_epoch': {'ends': [166, 297, 460, 141, 618, 612], 'mean': 382.33}, 'first_500_ms': {'ends': [166, 297, 460, 141, 456, 151], 'mean': 278.5}}
     reproduced ('t', 'mean', 'laplacian', 'left out', 'eye') {'whole_epoch': {'ends': [254, 131, 459, 141, 618, 133], 'mean': 289.33}, 'first_500_ms': {'ends': [254, 131, 459, 141, 456, 133], 'mean': 262.33}}
  outcome under the five seeds: ['reproduced', 'reproduced', 'reproduced', 'reproduced', 'reproduced']
  combinations of the 64 that give that outcome, by seed: [4, 2, 2, 1, 2]
  values under the five seeds, ('t', 'mean', 'hjorth4', 'interp', 'rules')
       reproduced {'whole_epoch': {'ends': [164, 573, 211, 144, 154, 497], 'mean': 290.5}, 'first_500_ms': {'ends': [164, 316, 211, 144, 154, 497], 'mean': 247.67}}
       not_reproduced {'whole_epoch': {'ends': [163, 573, 169, 144, 154, 497], 'mean': 283.33}, 'first_500_ms': {'ends': [163, 296, 169, 144, 154, 497], 'mean': 237.17}}
       not_reproduced {'whole_epoch': {'ends': [164, 573, 343, 714, 261, 497], 'mean': 425.33}, 'first_500_ms': {'ends': [164, 317, 343, 144, 261, 497], 'mean': 287.6
[... 65 more lines not kept]
```

**Agent**

`g` in my harness was shadowed by a notebook variable, so the new cell never ran. I'll test it on synthetic curves, which takes seconds instead of re-streaming data.

**Agent calls Bash**

```bash
cat > $TMPDIR/syn.py <<'E'
import json,sys,time
E='entries/freedberg-2020'
sys.path.insert(0,E)
if __name__=='__main__':
    import numpy as np, pandas as pd, judge as J, tep
    nb=json.load(open(E+'/reproduce_freedberg_2020.ipynb'))
    src={c['id']:''.join(c['source']) for c in nb['cells'] if c['cell_type']=='code'}
    r=np.random.default_rng(0); started=time.time()
    bump=np.zeros(2000); bump[1000:1250]=np.hanning(250)*.3
    people=[dict(sub=s,curves=[{v:(bump+r.normal(0,.08,(9,2000))).astype('f4') for v in tep.VARIANTS}],
      logs={c:dict(round1=dict(labels=['','blink','tms-muscle'])) for c in tep.CONDS},
      evoked={(c,ch,o):r.normal(0,3,(30,1200)) for c in tep.CONDS for ch in tep.CHANNELS for o in tep.READINGS}) for s in range(20)]
    CU=[{v:np.stack([p['curves'][0][v] for p in people]) for v in tep.VARIANTS}]
    combos=J.COMBOS+J.PLAIN+J.OUTSIDE+[J.PULSE_PLAIN]
    RES=[J.all_tests(CU[0],combos,1,2)]*5
    GROUP={(ch,o):{c:np.mean([p['evoked'][c,ch,o] for p in people],0) for c in tep.CONDS} for ch in tep.CHANNELS for o in tep.READINGS}
    amp={(ch,o,m):v for (ch,o),q in GROUP.items() for m,v in J.amplitudes(q).items()}
    exec(src['c012'],globals())
    exec(src['c047'].split('show(decay')[0],globals())
    exec(src['c056'].split('for z in J.SIZES')[0],globals())
    exec(src['c063'],globals())
E
time PYTHONDONTWRITEBYTECODE=1 timeout 300 executed/freedberg-2020/.venv/bin/python $TMPDIR/syn.py 2>&1 | cut -c1-260 | tail -75
```

```
fig6-first-onset-by-comparison-type        not_reproduced  partially_reproduced
fig6-similarity-decay                      not_reproduced        not_reproduced
fig6-m1-ppc-early-similarity         partially_reproduced  partially_reproduced
fig6-m1-dlpfc-dissimilar-until-112   partially_reproduced  partially_reproduced
fig6-early-similarity-by-comparison        not_reproduced        not_reproduced
fig6-no-common-early-epoch           partially_reproduced  partially_reproduced
early-components-site-specific             not_reproduced        not_reproduced
hjorth-does-not-change-results       partially_reproduced            reproduced
claims whose outcome differs: ['fig1-sham-lower-amplitude', 'fig6-common-epochs', 'fig6-rise-onsets', 'fig6-first-onset-by-comparison-type', 'hjorth-does-not-change-results']

fig1-active-amplitude
   rules: [4.23, 4.37, 4.72, 4.71, 4.2, 4.26]
   pulse: [4.79, 4.73, 4.04, 4.38, 4.21, 4.67]

fig1-sham-lower-amplitude
   rules: [4.23, 4.37, 4.72, 4.71, 4.2, 4.26]
   pulse: [4.79, 4.73, 4.04, 4.38, 4.21, 4.67]

fig4-topographies-converge
   rules: [-0.1, -0.05, 0.03, -0.07, -0.03, 0.02, -0.05, -0.03, -0.04, -0.04]
[... 59 more lines not kept]
```

**Agent**

The new cell works. The conclusions need the pulse-only main-combination numbers, so I'll compute just those variants with one seed and cache them. That avoids a full extra 26-minute run.

**Agent calls Bash**

```bash
cat > $TMPDIR/pulse.py <<'E'
import sys,time,pickle,os
E='entries/freedberg-2020'
sys.path.insert(0,E)
import tep, zlib
V=[(t,'interp','pulse') for t in tep.TRANSFORMS]
W=zlib.crc32(b"freedberg-2020/fig5-repeatability-duration"); B=zlib.crc32(b"freedberg-2020/fig6-common-epochs")
def job(a):
    files,s=a; tep.VARIANTS=V
    r=tep.participant(files,s,[(W,B)])
    return s,r['curves'][0]
if __name__=='__main__':
    import multiprocessing as mp, numpy as np, judge as J
    from concurrent.futures import ProcessPoolExecutor
    t0=time.time(); files=tep.list_files()
    with ProcessPoolExecutor(4,mp_context=mp.get_context('spawn')) as p: r=list(p.map(job,[(files,s) for s in range(1,21)]))
    pickle.dump(r,open(os.environ['TMPDIR']+'/pulse.pkl','wb')); print('load',time.time()-t0)
    CU={v:np.stack([x[1][v] for x in r]) for v in V}
    C=[J.PULSE_MAIN,J.PULSE_MAIN[:2]+V[1],J.PULSE_PLAIN]
    R=J.all_tests(CU,C,W,B)
    for z in J.SIZES:
        print(z)
        for c in C:
            k=J.kept(R[c],z); print(c); 
            for f in (J.duration,J.common_epochs,J.early,J.overlap,J.onsets,J.decay,J.m1_ppc,J.m1_dlpfc,J.conclusion): print('  ',f.__name__,f(k))
    m=CU[V[0]][:,:3,1000:].mean(0); ks=J.kept(R[C[0]],'by_stat')
    print('peak',J.peak(m)); print('drop',J.drop(m,[ks[j][-1][1] for j in range(3)])); print('drop paper ends',J.drop(m,[381,318,339])); print(time.time()-t0)
E
PYTHONDONTWRITEBYTECODE=1 executed/freedberg-2020/.venv/bin/python $TMPDIR/pulse.py; date -u
```

```
load 741.8174669742584
by_p
('t', 'same index', 'hjorth4', 'interp', 'pulse')
   duration ('not_reproduced', {'starts': [279, None, None], 'ends': [357, None, None], 'mean_end': None})
   common_epochs ('not_reproduced', {'epochs': []})
   early ('partially_reproduced', {'ms': [35, 0, 0, 31, 0, 34]})
   overlap ('partially_reproduced', {'mean_all': 1.5151515151515151, 'mean_active': 2.857142857142857, 'maximum': 3})
   onsets ('not_reproduced', {'first': [46, None, 84, 50, 222, 47], 'active_active': None, 'active_sham': 106.33333333333333, 'reading': ''})
   decay ('not_reproduced', {'ends': [277, None, 269, 81, 288, 265], 'mean': None})
   m1_ppc ('partially_reproduced', {'first': (46, 277)})
   m1_dlpfc ('partially_reproduced', {'start': None, 'ppc_dlpfc': 84})
   conclusion ('not_reproduced', {'common_early': 0, 'common_late': 0})
('t', 'same index', 'laplacian', 'interp', 'pulse')
   duration ('not_reproduced', {'starts': [None, 15, None], 'ends': [None, 283, None], 'mean_end': None})
   common_epochs ('not_reproduced', {'epochs': []})
   early ('not_reproduced', {'ms': [0, 0, 0, 0, 0, 39]})
   overlap ('partially_reproduced', {'mean_all': 0.5909090909090909, 'mean_active': 1.0, 'maximum': 1})
   onsets ('not_reproduced', {'first': [211, 164, None, 94, None, 42], 'active_active': None, 'active_sham': None, 'reading': ''})
   decay ('not_reproduced', {'ends': [288, 255, None, 219, None, 159], 'mean': None})
   m1_ppc ('not_reproduced', {'first': (211, 288)})
[... 48 more lines not kept]
```

**Agent**

Useful result: this reading moves four outcomes, two up and two down. I'll check the drop on the cached Laplacian curves, then write all the text before one official run.

**Agent calls Bash**

```bash
cat > $TMPDIR/q.py <<'E'
import sys,pickle,os
sys.path.insert(0,'entries/freedberg-2020')
import numpy as np, judge as J, tep
r=pickle.load(open(os.environ['TMPDIR']+'/pulse.pkl','rb'))
for t in tep.TRANSFORMS:
    m=np.stack([x[1][(t,'interp','pulse')] for x in r])[:,:3,1000:].mean(0); print(t,J.peak(m),J.drop(m,[381,318,339]))
E
PYTHONDONTWRITEBYTECODE=1 executed/freedberg-2020/.venv/bin/python $TMPDIR/q.py
python - <<'E'
import re
s=open('tools/entry.py').read()
i=s.find('def handover'); print(s[i:i+2500])
i=s.find('def entry_hash'); print(s[i:i+1800] if i>0 else [m.group(0) for m in re.finditer(r'def .*hash.*',s)])
E
```

```
hjorth4 ('reproduced', [22, 20, 19]) {'a': ('partially_reproduced', [137, 197, 137], 157.0), 'a2': ('reproduced', [127, 120, 137], 128.0), 'b': ('partially_reproduced', [146, 155, 153], 151.33333333333334)}
laplacian ('reproduced', [22, 19, 18]) {'a': ('reproduced', [123, 120, 137], 126.66666666666667), 'a2': ('reproduced', [123, 120, 137], 126.66666666666667), 'b': ('reproduced', [145, 149, 148], 147.33333333333334)}
none ('partially_reproduced', [22, 123, 22]) {'a': ('reproduced', [137, 144, 138], 139.66666666666666), 'a2': ('reproduced', [128, 122, 138], 129.33333333333334), 'b': ('partially_reproduced', [147, 154, 153], 151.33333333333334)}
def handover(entry_dir: Path, output_dir: Path) -> int:
    entry = yaml.safe_load((entry_dir / "entry.yaml").read_text())
    target = output_dir / "handover"
    target.mkdir(parents=True, exist_ok=True)
    for notebook in entry["notebooks"]:
        executed = output_dir / notebook["path"]
        if not executed.is_file():
            print(f"error: no executed copy of {notebook['path']} in {output_dir}; run the entry first",
                  file=sys.stderr)
            return 1
        nb = strip_conclusions(nbformat.read(executed, as_version=4))
        nbformat.write(nb, target / notebook["path"])
    for helper in entry.get("helpers", []):
        shutil.copy(entry_dir / helper, target / helper)
    papers = {r["id"] for r in entry.get("related", []) if r["relation"] == "reproduces"}
    dandisets = {r["id"].split(":", 1)[1].split("/")[0]
                 for r in entry.get("related", []) if not r["id"].startswith(("doi:", "entry:"))}
[... 52 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/edit2.py <<'E'
import json
p='entries/freedberg-2020/reproduce_freedberg_2020.ipynb'; raw=open(p).read(); nb=json.loads(raw)
C={c['id']:c for c in nb['cells']}
def sub(i,a,b):
    t=''.join(C[i]['source']); assert t.count(a)==1,(i,a,t.count(a)); C[i]['source']=t.replace(a,b).splitlines(True)
def add(i,b): C[i]['source']=(''.join(C[i]['source']).rstrip()+b).splitlines(True)
sub('c000','"under one combination of O1 to O5", the outcome is the best of the 64 combinations; elsewhere it is that of the main one.',
 '"under one combination of O1 to O5", the outcome is the best of the 64 combinations; elsewhere it is that of the main one.\nA question about O5 was put to a reader, who left the claims file as it was. The reading it was about (round 1 of ICA with the\npulse rule only) is shown for each claim in the last section before the summary, and decides none.')
add('c015',' With the\npulse rule only in round 1, reading (a) gives 14.9, 13.3 and 28.6 uV, also partially reproduced, with DLPFC further off.')
C['c018']['source']='''**Result: partially reproduced.** Sham is below active at every site under every reading. The three values (9.3, 10.9 and
15.9 uV, main) are 11 to 15% below the paper's 10.9, 12.5 and 17.9. When round 1 of ICA rejects by the pulse rule only, which
fits what the paper says round 1 was for, sham gives 11.0, 12.5 and 17.3 uV, all in tolerance, and the claim would be
reproduced. A reader was asked whether the claims file should list that reading and left it unchanged, so the outcome stays on
the readings it lists. The last section before the summary weighs the reading.'''.splitlines(True)
add('c030',' With the pulse\nrule only in round 1 the main combination gives 157 ms and would be partially reproduced (last section before the summary).')
add('c039',' With the\npulse rule only in round 1 the main combination has early similarity in three of the four, and would be partially reproduced.')
add('c054',' With the pulse rule only in round 1\nnone of the 32 combinations starts within tolerance, and the claim would be partially reproduced.')
# fair scope for the claims judged on group curves
t=''.join(C['c063']['source'])
a='''print("\\nTest as written, first seed.'''
assert t.count(a)==1
t=t.replace(a,'''print("\\nDrop with the pulse rule only in round 1, other readings of O3 and O4 (paper's ends of significance):")
for ch in tep.CHANNELS:
    for tr in tep.TRANSFORMS[:2]:
        d = J.drop(CU[0][tr, ch, "pulse"][:, :3, 1000:].mean(0), [381, 318, 339])
        print("  ", tr, ch, {r: (d[r][1], rnd(d[r][2]), d[r][0]) for r in "ab"})
s = {c: J.conclusion(J.kept(RES[0][c], "by_stat")) for c in J.OUTSIDE}
print("Summed statistic (does not decide), pulse rule only: early-components-site-specific in the main combination", *s[J.PULSE_MAIN],
      "; combinations with a time point before 80 ms common to all six:", sum(v["common_early"] > 0 for _, v in s.values()), "of", len(s))
'''+a)
t=t.replace('rules: O5 as the claims file has it, decides. pulse: pulse rule only in round 1, does not decide")','rules: O5 as the claims file has it, decides. pulse: pulse rule only in round 1, does not decide")\nprint("Best combination for the claims judged on any (64 and 32), main combination for the rest; fig1 is the best of O4, O5 and (a), (b)")')
C['c063']['source']=t.splitlines(True)
res='''**Result: the reading would change four outcomes, two in each direction, and decides none.** fig1-sham-lower-amplitude would go from
partially reproduced to reproduced, and fig6-early-similarity-by-comparison from not reproduced to partially reproduced.
fig6-m1-dlpfc-dissimilar-until-112 would go from reproduced to partially reproduced, and so would fig5-repeatability-drop in the
main combination, though with the Laplacian and interpolated channels it stays reproduced. The other twelve stay the same. The
paper's text and TESA's example script support this reading better than the default rules in round 1, so the authors are asked
which rules they used. With the summed statistic it also fits the paper's main conclusion worse, as the main combination then has 16 ms
before 80 ms that are common to all six comparisons.'''
i=[c['id'] for c in nb['cells']].index('c061')
nb['cells'].insert(i,dict(cell_type='markdown',id='c064',metadata={},source=res.splitlines(True)))
sub('c061','**How the analysis differs from the paper\'s.**','''**The answer to the question about O5.** A reader left the claims file unchanged, so no outcome changed. With the pulse rule only in
round 1 of ICA, which the Methods and TESA's example script support, four outcomes would differ: fig1-sham-lower-amplitude
(reproduced), fig6-early-similarity-by-comparison (partially reproduced), fig6-m1-dlpfc-dissimilar-until-112 and
fig5-repeatability-drop (both partially reproduced).

**How the analysis differs from the paper's.**''')
ind=1 if raw[2]==' ' and raw[3]!=' ' else 2
open(p,'w').write(json.dumps(nb,indent=ind,ensure_ascii=False)+('\n' if raw.endswith('\n') else ''))

p='entries/freedberg-2020/README.md'; s=open(p).read()
a='Checks made on the data:'; assert s.count(a)==1
s=s.replace(a,'''A second open detail is which rules of tesa_compselect ran in the first round of ICA. A reader was asked
and left the claims file as it was, with all the default rules. The Methods and the example script of
TESA fit the pulse rule alone better. With it four outcomes would differ, two in each direction: the sham
amplitudes would be reproduced, similarity before 80 ms and the M1 to DLPFC onset partially reproduced,
and the drop at 136 ms partially reproduced in the main combination. The notebook shows every claim under
both, and the outcomes in the table stay on the claims file's readings.

'''+a)
open(p,'w').write(s)
E
python3 $TMPDIR/edit2.py; python3 - <<'E'
import json
nb=json.load(open('entries/freedberg-2020/reproduce_freedberg_2020.ipynb'))
for c in nb['cells']:
    if c['cell_type']=='code': compile(''.join(c['source']),c['id'],'exec')
E
grep -n -i -E "\brather\b|—" entries/freedberg-2020/{README.md,tep.py,judge.py,reproduce_freedberg_2020.ipynb}; date -u
cp entries/freedberg-2020/requirements.lock.txt $TMPDIR/oldlock; python tools/entry.py lock entries/freedberg-2020; diff -q $TMPDIR/oldlock entries/freedberg-2020/requirements.lock.txt; python tools/entry.py check entries/freedberg-2020
```

```
Thu Dec 31 06:59:30 UTC 2026
wrote freedberg-2020/requirements.lock.txt (Python 3.13, with hashes)
0 error(s)
```

**Agent calls Bash**

```bash
python3 - <<'E'
import os
p=os.environ['TMPDIR']+'/syn.py'; s=open(p).read()
s=s.replace("RES=[J.all_tests(CU[0],combos,1,2)]*5","""
    def fake():
        a=int(r.integers(15,120)); b=a+int(r.integers(5,200)); return dict(clusters=[dict(start=a,end=b,by_p=True,by_stat=True)])
    RES=[{c:[fake() for _ in range(9)] for c in combos}]*5""")
open(os.environ['TMPDIR']+'/syn2.py','w').write(s)
E
PYTHONDONTWRITEBYTECODE=1 timeout 200 executed/freedberg-2020/.venv/bin/python $TMPDIR/syn2.py 2>&1 | cut -c1-200 | head -40; git status --short | grep -v "^??"
```

```
entries/freedberg-2020/judge.py:136: RuntimeWarning: Mean of empty slice
  part = all(x[:d - 15].mean() > x[d - 15:e - 14].mean() for x, d, e in zip(mean3, v, ends))
executed/freedberg-2020/.venv/lib/python3.13/site-packages/numpy/_core/_methods.py:136: RuntimeWarning: invalid value encountered in divide
  ret = ret.dtype.type(ret / rcount)
Round 1 rejects 240 of 360 components by all the default rules, 120 by the pulse rule alone

Drop with the pulse rule only in round 1, other readings of O3 and O4 (paper's ends of significance):
   hjorth4 interp {'a': ([164, 195, 210], 189.67, 'partially_reproduced'), 'b': ([221, 188, 180], 196.33, 'partially_reproduced')}
   laplacian interp {'a': ([210, 223, 182], 205.0, 'partially_reproduced'), 'b': ([206, 195, 197], 199.33, 'partially_reproduced')}
   hjorth4 left out {'a': ([189, 210, 221], 206.67, 'partially_reproduced'), 'b': ([201, 206, 205], 204.0, 'partially_reproduced')}
   laplacian left out {'a': ([170, 196, 187], 184.33, 'partially_reproduced'), 'b': ([214, 199, 186], 199.67, 'partially_reproduced')}
Summed statistic (does not decide), pulse rule only: early-components-site-specific in the main combination not_reproduced {'common_early': 0, 'common_late': 0} ; combinations with a time point before

Test as written, first seed. rules: O5 as the claims file has it, decides. pulse: pulse rule only in round 1, does not decide
Best combination for the claims judged on any (64 and 32), main combination for the rest; fig1 is the best of O4, O5 and (a), (b)
                                                    rules                 pulse
fig1-active-amplitude                      not_reproduced        not_reproduced
fig1-sham-lower-amplitude            partially_reproduced        not_reproduced
fig4-topographies-converge                 not_reproduced        not_reproduced
fig5-repeatability-peaks-early             not_reproduced        not_reproduced
[... 24 more lines not kept]
```

**Agent**

Now the attempt record, then the single full run.

**Agent calls Bash**

```bash
cat > $TMPDIR/rec.py <<'E'
import yaml
p='attempts/freedberg-2020-01.yaml'; raw=open(p).read(); d=yaml.safe_load(raw)
dump=lambda x: yaml.safe_dump(x,sort_keys=False,width=105,allow_unicode=True)
print('roundtrip identical', dump(d)==raw)
d['inputs'][0]['what']=d['inputs'][0]['what'].rstrip('.')+'. Its example script (example_script_from_manual.m) was read for what each round of ICA rejects.'
same="A reader's answer on O5 left the claims file unchanged, and this outcome with it. With the pulse rule only in round 1 of ICA "
N={
'fig1-active-amplitude':same+"reading (a) gives 14.9, 13.3 and 28.6 uV, also partially reproduced.",
'fig4-topographies-converge':same+"it is reproduced too (0.87 at 80 ms, 0.91 to 0.96 from 100 to 200 ms).",
'fig5-repeatability-peaks-early':same+"the maxima are at 22, 20 and 19 ms, also reproduced.",
'fig5-repeatability-duration':same+"none of 32 combinations gives it either, so it is not reproduced too.",
'fig5-repeatability-drop':same+"the main combination gives a mean of 157 ms (137, 197 and 137) and would be partially reproduced; with the Laplacian and interpolated channels it gives 127 ms and stays reproduced.",
'fig6-common-epochs':same+"1 of 32 combinations has the first epoch, also partially reproduced.",
'fig6-rise-onsets':same+"1 of 32 combinations has one onset in tolerance, also partially reproduced.",
'fig6-early-similarity-by-comparison':same+"the main combination has 35, 0, 0, 31, 0 and 34 significant points in the same order, and would be partially reproduced.",
'fig6-no-common-early-epoch':same+"the main combination has means of 1.52 and 2.86 and a maximum of 3, also partially reproduced.",
'fig6-first-onset-by-comparison-type':same+"11 of 32 combinations have the figure's order, also partially reproduced.",
'fig6-similarity-decay':same+"4 of 32 combinations are in tolerance, also reproduced.",
'fig6-m1-ppc-early-similarity':same+"17 of 32 combinations have an overlapping cluster, also partially reproduced.",
'fig6-m1-dlpfc-dissimilar-until-112':same+"none of 32 combinations starts within tolerance, and it would be partially reproduced.",
'hjorth-does-not-change-results':same+"three of the four agree with the nearest four neighbours, also partially reproduced, and all four with the Laplacian.",
'early-components-site-specific':same+"the main combination has no common time point either, also not reproduced. With the summed statistic that reading has 16 ms before 80 ms common to all six, against the paper's conclusion.",
}
dev=("Round 1 of ICA rejects by all the default rules of tesa_compselect, the claims file's reading. The Methods (Data "
 "preprocessing) say it was \"to remove large pulse-related artifacts\", and the example script of TESA (steps 13 and 18, "
 "same commit) turns on only the TMS-evoked muscle rule there. That reading is run and shown for this claim and does not decide.")
for o in d['outcomes']:
    c=o['claim']
    if c=='fig1-sham-lower-amplitude':
        o['notes']=("Sham is below active at every site under every reading. Main reading (a) gives 9.3, 10.9 and 15.9 uV, 11 to 15% below the paper's 10.9, 12.5 and 17.9. "
         "In single participants sham is below active in 16 (M1), 11 (PPC) and 17 (DLPFC) of 20. A reader was asked whether O5 should list the reading in which round 1 of ICA "
         "rejects by the pulse rule only. The answer left the claims file unchanged and the weighing to the author, so the outcome is unchanged. Under that reading sham gives 11.0, "
         "12.5 and 17.3 uV, all in tolerance, and the claim would be reproduced. The Methods and TESA's example script support it better than the default rules. It does not decide because "
         "O5 does not list it, and because it was put forward with these amplitudes known. The question for the authors is in the findings.")
        o['deviations'][-1]=("It is assumed, with O5 of the claims file, that round 1 of ICA rejects by all the default rules. The Methods (Data preprocessing) say it was \"to remove large "
         "pulse-related artifacts\" and round 2 \"to eliminate small artifacts not rejected during the first round\", and the example script of TESA (steps 13 and 18, same commit) turns on "
         "only the TMS-evoked muscle rule in the first round. That reading is run and does not decide.")
    else:
        o['notes']=o['notes'].rstrip()+' '+N.pop(c); o['deviations'].append(dev)
assert not N
f=next(x for x in d['findings'] if x['statement'].startswith('Question for the authors on preprocessing'))
a='The sham amplitudes match the paper only when round 1 rejects by the pulse rule alone.'
assert a in f['statement']
f['statement']=f['statement'].replace(a,"Was only the TMS-evoked muscle rule on in round 1, as in TESA's example script? The sham amplitudes match the paper only then, while the M1 to DLPFC onset no longer does.")
f['output']='round-1-reading'
open(p,'w').write(dump(d))
E
python $TMPDIR/rec.py; git diff --stat; grep -n -i "\brather\b\|—" attempts/freedberg-2020-01.yaml; python tools/entry.py check entries/freedberg-2020; date -u
```

```
roundtrip identical False
 attempts/freedberg-2020-01.yaml                    | 936 +++++++++++----------
 entries/freedberg-2020/README.md                   |   7 +
 entries/freedberg-2020/judge.py                    |   1 +
 .../freedberg-2020/reproduce_freedberg_2020.ipynb  | 131 ++-
 entries/freedberg-2020/tep.py                      |   9 +-
 5 files changed, 650 insertions(+), 434 deletions(-)
0 error(s)
Thu Dec 31 07:00:28 UTC 2026
```

**Agent calls Bash**

```bash
date -u; python tools/entry.py all entries/freedberg-2020 2>&1 | tail -15; date -u; cat executed/freedberg-2020/result.json
```

**Agent calls Bash**

```bash
sleep 20; python - <<'E'
import yaml,subprocess
p='attempts/freedberg-2020-01.yaml'
old=subprocess.run(['git','show','HEAD:'+p],capture_output=True,text=True).stdout; o=yaml.safe_load(old); new=yaml.safe_load(open(p))
import difflib
best=min(((sum(1 for l in difflib.unified_diff(old.split('\n'),yaml.safe_dump(o,sort_keys=False,width=w,allow_unicode=True,indent=2).split('\n'),n=0)),w) for w in range(98,112)))
print(best)
t=yaml.safe_dump(new,sort_keys=False,width=best[1],allow_unicode=True); assert yaml.safe_load(t)==new; open(p,'w').write(t)
E
git diff --stat attempts; git diff attempts | head -60
```

```
Thu Dec 31 07:00:38 UTC 2026
Installed kernelspec registry-freedberg-2020 in executed/freedberg-2020/.venv/share/jupyter/kernels/registry-freedberg-2020
0 error(s)
pass  reproduce_freedberg_2020.ipynb  (1492 s)
Thu Dec 31 07:25:50 UTC 2026
{
 "entry": "freedberg-2020",
 "python": "3.13",
 "results": [
  {
   "notebook": "reproduce_freedberg_2020.ipynb",
   "ok": true,
   "seconds": 1492,
   "error": null
  }
 ]
}
```

```
(0, 100)
 attempts/freedberg-2020-01.yaml | 149 +++++++++++++++++++++++++++++++++-------
 1 file changed, 124 insertions(+), 25 deletions(-)
diff --git a/attempts/freedberg-2020-01.yaml b/attempts/freedberg-2020-01.yaml
index fb772473..bd44411e 100644
--- a/attempts/freedberg-2020-01.yaml
+++ b/attempts/freedberg-2020-01.yaml
@@ -22,7 +22,8 @@ provenance:
     url: https://github.com/encorescience/encore-registry/actions/runs/52892125640
 inputs:
 - what: The default rules and thresholds of tesa_compselect and the defaults of tesa_interpdata, the TESA
-    functions the paper names or uses, rewritten in Python.
+    functions the paper names or uses, rewritten in Python. Its example script (example_script_from_manual.m)
+    was read for what each round of ICA rejects.
   source: https://github.com/nigelrogasch/TESA at commit d9d088ee0c6a4cbec1013b374321350a6a3885c1
 - what: Electrode positions of the standard 10-05 template (colin27_1005), as packaged in MNE-Python 1.13.2.
   source: https://github.com/mne-tools/mne-python at tag v1.13.2
@@ -38,7 +39,9 @@ outcomes:
   notes: Reading (a), across channels at one time, gives 13.0 (M1), 12.3 (PPC) and 25.8 uV (DLPFC) with
     the main readings; the last is 12% above the paper's 23.0. Reading (b), within one channel, gives
[... 43 more lines not kept]
```

**Agent**

The run passed. Now I'll compare its outputs with the earlier run and the text.

**Agent calls Bash**

```bash
python3 - <<'E'
import json,difflib
F='/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f60ff461-7b82-4859-839c-0c221d18b59e/tool-results/b3x7mwtmu.txt'
old=open(F).read().split('\n')
nb=json.load(open('executed/freedberg-2020/reproduce_freedberg_2020.ipynb'))
new=[];last=''
for i,c in enumerate(nb['cells']):
    if c['cell_type']!='code' or i in (5,6,7,8): continue
    t=''.join(''.join(o.get('text','')) for o in c['outputs'] if o['output_type']=='stream')
    if c['metadata'].get('tags')==['round-1-reading']: last=t; continue
    new+=(f"\n#### {i} {c['metadata'].get('tags')}\n"+t[:6000]).split('\n')
print('DIFF vs earlier run'); print('\n'.join(difflib.unified_diff(old,new,n=0,lineterm='')))
print('=====');print(last)
E
python tools/entry.py handover entries/freedberg-2020; python tools/entry.py check entries/freedberg-2020; grep -c "Result:" executed/freedberg-2020/handover/reproduce_freedberg_2020.ipynb; git status --short | grep -v '^??'; date -u
```

```
DIFF vs earlier run
--- 
+++ 
@@ -1 +0,0 @@
-Thu Dec 31 06:37:20 UTC 2026
@@ -5 +4 @@
-20 participants read, cleaned and compared in 19.8 min
+20 participants read, cleaned and compared in 18.4 min
@@ -61 +60 @@
-cluster tests in 5.8 min; 64 combinations of O1 to O5, main one ('t', 'same index', 'hjorth4', 'interp', 'rules')
+cluster tests in 5.7 min; 64 combinations of O1 to O5, main one ('t', 'same index', 'hjorth4', 'interp', 'rules')
@@ -633,3 +631,0 @@
-notebook time 26 min
-
-
=====
Round 1 rejects 1649 of 3466 components by all the default rules, 123 by the pulse rule alone

Drop with the pulse rule only in round 1, other readings of O3 and O4 (paper's ends of significance):
   hjorth4 interp {'a': ([137, 197, 137], 157.0, 'partially_reproduced'), 'b': ([146, 155, 153], 151.33, 'partially_reproduced')}
[... 101 more lines not kept]
```

**Agent**

All the numbers in the text and record match the run. One last accuracy fix in the record: the pulse-only reading was run under the first seed only.

**Agent calls Bash**

```bash
python - <<'E'
import yaml
p='attempts/freedberg-2020-01.yaml'; d=yaml.safe_load(open(p)); n=0
for o in d['outcomes']:
    for i,x in enumerate(o['deviations']):
        for a in ("That reading is run and shown for this claim and does not decide.","That reading is run and does not decide."):
            if x.endswith(a): o['deviations'][i]=x[:-len(a)]+"That reading is run, under the first of the five seeds only, and does not decide."; n+=1
print(n); open(p,'w').write(yaml.safe_dump(d,sort_keys=False,width=100,allow_unicode=True))
E
python tools/entry.py check entries/freedberg-2020; git diff --stat; rm -rf $TMPDIR/tesa $TMPDIR/*.pkl
```

```
Permission for this tool use was denied. It requires approval, and this session has no approval surface — nobody can answer a permission prompt here — so it was denied automatically. The action was NOT performed; do not claim it succeeded, and do not retry it: this action, and anything else that requires approval, will be denied the same way for the rest of this session. Tell the user what was blocked and why you needed it, then continue with the parts of the task that do not require approval. What required approval: Dangerous rm operation detected in `rm -rf $TMPDIR/tesa $TMPDIR/*.pkl`. The target '$TMPDIR/*.pkl' is a shell variable expansion: when $TMPDIR is unset or empty it becomes `/`, `/*` or a top-level path. This requires explicit approval and cannot be auto-allowed by permission rules.

This check does not fire on a target that cannot expand to the filesystem root: use a literal absolute path: $TMPDIR is normally set, so a guard on it would not stop this rm. Dangerous rm operation on possibly-empty variable path: $TMPDIR/*.pkl in `rm -rf $TMPDIR/tesa $TMPDIR/*.pkl` (use a literal path: $TMPDIR is normally set, so a guard would not stop this)
```

**Agent**

The denial was for the scratch cleanup, which isn't needed. I'll run the record edit without it.

**Agent calls Bash**

```bash
python - <<'E'
import yaml
p='attempts/freedberg-2020-01.yaml'; d=yaml.safe_load(open(p)); n=0
for o in d['outcomes']:
    for i,x in enumerate(o['deviations']):
        for a in ("That reading is run and shown for this claim and does not decide.","That reading is run and does not decide."):
            if x.endswith(a): o['deviations'][i]=x[:-len(a)]+"That reading is run, under the first of the five seeds only, and does not decide."; n+=1
print(n); open(p,'w').write(yaml.safe_dump(d,sort_keys=False,width=100,allow_unicode=True))
E
python tools/entry.py check entries/freedberg-2020; git diff --stat
```

```
16
0 error(s)
 attempts/freedberg-2020-01.yaml                    | 149 +++++++++++++++++----
 entries/freedberg-2020/README.md                   |   7 +
 entries/freedberg-2020/judge.py                    |   1 +
 .../freedberg-2020/reproduce_freedberg_2020.ipynb  | 131 ++++++++++++++++--
 entries/freedberg-2020/tep.py                      |   9 +-
 5 files changed, 260 insertions(+), 37 deletions(-)
```

**Agent**

The reader's answer changed no outcome. The entry is locked and passes its check with 0 errors. It ran clean in 25 minutes, and the handover is built in `executed/freedberg-2020/handover/`. The earlier analysis printed the same numbers as before. I did not verify my own work, commit or push.

## The question

There was one question, on `fig1-sham-lower-amplitude`. It asked whether open detail O5 should also list the reading in which round 1 of ICA rejects by the pulse rule only (TMS-evoked muscle) and round 2 by all the rules.

**Answer:** the claims file stays as it was. The paper does not say which rules were on, so the reader left it to me to weigh the reading under step 1.6.

**What I did with it:**
- **For the reading:** the Methods say round 1 was "to remove large pulse-related artifacts". The example script of TESA, the toolbox the paper cites, turns on only the pulse rule in its first round and every rule in its second. I think this supports the reading better than the default rules in both rounds.
- **Why it decides nothing:** O5 does not list it, and it was proposed when its sham amplitudes were already known. A verifier may weigh this differently.
- **What I added:** a notebook section showing all 16 claims under both readings. The pulse-only reading was run under the first of the five seeds only.

## Outcomes

| Claim | Earlier | Now | With the pulse rule only (does not decide) |
|---|---|---|---|
| `fig1-sham-lower-amplitude` | partially reproduced | partially reproduced | reproduced (11.0, 12.5 and 17.3 uV) |
| `fig6-early-similarity-by-comparison` | not reproduced | not reproduced | partially reproduced |
| `fig6-m1-dlpfc-dissimilar-until-112` | reproduced | reproduced | partially reproduced (0 of 32 combinations in tolerance) |
| `fig5-repeatability-drop` | reproduced | reproduced | partially reproduced in the main combination (157 ms), reproduced with the Laplacian |

The other 12 claims keep their earlier outcomes, and the pulse-only reading would give the same ones:
- **Reproduced:** `fig4-topographies-converge`, `fig5-repeatability-peaks-early`, `fig6-similarity-decay`
- **Partially reproduced:** `fig1-active-amplitude`, `fig6-common-epochs`, `fig6-rise-onsets`, `fig6-no-common-early-epoch`, `fig6-first-onset-by-comparison-type`, `fig6-m1-ppc-early-similarity`, `hjorth-does-not-change-results`
- **Not reproduced:** `fig5-repeatability-duration`, `early-components-site-specific`

So the reading would move four outcomes, two in each direction. If clusters are also sized by the usual summed statistic, a variant that does not decide, it fits the paper's main conclusion worse. In 30 of 32 combinations some time point before 80 ms is then common to all six comparisons.

## Changes to the record

- Each claim's notes now say what the answer changed, and each claim has a deviation citing the Methods passage and the TESA script.
- The preprocessing question for the paper's authors now asks whether only the pulse rule was on in round 1.
- The README and the notebook summary describe the answer.

Two shell commands were denied. One only re-read earlier output, which I got another way. The other included deleting my scratch files, so those remain in the temporary directory, outside the repository.

## End of run

39 turns, 51 minutes, $2.54 at API prices, result: success.
