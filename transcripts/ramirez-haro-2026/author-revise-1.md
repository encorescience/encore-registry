# ramirez-haro-2026 · author-revise-1 · run 52650756099

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/ramirez-haro-2026/verifier-1-report.md; ls -R entries/ramirez-haro-2026 paper questions transcripts/ramirez-haro-2026 | head -80; wc docs/protocol.md
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
Wed Dec 30 01:09:02 UTC 2026
Cell numbers are 0-indexed in the .ipynb. "Main" means 27 participants, 24 folds and smoothed accuracies.

## A. Outcomes

| Claim | My outcome | Reason |
|---|---|---|
| fig2a-exp1-accuracy | blocked (data_missing) | I listed the archive: 64 files, all EEG, events or metadata, with no behavioral file. 1.0.0 is the only snapshot. The README mentions the two behavioral experiments but gives only the OSF link for code and stimuli. No part is testable. |
| fig2a-exp1-rt | blocked (data_missing) | Same. |
| fig2b-exp2-accuracy | blocked (data_missing) | Same. |
| fig2b-exp2-rt | blocked (data_missing) | Same. |
| fig3-alignment-decodable | reproduced | Onset is 148.9 ms (T1) and 149.9 ms (T2), against 150 ± 15 (cell 22). It stays at 144.9–149.9 ms when any one participant is left out. The effect is small (peak accuracy 0.506), and unsmoothed accuracies give no run. |
| fig4a-category-above-chance | partially_reproduced | Both conditions have T1 runs, but onsets are 557.9 ms (aligned) and 189.9 ms (misaligned). The curve reading gives 112.9 and 114.9 ms, just outside 90–110 (cell 25). |
| fig4a-object-above-chance | partially_reproduced | Both conditions are clearly above chance, but earlier than stated. Onsets for aligned/misaligned are 76.9/85.9 ms (T1), 77.9/88.9 ms (T2) and 71.9/76.9 ms (curve), against 90–110 (cell 27). |
| fig4a-category-time-course | reproduced | Reading (b) gives aligned shares of 0.60 and 0.71, and misaligned shares of 0.66 and 0.06. Reading (a) also holds; (c) does not (cell 31). |
| fig4a-object-time-course | reproduced | Under (a) with T2, the last runs end at 360 and 274 ms. Under (b), shares are 0.86 then 0.21 (aligned) and 0.99 then 0.42 (misaligned). T1 fails for misaligned, at 468 ms (cell 32). |
| fig4c-category-no-alignment-effect | reproduced | Main has no run with BF ≥ 3 for 9 samples. The largest BF is 3.44 at 516 ms, and 95% of samples are below 1 (cell 33). The 12-fold variant does have two such runs (
[... 142 more lines not kept]
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b0a984a8-2310-4af5-9955-f4dd459c9c10/tool-results/bek7kxe7g.txt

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

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 60,
 "limit": 420
}
```

```
60	
61	Read the code the paper links to before writing criteria. Say what it holds,
62	and record the repository and commit read. Where the Methods leave a choice
63	open and the code settles it, follow the code and say so. Where they disagree,
64	follow the Methods for the main result and name the code's choice as a
65	variant. When more sources disagree (the Methods, the analysis code, the
66	stimulus software), the Methods come first, then the paper's analysis code,
67	then other software.
68	
69	### 3. Write the claims file
70	
71	Write `claims/<paper>.yaml`, one file for the paper, across all its datasets. Its opening comment
72	says which text was read (the version of record or a preprint version, and the
73	supplement), and describes the data the paper used: the subjects, sessions,
74	conditions and measured variables, as the paper reports them, so that the
75	author can find them in the dataset.
76	
77	   - One claim per finding, at the level of a figure panel or a reported
78	     number when the full text is available. Cover the paper's main findings,
79	     including those the dataset cannot test.
[... 400 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 480,
 "limit": 340
}
```

````
480	4. **Summary.** A table of all claims and outcomes, how the analysis differs
481	   from the paper's, and what was found about the dataset.
482	
483	### 4. Lock, check and run
484	
485	```bash
486	python tools/entry.py lock entries/<name>
487	python tools/entry.py all  entries/<name>    # check, then run from a clean environment
488	```
489	
490	`lock` pins every package, with its hashes, for the entry's Python version, and records that version as
491	`python` in entry.yaml (the registry's current one for a new entry). Commit notebooks without outputs. Read the executed copy in
492	`executed/<name>/` and confirm the conclusions still match the numbers: counts
493	near a threshold can move when a random split changes.
494	
495	`run` keeps a stamp of what it ran from beside the executed copies in
496	`executed/<name>/`. When nothing it reads has changed since (the entry's files,
497	which name its Python and its datasets' versions), `run` and `all` reuse those
498	copies, say so, and execute nothing; `--fresh` executes all the same. A run of
499	yours starts with the executed copies of the entry as it is, when a run of it
[... 320 more lines not kept]
````

**Agent calls Bash**

```bash
cat CLAUDE.md 2>/dev/null; cat entries/ramirez-haro-2026/entry.yaml entries/ramirez-haro-2026/README.md; find . -path ./.git -prune -o -name '*ramirez*' -print; nproc; free -g; df -h .
```

```
schema_version: 1
name: ramirez-haro-2026
type: reproduction
title: EEG decoding of partly hidden objects behind illusory shapes (Ramírez-Haro et al. 2026)
description: Tests the EEG findings of Ramírez-Haro, Moerel, Quek, Varlet and Grootswagers (2026) on
  OpenNeuro ds009134, which holds the raw EEG of 27 participants with events. It decodes the alignment
  of Kanizsa inducers, and the category and identity of partial object images, at each millisecond, and
  tests with Bayes factors when each can be decoded and whether alignment matters. The two online
  behavioral experiments are not in the dataset.
license: Apache-2.0
python: "3.13"
notebooks:
- path: reproduce_ramirez_haro_2026.ipynb
  title: Reproducing Ramírez-Haro et al. (2026) from OpenNeuro ds009134
  runtime_minutes: 26
helpers:
- kanizsa_eeg.py
related:
- id: openneuro:ds009134/1.0.0
  relation: uses_data
