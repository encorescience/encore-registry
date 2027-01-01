# lerousseau-2022 · verifier-2 · run 53119340542

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
find . -type f -size +0 | grep -v '/\.' | head -50 | xargs ls -la; cat round-1-report.md; cat README.md
```

```
-rw-r--r-- 1 runner runner    8654 Jan  1 10:12 ./README.md
-rw-r--r-- 1 runner runner   91198 Jan  1 10:12 ./lerousseau-2022-01.yaml
-rw-r--r-- 1 runner runner   58266 Jan  1 10:12 ./lerousseau-2022.yaml
-rw-r--r-- 1 runner runner   12347 Jan  1 10:12 ./mcd.py
-rw-r--r-- 1 runner runner   20137 Jan  1 10:12 ./meg_io.py
-rw-r--r-- 1 runner runner   26608 Jan  1 10:12 ./meg_stats.py
-rw-r--r-- 1 runner runner 2595397 Jan  1 10:26 ./paper/10.1038-s41467-022-29687-6.supp-41467_2022_29687_MOESM1_ESM.pdf
-rw-r--r-- 1 runner runner 3633900 Jan  1 10:26 ./paper/10.1038-s41467-022-29687-6.supp-41467_2022_29687_MOESM2_ESM.pdf
-rw-r--r-- 1 runner runner 1478471 Jan  1 10:26 ./paper/10.1038-s41467-022-29687-6.supp-41467_2022_29687_MOESM3_ESM.pdf
-rw-r--r-- 1 runner runner   75368 Jan  1 10:26 ./paper/10.1038-s41467-022-29687-6.txt
-rw-r--r-- 1 runner runner 1449181 Jan  1 10:12 ./reproduce_lerousseau_2022.ipynb
-rw-r--r-- 1 runner runner   12252 Jan  1 10:12 ./round-1-report.md
# Verifier report, round 1: Pesnot Lerousseau et al. 2022, ds003922 v1.0.1

**Rule used for the TRF claims.** I judged each claim on the notebook's stated base, with R7 free, as the criteria say ("under one reading of R7"). Where another reading would change the outcome, I say so.

## A. Outcomes

