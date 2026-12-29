# memar-2026 · verifier-2 · run 52443910227

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
find . -type f -size +0 | grep -v '^./\.' | xargs ls -la; cat round-1-report.md; for f in $(find . -name '*.y*ml' -not -path './.*'); do echo "=== $f"; cat $f; done
```

**Agent calls Bash**

```bash
cat README.md; ls paper docs 2>/dev/null
```

```
<persisted-output>
Output too large (79.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/ce5414da-25e3-4bff-848a-616589eb5c5a/tool-results/bhoq1b16b.txt

Preview (first 2KB):
-rw-r--r-- 1 runner runner  2110 Dec 29 06:32 ./README.md
-rw-r--r-- 1 runner runner 23503 Dec 29 06:32 ./masking_coverage.ipynb
-rw-r--r-- 1 runner runner 35622 Dec 29 06:32 ./memar-2026-01.yaml
-rw-r--r-- 1 runner runner 35071 Dec 29 06:32 ./memar-2026.yaml
-rw-r--r-- 1 runner runner 77731 Dec 29 06:41 ./paper/10.48550-arxiv.2606.11415.txt
-rw-r--r-- 1 runner runner 91987 Dec 29 06:32 ./reproduce_memar_2026.ipynb
-rw-r--r-- 1 runner runner 10404 Dec 29 06:32 ./round-1-report.md
-rw-r--r-- 1 runner runner 33478 Dec 29 06:32 ./smr.py
-rw-r--r-- 1 runner runner 35548 Dec 29 06:32 ./surrogates_lagged.ipynb
**A. Outcomes** (20 claims in the claims file: 11 iEEG claims tested, 9 EEG claims blocked)

| Claim | My outcome | Reason |
|---|---|---|
| intra-ieeg-mean | reproduced | Reading a gives 0.602 ± 0.058 and reading b gives 0.570 ± 0.066. Both fall inside 0.553 ± 0.068 (main nb cell 11), and five seeds give 0.598 to 0.602 (cell 13). Reading a sits near the upper edge (0.621). The m = 0 variant would be 0.712, which is outside (masking nb cell 6). |
| table2-ieeg-intra-subjects | partially_reproduced | 8 of 12 subjects are within tolerance under preprocessing reading b and 4 of 12 under reading a (cell 15). Spearman ρ is 0.78 and 0.71. The outcome depends on reading b. |
| cross-ieeg-mean | reproduced | The mean is 0.340 to 0.351 under all four readings (C from all or val trials, paired or concatenated), inside 0.389 ± 0.064 (cell 17). The SD across subjects (about 0.106) is larger than the paper's 0.064, and sub-12 (0.647) is an outlier. |
[... 4 more lines not kept]
```

```
Exit code 2
# Ostadsharif Memar & Dehghani (2026) on AJILE12, dandiset 000055

Tests the iEEG findings of [Ostadsharif Memar & Dehghani (2026)](https://doi.org/10.48550/arxiv.2606.11415),
"Spatially Masked Regression Reveals Local and Distributed Predictability in Electrophysiological
Recordings", on [DANDI:000055](https://dandiarchive.org/dandiset/000055/0.220127.0436) (AJILE12), which
holds the intracranial recordings and wrist movement events of the paper's 12 subjects. The paper's
scalp EEG dataset is not in the dandiset. The trials are built from the `ReachEvents` times: in three
files the `reaches` table is offset from the recording's clock by the session's start time.

| Claim | Outcome |
|---|---|
| Intra-subject iEEG DistCorr 0.553 ± 0.068 | Reproduced |
| Intra-subject values per subject (Table II) | Partially reproduced |
| Cross-subject iEEG DistCorr 0.389 ± 0.064 | Reproduced (on preprocessing before segmentation) |
| Cross-subject values per subject (Table II) | Not reproduced |
| Cross-subject below intra-subject | Reproduced (on preprocessing before segmentation) |
| DistCorr falls as more of the neighbourhood is masked | Reproduced |
| Reconstruction stays above zero with the neighbourhood masked | Reproduced (on an assumed reading) |
| All > Local > Non-local electrodes as predictors | Not reproduced |
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
cat round-1-report.md
```

```
**A. Outcomes** (20 claims in the claims file: 11 iEEG claims tested, 9 EEG claims blocked)

| Claim | My outcome | Reason |
|---|---|---|
| intra-ieeg-mean | reproduced | Reading a gives 0.602 ± 0.058 and reading b gives 0.570 ± 0.066. Both fall inside 0.553 ± 0.068 (main nb cell 11), and five seeds give 0.598 to 0.602 (cell 13). Reading a sits near the upper edge (0.621). The m = 0 variant would be 0.712, which is outside (masking nb cell 6). |
| table2-ieeg-intra-subjects | partially_reproduced | 8 of 12 subjects are within tolerance under preprocessing reading b and 4 of 12 under reading a (cell 15). Spearman ρ is 0.78 and 0.71. The outcome depends on reading b. |
| cross-ieeg-mean | reproduced | The mean is 0.340 to 0.351 under all four readings (C from all or val trials, paired or concatenated), inside 0.389 ± 0.064 (cell 17). The SD across subjects (about 0.106) is larger than the paper's 0.064, and sub-12 (0.647) is an outlier. |
| table2-ieeg-cross-subjects | not_reproduced | 0 of 12 subjects are within tolerance under every reading, and Spearman ρ is 0.14 to 0.28 (cell 19). |
| cross-below-intra-ieeg | reproduced | Under every reading the cross average (0.34 to 0.35) is below intra (0.602), and cross-ieeg-mean is reproduced. 11 or 12 of 12 subjects have cross below intra (cell 21). |
| fig4a-mask-sweep-ieeg | reproduced | The average falls at every step: 0.712, 0.673, 0.650, 0.628, 0.602. All 12 subjects fall at every step, and the result holds with the round rule (masking nb cells 6, 8). |
| full-mask-above-zero-ieeg | reproduced | Reading b: the m = 1.0 average of 0.602 is above the phase-shuffle average of 0.201, in 12 of 12 subjects. Reading a also holds, with the smallest electrode at 0.226 (surrogates nb cell 12). |
| fig5a-coverage-ieeg | not_reproduced | All 0.712 > Non-local 0.602 > Local 0.567, so the required order All > Local > Non-local fails. Local beats Non-local in only 2 of 12 subjects (masking nb cell 10). Only one reading of the open tri
[... 60 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 29000 memar-2026-01.yaml
```

```
schema_version: 3
id: memar-2026-01
datasets:
- archive: dandi
  id: '000055'
  version: 0.220127.0436
  doi: 10.48324/dandi.000055/0.220127.0436
  relation: reuses
paper: doi:10.48550/arxiv.2606.11415
date: 2026-11-21
entry: memar-2026
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-5
    protocol: pilot-18
  runner:
[... 429 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29001 memar-2026-01.yaml
```

**Agent calls Bash**

```bash
head -c 29000 memar-2026.yaml
```

```
reading b's order
      also fails. Only the surrogate reading without end matching was run (problem 3); end matching could lower
      the phase value below IAAFT, the comparison the claim turns on.
    response: 'Outcome kept, marked assumed. End matching lowers the phase average from 0.202 to 0.196, still above
      IAAFT (0.184); under preprocessing (b) phase 0.207 against IAAFT 0.192. Phase is lowest in 0 of 12 subjects
      under every reading run. Not run: event reading (b), and end matching under preprocessing (b).'
  - claim: intra-eeg-mean
    agrees: true
    outcome: blocked
    reason: 'EEG not in the dataset. Archive check: 000055 at 0.220127.0436 has 55 assets, all sub-XX_ses-N_behavior+ecephys.nwb
      for 12 subjects; the measured variables are ElectricalSeries and Position; there is no scalp EEG. The verifier
      gave the block as data_missing.'
    response: 'Kept blocked. The block reason stays not_runnable: the claims file marks these claims data: elsewhere
      (BNCI Horizon 2020), and the protocol does not allow data_missing for a claim whose data are public in another
      archive; they were not fetched for time.'
  - claim: intra-eeg-above-ieeg
    agrees: true
    outcome: blocked
    reason: 'Needs the EEG values. The iEEG half (0.602 or 0.570) is available. EEG not in the dataset. Archive
      check: 000055 at 0.220127.0436 has 55 assets, all sub-XX_ses-N_behavior+ecephys.nwb for 12 subjects; the measured
[... 69 more lines not kept]
```

```
# Claims for Ostadsharif Memar & Dehghani (2026), "Spatially Masked Regression Reveals Local and
# Distributed Predictability in Electrophysiological Recordings", doi:10.48550/arxiv.2606.11415.
#
# Provenance. Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"),
# 2026-11-21, protocol as stated in docs/protocol.md (pilot-18), Reader role.
#
# Text read. The arXiv preprint, version 1 (arXiv:2606.11415v1, dated 11 June 2026), full text as
# stored under paper/ (paper/10.48550-arxiv.2606.11415.txt, "Version: preprint"): main text,
# Material and Methods (sections II A to II H, Algorithms 1 to 4), Results, Discussion, and the
# appendix Tables II (iEEG) and III (EEG) and Figure 6. The paper has no separate supplement and
# cites none. No version of record was available. The PDF was not needed; the table values were
# read from the text, row by row in the column order the headers give.
#
# Code read. GitHub neurovium/SpatiallyMaskedRegression (linked in the paper's footnote and Code
# Availability), commit 244dcdbd67f217873c2a52b77485d97c6fa9bf0e (2026-06-24, after the preprint's
# date). It holds the model (ReconModel.py, model.py), intra-subject training and the EEG
# cross-subject path (train.py, main.py), the iEEG cross-subject path (similarity.py,
# generate_adj_matrix_ieeg_unseen.py, Test_new_subject_iEEG.py), the coverage experiment
# (run_coverage_experiment.py), surrogates (Load_preprocess_data.py), the neighborhood and mask
# (neighborhood.py), settings (configs/settings.yaml), a METHODS.md map from the paper to the code,
[... 452 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29001 memar-2026.yaml
```

```
tra-subject DistCorr falls from 0.908 to 0.124 (phase shuffle),
    0.184 (IAAFT) and 0.160 (block shuffle).
  source: Results, III F, paragraph 3; Table III, Phase Shuffle, IAAFT and Block Shuffle columns
  quote: For EEG (Table III), the corresponding decrease was from 0.908±0.028 to 0.124±0.049,
    0.184±0.073, and 0.160±0.078
  data: elsewhere
  where: BNCI Horizon 2020 database, Upper Limb Movements EEG (Ofner et al. 2017, PLoS ONE 12
    e0182578); the paper gives no accession or version
  depends_on:
  - intra-eeg-mean
  expected:
  - quantity: mean over 15 subjects of DistCorr, phase-shuffled EEG
    value: 0.124
    tolerance: 0.049
  - quantity: mean over 15 subjects of DistCorr, IAAFT EEG
    value: 0.184
    tolerance: 0.073
  - quantity: mean over 15 subjects of DistCorr, block-shuffled EEG
    value: 0.160
    tolerance: 0.078
[... 45 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/d.py <<'E'
import json,sys
for f in sys.argv[1:]:
    nb=json.load(open(f))
    with open(sys.argv[0].replace('d.py','')+f.split('/')[-1]+'.txt','w') as o:
        for i,c in enumerate(nb['cells']):
            o.write(f"\n##### [{i}] {c['cell_type']}\n"+''.join(c['source'])+'\n')
            for x in c.get('outputs',[]):
                t=x.get('text') or x.get('data',{}).get('text/plain') or x.get('traceback','')
                o.write('--- OUT\n'+''.join(t)+'\n')
E
python3 -I $TMPDIR/d.py *.ipynb; wc -c $TMPDIR/*.txt; echo $TMPDIR; head -c 28000 $TMPDIR/reproduce_memar_2026.ipynb.txt
```

```
15004 /tmp/claude-1001/masking_coverage.ipynb.txt
 71467 /tmp/claude-1001/reproduce_memar_2026.ipynb.txt
 24419 /tmp/claude-1001/surrogates_lagged.ipynb.txt
110890 total
/tmp/claude-1001

##### [0] markdown
# Spatially Masked Regression on AJILE12: intra-subject, cross-subject, masking and coverage

Ostadsharif Memar & Dehghani (2026), "Spatially Masked Regression Reveals Local and Distributed
Predictability in Electrophysiological Recordings", arXiv:2606.11415 (doi:10.48550/arxiv.2606.11415).
The claims file `claims/memar-2026.yaml` was written from the arXiv preprint, version 1, and its
code at commit 244dcdbd of github.com/neurovium/SpatiallyMaskedRegression.

Dataset: DANDI:000055 (AJILE12), version 0.220127.0436 (doi:10.48324/dandi.000055/0.220127.0436).
Why this version: the paper cites the dataset (Peterson et al. 2022) but no version of it. 0.220127.0436
is the only published version and the most recent; the draft (modified 2026-02-12) has the same
55 assets and size, and a draft can change. The files are streamed; nothing is written to disk.

This notebook tests the intra-subject and cross-subject claims. `masking_coverage.ipynb` tests the
[... 204 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +28001 $TMPDIR/reproduce_memar_2026.ipynb.txt | head -c 29000
```

**Agent calls Bash**

```bash
cat $TMPDIR/masking_coverage.ipynb.txt
```

```
Series/data  (43200000, 94) float32
acquisition/ElectricalSeries/electrodes  (94,) int64
acquisition/ElectricalSeries/starting_time  () float64
analysis/
file_create_date  (1,) object
general/
general/devices/
general/devices/ECG/
general/devices/EOG/
general/devices/GRID/
general/devices/LAT/
general/devices/LID/
general/devices/LMT/
general/devices/LPT/
general/devices/LTO/
general/extracellular_ephys/
general/extracellular_ephys/ECG/
general/extracellular_ephys/EOG/
general/extracellular_ephys/GRID/
general/extracellular_ephys/LAT/
[... 496 more lines not kept]
```

```
##### [0] markdown
# Spatially Masked Regression on AJILE12: mask sweep and electrode coverage

Ostadsharif Memar & Dehghani (2026), arXiv:2606.11415, on DANDI:000055 version 0.220127.0436
(the only published version; see `reproduce_memar_2026.ipynb` for the header, the version choice
and the full data check). Claims tested here: fig4a-mask-sweep-ieeg and fig5a-coverage-ieeg.
Settings and deviations as in `reproduce_memar_2026.ipynb` (every 10th sample for the gradient
steps, 200 epochs; events from `ReachEvents`). Each claim is run under both readings of where the
preprocessing is applied, (a) before segmentation and (b) per epoch.

##### [1] code
import os
for v in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[v] = "1"          # one linear-algebra thread per process; the fits run in parallel
import time, zlib, json, resource
import numpy as np
import pandas as pd
from scipy import stats
import smr

[... 296 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 29500 $TMPDIR/surrogates_lagged.ipynb.txt
```

```
##### [0] markdown
# Spatially Masked Regression on AJILE12: surrogates, lagged model and full masking

Ostadsharif Memar & Dehghani (2026), arXiv:2606.11415, on DANDI:000055 version 0.220127.0436
(the only published version; see `reproduce_memar_2026.ipynb` for the header, the version choice
and the full data check). Claims tested here: surrogate-ieeg, surrogate-order-ieeg,
lagged-ieeg-no-gain and full-mask-above-zero-ieeg (which uses the mask sweep's m = 1.0 values; the
m = 1.0 run is repeated here with this notebook's generator). Settings and deviations as in
`reproduce_memar_2026.ipynb` (events from `ReachEvents`); the last section shows how much they
change the score on one subject. The surrogate and full-mask claims are run under both readings of where the preprocessing is
applied, (a) before segmentation and (b) per epoch; the end-matched phase surrogate and the
lagged model under reading (a) only, for time.

##### [1] code
import os
for v in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[v] = "1"          # one linear-algebra thread per process; the fits run in parallel
import time, zlib, json, resource
import numpy as np
import pandas as pd
[... 388 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +56500 $TMPDIR/reproduce_memar_2026.ipynb.txt
```

```
ding (b).

##### [23] markdown
## cross-ieeg-mean

> Transferring learned inter-electrode matrices from other subjects, through correlation-based
> electrode mapping and per-electrode donor selection, reconstructs a target subject's
> trial-averaged iEEG with a mean DistCorr of 0.389 ± 0.064, without fitting weights on the target.

Donor matrices are the m = 1.0 intra-subject weights of the same preprocessing reading as the
target's trials, run under both readings. The target's trials enter as
stored after preprocessing (not z-scored across trials), as the paper's evaluation script averages
the stored trials (Test_new_subject_iEEG.py, lines 101 to 106: split 50/50 with random_state 42,
mean over trials, z-score of each mean trace). Readings: which of the target's trials enter C (all,
as the code; or the validation half), and how C is computed (Eq. 3, paired trials; or the code's
concatenated series). Electrodes with no matched donor are left out of the mean.

##### [24] code
TAB_CROSS = np.array([0.331, 0.483, 0.440, 0.325, 0.509, 0.285, 0.415, 0.377, 0.409, 0.363, 0.395, 0.340])[IDX]
TAB_CROSS_SD = np.array([0.007, 0.013, 0.012, 0.006, 0.016, 0.004, 0.010, 0.013, 0.010, 0.007, 0.014, 0.006])[IDX]
[... 189 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 18000 smr.py
```

```
"""Loading and measures for testing Ostadsharif Memar & Dehghani (2026), "Spatially Masked
Regression", on AJILE12 (DANDI:000055).

Where each parameter comes from:

- Trials. 2 s windows centred on each wrist movement event of processing/behavior/ReachEvents,
  every session of a subject pooled. Claims file, opening comment, "Which movement events",
  reading (a), and "Which recording days". The `reaches` table holds the same times within 1 ms
  except in three files, where every one of its times is later by the time from 19:00 of the
  previous day to the session start (8.1 to 8.5 h) and events fall after the recording's end; the
  clock check in the main notebook shows that ReachEvents is on the recording's clock there.
- Preprocessing. The steps and their order are the paper's (Methods II A a): DC removal and linear
  detrending, 0.5 to 150 Hz Butterworth band-pass, 60 Hz notch, 120 Hz low-pass, |z| > 5 replaced
  by the channel median, common average reference, per-channel z-scoring across time. Filter
  orders (4th-order Butterworth, zero phase with filtfilt; notch Q = 30) are the paper's code
  (utils.preprocess_iEEG), which the claims file read. The code's median filter and Hilbert
  envelope are left out, as the claims file says.
  Where preprocessing is applied is open (claims file, readings a and b):
  (a) `continuous`: the paper's order (preprocess, then segment). The whole recording is 16 GB a
      file, so each event is read with 5 s of padding on each side, filtered, and cut to its
[... 379 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +18001 smr.py; grep -n -i -E "hemispher|median filter|end-matched|epileptic|rest |movement event" paper/*.txt | head -40
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
P=paper/10.48550-arxiv.2606.11415.txt
grep -a -n -i -E "TABLE II|hemisphere|movement event|end-match|\brest\b" $P | cut -c1-400 | head -30
grep -a -n -A45 -E "^TABLE II\b|TABLE II[.:]" $P | cut -c1-300 | head -90
python3 -I - <<'E'
import re,os
t=open('/tmp/claude-1001/reproduce_memar_2026.ipynb.txt').read()
tot=0;n=0
for m in re.finditer(r'^\s*sub-\d\d/\S+\.nwb (\d+)\s+(\d+) ',t,re.M):
    tot+=int(m[1])*int(m[2])*4;n+=1
print(n,tot/1e9,tot/2**30)
E
grep -n -E "assumed|severity" memar-2026-01.yaml; grep -n -iE "seconds to hours|dtype|845" memar-2026-01.yaml | head; tail -5 memar-2026-01.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n '172,200p;1796,1838p' paper/*.txt | tr '\n' '|'; echo; grep -n "LLVM\|SMR_TEST" *.ipynb | head -3; sed -n 28,34p memar-2026-01.yaml; sed -n 160,240p memar-2026-01.yaml | grep -n "outcome\|assumed\|claim:"
```

Result: not kept, because it reads the paper's text.

**Agent**

**Round 2 verification: memar-2026-01**

There are 20 claims and 20 outcomes: 11 iEEG claims tested and 9 EEG claims blocked. I agree with every outcome. Many quoted figures come from an earlier execution and do not match the current outputs, but none of the mismatches flips an outcome. The only `critical` finding should be `major`.

Cell indices count all cells from 0. "Main", "mask" and "surr" are the three notebooks.

## 1. Outcomes and assumptions

| Claim | Agree | Outcome and basis | Assumption |
|---|---|---|---|
| intra-ieeg-mean | yes | reproduced: 0.602 (a), 0.571 (b); five seeds 0.598 to 0.602 (main 16, 18) | Flagged. Reasonable, but neither the notes nor main 19 says what the outcome rests on (event reading a, m = 1.0). |
| table2-ieeg-intra-subjects | yes | partially reproduced: 8 of 12 (b), 4 of 12 (a) (main 21) | Stated. Reading (b) is allowed by the claims file but is the weaker one: the Methods say the data "were preprocessed (…) and were segmented", and `smr.py` calls (a) "the paper's order". Under (a) the outcome would be not reproduced. |
| cross-ieeg-mean | yes | reproduced: 0.350 to 0.358 (a); 0.315 to 0.319 (b) is outside (main 24) | Stated, reasonable |
| table2-ieeg-cross-subjects | yes | not reproduced: 0 or 1 of 12 under all eight readings (main 27) | Stated, reasonable |
| cross-below-intra-ieeg | yes | reproduced under (a); partial under (b) (main 30) | Stated, reasonable |
| fig4a-mask-sweep-ieeg | yes | reproduced: falls at every step under (a), 12 of 12 subjects (mask 6) | **Not flagged.** The full sweep was run only under (a), so it should be `assumed: true`. |
| full-mask-above-zero-ieeg | yes | reproduced, 12 of 12 (surr 14) | Stated, reasonable |
| fig5a-coverage-ieeg | yes | not reproduced: Local is below Non-local under both readings (mask 11) | Stated for events. The seed fragility is not stated (section 3). |
| surrogate-ieeg | yes | reproduced under (a), (a) end-matched and (b) (surr 8) | Not flagged, though it rests on event reading (a), as intra-ieeg-mean does. The flags are inconsistent. |
| surrogate-order-ieeg | yes | not reproduced: phase lowest in 0 of 12 under every reading run (surr 11) | Stated, reasonable |
| lagged-ieeg-no-gain | yes | reproduced: +0.3% (surr 17) | **Not flagged.** Run only under (a), so it should be `assumed: true`. |
| 9 EEG claims | yes, blocked | The data are not in 000055 | I gave `data_missing`. I accept `not_runnable`, because the claims file marks these claims `data: elsewhere`. |

- **No single preprocessing reading gives the whole stated set.** The Table II intra-subject outcome needs (b); the two cross-subject successes need (a). The record says this only in its questions to the authors. The Summary and README should say it too.
- **Claims file.** I found no misreading that changes a test. It calls the place of preprocessing "Not stated", although the wording quoted above favours (a).

## 2. Sentences the outputs do not support

**Errors that go beyond the last digit**

| Where | Text | Printed |
|---|---|---|
| Surr 21, main 34; record, intra-ieeg-mean deviations and lagged response | speed deviations change sub-07 "by at most 0.0002" for every model | 0.0003 instantaneous, 0.0004 lagged, 0.0001 Local, 0.0000 phase (surr 20) |
| Record, lagged notes | 1000 epochs "changes the lagged score by 0.0002" | 0.0004 (surr 20) |
| Record, intra-ieeg-mean deviations | median best epoch "80 to 117 per subject" | 69 to 119 (a), 60 to 130 (b) (main 16) |
| Record, lagged notes and response | "86 to 115" | 89 to 114 (surr 17) |
| Main 28 | rho "0.08 to 0.27" | 0.03 to 0.31 (main 27) |
| Record, table2-cross notes | "0.27 (p = 0.39) for the first reading and 0.08 to 0.27 for the others" | 0.31 (p = 0.319), then 0.03 to 0.24 (main 27) |
| Main 25 | "0.352 to 0.357 under the other three readings" | 0.350 to 0.358 (main 24) |
| Record, intra-eeg-mean notes | notebooks "take 45, 37 and 50 minutes in this revision" | 65.6, 41.7 and 54.5 min (main 35, mask 14, surr 22) |

The same intra-eeg-mean note says the iEEG analyses "filled the run's five hours". Nothing printed shows that.

**Small drift from an earlier execution**
- **Cross mean (main 25, 31, 34; record):** "0.352 ± 0.105" is printed as 0.353 ± 0.103. The (b) range "0.315 to 0.318" is 0.315 to 0.319.
- **Cross-subject values (record, `measured`):** nine of the 12 differ from main 24 by 0.001 to 0.009. The largest is sub-06, 0.289 against 0.298. Main 28 and the notes give sub-05 as 0.267 (printed 0.272), and sub-12 as 0.646 and 0.480 (printed 0.645 and 0.481).
- **m = 0 average (main 19; mask 9, 12, 13; record):** "0.714" is printed as 0.713.
- **Lagged average (surr 18, 21; record):** "0.604" is printed as 0.603. The per-subject range "-0.0092 to +0.0195" is -0.0096 to +0.0196.
- **Local median epoch (record):** "104 (a)" is printed as 103.
- **Transfer difference (record):** "0.245 to 0.250" is 0.245 to 0.252, and "0.253 to 0.256" is 0.252 to 0.256 (main 33).
- **sub-07 intra (b) (record):** 0.616 and +0.085 are printed as 0.617 and +0.086.

**Wording and unprinted figures**
- **Seeds (record, intra-ieeg-mean):** "plus 0, 1000 … (each also setting the split)" is wrong for plus 0, which uses split seed 42 (main 15, 17).
- **Epoch labels (main 4; record):** labels "over intervals of seconds to hours" is not printed. The totals in main 3 give a mean of about 2 minutes for `Sleep/rest`. This matters because the phrase supports not running event reading (b).
- **"845 GB" (record):** not printed. The shapes in main 3 give about 923 GB uncompressed.
- **README:** the `reaches` table is "offset … by the session's start time". The offset is the time from 19:00 of the previous day to the session start (main 3).
- **README, Table II intra-subject row:** it omits that the outcome rests on preprocessing (b), although the cross-subject rows name their reading.
- **Main 24:** `TAB_CROSS_SD` has 0.006 for sub-12, but the paper and claims file have 0.007. This has no effect, as sub-12 misses by more than 0.13.
- **Round variant (mask 7; record):** 0.685 and 0.660 are attributed to round 1, so this notebook cannot confirm them.

The other result, Summary, README and note figures I compared match the outputs.

**My round-1 reasons.** They are stated faithfully and essentially in my words, with cell references removed and the relevant numbered problems merged in. The `data_missing` disagreement is reported. Several author responses repeat the stale figures above.

## 3. Round-1 points

| Point | Status |
|---|---|
| 1. Event reading (b) | Not run, now disclosed. That is acceptable, since the paper defines no rest trial. "Any rule would be invention" is a reason to label such a run as assumed; it does not make the run impossible. |
| 2. Preprocessing (b) | Resolved for cross-subject, coverage and the three code surrogates. Partial for the sweep (two ends only). Not run for lagged. |
| 3. End matching | Resolved under (a): 0.196, still above IAAFT at 0.184. Not run under (b), as disclosed. |
| 4. Speed checks | Resolved in substance, on one subject. The quoted bound is wrong. |
| 5. Event tables | Resolved: trials rebuilt from `ReachEvents`. |
| 6. `starting_time`, sub-02 and sub-09 | Resolved: all 0; both subjects discussed (main 3, 13). |
| 7. Overlap | Resolved: none (main 8). |
| 8. float16; 9. electrodes without coordinates | Resolved: both stated. |
| 10. m = 0 variant; 11. SD across electrodes | Resolved: both reported. |
| iEEG half of the two mixed claims | Resolved (main 33). |

**What remains that bears on a conclusion**
1. **Event reading (b) is untested.** The three not-reproduced outcomes and the partial one stay conditional on event reading (a).
2. **fig5a under preprocessing (b) is nearly a tie.** Local is 0.569 and Non-local 0.571, a gap of about 0.002. The intra-subject mean moved by 0.004 over seeds and splits (main 18). One reading with Local above Non-local would meet the criterion, and no seed check was run or its absence disclosed. Repeat Local and Non-local over the five seeds under (b), or state the fragility. Under (a) the gap is 0.035 and secure.
3. **Missing `assumed: true`** on fig4a-mask-sweep-ieeg and lagged-ieeg-no-gain, and on surrogate-ieeg for consistency.
4. **Stale figures.** The conclusions, summaries and record need regenerating from the current outputs.

## 4. Findings rated `critical`

**Finding 1 (the `reaches` table in three files) is the only one rated `critical`.**

**What the outputs show**
- **Offsets, session starts and events past the end (132, 22, 83):** shown (main 3).
- **Clock-check values:** shown (main 12). sub-06 ses-3 is clear: 9.28 against 3.42, with 17 electrodes above |t| = 4. sub-01 ses-7 is weak: 3.83 against 3.39, with none above 4. sub-04 ses-3 shows nothing at either set of times.
- **`ReachEvents` is on the recording's clock:** well supported for sub-06. For the other two it rests mainly on the same offset rule and on `ReachEvents` staying inside the recording. The finding should say so for sub-04.
- **"Elsewhere the two agree within 1 ms":** shown for the 51 files with no mismatch. For the other 196 events of sub-08 ses-4, only agreement within 10 ms is shown.
- **"nothing in the table says so":** contradicted by the finding itself, since the table places events after the end of the recording.

**Rating: `major`, not `critical`.** The error is real, and event-locked analyses using `reaches` in these files would be wrong. But the files do show it: `ReachEvents` in the same file disagrees by more than 8 hours, and many events fall past the end of the recording. A user who checks either would notice, so "nothing in the files shows it" is not met.

The four other data findings are rated `minor`, and I agree. The sixth finding, questions for the authors, has no severity.

## End of run

17 turns, 2 minutes, $1.26 at API prices, result: success.