[... 57 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/ramirez-haro-2026/kanizsa_eeg.py; python tools/entry.py --help; ls; ls data 2>/dev/null
```

```
Exit code 2
"""Load OpenNeuro ds009134 (snapshot 1.0.0), preprocess its EEG, decode it, and compute Bayes factors.

Where each parameter comes from. Letters are the shared methods in the opening comment of
claims/ramirez-haro-2026.yaml, which cites the paper (doi:10.1167/jov.26.8.4) and its code
(github.com/Almudena607/illusory-occlusion at 6749109915937bd66b5042d21cb221cf0eed0e22).

- Preprocessing (P): Methods, "EEG recording and preprocessing". Common average reference, 0.1 to 100 Hz,
  epochs of -100 to 800 ms, baseline -100 to 0 ms, then down-sampling to 1000 Hz. The order (reference,
  filter, epoch, resample), the 64 scalp channels and MNE's default filter and resampling settings
  are those of run_preprocess in eeg/data/functions.py.
- Labels (L): the file name in `stimpath`, as functions.py reads it.
- Decoding (D): Methods, "EEG decoding analyses", and functions.py. Linear discriminant analysis with equal
  priors at each sample, leaving one sequence out, balanced accuracy averaged over folds.
  The pooled covariance is solved directly, which gives the same classifier as scikit-learn's default (SVD)
  solver; `lda_check` compares the two. The average reference makes the 64 channels sum to zero, so one
  channel is dropped before solving; LDA does not change under an invertible linear map of the remaining 63.
- Smoothing (S): centered rolling mean of 10 samples, min_periods 1, from the paper's notebook.
- Bayes factors (B): Methods, "Statistical analysis", and statistics.R. Cauchy prior of width 0.707,
  truncated to the stated interval, against the point null.
[... 212 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 125,400p entries/ramirez-haro-2026/kanizsa_eeg.py
```

```
b = np.frombuffer(raw, np.uint8).reshape(last - first, ns, spr, 3)
        span = slice(first * spr, last * spr)
        for ch in list(range(64)) + [status_at]:
            v = np.zeros((last - first, spr, 4), np.uint8)
            v[..., 1:] = b[:, ch]
            v = (v.reshape(-1, 4).view("<i4")[:, 0]) >> 8
            if ch == status_at:
                status[span] = v
            else:
                eeg[ch, span] = v

    with ThreadPoolExecutor(8) as pool:
        list(pool.map(part, range(0, nrec, step)))
    return eeg, status, head


def trigger_onsets(status):
    """Samples where the 16 trigger bits change, and their new values (functions.py, run_preprocess)."""
    v = status & 0xFFFF
    at = 1 + np.flatnonzero(np.diff(v))
[... 256 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dump.py <<'E'
import nbformat,sys
nb=nbformat.read(sys.argv[1],4)
a,b=int(sys.argv[2]),int(sys.argv[3])
for i,c in enumerate(nb.cells[a:b],a):
    print(f"\n##### [{i}] {c.cell_type} {c.metadata.get('tags','')}")
    print(c.source)
    for o in c.get('outputs',[]):
        t=o.get('text') or o.get('data',{}).get('text/plain','')
        print('--- OUT\n'+t[:6000])
E
python $TMPDIR/dump.py executed/ramirez-haro-2026/reproduce_ramirez_haro_2026.ipynb 0 20 > $TMPDIR/a.txt; python $TMPDIR/dump.py executed/ramirez-haro-2026/reproduce_ramirez_haro_2026.ipynb 20 31 > $TMPDIR/b.txt;python $TMPDIR/dump.py executed/ramirez-haro-2026/reproduce_ramirez_haro_2026.ipynb 31 60 > $TMPDIR/c.txt; wc -c $TMPDIR/?.txt; head -c 29000 $TMPDIR/a.txt
```

**Agent calls Bash**

```bash
tail -c +29001 $TMPDIR/a.txt
```

**Agent calls Bash**

```bash
head -c 29000 $TMPDIR/b.txt
```

```
33885 /tmp/claude-1001/a.txt
17437 /tmp/claude-1001/b.txt
30474 /tmp/claude-1001/c.txt
81796 total

##### [0] markdown 
# Reproducing Ramírez-Haro et al. (2026) from OpenNeuro ds009134

**Paper.** Ramírez-Haro A, Moerel D, Quek GL, Varlet M, Grootswagers T (2026). The neural processes of
illusory occlusion in object recognition. *Journal of Vision* 26(8):4.
[doi:10.1167/jov.26.8.4](https://doi.org/10.1167/jov.26.8.4). The claims file was written from the published
article as served by PubMed Central (PMC13505799), and from the authors' code
(`github.com/Almudena607/illusory-occlusion`, commit 6749109).

**Dataset.** [OpenNeuro ds009134](https://openneuro.org/datasets/ds009134/versions/1.0.0), snapshot 1.0.0,
doi:10.18112/openneuro.ds009134.v1.0.0. The paper cites no version. This is the only published snapshot, so
it is the one pinned. The `id` (checksum) of every file read is printed below.

**What the dataset holds.** Raw BioSemi EEG of the paper's EEG experiment: 28 recordings, 27 of them with an events
table, where the paper analyses 29 participants. One recording (sub-12) is cut short. The two online behavioral
[... 402 more lines not kept]
```

```
code:", {int(v): int((value == v).sum()) for v in np.unique(value)})
print("A stimulus-onset trigger has one code (40708) whatever the stimulus, so the stimuli cannot be read from the recording.")
for name in ("README.txt", "CHANGES", "participants.json"):
    print(name, "mentions sub-22 or an exclusion:", any(w in ke.get(files[name]["urls"][0]).decode("utf-8").lower() for w in ("22", "exclu", "technical")))
del status
--- OUT
sub-22, recorded 04.04.2413.54.13 ; triggers by code: {4: 1, 516: 1, 32516: 4516, 34564: 24, 36612: 24, 40708: 4468}
A stimulus-onset trigger has one code (40708) whatever the stimulus, so the stimuli cannot be read from the recording.
README.txt mentions sub-22 or an exclusion: False

--- OUT
CHANGES mentions sub-22 or an exclusion: False
participants.json mentions sub-22 or an exclusion: False


##### [16] code ['finding-stimulus-clock']
sidecar = ke.requests.get(files["task-detection_events.json"]["urls"][0]).json()
print("time_stimon:", sidecar["time_stimon"]["Description"])
offset = pd.DataFrame({s: (ev.onset - ev.time_stimon).agg(["min", "max"]) for s, ev in
                       ((s, ke.load_events(files, s)) for s in ke.usable_subjects(files))}).T
[... 63 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29001 $TMPDIR/b.txt; head -c 20000 $TMPDIR/c.txt
```

```
##### [20] code 
acc = {k: ke.smooth(v) for k, v in raw_acc.items()}
keep = np.array(subjects) != "sub-12"
LEVEL = {"aligned": 0.5, "partial": 0.5, "category": 0.5, "object": 1 / 30}
SIDES = ("aligned", "misaligned")

def table(label, trials, folds="sequences"):
    """Runs above chance in the main set and in the variants."""
    chance = LEVEL[label]
    sets = {"main": acc[label, trials, folds], "without sub-12": acc[label, trials, folds][keep],
            "unsmoothed": raw_acc[label, trials, folds]}
    if (label, trials, "blocks") in acc and folds == "sequences":
        sets["12 folds (code)"] = acc[label, trials, "blocks"]
    return {name: ke.above_chance(a, chance, ms) for name, a in sets.items()}

def show(runs):
    for name, readings in runs.items():
        for reading, found in readings.items():
            print(f"  {name:16s} {reading:6s} onset {ke.onset(found):6.1f} ms; runs:",
                  ", ".join(f"{a:.0f}-{b:.0f}" for a, b, _ in found) or "none")
[... 240 more lines not kept]
```

```
##### [31] markdown 
## Figure 4, as computed here

##### [32] code 
fig, axes = plt.subplots(3, 2, figsize=(11, 8), sharex=True)
for col, label in enumerate(("category", "object")):
    pair = [acc[label, side, "sequences"] for side in SIDES]
    axes[0, col].axhline(LEVEL[label], color="#888888", lw=0.8)
    for side, a in zip(SIDES, pair):
        m, s = a.mean(0), ke.se(a)
        axes[0, col].fill_between(ms, m - s, m + s, color=COLOR[side], alpha=0.2, lw=0)
        axes[0, col].plot(ms, m, color=COLOR[side], lw=2, label=side)
        axes[1, col].plot(ms, ke.bf_chance(a, LEVEL[label]), color=COLOR[side], lw=2, label=side)
        print(f"{label}, {side}: accuracy {m.min():.4f} to {m.max():.4f}; Bayes factor against chance {ke.bf_chance(a, LEVEL[label]).min():.2g} to {ke.bf_chance(a, LEVEL[label]).max():.3g}")
    diff = ke.bf_difference(*pair)
    print(f"{label}: Bayes factor of the difference {diff.min():.2g} to {diff.max():.3g}")
    axes[2, col].plot(ms, diff, color="#444444", lw=1.5)
    style(axes[0, col], f"{label.capitalize()} decoding, partial images, mean and standard error", "Balanced accuracy")
    style(axes[1, col], "Bayes factor against chance", "Bayes factor")
    style(axes[2, col], "Bayes factor, aligned against misaligned", "Bayes factor")
[... 326 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +20001 $TMPDIR/c.txt
```

**Agent calls Bash**

```bash
cat attempts/ramirez-haro-2026-01.yaml
```

```
1 ms  largest BF   901.9 at 105 ms, misaligned minus aligned +0.0050; holds with (c) BF > 1: True, (d) BF >= 3: True; samples with BF >= 3: 13
main             (a) 200-300 ms    largest BF   491.5 at 222 ms, misaligned minus aligned +0.0036; holds with (c) BF > 1: True, (d) BF >= 3: True; samples with BF >= 3: 10
main             (b) 200-800 ms    largest BF   491.5 at 222 ms, misaligned minus aligned +0.0036; holds with (c) BF > 1: True, (d) BF >= 3: True; samples with BF >= 3: 10

--- OUT
without sub-12   early, 90-121 ms  largest BF  1679.3 at 105 ms, misaligned minus aligned +0.0052; holds with (c) BF > 1: True, (d) BF >= 3: True; samples with BF >= 3: 13
without sub-12   (a) 200-300 ms    largest BF   231.2 at 222 ms, misaligned minus aligned +0.0034; holds with (c) BF > 1: True, (d) BF >= 3: True; samples with BF >= 3: 10
without sub-12   (b) 200-800 ms    largest BF   231.2 at 222 ms, misaligned minus aligned +0.0034; holds with (c) BF > 1: True, (d) BF >= 3: True; samples with BF >= 3: 12

--- OUT
12 folds (code)  early, 90-121 ms  largest BF    89.7 at 104 ms, misaligned minus aligned +0.0044; holds with (c) BF > 1: True, (d) BF >= 3: True; samples with BF >= 3: 9
12 folds (code)  (a) 200-300 ms    largest BF    28.6 at 222 ms, misaligned minus aligned +0.0032; holds with (c) BF > 1: True, (d) BF >= 3: True; samples with BF >= 3: 7
12 folds (code)  (b) 200-800 ms    largest BF    28.6 at 222 ms, misaligned minus aligned +0.0032; holds with (c) BF > 1: True, (d) BF >= 3: True; samples with BF >= 3: 7


##### [43] markdown 
**Result: reproduced.** Both windows hold under every reading. The largest Bayes factor is 902 at 105 ms and 492 at 222 ms, with misaligned higher by 0.0050
and 0.0036. The largest value before stimulus onset, where there is no true difference, is 11.9. The same holds without sub-12 and with the code's 12 folds.

## objects-decoded-before-illusion
[... 114 more lines not kept]
```

```
schema_version: 3
id: ramirez-haro-2026-01
datasets:
- archive: openneuro
  id: ds009134
  version: 1.0.0
  doi: 10.18112/openneuro.ds009134.v1.0.0
  relation: primary
paper: doi:10.1167/jov.26.8.4
date: 2026-12-29
entry: ramirez-haro-2026
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-6
    protocol: pilot-20
  runner:
[... 217 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/ramirez-haro-2026.yaml questions/ramirez-haro-2026.yaml
```

```
# Claims for Ramirez-Haro et al. (2026), "The neural processes of illusory occlusion in object
# recognition", Journal of Vision 26(8):4, doi:10.1167/jov.26.8.4, tested on OPENNEURO:ds009134.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-29,
# protocol as stated in docs/protocol.md (version pilot-20, Reader).
#
# Text read. The published article as served by PubMed Central (PMC13505799, JATS flattened),
# paper/10.1167-jov.26.8.4.txt, main text and Methods. It cites no supplement. No PDF was supplied, so the
# published figures were not seen, only their legends. The authors' notebook (below) holds
# drafts of Figures 3 and 4, which were looked at.
#
# Seen of the dataset: the sentences of its archive description quoted in
# papers/match/openneuro-ds009134.yaml, and that record's remark that it holds raw EEG (28 subject
# folders, 27 events files) and not the two online experiments. No data or file was opened.
#
# Data the paper used.
#   EEG experiment. 29 participants analysed (one more excluded for a technical error; the code names it
#   as subject 22). BioSemi, 64+2 electrodes, 2048 Hz. 360 stimuli, which are 90 grayscale object images
#   (30 objects, 3 exemplars each, in 10 categories, half biological) by partial or full image by aligned or
#   misaligned Kanizsa inducers. 200 ms on, 200 ms off, 24 sequences of 180 stimuli, 12 repetitions of each
#   stimulus. Two to eight targets per sequence (Kanizsa figures without an object) were counted by the
[... 369 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; mkdir -p $TMPDIR/code; cd $TMPDIR/code; B=https://raw.githubusercontent.com/Almudena607/illusory-occlusion/6749109915937bd66b5042d21cb221cf0eed0e22; for f in eeg/data/functions.py eeg/data/statistics.R eeg/data/steps.ipynb eeg/main_experiment.py; do curl -sSL -o $(basename $f) -w "%{http_code} %{size_download}\n" $B/$f; done; cat functions.py; cat statistics.R; grep -n "sequencenumber" main_experiment.py
```

```
Wed Dec 30 01:09:28 UTC 2026
200 15784
200 12446
200 2667043
200 10537
import os
import pandas as pd
import numpy as np

import matplotlib.pyplot as plt
from tqdm import tqdm
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression,Ridge,LinearRegression
from sklearn.model_selection import GroupKFold,LeaveOneGroupOut
from sklearn.discriminant_analysis import LinearDiscriminantAnalysis
from sklearn.svm import LinearSVR,LinearSVC

import mne
from mne.decoding import (
[... 841 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i -E "decod|sustain|Bayes|smooth|sequence|noise|exclu" paper/*.txt | cut -c1-1800 | head -60
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls -t attempts | head -400 | xargs -I{} grep -l "^verifications" attempts/{} | head -5; python - <<'E'
import json,glob
for f in glob.glob('schemas/*attempt*'):
    d=json.load(open(f)); s=json.dumps(d,indent=1)
    i=s.find('"verifications"'); print(f,s[i:i+6000])
    i=s.find('"inputs"'); print(s[i:i+1500])
E
git log --oneline | head -3; sed -n 1,60p entries/ramirez-haro-2026/requirements.in
```

```
attempts/zhu-2026-01.yaml
attempts/zynudheen-2026-01.yaml
attempts/zhuang-2025-01.yaml
attempts/zhu-2023-02.yaml
attempts/zhong-2026-01.yaml
xargs: grep: terminated by signal 13
schemas/attempt.schema.json "verifications": {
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
[... 233 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; python - <<'E'
import json,re
nb=json.load(open('steps.ipynb'))
for i,c in enumerate(nb['cells']):
    s=''.join(c['source'])
    if re.search(r'rolling|consecutive|std\(|> ?2|>= ?3|control',s):
        print(f'##### [{i}] {c["cell_type"]}\n{s[:6000]}')
        for o in c.get('outputs',[]):
            t=''.join(o.get('text',[]))
            if t and len(t)<3000: print('--OUT',t)
E
```

```
##### [0] code
import os
import pandas as pd
import numpy as np
import mne

import matplotlib
import matplotlib.pyplot as plt
from matplotlib.colors import LogNorm

import json


print("pandas version:", pd.__version__)
print("numpy version:", np.__version__)
print("mne version:", mne.__version__)
print("matplotlib version:", matplotlib.__version__)
print("json version:", json.__version__)

from functions import run_preprocess, run_control_decoding, run_main_decoding
[... 477 more lines not kept]
```

**Agent calls Bash**

```bash
for f in $(grep -l '^verifications' attempts/*.yaml | head -200 | tail -3); do echo == $f; sed -n '/^verifications/,$p' $f | cut -c1-400 | head -60; done; grep -ln "raw.githubusercontent" entries/*/*.ipynb entries/*/*.py | head; sed -n 1,80p docs/agents/author-revise*.md | head -120; ls docs/agents
```

```
== attempts/frassineti-2024-01.yaml
verifications:
- date: '2026-12-27'
  kind: agent
  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
  reviewed: The first executed notebook with the conclusion cells and the summary removed, the helper
    module and the claims file, with the paper's text and supplement. The verifier tested helper functions
    on synthetic inputs and compared the ports with the authors' code. Its report is transcripts/frassineti-2024/verifier-1-report.md.
    It agreed with every outcome. Points that belong to no single claim were answered as follows. The
    first brain-to-heart value, dropped by a slip in the port of the 2019 model (Problem 7), is kept again.
    The lag window (Problem 8) is corrected. ECG traces with the beats used are shown for the two worst
    windows. The seizure set (Problem 5) and the treatment of seizures as independent (Problem 6) stay
    as they were, with their variants. MATLAB could not be run and the paper does not list its events,
    so those two checks stay open. The verifier also could not check the rule for readings that disagree,
    as docs/protocol.md was not in its materials, nor what was read from the images of Figures 1 to 3,
    which it was not given.
  results:
  - claim: fig1-htb-lf-widespread
    agrees: true
    outcome: not_reproduced
[... 205 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/names.py <<'E'
import sys; sys.path.insert(0,'entries/ramirez-haro-2026')
import kanizsa_eeg as ke
f=ke.list_files(); ev=ke.load_events(f,'sub-01'); o=ev[ev.istarget==0]
s=sorted(o.stimulus.unique()); print(len(s)); print("\n".join(s[::4]))
print(ev[ev.istarget==1].stimulus.unique()[:6])
E
PY=$(ls executed/ramirez-haro-2026/.venv/bin/python 2>/dev/null); echo "PY=$PY"; ls -a executed/ramirez-haro-2026 executed/ramirez-haro-2026/.venv; uv --version
if [ -z "$PY" ]; then uv venv -q --python 3.13 $TMPDIR/v && VIRTUAL_ENV=$TMPDIR/v uv pip install -q -r entries/ramirez-haro-2026/requirements.lock.txt; PY=$TMPDIR/v/bin/python; fi
$PY $TMPDIR/names.py
```

```
PY=executed/ramirez-haro-2026/.venv/bin/python
executed/ramirez-haro-2026:
.
..
.clean-run.json
.venv
reproduce_ramirez_haro_2026.ipynb
result.json

executed/ramirez-haro-2026/.venv:
.
..
.gitignore
.lock
CACHEDIR.TAG
bin
lib
lib64
pyvenv.cfg
share
[... 94 more lines not kept]
```

**Agent**

Labels are fine: each three-digit code maps to one name (glasses, hat, socks, ...). Only the check's pattern was broken. Next I'm editing the helper.

**Agent calls Bash**

```bash
python - <<'E'
p='entries/ramirez-haro-2026/kanizsa_eeg.py'
s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
r('''import io
import warnings''','''import io
import json
import re
import warnings''')
r('''def list_files():''','''CODE = ("https://raw.githubusercontent.com/Almudena607/illusory-occlusion/"
        "6749109915937bd66b5042d21cb221cf0eed0e22/")


def code_source(path):
    """The authors' code at the commit the claims file cites, as (place, line) pairs; for a notebook, its cells and printed text."""
    text = get(CODE + path).decode("utf-8")
    if not path.endswith(".ipynb"):
        return [(f"line {i}", line) for i, line in enumerate(text.splitlines(), 1)]
    out = []
    for i, cell in enumerate(json.loads(text)["cells"]):
        out += [(f"cell {i}", line) for line in "".join(cell["source"]).splitlines()]
        for output in cell.get("outputs", []):
            out += [(f"cell {i}, output", line) for line in "".join(output.get("text", [])).splitlines()]
    return out


def code_lines(source, pattern, where=""):
    """The lines of `source` that match `pattern`, in places that match `where`."""
    return [(place, line.strip()) for place, line in source if re.search(pattern, line) and re.search(where, place)]


def list_files():''')
r('''    cut = ev.onsetsample + LAST >= eeg.shape[1]
    all_events, ev = len(ev), ev[~ev.sequencenumber.isin(ev.sequencenumber[cut])]
''','''    all_events, ev = len(ev), complete_sequences(ev, eeg.shape[1])
''')
r('''def decode_subject(ev, raw):''','''def complete_sequences(ev, samples):
    """The events of the sequences whose every epoch lies inside a recording of this many samples."""
    cut = ev.onsetsample + LAST >= samples
    return ev[~ev.sequencenumber.isin(ev.sequencenumber[cut])]


def decode_subject(ev, raw):''')
r('def decode_all(files, subjects, check=None, log=print):','def decode_all(files, subjects, check=(), log=print):')
r('''and, for the subject `check`, the
    comparison of the fast routines with MNE and scikit-learn.''','''and, for the subjects in
    `check`, the comparison of the fast routines with MNE and scikit-learn.''')
r('accs, infos, compared = [], [], None','accs, infos, compared = [], [], []')
r('''            if sub == check:
                compared = compare_routines(ev, raw, x, acc)''','''            if sub in check:
                compared.append(compare_routines(ev, raw, x, acc).assign(subject=sub))''')
r('times * 1000, compared)','times * 1000, pd.concat(compared) if compared else None)')
a=s.index('def compare_routines'); b=s.index('def se(acc)')
s=s[:a]+'''def compare_routines(ev, raw, x, acc):
    """Largest differences between this module's preprocessing and decoding and MNE's and scikit-learn's.

    Three channels at every sample and trial, and five decoding analyses at eight samples from -50 to 750 ms.
    """
    eeg, _, head = raw
    ev = complete_sequences(ev, eeg.shape[1])
    out = []
    for ch in (0, 31, 47):
        direct = mne_check(eeg, head["gain"][ch], ev.onsetsample.to_numpy(), ch)
        out.append((f"epochs of channel {ch + 1}, uV, against MNE", float(np.abs(x[:, ch] - direct).max()), float(direct.std())))
    shown, partial, aligned = (ev.istarget == 0).to_numpy(), ev.partial.to_numpy(), ev.aligned.to_numpy()
    samples = [50, 150, 200, 250, 330, 400, 600, 850]
    for label, key, m in (("aligned", "all", shown), ("category", "aligned", shown & partial & aligned),
                          ("category", "misaligned", shown & partial & ~aligned), ("object", "aligned", shown & partial & aligned),
                          ("object", "misaligned", shown & partial & ~aligned)):
        sk = lda_check(x[m], ev[label].to_numpy()[m], ev.sequencenumber.to_numpy()[m], samples)
        out.append((f"accuracy, {label}, {key}, 8 samples, against scikit-learn",
                    float(np.abs(sk - acc[label, key, "sequences"][samples]).max()), float(sk.mean())))
    return pd.DataFrame(out, columns=["what", "largest difference", "SD or mean of the values"])


'''+s[b:]
r('''def se(acc):
    """(S). Standard error over participants, with the standard deviation numpy gives by default, as in the paper's notebook."""
    return acc.std(0) / np.sqrt(len(acc))''','''def se(acc, ddof=0):
    """(S). Standard error over participants. The default is the standard deviation numpy gives by default, as in the
    paper's notebook (np.nanstd); ddof=1 gives the sample standard deviation, a variant."""
    return acc.std(0, ddof=ddof) / np.sqrt(len(acc))''')
r('def above_chance(acc, chance, ms):','def above_chance(acc, chance, ms, ddof=0):')
r('acc.mean(0) - se(acc) > chance, ms)}','acc.mean(0) - se(acc, ddof) > chance, ms)}')
r('`lda_check` compares the two.','`compare_routines` compares the two in three subjects.')
open(p,'w').write(s)
E
cat > $TMPDIR/cache.py <<'E'
import sys,time,pickle,os,resource; sys.path.insert(0,'entries/ramirez-haro-2026')
import kanizsa_eeg as ke
f=ke.list_files(); subs=ke.usable_subjects(f)
if len(sys.argv)>1: subs=sys.argv[1:]
t=time.time()
r=ke.decode_all(f,subs,check=("sub-01","sub-12","sub-26"))
print(time.time()-t, resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
print(r[3].to_string())
pickle.dump(r,open(os.environ['TMPDIR']+'/cache.pkl','wb'))
E
executed/ramirez-haro-2026/.venv/bin/python $TMPDIR/cache.py sub-12 && date -u
```

```
sub-12 48 s; 48.209575176239014 3.794712
                                                              what  largest difference  SD or mean of the values subject
0                             epochs of channel 1, uV, against MNE            0.000031                 39.362710  sub-12
1                            epochs of channel 32, uV, against MNE            0.000008                  9.818519  sub-12
2                            epochs of channel 48, uV, against MNE            0.000007                  9.700330  sub-12
3          accuracy, aligned, all, 8 samples, against scikit-learn            0.000000                  0.508246  sub-12
4     accuracy, category, aligned, 8 samples, against scikit-learn            0.000000                  0.501720  sub-12
5  accuracy, category, misaligned, 8 samples, against scikit-learn            0.000000                  0.490169  sub-12
6       accuracy, object, aligned, 8 samples, against scikit-learn            0.000000                  0.033723  sub-12
7    accuracy, object, misaligned, 8 samples, against scikit-learn            0.000000                  0.031987  sub-12
Wed Dec 30 01:11:06 UTC 2026
```

**Agent calls Bash**

```bash
cat > $TMPDIR/part.py <<'E'
import sys,time,pickle,os,resource; sys.path.insert(0,'entries/ramirez-haro-2026')
import kanizsa_eeg as ke
ke.WORKERS=2
k=int(sys.argv[1]); f=ke.list_files(); subs=ke.usable_subjects(f)[k::2]
t=time.time()
r=ke.decode_all(f,subs,check=("sub-01","sub-26") if k==0 else ())
pickle.dump((subs,r),open(os.environ['TMPDIR']+f'/part{k}.pkl','wb'))
print(k,len(subs),round(time.time()-t),'s; GB',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
if r[3] is not None: print(r[3].to_string())
E
P=executed/ramirez-haro-2026/.venv/bin/python
$P $TMPDIR/part.py 0 > $TMPDIR/p0.log 2>&1 & $P $TMPDIR/part.py 1 > $TMPDIR/p1.log 2>&1 & wait; cat $TMPDIR/p0.log $TMPDIR/p1.log; date -u
```

**Agent calls Bash**

```bash
cat > $TMPDIR/code.py <<'E'
import sys; sys.path.insert(0,'entries/ramirez-haro-2026')
import kanizsa_eeg as ke
for path, wanted in {
 "eeg/data/functions.py":[(r"y==40708\] #sub 22",""),(r"set_eeg_reference|raw\.filter|mne\.Epochs\(|\.resample\(",""),(r"not x for x in T_all|'_valid_' in x|int\(x\[5\]\)|int\(x\[5:8\]\)",""),(r"groups = ",""),(r"^\s*clf = make|cv=LeaveOneGroupOut",""),(r"scoring=",""),(r"^def run_",""),(r"for c in posval|idx = \[c in x",""),(r"^    posval|_behind_valid_",""),],
 "eeg/data/statistics.R":[(r"nullInterval|complement = |\[2, .bf.\]|results <- ttestBF\(x|smoothed|infn <-|paired =",""),],
 "eeg/data/steps.ipynb":[(r"rolling\(|nanstd|bf_values\[i\] >|>= 9|ABOVE|above 6",""),(r"High BF|Sequences of",r"output")],
}.items():
    src=ke.code_source(path)
    print("==",path,len(src))
    for p,w in wanted:
        for a,b in ke.code_lines(src,p,w): print(f"{a:18s} {b[:170]}")
E
executed/ramirez-haro-2026/.venv/bin/python $TMPDIR/code.py
```

```
sub-01 103 s; sub-03 72 s; sub-05 72 s; sub-08 77 s; sub-10 72 s; sub-12 61 s; sub-14 74 s; sub-16 75 s; sub-18 75 s; sub-20 75 s; sub-24 75 s; sub-26 88 s; sub-28 58 s; sub-30 44 s; 0 14 1019 s; GB 6.162588
                                                              what  largest difference  SD or mean of the values subject
0                             epochs of channel 1, uV, against MNE        6.093100e-05                 50.307312  sub-01
1                            epochs of channel 32, uV, against MNE        7.498256e-06                  8.455530  sub-01
2                            epochs of channel 48, uV, against MNE        7.623740e-06                  7.490094  sub-01
3          accuracy, aligned, all, 8 samples, against scikit-learn        0.000000e+00                  0.499603  sub-01
4     accuracy, category, aligned, 8 samples, against scikit-learn        0.000000e+00                  0.501584  sub-01
5  accuracy, category, misaligned, 8 samples, against scikit-learn        0.000000e+00                  0.497439  sub-01
6       accuracy, object, aligned, 8 samples, against scikit-learn        0.000000e+00                  0.032584  sub-01
7    accuracy, object, misaligned, 8 samples, against scikit-learn        0.000000e+00                  0.037477  sub-01
0                             epochs of channel 1, uV, against MNE        7.521624e-06                 10.573353  sub-26
1                            epochs of channel 32, uV, against MNE        1.902709e-06                  5.842667  sub-26
2                            epochs of channel 48, uV, against MNE        1.905542e-06                  5.631999  sub-26
3          accuracy, aligned, all, 8 samples, against scikit-learn        0.000000e+00                  0.494657  sub-26
4     accuracy, category, aligned, 8 samples, against scikit-learn        0.000000e+00                  0.508596  sub-26
5  accuracy, category, misaligned, 8 samples, against scikit-learn        0.000000e+00            
[... 4 more lines not kept]
```

```
== eeg/data/functions.py 400
line 165           raw.set_eeg_reference()
line 166           raw.filter(l_freq=0.1, h_freq=100)
line 168           epochs = mne.Epochs(raw, events, tmin=-0.1, tmax=0.8, baseline=(-0.1, 0), detrend=0, proj=False, preload=True)
line 171           epochs.resample(1000)
line 233           idx = [not x for x in T_all['istarget']]
line 245           y = ['_valid_' in x for x in T['stimpath']]
line 362           supraordinate_y = [int(x[5]) for x in T['stimpath'] if l == list(cat_codes)[0]] #supraordinate
line 365           object_y = [int(x[5:8]) for x in T['stimpath'] if l == list(cat_codes)[2]] #object
line 260           groups = np.array(T['blocksequencenumber'])
line 261           unique_groups = np.unique(groups)
line 267           groups = T['sequencenumber']
line 268           unique_groups = np.unique(groups)
line 367           groups = np.array(T['blocksequencenumber'])
line 272           clf = make_pipeline(LinearDiscriminantAnalysis(priors=(1+0*np.unique(y))/len(np.unique(y))))
line 277           scores = cross_val_multiscore(time_decod, X, y, groups=groups, cv=LeaveOneGroupOut(), n_jobs=-1)
line 378           clf = make_pipeline(LinearDiscriminantAnalysis(priors=(1+0*np.unique(y))/len(np.unique(y))))
line 381           scores = cross_val_multiscore(time_decod, X, y, groups=groups, cv=LeaveOneGroupOut(), n_jobs=-1)
line 274           time_decod = SlidingEstimator(clf, n_jobs=-1, scoring="balanced_accuracy", verbose=0)
line 380           time_decod = SlidingEstimator(clf, n_jobs=-1, scoring="balanced_accuracy", verbose=0)
[... 75 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/edit1.py <<'E'
import nbformat
p='entries/ramirez-haro-2026/reproduce_ramirez_haro_2026.ipynb'
nb=nbformat.read(p,4); c=nb.cells
def r(i,a,b):
    assert c[i].source.count(a)==1,(i,c[i].source.count(a),a); c[i].source=c[i].source.replace(a,b)
r(1,'check="sub-01")','check=("sub-01", "sub-12", "sub-26"))')
i=c[4].source.index('one = events["sub-01"]')
c[4].source=c[4].source[:i]+'''
# The first three digits of a stimulus file name (the object) against the words that follow them.
shown = pd.concat([ev[ev.istarget == 0] for ev in events.values()])
shown = shown[["stimulus", "object", "category"]].join(shown.stimulus.str.extract(r"^\\d{7}_(?P<kind>[a-z]+)_(?P<name>[a-z]+)\\d_"))
print("\\nEvents whose file name has no object name:", int(shown.name.isna().sum()), "of", len(shown))
print("Object names per code:", sorted(shown.groupby("object").name.nunique().unique().tolist()),
      "; codes per object name:", sorted(shown.groupby("name").object.nunique().unique().tolist()))
for (category, kind), part in shown.groupby(["category", "kind"]):
    print(f"category {category:.0f}, '{kind}':", ", ".join(f"{int(k):03d} {v}" for k, v in part.groupby("object").name.first().items()))'''
code=nbformat.v4.new_code_cell('''source = {path: ke.code_source(f"eeg/data/{path}") for path in ("functions.py", "statistics.R", "steps.ipynb")}
shown_lines = {
    "functions.py": [r"set_eeg_reference|raw\\.filter|mne\\.Epochs\\(|\\.resample\\(", r"not x for x in T_all|'_valid_' in x", r"_behind_valid_",
                     r"supraordinate_y = \\[|object_y = \\[", r"^def run_(control|main)", r"^ +groups = ", r"clf = make|scores = cross"],
    "statistics.R": [r"sub_val <-|infn <-", r"nullInterval|complement = |paired = |\\[2, .bf.\\]"],
    "steps.ipynb": [r"\\['object'\\]\\)\\.rolling|\\['validity_decoding'\\]\\)\\.rolling", r"nanstd.*(val|obj)", r"bf_values\\[i\\] >", r"start_index >= 9", r"Sequences of high.*BF:|Factor:|High BF sequence from \\d"]}
for path, patterns in shown_lines.items():
    print(f"\\n{path}")
    for place, line in ke.code_lines(source[path], "|".join(f"(?:{p})" for p in patterns)):
        print(f"  {place:16s} {line[:150]}")''')
code.metadata['tags']=['authors-code']
md=nbformat.v4.new_markdown_cell('''## The authors' code

The lines of the authors' code that the claims file and this notebook refer to, read from their repository at the commit cited.''')
r(22,'''print("\\nPartial images only (variant):")
show({"partial only": ke.above_chance(acc["aligned", "partial only", "sequences"], 0.5, ms)})
''','''print("\\nPartial images only (variant):")
partial_runs = table("aligned", "partial only")
show({f"partial, {name}"[:16]: found for name, found in partial_runs.items()})
print("\\nCurve onset with the sample standard deviation (n - 1): all images",
      f"{ke.onset(ke.above_chance(a, 0.5, ms, 1)['curve']):.1f} ms; partial images only",
      f"{ke.onset(ke.above_chance(acc['aligned', 'partial only', 'sequences'], 0.5, ms, 1)['curve']):.1f} ms")
''')
for i,l in ((26,'category'),(29,'object')):
    r(i,'''    each = a[:, (ms >= 100)''',f'''    print("  curve onset with the sample standard deviation (n - 1):", ke.onset(ke.above_chance(a, LEVEL["{l}"], ms, 1)["curve"]))
    each = a[:, (ms >= 100)''')