| Claim | Outcome | Reason |
|---|---|---|
[... 159 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 48000 lerousseau-2022-01.yaml
```

```
<persisted-output>
Output too large (46.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/89a436d2-a98a-405e-9373-15d73c065f1c/tool-results/bcv9n9b54.txt

Preview (first 2KB):
schema_version: 3
id: lerousseau-2022-01
datasets:
- archive: openneuro
  id: ds003922
  version: 1.0.1
  doi: 10.18112/openneuro.ds003922.v1.0.1
  relation: primary
paper: doi:10.1038/s41467-022-29687-6
date: '2027-01-01'
entry: lerousseau-2022
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 35 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +48001 lerousseau-2022-01.yaml
```

```
<persisted-output>
Output too large (42.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/89a436d2-a98a-405e-9373-15d73c065f1c/tool-results/bj61gn8du.txt

Preview (first 2KB):
e variance, at most two for the heartbeat and two for blinks), since the paper gives neither
    the sensors nor the components it removed. The channel named EOG063 is used as the heartbeat and
    EOG062 as the eye channel, which is what they hold. In four participants the blink removal is doubtful
    (Cb140229, Al150424, Mk150295 and Mp150285), and variants leave them out.
  - Two participants have fewer trials than the paper states, and one block deposited twice is used
    once.
  - The settings of the temporal response function are assumed, because the paper leaves them open.
    The base has lags of 0 to 500 ms (the paper's range is not given), a ridge penalty chosen inside
    the training folds, signals z-scored, evoked responses of each participant and sequence from 0 to
    1000 ms, and the cluster test over the 78 folds. Every other reading is shown, changed one at a
    time, with the penalty fixed at the value most folds chose in that task.
  - The published time constants of Table 1 are used; the refitted ones are a variant.
  assumed: true
- claim: fig4b-causality-no-mcdlag
  outcome: not_reproduced
  notebook: reproduce_lerousseau_2022.ipynb
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 30000 lerousseau-2022.yaml
```

```
# Claims for Pesnot Lerousseau, Parise, Ernst & van Wassenhove (2022), "Multisensory correlation
# computations in the human brain identified by a time-resolved encoding model", Nature
# Communications, doi:10.1038/s41467-022-29687-6, on OPENNEURO:ds003922.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-31,
# protocol as stated in docs/protocol.md (version pilot-20).
#
# TEXT READ. The version of record as served by PubMed Central (PMC9072402, JATS), in
# paper/10.1038-s41467-022-29687-6.txt (main text, legends, Methods, Table 1), and three PDFs, the
# Supplementary Information (14 pages, Supplementary Figures 1 to 9, Supplementary Tables 1 and 2),
# the Peer Review File (29 pages) and the Reporting Summary. No PDF of the article was supplied, so
# main Figures 2 to 4 were read from their legends only; the authors' replies in the Peer Review
# File show Figure 3A and the bar plots of Figure 4B. "Peer Review File" below cites those replies.
# Not in the supplement: Supplementary Table 3, which the Results cite for individual values of the
# clusters, and the source data file that the Data availability statement says comes with the paper.
# No claim rests on either.
#
# CODE. The paper says its custom codes are deposited in the OpenNeuro dataset itself (Data
# availability) and names no other repository. They are among the dataset's files, which a reader
# does not open, so NO CODE WAS READ. They may settle details called open below. The author should
# read them first and say what they fix; where they disagree with the Methods, the Methods come
[... 456 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +30001 lerousseau-2022.yaml
```

```
ty in the first cluster predicts the participant's response in the causality
    task, and this relation differs between tasks (significant interaction of activity and task).
  source: Results, second section, paragraph 5; Figure 3C
  quote: Given the significant interaction (β = −0.32 ± 0.159 pT, p < 0.05), we looked at the main effect of
    evoked activity in both tasks. We found that the evoked activity in this cluster could predict single-trial
    responses in the causal inference task (β = 195 ± 128 fT, p < 0.05)
  statistics:
  - about: interaction of evoked activity and task
    test: single-trial logistic regression (mixed model)
    statistic: β = −0.32 ± 0.159 pT
    p: 0.05
    p_relation: "<"
    n: 13 participants
  - about: evoked activity, causality judgment blocks
    test: single-trial logistic regression (mixed model)
    statistic: β = 195 ± 128 fT
    p: 0.05
    p_relation: "<"
    n: 13 participants
  criterion: Generalized linear mixed model, logistic link, of the single-trial response ("same cause" in
[... 434 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/d.py <<'E'
import json,sys
nb=json.load(open('reproduce_lerousseau_2022.ipynb'))
for i,c in enumerate(nb['cells']):
    print(f"\n##### CELL {i} {c['cell_type']}")
    print(''.join(c['source']))
    for o in c.get('outputs',[]):
        if o['output_type']=='stream': print('--- OUT',o['name']);print(''.join(o['text']))
        elif 'data' in o:
            print('--- OUT', list(o['data'])); print(''.join(o['data'].get('text/plain',[])))
        else: print('ERR',o)
E
python3 -I $TMPDIR/d.py > $TMPDIR/nb.txt; wc $TMPDIR/nb.txt; grep -n '##### CELL' $TMPDIR/nb.txt | tr '\n' ' '
```

```
2822  40446 256515 /tmp/claude-1001/nb.txt
2:##### CELL 0 markdown 54:##### CELL 1 code 95:##### CELL 2 code 147:##### CELL 3 markdown 154:##### CELL 4 code 233:##### CELL 5 code 269:##### CELL 6 markdown 272:##### CELL 7 code 309:##### CELL 8 markdown 314:##### CELL 9 code 334:##### CELL 10 code 352:##### CELL 11 code 389:##### CELL 12 code 406:##### CELL 13 code 436:##### CELL 14 code 444:##### CELL 15 code 468:##### CELL 16 code 486:##### CELL 17 code 499:##### CELL 18 code 522:##### CELL 19 markdown 527:##### CELL 20 code 548:##### CELL 21 markdown 551:##### CELL 22 markdown 556:##### CELL 23 code 664:##### CELL 24 markdown 667:##### CELL 25 markdown 676:##### CELL 26 code 719:##### CELL 27 markdown 722:##### CELL 28 markdown 725:##### CELL 29 markdown 730:##### CELL 30 code 756:##### CELL 31 markdown 759:##### CELL 32 markdown 764:##### CELL 33 code 793:##### CELL 34 markdown 796:##### CELL 35 markdown 801:##### CELL 36 code 816:##### CELL 37 markdown 819:##### CELL 38 markdown 824:##### CELL 39 code 859:##### CELL 40 markdown 866:##### CELL 41 code 1020:##### CELL 42 code 1045:##### CELL 43 markdown 1048:##### CELL 44 markdown 1053:##### CELL 45 code 1144:##### CELL 46 markdown 1147:##### CELL 47 markdown 1150:##### CELL 48 code 1188:##### CELL 49 markdown 1195:##### CELL 50 code 1313:##### CELL 51 markdown 1316:##### CELL 52 markdown 1327:##### CELL 53 code 1500:##### CELL 54 markdown 1503:##### CELL 55 markdown 1506:##### CELL 56 markdown 1509:##### CELL 57 markdown 1512:##### CELL 58 markdown 1519:##### CELL 59 code 1594:##### CELL 60 markdown 1597:##### CELL 61 markdown 1600:##### CELL 62 markdown 1605:##### CELL 63 code 1665:##### CELL 64 markdown 1668:##### CELL 65 markdown 1673:##### CELL 66 code 1719:##### CELL 67 markdown 1722:##### CELL 68 markdown 1727:##### CELL 69 code 1781:##### CELL 70 markdown 1784:##### CELL 71 markdown 1801:##### CELL 72 code 1894:##### CELL 73 markdown 1899:##### CELL 74 code 1947:##### CELL 75 markdown 1950:##### CELL 76 ma
[... 1 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "lerousseau-2022-01.yaml",
 "allow_large": true
}
```

```
1	schema_version: 3
2	id: lerousseau-2022-01
3	datasets:
4	- archive: openneuro
5	  id: ds003922
6	  version: 1.0.1
7	  doi: 10.18112/openneuro.ds003922.v1.0.1
8	  relation: primary
9	paper: doi:10.1038/s41467-022-29687-6
10	date: '2027-01-01'
11	entry: lerousseau-2022
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 1315 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt",
 "limit": 1150,
 "allow_large": true
}
```

```
1	
2	##### CELL 0 markdown
3	# Pesnot Lerousseau et al. (2022) from OpenNeuro ds003922
4	
5	Tests the claims of Pesnot Lerousseau, Parise, Ernst and van Wassenhove (2022), "Multisensory correlation computations in the human brain identified by a time-resolved encoding model", Nature Communications, [doi:10.1038/s41467-022-29687-6](https://doi.org/10.1038/s41467-022-29687-6).
6	
7	Dataset: OpenNeuro ds003922, snapshot 1.0.1, [doi:10.18112/openneuro.ds003922.v1.0.1](https://doi.org/10.18112/openneuro.ds003922.v1.0.1). It is the latest snapshot and the one whose README gives the paper. Snapshot 1.0.0 differs only in the source data tables, README, CHANGES and dataset description. Every file is read by its version in this snapshot and kept in memory; the next cell prints the identifiers of the tables used, and the identifiers of two recordings are printed with the duplicate found below.
8	
9	The claims file was written from the version of record as served by PubMed Central (PMC9072402), the Supplementary Information, the Peer Review File and the Reporting Summary. No code was available.
10	
11	Thirteen people saw and heard the same six sequences of five sounds and five flashes and judged whether the two streams had a common cause (causality judgment, CJ) or which came first (temporal order judgment, TOJ). The Multisensory Correlation Detector (MCD) turns each sequence into a correlation signal (MCD_CORR) and a lag signal (MCD_LAG).
12	
13	| Claim | Status |
14	|---|---|
15	| `judgments-weakly-correlated` | tested |
16	| `fig2b-mcdcorr-predicts-causality` | tested |
17	| `fig2c-mcdlag-predicts-order` | tested |
18	| `corr-better-predictor-than-lag` | tested |
19	| `table1-time-constants` | tested |
20	| `suppfig2-rt-faster-causality` | tested |
[... 1130 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt",
 "offset": 1151,
 "limit": 1700,
 "allow_large": true
}
```

```
1151	# Single-trial activity in the clusters, for every reading of sensors, measure and removal of the unisensory part
1152	LATE = {s: G.pick_cluster(CL["P1", 0], s, 1475, 1800) for s in ("left", "right")}
1153	LATE_LOW = {s: G.pick_cluster(CLl, s, 1475, 1800) for s in ("left", "right")}
1154	CS = {("first", "1-40"): FIRST_CL, ("late", "1-40"): LATE, ("first", "low"): FIRST_LOW, ("late", "low"): LATE_LOW}
1155	SIDES = {"both": ("left", "right"), "left": ("left",), "right": ("right",)}
1156	MEAS = ("rms_time", "rms_all", "signed")
1157	rows, FING, SENS = [], [], []
1158	for i, s in enumerate(SUBS):
1159	    m = data[i][0]
1160	    for band, rem in (("1-40", True), ("1-40", False), ("low", True)):
1161	        x, j = G.clean_trials(data, E if band == "1-40" else LOW, i, remove=rem, low=None if band == "1-40" else lows)
1162	        d = m.iloc[j][["sub", "run", "task", "seq", "row"]].copy(); d["band"], d["rem"] = band, rem
1163	        for w in ("first", "late"):
1164	            for sd, ss in SIDES.items():
1165	                cs = [CS[w, band][q] for q in ss if CS[w, band][q] is not None]
1166	                for me in MEAS: d[f"{w}|{sd}|{me}"] = G.activity(x, cs, me) if cs else np.nan
1167	        rows.append(d)
1168	        if band == "1-40":
1169	            f = np.where(d.row >= 0, beh.y.values[d.row], -1)          # index finger: same cause in CJ, sound leading in TOJ
1170	            idx = np.where(d.task == 0, f == 1, f == 0)
[... 1653 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/t.py <<'E'
import json,base64,os
nb=json.load(open('reproduce_lerousseau_2022.ipynb'))
d=os.environ['TMPDIR']
for i,c in enumerate(nb['cells']):
    m=c['metadata'].get('tags') or c['metadata']
    if m: print(i,c.get('id'),m)
    for k,o in enumerate(c.get('outputs',[])):
        if 'image/png' in o.get('data',{}): open(f'{d}/c{i}.png','wb').write(base64.b64decode(''.join(o['data']['image/png'])))
E
python3 -I $TMPDIR/t.py; ls $TMPDIR; grep -n "output:" lerousseau-2022-01.yaml | awk '{print $3}' | sort | uniq -c | head -60; ls docs 2>/dev/null; python3 -c "import numpy,scipy,mne,yaml"
```

```
Exit code 1
1 cell-001 {'execution': {'iopub.execute_input': '2027-01-01T09:28:58.413192Z', 'iopub.status.busy': '2027-01-01T09:28:58.413096Z', 'iopub.status.idle': '2027-01-01T09:29:03.284022Z', 'shell.execute_reply': '2027-01-01T09:29:03.283539Z'}}
2 cell-002 {'execution': {'iopub.execute_input': '2027-01-01T09:29:03.285227Z', 'iopub.status.busy': '2027-01-01T09:29:03.285115Z', 'iopub.status.idle': '2027-01-01T09:45:34.932355Z', 'shell.execute_reply': '2027-01-01T09:45:34.931845Z'}}
4 cell-004 ['sanity']
5 cell-004b {'execution': {'iopub.execute_input': '2027-01-01T09:45:35.126792Z', 'iopub.status.busy': '2027-01-01T09:45:35.126666Z', 'iopub.status.idle': '2027-01-01T09:45:35.795218Z', 'shell.execute_reply': '2027-01-01T09:45:35.794670Z'}}
7 cell-006 ['finding-sequence-timings']
9 cell-008 ['finding-duplicate-run']
10 cell-009 ['finding-stimulus-names']
11 cell-010 ['finding-channel-labels']
12 cell-011 ['finding-missing-blocks']
13 cell-012 ['finding-no-eog-ecg']
14 cell-013 ['finding-no-code']
15 cell-014 ['finding-participants']
16 cell-015 ['finding-fig4-source']
17 cell-016 ['finding-fig3b-source']
18 cell-017 ['finding-table1-sequences']
20 cell-019 ['claim:judgments-weakly-correlated']
23 cell-022 ['claim:table1-time-constants']
26 cell-025 ['claim:fig2b-mcdcorr-predicts-causality', 'claim:fig2c-mcdlag-predicts-order']
30 cell-029 ['claim:corr-better-predictor-than-lag']
[... 86 more lines not kept]
```

**Agent calls Bash**

```bash
cat meg_stats.py
```

```
"""Evoked responses, unisensory removal, cluster permutation tests and temporal response functions.

Each function follows the claims file's shared methods, which cite the paper; the argument names carry
the readings (zero of the epoch, baseline, permutation scheme, TRF readings R1 to R8).
"""
import mne
import numpy as np
from numba import get_num_threads, njit, prange
from scipy import stats
from threadpoolctl import threadpool_limits

from mcd import CODE_SEQ, FIRST

SF, PRE, NT = 250, 50, 501              # epoch -200 to 1800 ms at 250 Hz
TIMES = (np.arange(NT) - PRE) * 4       # ms
TASKS = ("CJ", "TOJ", "A", "V")         # tens digit of the event code: 1, 2, 4, 5
TENS = {1: 0, 2: 1, 4: 2, 5: 3}
THR = 2.6                               # Methods, MEG spatio-temporal clusters
# Peak-to-peak limits (Methods, MEG data processing): 2e-11 T; 9e-9 read as T/m and as T/cm.
LIM_MAG, LIM_GRAD = 2e-11, {"T/m": 9e-9, "T/cm": 9e-7}
[... 559 more lines not kept]
```

**Agent calls Bash**

```bash
cat meg_io.py; sed -n 1,400p mcd.py | grep -n "BOUNDS\|WIDE\|def fit_tau" -A12
```

```
"""Stream and preprocess the MEG of OPENNEURO:ds003922, snapshot 1.0.1, without writing files to disk.

Every recording is read from the address the snapshot gives (an S3 object version), in pieces, and is
reduced as it arrives. Steps and where they come from ("Methods" is the paper's):

* Maxwell filter (SSS), then ICA for blinks and heartbeat, then 1 to 40 Hz, then 250 Hz
  (Methods, MEG data preprocessing). Here the data are brought to 250 Hz first, with an
  anti-alias filter that is flat to 45 Hz, and the other steps follow. All but the ICA fit are
  linear, so the order changes the result only within the filters' ripple.
* SSS with MNE's maxwell_filter in place of MaxFilter, with the dataset's own fine calibration
  and cross-talk files. Noisy sensors are found with MNE's find_bad_channels_maxwell, because
  the files mark none. Origin 0, 0, 40 mm in head coordinates is MaxFilter's default. Head
  positions are not aligned between blocks, as the paper mentions no alignment.
* ICA. The number and choice of components are not in the paper. A standard automatic choice is
  used: components for 99% of the variance, fitted outside stretches that exceed the paper's
  peak-to-peak limits, and the components that correlate with the heartbeat and with blinks (MNE's
  default thresholds), at most two of each. The labels of the auxiliary channels do not match what
  they hold: the channel named EOG063 carries the heartbeat and EOG062 follows the frontal sensors,
  while ECG064 is the clearest heartbeat in nobody. The channels are used for what they hold
  (ROLE). Blinks are also sought with the frontal magnetometers MEG0121 and MEG1411, in everyone.
[... 397 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/c5.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/c104.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
grep -n -i "code\b.*avail\|custom code\|scripts\|finger" paper/*.txt | head; cat > $TMPDIR/c.py <<'E'
import re
a=open('lerousseau-2022-01.yaml').read()
i=a.index('\nfindings:'); print(len(re.findall(r'^- claim:',a[:i],re.M)))
from collections import Counter
print(Counter(re.findall(r'^  outcome: (\w+)',a[:i],re.M)))
print(len(re.findall(r'^- id:',open('lerousseau-2022.yaml').read(),re.M)))
f=a[i:a.index('\nverifications:')]
print([ (n+1,s) for n,s in enumerate(re.split(r'^- kind: ',f,flags=re.M)[1:]) for s in re.findall(r'severity: (\w+)',s) or ['-']])
# notes vs notebook results vs README
nb=open('/tmp/claude-1001/nb.txt').read()
n=re.sub(r'\s+',' ',nb); 
for m in re.finditer(r'^- claim: (\S+)\n(.*?)(?=^- claim:|\Z)',a[:i],re.M|re.S):
    t=re.search(r'^  notes: (.*?)(?=^  \w+:|\Z)',m[2],re.M|re.S)
    for s in re.split(r'(?<=[.?]) (?=[A-Z])',re.sub(r'\s+',' ',t[1]).strip()):
        if s not in n: print(m[1],'|',s)
E
python3 -I $TMPDIR/c.py
```

Result: not kept, because it reads the paper's text.

**Agent**

# Verifier report, round 2: Pesnot Lerousseau et al. 2022, ds003922 v1.0.1

Cell indices count from 0 in the current notebook. Counts from the files: 36 claims and 36 outcomes (8 reproduced, 13 partially reproduced, 11 not reproduced, 4 blocked).

## 1. Outcomes and assumptions

**I agree with all 36 outcomes.** This includes the three source claims blocked by `not_runnable`, where I had written "other". The record now says the data exist and the limit is one of tools and time. The protocol text is not among my materials, so I rely on the author's account of what that reason covers.

Every `assumed: true` outcome states its assumptions, and they are reasonable. These rest most heavily on them:

| Claim(s) | What decides the outcome |
|---|---|
| `corr-better-predictor-than-lag` | Refitted time constants. Under Table 1's constants the difference is not significant (stated). |
| `suppfig2-rt-faster-causality` | Raw, not log, reaction times (stated). |
| `fig3c-activity-not-predict-order-report` | Base p = 0.051, but 0.006 without the four doubtful participants (stated). |
| `suppfig7-stable-across-halves` | Fitting each half alone. The other reading gives partial (stated). |
| `suppfig4-late-cluster` | No baseline. With a baseline it would be partial. The notes say the right side "alone meets the criterion" but do not say "partial". |
| `fig4b-causality-mcda`, `-mcdv`, `fig4b-order-mcda`, `-mcdv` | TRF base settings decide partial against full (stated). |
| `fig4b-causality-mcdcorr`, `fig4b-order-mcdcorr`, `fig4b-order-mcdlag` | TRF base settings decide not reproduced against partial. **This is not stated** (see 3, point A). |

I found no misreading of the paper in the claims file that changes an outcome.

## 2. Sentences against the printed outputs

Apart from the "Open for the paper's authors" lines and one sentence under `corr-better-predictor-than-lag`, the notes repeat the notebook's text word for word. Each point below on a Result therefore applies to both. The Summary and README tables match the record. Everything not listed is supported.

**Not supported, or contradicted**

1. **Cell 27, `fig2b`:** "with p far below 0.001 under every allowed reading". Cell 26 prints p = 0.002 for refitted constants with random slopes, a variant the criterion names.
2. **Record, `fig2b` and `fig2c` deviations:** "eight readings are shown". Cell 26 prints six R² values per set of time constants (four per participant, two over all 78).
3. **Cell 28, `fig2c`:** "Only R2 as 1 - SSE/SST of the mixed model, averaged over participants, is lower". Under Table 1, R² over all 78 is 0.728, just below the lower limit of 0.729.
4. **Cell 24, `table1`:** "at nearly the same likelihood … The judgments therefore do not fix these constants well".
   - Totals with wide bounds run from 5195.9 to 5217.1, against 5202.3 to 5204.8 with the base bounds.
   - Wider bounds cannot have a worse optimum, so the worse totals are failed searches. Seed 2 is 12 units worse for Jl150443 and 9 for Cc160310. Lb160367 is 6 units worse in three of five seeds.
   - Seed 2 alone supplies the "10 of 13", the 77 ms and the 80 ms.
   - Dependence on the bounds is shown. The size of the range is partly non-convergence.
5. **Cells 60 and 116:** "An earlier version of this analysis, not run here, … gave no significant interaction …, so the result depends on the cleaning", and "its task clusters were longer and its links between activity and responses differed". No output shows this. It is labelled as not run, but the conclusion drawn from it cannot be checked.
6. **Cell 99, `order-mcdlag`:** "Several other readings give small significant clusters". Some are not small: 34 sensors at penalty 1, and 28 and 23 with sequences 2 and 6 exchanged (cell 98).
7. **README:** "It takes about 52 minutes, 20 of them streaming". The notebook prints 42.5 min in all (cell 112) and 16.5 min for loading (cell 2). "About 80 GB" and "about 11 GB" are not printed.
8. **README:** "The photodiode links every trigger code to a sequence". Cell 7 covers the CJ, TOJ and V codes only. The auditory codes are inferred from their last digit, with indirect support in cell 72 (ρ 0.249 against 0.204 when exchanged).
9. **Cell 116 and finding 1:** "EOG062 follows frontal sensors as an eye channel does", and trusting the types "leaves the blinks in". See section 4.

**Incomplete in a way that matters**

10. **Cell 54, `fig3b`:** "With sequences 2 and 6 exchanged the slope is 1.88 (p = 0.041)" holds for Table 1's constants. With constants fitted to the exchange it is 1.06, p = 0.26 (cell 53).
11. **Cell 43, `fig3a`:** the result omits that without the 1 Hz high-pass the left cluster is marginal (p = 0.047) and the right is not significant (p = 0.063; cell 41).
12. **Cells 84 and 96, `mcdv`:** two sentences sit badly together.
    - They say the settings decide "between partial and full", and also that "a posterior place is not shown", which full reproduction needs.
    - By the criterion's own rule (mean position behind the centre), the base clusters just qualify, at y = −0.2 and −0.3 cm.
    - The text should say the formal rule is met but the topography is not convincing.
13. **Cell 51, `suppfig6`:** in the participant by sequence analysis, the finger cluster (1248 to 1284 ms) overlaps a task cluster at 1264 to 1312 ms (cell 50). This is not mentioned.

**My round-1 reasons** are stated faithfully in the record. Two of the author's responses overstate:
- "with a reason for each": cell 71 gives no reason for the 0 to 1000 ms span, the 78-fold test or Table 1's constants.
- For `suppfig6`, "The notes say that the early clusters come from the sequences": the notes say only that they "cannot be taken as an effect of the finger". That wording is the right one, because the balanced analysis also loses the task effect.

## 3. Round-1 points

| Round-1 problem | Status |
|---|---|
| 1. R8 artefact | Resolved. 499 of 504 directions are kept, a second solver agrees to 0.0012, and the result equals the base (cell 72). The false clusters are gone. |
| 2. Finger confound | Resolved. Counts, balanced cells and participant by sequence were added. The outcome holds under both readings. |
| 3. TRF base not stated as assumed | Resolved in the main (cell 71 and deviations), except point A below. |
| 4. Search bounds and convergence | Mostly resolved. The wording in item 4 above remains. |
| 5. Exchange of sequences 2 and 6 | Resolved. It was carried into the fit, fig3b and the TRFs, and does not recover the paper's MCD_CORR. |
| 6. Absolute response on the right | Resolved. |
| 7. Topography | Resolved, except for item 12. |
| 8. Cross-validation design | Resolved. It is stated, and a variant leaves the sequence out in everyone. |
| 9. Smaller points | Resolved: rejection window, removal per run, scoring by half, and blink doubts with variants. |
| 10. Code statement in the claims file | No change needed. Covered by finding 5. |

**What remains that bears on a conclusion**

- **A. `fig4b-causality-mcdcorr`, `fig4b-order-mcdcorr` and `fig4b-order-mcdlag`.** Their criteria give *partially reproduced* for any significant positive cluster with the wrong ρ or place. Readings that do this:
  - **CORR in CJ (cell 86):** unisensory-free responses, T2, no high-pass, and penalties 1, 100 and 10,000.
  - **CORR in TOJ (cell 101):** those, plus lags −100 to 400 ms and the test over participants.
  - **LAG in TOJ (cell 98):** lags 0 to 1000 ms, 0 to 1800 ms, zero at the trigger, T2, no high-pass, and penalties 1, 100 and 10,000.

  The base outcomes stand. The notes should say that the settings decide between "not" and "partially", as they do for MCD_A and MCD_V.
- **B. Cell 98 uses the wrong matching rule for MCD_LAG.** It asks for sensors on both sides, but the claim is one-sided and frontal. The printed "none" hides that penalty 10,000 gives ρ = 0.109, within tolerance, in 9 right sensors (p = 0.0015). That cluster lies behind the centre (y = −1.8 cm), so it would be partial, not full.
- **C. `suppfig4-late-cluster-no-behavior-link` is sensitive to a few epochs.** The CJ p-value moved from 0.047 to 0.0016 with the new rejection window, which judges only 4 epochs differently (cell 36). The outcome holds through TOJ either way, but the response says only "the numbers are those of the new run".

The wording fixes in section 2 change no outcome.

## 4. Findings rated critical

**Finding 1, EOG/ECG channel labels (`finding-channel-labels`, cell 11). Partly shown. I would rate it `major`.**
- **Shown:** EOG063 is the most regular channel in 11 of 11, is most correlated with MEG2541 in 7 of 11, and ECG064 is the most regular in nobody. In Al150424 the regularity is weak (0.23).
- **Weakly shown:** that EOG062 follows frontal sensors. Its best sensor is in the MEG03xx or MEG05xx groups in only 5 of 11, with correlations of 0.09 to 0.36 overall.
- **Not shown:** that trusting the types "leaves the blinks in". No such run is printed. EOG062 is an eye channel by the finding's own account, so a routine that searches both EOG channels would still use it. The cell also does not print the type of each channel.
- **Rating:** the heartbeat is visible in the trace of EOG063, so a user can notice it. It does change a main preprocessing step.
- No `versions` are given.

**Finding 2, exchanged stimulus names (`finding-stimulus-names`, cell 10). Shown. `critical` is right.**
- Code 12 is DC and code 15 is AV in the events file, and the reverse in the behavior file. The crosstab shows this holds for every behavior trial. Agreement by numeric code is in cell 4 (1.0 of 11,243 trials).
- **Gaps:** the cell prints one events file and CJ codes only. Its label says "events.tsv and README", but the README is not read there.
- **Rating:** a join by name fails silently and mixes two of six stimuli. The numeric codes in both files give a way out, but nothing warns the user.
- No `versions` are given.

**Finding 3, duplicated run (`finding-duplicate-run`, cell 9). Shown. `critical` is right.**
- Run-03 and run-05 have the same size and MD5, and the behavior file has three TOJ blocks.
- **Gaps:** only the first three events are compared, so "the same events" is not fully shown. The 150 trials and the four MEG blocks are not printed there. They follow from cells 4 and 12, which count three blocks with the copy left out.
- **Versions:** the checksums match in both 1.0.0 and 1.0.1, as stated. No `fixed_in` is given, which is correct.

## End of run

16 turns, 3 minutes, $2.51 at API prices, result: success.
