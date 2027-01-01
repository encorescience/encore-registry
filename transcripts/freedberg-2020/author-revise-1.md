# freedberg-2020 · author-revise-1 · run 52928530219

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; git log --oneline | head; ls . entries/freedberg-2020 entries/freedberg-2020/* transcripts/freedberg-2020 paper questions; cat transcripts/freedberg-2020/verifier-1-report.md
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/65b8bf37-1cbb-4f4d-910f-620bff9d7e61/tool-results/b5vna8s4p.txt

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
Thu Dec 31 08:15:11 UTC 2026
57608591 Agent run on freedberg-2020: verifier-1 (success)
entries/freedberg-2020/README.md
entries/freedberg-2020/entry.yaml
entries/freedberg-2020/judge.py
entries/freedberg-2020/reproduce_freedberg_2020.ipynb
entries/freedberg-2020/requirements.in
entries/freedberg-2020/requirements.lock.txt
entries/freedberg-2020/tep.py

.:
LICENSE
LICENSE-data
README.md
attempts
bunfig.toml
claims
docs
entries
executed
[... 518 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 45,330p docs/protocol.md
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
[... 266 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 330,700p docs/protocol.md
```

```
- When the readings give different outcomes, or the paper does not settle
     the detail, you may adopt the choice best supported by the paper, the
     methods it cites, the code it links and the field's standard practice.
     Record it as an assumption: a deviation that says what was assumed and
     why, and `assumed: true` on the outcome. The notebook still shows the
     result under every plausible reading, so that the outcome's dependence
     on the choice can be seen. The outcome stands, marked as resting on the
     assumption.
   - Only when there is no defensible basis for a choice, so that any choice
     would be arbitrary, is the claim blocked as `methods_underspecified`,
     with the result of every reading that was run.
   - In either case the question is for the paper's authors, not a reader,
     so that they can confirm or correct the choice: state it in the claim's
     notes (what is open, the passages that bear on it, how the readings
     differ, and what was assumed), and add a `methods_unavailable` finding
     to the attempt that asks it. A detail that cannot change the outcome (a
     plotting bin, a random seed) takes a standard choice, said to be one.
   - When you believe the claims file misreads the paper (a wrong expected
     value, the wrong panel, a claim that does not say what the paper says),
     do not change the claim. Add a question to `questions/<paper>.yaml`
[... 351 more lines not kept]
```

**Agent calls Bash**

```bash
ls attempts | grep freed; ls attempts/freedberg* claims/freedberg* executed/freedberg* 2>/dev/null; cat claims/freedberg-2020.yaml
```

```
<persisted-output>
Output too large (32.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/65b8bf37-1cbb-4f4d-910f-620bff9d7e61/tool-results/bf5qjudub.txt

Preview (first 2KB):
freedberg-2020-01.yaml
attempts/freedberg-2020-01.yaml
claims/freedberg-2020.yaml

executed/freedberg-2020:
reproduce_freedberg_2020.ipynb
result.json
# Claims for Freedberg et al. (2020), PLoS ONE, "Identifying site- and stimulation-specific
# TMS-evoked EEG potentials using a quantitative cosine similarity metric",
# doi:10.1371/journal.pone.0216185. Dataset OPENNEURO:ds001849.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-31, protocol as stated in docs/protocol.md.
#
# Text read. The version of record from PubMed Central (PMC6957143, JATS), in
# paper/10.1371-journal.pone.0216185.txt, main text, Methods and figure legends. The publisher's
# JATS file was searched for a supplement, a code link and a correction notice, and has none. No
[... 18 more lines not kept]
```

**Agent calls Bash**

```bash
cat questions/freedberg-2020.yaml entries/freedberg-2020/entry.yaml entries/freedberg-2020/judge.py entries/freedberg-2020/README.md; nproc; free -g; df -h .
```

**Agent calls Bash**

```bash
cat entries/freedberg-2020/tep.py
```

```
<persisted-output>
Output too large (29.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/65b8bf37-1cbb-4f4d-910f-620bff9d7e61/tool-results/b1pir3to7.txt

Preview (first 2KB):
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
[... 12 more lines not kept]
```

```
# Question from attempt freedberg-2020-01 (author, 2026-12-31) about the claims file
# claims/freedberg-2020.yaml, asked under docs/protocol.md, Author, step 1.6. The attempt tests the
# claims as the file has them.
paper: doi:10.1371/journal.pone.0216185
questions:
- claim: fig1-sham-lower-amplitude
  asked: 2026-12-31
  question: Open detail O5 (a) runs all the default rules of tesa_compselect in both rounds of ICA. The
    Methods say what round 1 was for, which M1 of the claims file leaves out. Should O5 also list the
    reading in which round 1 rejects only the pulse-related components (the TMS-evoked muscle rule
    of tesa_compselect) and round 2 applies all the rules?
  passage: Methods, Data preprocessing - "The first round of ICA included an automated artifact
    detection algorithm (tesa_compselect) [12] to remove large pulse-related artifacts. The second round
    was performed to eliminate small artifacts not rejected during the first round."
  why: Under that reading the sham amplitudes (reading a of the criterion) are 11.0, 12.5 and 17.3 uV,
    all within tolerance of 10.9, 12.5 and 17.9, and sham is below active at every site, so the claim
    would be reproduced. Under the readings the file lists they are 9.3, 10.9 to 11.1 and 15.9 to 16.2
    uV, and it is partially reproduced. The reading does not fit better everywhere. Active DLPFC
    becomes 28.6 uV against the paper's 23.0, and more artifact may stay in the data. O5 is shared by
    most of the claims, and the notebook shows the reading for each as a variant that does not decide.
[... 349 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 25,330p entries/freedberg-2020/tep.py
```

```
data; ICA started from the identity in the space of the principal components, so that it uses no
  random numbers; spline order 4 and regularisation 1e-5 (Perrin et al. 1989); a difference of
  exactly 0 counts as a decrease, and the notebook reports how rare they are; the difference between samples t and t + 1 placed at t.
"""
import io
import json
import os
import time
import urllib.request

os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")     # one thread per worker process

import numpy as np
import scipy.io
import scipy.linalg
import scipy.signal
import scipy.special
import scipy.stats

DATASET, TAG = "ds001849", "1.0.2"
[... 286 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 330,700p entries/freedberg-2020/tep.py; sed -n 20,200p claims/freedberg-2020.yaml
```

```
08 m1sham +13:C3:210
08 ppcsham +14:FP1:25
08 dlpfcsham -3:TP9:132 +18:FP1:370
09 m1active -0:FC1:322 +8:TP9:281 +11:F3:88 +7:CP5:132
09 ppcactive +3:TP9:231 +4:TP9:17 +8:TP9:142 +9:FC5:27
09 dlpfcactive +0:F4:53 +10:TP9:202
09 m1sham +3:FP2:124 +11:FC6:275
09 ppcsham +11:F4:370
10 m1active +5:T8:126
10 ppcactive -11:CP2:146 +10:T7:122
10 dlpfcactive +8:FZ:91
10 m1sham +1:FP1:117
10 ppcsham +11:TP9:173
11 m1active -0:FP2:95
11 ppcactive -1:F7:17 -3:F7:16 -8:TP9:17 +11:F4:84
11 dlpfcactive +14:F7:87
11 m1sham +11:FC5:46 +18:FP1:79
11 ppcsham +10:T8:148 +11:F7:312 +17:F7:221
11 dlpfcsham +11:FP2:164
12 m1active -2:TP9:17 +14:TP9:240
[... 528 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 200,520p claims/freedberg-2020.yaml
```

```
statement: Repeatability is significantly above baseline from 15 ms, the end of the interpolated
    period, to 381 ms for M1, 318 ms for PPC and 339 ms for DLPFC active stimulation (mean 346 ms).
  source: Results, Within-condition repeatability of topographical patterns of activation, paragraph
    1; Figure 5, top
  quote: Significant differences from baseline started at 15 ms (the end of interpolation) and extended
    to 381 ms for M1, 318 ms for PPC, and 339 ms for DLPFC active stimulation
  expected:
  - quantity: start of significant repeatability, each site
    value: 15
    tolerance: 1.5
    unit: ms
  - quantity: end of significant repeatability, M1
    value: 381
    tolerance: 38.1
    unit: ms
  - quantity: end of significant repeatability, PPC
    value: 318
    tolerance: 31.8
    unit: ms
  - quantity: end of significant repeatability, DLPFC
[... 282 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/freedberg-2020-01.yaml | head -330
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
sed -n 330,800p attempts/freedberg-2020-01.yaml; cat executed/freedberg-2020/result.json; git status --short; git check-ignore executed
```

```
<persisted-output>
Output too large (30.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/65b8bf37-1cbb-4f4d-910f-620bff9d7e61/tool-results/bwbozqnwh.txt

Preview (first 2KB):
    and PPC-DLPFC (18 ms) do have significant points, and 7 of 64 combinations give the paper's pattern.
    Mean similarity is lowest for M1-DLPFC (0.047, others 0.074 to 0.083). The question for the authors
    (pointwise test, baseline value, Hjorth neighbours, removed channels, cluster size) is in the findings.
    A reader's answer on O5 left the claims file unchanged, and this outcome with it. With the pulse rule
    only in round 1 of ICA the main combination has 35, 0, 0, 31, 0 and 34 significant points in the same
    order, and would be partially reproduced.
  deviations:
  - The pipeline is written in Python from the paper and from the code of TESA, not run in EEGLAB. Filter
    order (4), the anti-aliasing filter, the number of ICA components (the rank of the data) and the FastICA
    start are standard choices.
  - Channels are removed on a kurtosis z score above 5, as EEGLAB computes it. The paper says kurtosis
    above 5 (Methods, Data preprocessing). The z score removes 1.12 channels per recording, 0 to 4, near
    the paper's one, 0 to 3, and raw kurtosis would remove up to 22.
  - tesa_compselect's rules are those of TESA commit d9d088ee0c6a (October 2017), the newest before the
    dataset's files of April 2019, with default thresholds. The paper gives no version or thresholds.
  - The paper's author rejected the components of round 2 by eye and does not list them (Methods, Data
[... 8 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import yaml
d=yaml.safe_load(open('attempts/freedberg-2020-01.yaml'))
print(d.keys())
for o in d['outcomes'][6:]:
    print('\n##',o['claim'],o['outcome'],o.get('measured'),o.get('seed_sensitive'),o.get('assumed'));print(o['notes'])
import json
for f in d['findings']: print('\n--',json.dumps(f,ensure_ascii=False))
from collections import Counter
c=Counter(x for o in d['outcomes'] for x in o['deviations'])
for x,n in c.items(): print(n,x)
E
```

```
dict_keys(['schema_version', 'id', 'datasets', 'paper', 'date', 'entry', 'provenance', 'inputs', 'outcomes', 'findings'])

## fig6-common-epochs partially_reproduced None None True
Two of the 64 combinations have an epoch common to all six comparisons, 100 to 134 ms (paired t, same index, Laplacian, channels left out, default rules) and 101 to 132 ms (signed-rank, same index, Laplacian, interpolated, review by eye). Neither has a second epoch, and the main combination has none at all. The outcome is the same under five seeds (2 to 6 combinations). With the summed statistic all 64 have the first epoch (100 to 147 ms in the main one) and 6 have one that overlaps 230 to 233 ms. Similarity peaks at 118 to 132 ms in all six. No values are given as measured because no second epoch was found. The question for the authors (pointwise test, baseline value, Hjorth neighbours, removed channels, cluster size) is in the findings. A reader's answer on O5 left the claims file unchanged, and this outcome with it. With the pulse rule only in round 1 of ICA 1 of 32 combinations has the first epoch, also partially reproduced.

## fig6-rise-onsets partially_reproduced None True True
Three of the 64 combinations have a first common epoch to measure from. The mean onset before it is 108 to 123 ms under reading (a), 81, 87 and 90 ms under (b) and 77, 85 and 86 ms under (c), against 90. None has a second epoch, so there is no value for the 196 ms onset and none is given as measured. Outcomes under the five seeds are partially reproduced, reproduced, partially, partially and partially reproduced. The combination that comes first in the list (paired t, same index, nearest four, left out, review by eye) gives (b) 80.7, none, 83.2, 78.8 and none under them, always without a second onset. With the summed statistic 19 of 64 have both onsets in tolerance. The question for the authors (pointwise test, baseline value, Hjorth neighbours, removed channels, cluster size) is in the findings. A reader's 
[... 61 more lines not kept]
```

**Agent calls Bash**

```bash
cat executed/freedberg-2020/result.json; git status --short; git check-ignore executed
python3 - <<'E'
import json
nb=json.load(open('executed/freedberg-2020/reproduce_freedberg_2020.ipynb'))
for i,c in enumerate(nb['cells']):
    s=''.join(c['source'])
    out=''
    for o in c.get('outputs',[]):
        out+=''.join(o.get('text',[])) if 'text' in o else ('<'+','.join(o.get('data',{}).keys())+'>' if 'data' in o else str(o)[:500])
    if i<24: print(f'=== [{i}] {c["cell_type"]} {c["metadata"].get("tags")}\n{s}\n--- OUT\n{out[:9000]}' if c['cell_type']=='code' else f'=== [{i}] md\n{s}')
E
```

```
<persisted-output>
Output too large (50.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/65b8bf37-1cbb-4f4d-910f-620bff9d7e61/tool-results/bw4ghsbdj.txt

Preview (first 2KB):
{
 "entry": "freedberg-2020",
 "python": "3.13",
 "results": [
  {
   "notebook": "reproduce_freedberg_2020.ipynb",
   "ok": true,
   "seconds": 1252,
   "error": null
  }
 ]
}
?? .bash_profile
?? .bashrc
?? .gitconfig
?? .idea
[... 31 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 24,420p /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/65b8bf37-1cbb-4f4d-910f-620bff9d7e61/tool-results/bw4ghsbdj.txt
```

```
executed
=== [0] md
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
[... 377 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 420,900p /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/65b8bf37-1cbb-4f4d-910f-620bff9d7e61/tool-results/bw4ghsbdj.txt
```

```
t0 = time.time()
RES = [J.all_tests(CU[k], J.COMBOS + J.PLAIN + (J.OUTSIDE + [J.PULSE_PLAIN] if k == 0 else []), SEED_W + STEPS[k], SEED_B + STEPS[k])
       for k in range(5)]
print(f"cluster tests in {(time.time() - t0) / 60:.1f} min; {len(J.COMBOS)} combinations of O1 to O5, main one {J.MAIN}")
print("\nMain combination. crit is the 95th percentile of the largest cluster of 1000 permutations.")
for j, r in enumerate(RES[0][J.MAIN]):
    print(f"\n{NAMES[j]}: baseline mean {r['base_mean']:.3f}, crit sum of p {r['crit'][0]:.2f}, crit sum of |t| {r['crit'][1]:.1f}")
    big = sorted(r["clusters"], key=lambda c: -c["sum_stat"])[:5]
    for c in sorted(big, key=lambda c: c["start"]):
        print(f"   {c['start']:4d} to {c['end']:4d} ms  sum of p {c['sum_p']:.3f} {'KEPT' if c['by_p'] else '    '}   "
              f"sum of |t| {c['sum_stat']:7.1f} {'kept' if c['by_stat'] else ''}")
--- OUT
cluster tests in 5.0 min; 64 combinations of O1 to O5, main one ('t', 'same index', 'hjorth4', 'interp', 'rules')

Main combination. crit is the 95th percentile of the largest cluster of 1000 permutations.

M1: baseline mean -0.004, crit sum of p 0.32, crit sum of |t| 46.6
     15 to  277 ms  sum of p 0.097        sum of |t|  2198.7 kept
    281 to  290 ms  sum of p 0.046        sum of |t|    37.2 
    293 to  316 ms  sum of p 0.134        sum of |t|    81.0 kept
[... 307 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
nb=json.load(open('executed/freedberg-2020/reproduce_freedberg_2020.ipynb'))
for i,c in enumerate(nb['cells']):
    s=''.join(c['source'])
    out=''
    for o in c.get('outputs',[]):
        out+=''.join(o.get('text',[])) if 'text' in o else ('<'+','.join(o.get('data',{}).keys())+'>' if 'data' in o else str(o)[:500])
    if 24<=i<36: print(f'=== [{i}] {c["cell_type"]} {c["metadata"].get("tags")}\n{s}\n--- OUT\n{out[:6000]}' if c['cell_type']=='code' else f'=== [{i}] md\n{s}')
E
```

```
=== [24] md
**Result: reproduced.** The group curves are largest at 22 ms (M1), 20 ms (PPC) and 19 ms (DLPFC), near the 20 ms of the
paper's Figure 5, and within 18 to 22 ms under every reading of O3 to O5. They then fall, with a second peak before 150 ms, so
the decay is not monotonic. Without the Hjorth transform the maximum moves to 37 ms for M1 and 136 ms for DLPFC.
=== [25] md
## How long repeatability stays above baseline

`fig5-repeatability-duration`

> Repeatability is significantly above baseline from 15 ms, the end of the interpolated period, to 381 ms for M1, 318 ms for PPC and 339 ms for DLPFC active stimulation (mean 346 ms).
=== [26] code ['claim:fig5-repeatability-duration']
show(lambda k, c, s: J.duration(k), "any")
print("\nVariant: end at the last cluster before the first gap longer than 25 ms")
for size in J.SIZES:
    print("  ", size, *rnd(J.duration(J.kept(RES[0][J.MAIN], size), gap=25)))
print("\nWhy the sum of p drops the strongest clusters: the first cluster of each site, main combination")
for j in range(3):
    c = RES[0][J.MAIN][j]["clusters"][0]
    r = RES[0][J.MAIN][j]
    n = c["end"] - c["start"] + 1
[... 236 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
nb=json.load(open('executed/freedberg-2020/reproduce_freedberg_2020.ipynb'))
for i,c in enumerate(nb['cells']):
    s=''.join(c['source'])
    out=''
    for o in c.get('outputs',[]):
        out+=''.join(o.get('text',[])) if 'text' in o else ('<'+','.join(o.get('data',{}).keys())+'>' if 'data' in o else str(o)[:500])
    if i>=36: print(f'=== [{i}] {c["cell_type"]} {c["metadata"].get("tags")}\n{s}\n--- OUT\n{out[:6000]}' if c['cell_type']=='code' else f'=== [{i}] md\n{s}')
E
date -u
```

```
<persisted-output>
Output too large (49.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/65b8bf37-1cbb-4f4d-910f-620bff9d7e61/tool-results/bzcs28j7p.txt

Preview (first 2KB):
=== [36] md
**Result: partially reproduced.** Three combinations of the test as written have a common epoch to measure from. In them the
rise before the first epoch starts at 77 to 90 ms on average under readings (b) and (c), within tolerance of 90 ms. None has a second
epoch, so the 196 ms onset is not found. The outcome depends on the seed: one of the other four seeds gives reproduced. With the
summed statistic 19 of 64 combinations have both onsets in tolerance.
=== [37] md
## Similarity before 80 ms, by comparison

`fig6-early-similarity-by-comparison`

> Before 80 ms, similarity above baseline is present in four of the six comparisons and absent in the active M1-DLPFC and DLPFC-PPC comparisons.
=== [38] code ['claim:fig6-early-similarity-by-comparison']
print("ms: number of significant points from 15 to 80 ms in", tep.BNAMES)
show(lambda k, c, s: J.early(k), "main")
print("\nMean similarity from 15 to 80 ms, main:", {n: round(float(CU[0][tep.MAIN][:, j, 1000:1066].mean()), 3) for j, n in enumerate(NAMES) if j > 2})
--- OUT
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
tail -n +25 /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/65b8bf37-1cbb-4f4d-910f-620bff9d7e61/tool-results/bzcs28j7p.txt | head -c 26000
```

**Agent calls Bash**

```bash
tail -n +25 /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/65b8bf37-1cbb-4f4d-910f-620bff9d7e61/tool-results/bzcs28j7p.txt | tail -c +26000
```

```
not_reproduced {'ms': [22, 0, 0, 0, 17, 0]}
       not_reproduced {'ms': [22, 0, 0, 0, 17, 0]}
       not_reproduced {'ms': [12, 22, 24, 0, 17, 0]}
       not_reproduced {'ms': [22, 0, 24, 0, 16, 0]}
VARIANT, sum of the statistic (does not decide)
  main combination: not_reproduced {'ms': [26, 22, 18, 0, 26, 10]}
  64 combinations: {'not_reproduced': 55, 'reproduced': 8, 'partially_reproduced': 1}; variant outside the claims file, 32 combinations with the pulse rule only in round 1: {'not_reproduced': 32}
     reproduced ('t', 'same index', 'laplacian', 'left out', 'rules') {'ms': [14, 0, 0, 8, 23, 12]}
     reproduced ('paired t', 'same index', 'laplacian', 'interp', 'rules') {'ms': [14, 0, 0, 8, 24, 12]}
     reproduced ('paired t', 'same index', 'laplacian', 'left out', 'rules') {'ms': [14, 0, 0, 9, 24, 12]}
     reproduced ('rank-sum', 'mean', 'laplacian', 'interp', 'eye') {'ms': [7, 0, 0, 10, 18, 12]}
     reproduced ('signed-rank', 'same index', 'laplacian', 'interp', 'rules') {'ms': [15, 0, 0, 8, 23, 12]}
     reproduced ('signed-rank', 'same index', 'laplacian', 'interp', 'eye') {'ms': [35, 0, 0, 9, 15, 12]}
     reproduced ('signed-rank', 'same index', 'laplacian', 'left out', 'rules') {'ms': [7, 0, 0, 8, 15, 12]}
     reproduced ('signed-rank', 'same index', 'laplacian', 'left out', 'eye') {'ms': [35, 0, 0, 8, 17, 12]}
  outcome under the five seeds: ['not_reproduced', 'not_reproduced', 'not_reproduced', 'not_reproduced', 'not_reproduced']
  values under the five seeds, ('t', 'same index', 'hjorth4', 'interp', 'rules')
       not_reproduced {'ms': [26, 22, 18, 0, 26, 10]}
       not_reproduced {'ms': [36, 22, 18, 0, 25, 10]}
       not_reproduced {'ms': [36, 22, 18, 0, 26, 10]}
[... 307 more lines not kept]
```

```
[363, 277, 499], 'mean_end': 379.67}
  fig6-common-epochs
     nearest four      partially_reproduced {'epochs': [(100, 147), (200, 201)]}
     spline Laplacian  partially_reproduced {'epochs': [(101, 134), (142, 144)]}
     no transform      partially_reproduced {'epochs': [(105, 144), (194, 199), (229, 245)]}
  fig6-early-similarity-by-comparison
     nearest four      not_reproduced {'ms': [26, 22, 18, 0, 26, 10]}
     spline Laplacian  not_reproduced {'ms': [14, 0, 15, 8, 23, 12]}
     no transform      not_reproduced {'ms': [26, 0, 19, 25, 30, 31]}
  fig6-no-common-early-epoch
     nearest four      partially_reproduced {'mean_all': 1.55, 'mean_active': 2.08, 'maximum': 5}
     spline Laplacian  partially_reproduced {'mean_all': 1.09, 'mean_active': 1.57, 'maximum': 3}
     no transform      reproduced {'mean_all': 1.98, 'mean_active': 2.3, 'maximum': 4}
  same outcome with and without: nearest four 2 of 4 (partially_reproduced), Laplacian 2 of 4 (partially_reproduced)
  five seeds: [['partially_reproduced', 'partially_reproduced'], ['partially_reproduced', 'not_reproduced'], ['partially_reproduced', 'not_reproduced'], ['partially_reproduced', 'partially_reproduced'], ['partially_reproduced', 'partially_reproduced']]
  group curve 15 to 500 ms, correlation with the main one: M1              Laplacian 1.00, no transform 0.98
  group curve 15 to 500 ms, correlation with the main one: PPC             Laplacian 0.99, no transform 0.98
  group curve 15 to 500 ms, correlation with the main one: DLPFC           Laplacian 1.00, no transform 0.98
  group curve 15 to 500 ms, correlation with the main one: M1-PPC          Laplacian 0.97, no transform 0.94
  group curve 15 to 500 ms, correlation with the main one: M1-DLPFC        Laplacian 0.94, no transform 0.92
[... 275 more lines not kept]
```

**Agent calls Bash**

```bash
cat transcripts/freedberg-2020/author-report.md transcripts/freedberg-2020/author-answers-report.md; wc transcripts/freedberg-2020/*; grep -n -i "not found\|eye_lost\|by eye" transcripts/freedberg-2020/author.md | head -60; lscpu | grep -i "model name\|flags" | cut -c1-2000 | grep -o "Model name.*\|avx[a-z0-9_]*" | sort -u
```

```
# Attempt freedberg-2020-01: report

I finished Author steps 1 to 6. The last full run passed in 1581 s, `check` gives 0 errors, and the handover is in `executed/freedberg-2020/handover/`. I committed and pushed nothing.

**5 claims are reproduced, 8 partially reproduced, 3 not reproduced and none blocked.**

Most outcomes turn on one detail. The Methods size a cluster by its summed p-values, and taken literally this discards the strongest effects. The claims file makes that test decide. The usual summed statistic is shown as a variant and comes closer to the paper on several claims.

## 1. Outcomes

"n of 64" counts the combinations of the open analysis choices O1 to O5 that give the stated outcome.

| Claim | Outcome | Test as written | Summed statistic (does not decide) |
|---|---|---|---|
| fig1-active-amplitude | partially | 13.0, 12.3, 25.8 uV (paper 13.9, 12.9, 23.0) | no test involved |
| fig1-sham-lower-amplitude | partially, assumed | 9.3, 10.9, 15.9 uV (paper 10.9, 12.5, 17.9); below active everywhere | no test involved |
| fig4-topographies-converge | reproduced, assumed | map correlation about 0 to 0.12 up to 60 ms, 0.88 at 80 ms, 0.92 to 0.93 at 100 to 200 ms | no test involved |
| fig5-repeatability-peaks-early | reproduced | peaks at 22, 20, 19 ms | no test involved |
| fig5-repeatability-duration | not reproduced | 0 of 64 | partially; from 15 ms to 334, 289, 425 ms |
| fig5-repeatability-drop | reproduced, assumed | mean 136 ms (paper 136) | supplies the end of significance |
[... 129 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "lost\|not found again\|44 of 185\|of 185" transcripts/freedberg-2020/author.md | head; sed -n 1960,2060p transcripts/freedberg-2020/author.md | cut -c1-600; sed -n 2220,2260p transcripts/freedberg-2020/author.md | cut -c1-900; sed -n 3285,3300p transcripts/freedberg-2020/author.md | cut -c1-900
```

**Agent calls Bash**

```bash
sed -n 1,80p tools/entry.py; grep -n "def \|uv \|venv" tools/entry.py | head -80; which uv; ls $TMPDIR ~/.cache 2>/dev/null | head -30; echo $TMPDIR
```

````
2075:    lost = []
2087:                lost.append(e)
2088:    return rej, lost
2170:        reject[c, "eye"], logs[c]["eye_lost"] = by_eye(sub, c, comps[c]["rules"], good[c])
2227:    pickle.dump(r,open(f"res{s:02d}.pkl","wb"));return s,time.time()-t,[r["logs"][c]["eye_lost"] for c in tep.CONDS]
3288:    pickle.dump(r,open(f"full{lo}.pkl","wb"));print(time.time()-t,resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss/1e6,[x["zeros"] for x in r],[x["logs"][c]["eye_lost"] for x in r for c in tep.CONDS if x["logs"][c]["eye_lost"]])
3425:print("Entries of the review by eye whose component was not found again:", sum(len(p["logs"][c]["eye_lost"]) for p in people for c in tep.CONDS),
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/sheet36.png"
}
```

Result: no output.
[... 145 more lines not kept]
````

```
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

- every notebook in the directory is listed in entry.yaml, and exists;
- notebooks are committed without outputs;
- the lock file is present and newer requirements are not left unlocked;
- each notebook, or a helper it imports, names the dataset the entry uses (its identifier and version);
[... 106 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/w && cd $TMPDIR/w && E=entries/freedberg-2020; sed -n 640,660p $E/../../tools/entry.py; export UV_CACHE_DIR=$TMPDIR/uvc; uv venv -q --python 3.13 v && uv pip install -q --python v/bin/python -r $E/requirements.lock.txt && v/bin/python -c "
import numpy as np;np.show_config()" | head -60; pwd
```

**Agent calls Bash**

```bash
sed -n 1100,1960p transcripts/freedberg-2020/author.md | grep -n -i "similarity(\|participant(\|cos\b\|curves" | head -20; sed -n 1500,1960p transcripts/freedberg-2020/author.md | cut -c1-300 | grep -v '^$' | grep -v "sheet\|file_path\|Agent calls Read\|Result: no output\|^{\|^}\|json\|^\`\`\`" | head -150
```

```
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
                [str(python), "-m", "ipykernel", "install", "--prefix", str(venv), "--name", kernel]):
        if subprocess.run(cmd).returncode != 0:
            print(f"error: could not build the environment ({' '.join(cmd[:3])})", file=sys.stderr)
            return 1

    results, failed = [], False
    for notebook in entry["notebooks"]:
[... 65 more lines not kept]
```

```
22:def _cos(a, b):
28:def similarity(D, good, sub, seed_w, seed_b, variants, pos, block=100):
29:    """One participant's curves: {variant: (3 within, 6 between) x 2000}. D, good: by condition."""
41:                W[j] += _cos(_signs(D[c], ww[c][0][s], op[c][0]), _signs(D[c], ww[c][1][s], op[c][0]))
45:                B[j] += _cos(sg[a][:, ia], sg[b][:, ib])
50:def participant(args):
69:    curves = {}
72:        curves[k] = similarity(D, good, sub, sw, sb, vs, pos)
73:    return dict(sub=sub, curves=curves, logs=logs, evoked=evoked)
83:    """Statistic and two-sided p at each time point. A, B: (..., 20 curves, time)."""
412:th=np.arccos(pos[:,2]);ph=np.arctan2(pos[:,1],pos[:,0]);xy=np.c_[th*np.cos(ph),th*np.sin(ph)]/2.1
414:tg=np.stack([np.sin(t)*np.cos(pp),np.sin(t)*np.sin(pp),np.cos(t)],-1).reshape(-1,3)
427:            D=d["diff"][:,i,:1000].astype(float);f=np.fft.rfftfreq(1000,1e-3);P=(abs(np.fft.rfft(D,axis=1))**2).mean(0)/np.maximum(2-2*np.cos(2*np.pi*f/1000),1e-9)
**Agent calls Bash**
import sys,pickle,glob,collections
sys.path.insert(0,"entries/freedberg-2020")
import tep,numpy as np
import matplotlib;matplotlib.use("Agg");import matplotlib.pyplot as plt
from concurrent.futures import ProcessPoolExecutor
pos=tep.positions()
[... 75 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && cat > t1.py <<'E'
import sys,time,pickle,os
sys.path.insert(0,"entries/freedberg-2020")
import tep,numpy as np
def ica64(X,max_iter=2000,tol=1e-4,tol_rank=1e-7,dtype=float):
    X=X-X.mean(1,keepdims=True)
    C=(X@X.T).astype(float)/X.shape[1]
    w,E=np.linalg.eigh(C);keep=w>tol_rank*w.max();w,E=w[keep][::-1],E[:,keep][:,::-1]
    # fix signs
    sg=np.sign(E[np.abs(E).argmax(0),range(E.shape[1])]);E=E*sg
    K,Kinv=(E/np.sqrt(w)).T,E*np.sqrt(w)
    Z=(K@X).astype(dtype);n,m=Z.shape;B=np.eye(n);tr=[]
    for it in range(max_iter):
        A,g1=np.zeros((n,n)),np.zeros(n)
        for i in range(0,m,20000):
            z=Z[:,i:i+20000];y=np.tanh(B.astype(dtype)@z);A+=y@z.T;g1+=(1-y*y).sum(1,dtype=float)
        new=A/m-(g1/m)[:,None]*B
        s,u=np.linalg.eigh(new@new.T);new=u@np.diag(1/np.sqrt(s))@u.T@new
        lim=np.max(np.abs(np.abs(np.sum(new*B,axis=1))-1));B=new;tr.append(lim)
        if lim<tol: break
    return Kinv@B.T,B@K,it+1,tr
if __name__=="__main__":
    s,c=int(sys.argv[1]),sys.argv[2];fn=f"ep_{s:02d}_{c}.npy"
    if not os.path.exists(fn):
        F=tep.list_files();h=tep.header(F,s,c);t=time.time();X,info=tep.load_epochs(F,h);np.save(fn,X);print("load",time.time()-t)
    X=np.load(fn);k,z=tep.bad_channels(X);good=np.flatnonzero(~(np.abs(z)>5));X=X[:,good];X=X-X.mean(2,keepdims=True)
    x=X.transpose(1,0,2).reshape(len(good),-1)
    t=time.time();A,U,it=tep.fastica(x);print("f32",it,time.time()-t)
    xd=x.astype(float);o=dict(f32=A)
    for tol in (1e-4,1e-10):
        t=time.time();A,U,it,tr=ica64(xd,tol=tol);print("f64",tol,it,round(time.time()-t,1),["%.0e"%v for v in tr[-3:]]);o[tol]=A
    pickle.dump(o,open(f"r_{s}_{c}_{os.environ.get('OPENBLAS_CORETYPE','def')}.pkl","wb"))
E
cat > cmp.py <<'E'
import sys,pickle,glob,numpy as np
for k in sys.argv[1:]:
    fs=sorted(glob.glob(f"r_{k}_*.pkl"));R=[pickle.load(open(f,"rb")) for f in fs]
    def m(a,b):
        a=a/np.linalg.norm(a,axis=0);b=b/np.linalg.norm(b,axis=0);c=abs(a.T@b).max(1);return "min match %.6f, below .99: %d of %d"%(c.min(),(c<.99).sum(),len(c))
    for j in range(1,len(R)):
        for q in R[0]: print(k,fs[j][-14:],q,m(R[0][q],R[j][q]))
    print(k,"f32 vs f64 1e-4",m(R[0]["f32"],R[0][1e-4]),"| 1e-4 vs 1e-10",m(R[0][1e-4],R[0][1e-10]))
E
for r in "2 m1active" "7 ppcsham"; do for ct in Haswell Sandybridge; do echo $r $ct; OPENBLAS_CORETYPE=$ct $( [ $ct = Sandybridge ] && echo env NPY_DISABLE_CPU_FEATURES="AVX2,FMA3" ) v/bin/python -W ignore t1.py $r; done; done; v/bin/python cmp.py 2_m1active 7_ppcsham; date -u
```

```
2 m1active Haswell
load 9.969883680343628
f32 47 6.378212928771973
f64 0.0001 47 19.4 ['1e-04', '1e-04', '1e-04']
f64 1e-10 951 379.1 ['1e-10', '1e-10', '1e-10']
2 m1active Sandybridge
f32 47 7.012283086776733
f64 0.0001 47 19.5 ['1e-04', '1e-04', '1e-04']
f64 1e-10 951 390.4 ['1e-10', '1e-10', '1e-10']
7 ppcsham Haswell
load 3.070812463760376
f32 48 2.0899598598480225
f64 0.0001 48 6.5 ['1e-04', '1e-04', '9e-05']
f64 1e-10 432 58.6 ['1e-10', '1e-10', '1e-10']
7 ppcsham Sandybridge
f32 48 2.424839496612549
f64 0.0001 48 6.8 ['1e-04', '1e-04', '9e-05']
f64 1e-10 432 60.7 ['1e-10', '1e-10', '1e-10']
2_m1active andybridge.pkl f32 min match 1.000000, below .99: 0 of 30
2_m1active andybridge.pkl 0.0001 min match 1.000000, below .99: 0 of 30
[... 8 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && mkdir -p cA && cat > t2.py <<'E'
import sys,time,pickle,os
sys.path.insert(0,"entries/freedberg-2020")
import tep,numpy as np
from concurrent.futures import ProcessPoolExecutor
out=sys.argv[1]
def one(a):
    s,c=a;fn=f"ep_{s:02d}_{c}.npy";t=time.time()
    if not os.path.exists(fn):
        F=tep.list_files();h=tep.header(F,s,c);X,info=tep.load_epochs(F,h);np.save(fn,X)
    X=np.load(fn);good,sec,log=tep.clean(X)
    pickle.dump((good,{w:{k:v for k,v in d.items() if k!="diff"} for w,d in sec.items()},log),open(f"{out}/{s:02d}_{c}.pkl","wb"))
    rej,lost=tep.by_eye(s,c,sec["rules"],good)
    return s,c,log["round1"]["iterations"],log["round2 rules"]["iterations"],len(sec["rules"]["labels"]),"lost",lost,round(time.time()-t)
if __name__=="__main__":
    L=[(int(x.split(":")[0]),x.split(":")[1]) for x in sys.argv[2:]]
    with ProcessPoolExecutor(4) as p:
        for r in p.map(one,L): print(*r,flush=True)
E
time v/bin/python -W ignore t2.py cA 3:ppcactive 18:m1active 9:ppcactive 11:ppcactive 5:m1active 14:ppcactive 8:m1sham 19:ppcsham
```

```
3 ppcactive 64 52 16 lost [] 39
18 m1active 74 26 15 lost [] 46
9 ppcactive 37 25 10 lost [] 32
11 ppcactive 24 24 14 lost [] 32
5 m1active 33 68 19 lost [] 37
14 ppcactive 40 30 14 lost [] 33
8 m1sham 34 45 16 lost [] 13
19 ppcsham 96 54 23 lost [] 15

real	1m9.944s
user	3m13.384s
sys	0m18.902s
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && cat > t3.py <<'E'
import sys,pickle,glob
sys.path.insert(0,"entries/freedberg-2020")
import tep,numpy as np
from concurrent.futures import ProcessPoolExecutor
def eig(X,dt):
    X=(X-X.mean(1,keepdims=True)).astype(dt);w=np.linalg.eigvalsh((X@X.T).astype(float)/X.shape[1])[::-1];return w/w[0]
def one(fn):
    g,sec,log=pickle.load(open(fn,"rb"));lab=log["round1"]["labels"];rej=sum(l!="" for l in lab);k=fn[3:-4]
    X=np.load("ep_"+k+".npy")[:,g];X=X-X.mean(2,keepdims=True);n,c,t=X.shape;x=X.transpose(1,0,2).reshape(c,-1)
    A,U,it=tep.fastica(x);S=U.astype("f4")@x
    o=np.argsort(-S.reshape(len(U),n,t).mean(1).var(1)*(A**2).mean(0));A,S=A[:,o],S[o]
    r=np.flatnonzero([l!="" for l in lab]);y=tep.bandpass((x-A[:,r].astype("f4")@S[r]).reshape(c,n,t).transpose(1,0,2)).transpose(1,0,2).reshape(c,-1)
    out=[k,"good",c,"r1 comps",len(lab),"rej",rej,"expected r2",c-rej,"got",len(sec["rules"]["labels"])]
    s=[]
    for nm,Y in (("r1",x),("r2",y)):
        for dt in ("f4","f8"): s.append(nm+dt+" "+" ".join("%.0e"%v for v in eig(Y,dt) if v<1e-4))
    return " ".join(map(str,out))+"\n    "+"\n    ".join(s)
if __name__=="__main__":
    with ProcessPoolExecutor(4) as p:
        for r in p.map(one,sorted(glob.glob("cA/*.pkl"))): print(r)
E
timeout 170 v/bin/python -W ignore t3.py
```

```
03_ppcactive good 30 r1 comps 30 rej 16 expected r2 14 got 16
    r1f4 
    r1f8 
    r2f4 2e-07 1e-07 1e-07 7e-08 5e-08 2e-08 -4e-09 -2e-08 -3e-08 -4e-08 -5e-08 -9e-08 -1e-07 -2e-07 -2e-07 -2e-07
    r2f8 1e-13 1e-13 5e-14 2e-14 2e-14 1e-14 1e-14 1e-14 1e-14 8e-15 6e-15 5e-15 5e-15 4e-15 3e-15 3e-15
05_m1active good 30 r1 comps 30 rej 13 expected r2 17 got 19
    r1f4 8e-05
    r1f8 8e-05
    r2f4 2e-07 2e-07 1e-07 9e-08 7e-08 4e-08 2e-08 -3e-09 -2e-08 -6e-08 -9e-08 -1e-07 -2e-07
    r2f8 3e-13 6e-14 4e-14 2e-14 1e-14 8e-15 8e-15 6e-15 5e-15 5e-15 3e-15 2e-15 2e-15
08_m1sham good 29 r1 comps 29 rej 14 expected r2 15 got 16
    r1f4 1e-04 7e-05 6e-05 4e-05
    r1f8 1e-04 7e-05 6e-05 4e-05
    r2f4 1e-07 7e-08 6e-08 5e-08 2e-08 2e-08 1e-08 7e-10 -1e-08 -2e-08 -2e-08 -6e-08 -7e-08 -8e-08
    r2f8 8e-15 5e-15 3e-15 2e-15 2e-15 2e-15 2e-15 1e-15 1e-15 7e-16 5e-16 5e-16 4e-16 3e-16
09_ppcactive good 29 r1 comps 29 rej 22 expected r2 7 got 10
    r1f4 9e-05 9e-05 7e-05 6e-05 5e-05 4e-05 4e-05 3e-05
    r1f8 9e-05 9e-05 7e-05 6e-05 5e-05 4e-05 4e-05 3e-05
    r2f4 3e-07 2e-07 1e-07 7e-08 6e-08 5e-08 5e-08 3e-08 3e-08 2e-08 1e-08 -5e-09 -9e-09 -2e-08 -2e-08 -3e-08 -4e-08 -5e-08 -6e-08 -7e-08 -1e-07 -1e-07
    r2f8 1e-12 4e-14 2e-14 9e-15 9e-15 8e-15 6e-15 5e-15 5e-15 4e-15 4e-15 4e-15 3e-15 3e-15 3e-15 3e-15 3e-15 3e-15 2e-15 2e-15 2e-15 2e-15
[... 21 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && cp entries/freedberg-2020/tep.py tep_old.py && python3 - <<'E'
p="entries/freedberg-2020/tep.py"
s=open(p).read()
a='''    """Symmetric FastICA with tanh. X: channels x samples, returns (mixing, unmixing, iterations)."""
    X = X - X.mean(1, keepdims=True)
    C = (X @ X.T).astype(float) / X.shape[1]
    w, E = np.linalg.eigh(C)
    keep = w > tol_rank * w.max()
'''
b='''    """Symmetric FastICA with tanh. X: channels x samples, returns (mixing, unmixing, iterations, gap).

    The covariance is summed in double precision. In single precision its rounding error is about 1e-7 of
    the largest eigenvalue, the size of tol_rank, and directions already removed would pass as data. gap is
    the smallest eigenvalue kept and the largest left out, relative to the largest.
    """
    X = X - X.mean(1, keepdims=True)
    D = X.astype(float)
    C = D @ D.T / X.shape[1]
    del D
    w, E = np.linalg.eigh(C)
    keep = w > tol_rank * w.max()
    gap = float(w[keep].min() / w.max()), float(w[~keep].max() / w.max()) if (~keep).any() else 0.0
'''
assert a in s;s=s.replace(a,b)
s=s.replace("    return Kinv @ B.T, B @ K, it + 1\n","    return Kinv @ B.T, B @ K, it + 1, gap\n")
s=s.replace("    A, U, it = fastica(x)\n","    A, U, it, gap = fastica(x)\n")
s=s.replace("    return A, U, S, lab, val, it\n","    return A, U, S, lab, val, it, gap\n")
s=s.replace("A, U, S, lab, val, it = ica_round","A, U, S, lab, val, it, gap = ica_round").replace("A2, U2, S2, lab2, val2, it2 = ica_round","A2, U2, S2, lab2, val2, it2, gap2 = ica_round")
s=s.replace('log["round1"] = dict(labels=lab, iterations=it, components=len(lab))','log["round1"] = dict(labels=lab, iterations=it, components=len(lab), gap=gap)')
s=s.replace('dict(labels=lab2, iterations=it2, components=len(lab2))','dict(labels=lab2, iterations=it2, components=len(lab2), gap=gap2, expected=len(lab) - len(rej))')
open(p,"w").write(s)
E
mkdir -p ep pair; mv ep_*.npy ep/ ; for f in ep/ep_*; do mv $f ep/$(basename $f | sed s/ep_//); done
cat > pair.py <<'E'
import sys,time,pickle,os
sys.path.insert(0,"entries/freedberg-2020");sys.path.insert(1,os.getcwd())
import tep,tep_old,numpy as np
from concurrent.futures import ProcessPoolExecutor
def one(a):
    s,c=a;k=f"{s:02d}_{c}";fn=f"ep/{k}.npy";t=time.time()
    if os.path.exists(f"pair/{k}.pkl"): return k,"done"
    if os.path.exists(fn): X=np.load(fn);h=info=None
    else:
        F=tep.list_files();h=tep.header(F,s,c);X,info=tep.load_epochs(F,h);np.save(fn,X)
    kk,z=tep.bad_channels(X);good=np.flatnonzero(~(np.abs(z)>5));names=[tep.CH[i] for i in good]
    X=X[:,good];X=X-X.mean(2,keepdims=True);n,cc,tt=X.shape
    x=X.transpose(1,0,2).reshape(cc,-1);o={"good":good,"info":info,"h":h}
    A,U,S,lab,val,it,gap=tep.ica_round(X,names)
    r=np.flatnonzero([l!="" for l in lab]);o["r1"]=(lab,it,gap)
    y=tep.bandpass((x-A[:,r].astype("f4")@S[r]).reshape(cc,n,tt).transpose(1,0,2))
    for nm,m in (("old",tep_old),("new",tep)):
        q=m.ica_round(y,names);A2,S2,lab2=q[0],q[2],q[3]
        mm=S2.reshape(len(lab2),n,tt).mean(1);mm=mm-mm[:,(tep.T>=-100)&(tep.T<=-10)].mean(1)[:,None]
        o[nm]=dict(A=A2,labels=lab2,mean=mm,it=q[5],gap=q[6] if nm=="new" else None)
    pickle.dump(o,open(f"pair/{k}.pkl","wb"))
    return k,"old",len(o["old"]["labels"]),"new",len(o["new"]["labels"]),"expected",cc-len(r),"gaps",*["%.0e %.0e"%g for g in (gap,o["new"]["gap"])],"lost",tep_old.by_eye(s,c,o["old"],good)[1],round(time.time()-t)
if __name__=="__main__":
    L=[(s,c) for s in range(int(sys.argv[1]),int(sys.argv[2])) for c in tep.CONDS]
    with ProcessPoolExecutor(4) as p:
        for r in p.map(one,L): print(*r,flush=True)
E
time v/bin/python -W ignore pair.py 1 4
```

```
01_m1active old 19 new 18 expected 18 gaps 1e-04 0e+00 1e-03 3e-14 lost [] 32
01_ppcactive old 17 new 15 expected 15 gaps 5e-05 0e+00 2e-03 3e-14 lost ['+16:F7:179'] 24
01_dlpfcactive old 11 new 9 expected 9 gaps 2e-05 0e+00 4e-03 1e-13 lost [] 24
01_m1sham old 19 new 19 expected 19 gaps 8e-05 0e+00 2e-03 1e-14 lost [] 9
01_ppcsham old 12 new 12 expected 12 gaps 4e-05 0e+00 3e-03 6e-14 lost [] 11
01_dlpfcsham old 14 new 14 expected 14 gaps 2e-04 0e+00 2e-03 7e-14 lost [] 11
02_m1active old 16 new 13 expected 13 gaps 8e-04 0e+00 3e-03 1e-14 lost ['+13:F7:175', '+14:T7:161'] 15
02_ppcactive old 12 new 8 expected 8 gaps 4e-04 0e+00 3e-03 1e-14 lost ['+9:F8:99'] 25
02_dlpfcactive old 21 new 20 expected 20 gaps 2e-04 0e+00 7e-04 3e-15 lost [] 35
02_m1sham old 23 new 23 expected 23 gaps 1e-03 0e+00 1e-03 1e-15 lost [] 19
02_ppcsham old 19 new 19 expected 19 gaps 2e-04 0e+00 5e-04 4e-15 lost [] 11
02_dlpfcsham old 15 new 15 expected 15 gaps 2e-04 0e+00 7e-04 8e-15 lost [] 14
03_m1active old 16 new 12 expected 12 gaps 1e-04 0e+00 2e-03 3e-14 lost ['+13:CP6:16'] 26
03_ppcactive old 15 new 12 expected 12 gaps 4e-04 0e+00 1e-02 1e-13 lost ['-0:O2:17', '-1:T7:145', '+8:F8:17', '+14:C3:372'] 13
03_dlpfcactive old 20 new 18 expected 18 gaps 2e-04 0e+00 2e-03 2e-14 lost [] 31
03_m1sham old 20 new 20 expected 20 gaps 2e-04 0e+00 1e-03 8e-15 lost [] 10
03_ppcsham old 15 new 14 expected 14 gaps 2e-04 0e+00 4e-03 1e-13 lost ['+9:F7:147'] 10
03_dlpfcsham old 12 new 11 expected 11 gaps 3e-04 0e+00 9e-03 8e-14 lost [] 7

real	1m35.146s
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && python3 - <<'E'
s=open("pair.py").read()
s=s.replace('''    if os.path.exists(f"pair/{k}.pkl"): return k,"done"
''','''    if os.path.exists(f"pair/{k}.pkl"):
        o=pickle.load(open(f"pair/{k}.pkl","rb"))
        if not tep_old.by_eye(s,c,o["old"],o["good"])[1]: return k,"done"
''')
s=s.replace('''    for nm,m in (("old",tep_old),("new",tep)):
        q=m''','''    for nm,m in (("old",tep_old),("new",tep)):
        if nm=="old":
            if not any(l.startswith(f"{s:02d} {c} ") for l in tep.EYE.split("\\n")): continue
            q=m.ica_round(X,names);r0=np.flatnonzero([l!="" for l in q[3]])
            y0=m.bandpass((x-q[0][:,r0].astype("f4")@q[2][r0]).reshape(cc,n,tt).transpose(1,0,2));o["old1"]=q[3]
        else: y0=y
        q=m''').replace("ica_round(y,names)","ica_round(y0,names)")
s=s.replace('return k,"old",len(o["old"]["labels"]),','old=o.get("old");return k,"old",len(old["labels"]) if old else "-",').replace('tep_old.by_eye(s,c,o["old"],good)[1],round','tep_old.by_eye(s,c,old,good)[1] if old else "-",round')
s=s.replace('''"lost",tep_old''','''"LOST" if old and tep_old.by_eye(s,c,old,good)[1] else "",tep_old''').replace('if not tep_old.by_eye(s,c,o["old"],o["good"])[1]','if "old" not in o or not tep_old.by_eye(s,c,o["old"],o["good"])[1]')
open("pair.py","w").write(s)
E
time v/bin/python -W ignore pair.py 1 6
```

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import json
s=json.load(open('schemas/attempt.schema.json')) if __import__('os').path.exists('schemas/attempt.schema.json') else None
import glob;print(glob.glob('schemas/*'))
print(json.dumps(s['properties'].get('verifications'),indent=1)[:5000] if s else '')
E
grep -ln "^verifications" attempts/*.yaml | head -5; f=$(grep -ln "^verifications" attempts/*.yaml | tail -1); grep -n -A45 "^verifications" $f | cut -c1-240
```

```
01_m1active done
01_ppcactive old 17 new 15 expected 15 gaps 5e-05 0e+00 2e-03 3e-14  [] 21
01_dlpfcactive done
01_m1sham done
01_ppcsham done
01_dlpfcsham done
02_m1active old 15 new 13 expected 13 gaps 8e-04 0e+00 3e-03 1e-14  [] 33
02_ppcactive old 12 new 8 expected 8 gaps 4e-04 0e+00 3e-03 1e-14  [] 23
02_dlpfcactive done
02_m1sham done
02_ppcsham done
02_dlpfcsham done
03_m1active old 14 new 12 expected 12 gaps 1e-04 0e+00 2e-03 3e-14  [] 26
03_ppcactive old 16 new 12 expected 12 gaps 4e-04 0e+00 1e-02 1e-13  [] 30
03_dlpfcactive done
03_m1sham done
03_ppcsham old 16 new 14 expected 14 gaps 2e-04 0e+00 4e-03 1e-13  [] 11
03_dlpfcsham done
04_m1active old 13 new 9 expected 9 gaps 1e-03 0e+00 4e-03 8e-15  [] 33
04_ppcactive old 13 new 12 expected 12 gaps 6e-04 0e+00 6e-03 4e-14  [] 38
[... 15 more lines not kept]
```

```
['schemas/paper-match.schema.json', 'schemas/entry.schema.json', 'schemas/record.schema.json', 'schemas/attempt.schema.json', 'schemas/claims.schema.json']
{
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
    "format": "date"
   },
   "kind": {
    "enum": [
     "agent",
[... 141 more lines not kept]
```

**Agent**

Every reviewed component is now recovered (0 lost). The remaining recordings go in short batches.

**Agent calls Bash**

```bash
cd $TMPDIR/w && v/bin/python -W ignore pair.py 6 9 | grep -v "\[\] " ; ls pair | wc -l; du -sh ep; date -u
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && v/bin/python -W ignore pair.py 9 12 | grep -v "\[\] " ; ls pair | wc -l
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && v/bin/python -W ignore pair.py 12 15 | grep -v "\[\] " ; ls pair | wc -l
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && v/bin/python -W ignore pair.py 15 18 | grep -v "\[\] " ; ls pair | wc -l
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && v/bin/python -W ignore pair.py 18 21 | grep -v "\[\] " ; ls pair | wc -l; date -u
```

```
06_ppcsham old - new 20 expected 20 gaps 7e-04 0e+00 2e-03 3e-15  - 10
07_dlpfcactive old - new 17 expected 17 gaps 3e-04 0e+00 6e-04 4e-15  - 33
07_dlpfcsham old - new 19 expected 19 gaps 3e-04 0e+00 8e-04 4e-15  - 10
48
2.8G	ep
Thu Dec 31 08:41:39 UTC 2026
Shell cwd was reset to
```

```
09_dlpfcsham old - new 13 expected 13 gaps 5e-05 0e+00 4e-03 2e-13  - 8
10_dlpfcsham old - new 14 expected 14 gaps 4e-04 0e+00 2e-03 2e-14  - 8
66
Shell cwd was reset to
```

```
12_dlpfcactive old - new 10 expected 10 gaps 5e-04 0e+00 5e-03 7e-15  - 26
12_ppcsham old - new 14 expected 14 gaps 9e-05 0e+00 2e-03 2e-14  - 9
12_dlpfcsham old - new 14 expected 14 gaps 5e-04 0e+00 1e-03 5e-15  - 9
14_m1active old - new 14 expected 14 gaps 7e-04 0e+00 5e-03 2e-14  - 31
84
Shell cwd was reset to
```

```
15_dlpfcsham old - new 14 expected 14 gaps 1e-03 0e+00 3e-03 2e-14  - 10
16_dlpfcactive old - new 9 expected 9 gaps 1e-04 0e+00 6e-03 3e-13  - 26
16_dlpfcsham old - new 22 expected 22 gaps 3e-04 0e+00 1e-03 5e-15  - 13
17_dlpfcsham old - new 13 expected 13 gaps 2e-04 0e+00 1e-03 9e-15  - 9
102
Shell cwd was reset to
```

```
19_dlpfcsham old - new 24 expected 24 gaps 6e-04 0e+00 4e-04 5e-16  - 14
20_ppcactive old - new 19 expected 19 gaps 2e-04 0e+00 9e-04 4e-15  - 35
20_ppcsham old - new 14 expected 14 gaps 3e-04 0e+00 2e-03 9e-15  - 10
120
Thu Dec 31 08:50:54 UTC 2026
Shell cwd was reset to
```

**Agent**

All 120 recordings are done, with none lost and the rank correct everywhere. Now the mechanical old-to-new matching.

**Agent calls Bash**

```bash
cd $TMPDIR/w && cat > match.py <<'E'
import sys,pickle,os
sys.path.insert(0,"entries/freedberg-2020");sys.path.insert(1,os.getcwd())
import tep,tep_old,numpy as np
w=(tep.T>=16)&(tep.T<=400);rows=[]
for line in tep_old.EYE.split("\n"):
    q=line.split()
    if not q: continue
    s,c=q[:2];o=pickle.load(open(f"pair/{s}_{c}.pkl","rb"));g=o["good"];O,N=o["old"],o["new"]
    used={}
    for e in q[2:]:
        k,ch,ms=e.split(":")
        hit=[i for i in range(O["A"].shape[1]) if (f:=tep.fingerprint(O["A"][:,i],O["mean"][i],g))[0]==ch and abs(f[1]-int(ms))<=5]
        i=min(hit,key=lambda i:abs(i-int(k[1:])))
        u=lambda a:a/np.linalg.norm(a)
        mp=[u(O["A"][:,i])@u(N["A"][:,j]) for j in range(N["A"].shape[1])]
        tc=[np.corrcoef(O["mean"][i][w],N["mean"][j][w])[0,1] for j in range(len(mp))]
        r=np.array(mp)*np.array(tc);j=int(r.argmax());nx=np.sort(r)[-2]
        rows.append((s,c,e,i,O["labels"][i],np.linalg.norm(O["A"][:,i]),j,N["labels"][j],round(mp[j]*np.sign(mp[j]),3),round(abs(tc[j]),3),round(r[j],3),round(nx,3)))
r=np.array([x[10] for x in rows])
print(len(rows),"r>.95",(r>.95).sum(),"r>.9",(r>.9).sum(),"r>.8",(r>.8).sum())
for x in rows:
    if x[10]<.9: print(*x)
from collections import Counter
C=Counter((x[0],x[1],x[6]) for x in rows if x[10]>.8);print("dups",[k for k,v in C.items() if v>1])
print("already same label",sum((x[7]!="")==(x[2][0]=="+") for x in rows if x[10]>.8))
pickle.dump(rows,open("match.pkl","wb"))
E
v/bin/python match.py
```

```
185 r>.95 133 r>.9 135 r>.8 135
01 ppcactive +16:F7:179 16  0.013186746490944593 4  0.441 0.301 0.133 0.048
02 m1active +13:F7:175 13  0.015180029837175889 4  0.242 0.672 0.162 0.116
02 m1active +14:T7:161 14  0.0124239108211365 4  0.381 0.831 0.316 0.264
02 ppcactive +9:F8:99 9  0.022997420111259465 5 muscle 0.126 0.48 0.06 0.029
03 m1active +12:F7:96 12  0.0166349689392095 3  0.24 0.321 0.077 0.067
03 m1active +13:CP6:16 13  0.014938309822447416 10  0.279 0.644 0.179 0.026
03 ppcactive -1:T7:145 1 tms-muscle 8.138636841824379 3  0.778 0.936 0.728 0.336
03 ppcactive +14:C3:372 14  0.005581033682841822 10  0.118 0.226 0.027 0.016
03 ppcsham +9:F7:147 9  5.564620256932846 12  0.712 0.882 0.628 0.217
04 ppcactive +12:FC5:170 12  0.008320341498320854 4  0.101 0.139 0.014 0.009
04 ppcsham +13:O2:29 13  0.010608990716784911 0  0.409 0.3 0.123 0.067
05 m1active +17:TP9:20 17  0.01639689815925212 2  0.233 0.333 0.077 0.054
05 m1active +18:TP9:18 18  0.015507787542278054 1  0.21 0.558 0.117 0.098
05 ppcactive +17:F7:16 17  0.016416820489981106 0  0.253 0.424 0.107 0.103
05 m1sham +14:P7:155 14  0.012849036829669756 4  0.102 0.108 0.011 0.003
06 m1active +19:T7:129 19  0.012841327812938322 6  0.449 0.621 0.278 0.185
06 ppcactive +14:F8:196 14  0.013179541052467035 7  0.074 0.615 0.045 0.042
07 ppcactive +14:T7:99 14  0.01423114307068985 7  0.108 0.763 0.082 0.004
07 m1sham +15:TP9:266 15  0.012947262249047938 6 eye movement 0.256 0.337 0.087 0.076
[... 34 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && cat > neweye.py <<'E'
import sys,pickle,os
sys.path.insert(0,"entries/freedberg-2020")
import tep,numpy as np
from collections import OrderedDict
rows=pickle.load(open("match.pkl","rb"));L=OrderedDict();un=[];noise=0
for s,c,e,i,lab,nrm,j,nl,m,t,r,nx in rows:
    if nrm<.05: noise+=1;continue
    if not (r>=.5 and r>=2*nx): un.append((s,c,e,r));continue
    o=pickle.load(open(f"pair/{s}_{c}.pkl","rb"));ch,ms=tep.fingerprint(o["new"]["A"][:,j],o["new"]["mean"][j],o["good"])
    L.setdefault((s,c),[]).append(f"{e[0]}{j}:{ch}:{ms}")
print("noise",noise,"unmatched",un,"kept",sum(map(len,L.values())),"norms real min",min(x[5] for x in rows if x[5]>.05),"noise max",max(x[5] for x in rows if x[5]<.05), sum(x[2][0]=="-" and x[5]<.05 for x in rows))
new='EYE = """\n'+"\n".join(f"{s} {c} "+" ".join(v) for (s,c),v in L.items())+'\n"""'
p="entries/freedberg-2020/tep.py";s=open(p).read()
a=s.index('EYE = """');b=s.index('"""',a+10)+3
s=s[:a]+new+s[b:]
def rep(x,y,n=1):
    global s
    assert s.count(x)==n,(s.count(x),x);s=s.replace(x,y)
rep('''# the latency (ms) of its largest average value, so that a re-run can check it has the same one.
''','''# the latency (ms) of its largest average value, so that a re-run can check it has the same one.
#
# Changed after verification round 1. The review was made on an ICA whose covariance was summed in
# single precision, so that round 2 held up to seven components of rounding noise per recording, which
# differed between processors (see fastica). The review was not repeated, as the results were known. Each of
# its 185 entries was matched to the component of the corrected ICA with the highest product of the
# cosine of the maps and the correlation of the average time courses (16 to 400 ms). 135 matched at
# over 0.9 and two at 0.73 and 0.63, over twice the next best. 47 entries, all rejections, were rounding
# noise (maps under 0.03 uV) and are gone. One real component (sub-20 M1 sham, +13) has no single
# counterpart (0.39) and keeps the label of the rules. 137 entries are left.
''')
# --- by_eye returns the reviewed components
rep('''    """Rejected components after the review, and the entries whose component was not found."""
    rej = np.array([l != "" for l in d["labels"]])
    lost = []
''','''    """Rejected components after the review, entries whose component was not found, and {entry: component}."""
    rej = np.array([l != "" for l in d["labels"]])
    lost, found = [], {}
''')
rep('''                rej[min(hit, key=lambda i: abs(i - int(k[1:])))] = k[0] == "+"
''','''                found[e] = min(hit, key=lambda i: abs(i - int(k[1:])))
                rej[found[e]] = k[0] == "+"
''')
rep("    return rej, lost\n","    return rej, lost, found\n")
# --- clean
rep("def clean(X):\n","def clean(X, raw=False):\n")
rep('''    written (questions/freedberg-2020.yaml), so 'pulse' is shown for every claim and decides none.
''','''    written (questions/freedberg-2020.yaml), so 'pulse' is shown for every claim and decides none.

    raw: channels removed on their raw kurtosis and not on its z score, with 'rules' only. This is the
    other reading of "a full-epoch kurtosis measurement of 5", and a variant that decides nothing.
''')
rep('''    good = np.flatnonzero(~(np.abs(z) > KURT))
''','''    good = np.flatnonzero(~(k > KURT if raw else np.abs(z) > KURT))
''')
rep('''    log["round1"] =''','''    log["stages"] = [X.mean(0)]                 # average waveforms before ICA and after round 1 and the filters
    log["round1"] =''')
rep('''    for way in ("rules", "pulse"):
        rej = np''','''    for way in ("rules",) if raw else ("rules", "pulse"):
        rej = np''')
rep('''        A2, U2, S2, lab2''','''        if way == "rules":
            log["stages"].append(y.mean(0))
        A2, U2, S2, lab2''')
# --- zeros over all draws
rep('''def _signs(a, P):
    return np.matmul(P.astype("f4"), a) > 0
''','''def _signs(a, P, count):
    d = np.matmul(P.astype("f4"), a)
    count[0] += int((d == 0).sum())
    count[1] += d.size
    return d > 0
''')
rep('''def zeros(a, P):
    return int((np.matmul(P.astype("f4"), a) == 0).sum())


''','')
rep("pos, block=100, count=None):","pos, count, block=100):")
rep('''                if i == 0 and count is not None:
                    count.append(sum(zeros(ba[c], ops[v, c][0]) for c in CONDS))
''','')
rep("_cos(_signs(wa[c][0], P), _signs(wa[c][1], P))","_cos(_signs(wa[c][0], P, count), _signs(wa[c][1], P, count))")
rep("_signs(ba[c], ops[v, c][0])","_signs(ba[c], ops[v, c][0], count)")
rep('''    comps: {condition: {way: round-2 components}}; reject: {(condition, reading): mask}.
''','''    comps: {condition: {way: round-2 components}}; reject: {(condition, reading): mask}. count: [differences
    of exactly 0, all differences], added to. The claims file counts a difference of 0 as 0; here it would
    count as a decrease, which makes no difference as long as the first count is 0.
''')
rep('''a difference of
  exactly 0 counts as a decrease, and the notebook reports how rare they are; the difference''','''a difference of
  exactly 0, which the claims file counts as 0, would count as a decrease, and the notebook reports that
  they are absent or how many there are; the difference''')
# --- participant
rep('''        for r in ("rules", "pulse"):
            reject[c, r]''','''        # the raw-kurtosis reading, cleaned again only where it removes other channels
        k, z = logs[c]["kurt"], logs[c]["kurt_z"]
        same = np.array_equal(k > KURT, np.abs(z) > KURT)
        rgood[c], rcomps[c], rlog = (good[c], comps[c], logs[c]) if same else clean(X, raw=True)
        rreject[c, "rules"] = np.array([l != "" for l in rcomps[c]["rules"]["labels"]])
        logs[c].update(raw_bad=rlog["bad"], raw_same=same, raw_gap=rlog["round2 rules"]["gap"])
        for r in ("rules", "pulse"):
            reject[c, r]''')
rep('''            del X
        else:
            good[c], comps[c], logs[c] = load(sub, c)
''','')
rep('''        if load is None:
            h = header(files, sub, c)
            X, info = load_epochs(files, h)
            good[c], comps[c], logs[c] = clean(X)
            logs[c].update(info, head=h)
''','''        h = header(files, sub, c)
        X, info = load_epochs(files, h) if load is None else load(sub, c)
        good[c], comps[c], logs[c] = clean(X)
        logs[c].update(info, head=h)
''')
rep('''        reject[c, "eye"], logs[c]["eye_lost"] = by_eye(sub, c, comps[c]["rules"], good[c])
''','''        del X
        d = comps[c]["rules"]
        reject[c, "eye"], logs[c]["eye_lost"], found = by_eye(sub, c, d, good[c])
        fill = operator(good[c], "none", "interp", pos)[0]
        logs[c]["reviewed"] = [dict(entry=e, label=d["labels"][i], map=fill @ d["A"][:, i], psd=spectrum(d["diff"][:, i]),
                                    mean=d["mean"][i][(T >= -100) & (T <= 400)]) for e, i in found.items()]
        s = [fill @ m for m in logs[c].pop("stages")]
        s = [m - m[:, (T >= -100) & (T <= -10)].mean(1, keepdims=True) for m in s]
        s.append(fill @ np.where(reject[c, "rules"], 0, d["A"]) @ d["mean"])
        logs[c]["stages"] = np.stack(s)[:, :, EVT - T[0]].astype("f4")
''')
rep("    comps, good, logs, evoked, reject = {}, {}, {}, {}, {}\n","    comps, good, logs, evoked, reject = {}, {}, {}, {}, {}\n    rcomps, rgood, rreject = {}, {}, {}\n")
rep('''    count = []
''','''    count = [0, 0]
''')
rep("IN_FILE, pos, count=count)","IN_FILE, pos, count)")
rep('''    return dict(sub=sub, zeros=sum(count), curves=curves, logs=logs, evoked=evoked)
''','''    raw = similarity(rcomps, rgood, rreject, sub, *seeds[0], RAW, pos, count)
    return dict(sub=sub, zeros=count, curves=curves, raw=raw, logs=logs, evoked=evoked)
''')
rep('''

def similarity(comps''','''RAW = [v for v in VARIANTS if v[2] == "rules" and v[0] != "none"]      # run with raw kurtosis too


def similarity(comps''')
rep('''def fingerprint(a''','''def spectrum(d):
    """Power from 2 to 89 Hz of one component before the pulse, from its differences (trials x 2000)."""
    f = np.fft.rfftfreq(1000, 1 / FS)
    p = (np.abs(np.fft.rfft(d[:, :1000].astype(float), axis=1)) ** 2).mean(0)
    return (p[2:90] / (2 - 2 * np.cos(2 * np.pi * f[2:90] / FS))).astype("f4")


def fingerprint(a''')
rep("    seeds: pairs (within, between); the first is run on every variant, the others on those\n    the claims file's outcomes need (IN_FILE).\n","    seeds: pairs (within, between); the first is run on every variant, the others on those\n    the claims file's outcomes need (IN_FILE). load: gives the epochs in place of the archive, for development.\n")
open(p,"w").write(s)
E
v/bin/python neweye.py && cat > run1.py <<'E'
import sys,time,pickle,zlib,resource,os
sys.path.insert(0,"entries/freedberg-2020")
import tep,numpy as np
from concurrent.futures import ProcessPoolExecutor
SW=zlib.crc32(b"freedberg-2020/fig5-repeatability-duration");SB=zlib.crc32(b"freedberg-2020/fig6-common-epochs")
def load(s,c): return np.load(f"ep/{s:02d}_{c}.npy"),(pickle.load(open(f"pair/{s:02d}_{c}.pkl","rb"))["info"] or {})
def one(s):
    fn=f"res/{s:02d}.pkl"
    if os.path.exists(fn): return s,"done"
    t=time.time();F=tep.list_files();r=tep.participant(F,s,[(SW+k,SB+k) for k in (0,1000,2000,3000,4000)],load)
    pickle.dump(r,open(fn,"wb"));return s,round(time.time()-t),resource.getrusage(resource.RUSAGE_SELF).ru_maxrss//1000,r["zeros"],[l["eye_lost"] for l in r["logs"].values()],sum(l["raw_same"] for l in r["logs"].values())
if __name__=="__main__":
    os.makedirs("res",exist_ok=True)
    with ProcessPoolExecutor(4) as p:
        for x in p.map(one,range(int(sys.argv[1]),int(sys.argv[2]))): print(*x,flush=True)
E
time v/bin/python -W ignore run1.py 1 5; date -u
```

```
noise 47 unmatched [('04', 'm1active', '-5:O2:147', np.float64(1.0)), ('06', 'm1active', '-11:FP2:55', np.float64(1.0)), ('10', 'm1active', '+5:T8:126', np.float64(1.0)), ('11', 'ppcactive', '-1:F7:17', np.float64(1.0)), ('11', 'ppcactive', '-8:TP9:17', np.float64(1.0)), ('13', 'm1active', '+8:FP1:117', np.float64(1.0)), ('13', 'm1sham', '-16:CZ:251', np.float64(1.0)), ('20', 'm1sham', '+13:F7:200', np.float64(0.388))] kept 130 norms real min 2.649595727389395 noise max 0.028616947400656317 0
1 318 1173 [66, 30972360000] [[], [], [], [], [], []] 2
2 318 1163 [68, 30823860000] [[], [], [], [], [], []] 4
3 313 1162 [38, 31008340000] [[], [], [], [], [], []] 2
4 300 1197 [48, 30499360000] [[], [], [], [], [], []] 3

real	5m19.090s
user	19m47.558s
sys	0m26.343s
Thu Dec 31 08:57:14 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && sed -i 's/if not (r>=.5 and r>=2\*nx)/if not (r>=.9 or (r>=.5 and r>=2*nx))/' neweye.py && python3 - <<'E'
s=open("/tmp/claude-1001/w/neweye.py").read()
i=s.index("def rep(x,y");j=s.index('open(p,"w")')
s=s[:i]+s[j:]
open("/tmp/claude-1001/w/neweye.py","w").write(s)
p="entries/freedberg-2020/tep.py";t=open(p).read()
t=t.replace("    count[0] += int((d == 0).sum())\n","    count[0] += d.size - np.count_nonzero(d)\n")
t=t.replace('''The claims file counts a difference of 0 as 0; here it would
    count as a decrease, which makes no difference as long as the first count is 0.
''','''The claims file counts a difference of 0 as 0; here it counts
    as a decrease. One such difference moves the mean similarity at its time by at most 1/30000.
''')
t=t.replace('''which the claims file counts as 0, would count as a decrease, and the notebook reports that
  they are absent or how many there are;''','''which the claims file counts as 0, counts as a decrease here, and the notebook reports how
  many there are (a few in a billion);''')
open(p,"w").write(t)
E
v/bin/python neweye.py; grep -c "" /dev/null; cat > prof.py <<'E'
import sys,time
sys.path.insert(0,"entries/freedberg-2020")
import tep,numpy as np,cProfile,pstats
X=np.load("ep/01_m1active.npy")
p=cProfile.Profile();p.enable();g,sec,log=tep.clean(X);p.disable();pstats.Stats(p).sort_stats("cumtime").print_stats(14)
comps={c:sec for c in tep.CONDS};good={c:g for c in tep.CONDS};rj={(c,r):np.zeros(sec["pulse" if r=="pulse" else "rules"]["A"].shape[1],bool) for c in tep.CONDS for r in tep.READINGS}
tep.N_DRAWS=100
p=cProfile.Profile();p.enable();tep.similarity(comps,good,rj,1,1,2,tep.VARIANTS,tep.positions(),[0,0]);p.disable();pstats.Stats(p).sort_stats("tottime").print_stats(8)
E
v/bin/python prof.py | grep -v "^$" | cut -c1-120
```

```
noise 47 unmatched [('20', 'm1sham', '+13:F7:200', np.float64(0.388))] kept 137 norms real min 2.649595727389395 noise max 0.028616947400656317 0
0
         24552 function calls in 16.899 seconds
   Ordered by: cumulative time
   List reduced from 344 to 14 due to restriction <14>
   ncalls  tottime  percall  cumtime  percall filename:lineno(function)
        1    0.103    0.103   16.899   16.899 entries/freedberg-2020/t
        3    0.121    0.040   14.580    4.860 entries/freedberg-2020/t
        3   12.965    4.322   14.130    4.710 entries/freedberg-2020/t
        2    0.011    0.005    1.444    0.722 entries/freedberg-2020/t
        4    0.001    0.000    1.338    0.335 /tmp/claude-1001/w/v/lib/python3.13/site-packages/scipy/signal/_signaltool
        8    1.038    0.130    1.256    0.157 /tmp/claude-1001/w/v/lib/python3.13/site-packages/scipy/signal/_signaltool
     2320    1.235    0.001    1.235    0.001 {method 'reduce' of 'numpy.ufunc' objects}
     1622    0.009    0.000    1.030    0.001 {method 'sum' of 'numpy.ndarray' objects}
     1622    0.004    0.000    1.021    0.001 /tmp/claude-1001/w/v/lib/python3.13/site-packages/numpy/_core/_methods.py:
        1    0.026    0.026    0.661    0.661 entries/freedberg-2020/t
        1    0.000    0.000    0.535    0.535 /tmp/claude-1001/w/v/lib/python3.13/site-packages/scipy/stats/_axis_nan_po
        1    0.002    0.002    0.499    0.499 /tmp/claude-1001/w/v/lib/python3.13/site-packages/scipy/stats/_stats_py.py
        2    0.335    0.168    0.485    0.242 /tmp/claude-1001/w/v/lib/python3.13/site-packages/scipy/stats/_stats_py.py
        3    0.024    0.008    0.290    0.097 entries/freedberg-2020/t
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && cat > st.py <<'E'
import sys,time,re
sys.path.insert(0,"entries/freedberg-2020")
import tep,numpy as np,inspect
X=np.load("ep/01_m1active.npy");k,z=tep.bad_channels(X);g=abs(z)<=5;X=X[:,g];X=X-X.mean(2,keepdims=True);x=X.transpose(1,0,2).reshape(g.sum(),-1)
src=inspect.getsource(tep.fastica);R=[]
for st in (50000,10000,4000,1500):
    ns=dict(np=np);exec(src.replace("step = 50000",f"step = {st}"),ns);t=time.time();r=ns["fastica"](x);print(st,r[2],round(time.time()-t,2));R.append(r[0])
print([float(np.abs(r-R[0]).max()/np.abs(R[0]).max()) for r in R])
E
v/bin/python st.py
```

```
50000 50 6.96
10000 50 5.93
4000 50 6.01
1500 50 6.17
[0.0, 5.322577942474305e-07, 6.713611289524681e-07, 6.890470585067816e-07]
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && python3 - <<'E'
R="entries/freedberg-2020/"
s=open(R+"tep.py").read()
def rep(x,y):
    global s
    assert s.count(x)==1,(s.count(x),x);s=s.replace(x,y)
rep('''    count[0] += d.size - np.count_nonzero(d)
    count[1] += d.size
''','''    if count is not None:
        count[0] += d.size - np.count_nonzero(d)
        count[1] += d.size
''')
rep("IN_FILE, pos, count)","IN_FILE, pos, count if k == 0 else None)")
rep("*seeds[0], RAW, pos, count)","*seeds[0], RAW, pos, None)")
rep("of exactly 0, all differences], added to.","of exactly 0, all differences], added to, or None.")
open(R+"tep.py","w").write(s)
s=open(R+"judge.py").read()
rep('''    c = k[4]
    s = c[0][0] if c else None
    return grade(near(s, 112, 11.2), not mask(c)[:66].any()),''','''    """fig6-m1-dlpfc-dissimilar-until-112. With no cluster at all there is no start, so not reproduced."""
    c = k[4]
    s = c[0][0] if c else None
    return grade(near(s, 112, 11.2), bool(c) and not mask(c)[:66].any()),''')
open(R+"judge.py","w").write(s)
E
grep -n "raw_same\|def m1_dlpfc" -A4 entries/freedberg-2020/{judge,tep}.py | head -20
rm -rf res; time v/bin/python -W ignore run1.py 1 5
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; v/bin/python -W ignore run1.py 5 9; date -u
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; v/bin/python -W ignore run1.py 9 13; date -u
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; v/bin/python -W ignore run1.py 13 17; date -u
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; v/bin/python -W ignore run1.py 17 21; date -u
```

```
entries/freedberg-2020/judge.py:241:def m1_dlpfc(k):
entries/freedberg-2020/judge.py-242-    """fig6-m1-dlpfc-dissimilar-until-112. With no cluster at all there is no start, so not reproduced."""
entries/freedberg-2020/judge.py-243-    c = k[4]
entries/freedberg-2020/judge.py-244-    s = c[0][0] if c else None
entries/freedberg-2020/judge.py-245-    return grade(near(s, 112, 11.2), bool(c) and not mask(c)[:66].any()), dict(start=s, ppc_dlpfc=k[5][0][0] if k[5] else None)
--
entries/freedberg-2020/tep.py:598:        logs[c].update(raw_bad=rlog["bad"], raw_same=same, raw_gap=rlog["round2 rules"]["gap"])
entries/freedberg-2020/tep.py-599-        for r in ("rules", "pulse"):
entries/freedberg-2020/tep.py-600-            reject[c, r] = np.array([l != "" for l in comps[c][r]["labels"]])
entries/freedberg-2020/tep.py-601-        del X
entries/freedberg-2020/tep.py-602-        d = comps[c]["rules"]
1 272 1169 [np.int64(19), 9589680000] [[], [], [], [], [], []] 2
2 272 1158 [np.int64(15), 9536220000] [[], [], [], [], [], []] 4
3 267 1157 [np.int64(16), 9697860000] [[], [], [], [], [], []] 2
4 257 1192 [np.int64(19), 9428040000] [[], [], [], [], [], []] 3

real	4m33.500s
user	16m55.430s
sys	0m23.452s
Shell cwd was reset to
```

```
5 278 1177 [np.int64(21), 9589680000] [[], [], [], [], [], []] 2
6 282 1170 [np.int64(21), 9535680000] [[], [], [], [], [], []] 2
7 281 1162 [np.int64(21), 9589860000] [[], [], [], [], [], []] 1
8 253 1148 [np.int64(31), 9590220000] [[], [], [], [], [], []] 3
Thu Dec 31 09:07:56 UTC 2026
Shell cwd was reset to
```

```
9 385 1132 [np.int64(9), 9536040000] [[], [], [], [], [], []] 3
10 271 1160 [np.int64(11), 9481860000] [[], [], [], [], [], []] 1
11 253 1208 [np.int64(12), 9589680000] [[], [], [], [], [], []] 2
12 267 1137 [np.int64(16), 9481680000] [[], [], [], [], [], []] 1
Thu Dec 31 09:14:22 UTC 2026
Shell cwd was reset to
```

```
13 224 1135 [np.int64(11), 9427860000] [[], [], [], [], [], []] 4
14 263 1182 [np.int64(4), 9644040000] [[], [], [], [], [], []] 3
15 266 1215 [np.int64(23), 9536040000] [[], [], [], [], [], []] 3
16 274 1189 [np.int64(13), 9482040000] [[], [], [], [], [], []] 1
Thu Dec 31 09:18:58 UTC 2026
Shell cwd was reset to
```

```
17 307 1190 [np.int64(14), 9535500000] [[], [], [], [], [], []] 0
18 295 1166 [np.int64(9), 9535500000] [[], [], [], [], [], []] 2
19 320 1234 [np.int64(19), 9589860000] [[], [], [], [], [], []] 2
20 295 1207 [np.int64(26), 9590040000] [[], [], [], [], [], []] 3
Thu Dec 31 09:24:19 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && sed -i 's/count\[0\] += d.size - np.count_nonzero(d)/count[0] += d.size - int(np.count_nonzero(d))/' entries/freedberg-2020/tep.py && cat > nbcode.py <<'E'
import nbformat,sys
P="entries/freedberg-2020/reproduce_freedberg_2020.ipynb"
nb=nbformat.read(P,4);C=nb.cells
def rep(i,x,y):
    assert C[i].source.count(x)==1,(i,C[i].source.count(x),x);C[i].source=C[i].source.replace(x,y)
assert len(C)==65
rep(3,'''print("Differences of exactly 0 in the first 100 draws of all variants:", sum(p["zeros"] for p in people))''',
'''print("Differences of exactly 0, all draws of the first seed:", sum(p["zeros"][0] for p in people), "of", f"{sum(p['zeros'][1] for p in people):.1e}")
G = [(p["logs"][c][r]["gap"], p["logs"][c][r]["components"] - p["logs"][c][r].get("expected", p["logs"][c][r]["components"]))
     for p in people for c in tep.CONDS for r in ("round1", "round2 rules", "round2 pulse")]
print(f"Rank of the data in the {len(G)} ICAs: smallest eigenvalue kept {min(g[0] for g, _ in G):.0e} of the largest, largest left out "
      f"{max(g[1] for g, _ in G):.0e}, cut-off 1e-07; round-2 ICAs whose number of components is not that left by round 1: {sum(d != 0 for _, d in G)}")''')
rep(3,'''print("Entries of the review by eye whose component was not found again:", sum(len(p["logs"][c]["eye_lost"]) for p in people for c in tep.CONDS),
      "of", tep.EYE.count(":") // 2)''','''lost = {(p["sub"], c): p["logs"][c]["eye_lost"] for p in people for c in tep.CONDS if p["logs"][c]["eye_lost"]}
print("Entries of the review by eye whose component was not found again:", sum(map(len, lost.values())), "of", tep.EYE.count(":") // 2, lost)''')
rep(10,'''print(f"cluster tests in''','''RAW = {v: np.stack([p["raw"][v] for p in people]) for v in people[0]["raw"]}
RES_RAW = J.all_tests(RAW, J.RULES, SEED_W, SEED_B)        # channels removed on raw kurtosis, first seed, decides nothing
print(f"cluster tests in''')
code=lambda s,tag=None:nbformat.v4.new_code_cell(s,metadata={"tags":[tag]} if tag else {})
md=nbformat.v4.new_markdown_cell
new=[md("""## Checks of the cleaning

Asked for by the verifier after round 1. The channels removed in each recording, the artifact at each electrode, each participant's
average before ICA, after round 1 and after round 2, and the components changed in the review by eye."""),
code('''print("Channels removed on the kurtosis z score, by recording (* at the amplifier's limit for over half of the time before the pulses)")
railed = {(p["sub"], c): [tep.CH[i] for i in np.flatnonzero(p["logs"][c]["rail"] > 0.5)] for p in people for c in tep.CONDS}
name = lambda p, c, k: " ".join(x + ("*" if x in railed[p["sub"], c] else "") for x in p["logs"][c][k]) or "-"
print(pd.DataFrame([{c: name(p, c, "bad") for c in tep.CONDS} for p in people], index=[p["sub"] for p in people]).to_string())
print("\\nRaw kurtosis above 5 removes the same channels in", sum(p["logs"][c]["raw_same"] for p in people for c in tep.CONDS), "of 120 recordings; where it removes any:")
for p in people:
    for c in tep.CONDS:
        if p["logs"][c]["raw_bad"]:
            print(f"   sub-{p['sub']:02d} {c:12s} raw: {name(p, c, 'raw_bad')}   z score: {name(p, c, 'bad')}")
print("\\nElectrodes at the limit, and whether each reading removes them:")
for (s, c), e in railed.items():
    for x in e:
        g = people[s - 1]["logs"][c]
        print(f"   sub-{s:02d} {c:12s} {x:4s} z score {x in g['bad']}, raw {x in g['raw_bad']}; at the limit {g['rail'][tep.CH.index(x)] * 100:.0f}% of the time, z {g['kurt_z'][tep.CH.index(x)]:.1f}")''',"channels-removed"),
code('''D = {c: np.stack([p["logs"][c]["decay"] for p in people]) for c in tep.CONDS}        # uV, 5 to 12 ms after the pulse
print("Median over participants of the artifact's decay (uV, 5 to 12 ms) at each electrode")
print(pd.DataFrame({c: np.median(D[c], 0) for c in tep.CONDS}, index=tep.CH).round(0).astype(int).T.to_string())
pos = tep.positions()                       # unit sphere: x to the right, y to the front
L = {c: np.log(D[c] + 1) for c in tep.CONDS}
centre = {c: (np.maximum(L[c] - np.median(L[c], 1, keepdims=True), 0) @ pos) / np.maximum(L[c] - np.median(L[c], 1, keepdims=True), 0).sum(1, keepdims=True) for c in tep.CONDS}
print("\\nCentre of the electrodes above their median (log size), mean over participants: right (+) or left (-), front (+) or back (-)")
for c in tep.CONDS:
    print(f"   {c:12s} {centre[c][:, 0].mean():+.2f} {centre[c][:, 1].mean():+.2f}")
for k in ("active", "sham"):
    print(f"PPC {k} centred further back than M1 {k}: {int((centre['ppc' + k][:, 1] < centre['m1' + k][:, 1]).sum())} of 20 participants")
print("Size over all electrodes (median of the 30, median over participants, uV):", {c: round(float(np.median(np.median(D[c], 1)))) for c in tep.CONDS})
for s in ("m1", "ppc", "dlpfc"):
    print(f"   {s}: sham decay smaller than active in {int((np.median(D[s + 'sham'], 1) < np.median(D[s + 'active'], 1)).sum())} of 20 participants")''',"artifact-by-electrode"),
code('''STAGE = ["before ICA", "after round 1", "after round 2"]
st = {(p["sub"], c): p["logs"][c]["stages"] for p in people for c in tep.CONDS}
rng_ = lambda x, a, b: np.ptp(x[:, :, (tep.EVT >= a) & (tep.EVT <= b)], 1).max(1)
for a, b in ((15, 80), (81, 500)):
    t = pd.DataFrame({(c, s): [rng_(st[p["sub"], c], a, b)[i] for p in people] for c in tep.CONDS for i, s in enumerate(["before", "round 1", "round 2"])},
                     index=[p["sub"] for p in people])
    print(f"\\nLargest scalp range (uV) from {a} to {b} ms of each participant's average, before ICA, after round 1 and the filters, after round 2 (default rules)")
    print(t.round(0).astype(int).to_string())
    print("medians:", {c: [round(float(x), 1) for x in t[c].median()] for c in tep.CONDS})
fig, ax = plt.subplots(20, 6, figsize=(12, 22), sharex=True)
v = (tep.EVT >= -100) & (tep.EVT <= 400)
for i, p in enumerate(people):
    for j, c in enumerate(tep.CONDS):
        g = st[p["sub"], c][:, :, v].std(1)
        for q, col in enumerate(("#bbbbbb", ORANGE, BLUE)):
            ax[i, j].plot(tep.EVT[v], g[q], color=col, lw=0.9)
        ax[i, j].set_ylim(0, 1.1 * max(g[1].max(), g[2].max()))
        ax[i, j].tick_params(labelsize=6)
        if i == 0:
            ax[i, j].set_title(c, fontsize=9, loc="left")
    ax[i, 0].set_ylabel(f"sub-{p['sub']:02d}", fontsize=8)
fig.suptitle("Spread over the scalp (standard deviation, uV) of each participant's average: before ICA (grey, cut at the top), after round 1 (orange), after round 2 (blue). x: ms after the pulse",
             x=0.01, ha="left", fontsize=9)
plt.tight_layout(rect=(0, 0, 1, 0.985))
plt.show()''',"cleaning-by-participant"),
code('''rev = [dict(sub=p["sub"], cond=c, **e) for p in people for c in tep.CONDS for e in p["logs"][c]["reviewed"]]
print(f"{len(rev)} components of the review: {sum(e['entry'][0] == '+' for e in rev)} rejected in addition, {sum(e['entry'][0] == '-' for e in rev)} kept against the rules")
print("Label by the rules of those kept:", pd.Series([e["label"] for e in rev if e["entry"][0] == "-"]).value_counts().to_dict(),
      "; of those rejected:", pd.Series([e["label"] or "kept" for e in rev if e["entry"][0] == "+"]).value_counts().to_dict())
size = lambda e: np.ptp(e["map"]) * np.abs(e["mean"][116:]).max()
print("Scalp range times peak after 15 ms (uV), median and largest:", {k: (round(float(np.median(x)), 1), round(float(max(x)), 1))
      for k, x in {s: [size(e) for e in rev if e["entry"][0] == s] for s in "+-"}.items()})
th, ph = np.arccos(pos[:, 2]), np.arctan2(pos[:, 1], pos[:, 0])
gx, gy = np.meshgrid(np.linspace(-1, 1, 30), np.linspace(-1, 1, 30))
rad, t2, p2 = np.hypot(gx, gy), np.hypot(gx, gy) * th.max(), np.arctan2(gy, gx)
M = tep._spline(pos, np.stack([np.sin(t2) * np.cos(p2), np.sin(t2) * np.sin(p2), np.cos(t2)], -1).reshape(-1, 3))[0]
for sign, title in (("-", "Kept against the rules"), ("+", "Rejected in addition to the rules")):
    E = [e for e in rev if e["entry"][0] == sign]
    n = -(-len(E) // 12)
    fig, ax = plt.subplots(3 * n, 12, figsize=(13, 2.3 * n), gridspec_kw={"height_ratios": [2, 1, 1] * n})
    for a in ax.flat:
        a.axis("off")
    for i, e in enumerate(E):
        r, k = divmod(i, 12)
        z = np.where(rad.ravel() > 1, np.nan, M @ e["map"]).reshape(30, 30)
        m = np.nanmax(np.abs(z))
        ax[3 * r, k].imshow(z, origin="lower", cmap="RdBu_r", vmin=-m, vmax=m)
        ax[3 * r, k].set_title(f"{e['sub']:02d} {e['cond'].replace('active', '')}\\n{e['entry'].split(':')[0]} {e['label']}", fontsize=6, pad=1)
        ax[3 * r + 1, k].plot(np.arange(-100, 401), e["mean"], color=BLUE, lw=0.7)
        ax[3 * r + 1, k].axvline(100, color="#999999", lw=0.4)
        ax[3 * r + 2, k].plot(np.arange(2, 90), np.log(e["psd"]), color="#444444", lw=0.7)
    fig.suptitle(title + ". Map, average from -100 to 400 ms (line at 100 ms), log power from 2 to 89 Hz", x=0.01, ha="left", fontsize=9)
    plt.tight_layout(rect=(0, 0, 1, 1 - 0.25 / (2.3 * n)), h_pad=0.1, w_pad=0.1)
    plt.show()''',"review-by-eye")]
# dependence table (cell 62)
rep(62,'''KS = {c: J.kept(RES[0][c], "by_stat") for c in (J.MAIN, J.PULSE_MAIN)}
SETS = (("rules", J.COMBOS, J.MAIN, J.PLAIN[0], ("rules", "eye")), ("pulse", J.OUTSIDE, J.PULSE_MAIN, J.PULSE_PLAIN, ("pulse",)))
''','''KS = {c: J.kept(RES[0][c], "by_stat") for c in (J.MAIN, J.PULSE_MAIN)}
EYE_MAIN = J.MAIN[:4] + ("eye",)
KS[EYE_MAIN] = J.kept(RES[0][EYE_MAIN], "by_stat")
SETS = (("decides", J.COMBOS, J.MAIN, J.PLAIN[0], ("rules", "eye")), ("no review", J.RULES, J.MAIN, J.PLAIN[0], ("rules",)),
        ("review", [c for c in J.COMBOS if c[4] == "eye"], EYE_MAIN, None, ("eye",)),
        ("pulse", J.OUTSIDE, J.PULSE_MAIN, J.PULSE_PLAIN, ("pulse",)))
''')
rep(62,'''    lap = main[:2] + ("laplacian",)''','''    if plain is None:
        continue
    lap = main[:2] + ("laplacian",)''')
i=C[62].source.index('print("\\nTest as written, first seed. rules:');j=C[62].source.index('print(f"\\nnotebook time')
C[62].source=C[62].source[:i]+'''print("\\nTest as written, first seed. decides: O5 (a) and (b) of the claims file. no review and review: O5 (a) alone and (b) alone. pulse: pulse rule only in round 1")
print("Best combination for the claims judged on any (64, 32, 32, 32), main combination for the rest; fig1 is the best of O4, O5 and (a), (b)")
short = {"reproduced": "reproduced", "partially_reproduced": "partially", "not_reproduced": "not"}
print(pd.DataFrame(table).T[[s[0] for s in SETS]].map(lambda x: short.get(x, "not run")).to_string())
print("claims whose outcome changes without the review by eye:", [c for c, v in table.items() if v["decides"] != v["no review"]])
print("claims whose outcome differs with the pulse rule only:", [c for c, v in table.items() if v["decides"] != v["pulse"]])
for c, v in values.items():
    print(f"\\n{c}")
    for s, x in v.items():
        print(f"   {s}: {x}")'''
raw_md=md("""## Channels removed on raw kurtosis

The paper removed channels on "a full-epoch kurtosis measurement of 5". The main analysis reads this as EEGLAB's z score, an assumption.
The other reading, raw kurtosis above 5, is run here through both rounds of ICA, the similarity and the tests, with the default rules and
the first seed. It decides nothing.""")
raw_code=code('''decide_any = {"fig5-repeatability-duration": J.duration, "fig6-common-epochs": J.common_epochs, "fig6-first-onset-by-comparison-type": J.onsets,
              "fig6-similarity-decay": lambda k: decay(k, None, 0), "fig6-m1-ppc-early-similarity": J.m1_ppc, "fig6-m1-dlpfc-dissimilar-until-112": J.m1_dlpfc}
on_main = {"fig6-early-similarity-by-comparison": J.early, "fig6-no-common-early-epoch": J.overlap, "early-components-site-specific": J.conclusion}
KR = {z: {c: J.kept(RES_RAW[c], z) for c in J.RULES} for z in J.SIZES}
KZ = {z: {c: J.kept(RES[0][c], z) for c in J.RULES} for z in J.SIZES}
for z in J.SIZES:
    print("M5 AS WRITTEN, sum of p" if z == "by_p" else "\\nVARIANT, sum of the statistic")
    for n, f in decide_any.items():
        o = [[f(K_[z][c])[0] for c in J.RULES] for K_ in (KR, KZ)]
        print(f"   {n:38s} best of 32: raw {best(o[0])} ({o[0].count(best(o[0]))}), z score {best(o[1])} ({o[1].count(best(o[1]))})")
    f = lambda K_, X_: [J.rises(K_[z][c], X_[c[2:]][:, :, 1000:].mean(0))[0] for c in J.RULES]
    o = [f(KR, RAW), f(KZ, CU[0])]
    print(f"   {'fig6-rise-onsets':38s} best of 32: raw {best(o[0])} ({o[0].count(best(o[0]))}), z score {best(o[1])} ({o[1].count(best(o[1]))})")
    for n, f in on_main.items():
        print(f"   {n:38s} main: raw", *rnd(f(KR[z][J.MAIN])), "| z score", *rnd(f(KZ[z][J.MAIN])))
m = RAW[tep.MAIN][:, :3, 1000:].mean(0)
print("\\nfig5-repeatability-peaks-early, main: raw", *J.peak(m))
print("fig5-repeatability-drop, main (paper's ends):", {r: (x[1], rnd(x[2]), x[0]) for r, x in J.drop(m, [381, 318, 339]).items()})
print("Correlation of the group curves from 15 to 500 ms, raw against z score, main:",
      {n: round(float(np.corrcoef(RAW[tep.MAIN][:, j, 1000:1485].mean(0), CU[0][tep.MAIN][:, j, 1000:1485].mean(0))[0, 1]), 2) for j, n in enumerate(NAMES)})
print(f"\\nnotebook time {(time.time() - started) / 60:.0f} min")''',"raw-kurtosis")
i=C[62].source.index('print(f"\\nnotebook time');C[62].source=C[62].source[:i].rstrip()
C[64:64]=[raw_md,raw_code]
C[9:9]=new
nbformat.write(nb,P);print(len(C))
E
cp entries/freedberg-2020/reproduce_freedberg_2020.ipynb nb_old.ipynb
v/bin/pip --version >/dev/null 2>&1; python3 nbcode.py && python3 - <<'E'
p="entries/freedberg-2020/judge.py";s=open(p).read()
x="PLAIN = [MAIN[:2]";assert s.count(x)==1
s=s.replace(x,'RULES = [c for c in COMBOS if c[4] == "rules"]                          # without the review by eye\n'+x)
open(p,"w").write(s)
E
cat > dev.py <<'E'
import sys,io,contextlib,pickle,time,json,os
R="entries/freedberg-2020";sys.path.insert(0,R)
import matplotlib;matplotlib.use("Agg");import matplotlib.pyplot as plt,numpy as np
if __name__=="__main__":
    import tep
    tep.run_all=lambda *a,**k:[pickle.load(open(f"res/{s:02d}.pkl","rb")) for s in range(1,21)]
    # recordings loaded from pair cache carry their info already
    n=[0]
    def show():
        for f in plt.get_fignums(): n[0]+=1;plt.figure(f).savefig(f"fig{n[0]:02d}.png",dpi=70);plt.close(f)
    plt.show=show
    nb=json.load(open(R+"/reproduce_freedberg_2020.ipynb"));g={"__name__":"__main__"};out=open("dev.txt","w")
    for i,c in enumerate(nb["cells"]):
        if c["cell_type"]!="code": continue
        b=io.StringIO();t=time.time()
        with contextlib.redirect_stdout(b): exec(compile("".join(c["source"]),f"cell{i}","exec"),g)
        out.write(f"=== [{i}] {c['metadata'].get('tags')} {time.time()-t:.0f}s\n{b.getvalue()}\n");out.flush()
E
v/bin/python -c "
import pickle;r=pickle.load(open('res/01.pkl','rb'));print(r['logs']['m1active'].keys())"
time v/bin/python -W ignore dev.py 2>&1 | tail -20; grep "^===" dev.txt; date -u
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/w/nbcode.py", line 157, in <module>
    i=C[62].source.index('print(f"\\nnotebook time');C[62].source=C[62].source[:i].rstrip()
ValueError: substring not found
dict_keys(['kurt', 'kurt_z', 'bad', 'n', 'round1', 'round2 rules', 'round2 pulse', 'peak', 'rail', 'lag', 'decay', 'head', 'raw_bad', 'raw_same', 'raw_gap', 'eye_lost', 'reviewed', 'stages', 'rejected'])
Traceback (most recent call last):
  File "/tmp/claude-1001/w/dev.py", line 16, in <module>
    with contextlib.redirect_stdout(b): exec(compile("".join(c["source"]),f"cell{i}","exec"),g)
                                        ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "cell3", line 8, in <module>
KeyError: 'peak'

real	0m5.040s
user	0m4.078s
sys	0m0.488s
=== [1] None 2s
Thu Dec 31 09:25:31 UTC 2026
Shell cwd was reset to 
[This command modified 1 file you've previously read: entries/freedberg-2020/tep.py. Call Read before editing.]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && sed -i '/^i=C\[62\].source.index.*notebook time.*rstrip()$/d' nbcode.py && python3 nbcode.py && cat > fixinfo.py <<'E'
import sys,pickle
sys.path.insert(0,"entries/freedberg-2020")
import tep
from concurrent.futures import ProcessPoolExecutor
def f(a):
    s,c=a;F=tep.list_files();h=tep.header(F,s,c);return s,c,tep.load_epochs(F,h)[1]
if __name__=="__main__":
    R={s:pickle.load(open(f"res/{s:02d}.pkl","rb")) for s in range(1,21)}
    todo=[(s,c) for s,r in R.items() for c in tep.CONDS if "peak" not in r["logs"][c]];print(todo)
    with ProcessPoolExecutor(4) as p:
        for s,c,i in p.map(f,todo): R[s]["logs"][c].update(i)
    for s in {s for s,_ in todo}: pickle.dump(R[s],open(f"res/{s:02d}.pkl","wb"))
E
v/bin/python -W ignore fixinfo.py; (time v/bin/python -W ignore dev.py) 2>&1 | tail -20; grep "^===" dev.txt; date -u
```

```
72
[(1, 'ppcactive'), (2, 'm1active'), (2, 'ppcactive'), (3, 'm1active'), (3, 'ppcactive'), (3, 'ppcsham'), (5, 'm1active'), (7, 'ppcsham'), (8, 'm1sham'), (9, 'ppcactive'), (11, 'ppcactive'), (14, 'ppcactive'), (18, 'm1active'), (19, 'ppcsham')]
Traceback (most recent call last):
  File "/tmp/claude-1001/w/dev.py", line 16, in <module>
    with contextlib.redirect_stdout(b): exec(compile("".join(c["source"]),f"cell{i}","exec"),g)
                                        ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "cell15", line 6, in <module>
AttributeError: module 'judge' has no attribute 'RULES'

real	6m47.464s
user	23m36.172s
sys	1m2.740s
=== [1] None 1s
=== [3] ['sanity'] 0s
=== [5] None 0s
=== [6] ['finding-markers'] 2s
=== [7] ['finding-railed'] 6s
=== [8] ['finding-metadata'] 1s
=== [10] ['channels-removed'] 0s
=== [11] ['artifact-by-electrode'] 0s
[... 4 more lines not kept]
```

**Agent**

The `RULES` edit was skipped when the earlier command chain failed. I'll add it, and cache the test results so later debugging runs are quick.

**Agent calls Bash**

```bash
cd $TMPDIR/w && python3 - <<'E'
p="entries/freedberg-2020/judge.py";s=open(p).read()
x="PLAIN = [MAIN[:2]";assert s.count(x)==1 and "RULES =" not in s
s=s.replace(x,'RULES = [c for c in COMBOS if c[4] == "rules"]                          # without the review by eye\n'+x)
open(p,"w").write(s)
s=open("dev.py").read()
s=s.replace("    n=[0]\n",'''    n=[0]
    import judge,hashlib
    real=judge.all_tests
    def cached(cu,combos,a,b,**k):
        h=hashlib.md5(repr((combos,a,b,sorted((v,float(x.sum())) for v,x in cu.items()))).encode()).hexdigest();fn=f"tests_{h}.pkl"
        if not os.path.exists(fn): pickle.dump(real(cu,combos,a,b,**k),open(fn,"wb"))
        return pickle.load(open(fn,"rb"))
    judge.all_tests=cached
''')
open("dev.py","w").write(s)
E
(time v/bin/python -W ignore dev.py) 2>&1 | tail -20; grep "^===" dev.txt | tail -22; date -u
```

```
real	7m27.656s
user	25m11.361s
sys	1m4.327s
=== [12] ['cleaning-by-participant'] 9s
=== [13] ['review-by-eye'] 7s
=== [15] ['cluster-test'] 398s
=== [17] None 0s
=== [19] ['claim:fig1-active-amplitude'] 0s
=== [22] ['claim:fig1-sham-lower-amplitude'] 0s
=== [25] ['claim:fig4-topographies-converge'] 2s
=== [28] ['claim:fig5-repeatability-peaks-early'] 0s
=== [31] ['claim:fig5-repeatability-duration'] 1s
=== [34] ['claim:fig5-repeatability-drop'] 0s
=== [37] ['claim:fig6-common-epochs'] 3s
=== [40] ['claim:fig6-rise-onsets'] 12s
=== [43] ['claim:fig6-early-similarity-by-comparison'] 0s
=== [46] ['claim:fig6-no-common-early-epoch'] 0s
=== [49] ['claim:fig6-first-onset-by-comparison-type'] 1s
=== [52] ['claim:fig6-similarity-decay'] 2s
=== [55] ['claim:fig6-m1-ppc-early-similarity'] 1s
[... 7 more lines not kept]
```

**Agent**

Every cell runs. Reading the results.

**Agent calls Bash**

```bash
cd $TMPDIR/w && awk '/^=== \[3\]/{p=1} /^=== \[5\]/{p=0} /^=== \[10\]/{p=1} p' dev.txt | sed '/^=== \[17\]/,$d' | cut -c1-260 | head -c 28000
```

```
=== [3] ['sanity'] 0s
Recordings: 120 from 20 participants, each with ['m1active', 'ppcactive', 'dlpfcactive', 'm1sham', 'ppcsham', 'dlpfcsham']
Sampling rate (Hz): [5000] ; .fdt sizes fit the header: True ; the 30 channel names and their order fit Figure 1: True
Event types: ['R128+boundary'] ; electrode coordinates stored in any file: 0
             recordings  markers_min  markers_max  used_min  used_max  minutes  isi_median  isi_min
cond                                                                                               
m1active             20          104          152       101       150    14.94        4.99     4.25
ppcactive            20          150          152       150       150    15.22        5.04     4.25
dlpfcactive          20          150          150       150       150    15.22        5.00     4.25
m1sham               20           50           50        50        50     4.92        5.03     4.26
ppcsham              20           50           50        50        50     5.13        5.00     4.25
dlpfcsham            20           50           50        50        50     4.69        4.99     4.25

Recordings whose markers are not 150 (active) or 50 (sham), or with markers that have no pulse:
 sub      cond  markers  no_pulse  used
   2  m1active      152         2   150
   4 ppcactive      151         0   150
   7  m1active      104         3   101
  15  m1active      152         2   150
  19 ppcactive      152         2   150
[... 242 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && sed -n '/^=== \[19\]/,/^=== \[43\]/p' dev.txt | cut -c1-420 | head -c 29000
```

```
=== [19] ['claim:fig1-active-amplitude'] 0s
Peak-to-peak (uV) of the group average, 15 to 500 ms. (a) across channels at one time, (b) within one channel
Paper: active 13.9, 12.9, 23.0 (tolerance 10%)
  O4 interp    O5 rules  (a)  M1 13.0  PPC 12.5  DLPFC 25.8   partially_reproduced
  O4 interp    O5 rules  (b)  M1 12.2  PPC 10.2  DLPFC 22.7   partially_reproduced
  O4 interp    O5 eye    (a)  M1 13.2  PPC 13.1  DLPFC 26.1   partially_reproduced
  O4 interp    O5 eye    (b)  M1 13.3  PPC 10.6  DLPFC 22.4   partially_reproduced
  O4 interp    O5 pulse  (a)  M1 14.9  PPC 13.5  DLPFC 28.8   partially_reproduced   (outside the claims file)
  O4 interp    O5 pulse  (b)  M1 15.5  PPC 12.7  DLPFC 26.2   partially_reproduced   (outside the claims file)
  O4 left out  O5 rules  (a)  M1 13.6  PPC 12.9  DLPFC 26.8   partially_reproduced
  O4 left out  O5 rules  (b)  M1 12.2  PPC 10.7  DLPFC 24.6   partially_reproduced
  O4 left out  O5 eye    (a)  M1 14.1  PPC 13.5  DLPFC 27.0   partially_reproduced
  O4 left out  O5 eye    (b)  M1 13.3  PPC 11.0  DLPFC 24.2   partially_reproduced
  O4 left out  O5 pulse  (a)  M1 14.9  PPC 13.7  DLPFC 30.1   partially_reproduced   (outside the claims file)
  O4 left out  O5 pulse  (b)  M1 15.5  PPC 12.7  DLPFC 28.9   partially_reproduced   (outside the claims file)
Latency of the largest scalp range (main, a): {'m1active': 167, 'ppcactive': 173, 'dlpfcactive': 180, 'm1sham': 171, 'ppcsham': 171, 'dlpfcsham': 175} ms
Single participants' own maxima, median and range: {'m1active': '24.4 (10.0 to 53.7)', 'ppcactive': '15.5 (6.3 to 32.9)', 'dlpfcactive': '50.3 (14.3 to 118.7)', 'm1sham': '15.8 (7.3 to 27.7)', 'ppcsham': '14.6 (6.9 to 51.5)', 'dlpfcsham': '22.5 (12.0 to 52.6)'}
plotted range (uV): {'m1active': (-6.1, 6.9), 'ppcactive': (-6.2, 6.4), 'dlpfcactive': (-12.1, 13.8), 'm1sham': (-4.7, 4.9), 'ppcsham': (-5.2, 5.8), 'dlpfcsham': (-7.9, 9.0)}

=== [22] ['claim:fig1-sham-lower-amplitude'] 0s
[... 197 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && sed -n '/^=== \[43\]/,/^=== \[61\]/p' dev.txt | cut -c1-420 | head -c 29000
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && sed -n '/^=== \[61\]/,$p' dev.txt | cut -c1-500 | head -c 29500
```

```
=== [43] ['claim:fig6-early-similarity-by-comparison'] 0s
ms: number of significant points from 15 to 80 ms in ['M1-PPC', 'M1-DLPFC', 'PPC-DLPFC', 'M1 act-sham', 'PPC act-sham', 'DLPFC act-sham']
M5 AS WRITTEN, sum of p
  main combination: not_reproduced {'ms': [12, 21, 0, 0, 18, 0]}
  64 combinations: {'not_reproduced': 58, 'partially_reproduced': 6}; variant outside the claims file, 32 combinations with the pulse rule only in round 1: {'not_reproduced': 16, 'partially_reproduced': 9, 'reproduced': 7}
     partially_reproduced ('t', 'same index', 'hjorth4', 'left out', 'eye') {'ms': [24, 0, 0, 4, 11, 0]}
     partially_reproduced ('t', 'mean', 'hjorth4', 'interp', 'eye') {'ms': [33, 0, 0, 3, 0, 6]}
     partially_reproduced ('t', 'mean', 'laplacian', 'interp', 'rules') {'ms': [19, 0, 0, 0, 35, 3]}
     partially_reproduced ('t', 'mean', 'laplacian', 'left out', 'rules') {'ms': [14, 0, 0, 0, 16, 2]}
     partially_reproduced ('paired t', 'mean', 'laplacian', 'interp', 'rules') {'ms': [15, 0, 0, 0, 35, 3]}
     partially_reproduced ('rank-sum', 'mean', 'laplacian', 'left out', 'rules') {'ms': [18, 0, 0, 0, 32, 2]}
  outcome under the five seeds: ['not_reproduced', 'not_reproduced', 'not_reproduced', 'not_reproduced', 'not_reproduced']
  values under the five seeds, ('t', 'same index', 'hjorth4', 'interp', 'rules')
       not_reproduced {'ms': [12, 21, 0, 0, 18, 0]}
       not_reproduced {'ms': [22, 21, 24, 0, 18, 16]}
       not_reproduced {'ms': [22, 21, 24, 0, 18, 0]}
       not_reproduced {'ms': [22, 21, 0, 0, 18, 0]}
       not_reproduced {'ms': [22, 21, 0, 0, 18, 0]}
VARIANT, sum of the statistic (does not decide)
  main combination: not_reproduced {'ms': [26, 21, 24, 0, 27, 10]}
[... 165 more lines not kept]
```

```
=== [61] ['claim:hjorth-does-not-change-results'] 0s
M5 AS WRITTEN, sum of p
  fig5-repeatability-duration
     nearest four      not_reproduced {'starts': [None, 15, None], 'ends': [None, 288, None], 'mean_end': None}
     spline Laplacian  not_reproduced {'starts': [None, 213, None], 'ends': [None, 273, None], 'mean_end': None}
     no transform      not_reproduced {'starts': [None, None, None], 'ends': [None, None, None], 'mean_end': None}
  fig6-common-epochs
     nearest four      not_reproduced {'epochs': []}
     spline Laplacian  not_reproduced {'epochs': []}
     no transform      not_reproduced {'epochs': []}
  fig6-early-similarity-by-comparison
     nearest four      not_reproduced {'ms': [12, 21, 0, 0, 18, 0]}
     spline Laplacian  not_reproduced {'ms': [0, 9, 22, 0, 15, 0]}
     no transform      partially_reproduced {'ms': [27, 0, 0, 1, 46, 0]}
  fig6-no-common-early-epoch
     nearest four      partially_reproduced {'mean_all': 0.77, 'mean_active': 1.31, 'maximum': 2}
     spline Laplacian  partially_reproduced {'mean_all': 0.7, 'mean_active': 1.21, 'maximum': 2}
     no transform      partially_reproduced {'mean_all': 1.12, 'mean_active': 1.19, 'maximum': 3}
  same outcome with and without: nearest four 3 of 4 (partially_reproduced), Laplacian 3 of 4 (partially_reproduced)
  five seeds: [['partially_reproduced', 'partially_reproduced'], ['partially_reproduced', 'partially_reproduced'], ['partially_reproduced', 'partially_reproduced'], ['partially_reproduced', 'partially_reproduced'], ['reproduced', 'reproduced']]
[... 220 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && cat > cpu.py <<'E'
import sys,pickle,zlib,time
sys.path.insert(0,"entries/freedberg-2020")
import tep,numpy as np
from concurrent.futures import ProcessPoolExecutor
SW=zlib.crc32(b"freedberg-2020/fig5-repeatability-duration");SB=zlib.crc32(b"freedberg-2020/fig6-common-epochs")
def one(s):
    a=pickle.load(open(f"res/{s:02d}.pkl","rb"))
    b=tep.participant(tep.list_files(),s,[(SW,SB)],lambda s,c:(np.load(f"ep/{s:02d}_{c}.npy"),{}))
    d={r:max(float(np.abs(a["curves"][0][v]-b["curves"][0][v]).max()) for v in a["curves"][0] if v[2]==r) for r in tep.READINGS}
    d["raw"]=max(float(np.abs(a["raw"][v]-b["raw"][v]).max()) for v in a["raw"])
    lab=[c+" "+k for c in tep.CONDS for k in ("round1","round2 rules","round2 pulse") if a["logs"][c][k]["labels"]!=b["logs"][c][k]["labels"]]
    pickle.dump(b["curves"][0],open(f"cpu{s:02d}.pkl","wb"))
    return s,{k:"%.1e"%x for k,x in d.items()},"labels differ",lab,"lost",[l["eye_lost"] for l in b["logs"].values() if l["eye_lost"]]
if __name__=="__main__":
    with ProcessPoolExecutor(4) as p:
        for r in p.map(one,[1,2,7,13]): print(*r,flush=True)
E
time OPENBLAS_CORETYPE=Sandybridge NPY_DISABLE_CPU_FEATURES="AVX2,FMA3" v/bin/python -W ignore cpu.py; date -u
```

```
1 {'rules': '6.9e-02', 'eye': '6.9e-02', 'pulse': '1.5e-04', 'raw': '2.7e-04'} labels differ [] lost []
2 {'rules': '6.9e-02', 'eye': '6.9e-02', 'pulse': '2.0e-04', 'raw': '6.6e-02'} labels differ [] lost []
7 {'rules': '6.9e-02', 'eye': '6.9e-02', 'pulse': '6.2e-02', 'raw': '6.7e-02'} labels differ [] lost []
13 {'rules': '6.7e-02', 'eye': '5.2e-02', 'pulse': '2.7e-04', 'raw': '1.0e-01'} labels differ [] lost []

real	3m34.411s
user	12m28.940s
sys	0m15.916s
Thu Dec 31 09:44:27 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && cat > cpu2.py <<'E'
import sys,pickle,zlib,time
sys.path.insert(0,"entries/freedberg-2020")
import tep,judge as J,numpy as np
if __name__=="__main__":
    SW=zlib.crc32(b"freedberg-2020/fig5-repeatability-duration");SB=zlib.crc32(b"freedberg-2020/fig6-common-epochs")
    P=[pickle.load(open(f"res/{s:02d}.pkl","rb"))["curves"][0] for s in range(1,21)]
    Q=list(P); n=0;m=0
    for s in (1,2,7,13):
        Q[s-1]=pickle.load(open(f"cpu{s:02d}.pkl","rb"))
        for v in P[0]:
            d=np.abs(P[s-1][v]-Q[s-1][v]);n+=(d>.01).sum();m+=d.size
    print("points of single participants' curves that differ by a channel:",n,"of",m)
    C=J.COMBOS
    a=J.all_tests({v:np.stack([p[v] for p in P]) for v in P[0]},C,SW,SB);b=J.all_tests({v:np.stack([p[v] for p in Q]) for v in P[0]},C,SW,SB)
    for z in J.SIZES:
        same=sum(J.kept(a[c],z)==J.kept(b[c],z) for c in C);print(z,"combinations with identical kept clusters",same,"of",len(C))
        for nm,f in dict(dur=J.duration,common=J.common_epochs,early=J.early,overlap=J.overlap,onsets=J.onsets,decay=J.decay,m1ppc=J.m1_ppc,m1dl=J.m1_dlpfc,concl=J.conclusion).items():
            o=[[f(J.kept(r[c],z))[0] for c in C] for r in (a,b)]
            print("  ",nm,"outcomes that differ:",sum(x!=y for x,y in zip(*o)),"counts",[{k:q.count(k) for k in J.RANK} for q in o] if o[0]!=o[1] else "")
E
time v/bin/python cpu2.py
```

```
points of single participants' curves that differ by a channel: 218 of 1296000
by_p combinations with identical kept clusters 60 of 64
   dur outcomes that differ: 0 counts 
   common outcomes that differ: 0 counts 
   early outcomes that differ: 0 counts 
   overlap outcomes that differ: 0 counts 
   onsets outcomes that differ: 0 counts 
   decay outcomes that differ: 0 counts 
   m1ppc outcomes that differ: 0 counts 
   m1dl outcomes that differ: 0 counts 
   concl outcomes that differ: 0 counts 
by_stat combinations with identical kept clusters 63 of 64
   dur outcomes that differ: 0 counts 
   common outcomes that differ: 0 counts 
   early outcomes that differ: 0 counts 
   overlap outcomes that differ: 0 counts 
   onsets outcomes that differ: 0 counts 
   decay outcomes that differ: 0 counts 
   m1ppc outcomes that differ: 0 counts 
   m1dl outcomes that differ: 0 counts 
[... 6 more lines not kept]
```

**Agent**

On the other kernel no combination changes its outcome (0 of 576 checks), so results are now stable across processors. A quick look at the new figures before I write the text.

**Agent calls Bash**

```bash
cd $TMPDIR/w && ls -la fig*.png | awk '{print $5,$9}'
```

```
630198 fig01.png
270089 fig02.png
722709 fig03.png
87573 fig04.png
265958 fig05.png
38144 fig06.png
66547 fig07.png
Shell cwd was reset to
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/fig01.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/fig02.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/fig03.png"
}
```

Result: no output.

**Agent**

Figures read well (I'll shorten the first title, which is cut off). One claim in my code comment needs checking before I write the text.

**Agent calls Bash**

```bash
cd $TMPDIR/w && v/bin/python - <<'E'
import pickle,glob
from collections import Counter
C=Counter();T=[0,0]
for f in sorted(glob.glob("pair/*.pkl")):
    o=pickle.load(open(f,"rb"))
    if "old" not in o: continue
    ex=len(o["good"])-sum(l!="" for l in o.get("old1",o["r1"][0]));d=len(o["old"]["labels"])-ex;C[d]+=1;T[0]+=d;T[1]+=1
print(C,T)
E
grep -n "Summed\|by_stat: mean end\|main combination: \|64 combinations: {" dev.txt | cut -c1-250 | sed -n 1,60p | wc -l
cd  && python3 - <<'E'
import nbformat
nb=nbformat.read("entries/freedberg-2020/reproduce_freedberg_2020.ipynb",4)
print([(i,c.source[:40]) for i,c in enumerate(nb.cells) if c.cell_type=="markdown"])
E
```

```
Counter({0: 35, 1: 28, 2: 24, 3: 12, 4: 4, 5: 1}) [133, 104]
44
[(0, '# Reproducing Freedberg et al. (2020) fr'), (2, '## Data check\n\nAll 120 recordings were r'), (4, 'What the output shows.\n\n- **Counts.** 20'), (9, '## Checks of the cleaning\n\nAsked for by '), (14, '## The cluster test\n\nM4 to M6. Each of t'), (16, 'The two sizes disagree where the effect '), (18, '## Amplitude of the active responses\n\n`f'), (20, '**Result: partially reproduced.** M1 (13'), (21, '## Amplitude of the sham responses\n\n`fig'), (23, '**Result: partially reproduced.** Sham i'), (24, '## Maps of the six conditions converge\n\n'), (26, '**Result: reproduced.** The mean correla'), (27, '## Repeatability is highest just after t'), (29, '**Result: reproduced.** The group curves'), (30, '## How long repeatability stays above ba'), (32, '**Result: not reproduced.** With the tes'), (33, '## A large drop near 136 ms\n\n`fig5-repea'), (35, '**Result: reproduced.** The largest fall'), (36, '## Two epochs common to all six comparis'), (38, '**Result: partially reproduced.** With t'), (39, '## When the rises begin\n\n`fig6-rise-onse'), (41, '**Result: partially reproduced.** Three '), (42, '## Similarity before 80 ms, by compariso'), (44, '**Result: not reproduced.** In the main '), (45, '## No early epoch common to all\n\n`fig6-n'), (47, '**Result: partially reproduced.** No tim'), (48, '## First onset by type of comparison\n\n`f'), (50, '**Result: partially reproduced.** In 15 '), (51, '## When similarity returns to baseline\n\n'), (53, '**Result: reproduced.** Two of the 64 co'), (54, '## Early similarity of M1 and PPC\n\n`fig6'), (56, '**Result: partially reproduced.** In 15 '), (57, '## M1 and DLPFC differ until 112 ms\n\n`fi'), (59, '**Result: reproduced.** Five of the 64 c'), (60, '## With and without the Hjorth transform'), (62, '**Result: partially reproduced.** Three '), (63, '## Only early components are specific\n\n`'), (65, '**Result: not reproduced.** In the main '), (66, '## 
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && cat > text.py <<'E'
import nbformat
R="entries/freedberg-2020/"
s=open(R+"tep.py").read();x="round 2 held up to seven components of rounding noise per recording, which\n# differed between processors (see fastica)."
assert x in s;s=s.replace(x,"round 2 held up to five components of rounding noise per recording, whose\n# number differed between processors (see fastica).");open(R+"tep.py","w").write(s)
P=R+"reproduce_freedberg_2020.ipynb";nb=nbformat.read(P,4);C=nb.cells
def rep(i,x,y):
    assert C[i].source.count(x)==1,(i,C[i].source.count(x),x);C[i].source=C[i].source.replace(x,y)
def res(i,t,start="**Result"):
    assert C[i].source.startswith(start),(i,C[i].source[:50]);C[i].source=t.strip()
rep(0,'''pulse rule only) is shown for each claim in the last section before the summary, and decides none.''','''pulse rule only) is shown for each claim in a section near the end, and decides none.

**Revised after verification round 1.** The covariance in the ICA was summed in single precision. Its rounding error passed for data,
so that round 2 held up to five components of noise per recording, and their number changed from one processor to another. It is
now summed in double precision. This moved every number a little and no outcome. The checks the verifier asked for are in
"Checks of the cleaning", and the outcomes without the review by eye are in the table near the end.''')
rep(4,'''  participants, active and sham. This supports the hemisphere of the site labels. It does not separate M1 from PPC, nor
  prove which recording is sham.''','''  participants, active and sham. This supports the hemisphere of the site labels. The section on the cleaning gives the
  artifact at each electrode, which also bears on M1 against PPC and on active against sham.''')
rep(4,'''- **Saturated electrodes.**''','''- **Rank of the data.** In all 360 ICAs there is a wide gap between the smallest eigenvalue kept (1e-05 of the largest) and the largest
  left out (1e-12), and round 2 has as many components as round 1 left. All 137 entries of the review by eye found their component.
- **Differences of exactly 0.** 330 of 1.9e11. The claims file counts them as 0 and the code as a decrease, which cannot matter at this number.
- **Saturated electrodes.**''')
nb.cells.insert(14,nbformat.v4.new_markdown_cell('''What the checks show.

- **Channels.** All six electrodes that sat at the amplifier's limit were removed by the kurtosis z score, sub-05 PPC active TP10 only just
  (z = 5.0). Raw kurtosis would have kept two of them. It removes the same channels in 44 of 120 recordings, and 22, 14 and 10 channels in three.
- **M1 against PPC.** The artifact of PPC pulses is largest at CP1 (102 uV against 14 for M1), and its centre is further back than that of
  M1 in 20 of 20 participants for active and 15 of 20 for sham. This fits the labels.
- **Active against sham.** The decay of the artifact is smaller for sham in 19 (M1), 17 (PPC) and 20 (DLPFC) of 20 participants, as a coil
  held off the head by a spacer would give.
- **Cleaning.** From 15 to 80 ms the median scalp range of a participant's average falls from 30, 55 and 463 uV (active M1, PPC, DLPFC)
  to 18, 14 and 32 after round 1 and 15, 8 and 29 after round 2. Active DLPFC stays large in some participants (119 uV in sub-15, 82 in
  sub-03), so artifact may remain there.
- **Review by eye.** It was made before any similarity was computed; the run's transcript (`transcripts/freedberg-2020/author.md`) has the
  images read, then the list, then the first similarity. It was made on the earlier ICA. Its 185 entries were matched to the
  corrected components by map and time course and not judged again, since the results were known by then. 47 of them were the rounding
  noise described in the header, about 0.01 uV in size, whose rejection had no effect. They are gone. One other entry (sub-20 M1 sham) has no
  single counterpart and is dropped. The figures show the other 137. The matching was done while preparing and is not run here.'''))
E_=lambda i:i+1   # indices after the insertion
rep(E_(16),"has a sum of 0.091 where 0.35 is needed.","has a sum of 0.110 where 0.34 is needed.")
res(E_(20),'''**Result: partially reproduced.** M1 (13.0 uV) and PPC (12.5 uV) are within 10% of the paper's 13.9 and 12.9 uV under reading
(a), and DLPFC (25.8 uV) is 12% above its 23.0. Under reading (b) DLPFC fits (22.7 uV), and M1 (12.2 uV) and PPC (10.2 uV) do not. No choice
of O4 and O5 puts all three in tolerance. The order of the sites is the paper's, DLPFC being the largest. With the
pulse rule only in round 1, reading (a) gives 14.9, 13.5 and 28.8 uV, also partially reproduced, with DLPFC further off.''')
res(E_(23),'''**Result: partially reproduced.** Sham is below active at every site under every reading. The three values (9.5, 10.9 and
15.9 uV, main) are 11 to 13% below the paper's 10.9, 12.5 and 17.9, just out of tolerance. When round 1 of ICA rejects by the pulse rule
only, which fits what the paper says round 1 was for, sham gives 11.0, 12.5 and 17.2 uV, all in tolerance, and the claim would be
reproduced. The outcome depends on that choice. A reader was asked whether the claims file should list the reading and left it
unchanged, so the outcome stays on the readings it lists. The section on round 1, near the end, weighs it.''')
res(E_(26),'''**Result: reproduced.** The mean correlation of the maps over pairs of conditions is 0.11, 0.03 and 0.05 at 20, 40 and 60 ms,
0.88 at 80 ms, and 0.92 to 0.93 from 100 to 200 ms. The cosine of signs gives the same order, and so does every reading of O4 and
O5. At 300 ms the correlation is 0.70. The group maps before the pulse also correlate (mean 0.48), so the low values
before 60 ms are below that reference and the high ones above it. The measure is an assumption, as the paper judges by eye.''')
res(E_(29),'''**Result: reproduced.** The group curves are largest at 22 ms (M1), 19 ms (PPC) and 19 ms (DLPFC), near the 20 ms of the
paper's Figure 5, and within 18 to 22 ms under every reading of O3 to O5. They then fall, with a second peak before 150 ms, so
the decay is not monotonic. Without the Hjorth transform the maximum moves to 37 ms for M1 and 136 ms for DLPFC.''')
res(E_(32),'''**Result: not reproduced.** With the test as written, none of the 64 combinations gives significance from 15 ms at all three sites.
Under one of the other four seeds a single combination does, which would be partially reproduced, so the outcome depends on the seed. It
comes from the wording of the test and not from an absent effect. The first cluster starts at 15 ms at every site with a smallest p below
1e-14, and in the main combination its summed p is under the threshold for M1 (0.110 against 0.34) and DLPFC (0.360 against 0.38). With
the summed statistic, repeatability is significant from 15 ms at all sites in 59 of 64 combinations, to 334, 346 and 425 ms in the main
one (paper 381, 318 and 339), with a mean of 368 ms (paper 346). That would be partially reproduced, as DLPFC lasts longer than in the
paper under every combination.''')
rep(E_(34),'(The test as written keeps no cluster for M1 and DLPFC, so it gives no end there.)','(In the main combination the test as written keeps no cluster for M1 and DLPFC, so it gives no end there.)')
res(E_(35),'''**Result: reproduced.** The largest fall starts at 129, 146 and 136 ms, a mean of 137 ms against the paper's 136. Mean
repeatability is about twice as high before the drop as after it at each site. Reading (a) is in tolerance under all readings of
O3 to O5 (128 to 146 ms) and with other smoothing (128 to 137 ms). The steepest fall, reading (b), is later in the main combination (155 ms).
In 20 of 20 participants repeatability is lower at 170 to 200 ms than at 110 to 140 ms at each site. The search window is the
claims file's, and the outcome rests on it. The end of significance comes from the summed statistic, which decides nothing elsewhere, and the
paper's own ends give the same outcomes. With the pulse rule only in round 1 the main combination gives 132 ms, also in tolerance.''')
res(E_(38),'''**Result: partially reproduced, on 2 of the 64 combinations.** With the test as written those two have an epoch common to all six
comparisons that overlaps 126 to 152 ms (100 to 134 and 111 to 137 ms), one with and one without the review by eye. The other 62, the
main one included, have none. The five seeds give it in 2 to 5 combinations, not always the same ones. With 64 tries this is weak
support. With the summed statistic all 64 have the epoch (100 to 152 ms in the main one), and 2 have one that overlaps 230 to 233 ms.
Similarity peaks between 118 and 133 ms in all six comparisons, and from 126 to 152 ms at least 18 of 20 participants are above their
baseline in each.''')
res(E_(41),'''**Result: partially reproduced, on 4 of the 64 combinations.** In those four the rise before the first epoch starts at 84 to 91 ms on
average under readings (b) and (c), within tolerance of 90 ms. None has a second epoch, so the 196 ms onset is not found. The main combination
has no common epoch to measure from. The five seeds give the outcome in 3 to 5 combinations. The first of the four has it
under one seed only, so the support is weak. With the summed statistic 20 of 64 combinations have both onsets in tolerance, the main one included.''')
res(E_(44),'''**Result: not reproduced.** In the main combination M1-DLPFC has 21 significant points before 80 ms, where the paper has none, and M1 and
DLPFC active against sham have none, where the paper shows some. PPC-DLPFC has none, as in the paper. No combination gives the paper's pattern
and 6 are partially reproduced. With the summed statistic M1-DLPFC and PPC-DLPFC both have significant points before 80 ms, and 4 of the
64 combinations give the paper's pattern, all with the Laplacian. Mean similarity before 80 ms is lowest for M1-DLPFC (0.040), and PPC-DLPFC
(0.072) is close to M1 active-sham (0.076). With the pulse rule only in round 1 the main combination has early similarity in three of the four
and none in the two named, and would be partially reproduced, so the outcome depends on that choice.''')
res(E_(47),'''**Result: partially reproduced.** No time point before 80 ms is significant in all six comparisons in any combination of the test as
written. The overlap is smaller than the paper's in the main combination: at most two comparisons at a time, against four, with a mean of
0.77 over all time points and 1.31 over those with any, against two. Three combinations give both the mean of two and the maximum of four, and
so does the main one under one of the other four seeds, so the outcome depends on the seed. With the summed statistic the main one gives a mean
of 2.08 where any is significant, and a maximum of five.''')
res(E_(50),'''**Result: partially reproduced, on 14 of the 64 combinations.** In those the first epoch starts earlier for active-sham than for
active-active comparisons, the order of the paper's Figure 6. No combination has the means of 30 and 89 ms, in either order. In the main
combination the two types are close and in the other order (109 ms active-sham, 103 ms active-active). The five seeds give 9 to 17
combinations. The summed statistic gives the figure's order in 47 of 64, but not in the main one (47 ms active-active, 66 ms active-sham).''')
res(E_(53),'''**Result: reproduced, on 1 of the 64 combinations.** That one puts the mean end at 273 ms, within 18 ms of 263, with single ends from 195 to
362 ms. This is very thin support. In the main combination the mean end is 203 ms, and in 39 combinations at least one comparison has no
cluster and so no end. The five seeds give 1 to 3 combinations, and the one shown is in tolerance under two of them. The combination does
not use the review by eye, but with raw kurtosis none of 32 is in tolerance (section near the end). The summed statistic supports the claim
more broadly, with 252 ms in the main combination and 35 of 64 in tolerance (235 to 320 ms).''')
res(E_(56),'''**Result: partially reproduced, on 15 of the 64 combinations.** In those a kept M1-PPC cluster overlaps 30 to 54 ms, but
none has the paper's bounds. Thirteen use the review by eye and two do not. In the main combination the first cluster starts at 69 ms. The
summed statistic keeps 29 to 42 ms in the main combination, which has the paper's start and an earlier end.''')
res(E_(59),'''**Result: reproduced, on 2 of the 64 combinations.** Those two start the first M1-DLPFC cluster at 101 and 108 ms, within tolerance of
112 ms (lower limit 100.8). Both use a rank test and leave removed channels out. The support is thin. The main combination starts at 60 ms, and so does
the summed statistic there, as pointwise p is below 0.05 from 60 to 81 ms. The five seeds give 1 to 6 combinations. PPC-DLPFC starts at 181 and
99 ms in those two, so the data do not say whether the number belongs to it. With the pulse rule only in round 1 none of
the 32 combinations starts within tolerance and the claim would be partially reproduced, so the outcome depends on that choice too. A
combination that keeps no M1-DLPFC cluster has no start and now counts as not reproduced; before round 1 of the verification it was counted
as partially reproduced, which did not change the outcome.''')
res(E_(62),'''**Result: partially reproduced.** Three of the four dependent claims have the same outcome with and without the transform, under both
readings of O3. The one that changes is fig6-early-similarity-by-comparison, not reproduced with it and partially reproduced without. Under one
of the other four seeds all four agree, so the outcome depends on the seed. The summed statistic gives three of four with the nearest
four neighbours and two with the Laplacian. The group curves with and without the transform correlate at 0.82 to 0.98, and similarity
before 80 ms is higher without it in every comparison (0.07 to 0.18 against 0.04 to 0.09), as volume conduction would give.''')
res(E_(65),'''**Result: not reproduced.** In the main combination of the test as written no time point is common to all six comparisons, early or
late, so the shared later epoch that the argument needs is missing. This reflects the summed p-values, which drop the strongest clusters, and
not an absent effect. The summed statistic gives the paper's conclusion in the main combination (none before 80 ms, 51 ms after) and in 61 of 64.
As written, 4 of 64 combinations give it. Mean similarity between conditions is 0.071 from 15 to 80 ms, 0.168 from 81 to 160 ms and 0.033 from
261 to 400 ms, so it rises and then falls back.''')
rep(E_(66),"## Round 1 of ICA with the pulse rule only\n","## What the outcomes rest on: the review by eye, and round 1 of ICA with the pulse rule only\n\nThe table at the end of the output gives every claim with both readings of O5, with each alone, and with the reading below.\n")
rep(E_(66),"It therefore decides no outcome. The table gives each claim under both.","It therefore decides no outcome.")
res(E_(68),'''**Result: no outcome needs the review by eye, and the pulse rule would change four.** Without the review all 16 outcomes stay the same. With it
alone fig6-similarity-decay would not be reproduced.

With the pulse rule only in round 1, fig1-sham-lower-amplitude would go from partially reproduced to reproduced, and
fig6-early-similarity-by-comparison from not reproduced to partially reproduced. fig6-m1-dlpfc-dissimilar-until-112 would go from reproduced to
partially reproduced, and fig6-rise-onsets from partially reproduced to not reproduced. These four outcomes depend on the claims file's reading
of O5. The other twelve stay the same, though the nearest four neighbours with channels left out put the drop at 157 ms. The paper's text and TESA's
example script support this reading better than the default rules in round 1, so the authors are asked which rules they used. It does not
help the paper throughout. With the summed statistic, 31 of its 32 combinations have a time point before 80 ms common to all six
comparisons (16 ms in the main one), against the paper's main conclusion.''')
nb.cells.insert(E_(71),nbformat.v4.new_markdown_cell('''**Result: three thinly supported outcomes would be lost.** With raw kurtosis none of the 32 combinations has a common epoch, a rise to measure
or a mean end of similarity in tolerance, so fig6-common-epochs, fig6-rise-onsets and fig6-similarity-decay would not be reproduced. With the
z score they rest on 1, 1 to 3 and 1 of the same 32. The other outcomes run here stay the same, and the start at 112 ms has more support (8 of 32).
The group curves of the two readings correlate at 0.88 to 0.99. The z score stays the main reading, because its counts fit the paper's (mean
1.12, 0 to 4, against one, 0 to 3) and raw kurtosis removes up to 22 channels.'''))
rep(E_(72),'''| fig5-repeatability-duration | not reproduced | partially reproduced |''','''| fig5-repeatability-duration | not reproduced (0 of 64), depends on the seed | partially reproduced (59 of 64) |''')
for a,b in (("| fig6-common-epochs | partially reproduced (2 of 64) | partially reproduced (64 of 64) |",)*2,
 ("| fig6-rise-onsets | partially reproduced, depends on the seed | reproduced (19 of 64) |","| fig6-rise-onsets | partially reproduced (4 of 64) | reproduced (20 of 64) |"),
 ("| fig6-early-similarity-by-comparison | not reproduced | not reproduced |","| fig6-early-similarity-by-comparison | not reproduced (main; 0 of 64 reproduced) | not reproduced (main; 4 of 64 reproduced) |"),
 ("| fig6-no-common-early-epoch | partially reproduced | partially reproduced |","| fig6-no-common-early-epoch | partially reproduced (main; 3 of 64 reproduced), depends on the seed | partially reproduced (main; 12 of 64 reproduced) |"),
 ("(15 of 64) | partially reproduced (42 of 64) |\n| fig6-similarity-decay | reproduced (2 of 64) | reproduced (38 of 64) |","(14 of 64) | partially reproduced (47 of 64) |\n| fig6-similarity-decay | reproduced (1 of 64) | reproduced (35 of 64) |"),
 ("| fig6-m1-ppc-early-similarity | partially reproduced (15 of 64) | partially reproduced (42 of 64) |","| fig6-m1-ppc-early-similarity | partially reproduced (15 of 64) | partially reproduced (41 of 64) |"),
 ("reproduced (5 of 64) | reproduced (4 of 64) |","reproduced (2 of 64) | reproduced (6 of 64) |"),
 ("| early-components-site-specific | not reproduced | reproduced |","| early-components-site-specific | not reproduced (main; 4 of 64 reproduced) | reproduced (main; 61 of 64) |")): rep(E_(72),a,b)
rep(E_(72),"**What decides most outcomes.**","**How firm the outcomes are.** Counts are of the 64 combinations of O1 to O5 that give the outcome. The criteria accept any one of them, with no\nallowance for the number tried, so an outcome that rests on 1, 2 or 4 is weak. That holds for fig6-common-epochs, fig6-rise-onsets,\nfig6-similarity-decay and fig6-m1-dlpfc-dissimilar-until-112. Which combinations pass changes with the seed.\n\n**What decides most outcomes.**")
i=C[E_(72)].source.index("**The answer to the question about O5.**");j=C[E_(72)].source.index("**How the analysis differs")
C[E_(72)].source=C[E_(72)].source[:i]+'''**Which rules ran in round 1 of ICA.** A reader was asked about O5 and left the claims file unchanged. With the pulse rule only in round 1,
which the Methods and TESA's example script support, four outcomes would differ: fig1-sham-lower-amplitude (reproduced),
fig6-early-similarity-by-comparison (partially reproduced), fig6-m1-dlpfc-dissimilar-until-112 (partially reproduced) and fig6-rise-onsets (not
reproduced).

'''+C[E_(72)].source[j:]
for c in C:
    if c.cell_type=="code" and "before ICA (grey, cut at the top)" in c.source:
        c.source=c.source.replace('"Spread over the scalp (standard deviation, uV) of each participant\'s average: before ICA (grey, cut at the top), after round 1 (orange), after round 2 (blue). x: ms after the pulse"','"Spread over the scalp (uV) of each average against ms after the pulse: before ICA (grey, cut), after round 1 (orange), after round 2 (blue)"')
        assert "Spread over the scalp (uV)" in c.source
nbformat.write(nb,P)
E
python3 - <<'E'
s=open("/tmp/claude-1001/w/text.py").read()
s=s.replace("rep(E_(34),'(The test","rep(E_(34),'print(\"(The test") if False else s
open("/tmp/claude-1001/w/text.py","w").write(s)
E
cp entries/freedberg-2020/reproduce_freedberg_2020.ipynb nb_mid.ipynb; python3 text.py && cd  && grep -n "—\|–\| rather" entries/freedberg-2020/reproduce_freedberg_2020.ipynb | head; python tools/entry.py check entries/freedberg-2020
```

```
0 error(s)
```

**Agent**

Checks pass. I'll fix one loose range in the text, then update the README and runtime, since both count toward the entry's hash, and start the full run.

**Agent calls Bash**

```bash
python3 - <<'E'
import nbformat,re
R="entries/freedberg-2020/"
P=R+"reproduce_freedberg_2020.ipynb";nb=nbformat.read(P,4);n=0
for c in nb.cells:
    if "z score they rest on 1, 1 to 3 and 1 of the same 32." in c.source: c.source=c.source.replace("1, 1 to 3 and 1 of the same 32","1, 3 and 1 of the same 32");n+=1
assert n==1;nbformat.write(nb,P)
s=open(R+"README.md").read()
def rep(x,y):
    global s
    assert s.count(x)==1,(s.count(x),x);s=s.replace(x,y)
i=s.index("| Claim | Outcome |");j=s.index("A failure to reproduce here")
s=s[:i]+'''| Claim | Outcome | Support |
|---|---|---|
| Active responses of 13.9, 12.9 and 23.0 uV | Partially reproduced | 13.0, 12.5 and 25.8 uV |
| Sham responses are smaller, 10.9, 12.5 and 17.9 uV | Partially reproduced | smaller everywhere; 9.5, 10.9 and 15.9 uV |
| Scalp maps differ until 60 ms and converge by 100 ms | Reproduced | every reading |
| Repeatability is highest just after the pulse | Reproduced | every reading |
| Repeatability is significant from 15 ms to 318 to 381 ms | Not reproduced (depends on the seed) | 0 of 64 combinations |
| Repeatability drops at a mean of 136 ms | Reproduced | 137 ms; every reading |
| Two epochs are common to all six comparisons | Partially reproduced | 2 of 64, first epoch only |
| The rises to them start at 90 and 196 ms | Partially reproduced | 4 of 64, first rise only |
| Similarity before 80 ms in four of six comparisons | Not reproduced | main combination |
| No epoch before 80 ms is common to all | Partially reproduced (depends on the seed) | main combination |
| First onsets near 30 and 89 ms by type of comparison | Partially reproduced | 14 of 64 |
| Similarity ends by 263 ms | Reproduced | 1 of 64 |
| M1 and PPC are similar from 30 to 54 ms | Partially reproduced | 15 of 64 |
| M1 and DLPFC differ until 112 ms | Reproduced | 2 of 64 |
| The Hjorth transform does not affect the results | Partially reproduced (depends on the seed) | 3 of 4 results unchanged |
| Only components before 80 ms are specific | Not reproduced | main combination |

The paper leaves several details open, and the claims file lists the readings, 64 combinations in all. Where a claim is judged on
any one of them, the last column says how many give the outcome. An outcome that rests on 1, 2 or 4 of 64 is weak support.

'''+s[j:]
i=s.index("A second open detail is");j=s.index("Checks made on the data:")
s=s[:i]+'''A second open detail is which rules of tesa_compselect ran in the first round of ICA. A reader was asked
and left the claims file as it was, with all the default rules. The Methods and the example script of
TESA fit the pulse rule alone better. Four outcomes depend on it. With the pulse rule alone the sham amplitudes
would be reproduced, similarity before 80 ms and the M1 to DLPFC onset partially reproduced, and the rises
not reproduced. A third is how a channel's kurtosis is measured. With raw kurtosis in place of a z score, the common
epochs, the rises and the end of similarity would not be reproduced. The notebook shows both, and
the outcomes in the table stay on the claims file's readings and the z score.

'''+s[j:]
rep("duplicated\nrecordings; channel names; electrodes at the amplifier's limit.","duplicated\nrecordings; channel names; electrodes at the amplifier's limit; the size of the artifact at each electrode, for\nM1 against PPC and active against sham; each participant's average before and after each round of ICA.")
rep("It takes about 26 minutes","It takes about 40 minutes")
open(R+"README.md","w").write(s)
y=open(R+"entry.yaml").read();assert "runtime_minutes: 26" in y;open(R+"entry.yaml","w").write(y.replace("runtime_minutes: 26","runtime_minutes: 40"))
E
date -u; cp -r executed/freedberg-2020 $TMPDIR/w/executed_prev; time python tools/entry.py all entries/freedberg-2020 2>&1 | tail -20; date -u
```

```
Thu Dec 31 09:48:49 UTC 2026
Installed kernelspec registry-freedberg-2020 in executed/freedberg-2020/.venv/share/jupyter/kernels/registry-freedberg-2020
0 error(s)
pass  reproduce_freedberg_2020.ipynb  (1956 s)

real	32m56.558s
user	108m56.807s
sys	5m5.235s
Thu Dec 31 10:21:47 UTC 2026
```

**Agent**

The full run passed in 33 minutes. Now I'll compare it with the development output the text was written from.

**Agent calls Bash**

```bash
python3 - <<'E'
import json,re,difflib
nb=json.load(open('executed/freedberg-2020/reproduce_freedberg_2020.ipynb'))
new=[]
for c in nb['cells']:
    if c['cell_type']!='code': continue
    new.append(''.join(''.join(o['text']) for o in c.get('outputs',[]) if 'text' in o))
old=re.split(r'^=== \[\d+\].*\n',open('/tmp/claude-1001/w/dev.txt').read(),flags=re.M)[1:]
print(len(new),len(old))
for i,(a,b) in enumerate(zip(old,new)):
    for l in difflib.unified_diff(a.rstrip().split('\n'),b.rstrip().split('\n'),lineterm='',n=0):
        if l[0] in '+-' and l[:3] not in('+++','---'): print(i,l[:260])
E
```

```
30 30
0 -20 participants read, cleaned and compared in 0.0 min
0 +20 participants read, cleaned and compared in 25.0 min
17 -(The test as written keeps no cluster for M1 and DLPFC, so it gives no end there.)
17 +(In the main combination the test as written keeps no cluster for M1 and DLPFC, so it gives no end there.)
29 -notebook time 7 min
29 +notebook time 32 min
```

**Agent**

Every number matches the development run exactly; only timings and one reworded line differ. So the text agrees with the outputs, and I can write the attempt record.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/rec.py <<'E'
import yaml
F="attempts/freedberg-2020-01.yaml";d=yaml.safe_load(open(F));O={o["claim"]:o for o in d["outcomes"]}
Q="The question for the authors (pointwise test, baseline value, Hjorth neighbours, removed channels, cluster size) is in the findings."
def put(c,notes,measured=None,seed=False):
    o=O[c];o["notes"]=notes
    o.pop("measured",None);o.pop("seed_sensitive",None)
    k=list(o.items());new={}
    for a,b in k:
        if a=="notes":
            if seed: new["seed_sensitive"]=True
        if a in("assumed","notes") and measured is not None and "measured" not in new: new["measured"]=measured
        new[a]=b
    O[c].clear();O[c].update(new)
put("fig1-active-amplitude","Reading (a), across channels at one time, gives 13.0 (M1), 12.5 (PPC) and 25.8 uV (DLPFC) with the main readings; the last is 12% above the paper's 23.0. Reading (b), within one channel, gives 12.2, 10.2 and 22.7 uV, where only DLPFC is in tolerance. No choice of O4 and O5 puts all three in tolerance. DLPFC is the largest, as in the paper. With the pulse rule only in round 1 of ICA reading (a) gives 14.9, 13.5 and 28.8 uV, also partially reproduced.",[13.0,12.5,25.8])
put("fig1-sham-lower-amplitude","Sham is below active at every site under every reading. Main reading (a) gives 9.5, 10.9 and 15.9 uV, 11 to 13% below the paper's 10.9, 12.5 and 17.9. In single participants sham is below active in 15 (M1), 11 (PPC) and 18 (DLPFC) of 20. The outcome depends on what round 1 of ICA rejects. With the pulse rule only sham gives 11.0, 12.5 and 17.2 uV, all in tolerance, and the claim would be reproduced. The Methods and TESA's example script support that reading better than the default rules. It does not decide because O5 does not list it, a reader who was asked left O5 as it is, and it was put forward with these amplitudes known. The question for the authors is in the findings.",[9.5,10.9,15.9])
put("fig4-topographies-converge","Mean correlation of the maps over the 15 pairs of conditions is 0.11, 0.03 and 0.05 at 20, 40 and 60 ms, 0.88 at 80 ms, 0.93, 0.92 and 0.93 at 100, 150 and 200 ms, and 0.70 at 300 ms. The cosine of signs gives the same order, and so does every reading of O4 and O5. The group maps before the pulse correlate at 0.48 on average. With the pulse rule only in round 1 of ICA it is reproduced too (0.86 at 80 ms, 0.91 to 0.96 from 100 to 200 ms).")
put("fig5-repeatability-peaks-early","The group curves are largest at 22 ms (M1), 19 ms (PPC) and 19 ms (DLPFC), the same under all five seeds, and at 18 to 22 ms under every reading of O3 to O5. A second peak before 150 ms means that the decay is not monotonic. Without the Hjorth transform the maxima are at 37, 20 and 136 ms. With the pulse rule only in round 1 of ICA the maxima are the same as in the main analysis, and with raw kurtosis they are at 23, 19 and 18 ms.")
put("fig5-repeatability-duration","With clusters sized by summed p-values, none of the 64 combinations gives significance from 15 ms at all three sites. Under the five seeds the number that does is 0, 0, 0, 1 and 0, so the outcome is not reproduced under four and partially reproduced under one. This reflects the wording of the Methods and not an absent effect. In the main combination the first clusters run from 15 to 277, 288 and 399 ms with a smallest p below 1e-14, but the summed p of M1 and DLPFC (0.110 and 0.360) is under the threshold (0.34 and 0.38). With the summed statistic repeatability is significant from 15 ms at every site in 59 of 64, to 334, 346 and 425 ms in the main one (mean 368, 366 to 369 over the seeds), which would be partially reproduced, as DLPFC lasts longer than the paper's 339 ms in every combination. No values are given as measured because two sites have no kept cluster in the main combination. With the pulse rule only in round 1 of ICA, or with raw kurtosis, none of 32 combinations gives it either. "+Q,None,True)
put("fig5-repeatability-drop","The largest fall starts at 129, 146 and 136 ms, a mean of 137 ms, under all five seeds. Reading (a) is in tolerance under all readings of O3 to O5 (128 to 146 ms) and other smoothing (128 to 137 ms). Reading (b), the steepest fall, gives a mean of 155 ms in the main combination. Mean repeatability before the drop is about twice that after it at each site. With the pulse rule only in round 1 of ICA the main combination gives 132 ms and is reproduced too, while leaving removed channels out gives 157 ms and would be partially reproduced.",137.0)
put("fig6-common-epochs","Two of the 64 combinations have an epoch common to all six comparisons, 100 to 134 ms (paired t, same index, Laplacian, channels left out, default rules) and 111 to 137 ms (signed-rank, same index, Laplacian, channels left out, review by eye). Neither has a second epoch, and the main combination has none at all. The support is weak, as the best of 64 is taken with no allowance for the number tried. The outcome is the same under five seeds (2, 3, 3, 3 and 5 combinations), but not always from the same ones. It does not need the review by eye (1 of 32 without it). With raw kurtosis none of 32 has the epoch and it would not be reproduced. With the summed statistic all 64 have the first epoch (100 to 152 ms in the main one) and 2 have one that overlaps 230 to 233 ms. Similarity peaks at 118 to 133 ms in all six. No values are given as measured because no second epoch was found. With the pulse rule only in round 1 of ICA 2 of 32 combinations have the first epoch, also partially reproduced. "+Q)
put("fig6-rise-onsets","Four of the 64 combinations have a first common epoch to measure from and an onset in tolerance. The mean onset before it is 104 to 110 ms under reading (a), 86 to 91 ms under (b) and 84 to 88 ms under (c), against 90. None has a second epoch, so there is no value for the 196 ms onset and none is given as measured. The support is weak. The outcome is the same under five seeds (4, 3, 5, 5 and 5 combinations), but the combination first in the list (t, same index, nearest four, left out, default rules) has it under the first seed only, 91.0 ms under (b), and no common epoch under the others. It does not need the review by eye (3 of 32 without it). With raw kurtosis, and with the pulse rule only in round 1 of ICA, none of 32 has it and it would not be reproduced. With the summed statistic 20 of 64 have both onsets in tolerance, the main one included. "+Q)
put("fig6-early-similarity-by-comparison","In the main combination the number of significant points from 15 to 80 ms is 12 (M1-PPC), 21 (M1-DLPFC), 0 (PPC-DLPFC), 0 (M1 active-sham), 18 (PPC active-sham) and 0 (DLPFC active-sham). M1-DLPFC should have none, and two of the four comparisons that should have some have none. The outcome is the same under five seeds and in 58 of 64 combinations; the other 6 are partially reproduced. With the summed statistic M1-DLPFC (21 ms) and PPC-DLPFC (24 ms) both have significant points, and 4 of 64 combinations give the paper's pattern. Mean similarity is lowest for M1-DLPFC (0.040, others 0.072 to 0.087). The outcome depends on what round 1 of ICA rejects. With the pulse rule only the main combination has 35, 0, 0, 31, 0 and 34 significant points in the same order, and would be partially reproduced. "+Q)
put("fig6-no-common-early-epoch","No time point before 80 ms is significant in all six comparisons. In the main combination at most two are at a time (paper four), with a mean of 0.77 over all time points and 1.31 over those with any (paper two). Over five seeds the first mean is 0.77 to 1.53, the second 1.31 to 2.35 and the maximum 2, 4, 3, 2 and 2, so the outcome is reproduced under the second seed and partially reproduced under the others. Three of 64 combinations are reproduced and 61 partially. With the summed statistic the main one gives means of 1.64 and 2.08 and a maximum of 5. With the pulse rule only in round 1 of ICA the main combination has means of 1.52 and 2.86 and a maximum of 3, also partially reproduced. "+Q,[0.77,2],True)
put("fig6-first-onset-by-comparison-type","In 14 of 64 combinations active-sham comparisons start before active-active ones, the order of Figure 6 and not that of the text. The first of them gives 85.7 ms and 121.0 ms (measured), against 30 and 89. No combination has both means in either order. The outcome is the same under five seeds (9 to 17 combinations), though that first combination has the order only under the first. In the main combination active-active comparisons start at 103 ms on average and active-sham at 109 ms. With the summed statistic 47 of 64 have the figure's order, but the main one does not (active-active 47 ms, active-sham 66 ms). It does not need the review by eye (9 of 32 without it). With the pulse rule only in round 1 of ICA 11 of 32 combinations have the figure's order, also partially reproduced. "+Q,[85.67,121.0])
put("fig6-similarity-decay","One of 64 combinations puts the mean end in tolerance, 273.2 ms (measured), with single ends from 195 to 362 ms. The support is very thin. The main combination gives 203 ms, and in 39 combinations at least one comparison has no kept cluster and so no end. Each of five seeds has 1 to 3 such combinations, but not the same ones; the one measured gives 273.2, none, 270.8, none and none under them. It does not use the review by eye, and none of the 32 combinations with the review is in tolerance. With raw kurtosis none of 32 is, and it would not be reproduced. With the summed statistic the main combination gives 252.0 ms and 35 of 64 are in tolerance. With the pulse rule only in round 1 of ICA 7 of 32 combinations are in tolerance, also reproduced. "+Q,273.17)
put("fig6-m1-ppc-early-similarity","In 15 of 64 combinations a kept M1-PPC cluster overlaps 30 to 54 ms, the first of them from 48 to 231 ms (measured), and none has the paper's bounds. Thirteen of the 15 use the review by eye and two do not, so the outcome does not need it. In the main combination the first cluster is 69 to 233 ms. The outcome is the same under five seeds (12 to 17 combinations; the measured start stays at 48 ms and the end is 164 to 232 ms). With the summed statistic the main one gives 29 to 42 ms. With the pulse rule only in round 1 of ICA 21 of 32 combinations have an overlapping cluster, also partially reproduced. "+Q,[48,231])
put("fig6-m1-dlpfc-dissimilar-until-112","In 2 of 64 combinations the first M1-DLPFC cluster starts within tolerance of 112 ms, at 108 (measured, the first of them) and 101 ms, against a lower limit of 100.8. Both use a rank test and leave removed channels out. The support is thin. The main combination starts at 60 ms, with and without the summed statistic, because pointwise p is below 0.05 from 60 to 81 ms. The outcome is the same under five seeds (2, 1, 4, 6 and 1 combinations), and the measured one starts at 108, 69, 108 and 108 ms and has no cluster under the last. PPC-DLPFC starts at 181 and 99 ms in the two, so the data do not say whether the number belongs to it. It does not need the review by eye (1 of 32 without it), and with raw kurtosis 8 of 32 have it. The outcome depends on what round 1 of ICA rejects. With the pulse rule only none of 32 combinations starts within tolerance, and it would be partially reproduced. "+Q,108)
put("hjorth-does-not-change-results","Three of the four claims this one depends on have the same outcome with and without the transform, under both readings of O3. The one that changes is fig6-early-similarity-by-comparison, not reproduced with it and partially reproduced without. Under the five seeds the outcome is partially, partially, partially, partially and fully reproduced, for both readings of O3. The summed statistic gives 3 of 4 with the nearest four neighbours and 2 of 4 with the Laplacian. With the pulse rule only in round 1 of ICA three of the four agree with the nearest four neighbours, also partially reproduced, and all four with the Laplacian. "+Q,None,True)
put("early-components-site-specific","In the main combination no time point is significant in all six comparisons, before or after 80 ms, so the shared later epoch is missing. The outcome is the same under five seeds and in 60 of 64 combinations. It reflects the wording of the Methods, whose summed p-values drop the strongest clusters. With the summed statistic there are none before 80 ms and 51 ms after, which would be reproduced, as in 61 of 64. Mean similarity is 0.071 from 15 to 80 ms, 0.168 from 81 to 160 ms and 0.033 from 261 to 400 ms. With the pulse rule only in round 1 of ICA the main combination has no common time point either, also not reproduced. With the summed statistic that reading has 16 ms before 80 ms common to all six, and 31 of its 32 combinations have some, against the paper's conclusion. "+Q)
SIM=[c for c in O if c.startswith("fig5") or c.startswith("fig6") or c in("early-components-site-specific",)]
for c,o in O.items():
    dv=[]
    for x in o["deviations"]:
        if x.startswith("Channels are removed on a kurtosis z score"):
            x='It is assumed that channels are removed on a kurtosis z score above 5, as EEGLAB computes it. The paper says "a full-epoch kurtosis measurement of 5" (Methods, Data preprocessing). The z score removes 1.12 channels per recording, 0 to 4, near the paper\'s one, 0 to 3, and raw kurtosis would remove up to 22.'
            if c in SIM: x+=" Raw kurtosis is run as a variant with the default rules, under the first of the five seeds only, and does not decide."
        elif x.startswith("The paper's author rejected the components of round 2 by eye"):
            x+=" It was made on an earlier version of the ICA that held components of rounding noise. Its 185 entries were matched by map and time course to the corrected components and not judged again. 137 are left; 47 were rounding noise and one has no single counterpart."
        elif x.startswith("The end of significance"): pass
        dv.append(x)
    o["deviations"]=dv
f=d["findings"]
def sub(i,a,b):
    assert f[i]["statement"].count(a)==1,(i,a);f[i]["statement"]=f[i]["statement"].replace(a,b)
sub(5,"and with the summed statistic all 64 start at 15 ms at each site","and with the summed statistic 59 of 64 start at 15 ms at each site")
sub(6,"The sham amplitudes match the paper only then, while the M1 to DLPFC onset no longer does.","The sham amplitudes match the paper only then, while the M1 to DLPFC onset no longer does. With raw kurtosis in place of a z score three outcomes that rest on few combinations would be lost.")
sub(8,"it drops the clusters that start at 15 ms at all three sites in the main combination, which Figure 5 shows as significant.","it drops the clusters that start at 15 ms at two of the three sites (M1 and DLPFC) in the main combination, which Figure 5 shows as significant.")
sub(9,"15 of 64 combinations","14 of 64 combinations")
V=[
("fig1-active-amplitude","partially_reproduced","Main reading (a) gives 13.0, 12.4 and 25.9 uV against 13.9, 12.9 and 23.0. M1 and PPC are within 10%; DLPFC is too high. No O4/O5 reading gets all three (cell 14).","No change of outcome. The values are now 13.0, 12.5 and 25.8 uV after the correction of the ICA (see fig6-common-epochs). The largest scalp range of each participant's average before ICA, after round 1 and after round 2 is printed and drawn, as asked in part C. Active DLPFC stays large in some participants (119 uV from 15 to 80 ms in sub-15), so artifact may remain."),
("fig1-sham-lower-amplitude","partially_reproduced","Sham is below active at every site in every reading. The main values, 9.4, 10.7 and 15.9 uV, are all below tolerance (cell 16). All three fit only under the pulse-only ICA reading, which does not decide.","No change of outcome; the values are now 9.5, 10.9 and 15.9 uV. (Problem 3) The conclusion, the notes, the summary and the README now say that this outcome depends on what round 1 of ICA rejects. The same question had been put to a reader, who left O5 as it is, so it was not asked again. (Part C, labels) The artifact at each electrode is now printed by condition. It is smaller for sham than for active in 19, 17 and 20 of 20 participants (M1, PPC, DLPFC)."),
("fig4-topographies-converge","reproduced","Mean map correlation is 0.06, 0.00 and 0.04 at 20, 40 and 60 ms, 0.87 at 80 ms, and 0.92 to 0.93 at 100 to 200 ms. All readings agree (cell 18). The measure is the claims file's assumption.","No change of outcome. The values are now 0.11, 0.03 and 0.05, then 0.88, then 0.92 to 0.93."),
("fig5-repeatability-peaks-early","reproduced","Maxima are at 22, 20 and 19 ms. All 8 O3 to O5 readings and all five seeds agree (cell 20).","No change of outcome. The maxima are now at 22, 19 and 19 ms."),
("fig5-repeatability-duration","not_reproduced","As written, M1 and DLPFC keep no cluster and PPC starts at 244 ms; 64 of 64 combinations fail (cell 22). The summed-statistic variant starts at 15 ms at all sites, ending at 334, 289 and 425 ms, which would be partial. (Problem 2) The \"not reproduced\" results for this claim and early-components-site-specific reflect the wording of the Methods, not absent effects. (Problem 7) Cell 11's text is stale; it says 0.091 against 0.35 needed, and cells 10 and 22 print 0.097 against 0.32.","No change of outcome, which is now marked as sensitive to the seed, since one of the five gives one combination that would be partially reproduced. The conclusion says that it comes from the wording of the test and not from an absent effect. The text of the cluster test cell and every other number were rewritten from the new run. They had gone stale because the results changed between processors (see fig6-common-epochs)."),
("fig5-repeatability-drop","reproduced","Reading (a) gives 129, 146 and 135 ms, mean 136.7, and holds in all 8 O3 to O5 readings (cell 24). It rests on the claims file's own search window. (Problem 6) drop takes its \"end of significance\" from the non-deciding summed statistic. This is disclosed, and the paper's own ends give the same outcomes.","No change of outcome. The mean is now 137.0 ms. The conclusion now also says where the end of significance comes from and that the paper's own ends agree. (Problem 3) With the corrected ICA the pulse rule only gives 132 ms in the main combination, so this claim no longer changes under that reading, except that leaving channels out gives 157 ms."),
("fig6-common-epochs","partially_reproduced","Very weak. The main combination has no common epoch. One of 64 has one, at 97 to 138 ms, overlapping 126 to 152 (cell 26). (Problem 1) 44 of the 185 entries of the review by eye (24%) were \"not found again\", so those components kept their rule label. The prose in cell 4 does not mention this. At the first seed, every combination giving \"partial\" for fig6-common-epochs, fig6-rise-onsets and fig6-m1-ppc-early-similarity uses this reading; without it, all three would be not_reproduced. (Problem 4) Best-of-64 selection has no allowance for multiplicity; these outcomes need the counts beside them.","The cause of problem 1 was an error in the ICA. Its covariance was summed in single precision, whose rounding error is the size of the cut-off for the rank, so round 2 held up to five components of noise per recording, and their number changed with the processor. The covariance is now summed in double precision, and the notebook prints the gap in the eigenvalues and that round 2 has the expected number of components in all recordings. Each of the 185 entries was matched to the corrected components by map and time course and not judged again, as the results were known. 47 were rounding noise of about 0.01 uV, whose rejection had no effect, one has no single counterpart, and all of the other 137 are found and applied. The outcome is unchanged and no longer needs the review by eye (2 of 64 combinations, 1 of 32 without it). A table gives every claim with each reading of O5 alone. Counts now stand beside the outcomes in the conclusions, the summary, the README and the notes, and the text says the support is weak. The maps, time courses and spectra of the reviewed components are shown. The review preceded any similarity; the author's transcript shows the order. The removed channels are listed by recording, and all six electrodes at the amplifier's limit are among them."),
("fig6-rise-onsets","partially_reproduced","Very weak. The same single combination gives a first onset of 85.3 ms, within 90 +- 14. There is no second epoch (cell 28).","No change of outcome. With the corrected ICA 4 of 64 combinations give it, 3 of them without the review by eye, and all five seeds give the outcome, so it is no longer marked as sensitive to the seed. The text says the support is weak and that raw kurtosis, or the pulse rule only in round 1, would lose it."),
("fig6-early-similarity-by-comparison","not_reproduced","Significant ms in the main combination are 12, 0, 0, 0, 17, 0. The two named comparisons are absent, but so are two of the other four (cell 30). All five seeds agree on the outcome.","No change of outcome. With the corrected ICA the counts are 12, 21, 0, 0, 18 and 0, so M1-DLPFC now has early points as well. (Problem 3) The text says that the outcome depends on what round 1 of ICA rejects. With the pulse rule only it would now be partially reproduced."),
("fig6-no-common-early-epoch","partially_reproduced","No time point has all six. The maximum is 1 and the mean 0.44 (or 1.0), against 4 and 2 (cell 32).","No change of outcome. The maximum is now 2 and the mean 0.77 (or 1.31). One of the five seeds gives reproduced, so the outcome is now marked as sensitive to the seed. (Problem 3) With the corrected ICA the pulse rule only gives partially reproduced too."),
("fig6-first-onset-by-comparison-type","partially_reproduced","Weak. 13 of 64 combinations have active-sham earlier than active-active; none has both means in tolerance. The main combination has no onset for two comparisons (cell 34).","No change of outcome. It is now 14 of 64, and the main combination has all six onsets, in the other order (103 ms active-active, 109 ms active-sham). The count stands beside the outcome."),
("fig6-similarity-decay","reproduced","Weak. Means are 264 and 266 ms in 2 of 64 combinations (cell 36). The combination shown passes under only one of five seeds, and its ends run from 205 to 324 ms.","No change of outcome. It is now 1 of 64, at 273 ms with ends from 195 to 362 ms, in tolerance under two of the five seeds. The text calls the support very thin. (Problem 8) Similarity is now also run with channels removed on raw kurtosis. That reading would lose this outcome, fig6-common-epochs and fig6-rise-onsets and no other, so the choice does bear on these three."),
("fig6-m1-ppc-early-similarity","partially_reproduced","Weak. 8 of 64 combinations have a first cluster overlapping 30 to 54 ms, e.g. 48 to 232. The main combination starts at 69 ms (cell 38).","No change of outcome. It is now 15 of 64, of which 2 do not use the review by eye, so the outcome no longer needs it (Problem 1). (Part C, labels) The artifact of PPC pulses is centred further back than that of M1 pulses in 20 of 20 participants for active and 15 of 20 for sham, which fits the labels."),
("fig6-m1-dlpfc-dissimilar-until-112","reproduced","Weak. 6 of 64 combinations start at 101 to 108 ms, against a lower limit of 100.8 (cell 40). The main combination keeps no cluster. Its pointwise effect starts at 59 ms, and the summed statistic keeps that cluster. (Problem 5) judge.m1_dlpfc gives \"partial\" when there is no cluster at all. The criterion's partial case presumes a start outside tolerance.","judge.m1_dlpfc now gives not reproduced when there is no cluster. The outcome is unchanged, on 2 of 64 combinations (101 and 108 ms). The main combination now keeps the early cluster and starts at 60 ms, so it is not reproduced on its own. (Problem 3) The text says that the outcome depends on what round 1 of ICA rejects."),
("hjorth-does-not-change-results","partially_reproduced","2 of 4 outcomes match with and without the transform, for both O3 readings (cell 42).","No change of outcome. With the corrected ICA it is 3 of 4 for both readings of O3. It stays marked as sensitive to the seed."),
("early-components-site-specific","not_reproduced","The main combination has no point common to all six, early or late (cell 44). The summed-statistic variant would give reproduced (43 late ms, 0 early). (Problem 3) With the summed statistic, 30 of 32 combinations of the pulse-only reading then have a point before 80 ms common to all six.","No change of outcome. The conclusion says that it reflects the wording of the test and not an absent effect. The summed statistic now gives 51 late ms and 0 early, and 31 of 32 combinations of the pulse-only reading have an early common point. (Problem 9) The docstring now agrees with the claims file on differences of exactly 0 and says how the code departs from it. The notebook counts them over all draws of the first seed, 330 of 1.9e11."),
]
assert [v[0] for v in V]==[o["claim"] for o in d["outcomes"]] and all(O[v[0]]["outcome"]==v[1] for v in V)
d["verifications"]=[dict(date="2026-12-31",kind="agent",by="Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)",
 reviewed="The first executed notebook with the conclusion cells and the summary removed, the helper modules and the claims file, with the paper's full text. The verifier checked helpers on synthetic data and the TESA rules at the cited commit. It did not download the dataset or re-run the notebook, and judged the figures from their printed values. Its cell numbers are those of the handover. Its report is transcripts/freedberg-2020/verifier-1-report.md.",
 results=[dict(claim=c,agrees=True,outcome=o,reason=r,response=s) for c,o,r,s in V])]
yaml.safe_dump(d,open(F,"w"),sort_keys=False,allow_unicode=True,width=105)
t=open(F).read();print([x for x in ("—","–"," rather") if x in t],len(t))
E
python3 $TMPDIR/w/rec.py && python tools/entry.py check entries/freedberg-2020; git diff --stat; git diff attempts | head -60
```

```
[] 75418
0 error(s)
 attempts/freedberg-2020-01.yaml                    | 1272 ++++++++++++--------
 entries/freedberg-2020/README.md                   |   53 +-
 entries/freedberg-2020/entry.yaml                  |    2 +-
 entries/freedberg-2020/judge.py                    |    4 +-
 .../freedberg-2020/reproduce_freedberg_2020.ipynb  |  464 +++++--
 entries/freedberg-2020/tep.py                      |  203 ++--
 6 files changed, 1251 insertions(+), 747 deletions(-)
diff --git a/attempts/freedberg-2020-01.yaml b/attempts/freedberg-2020-01.yaml
index 88c0d905..a8c3bdd7 100644
--- a/attempts/freedberg-2020-01.yaml
+++ b/attempts/freedberg-2020-01.yaml
@@ -21,9 +21,9 @@ provenance:
     platform: GitHub Actions
     url: https://github.com/encorescience/encore-registry/actions/runs/52892125640
 inputs:
-- what: The default rules and thresholds of tesa_compselect and the defaults of tesa_interpdata, the TESA
-    functions the paper names or uses, rewritten in Python. Its example script (example_script_from_manual.m)
-    was read for what each round of ICA rejects.
[... 49 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import yaml
F="attempts/freedberg-2020-01.yaml";d=yaml.safe_load(open(F))
R={r["claim"]:r for r in d["verifications"][0]["results"]}
def sub(c,k,a,b):
    assert R[c][k].count(a)==1,(c,a);R[c][k]=R[c][k].replace(a,b)
sub("fig6-similarity-decay","response","That reading would lose this outcome, fig6-common-epochs and fig6-rise-onsets and no other, so the choice does bear on these three.","That reading would lose this outcome, fig6-common-epochs and fig6-rise-onsets, so the choice does bear on these three. The other nine outcomes it was run for stay the same. It was not run for the amplitudes, the maps and the Hjorth claim.")
R["fig6-similarity-decay"]["reason"]+=" (Problem 8) The kurtosis rule is an assumption, stated and reasonable. Similarity was not run under raw kurtosis."
P3=" (Problem 3) The Methods say round 1 removed \"large pulse-related artifacts\" and round 2 the small ones left. Under the reading with the pulse rule only in round 1 this claim becomes %s. Not letting it decide is defensible, but the write-up should say that this outcome depends on it."
for c,o in (("fig1-sham-lower-amplitude","reproduced"),("fig5-repeatability-drop","partial"),("fig6-early-similarity-by-comparison","reproduced"),("fig6-no-common-early-epoch","reproduced"),("fig6-m1-dlpfc-dissimilar-until-112","partial")): R[c]["reason"]+=P3%o
R["early-components-site-specific"]["reason"]+=" (Problem 9) The tep.py docstring says a zero difference counts as a decrease, while the claims file says 0. None occurred in the draws checked."
o=d["outcomes"][0];assert o["claim"]=="fig1-active-amplitude" and "assumed" not in o
n={}
for k,v in o.items():
    if k=="notes": n["assumed"]=True
    n[k]=v
d["outcomes"][0]=n
yaml.safe_dump(d,open(F,"w"),sort_keys=False,allow_unicode=True,width=105)
print([(x["claim"],x["outcome"],x.get("assumed"),x.get("seed_sensitive")) for x in d["outcomes"]])
E
python tools/entry.py all entries/freedberg-2020 | tail -4; python tools/entry.py handover entries/freedberg-2020 | tail -3; git diff --stat -- claims questions; git status --short | grep -v '^??'; date -u
```

```
[('fig1-active-amplitude', 'partially_reproduced', True, None), ('fig1-sham-lower-amplitude', 'partially_reproduced', True, None), ('fig4-topographies-converge', 'reproduced', True, None), ('fig5-repeatability-peaks-early', 'reproduced', None, None), ('fig5-repeatability-duration', 'not_reproduced', None, True), ('fig5-repeatability-drop', 'reproduced', True, None), ('fig6-common-epochs', 'partially_reproduced', True, None), ('fig6-rise-onsets', 'partially_reproduced', True, None), ('fig6-early-similarity-by-comparison', 'not_reproduced', True, None), ('fig6-no-common-early-epoch', 'partially_reproduced', True, True), ('fig6-first-onset-by-comparison-type', 'partially_reproduced', True, None), ('fig6-similarity-decay', 'reproduced', True, None), ('fig6-m1-ppc-early-similarity', 'partially_reproduced', True, None), ('fig6-m1-dlpfc-dissimilar-until-112', 'reproduced', True, None), ('hjorth-does-not-change-results', 'partially_reproduced', True, True), ('early-components-site-specific', 'not_reproduced', True, None)]
0 error(s)
pass  reproduce_freedberg_2020.ipynb  (1956 s, reused)
reused the executed copies of 2026-12-31 10:21 UTC: nothing the run reads has changed since (hash 670ee4a50ab9). Nothing was executed and no environment was built; --fresh runs it again.
wrote executed/freedberg-2020/handover
 M attempts/freedberg-2020-01.yaml
 M entries/freedberg-2020/README.md
 M entries/freedberg-2020/entry.yaml
 M entries/freedberg-2020/judge.py
 M entries/freedberg-2020/reproduce_freedberg_2020.ipynb
 M entries/freedberg-2020/tep.py
Thu Dec 31 10:24:57 UTC 2026
```

**Agent**

# Round 1 revision: freedberg-2020-01

**No outcome changed: 5 reproduced, 8 partially reproduced, 3 not reproduced, none blocked.** The verifier agreed with all 16. The full run passed in 33 minutes, `check` gives 0 errors, and I committed nothing.

## The main correction
The 44 lost review-by-eye entries came from a bug in my ICA code. The covariance was summed in single precision, so round 2 kept up to five components of rounding noise per recording. How many it kept depended on the processor, which is also why the text had gone stale.

- **Fix:** it is now summed in double precision, and round 2 has the expected number of components in every recording.
- **Stability:** I re-ran four participants with a different processor setting. No combination changed its outcome in the nine claims checked.
- **Review by eye:** I matched its 185 entries to the corrected components by map and time course, without judging them again.
    - 137 are found and applied.
    - 47 were rounding noise.
    - One had no single counterpart and was dropped.
- **Effect:** no outcome depends on the review by eye any more; the verifier found three that did.

## What else changed
- **Seed sensitivity:** `fig5-repeatability-duration` and `fig6-no-common-early-epoch` are now marked as depending on the random seed. `fig6-rise-onsets` no longer is, and `hjorth-does-not-change-results` still is.
- **Weak support:** the number of passing combinations now stands beside each such outcome. Four rest on very few of the 64:

| Claim | Combinations |
|---|---|
| `fig6-similarity-decay` | 1 |
| `fig6-common-epochs` | 2 |
| `fig6-m1-dlpfc-dissimilar-until-112` | 2 |
| `fig6-rise-onsets` | 4 |

- **Round 1 of ICA:** the text now names the outcomes that depend on which components round 1 rejects. After the fix there are four, not the verifier's five:
    - `fig1-sham-lower-amplitude` would be reproduced.
    - `fig6-early-similarity-by-comparison` and `fig6-m1-dlpfc-dissimilar-until-112` would be partially reproduced.
    - `fig6-rise-onsets` would not be reproduced.
- **Raw kurtosis:** I ran the similarity analysis with this reading. It would lose `fig6-common-epochs`, `fig6-rise-onsets` and `fig6-similarity-decay`, so this choice matters more than the verifier thought.
- **Smaller fixes:**
    - A combination with no M1-DLPFC cluster now counts as not reproduced.
    - The note on zero differences is corrected.
    - `fig1-active-amplitude` is marked as resting on an assumption.
- **Outputs added for the verifier:**
    - channels removed in each recording
    - artifact size at each electrode, which fits the M1/PPC and active/sham labels
    - each participant's average before and after each ICA round
    - maps, time courses and spectra of the reviewed components

## Not done
- **Summed p-values still decide:** the claims file requires that test, so the usual summed statistic stays a variant.
- **No new reader question:** the verifier's point about round 1 had already been put to a reader, who left the claims file as it is.
- **Raw kurtosis is incomplete:** it was not run for the amplitudes, the maps or the Hjorth claim.
- **Matching is not in the notebook:** I matched the old review entries to the new components while preparing. The notebook says so and shows the result.

## End of run

65 turns, 130 minutes, $5.07 at API prices, result: success.