c[44].source='''rows = []
sample = {key: ke.above_chance(a, LEVEL[key[0]], ms, 1)["curve"] for key, a in
          {("aligned", "all"): acc["aligned", "all", "sequences"], ("aligned", "partial only"): acc["aligned", "partial only", "sequences"],
           **{(label, side): acc[label, side, "sequences"] for label in ("object", "category") for side in SIDES}}.items()}
for name, illusion_runs, base in (("main", align_runs, "main"), ("without sub-12", align_runs, "without sub-12"), ("unsmoothed", align_runs, "unsmoothed"),
                                  ("illusion from partial only", partial_runs, "main"), ("same, without sub-12", partial_runs, "without sub-12")):
    for reading in ("T1", "T2", "curve", "curve, n - 1"):
        if reading == "curve, n - 1":
            if base != "main":
                continue
            illusion = ke.onset(sample["aligned", "all" if illusion_runs is align_runs else "partial only"])
            found = {(label, side): ke.onset(sample[label, side]) for label in ("object", "category") for side in SIDES}
        else:
            illusion = ke.onset(illusion_runs[base][reading])
            found = {(label, side): ke.onset(kind[side][base][reading]) for label, kind in (("object", object_runs), ("category", category_runs)) for side in SIDES}
        row = {"illusion from": name, "reading": reading, "illusion": illusion}
        for side in SIDES:
            row[f"object, {side}"], row[f"diff., {side}"] = found["object", side], illusion - found["object", side]
        for side in SIDES:
            row[f"category, {side}"] = found["category", side]
        row["object first"] = all(row[f"diff., {s}"] > 0 for s in SIDES)
        row["within 25-75 ms"] = all(25 <= row[f"diff., {s}"] <= 75 for s in SIDES)
        rows.append(row)
print(pd.DataFrame(rows).round(1).to_string(index=False))'''
c[46].source='''def peak(curve):
    return ms[post][curve[post].argmax()]

for name, folds, who in (("main", "sequences", slice(None)), ("without sub-12", "sequences", keep), ("12 folds (code)", "blocks", slice(None))):
    peaks = {}
    for label in ("object", "category"):
        al, mis = (acc[label, s, folds][who] for s in SIDES)
        peaks[label] = [peak(al.mean(0)), peak(mis.mean(0))], peak((al + mis).mean(0) / 2)
        print(f"{name}: {label}, (c) peaks {peaks[label][0][0]:.0f} (aligned) and {peaks[label][0][1]:.0f} ms (misaligned), (d) of the mean {peaks[label][1]:.0f} ms")
    for images in ("all", "partial only"):
        illusion = acc["aligned", images, "sequences"][who]
        start, top = ke.onset(ke.above_chance(illusion, 0.5, ms)["T1"]), peak(illusion.mean(0))
        print(f"   illusion from {images} images: (a) onset {start:.0f} ms, (b) peak {top:.0f} ms")
        for label, (each, both) in peaks.items():
            print(f"      {label:8s} later than:", {f"{x}{y}": bool(np.min(v) > ref) for x, ref in (("a", start), ("b", top)) for y, v in (("c", each), ("d", both))})'''
nb.cells[10:10]=[md,code]
nbformat.write(nb,p)
E
cp entries/ramirez-haro-2026/reproduce_ramirez_haro_2026.ipynb $TMPDIR/orig.ipynb
python $TMPDIR/edit1.py
cat > $TMPDIR/test.py <<'E'
import sys,os,pickle,nbformat,numpy as np,pandas as pd,io,contextlib
os.environ['MPLBACKEND']='Agg'
sys.path.insert(0,'entries/ramirez-haro-2026')
T=os.environ['TMPDIR']
parts=[pickle.load(open(f'{T}/part{k}.pkl','rb')) for k in (0,1)]
subs=[s for p in parts for s in p[0]]; o=np.argsort(subs)
raw={k:np.concatenate([p[1][0][k] for p in parts])[o] for k in parts[0][1][0]}
checks=pd.concat([p[1][1] for p in parts]).iloc[o]
import kanizsa_eeg as ke
ke.decode_all=lambda f,s,check:(raw,checks,parts[0][1][2],parts[0][1][3])
nb=nbformat.read('entries/ramirez-haro-2026/reproduce_ramirez_haro_2026.ipynb',4)
g={}
for i,c in enumerate(nb.cells):
    if c.cell_type!='code' or any(t.startswith('finding') for t in c.metadata.get('tags',[])): continue
    print(f"\n######## [{i}] {c.metadata.get('tags','')}")
    exec(compile(c.source,f'cell{i}','exec'),g)
E
time executed/ramirez-haro-2026/.venv/bin/python $TMPDIR/test.py > $TMPDIR/t.txt 2>&1; tail -5 $TMPDIR/t.txt
awk '/^######## /{p=($0 ~ /\[(4|11|24|28|31|46|48)\]/)} p' $TMPDIR/t.txt | grep -v '^sub-' | cut -c1-330
```

```
real	8m13.091s
user	8m9.847s
sys	0m0.509s
      object   later than: {'ac': False, 'ad': False, 'bc': False, 'bd': False}
      category later than: {'ac': True, 'ad': True, 'bc': False, 'bd': False}
   illusion from partial only images: (a) onset 177 ms, (b) peak 439 ms
      object   later than: {'ac': False, 'ad': False, 'bc': False, 'bd': False}
      category later than: {'ac': True, 'ad': True, 'bc': False, 'bd': False}
######## [4] ['sanity']
         events  targets  stimuli repeats  sequences per sequence sequences per block  aligned  partial  biological  objects  median onset step ms  subjectnr matches
subject                                                                                                                                                              

Targets per sequence: 4 to 8 (Methods: 2 to 8)
Distinct stimulus orders (first 300 events): 27 of 27 ; distinct recording start times: 27 ; distinct file ids: 27

Events whose file name has no object name: 0 of 3048652
Object names per code: [30] ; codes per object name: [30]
category 0, 'artif': 011 glasses, 012 hat, 013 socks, 021 closet, 022 sofa, 023 table, 031 drum, 032 guitar, 033 piano, 041 scissors, 042 hammer, 043 wrench, 051 car, 052 plane, 053 tractor
category 0, 'bio': 011 crab, 012 kangaroo, 013 penguin, 021 rose, 022 crab, 023 kangaroo, 031 rose, 032 sunflower, 033 ant, 041 kangaroo, 042 cow, 043 crab, 051 rose, 052 beetle, 053 beetle
category 1, 'artif': 111 drum, 112 socks, 113 table, 121 wrench, 122 hammer, 123 guitar, 131 sofa, 132 scissors, 133 plane, 141 drum, 142 socks, 143 tractor, 151 hat, 152 plane, 153 glasses
[... 245 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/edit2.py <<'E'
import nbformat
p='entries/ramirez-haro-2026/reproduce_ramirez_haro_2026.ipynb'
nb=nbformat.read(p,4)
def r(a,b):
    hit=[c for c in nb.cells if a in c.source]
    assert len(hit)==1 and hit[0].source.count(a)==1,(len(hit),a); hit[0].source=hit[0].source.replace(a,b)
r('for ev in events.values()])\nshown = shown[[','for ev in events.values()], ignore_index=True)\nshown = shown[[')
r('clf = make|scores = cross','^ +clf = make|scores = cross')
r('''show({f"partial, {name}"[:16]: found for name, found in partial_runs.items()})''','''show({{"main": "partial", "without sub-12": "partial, no 12", "unsmoothed": "partial, unsm."}[name]: found for name, found in partial_runs.items()})''')
# text
r('''same. Sequences hold 4 to 8 targets''','''same. Each three-digit code stands for one object name, and the first digit separates the artificial objects from the
biological ones, so the labels are those of the paper (30 objects, half biological). Sequences hold 4 to 8 targets''')
r('''The faster preprocessing and decoding used here give the values of MNE and scikit-learn, which the paper used, and the''','''The faster preprocessing and decoding used here give the values of MNE and scikit-learn, which the paper used, in three
participants, among them sub-12 (cut short) and sub-26 (eight extra channels), and the''')
r('''none, so none is applied. The ages''','''none, so none is applied and the noisy channels stay in. The ages''')
def result(tag,text):
    i=[k for k,c in enumerate(nb.cells) if tag in c.metadata.get('tags',[])][0]
    j=next(k for k in range(i+1,len(nb.cells)) if nb.cells[k].source.startswith('**Result'))
    s=nb.cells[j].source; k=s.find('\n\n## '); nb.cells[j].source=text.strip()+(s[k:] if k>=0 else '')
result('claim:fig3-alignment-decodable','''
**Result: reproduced.** The first run above chance after 50 ms starts at 149 ms with a Bayes factor above 2 and at 150 ms above 6,
against the paper's 150 ms. Later runs reach 443 ms (T1), with gaps. Accuracy is low (at most 0.506), as is the evidence in single
samples (largest Bayes factor 86.5). Without sub-12 the onset is 147 ms (T1) or 150 ms (T2). The outcome depends on two choices taken from
the authors' code, which the paper's text does not state. The code pools partial and full images (functions.py, lines 233 and 245); partial images alone
give 177 ms (T1) and 179 ms (T2), out of tolerance, which would make the claim partially reproduced, and 140 ms on the curve. The code
smooths over 10 samples; the unsmoothed accuracies have no run of 9 samples on the Bayes factors, though their curve starts at 142 ms.
''')
result('claim:fig4a-category-above-chance','''
**Result: partially reproduced.** Category is above chance in both conditions, but the onsets do not match 100 ± 10 ms under any
reading. With a Bayes factor above 2 the first runs start at 558 ms (aligned) and 190 ms (misaligned); above 6 there is a run only for
misaligned inducers (221 ms). The curve reading is close and just out of tolerance, 113 ms (aligned) and 115 ms (misaligned), with either
form of the standard deviation. The aligned T1 onset is unstable: without sub-12 it moves from 558 to 151 ms. With the
code's 12 folds it is 151 ms too, near the 149 ms that the paper's notebook prints, and the misaligned one 223 ms (219 there).
''')
result('claim:fig4a-object-above-chance','''
**Result: partially reproduced.** Object identity is above chance in both conditions, with strong evidence, but earlier than the paper's
rounded 100 ms: 77 ms (aligned) and 86 ms (misaligned) with a Bayes factor above 2, 78 and 89 ms above 6, and 72 and 77 ms on the curve
(with either form of the standard deviation), where the tolerance is 90 to 110 ms. A run at 49 to 59 ms (misaligned) starts about 1 ms before the claims
file's 50 ms limit and is left out; counting it would move that onset further from 100 ms. Isolated short runs carry little weight: before
the stimulus, where nothing can be decoded, the misaligned condition has a run of 9 samples above 2 (-35 to -27 ms), and the Bayes factor
reaches 11.6. With the code's 12 folds the onsets (T1) are 84 and 85 ms, and the paper's notebook prints 83 and 85 ms, so the
result agrees with the paper's own computation and differs from the approximate number in its text.
''')
result('claim:fig4c-category-no-alignment-effect','''
**Result: reproduced.** With the 24 folds the Methods state, no run reaches a Bayes factor of 3 for 9 samples. The Bayes factor is below 1 at 95% of
samples and below 1/3 at 89%; its largest value is 3.44, at 516 ms, with aligned higher by 0.0095. Before stimulus onset it reaches 2.3.
Apart from 349 to 353 and 774 ms, the samples above 1 lie between 480 and 564 ms, which fits the paper's 500 to 600 ms. The paper's other
time, about 200 ms, is not seen: the largest Bayes factor from 180 to 220 ms is 0.11. The outcome depends on the folds. The authors' code
uses 12 folds for category (functions.py, line 367), and with those the claim would not be reproduced: there are two runs of 10 samples, at 527 to
536 and 556 to 565 ms, with aligned higher (largest Bayes factor 19). Those runs vanish without smoothing. The paper's notebook, with
12 folds and its 29 participants, prints no such run.
''')
result('claim:fig4c-object-no-sustained-effect','''
**Result: not reproduced.** The disagreement is about the word "sustained", not about the data. One run passes the claims file's rule: 99 to 111 ms, 13
samples with a Bayes factor of at least 3 (largest 902 at 105 ms), with misaligned higher by 0.0050. This is the brief effect the paper itself reports
"around 100 to 110 ms" and calls "not sustained enough". The outcome turns on 13 samples against
a limit of 9. The paper leaves "sustained" undefined: it gives no threshold and no duration. The rule of 9 samples comes from its notebook, whose own search
printed no such run for object decoding. A reader was asked whether the limit should be longer and answered that the claim stands, because a longer limit is in neither
the paper nor the code, and choosing one now would fit the criterion to the result. Longer limits are therefore shown only as variants: the
run still counts with any limit up to 13 samples, and no run does with 14 or more. With the code's 12 folds the run has 9 samples, so a limit of 10
already excludes it. Smoothing over 10 samples lengthens runs: without it the longest has 5 samples. High single values also occur by chance: before
stimulus onset, where no difference is possible, the Bayes factor reaches 11.9, in runs of at most 4 samples. The outcome rests on the rule of 9 samples.
''')
result('claim:fig4c-object-brief-misaligned-advantage','''
**Result: reproduced.** Both windows hold under every reading. The largest Bayes factor is 902 at 105 ms and 492 at 222 ms, with misaligned higher by 0.0050
and 0.0036. Both are far above the largest value before stimulus onset, where there is no true difference (11.9, printed in the section above), so a Bayes
factor near 10 alone would not be convincing here. The same holds without sub-12 and with the code's 12 folds.
''')
result('claim:objects-decoded-before-illusion','''
**Result: reproduced.** With a Bayes factor above 2 the object onsets come 72 ms (aligned) and 63 ms (misaligned) before the illusion's, and above 6, 72 and 61
ms, all within 25 to 75 ms. The curve reading reverses the order in the main set, because the alignment curve has a run of 12 samples starting at 64 ms. That run depends on
the standard deviation used: with n - 1 the alignment curve starts at 139 ms, the object onsets do not move, and the differences are 67 and 62 ms. The size of the lead
depends on pooling partial and full images for the illusion. With partial images alone the object still comes first, but by 100 and 91 ms (T1) or 101 and
90 ms (T2), out of tolerance, and by 68 and 63 ms on the curve, within it, so the claim would then rest on the curve reading. The outcome as tested
rests on taking the onsets from the Bayes factors. The category onsets do not come first (T1 558 and 190 ms), so the Discussion's remark that category also arose earlier than the
illusion does not hold on the Bayes factors, though it does on the curves with n - 1 (113 and 115 ms against 139 ms).
''')
result('claim:object-category-peak-after-illusion','''
**Result: partially reproduced.** Taking the illusion's recognition as its onset (149 ms), category peaks later in both conditions (562 and 234 ms) and in their
mean (234 ms). Object decoding does not: it peaks at 299 ms with aligned inducers but at 107 ms with misaligned ones, and the mean of the two at 94
ms. Against the peak of alignment decoding (437 ms) neither is later. Decoding the illusion from partial images alone (onset 177 ms, peak 439 ms) gives the same
answers. The curves are flat, so their peak times are not well determined; without sub-12 the alignment peak moves to 206 ms, or stays at 439 ms with partial images alone.
''')
r('''Bayes factors are computed in Python, not with the R package.''','''Bayes factors are computed in Python, not with the R package.

**Where a variant would change an outcome.** Decoding alignment from partial images only would make fig3-alignment-decodable partially reproduced (onset 177 ms),
and without smoothing it has no run on the Bayes factors. The code's 12 folds would make fig4c-category-no-alignment-effect not reproduced. A minimum
duration of 14 samples or more, or no smoothing, would make fig4c-object-no-sustained-effect reproduced.''')
nbformat.write(nb,p)
E
python $TMPDIR/edit2.py
python - <<'E'
import os
T=os.environ['TMPDIR']; s=open(T+'/test.py').read()
s=s.replace("g={}\n","g={}; import time; want=set(map(int,sys.argv[1].split(',')))\n").replace("    print(f\"\\n########","    if i not in want: continue\n    t0=time.time()\n    print(f\"\\n########")
s+="    print('cell time',round(time.time()-t0,1))\n"
open(T+'/test2.py','w').write(s)
E
P=executed/ramirez-haro-2026/.venv/bin/python
($P $TMPDIR/test2.py 1,4 > $TMPDIR/t1.txt 2>&1 & $P $TMPDIR/test2.py 1,22,24 > $TMPDIR/t2.txt 2>&1 & $P $TMPDIR/test2.py 1,11,22,40,42 > $TMPDIR/t3.txt 2>&1 & wait)
date -u; tail -8 $TMPDIR/t1.txt; grep -n "partial, \|partial  \|cell time" $TMPDIR/t2.txt; grep -n "cell time\|Error\|clf" $TMPDIR/t3.txt
python tools/entry.py check entries/ramirez-haro-2026
```

```
Wed Dec 30 01:39:23 UTC 2026
Targets per sequence: 4 to 8 (Methods: 2 to 8)
Distinct stimulus orders (first 300 events): 27 of 27 ; distinct recording start times: 27 ; distinct file ids: 27

Events whose file name has no object name: 0 of 116640
Object names per code: [1] ; codes per object name: [1]
category 0, 'artif': 011 glasses, 012 hat, 013 socks, 021 closet, 022 sofa, 023 table, 031 drum, 032 guitar, 033 piano, 041 scissors, 042 hammer, 043 wrench, 051 car, 052 plane, 053 tractor
category 1, 'bio': 111 crab, 112 fish, 113 prawn, 121 flamingo, 122 peacock, 123 penguin, 131 sunflower, 132 tulip, 133 rose, 141 ant, 142 beetle, 143 butterfly, 151 cow, 152 elephant, 153 kangaroo
cell time 4.8
6:cell time 0.9
10:cell time 0.0
25:  partial          T1     onset  176.9 ms; runs: 177-220, 417-428, 432-442
26:  partial          T2     onset  178.9 ms; runs: 179-216
27:  partial          curve  onset  139.9 ms; runs: 140-232, 254-264, 275-328, 335-512, 521-534, 569-591
28:  partial, no 12   T1     onset  177.9 ms; runs: 178-217
29:  partial, no 12   T2     onset  180.9 ms; runs: 181-195
30:  partial, no 12   curve  onset  139.9 ms; runs: 140-233, 277-288, 295-307, 311-327, 336-348, 353-464, 471-510, 521-533, 570-586
31:  partial, unsm.   T1     onset    nan ms; runs: none
32:  partial, unsm.   T2     onset    nan ms; runs: none
33:  partial, unsm.   curve  onset  173.9 ms; runs: 174-207, 209-227, 277-287, 312-323, 335-346, 362-378, 380-393, 398-447, 450-463, 487-512, 520-530, 573-582, 714-722
[... 8 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/edit3.py <<'E'
import nbformat
p='entries/ramirez-haro-2026/kanizsa_eeg.py'; s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
r('''        like = np.nan_to_num(stats.nct.pdf(t[:, None], n - 1, d[None] * np.sqrt(n)))
''','''        with ThreadPoolExecutor(WORKERS) as pool:  # in parts, for speed; each t is computed on its own
            like = np.concatenate(list(pool.map(lambda part: np.nan_to_num(stats.nct.pdf(part[:, None], n - 1, d[None] * np.sqrt(n))),
                                                np.array_split(t, WORKERS))))
''')
r('''def above_chance(acc, chance, ms, ddof=0):''','''def curve_runs(acc, chance, ms, ddof=0):
    """Runs of at least 9 samples from 0 to 800 ms where the group mean minus its standard error is above chance."""
    return runs(acc.mean(0) - se(acc, ddof) > chance, ms)


def above_chance(acc, chance, ms):''')
r('"curve": runs(acc.mean(0) - se(acc, ddof) > chance, ms)}','"curve": curve_runs(acc, chance, ms)}')
open(p,'w').write(s)
q='entries/ramirez-haro-2026/reproduce_ramirez_haro_2026.ipynb'; nb=nbformat.read(q,4); n=0
for c in nb.cells:
    for a,b in (('''ke.above_chance(a, 0.5, ms, 1)['curve']''','ke.curve_runs(a, 0.5, ms, 1)'),
        ('''ke.above_chance(acc['aligned', 'partial only', 'sequences'], 0.5, ms, 1)['curve']''',"ke.curve_runs(acc['aligned', 'partial only', 'sequences'], 0.5, ms, 1)"),
        ('ke.above_chance(a, LEVEL["category"], ms, 1)["curve"]','ke.curve_runs(a, LEVEL["category"], ms, 1)'),
        ('ke.above_chance(a, LEVEL["object"], ms, 1)["curve"]','ke.curve_runs(a, LEVEL["object"], ms, 1)'),
        ('ke.above_chance(a, LEVEL[key[0]], ms, 1)["curve"]','ke.curve_runs(a, LEVEL[key[0]], ms, 1)'),
        ('The paper\'s notebook, with\n12 folds and its 29 participants, prints no such run.','The paper\'s own\nnotebook prints no such run.')):
        n+=c.source.count(a); c.source=c.source.replace(a,b)
assert n==6,n
nbformat.write(nb,q)
E
python $TMPDIR/edit3.py; grep -c "ms, 1)\[" entries/ramirez-haro-2026/*.ipynb
cat > $TMPDIR/bf.py <<'E'
import sys,time,numpy as np; sys.path.insert(0,'entries/ramirez-haro-2026')
import kanizsa_eeg as ke
t=np.random.default_rng(0).normal(0,2.5,900)
for iv in ([(.5,np.inf)],[(-np.inf,-.5),(.5,np.inf)]):
    ke.WORKERS=4; a=time.time(); x=ke._bf(t,27,iv); b=time.time(); ke.WORKERS=1; y=ke._bf(t,27,iv); print(np.array_equal(x,y),b-a,time.time()-b)
print(ke._bf(2.0,27,[(.5,np.inf)]))
E
executed/ramirez-haro-2026/.venv/bin/python $TMPDIR/bf.py
```

```
0
True 1.8437159061431885 4.396076440811157
True 3.543947458267212 8.598816871643066
[0.80487301]
```

**Agent**

Identical values and about 2.4 times faster. A quick smoke test of the changed cells on the cache comes first, and the full clean run starts only if they pass.

**Agent calls Bash**

```bash
P=executed/ramirez-haro-2026/.venv/bin/python; date -u
time $P $TMPDIR/test2.py 1,22,24,28,31,46,48 > $TMPDIR/t4.txt 2>&1 && grep "n - 1\|cell time" $TMPDIR/t4.txt && time python tools/entry.py all entries/ramirez-haro-2026 2>&1 | tail -15; date -u
```

**Agent calls Bash**

```bash
sed -n '/^inputs/,/^[a-z]*:$/p' attempts/bezaire-2016-01.yaml | head; grep -l "analysis code" attempts/*.yaml | head -3; grep -n -A4 "^inputs" attempts/*.yaml | grep -i "code" | head -8
```

```
Wed Dec 30 01:40:21 UTC 2026

real	1m7.604s
user	3m15.468s
sys	0m0.617s
cell time 1.3
cell time 0.0
Curve onset with the sample standard deviation (n - 1): all images 138.9 ms; partial images only 139.9 ms
cell time 39.6
  curve onset with the sample standard deviation (n - 1): 112.9
  curve onset with the sample standard deviation (n - 1): 114.9
cell time 8.7
  curve onset with the sample standard deviation (n - 1): 71.9
  curve onset with the sample standard deviation (n - 1): 76.9
cell time 8.8
                      main curve, n - 1     138.9             71.9            67.0                76.9               62.0              112.9                 114.9          True             True
illusion from partial only curve, n - 1     139.9             71.9            68.0                76.9               63.0              112.9                 114.9          True             True
cell time 0.0
cell time 7.9
Installed kernelspec registry-ramirez-haro-2026 in executed/ramirez-haro-2026/.venv/share/jupyter/kernels/registry-ramirez-haro-2026
[... 7 more lines not kept]
```

```
inputs:
- what: The 4 s control run of Figures 3 to 5, ca1_centerlfp_long_exc_065_01.tgz (file version 1,
    SHA-256 a6ca075d9269d0b4a056b0db9908936e440b3e5e0c85741d9a1da5382f50d736), from the paper's own
    OSF project of simulation results, which the Methods (Accessibility) cite. It is one of the
    paper's datasets, not outside data; sim-1 does not hold this run.
  source: doi:10.17605/OSF.IO/V4CEH
- what: Neurogliaform output synaptic weights of connection sets 430 and 431, from the model's
    parameter files datasets/conndata_430.dat and conndata_431.dat, used for gabaa-weight-300x.
  source: https://github.com/mbezaire/ca1 at commit f6fdf4fceca5f2ddc92121e83b340c7cb0f4d58a
outcomes:
attempts/anderson-2025-01.yaml
attempts/asari-2009-01.yaml
attempts/baker-2024-01.yaml
attempts/abramson-2023-01.yaml-27-  source: https://github.com/derdikman/Abramson_code at commit 943dead3e093eea9c105ae83cebdd94b9011268c
attempts/amjad-2025-02.yaml-26-    only. session126_events.mat was inspected for a code map of Monkey P's events and has none.
attempts/anderson-2025-01.yaml-23-- what: The paper's analysis code, read for method details and not run.
attempts/andrews-2024-01.yaml-284-  source: https://github.com/braingeneers/AndrewsGengVoitiukEtAl_SourceCode at commit 6865bf68cc3c8ea36a9b4f853b9248288fa1e52b
attempts/ashworth-2025-01.yaml-25-    Reference values only, never data. The stored period scan of the paper's code (notebooks/gpytorch_models/PERIOD_SCOPE_RESULTS_200.npz),
attempts/ashworth-2025-01.yaml-26-    compared with the scan run here for fig4-nlml-minima, and the code's stored Gaussian-process fits
attempts/athalye-2023-01.yaml-25-    with the code's trial list (resim_ppf/file_key.trialList) to recover the code's obstacle trial types from the
[... 1 more lines not kept]
```

**Agent**

The clean run passed (24 minutes). Now I'm checking every conclusion against the executed outputs, including the cells the cached tests skipped.

**Agent calls Bash**

```bash
N=executed/ramirez-haro-2026/reproduce_ramirez_haro_2026.ipynb
python $TMPDIR/dump.py $N 1 60 > $TMPDIR/new.txt; python $TMPDIR/dump.py $TMPDIR/orig.ipynb 0 1 >/dev/null
# numeric output lines of the old run missing from the new one
python - <<'E'
import os,re
T=os.environ['TMPDIR']
old=(open(T+'/a.txt').read()+open(T+'/b.txt').read()+open(T+'/c.txt').read()).split('\n'); new=set(open(T+'/new.txt').read().split('\n'))
for l in old:
    if l not in new and l.strip() and re.search(r'\d',l) and not re.match(r'^(sub-\d\d \d+ s|#####)',l): print(l[:170])
E
echo =======; grep -n "ERROR\|Traceback\|Warning" $TMPDIR/new.txt; grep -n -A32 "against MNE" $TMPDIR/new.txt | head -30; grep -n "Object names per code" -A3 $TMPDIR/new.txt | cut -c1-200
grep -n -A22 "claim:objects-decoded" $TMPDIR/new.txt | tail -5 | head -2
python tools/entry.py hash entries/ramirez-haro-2026; sed -n '/def .*hash/,/return/p' tools/entry.py | head -50
```

```
# Reproducing Ramírez-Haro et al. (2026) from OpenNeuro ds009134
**Paper.** Ramírez-Haro A, Moerel D, Quek GL, Varlet M, Grootswagers T (2026). The neural processes of
illusory occlusion in object recognition. *Journal of Vision* 26(8):4.
[doi:10.1167/jov.26.8.4](https://doi.org/10.1167/jov.26.8.4). The claims file was written from the published
article as served by PubMed Central (PMC13505799), and from the authors' code
(`github.com/Almudena607/illusory-occlusion`, commit 6749109).
**Dataset.** [OpenNeuro ds009134](https://openneuro.org/datasets/ds009134/versions/1.0.0), snapshot 1.0.0,
doi:10.18112/openneuro.ds009134.v1.0.0. The paper cites no version. This is the only published snapshot, so
**What the dataset holds.** Raw BioSemi EEG of the paper's EEG experiment: 28 recordings, 27 of them with an events
table, where the paper analyses 29 participants. One recording (sub-12) is cut short. The two online behavioral
experiments (Figure 2) are not in it.
| fig3-alignment-decodable | tested |
| fig4a-category-above-chance | tested |
| fig4a-object-above-chance | tested |
| fig4a-category-time-course | tested |
| fig4a-object-time-course | tested |
| fig4c-category-no-alignment-effect | tested |
| fig4c-object-no-sustained-effect | tested |
| fig4c-object-brief-misaligned-advantage | tested |
`claims/ramirez-haro-2026.yaml`. The helper `kanizsa_eeg.py` implements them and says where each parameter comes from.
[... 129 more lines not kept]
```

**Agent**

Every number is unchanged and the conclusions match. The entry's stamp also covers the README, so I'm finalising README and record text now, and a single last clean run will then cover everything.

**Agent calls Bash**

```bash
cat > $TMPDIR/rec.py <<'E'
import re
p='entries/ramirez-haro-2026/README.md'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r('''| Inducer alignment can be decoded from 150 ms | Reproduced (149 ms) |''','''| Inducer alignment can be decoded from 150 ms | Reproduced (149 ms), pooling partial and full images as the authors' code does |''')
r('''| No effect of alignment on category decoding | Reproduced, on an assumed threshold |''','''| No effect of alignment on category decoding | Reproduced, on an assumed threshold and the Methods' 24 folds |''')
r('''the claim would be reproduced; the notebook shows this as a variant.
''','''the claim would be reproduced; the notebook shows this as a variant.

Other choices matter too. Decoding alignment from partial images alone gives 177 ms, not 149 ms, so the first of these claims would be partially
reproduced, and the lead of objects over the illusion would be 90 to 101 ms on the Bayes factors. With the 12 folds of the authors' code
in place of the Methods' 24, category decoding shows two short runs of a difference, and the claim of no effect would not be reproduced.
''')
r('''the preprocessing and decoding give the
values of MNE and scikit-learn;''','''each stimulus code stands for one named object; the preprocessing and decoding give the
values of MNE and scikit-learn in three participants;''')
r('It takes about 26 minutes','It takes about 24 minutes')
open(p,'w').write(s)
p='entries/ramirez-haro-2026/entry.yaml'; s=open(p).read(); r('runtime_minutes: 26','runtime_minutes: 24'); open(p,'w').write(s)

p='attempts/ramirez-haro-2026-01.yaml'; s=open(p).read()
r('''outcomes:
- claim: fig2a-exp1-accuracy''','''inputs:
- what: The authors' analysis code (eeg/data/functions.py, statistics.R and steps.ipynb), read for method details and for the values its
    notebook prints. The notebook prints the lines it refers to. No data come from it and it is not run.
  source: https://github.com/Almudena607/illusory-occlusion at commit 6749109915937bd66b5042d21cb221cf0eed0e22
outcomes:
- claim: fig2a-exp1-accuracy''')
r('''earlier run at 1 to 10 ms. Unsmoothed accuracies have no run of 9 samples, and partial images alone give 176.9 ms.
  deviations: &common
''','''earlier run at 1 to 10 ms. Two choices from the authors' code matter. Partial images alone give 176.9 ms (T1) and 178.9 ms (T2), which would
    make the claim partially reproduced, and 139.9 ms on the curve. Unsmoothed accuracies have no run of 9 samples under T1 or T2.
  deviations:
  - The paper does not say whether partial and full images are decoded together, or that accuracies are smoothed. Both follow the authors' code
    (eeg/data/functions.py, lines 233 and 245, and eeg/data/steps.ipynb, cell 15), as the claims file says. Partial images alone and
    unsmoothed accuracies are variants.
  - &n27 27 participants, where the paper has 29 (sub-06 and sub-23 are not in the dataset).
  - &s12 sub-12's recording is cut short, so its 19 complete sequences of 24 are used, with 19 folds. Results without sub-12 are
    shown.
  - &fast The filter, resampling and classifier are computed by faster routines that match MNE and scikit-learn in the three participants compared, and
    the Bayes factors in Python, not with the R package BayesFactor.
''')
a=s.index('  - 27 participants, where the paper has 29 (sub-06 and sub-23 are not in the dataset).\n'); b=s.index('- claim: fig4a-category-above-chance')
s=s[:a]+s[b:]
i=s.index('- claim: fig4a-category-above-chance'); head,t=s[:i],s[i:]
t=t.replace('  deviations: *common\n','  deviations: &common\n  - *n27\n  - *s12\n  - *fast\n',1); s=head+t
r('''    188.9 ms. The largest accuracies''','''    188.9 ms, so the aligned onset is unstable. The curve onsets are the same with the sample standard deviation. The largest accuracies''')
r('''differs from its rounded "approximately 100 ms". A T1 run at 49 to 59 ms (misaligned) is left out by the 50 ms limit. Before''','''differs from its rounded "approximately 100 ms". The curve onsets are the same with the sample standard deviation. A T1 run at 49 to
    59 ms (misaligned) starts about 1 ms before the 50 ms limit and is left out. Before''')
r('''and 0.0036''','''and 0.0036''') if False else None
r('''the paper's 500 to 600 ms; near 200 ms the largest is 0.11. The code's 12 folds would change the outcome, with runs''','''the paper's 500 to 600 ms; the paper's other time, near 200 ms, is not seen (largest 0.11 from 180 to 220 ms). The code's 12 folds would
    make the claim not reproduced, with runs''')
r('''samples) and with 12 folds (9 samples), and not without smoothing. A reader''','''samples) and with 12 folds (9 samples), and not without smoothing (longest 5 samples). Before stimulus onset the Bayes factor
    reaches 11.9, in runs of at most 4 samples. A reader''')
r('''    Under the curve reading it is -8 and -13 ms, because the alignment curve has a run of 12 samples from 63.9 ms; with the sample standard
    deviation (n - 1) that curve starts at 138.9 ms. The category''','''    Under the curve reading it is -8 and -13 ms, because the alignment curve has a run of 12 samples from 63.9 ms; with the sample standard
    deviation (n - 1) that curve starts at 138.9 ms and the differences are 67 and 62 ms. With the illusion decoded from partial images alone the
    object still comes first, by 100 and 91 ms (T1) or 101 and 90 ms (T2), out of tolerance, and by 68 and 63 ms on the curve, within it, so
    the claim would hold on the curve reading only. The category''')
r('''  - The paper compares the onsets by eye''','''  - The illusion's onset comes from partial and full images together, as in fig3-alignment-decodable. Partial images alone are a variant.
  - The paper compares the onsets by eye''')
r('''category is then later under every combination.''','''category is then later under every combination. Decoding the illusion from partial images alone (onset 176.9 ms, peak 439 ms) gives the same answers
    in the main set.''')

q=lambda t:"'"+t.replace("'","''")+"'"
B="Outcome unchanged."
res=[
("fig2a-exp1-accuracy","blocked","I listed the archive: 64 files, all EEG, events or metadata, with no behavioral file. 1.0.0 is the only snapshot. The README mentions the two behavioral experiments but gives only the OSF link for code and stimuli. No part is testable.","No change needed."),
("fig2a-exp1-rt","blocked","Same (as fig2a-exp1-accuracy).","No change needed."),
("fig2b-exp2-accuracy","blocked","Same (as fig2a-exp1-accuracy).","No change needed."),
("fig2b-exp2-rt","blocked","Same (as fig2a-exp1-accuracy).","No change needed."),
("fig3-alignment-decodable","reproduced","Onset is 148.9 ms (T1) and 149.9 ms (T2), against 150 ± 15 (cell 22). It stays at 144.9-149.9 ms when any one participant is left out. The effect is small (peak accuracy 0.506), and unsmoothed accuracies give no run. (Problem 3) The claims file pools partial and full images and says the paper does not state this. With partial images only, onset is 176.9 ms (T1) and 178.9 ms (T2), which would make fig3 partially reproduced.",
 B+" The conclusion and notes now say that the outcome depends on pooling and on smoothing, that both follow the authors' code, and that partial images alone would make it partially reproduced. The partial-only variant is also shown without sub-12, unsmoothed, and with the sample standard deviation. The code's lines are printed in the notebook."),
("fig4a-category-above-chance","partially_reproduced","Both conditions have T1 runs, but onsets are 557.9 ms (aligned) and 189.9 ms (misaligned). The curve reading gives 112.9 and 114.9 ms, just outside 90-110 (cell 25). (Problem 4) The sample-SD check was not run for category or object. (Problem 6) Without sub-12 the aligned category T1 onset moves from 558 to 151 ms. That onset is therefore unstable.",
 B+" Added the curve onsets with the sample standard deviation, which are the same (112.9 and 114.9 ms). The conclusion now calls the aligned onset unstable."),
("fig4a-object-above-chance","partially_reproduced","Both conditions are clearly above chance, but earlier than stated. Onsets for aligned/misaligned are 76.9/85.9 ms (T1), 77.9/88.9 ms (T2) and 71.9/76.9 ms (curve), against 90-110 (cell 27). (Problem 5) The misaligned T1 run at 49-59 ms starts just before the 50 ms limit, which is the claims file's assumption. The claim is partial either way. There is also a pre-stimulus run at -35 to -27 ms (BF up to 11.6). Short runs with BF around 10 therefore occur where no effect is possible, and the conclusions should say so.",
 B+" The conclusion gives the early run's distance from the limit and the time and size of the pre-stimulus run. Added the curve onsets with the sample standard deviation, which are the same (71.9 and 76.9 ms)."),
("fig4a-category-time-course","reproduced","Reading (b) gives aligned shares of 0.60 and 0.71, and misaligned shares of 0.66 and 0.06. Reading (a) also holds; (c) does not (cell 31).","No change needed."),
("fig4a-object-time-course","reproduced","Under (a) with T2, the last runs end at 360 and 274 ms. Under (b), shares are 0.86 then 0.21 (aligned) and 0.99 then 0.42 (misaligned). T1 fails for misaligned, at 468 ms (cell 32).","No change needed."),
("fig4c-category-no-alignment-effect","reproduced","Main has no run with BF ≥ 3 for 9 samples. The largest BF is 3.44 at 516 ms, and 95% of samples are below 1 (cell 33). (Problem 2) The code's 12 folds give BF ≥ 3 runs at 527-536 and 556-565 ms, with a maximum of 19.3. Under that variant the claim would not be reproduced. The Methods state 24 folds, so the main outcome stands, but this must be reported. The paper's other named time, about 200 ms, is not seen: the largest BF from 180 to 220 ms is 0.11.",
 B+" The conclusion, summary, README and notes now say that with 12 folds the claim would not be reproduced, and that nothing is seen near 200 ms. The code line that sets the 12 folds is printed in the notebook."),
("fig4c-object-no-sustained-effect","not_reproduced","There is a 13-sample run with BF ≥ 3 at 99-111 ms, with a maximum of 902 (cell 34). This turns on the claims file's 9-sample limit. (Problem 1) The paper gives no minimum duration. It reports this same 100-110 ms effect and calls it \"not sustained enough\". The run disappears at a limit of 14 samples. Unsmoothed, the longest run is 5 samples, and with 12 folds it is exactly 9. The 10-sample smoothing itself lengthens runs. The conclusion should say that the disagreement is about the word \"sustained\", not about the data.",
 B+" The conclusion now opens by saying that the disagreement is about the word \"sustained\", not about the data. It adds that smoothing lengthens runs (5 samples without it) and that the Bayes factor reaches 11.9 before stimulus onset. The limit had been put to a reader before this round, who kept it."),
("fig4c-object-brief-misaligned-advantage","reproduced","BF is 902 at 105 ms and 491 at 222 ms, with misaligned higher at both. Both windows hold under every combination of readings (cell 35). (Problem 5) For the object difference, the pre-stimulus BF reaches 11.9 (cell 34).",
 B+" The conclusion sets both values beside the pre-stimulus maximum and says that a Bayes factor near 10 alone would not be convincing."),
("objects-decoded-before-illusion","reproduced","Alignment onset minus object onset (aligned/misaligned) is 72/63 ms (T1) and 72/61 ms (T2), all within 25-75 (cell 36). The curve reading reverses the order in the main set. (Problem 4) With the sample SD it is 138.9 ms, which would remove the reversed order. (Problem 3) Cell 36 does not carry the partial-only variant. From the printed onsets, the differences would be 90-101 ms under T1 and T2 (out of tolerance) and 68/63 ms under the curve reading (within).",
 B+" Added the partial-only illusion, with and without sub-12, and the sample standard deviation to the table. The partial-only differences are those the verifier worked out, so the claim would then hold on the curve reading only. With the sample standard deviation the differences are 67 and 62 ms and the order is not reversed. The conclusion and notes say both."),
("object-category-peak-after-illusion","partially_reproduced","Category peaks at 562 and 234 ms, after the 149 ms alignment onset. Object peaks at 107 ms for misaligned and 94 ms for the mean of the conditions, so it fails under all four combinations (cell 37). Adding the partial-only variant to cells 36 and 37, including its peak time, would show whether the peak claim depends on pooling.",
 B+" Added the partial-only illusion (onset 177 ms, peak 439 ms). The answers are the same in the main set and with 12 folds, so the claim does not depend on pooling."),
]
v='''verifications:
- date: '2026-12-30'
  kind: agent
  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
  reviewed: '''+q('''Round 1. The executed notebook with the conclusion cells and the summary removed, the helper module and the claims file, with the paper's text. The verifier listed the archive's files and tested the helper functions on synthetic data. Its report is transcripts/ramirez-haro-2026/verifier-1-report.md. It agreed with every outcome and found no misreading of the paper in the claims file, so no question was added. Points that belong to no single claim were answered as follows. The check of object names (Problem 7), whose pattern was wrong, is corrected and shows one name for each of the 30 codes in all participants, artificial or biological by the first digit. The comparison with MNE and scikit-learn now covers sub-01, sub-12 and sub-26, three channels, eight samples and five analyses, and agrees. The lines of the authors' code that the notebook relies on, and the runs their notebook prints, are now read from the repository and shown. Noisy channels (Problem 8) are kept, since the paper describes no rejection. The smaller sample (Problem 6) cannot be changed. The published figures were not available to the author either, so the curves are not compared with them.''')+'''
  results:
'''
for c,o,why,resp in res:
    v+=f"  - claim: {c}\n    agrees: true\n    outcome: {o}\n    reason: {q(why)}\n    response: {q(resp)}\n"
i=s.index('\nfindings:\n')+1
s=s[:i]+v+s[i:]
open(p,'w').write(s)
import yaml
d=yaml.safe_load(s)
assert [x['claim'] for x in d['outcomes']]==[x['claim'] for x in d['verifications'][0]['results']]
assert all(a['outcome']==b['outcome'] for a,b in zip(d['outcomes'],d['verifications'][0]['results']))
for o in d['outcomes'][4:7]+d['outcomes'][-1:]: print(o['claim'],o['deviations'])
E
python $TMPDIR/rec.py && python tools/entry.py check entries/ramirez-haro-2026; git diff --stat; grep -n "—\|–\|\brather\b" attempts/ramirez-haro-2026-01.yaml entries/ramirez-haro-2026/{README.md,kanizsa_eeg.py,*.ipynb} | head
```

```
fig3-alignment-decodable ["The paper does not say whether partial and full images are decoded together, or that accuracies are smoothed. Both follow the authors' code (eeg/data/functions.py, lines 233 and 245, and eeg/data/steps.ipynb, cell 15), as the claims file says. Partial images alone and unsmoothed accuracies are variants.", '27 participants, where the paper has 29 (sub-06 and sub-23 are not in the dataset).', "sub-12's recording is cut short, so its 19 complete sequences of 24 are used, with 19 folds. Results without sub-12 are shown.", 'The filter, resampling and classifier are computed by faster routines that match MNE and scikit-learn in the three participants compared, and the Bayes factors in Python, not with the R package BayesFactor.']
fig4a-category-above-chance ['27 participants, where the paper has 29 (sub-06 and sub-23 are not in the dataset).', "sub-12's recording is cut short, so its 19 complete sequences of 24 are used, with 19 folds. Results without sub-12 are shown.", 'The filter, resampling and classifier are computed by faster routines that match MNE and scikit-learn in the three participants compared, and the Bayes factors in Python, not with the R package BayesFactor.']
fig4a-object-above-chance ['27 participants, where the paper has 29 (sub-06 and sub-23 are not in the dataset).', "sub-12's recording is cut short, so its 19 complete sequences of 24 are used, with 19 folds. Results without sub-12 are shown.", 'The filter, resampling and classifier are computed by faster routines that match MNE and scikit-learn in the three participants compared, and the Bayes factors in Python, not with the R package BayesFactor.']
object-category-peak-after-illusion ['27 participants, where the paper has 29 (sub-06 and sub-23 are not in the dataset).', "sub-12's recording is cut short, so its 19 complete sequences of 24 are used, with 19 folds. Results without sub-12 are shown.", 'The filter, resampling and classifier are computed by faster routines that
[... 7 more lines not kept]
```

**Agent**

The record and README pass the checks. The entry's files changed, so I'm doing the one last clean run. It executes the single notebook end to end and can't be split, so expect about 24 minutes.

**Agent calls Bash**

```bash
date -u; python tools/entry.py all entries/ramirez-haro-2026 2>&1 | tail -4; date -u
python $TMPDIR/dump.py executed/ramirez-haro-2026/reproduce_ramirez_haro_2026.ipynb 1 60 > $TMPDIR/final.txt
diff <(grep -v " s; $" $TMPDIR/new.txt) <(grep -v " s; $" $TMPDIR/final.txt); python tools/entry.py check entries/ramirez-haro-2026; git status --short
```

```
Wed Dec 30 02:07:10 UTC 2026
Installed kernelspec registry-ramirez-haro-2026 in executed/ramirez-haro-2026/.venv/share/jupyter/kernels/registry-ramirez-haro-2026
0 error(s)
pass  reproduce_ramirez_haro_2026.ipynb  (1453 s)
Wed Dec 30 02:31:43 UTC 2026
55c55
< loaded, preprocessed and decoded in 20.1 min
---
> loaded, preprocessed and decoded in 20.3 min
529d528
< participants columns with no description: ['gender']
531a531
> participants columns with no description: ['gender']
536,537d535
< 
< --- OUT
0 error(s)
 M attempts/ramirez-haro-2026-01.yaml
 M entries/ramirez-haro-2026/README.md
 M entries/ramirez-haro-2026/entry.yaml
[... 13 more lines not kept]
```

**Agent**

The verifier agreed with every outcome, and none changed in this revision. The entry passes its checks, and a final clean run (24 minutes) gave the same results as before. Round 1 is recorded under `verifications`, with the verifier's reason and my response for each claim. Nothing is committed.

| Outcome | Claims |
|---|---|
| Reproduced | 7 |
| Partially reproduced | 3 |
| Not reproduced | 1 |
| Blocked (behavioral data missing) | 4 |

**Corrected**
- **Object-name check:** its search pattern was wrong, so it printed no names. It now shows one name for each of the 30 object codes, with artificial and biological objects separated by the first digit.

**Added**
- **Illusion decoded from partial images only:** the onset is 177 to 179 ms, not 149 ms, which would make `fig3-alignment-decodable` partially reproduced. The object's lead over the illusion would then be within tolerance only when read from the accuracy curves. The peak claim gives the same answer in the main analysis.
- **Sample standard deviation:** no category or object onset moves, and the reversed order in `objects-decoded-before-illusion` disappears.
- **MNE and scikit-learn comparison:** it now covers three participants, including sub-12 and sub-26, and agrees.
- **Authors' code:** the lines the analysis relies on, and the runs their notebook prints, are now read from their repository and shown. The code is listed under `inputs`.

**Conclusions reworded**
- **`fig4c-object-no-sustained-effect`:** now opens by saying the disagreement is about the word "sustained", not the data.
- **`fig4c-category-no-alignment-effect`:** now says it would not be reproduced with the 12 folds in the authors' code, and that nothing is seen near 200 ms.
- **Other cautions:** the text now covers the unstable aligned category onset and the high Bayes factors before stimulus onset.

**Not done**
- **Noisy channels** stay in, because the paper describes no rejection.
- **Missing participants** cannot be recovered from the dataset.
- **Published figures** were not available, so the curves are not compared with them.
- **Questions for a reader:** none added, as the verifier found no misreading of the paper.

## End of run

32 turns, 83 minutes, $2.59 at API prices, result: success.
