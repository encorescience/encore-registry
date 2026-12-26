# baratham-2022 · author-revise-1 · run 51838087674

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; ls -laR entries/baratham-2022 | head -80; ls paper transcripts/baratham-2022 questions; cat transcripts/baratham-2022/verifier-1-report.md
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
Fri Dec 25 19:59:43 UTC 2026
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
[... 458 more lines not kept]
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/27e54c8f-e658-46c2-9667-acfa3bf994e6/tool-results/bzi76xusq.txt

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

**Agent calls Bash**

```bash
split -C 24000 docs/protocol.md $TMPDIR/p_; ls $TMPDIR; cat $TMPDIR/p_aa
```

```
-home-runner-work--temp
-home-runner-work-encore-registry-encore-registry
bash-edit-diff
p_aa
p_ab
p_ac
plugin-tool-staging
# Protocol for an attempt

Version: `pilot-20`. Record this version in the attempt's provenance.

This is what agents, or people, do to attempt a target and deposit the
result. A target is a dataset in a public archive and a paper it names. How
each archive's datasets are named, versioned and read is in
[archives.md](archives.md); the examples here are from DANDI, the first. It is written from the pilot attempts
([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.

An attempt has three roles, each a separate run with a separate context:

- The **reader** reads the paper and writes the claims file: every finding,
[... 368 more lines not kept]
```

**Agent calls Bash**

```bash
cat $TMPDIR/p_ab
```

```
a task variable in windows around the trial start does this; for continuous
sessions, decoding the annotations with the labels shifted in time), and name any
session where this could not be established. A description that a check
supports but does not prove is reported as consistent with the data, not as
shown. Where they disagree, trust the data, say so in the notebook,
and record it as a finding. A check that passed is not a finding: the
notebook shows it, and the entry's README says which checks were made.

Show each problem in the data with code. Give it a cell of its own, tagged
`finding-<short-name>`, that loads only what it needs and prints the values
that show the problem (the two recordings' correlation, the timestamps that
are not seconds, the counts that differ), in a few lines that a reader could
copy and run. The finding in the attempt record names that cell, and the
dataset's page links to it, as a claim's outcome links to the cell that
tests it.

### 3. Write the entry

An entry is a directory `entries/<paper>/` holding
`entry.yaml`, `requirements.in`, one or more notebooks, and usually a helper
[... 378 more lines not kept]
```

**Agent calls Bash**

```bash
cat $TMPDIR/p_ac; wc -c attempts/baratham* claims/baratham* questions/baratham* targets/baratham*; cat entries/baratham-2022/entry.yaml entries/baratham-2022/README.md
```

```
a detail the paper leaves open, where it could change the outcome, was
   run under every reading the paper allows; that each assumption is
   stated and reasonable, given the paper, the
   methods it cites, the code it links and the field's practice (an
   unreasonable one is a problem that affects a conclusion, and the author
   revises it); that selection, conditions and analysis windows follow the
   claims file; units; leakage between training and test data; the statistics; anything assumed and never
   checked. Test helper functions on synthetic inputs where that is cheap.
3. For each tested claim, decide your own outcome from the notebook's outputs.
4. For each blocked claim, check the archive itself (its file list and
   metadata), not the notebook, and say whether any part could be tested.
5. Report: your outcome and reason for each claim; a list of problems, each
   marked as affecting a conclusion or not; and what you could not check and
   what output would have let you.

### Round 2: with the author's conclusions

1. Say whether you agree with each stated outcome, and whether each
   assumption an outcome rests on (`assumed`) is stated and reasonable.
2. Check every sentence of the conclusions and the summary against the
[... 110 more lines not kept]
```

**Agent calls Bash**

```bash
split -C 27000 attempts/baratham-2022-01.yaml $TMPDIR/a_; cat $TMPDIR/a_aa
```

```
schema_version: 3
id: baratham-2022-01
datasets:
- archive: crcns
  id: ac-7
  version: unversioned
  doi: 10.6080/K0VT1Q93
  relation: primary
paper: doi:10.1523/jneurosci.1787-21.2022
date: 2026-12-25
entry: baratham-2022
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-6
    protocol: pilot-20
  runner:
[... 350 more lines not kept]
```

**Agent calls Bash**

```bash
cat $TMPDIR/a_ab
```

```
electrodes". An assumption; all four combinations are run.
  - UoI Lasso is written out in csep.py, as pyuoi 1.1.1 does not install on this Python, with that package's
    default settings (24 selection and 24 estimation resamples, 48 penalties down to 0.001 of the largest).
    The paper gives no settings. An assumption.
  - Four placements in three rats are used, not five in four, and each tone has 20 presentations, not
    25. The tone sequence of the two R6 recordings is taken from the other two files.
- claim: fig3c-lower-frequencies-spread
  outcome: partially_reproduced
  notebook: reproduce_baratham_2022.ipynb
  output: claim:fig3c-lower-frequencies-spread
  assumed: true
  seed_sensitive: true
  notes: The directions are the file's y and x, as the claim does not depend on which is dorsoventral.
    Along y chi-squared is 46.7, p = 2e-9, medians 0.500, 0.475, 0.489, 0.471 and 0.238, rank correlation
    -0.90, which meets the criterion under every reading and seed. Along x chi-squared is 23.0, p = 1e-4,
    medians 0.142, 0.157, 0.203, 0.241 and 0.101, rank correlation 0.00, which does not. Over the five
    seeds the rank correlation along x is 0.00, 0.00, 0.00, -0.10 and 0.00, so the seed plus 3000 would
    give a full reproduction. With each neighbour as a sample the outcome is partial under every seed.
    The other readings of [G], fitted under the seed of fig3-model-fit-quality, give -0.10 to -0.20 along
    x with sample (a). Open question for the paper's authors - is the sample one value per electrode or
[... 369 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/baratham-2022/csep.py
```

```
"""Loading and measures for CRCNS ac-7 (Baratham et al., 2022).

Letters in brackets, such as [S], are the shared methods in the header of
claims/baratham-2022.yaml, which cites the paper and its code for each. Choices that the
claims file and the paper leave open are marked ASSUMPTION here and in the notebook.
Choices that cannot change a result are marked STANDARD.
"""
import concurrent.futures as cf
import time
import zlib

import fsspec
import h5py
import numpy as np
import requests
from scipy import fft as sfft
from scipy.interpolate import CubicSpline

DATASET, VERSION = "crcns:ac-7", "unversioned"   # CRCNS keeps one copy; the notebook gives MD5 sums
BASE = "https://crcnsarchive.s3-us-west-2.amazonaws.com/ac-7/live/"
[... 554 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la executed/baratham-2022* 2>&1; ls attempts | head -5; cd entries/baratham-2022; python3 - <<'E' > $TMPDIR/nb.txt
import json
nb=json.load(open('reproduce_baratham_2022.ipynb'))
for i,c in enumerate(nb['cells']):
    print(f"\n#### {i} {c['cell_type']} {c['metadata'].get('tags','')} id={c.get('id')}")
    print(''.join(c['source']))
E
cd $TMPDIR; wc nb.txt; split -C 28000 nb.txt n_; ls; cat n_aa
```

```
total 992
drwxr-xr-x 3 runner runner   4096 Dec 25 19:14 .
drwxr-xr-x 3 runner runner   4096 Dec 25 19:59 ..
-rw-r--r-- 1 runner runner    321 Dec 25 19:14 .clean-run.json
drwxr-xr-x 5 runner runner   4096 Dec 25 18:33 .venv
-rw-r--r-- 1 runner runner 994178 Dec 25 19:14 reproduce_baratham_2022.ipynb
-rw-r--r-- 1 runner runner    175 Dec 25 19:14 result.json
adams-2017-01.yaml
aimon-2019-01.yaml
alasfour-2024-01.yaml
allen-2026-01.yaml
alonso-2020-01.yaml
  1509  15101 105613 nb.txt
-home-runner-work--temp
-home-runner-work-encore-registry-encore-registry
a_aa
a_ab
bash-edit-diff
n_aa
n_ab
[... 404 more lines not kept]
```

**Agent calls Bash**

```bash
cat $TMPDIR/n_ab
```

```
t, m, _ = grand("fig1-hg-exceeds-5sd", amp, mode, s)
            fr, r = over5(t, amp)
            print(f"{name}, reading {mode}, seed {s}: {100 * fr.mean():.1f}% of presentations above 5 SD (n {len(fr)} electrodes x 20); electrodes with more than half {int((fr > .5).sum())}; "
                  f"component means {rnd(comp(m), 2).tolist()}" + ("; by recording " + str({n: round(100 * fr[r == i].mean(), 1) if (r == i).any() else None for i, n in enumerate(RECS)}) if s == 0 else ""))

#### 36 markdown  id=dc8ac996
**Result: reproduced, on an assumption.** High gamma has the largest mean response, and at 0 dB 60.8% of single presentations of the best tone exceed 5 SD (69.7% under tuning reading a). It rests on the level: at -10 dB, the level that the code's `amp == '7'` selects in these files, the share is 30.5% and the claim would hold in part, as 66 electrodes still pass one half. R6_B16 is far below the others (19.7%).

#### 37 markdown  id=a3561e0b
### fig1-low-frequencies-unmodulated

> Frequencies below 10 Hz show little to no modulation by the tones.

#### 38 code ['claim:fig1-low-frequencies-unmodulated'] id=d09fc4b7
low = np.flatnonzero(CFS < 10)
for amp, name in ((7, "0 dB"), (6, "-10 dB")):
    for mode in MODES:
        for s in range(5 if (amp, mode) == (7, "b") else 1):
            t, m, _ = grand("fig1-low-frequencies-unmodulated", amp, mode, s)
            print(f"{name}, reading {mode}, seed {s}: bins below 10 Hz {m[low].min():.2f} to {m[low].max():.2f}; lowest component mean {min(comp(m)):.2f}; "
[... 357 more lines not kept]
```

**Agent calls Bash**

```bash
cat $TMPDIR/n_ac
```

```
Each tuned electrode's single-trial responses are modelled from the other electrodes with UoI Lasso [G]. The package `pyuoi` does not install on this Python, so the algorithm is written out in `csep.py` with that package's default settings, and checked on made input. In each claim the adopted reading is fitted under the claim's own seeds. The other readings are fitted once and shared.

#### 71 markdown  id=c62a3ced
### fig3-model-fit-quality

> The sparse linear models of single-trial responses at one electrode from the other electrodes fit well, with R2 above 0.9 for every fit.

#### 72 code ['claim:fig3-model-fit-quality'] id=74add1ff
def responses(which, k):
    """Recording -> channels x trials for one measure. which a: +/-5 ms around the peak; b: 10-20 ms maximum."""
    c, m = ("rpk", "muapk") if which == "a" else ("r20", "mua20")
    return {n: D[n][c][:, :, k] if k < 5 else D[n][m][:, :, k - 5] for n in RECS}

FIT = {}
def fit(reg, which, k, s=0, claim="fig3-model-fit-quality"):
    """All models of one measure k under one reading: tuned electrodes by recording, and weights and R2.
    In every Figure 3 claim the adopted reading is fitted under the claim's own seeds; the other
    readings are shared and use the seed of fig3-model-fit-quality."""
    if (reg, which, k, s, claim) not in FIT:
        sd = seeds(claim)[s]
[... 372 more lines not kept]
```

**Agent calls Bash**

```bash
cat $TMPDIR/n_ad; date -u
```

```
M, H, keep = [], [], []
    for i in np.flatnonzero(t):
        f = qmax[i] if bf == "Qmax" else int(np.abs(lf - np.log2(b6 * 1000)).argmin()) if np.isfinite(b6 := BF[sc, "a", "i"][i, 2]) else -1
        if f < 0: continue
        thr = B[sc][i, 2, f]
        inside = np.arange(8) >= thr if np.isfinite(thr) else np.zeros(8, bool)
        pk = None if peak == "each" else hgpk(AVG[i, f * 8 + 7])
        z = np.stack([spectrum(i, f, a, pk)[b200] for a in range(8)])
        m, h = z.max(1), CFS[b200][z.argmax(1)]
        if m[inside].max(initial=-1) <= 3 or (np.arange(8) >= AB[sc.split("-")[0]][i, 2]).sum() <= 2:
            continue
        m, h = np.where(inside, m, np.nan), np.where(inside, h, np.nan)
        rg = lambda v: (v - np.nanmin(v)) / np.ptp(v[inside]) if inside.sum() > 1 and np.ptp(v[inside]) > 0 else np.full(8, np.nan)
        M.append(rg(m)); H.append(rg(h)); keep.append(i)
    return np.array(M).reshape(-1, 8), np.array(H).reshape(-1, 8), np.array(keep, int), int(t.sum())
def judge(M, H):
    m, h = np.nanmean(M, 0)[2:], np.nanmean(H, 0)[2:]
    m, h = rnd(m, 2), rnd(h, 2)
    v = np.isfinite(m) & np.isfinite(h)
    full = v.all() and (np.diff(m) > 0).all() and (np.diff(h) > 0).all()
[... 324 more lines not kept]
```

**Agent calls Bash**

```bash
split -C 28000 claims/baratham-2022.yaml $TMPDIR/c_; cat $TMPDIR/c_aa
```

**Agent calls Bash**

```bash
cat $TMPDIR/c_ab
```

```
# Claims for Baratham et al. (2022), "Columnar Localization and Laminar Origin of Cortical Surface
# Electrical Potentials", J Neurosci.
#
# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub
# Actions"), 2026-12-25, protocol as stated in docs/protocol.md. The dataset's data and files
# were not looked at; only its published description (CRCNS ac-7, version 0.6) was read.
#
# Text read: the version of record, as the PubMed Central web page flattened to text, main text
# with Materials and Methods, legends and Table 1. The paper cites no supplement. No PDF was
# supplied, so figures and their axes were not seen; every value used here is printed in the text
# or a legend. The text prints the sample size at -40 dB in Figure 5c as an ellipsis.
#
# Code read: https://github.com/BouchardLab/OriginsOfECoG at commit
# 199ab7cc7d6fa1c8cf899868572d031a83a05d55. It holds the column model (cortical-column/), the
# spectral preprocessing (analysis/io_tools/) and the spectrum and simulation figures
# (analysis/simulation_analysis/). It does NOT hold code for the frequency response areas, their
# boundaries, best frequency by Eq. 6, bandwidth, the tuning permutation test, the UoI Lasso fits,
# the statistical tests, the L2 regressions of Figures 6 and 7, or the thresholding of multiunit
# activity (it calls mua_signal and mua_rate, which are not in the repository).
#
[... 358 more lines not kept]
```

```
CSEP component.
  source: Figure 3c; Results, CSEPs are anisotropically localized to a cortical column, paragraph 3
  quote: the parameter values were significantly greater in the dorsoventral than the anteroposterior
    direction for all CSEP components (Wilcoxon signed-rank test, p < 10 −4-10−28 )
  statistics:
  - about: DV against AP weights, largest p over components
    test: Wilcoxon signed-rank test
    p: 0.0001
    p_relation: "<"
  - about: DV against AP weights, smallest p over components
    test: Wilcoxon signed-rank test
    p: 1.0e-28
    p_relation: "<"
  criterion: Weights of [G] at 200 um, paired by target electrode, dorsoventral against
    anteroposterior, by a two-sided Wilcoxon signed-rank test per component. The paper does not say
    which weights are paired. Readings are (a) the mean of the two neighbours on each axis at 200 um,
    the distance its next test uses, and (b) the mean over all distances on each axis. No alpha or
    sidedness is stated; 0.05, two-sided, is the standard choice. The orientation of the grid must be
    known. Reproduced when dorsoventral is larger with p < 0.05 for all five components, partially
    reproduced for three or four.
[... 341 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i -E "1\.8 ?mm|0\.4 ?mm|dorsoventral|anteroposterior|grid|placement|contacts|baseline|single amplitude|200 ?.m |silence" paper/10.1523*.txt | cut -c1-1500; grep -n -i -E "electrode|orient|baseline|grid|posterior|x |poly" paper/ac-7*.txt | cut -c1-600
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'E' > $TMPDIR/out.txt
import json
nb=json.load(open('executed/baratham-2022/reproduce_baratham_2022.ipynb'))
for i,c in enumerate(nb['cells']):
    if c['cell_type']=='code':
        print(f"\n#### {i} {c['metadata'].get('tags','')}")
        for o in c['outputs']:
            print(''.join(o.get('text',''))) if 'text' in o else None
E
wc $TMPDIR/out.txt; cat executed/baratham-2022/*.json; ls questions | head -3; cat questions/README.md | head -60; cat questions/tuna-2025.yaml | head -40; ls attempts/*-01.yaml | head -400 | xargs grep -l "round: 1" | head -3; nproc; free -g|head -2
```

```
1348  20341 145180 /tmp/claude-1001/out.txt
{
 "entry": "baratham-2022",
 "python": "3.13",
 "results": [
  {
   "notebook": "reproduce_baratham_2022.ipynb",
   "ok": true,
   "seconds": 2440,
   "error": null
  }
 ]
}
README.md
adams-2017.yaml
aimon-2019.yaml
# Questions

`<dandiset>.yaml` holds an attempt's questions to a reader: places where the author or a verifier
believes the claims file misreads the paper (docs/protocol.md, "Author", step 1.6, and "Hand over for
[... 50 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import os
t=open(os.environ['TMPDIR']+'/out.txt').read()
import re
p=re.split(r'\n#### (\d+) ',t)
d={int(p[i]):p[i+1] for i in range(1,len(p),2)}
for k in (1,3,12,13,15,17,21,28,29,35,48,53,72): print('####',k,d[k][:7500])
E
```

```
#### 1 
[loading and spectral reduction: 13.4 min since the start]


#### 3 ['sanity']
Recordings (ECoG series only)
recording  channels  samples     rate_Hz  minutes     grid_um unit  tones_by_mark  trials_table
   R6_B10        64 17993165 12207.03125     24.6 1400 x 1400 volt           4800         False
   R6_B16        64 17834473 12207.03125     24.4 1400 x 1400 volt           4800         False
  R18_B12        64 18029786 12207.03125     24.6 1400 x 1400 volt           4800          True
   R32_B7       128 17860806 12207.03125     24.4 3000 x 1400 volt           4800          True
Channels in total: 320 ; the paper: five placements of 128, 333 tuned in high gamma
Raw SD per channel (uV), min, median, max: {'R6_B10': [47.1, 126.7, 1616.7], 'R6_B16': [49.0, 226.0, 1508.9], 'R18_B12': [2.4, 184.4, 1649.5], 'R32_B7': [171.6, 456.2, 1410.7]}
Mark track range: {'R6_B10': [-0.08, 1.25], 'R6_B16': [-0.08, 1.25], 'R18_B12': [-0.07, 1.24], 'R32_B7': [-0.05, 0.96]}
Onsets found at mark thresholds 0.25, 0.5, 0.75: {'R6_B10': [4800, 4800, 4800], 'R6_B16': [4800, 4800, 4800], 'R18_B12': [4800, 4800, 4800], 'R32_B7': [4800, 4800, 4800]}
Interval between onsets (s), min and max: {'R6_B10': [0.3, 0.3001], 'R6_B16': [0.3, 0.3001], 'R18_B12': [0.3, 0.3001], 'R32_B7': [0.3, 0.3001]}
R18_B12: trials table against mark onsets -0.088 to -0.000 ms; 30 frequencies 500 to 32000 Hz, amplitude codes [1, 2, 3, 4, 5, 6, 7, 8], presentations per tone 20 to 20; stored baseline [0.1, 0.18] s after onset
R32_B7: trials table against mark onsets -0.088 to -0.000 ms; 30 frequencies 500 to 32000 Hz, amplitude codes [1, 2, 3, 4, 5, 6, 7, 8], presentations per tone 20 to 20; stored baseline [0.1, 0.18] s after onset
R18_B12 and R32_B7 have the same tone sequence: True

[... 224 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import os
t=open(os.environ['TMPDIR']+'/out.txt').read()
import re
p=re.split(r'\n#### (\d+) ',t)
d={int(p[i]):p[i+1] for i in range(1,len(p),2)}
for k in (75,78,81,84,88,92,95,102,108,130,138): print('####',k,d[k][:9000])
E
```

```
<persisted-output>
Output too large (30.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/27e54c8f-e658-46c2-9667-acfa3bf994e6/tool-results/bhybekgqd.txt

Preview (first 2KB):
#### 75 ['claim:fig3-weights-localized']
Share of weight magnitude at the four neighbours (%); paper 70
regressors response pooling  beta  gamma  high gamma  ultra-high gamma  tMuA  mean  every component 63-77 positions with nonzero median
         a        a       a  98.4  100.0        95.8              92.8  85.5  94.5                  False               [7, 4, 8, 9, 6]
         a        a       b 100.0  100.0       100.0             100.0 100.0 100.0                  False                              
         a        a       c  57.5   64.1        62.4              59.0  53.0  59.2                  False                              
         a        b       a  97.4   99.7        98.7              94.0  99.9  98.0                  False               [8, 5, 6, 8, 3]
         a        b       b 100.0  100.0       100.0             100.0 100.0 100.0                  False                              
         a        b       c  57.6   63.4        64.6              61.6  55.9  60.6                  False                              
         b        a       a  98.1  100.0        96.7              97.8  82.5  95.0                  False             [8, 4, 8, 12, 15]
         b        a       b 100.0  100.0       100.0             100.0 100.0 100.0                  False                              
         b        a       c  57.6   64.2        63.3              58.2  48.4  58.3                  False                              
         b        b       a  98.4   99.4        98.1              98.0  85.2  95.8                  False             [8, 5, 6, 10, 10]
         b        b       b 100.0  100.0       100.0             100.0 100.0 100.0                  False                              
         b        b       c  5
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
cd attempts; grep -l "^verifications" *.yaml | wc -l; f=$(grep -l "^verifications" $(ls -t *.yaml) | xargs grep -l "pilot-20" | head -1); echo $f; sed -n '/^verifications/,/^findings/p' $f | head -90; cd ..; grep -n -A60 '"verifications"' schemas/attempt*.json | head -150; grep -n "seed_sensitive\|assumed" schemas/attempt*.json; ls questions/*.yaml | xargs grep -l "verifier" | head -2; ls schemas; sed -n 1,60p tools/entry.py
```

```
587
zynudheen-2026-01.yaml
verifications:
- date: '2026-12-12'
  kind: agent
  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
  reviewed: The first executed notebook with the conclusion cells and the summary removed, the helper
    module and the claims file, with the paper's full text. The verifier tested the Friedman, Tukey-Kramer
    on ranks, contrast, categorise and band_counts helpers on synthetic data and the kernel's actual
    standard deviation. It had no attempt record and took the claims from the claims file. Its report is
    transcripts/zynudheen-2026/verifier-1-report.md.
  results:
  - claim: methods-units-bees
    agrees: true
    outcome: reproduced
    reason: Cell 16 gives 140 units flagged included_in_analysis in the 43 Table S2 bees. Over all 45
      bees it is 146 units, also within 140 +- 14 and 43 +- 4.3.
    response: No change.
  - claim: supp-table-s2-depth
    agrees: true
[... 206 more lines not kept]
```

**Agent calls Bash**

```bash
cd /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/27e54c8f-e658-46c2-9667-acfa3bf994e6/tool-results/; split -C 26000 bhybekgqd.txt $TMPDIR/o_; tail -c +2000 $TMPDIR/o_aa
```

```
3]

Seeds, regressors a, response a, mean over components for pooling a, b, c: [[94.5, 100.0, 59.2], [88.6, 100.0, 59.0], [92.2, 99.6, 58.4], [94.4, 99.7, 59.9], [93.9, 100.0, 59.5]]
Pooling c by recording: {'R6_B10': [53.1, 52.0, 57.6, 54.8, 42.1], 'R6_B16': [58.4, 58.6, 64.9, 59.7, 62.5], 'R18_B12': [59.0, 63.8, 66.6, 62.0, 74.3], 'R32_B7': [57.5, 71.5, 61.6, 57.7, 52.8]}
If weight were spread evenly over all relative positions with an electrode, the four would hold 0.9 %
Relative positions with an electrode: 464


#### 78 ['claim:fig3c-dv-exceeds-ap']
Wilcoxon signed-rank, two-sided, weights along y against along x, regressors a, response a
         weights recordings        component   n  median along x  median along y  share y > x        p
       a: 200 um        all             beta 265           0.161             0.5        0.691 4.32e-11
       a: 200 um        all            gamma 288           0.171           0.496        0.663 3.15e-11
       a: 200 um        all       high gamma 267           0.208           0.494        0.625 1.64e-07
       a: 200 um        all ultra-high gamma 228           0.251            0.47        0.627 4.09e-09
       a: 200 um        all             tMuA  89           0.114           0.217        0.528  0.00191
       a: 200 um     R6_B10             beta  61               0           0.515        0.902 9.05e-10
       a: 200 um     R6_B10            gamma  63         0.00264           0.516        0.873 2.37e-09
       a: 200 um     R6_B10       high gamma  63          0.0151           0.588        0.937 8.58e-11
       a: 200 um     R6_B10 ultra-high gamma  62          0.0407           0.566        0.919 7.53e-11
[... 223 more lines not kept]
```

**Agent calls Bash**

```bash
cat $TMPDIR/o_ab; python3 - <<'E'
import os,re
t=open(os.environ['TMPDIR']+'/out.txt').read()
p=re.split(r'\n#### (\d+) ',t)
d={int(p[i]):p[i+1] for i in range(1,len(p),2)}
for k in (56,65,68,105): print('####',k,d[k][:5000])
E
date -u; ls $TMPDIR/../ ; ls executed/baratham-2022/.venv/bin | head -40
```

```
without the 35 Hz file; Qmax, peak once, [A] first-b: intermediate points minus unity, simulation +0.00, recordings +0.34, same side True; simulated points within the SD 4 of 7

without the 35 Hz file; Qmax, peak once, [A] discrete-a: intermediate points minus unity, simulation +0.00, recordings +0.43, same side True; simulated points within the SD 7 of 7
without the 35 Hz file; Qmax, peak once, [A] discrete-b: intermediate points minus unity, simulation +0.00, recordings +0.43, same side True; simulated points within the SD 7 of 7
without the 35 Hz file; Qmax, peak once, [A] steepest-a: intermediate points minus unity, simulation +0.00, recordings -0.76, same side False; simulated points within the SD 5 of 7
without the 35 Hz file; Qmax, peak once, [A] steepest-b: intermediate points minus unity, simulation +0.00, recordings -0.76, same side False; simulated points within the SD 5 of 7
without the 35 Hz file; Eq6, peak each, [A] first-a: intermediate points minus unity, simulation +0.00, recordings +0.28, same side True; simulated points within the SD 4 of 7

without the 35 Hz file; Eq6, peak each, [A] first-b: intermediate points minus unity, simulation +0.00, recordings +0.23, same side True; simulated points within the SD 4 of 7
without the 35 Hz file; Eq6, peak each, [A] discrete-a: intermediate points minus unity, simulation +0.00, recordings +0.35, same side True; simulated points within the SD 4 of 7
without the 35 Hz file; Eq6, peak each, [A] discrete-b: intermediate points minus unity, simulation +0.00, recordings +0.31, same side True; simulated points within the SD 5 of 7

without the 35 Hz file; Eq6, peak each, [A] steepest-b: intermediate points minus unity, simulation +0.00, recordings +0.30, same side True; simulated points within the SD 5 of 7
without the 35 Hz file; Eq6, peak once, [A] first-a: intermediate points minus unity, simulation +0.00, recordings +0.29, same side True; simulated points within the SD 6 of 7
without the 35 Hz file; Eq6, peak
[... 231 more lines not kept]
```

**Agent**

Plan: fix the neighbour-weight bug, run the outputs the verifier asked for, then update the record. First I'll check the undescribed simulation series and network access.

**Agent calls Bash**

```bash
date -u; cd entries/baratham-2022; mkdir -p $TMPDIR/dev; cat > $TMPDIR/dev/look.py <<'E'
import sys; sys.path.insert(0,sys.argv[1])
import csep,h5py
for n in ("simulation_ecp_layers","simulation_ecp_slices","ampl_vary_20hz"):
    h=csep.open_nwb(n)
    print("=====",n)
    def f(k,o):
        if isinstance(o,h5py.Dataset): print(k,o.shape,o.dtype,dict(o.attrs) if len(o.attrs)<5 else '')
        elif len(o.attrs): print(k,'GROUP',{a:v for a,v in o.attrs.items() if a in('comments','description','neurodata_type')})
    h.visititems(f)
E
../../executed/baratham-2022/.venv/bin/python -I $TMPDIR/dev/look.py $PWD 2>&1 | cut -c1-260 | grep -v specifications | head -150
```

```
Fri Dec 25 20:01:01 UTC 2026
===== simulation_ecp_layers
acquisition/1i GROUP {'neurodata_type': 'LFP'}
acquisition/1i/ECoG GROUP {'comments': 'no comments', 'description': 'no description', 'neurodata_type': 'ElectricalSeries'}
acquisition/1i/ECoG/data (599680, 1) float64 {'conversion': np.float64(1.0), 'resolution': np.float64(0.0), 'unit': 'volt'}
acquisition/1i/ECoG/electrodes (1,) int64 
acquisition/1i/ECoG/starting_time () float64 {'rate': np.float64(10000.0), 'unit': 'Seconds'}
acquisition/1i/ECoG_i GROUP {'comments': 'no comments', 'description': 'no description', 'neurodata_type': 'ElectricalSeries'}
acquisition/1i/ECoG_i/data (599680, 100) float64 {'conversion': np.float64(1.0), 'resolution': np.float64(0.0), 'unit': 'volt'}
acquisition/1i/ECoG_i/electrodes (4,) int64 
acquisition/1i/ECoG_i/starting_time () float64 {'rate': np.float64(10000.0), 'unit': 'Seconds'}
acquisition/1i/Poly GROUP {'comments': 'no comments', 'description': 'no description', 'neurodata_type': 'ElectricalSeries'}
acquisition/1i/Poly/data (599680, 19) float64 {'conversion': np.float64(1.0), 'resolution': np.float64(0.0), 'unit': 'volt'}
acquisition/1i/Poly/electrodes (20,) int64 
acquisition/1i/Poly/starting_time () float64 {'rate': np.float64(10000.0), 'unit': 'Seconds'}
acquisition/2e GROUP {'neurodata_type': 'LFP'}
acquisition/2e/ECoG GROUP {'comments': 'no comments', 'description': 'no description', 'neurodata_type': 'ElectricalSeries'}
acquisition/2e/ECoG/data (599680, 1) float64 {'conversion': np.float64(1.0), 'resolution': np.float64(0.0), 'unit': 'volt'}
acquisition/2e/ECoG/starting_time () float64 {'rate': np.float64(10000.0), 'unit': 'Seconds'}
acquisition/2e/ECoG_i GROUP {'comments': 'no comments', 'description': 'no description', 'neurodata_type': 'ElectricalSeries'}
[... 131 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; python3 - <<'E'
p='csep.py'; s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
r('''def analyse_channel(x, onsets, cond, do_mua=True, do_notch=False):
    """Reduce one channel to what the claims use.

    Returns: bl_mean, bl_sd per bin, baseline 100 to 300 ms after onset [Z]; avg,''','''def analyse_channel(x, onsets, cond, do_mua=True, do_notch=False, notch_too=False):
    """Reduce one channel to what the claims use.

    Returns: bl_mean, bl_sd per bin, baseline 100 to 300 ms after onset [Z]; bl2_mean, bl2_sd, the same
    for 100 to 180 ms, the baseline rows stored in R18_B12 and R32_B7; avg,''')
r('''gamma during the stimulus; and the same r20 and rpk for thresholded activity [M](b)."""''','''gamma during the stimulus, and hg50_b2, the same against the second baseline; the same r20 and
    rpk for thresholded activity [M](b); and silent5, the share of trials in which high gamma
    exceeds 5 in a 50 ms window of silence, 150 to 200 ms after onset. notch_too: also avg_n,
    bln_mean and bln_sd, computed after the 60 Hz notch of the code."""''')
r('''    X = sfft.rfft(np.concatenate([x - x.mean(), np.zeros(n - len(x), "f4")]).astype("f4"))
    if do_notch:
        X = notch(X, df)
''','''    X = sfft.rfft(np.concatenate([x - x.mean(), np.zeros(n - len(x), "f4")]).astype("f4"))
    if do_notch:
        X = notch(X, df)
    count = np.bincount(cond, minlength=240)[:, None]
''')
r('''    mu, sd = np.empty(54), np.empty(54)
    for k in range(54):
        a = band_amplitude(X, df, m, k)
        b = a[B]
        mu[k], sd[k] = b.mean(dtype="f8"), b.std(dtype="f8")
        Z[:, :, k] = (a[W] - mu[k]) / sd[k]
''','''    mu, sd, mu2, sd2 = np.empty((4, 54))
    hg2, quiet = np.zeros((nt, 21)), np.zeros((nt, 21))
    for k in range(54):
        a = band_amplitude(X, df, m, k)
        b = a[B]
        mu[k], sd[k] = b.mean(dtype="f8"), b.std(dtype="f8")
        mu2[k], sd2[k] = b[:, :32].mean(dtype="f8"), b[:, :32].std(dtype="f8")
        w = a[W]
        Z[:, :, k] = (w - mu[k]) / sd[k]
        if k in CIDX[2]:
            hg2 += (w[:, PRE:PRE + 21] - mu2[k]) / sd2[k] / len(CIDX[2])
            quiet += (b[:, 20:41] - mu[k]) / sd[k] / len(CIDX[2])
''')
r('''    avg /= np.bincount(cond, minlength=240)[:, None, None]
''','''    avg /= count[:, None]
''')
r('''    out = dict(bl_mean=mu, bl_sd=sd, avg=avg, r20''','''    out = dict(bl_mean=mu, bl_sd=sd, bl2_mean=mu2, bl2_sd=sd2, hg50_b2=hg2.max(1),
               silent5=float((quiet.max(1) > 5).mean()), avg=avg, r20''')
r('''        out["mua_rate"] = np.array(tot)
    return out
''','''        out["mua_rate"] = np.array(tot)
    if notch_too:
        X = notch(X, df)
        an, mn, sn = np.zeros_like(avg), np.empty(54), np.empty(54)
        for k in range(54):
            a = band_amplitude(X, df, m, k)
            mn[k], sn[k] = a[B].mean(dtype="f8"), a[B].std(dtype="f8")
            y = np.zeros((240, Z.shape[1]))
            np.add.at(y, cond, (a[W] - mn[k]) / sn[k])
            an[:, :, k] = y / count
        out.update(avg_n=an, bln_mean=mn, bln_sd=sn)
    return out
''')
r('''onsets"], cond, {}) for n''','''onsets"], cond, dict(notch_too=n == "R32_B7")) for n''')
# weights
r('''regressors; targets: channels to explain. Returns weights (targets x channels) and test R2."""''','''regressors; targets: channels to explain. Returns weights (targets x channels) and test R2. A
    channel that was a regressor and was not selected has weight 0. One that was not offered to the
    model has no weight: it is nan, as is the target."""''')
r('''            W[t] = 0
            W[t, r], R2[t] = uoi_lasso(M, t, r)
            W[t, t] = np.nan
''','''            W[t, r], R2[t] = uoi_lasso(M, t, r)
''')
r('''    shuffled together; b: along frequency within each amplitude, then along amplitude within
    each frequency."""''','''    shuffled together; b: along frequency within each amplitude, then along amplitude within
    each frequency. The second step of b cannot change the statistic, which averages over
    amplitudes, so b is in effect a shuffle along frequency within each amplitude."""''')
open(p,'w').write(s)
E
sed -n '/^def analyse_channel/,/^def job/p' csep.py | head -120
cat > $TMPDIR/dev/load.py <<'E'
import sys,os,time,pickle,resource
for v in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS"): os.environ[v]="1"
sys.path.insert(0,sys.argv[1])
import numpy as np, csep
from concurrent.futures import ProcessPoolExecutor
if __name__=="__main__":
    if sys.argv[2]=="test":
        m=csep.load_meta("R32_B7"); s=m; F=np.unique(s["frq"]); cond=np.searchsorted(F,s["frq"])*8+s["amp"]-1
        t=time.time(); x=csep.read_channel(m,0); print("read",time.time()-t); t=time.time()
        for kw in ({},dict(notch_too=True)):
            t=time.time(); r=csep.analyse_channel(x,m["onsets"],cond,**kw); print(time.time()-t,{k:np.shape(v) for k,v in r.items()})
        print(r["silent5"], resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
    else:
        t=time.time(); pool=ProcessPoolExecutor(4)
        meta,F,cond,D=csep.load_all(pool)
        sims=dict(zip(csep.SIMS,pool.map(csep.load_simulation,csep.SIMS)))
        pickle.dump((meta,F,cond,D,sims),open(sys.argv[3],"wb"),4); print("min",(time.time()-t)/60)
E
../../executed/baratham-2022/.venv/bin/python -I $TMPDIR/dev/load.py $PWD test; date -u
```

```
Fri Dec 25 20:01:34 UTC 2026
def analyse_channel(x, onsets, cond, do_mua=True, do_notch=False, notch_too=False):
    """Reduce one channel to what the claims use.

    Returns: bl_mean, bl_sd per bin, baseline 100 to 300 ms after onset [Z]; bl2_mean, bl2_sd, the same
    for 100 to 180 ms, the baseline rows stored in R18_B12 and R32_B7; avg, the mean z-score
    for each of the 240 tones, -5 to 55 ms, 54 bins; per trial, for the five components of [B]:
    r20, the maximum 10 to 20 ms after onset [F], rpk, the mean +/-5 ms around the channel's
    peak time [P], taken from its high gamma averaged over all trials; hg50, the maximum of high
    gamma during the stimulus, and hg50_b2, the same against the second baseline; the same r20 and
    rpk for thresholded activity [M](b); and silent5, the share of trials in which high gamma
    exceeds 5 in a 50 ms window of silence, 150 to 200 ms after onset. notch_too: also avg_n,
    bln_mean and bln_sd, computed after the 60 Hz notch of the code."""
    n = fast_length(len(x))
    m = int(round(n * FR / FS))
    df = FS / n
    sd_raw = float(x.std())
    X = sfft.rfft(np.concatenate([x - x.mean(), np.zeros(n - len(x), "f4")]).astype("f4"))
    if do_notch:
        X = notch(X, df)
[... 63 more lines not kept]
```

**Agent**

The bug fix and the new measures work on one channel. Next is one full load, cached outside the repo, so I can develop the rest without downloading again.

**Agent calls Bash**

```bash
../../executed/baratham-2022/.venv/bin/python -I $TMPDIR/dev/load.py $PWD all $TMPDIR/dev/cache.pkl; ls -la $TMPDIR/dev; date -u
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/sim.py <<'E'
import sys; sys.path.insert(0,sys.argv[1])
import csep,numpy as np
for n in ("simulation_ecp_layers","simulation_ecp_slices","ampl_vary_20hz"):
    h=csep.open_nwb(n); el=h["general/extracellular_ephys/electrodes"]
    print(n,list(h["acquisition"]))
    g=h["acquisition/Raw"]
    for k in g: print("  ",k,g[k]["data"].shape,"electrode refs",g[k]["electrodes"].shape,g[k].attrs["description"])
    print("  table:",{k:(el[k][:].tolist() if k!="group" else '') for k in ("x","y","z","location","group_name")})
    for k in ("notes","session_id","experiment_description","surgery","pharmacology"):
        if "general/"+k in h: print("  ",k,h["general/"+k][()])
    print("  ",h["session_description"][()], h["session_start_time"][()], list(h["processing/Hilb_54bands"]))
E
../../executed/baratham-2022/.venv/bin/python -I $TMPDIR/dev/sim.py $PWD | cut -c1-900
```

```
min 11.968891902764637
total 1027248
drwxr-xr-x 2 runner runner       4096 Dec 25 20:14 .
drwx------ 7 runner runner       4096 Dec 25 20:02 ..
-rw-r--r-- 1 runner runner 1051883483 Dec 25 20:14 cache.pkl
-rw-r--r-- 1 runner runner       1027 Dec 25 20:01 load.py
-rw-r--r-- 1 runner runner        449 Dec 25 20:01 look.py
Fri Dec 25 20:14:32 UTC 2026
```

```
simulation_ecp_layers ['1i', '2e', '2i', '3e', '3i', '4e', '4i', '5e', '5i', '6e', '6i', 'Raw']
   ECoG (599680, 1) electrode refs (1,) no description
   ECoG_i (599680, 100) electrode refs (4,) no description
   Poly (599680, 19) electrode refs (20,) no description
  table: {'x': [12.5, -12.5, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0], 'y': [0.0, 0.0, 12.5, -12.5, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0], 'z': [0.0, 0.0, 0.0, 0.0, 0.0, 100.0, 200.0, 300.0, 400.0, 500.0, 600.0, 700.0, 800.0, 900.0, 1000.0, 1100.0, 1200.0, 1300.0, 1400.0, 1500.0, 1600.0, 1700.0, 1800.0, 1900.0, 2000.0], 'location': [b'1', b'2', b'3', b'4', b'1', b'1', b'2', b'3', b'4', b'5', b'6', b'7', b'8', b'9', b'10', b'11', b'12', b'13', b'14', b'15', b'16', b'17', b'18', b'19', b'20'], 'group_name': [b'ECoG_i', b'ECoG_i', b'ECoG_i', b'ECoG_i', b'ECoG', b'Poly', b'Poly', b'Poly', b'Poly', b'Poly', b'Poly', b'Poly', b'Poly', b'Poly', b'Poly', b'Poly', b'Poly', b'Poly', b'Poly', b'Poly', b'Poly', b'Poly', b'Poly', b'Poly', b'Poly']}
   notes b'None'
   session_id b'Simulation_v1'
   experiment_description b'wn_simulation_v0 Stimulus Experiment'
   surgery b'None'
   pharmacology b'None'
   b'foo' b'2020-07-28T12:55:44.133859-07:00' ['ECoG']
simulation_ecp_slices ['0', '1', '10', '11', '2', '3', '4', '5', '6', '7', '8', '9', 'Raw']
   ECoG (600000, 1) electrode refs (1,) no description
   ECoG_i (600000, 100) electrode refs (4,) no description
   Poly (600000, 20) electrode refs (20,) no description
  table: {'x': [12.5, -12.5, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0], 'y': [0.0, 0.0, 12.5, -12.5, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0], 'z': [0.0, 0.0, 0.0, 0.0, 0.0, 100.0, 200.0, 300.0, 400.0, 500.0, 600.0, 700.0, 800.0, 900.
[... 17 more lines not kept]
```

**Agent**

The cache is ready. Now I'll write the notebook's code changes as a patch script and test them on the cached data, fitting only the main reading of the models.

**Agent calls Bash**

```bash
date -u; cp reproduce_baratham_2022.ipynb $TMPDIR/dev/orig.ipynb; cat > $TMPDIR/dev/patch.py <<'E'
import json,sys
src,dst=sys.argv[1:3]
nb=json.load(open(src)); C={c["id"]:c for c in nb["cells"]}
def r(i,a,b,n=1):
    s="".join(C[i]["source"]); assert s.count(a)==n,(i,s.count(a),a); C[i]["source"]=s.replace(a,b).splitlines(True)
def add(i,b): C[i]["source"]=("".join(C[i]["source"]).rstrip("\n")+"\n"+b.strip("\n")).splitlines(True)
def after(i,id_,src,tags=None,kind="code"):
    k=[c["id"] for c in nb["cells"]].index(i)
    c={"cell_type":kind,"id":id_,"metadata":{"tags":tags} if tags else {},"source":src.strip("\n").splitlines(True)}
    if kind=="code": c.update(execution_count=None,outputs=[])
    nb["cells"].insert(k+1,c); C[id_]=c

# ---- data check: series of the simulation files that nothing describes
after("25aec02a","5e21c0d4",'''
for n in ("simulation_ecp_layers", "simulation_ecp_slices", "ampl_vary_20hz"):
    h = csep.open_nwb(n)
    el = h["general/extracellular_ephys/electrodes"]
    group = np.array([g.decode() for g in el["group_name"][:]])
    for k in ("ECoG", "ECoG_i", "Poly"):
        g = h["acquisition/Raw/" + k]
        z = el["z"][:][group == k]
        print(f"{n}, {k}: {g['data'].shape[1]} columns of data, {g['electrodes'].shape[0]} electrodes referred to, z from {z.min():.0f} to {z.max():.0f}; description '{g.attrs['description']}'")
''',["sanity","finding-simulation-series"])

# ---- shared quantities
r("f0182cfa",'''seeds = lambda claim''','''# The recordings against the baseline rows that R18_B12 and R32_B7 store, 100 to 180 ms after onset, which the
# code would read. The files of R6 store none, so R6 keeps the Methods' baseline here.
BM2, BS2 = cat("bl2_mean"), cat("bl2_sd")
two = np.isin(rec, [i for i, n in enumerate(RECS) if meta[n]["has_trials"]])
BM2[~two], BS2[~two] = BM[~two], BS[~two]
def spectrum2(i, f, amp):
    a = (AVG[i, f * 8 + amp] * BS[i] + BM[i] - BM2[i]) / BS2[i]
    p = hgpk(a)
    return a[P0 + p - 2:P0 + p + 3].mean(0)
SPEC2 = np.stack([spectrum2(i, qmax[i], 7) for i in range(len(rec))])

# One channel of each near-identical pair of R32_B7 (data check), left out in a variant of Figure 3
_i = np.flatnonzero(rec == 3)
TWIN = np.zeros(len(rec), bool)
TWIN[_i[np.unique(np.argwhere(np.triu(np.corrcoef(cat("r20")[_i, :, 2]), 1) > 0.9998)[:, 1])]] = True
print("Left out in that variant, rows of R32_B7:", np.flatnonzero(TWIN[_i]).tolist())

seeds = lambda claim''')

# ---- tuning test: rate of false positives
add("4fbcf44e",'''
# How often the test calls an electrode tuned when tone frequency cannot matter: the frequencies of the trials are
# shuffled among the trials of each amplitude, for all electrodes alike, ten times.
rng = np.random.default_rng(csep.seed("tuned-electrode-counts", 1))
y, lev, fp = cat("r20")[:, :, 2], cond % 8, {m: [] for m in MODES}
for j in range(10):
    c = cond // 8
    for a in range(8):
        c[lev == a] = rng.permutation(c[lev == a])
    f0 = csep.fras(y[:, :, None], c * 8 + lev)[:, 0]
    for m in MODES:
        fp[m].append(csep.tuned_sets(f0, m, csep.seed("tuned-electrode-counts", 2 + j)).mean())
print("High gamma electrodes called tuned after the frequencies are shuffled among trials (%), mean of ten shuffles and range:",
      {m: (round(100 * np.mean(v), 1), rnd([100 * min(v), 100 * max(v)], 1).tolist()) for m, v in fp.items()})
''')

# ---- 47 Hz peak
add("e613d025",'''
# The local maximum at 47 Hz: the bin at 60 Hz in each recording, and R32_B7 after the code's notch
near60 = np.flatnonzero((CFS > 40) & (CFS < 90))
print("Bins (Hz):", rnd(CFS[near60], 1).tolist())
t = grand("fig1e-hg-peak")[0]
for i, n in enumerate(RECS):
    j = t & (rec == i)
    print(f"{n}: median baseline mean relative to the 47 Hz bin {rnd(np.median(BM[j][:, near60] / BM[j][:, near60[:1] + 1], 0), 2).tolist()}; mean z {rnd(SPEC[7][j].mean(0)[near60], 2).tolist()}")
i32 = np.flatnonzero(rec == 3)
notched = np.stack([(lambda a: a[P0 + hgpk(a) - 2:P0 + hgpk(a) + 3].mean(0))(a[qmax[i] * 8 + 7]) for i, a in zip(i32, D["R32_B7"]["avg_n"])])
S = SPEC[7].copy()
S[i32] = notched
report("R32_B7, as analysed", SPEC[7][t & (rec == 3)])
report("R32_B7, 60 Hz notch, same electrodes and tones", S[t & (rec == 3)])
report("All recordings, R32_B7 notched", S[t])
print("R32_B7, notched, mean z at the same bins:", rnd(S[t & (rec == 3)].mean(0)[near60], 2).tolist())
''')

# ---- 5 SD
add("3c9365b4",'''
t = grand("fig1-hg-exceeds-5sd")[0]
q = np.concatenate([np.atleast_1d(D[n]["silent5"]) for n in RECS])
print("Chance: share of 50 ms windows of silence (150 to 200 ms after onset) in which high gamma exceeds 5 SD (%):", round(100 * q[t].mean(), 2),
      "; by recording", {n: round(100 * q[t & (rec == i)].mean(), 2) for i, n in enumerate(RECS)}, "; largest electrode", round(100 * q[t].max(), 1))
h2 = cat("hg50_b2")
fr2 = np.array([((h2 if two[i] else HG50)[i, cond == qmax[i] * 8 + 7] > 5).mean() for i in np.flatnonzero(t)])
print(f"Stored baseline in R18_B12 and R32_B7, 0 dB: {100 * fr2.mean():.1f}% above 5 SD; by recording", {n: round(100 * fr2[rec[t] == i].mean(), 1) for i, n in enumerate(RECS)})
''')

# ---- all readings of tMuA under both tuning readings
for i in ("a32001e5","818386d2","7900b440","9414ce2c","23245963"):
    r(i,'(MUA.items() if mode == "b" else [("500-1100 Hz, 4 SD", MAIN)])','MUA.items()')
r("818386d2",'''print("All readings of tMuA, tuning b, reading first-a, weight a, average i:")''','''print("All readings of tMuA, reading first-a, weight a, average i:")''')
r("818386d2",''' & (tab.average == "i") & (tab.tuning == "b")].iloc[:, 4:]''',''' & (tab.average == "i")].iloc[:, 3:]''')
r("7900b440",'''print("p by reading of tMuA, tuning b:")
print(tab[tab.tuning == "b"].pivot(index="reading", columns="MuA reading", values="p").to_string())''','''for mode in MODES:
    print(f"p by reading of tMuA, tuning {mode}:")
    print(tab[tab.tuning == mode].pivot(index="reading", columns="MuA reading", values="p").to_string())''')
r("d36e0d37",'''print("Tuning a:", {sc: steps(sc, "a", MAIN) for sc in SC}, "; seeds''','''print("By the criterion, tuning a:", {sc: {n: steps(sc, "a", mk) for n, mk in MUA.items()} for sc in SC})
print("Seeds''')

# ---- orientation
add("89d88109",'''
for n, m in meta.items():
    print(n, f"spans {np.ptp(m['x']):.0f} um along x and {np.ptp(m['y']):.0f} um along y; an axis of 1800 um fits along x {bool(np.ptp(m['x']) >= 1800)}, along y {bool(np.ptp(m['y']) >= 1800)}")
''')

# ---- best tones from halves of the trials
add("83edcfcc",'''
half = [np.stack([np.bincount((cond // 8)[np.arange(4800) % 2 == j], h[np.arange(4800) % 2 == j], 30) / np.bincount((cond // 8)[np.arange(4800) % 2 == j], minlength=30) for h in HG50]).argmax(1) for j in (0, 1)]
o = np.abs(np.stack([np.log2(F[q][p[:, 0]] / F[q][p[:, 1]]) for q in half]))
far = d > 1.5
same = [np.sign(lf[q][p[:, 0]] - lf[q][p[:, 1]]) == np.sign(lf[qmax][p[:, 0]] - lf[qmax][p[:, 1]]) for q in half]
print(f"Q-max from odd and from even trials: of the {far.sum()} pairs, {int((o[:, far] > 1.5).all(0).sum())} exceed 1.5 octaves in both halves and {int((o[:, far] > 1.5).any(0).sum())} in at least one; "
      f"in both and in the same direction {int(((o > 1.5).all(0) & same[0] & same[1] & far).sum())}, by recording {[int(((o > 1.5).all(0) & same[0] & same[1] & far)[rec[p[:, 0]] == i].sum()) for i in range(4)]}")
t = T("b", seeds("fig2d-neighbours-differ")[0], [2])[:, 0]
print("Tuned electrodes with the same best tone in both halves:", {n: f"{int((half[0] == half[1])[t & (rec == i)].sum())} of {int((t & (rec == i)).sum())}" for i, n in enumerate(RECS)})
''')

# ---- bandwidth without tuning
add("23245963",'''
rng = np.random.default_rng(csep.seed("fig2i-median-bandwidth", 1))
for k in range(5):
    x = [csep.bandwidth(csep.boundary(rng.permuted(f.ravel()).reshape(30, 8), "first", "a"), lf) for f in FR[t[:, k], ks[k]]]
    print(f"Reference, FRAs with no tuning (entries shuffled), {COMPS[k]}, reading first-a: median {np.nanmedian(x):.2f} octaves, quartiles {rnd(np.nanpercentile(x, [25, 75]), 2).tolist()}" + ("; pooled below" if k == 4 else ""))
    null = x if k == 0 else null + x
print("   pooled over components:", round(float(np.nanmedian(null)), 2))
''')

# ---- linear models
r("74add1ff",'''def fit(reg, which, k, s=0, claim="fig3-model-fit-quality"):
    """All models of one measure k under one reading: tuned electrodes by recording, and weights and R2.
    In every''','''def fit(reg, which, k, s=0, claim="fig3-model-fit-quality", mode="b", drop=False):
    """All models of one measure k under one reading: tuned electrodes by recording, and weights and R2.
    mode: reading of the tuning test; drop: one channel of each near-identical pair is left out. In every''')
r("74add1ff",'''    if (reg, which, k, s, claim) not in FIT:
        sd = seeds(claim)[s]
        t = T("b", sd, [k])[:, 0]
''','''    q = (reg, which, k, s, claim, mode, drop)
    if q not in FIT:
        sd = seeds(claim)[s]
        t = T(mode, sd, [k])[:, 0] & ~(TWIN & drop)
''')
r("74add1ff",'''        FIT[reg, which, k, s, claim] = tu,''','''        FIT[q] = tu,''')
r("74add1ff",'''    return FIT[reg, which, k, s, claim]

def key5(reg, which, mk=MAIN, s=0, claim="fig3-model-fit-quality"):
    return [(reg, which, k, s, claim) for k in (0, 1, 2, 3, mk)]
''','''    return FIT[q]

def key5(reg, which, mk=MAIN, s=0, claim="fig3-model-fit-quality", mode="b", drop=False):
    return [(reg, which, k, s, claim, mode, drop) for k in (0, 1, 2, 3, mk)]

OTHER = {"tuning reading a": ("a", "a", MAIN, 0, "fig3-model-fit-quality", "a"),
         "near-identical channels left out": ("a", "a", MAIN, 0, "fig3-model-fit-quality", "b", True)}
''')
r("74add1ff",'''    for mk in ((MAIN, 4, 5) if (reg, which) == ("a", "a") else (MAIN,)):''','''    for mk in (MAIN, *(k for k in MUA.values() if k != MAIN)):''')
r("74add1ff",'''print(pd.DataFrame(rows).round(3).to_string(index=False))''','''tab = pd.DataFrame(rows)
print(tab.round(3).to_string(index=False))
x = tab[tab.component.str.startswith("tMuA")]
print("tMuA over all readings: median R2", round(x["median"].min(), 3), "to", round(x["median"].max(), 3), "; largest share above 0.9", round(x["share above 0.9"].max(), 3))
for lab, key in OTHER.items():
    print(f"{lab}: models {[len(x) for x in r2(key)]}, medians {[round(float(np.median(x)), 3) for x in r2(key)]}, minimum {min(x.min() for x in r2(key)):.2f}, share above 0.9 {[round(float((x > .9).mean()), 2) for x in r2(key)]}")''')
r("74add1ff",'''print("Targets left out because their response never varies:", {q: int(''','''print("Targets left out because their response never varies:", {q[:6]: int(''')

r("e12907c0",'''def weights(key):
    """Weights of every model by relative position (200 um steps), divided by the target's largest weight over
    the components it is tuned in. Array: targets x components x 31 x 15; nan where there is no electrode."""''','''def weights(key, zero=False):
    """Weights of every model by relative position (200 um steps), divided by the target's largest weight over
    the components it is tuned in. Array: targets x components x 31 x 15. nan where there is no electrode and
    where the electrode was not a regressor of the model (not tuned in the component, under regressors a);
    zero=True counts the second kind as weight 0, as the first version of this notebook did."""''')
r("e12907c0",'''                A[t, k, gx - gx[t] + 15, gy - gy[t] + 7] = R[n][0][t]
''','''                w = R[n][0][t]
                if zero:
                    w = np.where(np.isnan(w) & (np.arange(len(w)) != t), 0, w)
                A[t, k, gx - gx[t] + 15, gy - gy[t] + 7] = w
''')
r("e12907c0",'''def shares(key):
    A, _ = weights(key)''','''def shares(key, zero=False):
    A, _ = weights(key, zero)''')
r("e12907c0",'''A, r = weights(("a", "a", MAIN, 0, "fig3-weights-localized"))
Z = np.abs(A)''','''main = ("a", "a", MAIN, 0, "fig3-weights-localized")
for lab, (v, nz) in {"electrodes that were not regressors counted as weight 0": shares(main, True), **{k: shares(q) for k, q in OTHER.items()}}.items():
    print(f"Variant, {lab}: pooling a {rnd(v[0], 1).tolist()} (mean {v[0].mean():.1f}), b {rnd(v[1], 1).tolist()} (mean {v[1].mean():.1f}), c {rnd(v[2], 1).tolist()} (mean {v[2].mean():.1f})")
A, r = weights(main)
print("Share of the neighbours at 200 um that were regressors, by component:", [round(float(np.mean([np.isfinite(at(A[r == i][np.isfinite(A[r == i][:, k]).any((1, 2))][:, k], o)).mean() for i in range(4) for o in four])), 2) for k in range(5)])
Z = np.abs(A)''')

r("3ecb4d1f",'''def dv_ap(key, near, which_rec=None):
    A, r = weights(key)
    if which_rec is not None:
        A = A[np.isin(r, which_rec)]
    ap, dv = axis_mean(A, "x", near), axis_mean(A, "y", near)
''','''def matched(A):
    """Per target, the mean over the distances (200 to 1400 um) at which it has a regressor on both axes."""
    d = np.arange(1, 8)
    x, y = (np.stack([np.nanmean(np.stack([at(A, (s * j, 0) if ax == "x" else (0, s * j)) for s in (1, -1)]), 0) for j in d]) for ax in "xy")
    ok = np.isfinite(x) & np.isfinite(y)
    return tuple(np.nanmean(np.where(ok, v, np.nan), 0) for v in (x, y))

def dv_ap(key, near, which_rec=None, zero=False):
    A, r = weights(key, zero)
    if which_rec is not None:
        A = A[np.isin(r, which_rec)]
    ap, dv = matched(A) if near == "matched" else (axis_mean(A, "x", near), axis_mean(A, "y", near))
''')
add("3ecb4d1f",'''
print("R32_B7, the grid whose x axis fits the paper's 1.8 mm anteroposterior span, share of targets with y > x and p by component:")
main = ("a", "a", MAIN, 0, "fig3c-dv-exceeds-ap")
for lab, near, zero in (("200 um", True, False), ("all distances", False, False), ("same distances on both axes", "matched", False), ("200 um, not regressors as 0", True, True), ("all distances, not regressors as 0", False, True)):
    print(f"   {lab}:", [f"{x[3]:.2f} (p {x[4]:.2g})" for x in dv_ap(main, near, [3], zero)])
print("All recordings, same distances on both axes:", [f"{x[3]:.2f} (p {x[4]:.2g})" for x in dv_ap(main, "matched")])
''')

r("d7e0fb62",'''def spread(key, sample):
    A, _ = weights(key)''','''def spread(key, sample, zero=False):
    A, _ = weights(key, zero)''')
r("d7e0fb62",'''for mk in (4, 5):
    print("tMuA", [k for k, x in MUA.items() if x == mk][0], {ax: (rnd(v[2], 3).tolist(), f"{v[1]:.1e}", bool(v[4])) for ax, v in spread(("a", "a", mk), "a").items()})''','''for reg, which in READ:
    for name, mk in MUA.items():
        print(f"regressors {reg}, response {which}, tMuA {name}, samples a and b:", [{ax: (rnd(v[2], 3).tolist(), f"p {v[1]:.1e}", f"rho {v[3]:.2f}", bool(v[4])) for ax, v in spread((reg, which, mk), sample).items()} for sample in "ab"])
for lab, key, zero in [("electrodes that were not regressors counted as weight 0", ("a", "a", MAIN, 0, "fig3c-lower-frequencies-spread"), True)] + [(k, q, False) for k, q in OTHER.items()]:
    print(f"Variant, {lab}, samples a and b:", [{ax: (rnd(v[2], 3).tolist(), f"p {v[1]:.1e}", f"rho {v[3]:.2f}", bool(v[4])) for ax, v in spread(key, sample, zero).items()} for sample in "ab"])''')

r("c94357bc",'''def compare(key):
    A, _ = weights(key)''','''def compare(key, zero=False):
    A, _ = weights(key, zero)''')
r("c94357bc",'''for mk in MUA.values() if (reg, which) == ("a", "a") else (MAIN,):''','''for mk in MUA.values():''')
r("c94357bc",'''q = r2((''','''main = ("a", "a", MAIN, 0, "fig3ab-tmua-weights-smaller")
for lab, key, zero in [("electrodes that were not regressors counted as weight 0", main, True)] + [(k, q, False) for k, q in OTHER.items()]:
    v = compare(key, zero)
    print(f"Variant, {lab}: {v}; larger for high gamma at {sum(a > b for a, b in v)} of 4")
A, r = weights(main)
print("Targets with a weight at +x, -x, +y, -y: high gamma", [int(np.isfinite(at(A, o)[:, 2]).sum()) for o in four], ", tMuA", [int(np.isfinite(at(A, o)[:, 4]).sum()) for o in four])
for i, n in enumerate(RECS):
    print(f"   {n}: median weight (high gamma, tMuA) at +x, -x, +y, -y", [(round(float(np.nanmedian(at(A, o)[r == i, 2])), 3), round(float(np.nanmedian(at(A, o)[r == i, 4])), 3)) for o in four])
q = r2((''')

# ---- stored baseline of the recordings
r("6ea17fac",'''def width(m):''','''RATIO2 = 1 + SPEC2 * BS2 / BM2                                  # with the baseline rows stored in R18_B12 and R32_B7
def width(m):''')
add("6ea17fac",'''
print("Recordings, 0 dB, stored baseline in R18_B12 and R32_B7:", fmt(width(RATIO2[t].mean(0))))
''')
r("f4b2fe8c",'''def correlate(claim, which, rng_, mode="b", s=0, amp=7, **kw):
    t = T(mode, seeds(claim)[s], [2])[:, 0]
    E = (RATIO if which == "ratio" else SPEC)[amp][t]''','''def correlate(claim, which, rng_, mode="b", s=0, amp=7, rec_stored=False, **kw):
    t = T(mode, seeds(claim)[s], [2])[:, 0]
    E = (RATIO2 if which == "ratio" else SPEC2)[t] if rec_stored else (RATIO if which == "ratio" else SPEC)[amp][t]''')
r("f4b2fe8c",'''("stored baseline", dict(stored=True)), ("+/-2.5 ms", dict(half=1))):
            c = correlate(claim, which, g, **kw)[0]
            print(f"     {v}: median {np.median(c):.3f}")''','''("stored baseline of the simulation", dict(stored=True)), ("stored baseline of the recordings R18_B12 and R32_B7", dict(rec_stored=True)),
                      ("stored baseline of both, as the code would use", dict(stored=True, rec_stored=True)), ("stored baseline of the simulation, -10 dB", dict(stored=True, amp=6)), ("+/-2.5 ms", dict(half=1))):
            c, r = correlate(claim, which, g, **kw)
            print(f"     {v}: median {np.median(c):.3f}, within {bool(abs(np.median(c) - target) <= tol)}; by recording {[round(float(np.median(c[r == i])), 2) if (r == i).any() else None for i in range(4)]}")''')

# ---- figure 5: side of unity
r("448bd563",'''simulation {ds:+.2f}, recordings {de:+.2f}, same side {ds * de > 0};''','''simulation {ds:+.4f}, recordings {de:+.4f}, {side(ds, de)};''')
r("448bd563",'''fig, axs = plt.subplots(1, 2, figsize=(8, 3.4), sharey=True)''','''# A mean offset that rounds to zero at two decimals is on unity, not on a side of it.
side = lambda a, b: "one is on unity" if min(abs(a), abs(b)) < 0.005 else "same side" if a * b > 0 else "opposite sides"
fig, axs = plt.subplots(1, 2, figsize=(8, 3.4), sharey=True)''')

# ---- 375 Hz
add("f3bae336",'''
# Chance: how often the rule finds a peak at one given bin
hi = [k for k in range(35, 53)]
loc = np.array([[SPEC[7][i][k] > max(SPEC[7][i][k - 1], SPEC[7][i][k + 1]) for k in hi] for i in np.flatnonzero(t)])
print("Share of tuned electrodes with a local maximum at each bin above 140 Hz, 0 dB (%):", {round(CFS[k]): round(100 * v) for k, v in zip(hi, loc.mean(0))})
soft = np.stack([spectrum(i, qmax[i], 0) for i in range(len(rec))])
rows = [(i, q[1] / SE[i, qmax[i] * 8, q[0]]) for i in np.flatnonzero(t) if (q := second_peak(soft[i]))]
print(f"The same rule at -70 dB, where little is evoked: {len(rows)} of {t.sum()} electrodes, higher than 2 SE {sum(v > 2 for _, v in rows)}; R32_B7 {sum(rec[i] == 3 for i, _ in rows)} of {int((t & (rec == 3)).sum())}, higher than 2 SE {sum(rec[i] == 3 and v > 2 for i, v in rows)}")
''')
json.dump(nb,open(dst,"w"),indent=1,ensure_ascii=False); open(dst,"a").write("\n")
E
python3 $TMPDIR/dev/patch.py $TMPDIR/dev/orig.ipynb reproduce_baratham_2022.ipynb && git diff --stat
cat > $TMPDIR/dev/run.py <<'E'
# dev runner: run cells by id from the notebook on the cached reduction
import sys,os,json,pickle,time
for v in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS"): os.environ[v]="1"
sys.path.insert(0,sys.argv[1])
import matplotlib; matplotlib.use("Agg")
from concurrent.futures import ProcessPoolExecutor
import csep
if __name__=="__main__":
    ids=sys.argv[3].split(",")
    nb=json.load(open(sys.argv[1]+"/reproduce_baratham_2022.ipynb")); C={c["id"]:"".join(c["source"]) for c in nb["cells"]}
    g={"__name__":"dev"}
    src=C["9831adbd"].split("pool = ProcessPoolExecutor(4)")[0]
    exec(src,g); g["pool"]=ProcessPoolExecutor(4)
    g["meta"],g["F"],g["cond"],g["D"],g["sims"]=pickle.load(open(sys.argv[2],"rb"))
    for s in g["sims"].values(): s["A"]=csep.sim_amplitude(s["raw"],s["rate"])
    for i in ids:
        t=time.time(); print("########",i,flush=True)
        exec(compile(C[i],i,"exec"),g); print(f"-- {time.time()-t:.1f} s",flush=True)
E
PY=../../executed/baratham-2022/.venv/bin/python; (time timeout 900 $PY -I $TMPDIR/dev/run.py $PWD $TMPDIR/dev/cache.pkl f0182cfa,4fbcf44e,c52165af,3c9365b4,89d88109,a32001e5,83edcfcc,818386d2,7900b440,9414ce2c,23245963,d36e0d37,5e21c0d4) > $TMPDIR/dev/r1.txt 2>&1 & 
(time timeout 900 $PY -I $TMPDIR/dev/run.py $PWD $TMPDIR/dev/cache.pkl f0182cfa,6ea17fac,f4b2fe8c,62f66ae3,1a5ee97b,a32001e5,bc0ae0fd,448bd563,f3bae336) > $TMPDIR/dev/r2.txt 2>&1 &
wait; tail -3 $TMPDIR/dev/r1.txt $TMPDIR/dev/r2.txt; grep -n -A12 Traceback $TMPDIR/dev/r?.txt; date -u
```

```
Fri Dec 25 20:16:13 UTC 2026
 entries/baratham-2022/csep.py                      |  47 +++-
 .../baratham-2022/reproduce_baratham_2022.ipynb    | 249 ++++++++++++++++-----
 2 files changed, 232 insertions(+), 64 deletions(-)
error: unexpected argument '-3' found

  tip: to pass '-3' as a value, use '-- -3'

Usage: tail [OPTION]... [FILE]...

For more information, try '--help'.
/tmp/claude-1001/dev/r2.txt:7:Traceback (most recent call last):
/tmp/claude-1001/dev/r2.txt-8-  File "/tmp/claude-1001/dev/run.py", line 18, in <module>
/tmp/claude-1001/dev/r2.txt-9-    exec(compile(C[i],i,"exec"),g); print(f"-- {time.time()-t:.1f} s",flush=True)
/tmp/claude-1001/dev/r2.txt-10-    ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^
/tmp/claude-1001/dev/r2.txt-11-  File "6ea17fac", line 20, in <module>
/tmp/claude-1001/dev/r2.txt-12-  File "6ea17fac", line 12, in width
/tmp/claude-1001/dev/r2.txt-13-NameError: name 'inr' is not defined. Did you mean: 'int'?
/tmp/claude-1001/dev/r2.txt-14-
/tmp/claude-1001/dev/r2.txt-15-real	0m4.761s
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
PY=../../executed/baratham-2022/.venv/bin/python
python3 - <<'E'
import os
p=os.environ['TMPDIR']+'/dev/run.py'; s=open(p).read()
s=s.replace('''        t=time.time(); print("####''','''        if len(sys.argv)>4:
            c=C[i].replace("range(5)","range(1)").replace("READ = [(a, b) for a in \\"ab\\" for b in \\"ab\\"]","READ = [('a','a')]")
            c=c.replace("    q = (reg, which, k, s, claim, mode, drop)","    claim = 'fig3-model-fit-quality'\\n    q = (reg, which, k, s, claim, mode, drop)")
            C[i]=c
        t=time.time(); print("####''')
open(p,'w').write(s)
E
(time timeout 900 $PY -I $TMPDIR/dev/run.py $PWD $TMPDIR/dev/cache.pkl f0182cfa,c52165af,6ea17fac,f4b2fe8c,62f66ae3,1a5ee97b,a32001e5,bc0ae0fd,448bd563,f3bae336) > $TMPDIR/dev/r2.txt 2>&1 &
(time timeout 900 $PY -I $TMPDIR/dev/run.py $PWD $TMPDIR/dev/cache.pkl f0182cfa,74add1ff,e12907c0,3ecb4d1f,d7e0fb62,c94357bc quick) > $TMPDIR/dev/r3.txt 2>&1 &
wait; grep -n -A12 Traceback $TMPDIR/dev/r?.txt; grep -h -e "^-- " -e "^real" $TMPDIR/dev/r3.txt; date -u
python3 - <<'E'
import os
t=open(os.environ['TMPDIR']+'/dev/r1.txt').read()
def sec(i): return t.split("######## "+i)[1].split("########")[0]
print(sec("f0182cfa")); print(sec("4fbcf44e")[-900:]); print(sec("3c9365b4")[-900:]); print(sec("89d88109")[-900:]); print(sec("83edcfcc")[-1500:]); print(sec("23245963")[-1500:]); print(sec("5e21c0d4")); print(sec("d36e0d37")[-2500:])
print(sec("818386d2")[-3800:]); print(sec("9414ce2c")[-2600:]); print(sec("7900b440")[-6500:])
E
```

**Agent calls Bash**

```bash
cat $TMPDIR/dev/r3.txt; python3 - <<'E'
import os
t=open(os.environ['TMPDIR']+'/dev/r2.txt').read()
def sec(i): return t.split("######## "+i)[1].split("########")[0]
print(sec("6ea17fac")[-700:]); print(sec("f4b2fe8c")); print(sec("62f66ae3")); print(sec("448bd563")[:900]); print([l for l in sec("448bd563").splitlines() if "without" in l and "each, [A] first-a" in l]); print(sec("f3bae336")[-1200:])
E
grep -A60 "a32001e5" $TMPDIR/dev/r1.txt | cut -c1-230 | head -64
```

```
/tmp/claude-1001/dev/r3.txt:36:Traceback (most recent call last):
/tmp/claude-1001/dev/r3.txt-37-  File "/tmp/claude-1001/dev/run.py", line 22, in <module>
/tmp/claude-1001/dev/r3.txt-38-    exec(compile(C[i],i,"exec"),g); print(f"-- {time.time()-t:.1f} s",flush=True)
/tmp/claude-1001/dev/r3.txt-39-    ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^
/tmp/claude-1001/dev/r3.txt-40-  File "e12907c0", line 50, in <module>
/tmp/claude-1001/dev/r3.txt-41-IndexError: index 4 is out of bounds for axis 1 with size 1
/tmp/claude-1001/dev/r3.txt-42-
/tmp/claude-1001/dev/r3.txt-43-real	1m30.005s
/tmp/claude-1001/dev/r3.txt-44-user	4m36.680s
/tmp/claude-1001/dev/r3.txt-45-sys	0m1.690s
-- 0.2 s
-- 86.2 s
real	1m30.005s
Fri Dec 25 20:19:08 UTC 2026

Left out in that variant, rows of R32_B7: [90, 96, 98, 99, 106]
Median event rate per electrode (1/s): {'500-1100 Hz, 3 SD': 20.59, '500-1100 Hz, 4 SD': 0.75, '500-1100 Hz, 5 SD': 0.02, '500-5000 Hz, 3 SD': 36.67, '500-5000 Hz, 4 SD': 1.48, '500-5000 Hz, 5 SD': 0.04}
Channels whose thresholded activity has no event in the baseline: {'component': 0, '500-1100 Hz, 3 SD': 0, '500-1100 Hz, 4 SD': 0, '500-1100 Hz, 5 SD': 1, '500-5000 Hz, 3 SD': 0, '500-5000 Hz, 4 SD': 0, '500-5000 Hz, 5 SD': 0}
-- 0.2 s

[... 229 more lines not kept]
```

```
######## f0182cfa
Left out in that variant, rows of R32_B7: [90, 96, 98, 99, 106]
Median event rate per electrode (1/s): {'500-1100 Hz, 3 SD': 20.59, '500-1100 Hz, 4 SD': 0.75, '500-1100 Hz, 5 SD': 0.02, '500-5000 Hz, 3 SD': 36.67, '500-5000 Hz, 4 SD': 1.48, '500-5000 Hz, 5 SD': 0.04}
Channels whose thresholded activity has no event in the baseline: {'component': 0, '500-1100 Hz, 3 SD': 0, '500-1100 Hz, 4 SD': 0, '500-1100 Hz, 5 SD': 1, '500-5000 Hz, 3 SD': 0, '500-5000 Hz, 4 SD': 0, '500-5000 Hz, 5 SD': 0}
-- 0.2 s
######## 74add1ff
Check of uoi_lasso on made input, weights on 40 regressors of which 4 and 10 (0.7 and 0.4) are real: {1: -0.008, 3: 0.001, 4: 0.701, 7: -0.004, 8: -0.007, 9: 0.01, 10: 0.394, 12: -0.006, 15: 0.002, 16: -0.009, 17: 0.009, 25: -0.007, 26: -0.001, 38: -0.013} R2 0.893
regressors response              component  models    min     5%  median   max  share above 0.9
         a        a                   beta     266  0.150  0.978   0.998 1.000            0.966
         a        a                  gamma     290 -0.219  0.981   0.999 1.000            0.952
         a        a             high gamma     268  0.075  0.939   0.996 1.000            0.963
         a        a       ultra-high gamma     229 -0.003  0.737   0.954 0.999            0.777
         a        a tMuA 500-1100 Hz, 4 SD      87 -0.110  0.011   0.585 0.889            0.000
         a        a         tMuA component     129  0.062  0.360   0.851 0.989            0.256
         a        a tMuA 500-1100 Hz, 3 SD     100 -0.002  0.213   0.730 0.935            0.030
         a        a tMuA 500-1100 Hz, 5 SD      60 -1.441 -0.026   0.379 0.851            0.000
         a        a tMuA 500-5000 Hz, 3 SD     102 -0.005  0.109   0.717 0.856            0.000
         a        a tMuA 500-5000 Hz, 4 SD      91 -0.126  0.001   0.620 0.820            0.000
         a        a tMuA 500-5000 Hz, 5 SD      62 -0.162  0.000   0.400 0.789            0.000
tMuA over all readings: median R2 0.379 to
[... 155 more lines not kept]
```

**Agent calls Bash**

```bash
PY=../../executed/baratham-2022/.venv/bin/python
sed -i 's/"range(5)","range(1)"/"for s in range(5)","for s in range(1)"/' $TMPDIR/dev/run.py
python3 - <<'E'
import os
p=os.environ['TMPDIR']+'/dev/run.py'; s=open(p).read()
s=s.replace('''            C[i]=c''','''            if i=="e613d025": c="# The local maximum"+c.split("# The local maximum")[1]
            C[i]=c''')
open(p,'w').write(s)
E
(time timeout 900 $PY -I $TMPDIR/dev/run.py $PWD $TMPDIR/dev/cache.pkl f0182cfa,74add1ff,e12907c0,3ecb4d1f,d7e0fb62,c94357bc quick) > $TMPDIR/dev/r3.txt 2>&1 &
(timeout 900 $PY -I $TMPDIR/dev/run.py $PWD $TMPDIR/dev/cache.pkl f0182cfa,c52165af,e613d025 quick) > $TMPDIR/dev/r4.txt 2>&1 &
wait; date -u; sed -n '/e613d025/,$p' $TMPDIR/dev/r4.txt; sed -n '/e12907c0/,$p' $TMPDIR/dev/r3.txt
```

```
Fri Dec 25 20:20:43 UTC 2026
######## e613d025
Bins (Hz): [42.1, 47.2, 53.0, 59.5, 66.8, 75.0, 84.2]
R6_B10: median baseline mean relative to the 47 Hz bin [1.22, 1.0, 0.82, 0.68, 0.53, 0.39, 0.28]; mean z [1.82, 2.18, 2.8, 3.61, 4.29, 4.59, 4.79]
R6_B16: median baseline mean relative to the 47 Hz bin [1.2, 1.0, 0.82, 0.66, 0.52, 0.4, 0.31]; mean z [2.73, 3.09, 3.41, 3.67, 3.82, 3.89, 3.72]
R18_B12: median baseline mean relative to the 47 Hz bin [1.16, 1.0, 0.86, 0.73, 0.58, 0.43, 0.32]; mean z [4.88, 5.14, 5.3, 5.61, 6.28, 7.12, 7.83]
R32_B7: median baseline mean relative to the 47 Hz bin [1.28, 1.0, 1.02, 1.09, 0.74, 0.4, 0.25]; mean z [8.09, 8.82, 8.08, 6.65, 7.85, 10.58, 12.13]
R32_B7, as analysed: n 107, peak 94.5 Hz, z 12.38; means beta to tMuA [2.27, 7.7, 10.34, 4.96, 1.3]; local maxima ['47 Hz (8.82)', '94 Hz (12.38)', '378 Hz (5.86)', '952 Hz (1.25)']; criterion True
R32_B7, 60 Hz notch, same electrodes and tones: n 107, peak 94.5 Hz, z 12.38; means beta to tMuA [2.27, 8.01, 10.89, 5.63, 2.24]; local maxima ['94 Hz (12.38)', '378 Hz (6.88)', '849 Hz (2.06)']; criterion True
All recordings, R32_B7 notched: n 267, peak 94.5 Hz, z 8.47; means beta to tMuA [1.6, 5.08, 7.69, 3.66, 1.12]; local maxima ['94 Hz (8.47)', '378 Hz (3.44)']; criterion True
R32_B7, notched, mean z at the same bins: [8.09, 8.84, 9.59, 10.63, 11.29, 11.84, 12.31]
-- 0.0 s
######## e12907c0
e12907c0:31: RuntimeWarning: All-NaN slice encountered
e12907c0:31: RuntimeWarning: All-NaN slice encountered
Share of weight magnitude at the four neighbours (%); paper 70
regressors response pooling  beta  gamma  high gamma  ultra-high gamma  tMuA  mean  every component 63-77 positions with nonzero median
         a        a       a  94.9  100.0        97.1              90.3  42.3  84.9                  False            [11, 4, 8, 20, 29]
         a        a       b 100.0  100.0       100.0              99.5  95.8  99.1                  False                              
         a        a       c  
[... 127 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import os
p=os.environ['TMPDIR']+'/dev/patch.py'; s=open(p).read()
s=s.replace("zero=True counts the second kind as weight 0, as the first version of this notebook did.","zero=True counts the second kind as weight 0, a variant.")
a=s.index("# The local maximum at 47 Hz"); b=s.index("i32 = np.flatnonzero(rec == 3)")
s=s[:a]+'''# The local maximum at 47 Hz: R32_B7 after the code's notch, whose recording has line noise (next cell)
near60 = np.flatnonzero((CFS > 40) & (CFS < 90))
t = grand("fig1e-hg-peak")[0]
'''+s[b:]
s=s.replace('''print("R32_B7, notched, mean z at the same bins:", rnd(S[t & (rec == 3)].mean(0)[near60], 2).tolist())
\'\'\')''','''print("Bins (Hz):", rnd(CFS[near60], 1).tolist(), "; R32_B7, mean z as analysed", rnd(SPEC[7][t & (rec == 3)].mean(0)[near60], 2).tolist(), ", notched", rnd(S[t & (rec == 3)].mean(0)[near60], 2).tolist())
\'\'\')
after("e613d025","60a7c1e2",\'\'\'
near60 = np.flatnonzero((CFS > 40) & (CFS < 90))
print("Median over channels of the baseline amplitude, relative to the bin at 47 Hz; bins (Hz)", rnd(CFS[near60], 1).tolist())
for i, n in enumerate(RECS):
    a = D[n]["bl_mean"][:, near60]
    print(n, rnd(np.median(a / a[:, [1]], 0), 2).tolist())
a = D["R32_B7"]["bln_mean"][:, near60]
print("R32_B7 after a notch at 60 Hz and its harmonics", rnd(np.median(a / a[:, [1]], 0), 2).tolist())
\'\'\',["finding-line-noise"])''')
open(p,'w').write(s)
p=os.environ['TMPDIR']+'/dev/run.py'; s=open(p).read()
s=s.replace('''        if len(sys.argv)>4:''','''        if i=="e613d025": C[i]="# The local maximum"+C[i].split("# The local maximum")[1]
        if len(sys.argv)>4:''').replace('''            if i=="e613d025": c="# The local maximum"+c.split("# The local maximum")[1]\n''','')
s=s.replace('''    ids=sys.argv[3].split(",")\n''','').replace('''    g={"__name__"''','''    ids=sys.argv[3].split(",") if sys.argv[3]!="all" else [c["id"] for c in nb["cells"] if c["cell_type"]=="code" and c["id"] not in ("9831adbd","4d3860ad")]
    g={"__name__"''')
open(p,'w').write(s)
E
python3 $TMPDIR/dev/patch.py $TMPDIR/dev/orig.ipynb reproduce_baratham_2022.ipynb
PY=../../executed/baratham-2022/.venv/bin/python; date -u
timeout 3600 $PY -I $TMPDIR/dev/run.py $PWD $TMPDIR/dev/cache.pkl all > $TMPDIR/dev/full.txt 2>&1; date -u; grep -A12 Traceback $TMPDIR/dev/full.txt; grep -B0 -e "^-- [0-9][0-9]" $TMPDIR/dev/full.txt; grep -c "####" $TMPDIR/dev/full.txt
```

```
Fri Dec 25 20:21:07 UTC 2026
Fri Dec 25 20:39:12 UTC 2026
-- 10.8 s
--
-- 38.8 s
--
-- 18.5 s
--
-- 10.7 s
--
-- 358.0 s
--
-- 136.3 s
--
-- 136.3 s
--
-- 135.7 s
--
-- 136.8 s
53
```

**Agent calls Bash**

```bash
python3 - <<'E'
import os
t=open(os.environ['TMPDIR']+'/dev/full.txt').read()
def sec(i): return t.split("######## "+i)[1].split("########")[0]
for i in ("e613d025","60a7c1e2","74add1ff","e12907c0"): print("####",i,sec(i))
s=sec("3ecb4d1f"); print(s[s.index("Components (of"):])
print("ZZZ",[l for l in s.splitlines() if "matched" in l][:2])
E
```

```
#### e613d025 
R32_B7, as analysed: n 107, peak 94.5 Hz, z 12.38; means beta to tMuA [2.27, 7.7, 10.34, 4.96, 1.3]; local maxima ['47 Hz (8.82)', '94 Hz (12.38)', '378 Hz (5.86)', '952 Hz (1.25)']; criterion True
R32_B7, 60 Hz notch, same electrodes and tones: n 107, peak 94.5 Hz, z 12.38; means beta to tMuA [2.27, 8.01, 10.89, 5.63, 2.24]; local maxima ['94 Hz (12.38)', '378 Hz (6.88)', '849 Hz (2.06)']; criterion True
All recordings, R32_B7 notched: n 267, peak 94.5 Hz, z 8.47; means beta to tMuA [1.6, 5.08, 7.69, 3.66, 1.12]; local maxima ['94 Hz (8.47)', '378 Hz (3.44)']; criterion True
Bins (Hz): [42.1, 47.2, 53.0, 59.5, 66.8, 75.0, 84.2] ; R32_B7, mean z as analysed [8.09, 8.82, 8.08, 6.65, 7.85, 10.58, 12.13] , notched [8.09, 8.84, 9.59, 10.63, 11.29, 11.84, 12.31]
-- 0.0 s

#### 60a7c1e2 
Median over channels of the baseline amplitude, relative to the bin at 47 Hz; bins (Hz) [42.1, 47.2, 53.0, 59.5, 66.8, 75.0, 84.2]
R6_B10 [1.22, 1.0, 0.82, 0.68, 0.53, 0.39, 0.28]
R6_B16 [1.21, 1.0, 0.82, 0.66, 0.52, 0.4, 0.3]
R18_B12 [1.15, 1.0, 0.86, 0.74, 0.58, 0.44, 0.32]
R32_B7 [1.28, 1.0, 1.03, 1.14, 0.77, 0.41, 0.25]
R32_B7 after a notch at 60 Hz and its harmonics [1.31, 1.0, 0.8, 0.64, 0.47, 0.34, 0.24]
-- 0.0 s

#### 74add1ff 
Check of uoi_lasso on made input, weights on 40 regressors of which 4 and 10 (0.7 and 0.4) are real: {1: -0.008, 3: 0.001, 4: 0.701, 7: -0.004, 8: -0.007, 9: 0.01, 10: 0.394, 12: -0.006, 15: 0.002, 16: -0.009, 17: 0.009, 25: -0.007, 26: -0.001, 38: -0.013} R2 0.893
regressors response              component  models    min     5%  median   max  share above 0.9
         a        a                   beta     266  0.150  0.978   0.998 1.000            0.966
[... 102 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import os
t=open(os.environ['TMPDIR']+'/dev/full.txt').read()
def sec(i): return t.split("######## "+i)[1].split("########")[0]
s=sec("3ecb4d1f"); print(s[:s.index("Components (of")][:6200])
for i in ("d7e0fb62","c94357bc"): print("####",i,sec(i))
E
```

```
Wilcoxon signed-rank, two-sided, weights along y against along x, regressors a, response a
         weights recordings        component   n  median along x  median along y  share y > x        p
       a: 200 um        all             beta 253           0.208           0.531        0.708 2.74e-12
       a: 200 um        all            gamma 275           0.207             0.5        0.673 5.89e-11
       a: 200 um        all       high gamma 252           0.258             0.5        0.631 1.13e-07
       a: 200 um        all ultra-high gamma 217           0.295           0.499        0.622 6.94e-09
       a: 200 um        all             tMuA  64           0.257           0.341        0.547    0.105
       a: 200 um     R6_B10             beta  59               0           0.569        0.932 4.15e-10
       a: 200 um     R6_B10            gamma  62         0.00132           0.527        0.887 1.87e-09
       a: 200 um     R6_B10       high gamma  62           0.013           0.603        0.952 4.71e-11
       a: 200 um     R6_B10 ultra-high gamma  61          0.0396           0.604        0.934 3.62e-11
       a: 200 um     R6_B10             tMuA  17               0           0.498        0.941 0.000438
       a: 200 um     R6_B16             beta  37               0           0.586        0.946 1.81e-07
       a: 200 um     R6_B16            gamma  47               0           0.654        0.936 4.59e-09
       a: 200 um     R6_B16       high gamma  37          0.0114           0.595        0.973 2.91e-11
       a: 200 um     R6_B16 ultra-high gamma  25          0.0552           0.491         0.96 1.19e-07
       a: 200 um     R6_B16             tMuA   9          0.0643           0.422            1  0.00391
       a: 200 um    R18_B12             beta  46           0.473           0.798        0.848 3.17e-06
       a: 200 um    R18_B12            gamma  41            0.53           0.634        0.732   0.0223
       a: 200 um    R18_B12       high gamma  48       
[... 133 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import os
t=open(os.environ['TMPDIR']+'/dev/full.txt').read()
def sec(i): return t.split("######## "+i)[1].split("########")[0]
print("\n".join(l for l in sec("23245963").splitlines() if " a 500" in l and "-a " in l or "  a         comp" in l))
print("--b met:"); print("\n".join(l for l in sec("a32001e5").splitlines() if "(b True)" in l or "(a True)" in l))
print("\n".join(l for l in sec("818386d2").splitlines() if "tolerance" not in l)[-10:])
o=open(os.environ['TMPDIR']+'/out.txt').read()
# compare claims cells old vs new for unchanged cells
import json,re
nb=json.load(open('reproduce_baratham_2022.ipynb')); 
p=re.split(r'\n#### (\d+) ',o); old={int(p[i]):p[i+1].split('\n',1)[1] for i in range(1,len(p),2)}
ob=json.load(open(os.environ['TMPDIR']+'/dev/orig.ipynb'))
for i,c in enumerate(ob['cells']):
    if c['cell_type']!='code' or i in(1,138): continue
    s="########"+t.split("######## "+c['id'])[1] if "######## "+c['id'] in t else ""
    new={l.strip() for l in s.split("########")[1].splitlines()[1:]} if s else set()
    miss=[l for l in old[i].splitlines() if l.strip() and l.strip() not in new]
    print(i,c['id'],"old lines absent in new:",len(miss), [m[:110] for m in miss[:3]])
E
grep -n "60 Hz" paper/*.txt | cut -c1-600; cd ../..; grep -n "60 Hz" paper/*.txt | grep -o ".\{250\}60 Hz.\{250\}"; date -u
```

Result: not kept, because it reads the paper's text.

**Agent**

All unaffected numbers are identical to the first run. Now the text: conclusions, header, summary, then the clean run.

**Agent calls Bash**

```bash
cd entries/baratham-2022; cat > $TMPDIR/dev/text.py <<'E'
import json,sys
p=sys.argv[1]
nb=json.load(open(p)); C={c["id"]:c for c in nb["cells"]}
def r(i,a,b):
    s="".join(C[i]["source"]); assert s.count(a)==1,(i,s.count(a),a); C[i]["source"]=s.replace(a,b).splitlines(True)
def new(i,b): C[i]["source"]=b.strip("\n").splitlines(True)
# header
r("884dc564","although its high gamma tuning repeats between halves of the trials (data check).","although its high gamma tuning repeats between halves of the trials (data check). The statistic averages over amplitudes, so the second step of b cannot change it, and b is in effect a shuffle along frequency within each amplitude. With the tone frequencies shuffled among trials, b calls about 4% of electrodes tuned and a fewer than 1%.")
r("884dc564","and the UoI settings are the defaults of pyuoi 1.1.1, by the same laboratory.","and the UoI settings are the defaults of pyuoi 1.1.1, by the same laboratory. A neighbour that was not a regressor of a model has no weight there and is left out of the medians and means. Counting it as weight 0 is shown as a variant.\n- Baseline of the simulated spectra: the criteria take that of the Methods, 100 to 1000 ms after onset. The authors' code (`analysis.py`, `get_baseline_periods`) takes the baseline rows stored in the files, the 0.3 s before each stimulus. This is a variant, and it decides both claims of Figure 4g.")
r("884dc564","(orientation of the grid); results along the file's x and y are shown |","(orientation of the grid); results along the file's x and y are shown, and what the paper's text implies for R32_B7 |")
r("702fb08c","The Methods' silence, 100 to 300 ms, is used here.","The Methods' silence, 100 to 300 ms, is used here. The stored rows, which the paper's code would read, are run as a variant for Figures 1 and 4.")
r("d30467d2","This bears on Figure 5.","This bears on Figure 5.\n- Beside the surface potential used here (`ECoG`), the files hold two series that nothing describes, listed below. From the electrode table, `ECoG_i` is the potential at points on the electrode's face and `Poly` that on a line of depths, 100 um apart. In the 35 Hz files `ECoG_i` has 100 columns and refers to 4 electrodes, and in the layer and `ampl_vary_20hz` files `Poly` has 19 columns and refers to 20, so columns cannot be matched to depths with certainty. Neither series is used.")
r("ecec6b94","Under reading a the counts are lower (212, 134, 120, 137 and 47).","Under reading a the counts are lower (212, 134, 120, 137 and 47). When the tone frequencies are shuffled among trials, reading b still calls 4.1% of electrodes tuned in high gamma, near the 5% that a 95th percentile implies, and reading a 0.3%. Reading a is therefore very conservative, which supports the choice of b.")
r("aec443af","The peak ranges from 75 Hz to 168 Hz between recordings. In R18_B12, neither the 60 Hz notch nor subtracting the common average changes the outcome.","The peak ranges from 75 Hz to 168 Hz between recordings. The maximum at 47 Hz comes from line noise in R32_B7, whose baseline is raised at 60 Hz, so that the z-score dips there (next cell). After the code's notch the dip and the 47 Hz maximum are gone, in R32_B7 and in the average, and the peak stays at 94.5 Hz. In R18_B12, neither the notch nor subtracting the common average changes the outcome.")
r("dc8ac996","R6_B16 is far below the others (19.7%).","R6_B16 is far below the others (19.7%). By chance, high gamma exceeds 5 SD in 0.48% of 50 ms windows of silence. With the baseline rows stored in R18_B12 and R32_B7 the share is 61.6%.")
new("11d0f330",'''**Result: blocked (metadata insufficient).** The electrode table has x and y but nothing that says which way is anterior or dorsal, and the paper draws the borders between fields by a rule it does not give.

One sentence of the paper bears on the orientation. Figure 2a and 2b show electrodes "spanning 1.8 mm anteroposterior (AP) and 0.4 mm dorsoventral (DV)" (Results, Robust frequency tuning, paragraph 1). Eight contacts at 200 um span 1.4 mm, so in that figure the anteroposterior axis is the one with 16 contacts. If R32_B7 was placed in the same way, its x axis is anteroposterior. Its best frequency from Eq. 6 does follow x (rank correlation 0.70, against -0.26 along y), and neighbours differ less along y (0.082 against 0.155 octaves), as the claim says for the dorsoventral axis. The sentence does not say which end of x is anterior, so whether best frequency rises towards anterior, which the criterion asks, stays unknown. The three grids of 8 x 8 cannot be oriented this way. In two of them best frequency follows x too (0.54 and 0.58), and in R6_B16 it does not (-0.28).

With [Q-max] the map is flat in most places, since many electrodes share one best tone.''')
r("317a7a1e","The support is modest.","Taken from odd and even trials apart, 11 of the 19 pairs differ by more than 1.5 octaves in both halves and in the same direction (5 in R18_B12 and 6 in R32_B7), so at least these are not noise. The support is still modest.")
r("3ac72115","**Result: reproduced.** With","**Result: reproduced, by a test that cannot tell tuned electrodes from untuned ones.** With")
r("3ac72115","The match says little about tuning: response areas with their entries shuffled give 7.97 kHz, also within tolerance, because","Response areas with their entries shuffled give 7.97 kHz, also within tolerance, because")
r("d525ab7b","Most other readings also give p < 0.05; it fails for some readings of tMuA when the boundary itself is the weight or the scaling is b.","Most other readings also give p < 0.05, and all do under tuning reading a. Under reading b it fails for some readings of tMuA when the boundary itself is the weight or the scaling is b.")
r("e76af35b","More than half of all combinations of readings meet both conditions; the others are a little above the range or, mostly when the boundary itself is the weight, below it.","Of 672 combinations of readings, 341 have a median within tolerance, and in 317 of these every pair also has p < 0.00001.")
r("a390c071","Scaling the boundary over all eight amplitudes gives 0.94 octaves or less, and tuning reading a gives 1.26, both outside the tolerance.","The match depends on the reading: only the pooled median is within tolerance, scaling the boundary over all eight amplitudes gives 0.94 octaves or less, and tuning reading a gives 1.26 with the adopted tMuA (1.25 to 1.37 over its readings). Unlike the best frequency, the bandwidth does tell tuning from noise: response areas with shuffled entries give 0.35 octaves.")
r("88a84e0a","where nearly all widths collapse to one tone step.","where nearly all widths collapse to one tone step and the outcome changes with the reading of tMuA.")
new("d7a9b4ae",'''**Result: not reproduced.** The fits are very good for beta, gamma and high gamma (median R2 above 0.99) and good for ultra-high gamma (0.954), but not every fit exceeds 0.9: 3 to 5% of the first three and 22% of ultra-high gamma do not. For thresholded multiunit activity no fit reaches 0.9 under the adopted reading (median 0.585). Over all readings of the regressors, the response and tMuA, the median for tMuA is 0.321 to 0.854, still below 0.9, so the partial criterion is not met either. The same holds in every recording, for all seeds, with tuning reading a, and without one channel of each near-identical pair, which hardly changes the medians.''')
new("b6825f92",'''**Result: not reproduced.** No way of pooling gives 70%. From the map of median weights the four neighbours hold 44 to 100% per component (mean 85.3), along the axes 100%, and per electrode 53 to 64% (mean 59.2). The low value is tMuA (44.2%): only about half of the neighbours of its targets are tuned and so were regressors, and at larger distances the median rests on few models. Counting the others as weight 0 gives 85.5% for tMuA and a mean of 94.5%. The value of 70 lies between the readings, so the paper may pool in a way it does not describe. The four nearest positions still carry most of the weight, where an even spread over all 464 relative positions would leave them 0.9%.''')
new("c42f49a6",'''**Result: blocked (metadata insufficient).** The files do not say which axis is dorsoventral. Over all recordings, weights are larger along y than along x: at 200 um in four or five components, depending on the seed (p < 1e-6 in the first four, 0.105 for tMuA), and over all distances in all five. At 200 um this comes mostly from the two R6 recordings of one rat, where weights along x are close to zero. R18_B12 shows it for three components.

The paper's sentence on Figure 2a and 2b implies that the anteroposterior axis is the one with 16 contacts (see fig2c-tonotopy). If R32_B7 was placed in that way, x is anteroposterior and y dorsoventral, and the criterion could be applied to this one grid. The two readings then disagree. At 200 um no component is larger along y and three are significantly larger along x, the reverse of the claim. Over all distances the median is larger along y in all five components, significantly in three. The second result owes to the shape of the grid: x has up to 15 distances and y up to 7, so the mean along x includes more far electrodes with small weights. Over the same distances on both axes no component is larger along y and three are larger along x. So the one grid that the text may orient does not support the claim, and the other three cannot be oriented. The claim stays blocked, because the placement of R32_B7 is an assumption that nothing in the files confirms.''')
new("f75cd8ea",'''**Result: partially reproduced, on an assumption.** The component matters along both axes (chi-squared 20.9, p = 3e-4 along y; 12.0, p = 0.017 along x). Along y the median weight falls from beta (0.528) to tMuA (0.353), with a rank correlation of -0.97. Along x it rises, from beta (0.170) to ultra-high gamma (0.302), and tMuA (0.245) is above beta, with a rank correlation of 0.70. The outcome is partial under all five seeds, although p along x is 0.017 to 0.070. It is also partial with each neighbour as a sample, and when neighbours that were not regressors count as 0. With all other electrodes as regressors and one value per target, the rank correlation along x is -0.10 or -0.20, which meets the criterion in both directions, so the outcome rests on the choice of regressors. Under tuning reading a neither direction is significant.''')
new("2c699b8e",'''**Result: partially reproduced, on an assumption.** Under the adopted readings the median weight is larger for high gamma than for tMuA at the two neighbours along y (0.464 and 0.513 against 0.347 and 0.309) and smaller at the two along x (0.195 and 0.194 against 0.275 and 0.272), for all five seeds and all seven readings of tMuA. Counting neighbours that were not regressors as weight 0 would give four of four, but only because fewer neighbours are tuned in tMuA. With other readings of the regressors and the response it holds at two to four positions: of the 28 combinations 12 give four, 5 give three and 11 give two. In R32_B7 alone, high gamma is larger at all four. The second part of the claim holds: tMuA is predicted much less well (median R2 0.638 against 0.996).''')
r("92e7e2d6","**Result: partially reproduced.** The recordings","**Result: partially reproduced.** One of the two peaks is within tolerance. The criterion defines no partial outcome, and read strictly the claim is not reproduced. The recordings")
new("3258cf52",'''**Result: not reproduced, and this depends on the baseline of the simulation.** With the baseline of the Methods, which the criterion fixes, the median correlation is 0.775 from 10 to 1100 Hz and 0.823 over all bins, below 0.87. With the baseline stored in the files, the 0.3 s before each stimulus, which the paper's code uses, the medians are 0.901 and 0.919, within tolerance. Taking the stored rows of R18_B12 and R32_B7 as well, as the code would, gives 0.902 and 0.921. The stored rows of the recordings alone hardly matter (0.790 and 0.838). The difference from the paper most likely comes from the baseline, not from the data.''')
new("3ca2ba8a",'''**Result: not reproduced, on an assumption, and this depends on the baseline of the simulation.** With the baseline of the Methods the z-scored spectra agree better than in the paper: the median is 0.839 from 10 to 1100 Hz and 0.872 over all bins, above 0.815. The paper's order does not hold either, as mean normalization gives lower values (0.775 and 0.823 above). With the baseline stored in the simulation the median is 0.785 from 10 to 1100 Hz, within tolerance, and 0.826 over all bins. With the stored rows of the recordings too, as the code would have it, both are within tolerance (0.759 and 0.812) and below those of mean normalization (0.902 and 0.921), which is what the paper reports. The outcome also rests on the level: at -10 dB the medians are 0.755 and 0.810, within tolerance.''')
r("6ebb2474","The first 20 stimuli give the same result.","The first 20 stimuli give the same result. The files do not say whether the 35 Hz run belongs to the same series.")
new("d0737f7e",'''**Result: partially reproduced, on an assumption.** Between the ends, both curves lie above unity on average (simulations +0.18, recordings +0.32), so the first condition holds. Only five of the eight simulated points lie within one SD of the recordings, so the second does not. The concave shape of the simulated curve comes from the 35 Hz run alone, whose magnitude sets the scale and whose file has a different background. Without it the simulated points lie on unity on average (+0.0045), five of seven are within the SD, and neither condition would hold.''')
r("c1bf9e24","The simulated runs do have small local maxima at other frequencies above 140 Hz, at places that vary from run to run.","A local maximum alone says little: other bins above 140 Hz have one in 2 to 52% of electrodes, and at -70 dB, where the tone evokes little, the rule finds one at 378 Hz in 71 electrodes. The evidence is the 46 above two standard errors, against 8 at -70 dB. The bin at 378 Hz is the only one within tolerance. The simulated runs have small local maxima at other places that vary from run to run, some just outside the tolerance (337 Hz in the 29 Hz run, 424 Hz in the 23, 32 and 38 Hz runs).")
r("3fc061d1","They hold no spike times,","The `Poly` series, potentials along a line of depths, could give a rough proxy of multiunit activity, but not the spike rate per cell that the criterion of fig4c-layer-time-to-peak needs. The files hold no spike times,")
# summary
r("a5d88c16","| fig3c-lower-frequencies-spread | partially reproduced (assumed, seed sensitive) |","| fig3c-lower-frequencies-spread | partially reproduced (assumed) |")
r("a5d88c16","| fig3ab-tmua-weights-smaller | reproduced (assumed) |","| fig3ab-tmua-weights-smaller | partially reproduced (assumed) |")
r("a5d88c16","The assumptions are listed at the top.","The assumptions are listed at the top. The two claims of Figure 4g are not reproduced with the baseline of the Methods and would be with the baseline that the paper's code uses.")
r("a5d88c16","- UoI Lasso is written out here with the default settings of the authors' package.","- UoI Lasso is written out here with the default settings of the authors' package.\n- As in the paper, the tests treat electrodes as independent. They are strongly correlated within a grid, and two recordings come from one rat, so the p-values are too small.")
r("a5d88c16","- The orientation of the grid is not given.","- The orientation of the grid is not given. The paper's text suggests that the long axis of the 8 x 16 grid is anteroposterior, but not which end is anterior.\n- R32_B7 has line noise at 60 Hz, though the paper reports no significant line noise.\n- The simulation files hold two series, `ECoG_i` and `Poly`, that nothing describes, and in some files the columns do not match the electrodes they refer to.")
json.dump(nb,open(p,"w"),indent=1,ensure_ascii=False); open(p,"a").write("\n")
s=json.dumps(nb,ensure_ascii=False); print("em dashes", s.count("\u2014"), "rather", s.lower().count(" rather"))
E
python3 $TMPDIR/dev/patch.py $TMPDIR/dev/orig.ipynb reproduce_baratham_2022.ipynb && python3 $TMPDIR/dev/text.py reproduce_baratham_2022.ipynb
python3 - <<'E'
import os
t=open(os.environ['TMPDIR']+'/dev/full.txt').read()
s=t.split("######## d7e0fb62")[1].split("########")[0]
import re
for l in s.splitlines():
    if l.startswith("Variant, elec"): print(l[:600])
E
cd ../..; python tools/entry.py check entries/baratham-2022 2>&1 | tail -n 15; date -u
```

```
em dashes 0 rather 0
Variant, electrodes that were not regressors counted as weight 0, samples a and b: [{'x': ([0.142, 0.157, 0.203, 0.241, 0.101], 'p 1.3e-04', 'rho 0.00', False), 'y': ([0.5, 0.475, 0.489, 0.471, 0.238], 'p 1.8e-09', 'rho -0.90', True)}, {'x': ([0.028, 0.097, 0.123, 0.194, 0.0], 'p 1.2e-07', 'rho 0.00', False), 'y': ([0.497, 0.469, 0.462, 0.458, 0.235], 'p 2.7e-10', 'rho -1.00', True)}]
0 error(s)
Fri Dec 25 20:40:30 UTC 2026
```

**Agent**

Checks pass. I'll start the clean run and update the record alongside it.

**Agent calls Bash**

```bash
sed -i 's/tuned and a fewer than 1%\./tuned and reading a less than 1%./; s/among trials, b calls about 4%/among trials, reading b calls about 4%/' $TMPDIR/dev/text.py; cd entries/baratham-2022; python3 $TMPDIR/dev/patch.py $TMPDIR/dev/orig.ipynb reproduce_baratham_2022.ipynb && python3 $TMPDIR/dev/text.py reproduce_baratham_2022.ipynb; grep -c "reading a less than 1%" reproduce_baratham_2022.ipynb; cd ../..; python tools/entry.py all entries/baratham-2022 > $TMPDIR/dev/all.txt 2>&1; date -u; tail -n 8 $TMPDIR/dev/all.txt; cat executed/baratham-2022/result.json
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/rec.py <<'E'
import yaml,re,sys
p="attempts/baratham-2022-01.yaml"
raw=open(p).read(); d=yaml.safe_load(raw)
if len(sys.argv)>1:
    print("roundtrip same:", yaml.safe_dump(d,sort_keys=False,width=100,allow_unicode=True)==raw); sys.exit()
O={o["claim"]:o for o in d["outcomes"]}
def add(c,t): O[c]["notes"]=O[c]["notes"].rstrip()+" "+t
def sub(c,a,b):
    assert O[c]["notes"].count(a)==1,(c,a); O[c]["notes"]=O[c]["notes"].replace(a,b)
Tb="The statistic averages over amplitudes, so the second step of reading b cannot change it."
W=("A neighbour that was not a regressor of a model (not tuned in the component) has no weight and is left out of the medians and means. "
   "The paper places \"the estimated weights ... for each recording site (independent variables)\" by position (Methods, linear model), and such a site has none. Counting it as weight 0 is run as a variant.")
FIG="Results, Robust frequency tuning, paragraph 1, \"several electrodes spanning 1.8 mm anteroposterior (AP) and 0.4 mm dorsoventral (DV)\""
for o in d["outcomes"]:
    for i,x in enumerate(o.get("deviations",[])):
        if x.startswith("[T] is taken as reading b"): o["deviations"][i]=x+" "+Tb
    if o["claim"] in ("fig3-weights-localized","fig3c-dv-exceeds-ap","fig3c-lower-frequencies-spread","fig3ab-tmua-weights-smaller"):
        o["deviations"].insert(1,W)
add("tuned-electrode-counts","With tone frequencies shuffled among trials, reading b calls 4.1% of electrodes tuned in high gamma (0 to 10.3 over ten shuffles) and reading a 0.3%, so reading a is very conservative.")
sub("fig1e-hg-peak","so it is not strictly unimodal. In R18_B12 the 60 Hz notch and subtracting the common average leave the outcome unchanged.",
 "so it is not strictly unimodal. The maximum at 47 Hz comes from line noise at 60 Hz in the baseline of R32_B7, and is gone from that recording and from the average after the code's notch, with the peak still at 94.5 Hz. In R18_B12 the notch and subtracting the common average leave the outcome unchanged.")
O["fig1e-hg-peak"]["deviations"][1]="The code's 60 Hz notch was run on R18_B12 and R32_B7, and subtracting the common average on R18_B12 only."
sub("fig1-hg-exceeds-5sd","which would be a partial reproduction.","which would be a partial reproduction. By chance, 0.48% of 50 ms windows of silence exceed 5 SD. With the baseline rows stored in R18_B12 and R32_B7 the share at 0 dB is 61.6%.")
O["fig2c-tonotopy"]["notes"]=("The electrode table gives x and y with no anatomical direction, and the paper delimits the fields by a rule it does not give. The paper says that Figure 2a and 2b show electrodes spanning 1.8 mm anteroposterior and 0.4 mm dorsoventral. "
 "Eight contacts span 1.4 mm, so there the 16-contact axis is anteroposterior. If R32_B7 was placed in the same way, its x is anteroposterior, but which end is anterior stays unknown, and so does the sign of the gradient that the criterion asks for. "
 "In R32_B7 best frequency (Eq. 6, adopted boundary) correlates with x at 0.70 and with y at -0.26, and neighbours differ by 0.155 octaves along x and 0.082 along y, in line with the claim up to that sign. "
 "In R6_B10, R6_B16 and R18_B12, which are square and cannot be oriented, the correlations are 0.54, -0.28 and 0.58 with x and -0.23, -0.47 and -0.51 with y, and neighbours differ by 0.056, 0.115 and 0.104 octaves along x and 0.021, 0.032 and 0.111 along y. "
 "With [Q-max] the median difference between neighbours is 0, as many electrodes share a best tone. Question for the data's owners - which way do x and y run on the brain?")
O["fig2c-tonotopy"]["deviations"].append("The likely anteroposterior axis of the 8 x 16 grid is taken from the paper ("+FIG+"). That R32_B7 was placed as in that figure is not known, so it is shown and decides nothing.")
sub("fig2d-neighbours-differ","The response areas of the two","From odd and even trials apart, 11 of the 19 exceed 1.5 octaves in both halves and in the same direction (5 in R18_B12, 6 in R32_B7). The response areas of the two")
sub("fig2h-median-bf","The test is weak, as response areas with shuffled entries give 7.97 kHz, also within tolerance.","The test cannot tell tuned electrodes from untuned ones, as response areas with shuffled entries give 7.97 kHz, also within tolerance.")
sub("fig2h-bf-by-component","Most other readings give p < 0.05, but not all,","Most other readings give p < 0.05, and all do under tuning reading a, but not all under reading b,")
sub("bf-correlated-across-components","Of 384 combinations of readings, 221 have a median within 0.825 to 0.955, and in 211","Of 672 combinations of readings, 341 have a median within 0.825 to 0.955, and in 317")
sub("fig2i-median-bandwidth","and under tuning reading a it is 1.26.","and under tuning reading a it is 1.26 (1.25 to 1.37 over the readings of tMuA). Response areas with shuffled entries give 0.35 octaves, so the match is not one that noise would give.")
sub("fig2i-bandwidth-decreases","It would be not reproduced only with the steepest rise and the full amplitude range, where nearly every width is one tone step (0.21 octaves).","It differs only with the steepest rise and the full amplitude range, where nearly every width is one tone step (0.21 octaves) and the outcome changes with the reading of tMuA.")
sub("fig3-model-fit-quality","Unthresholded multiunit activity has a median of 0.851. Neither","Over all readings of the regressors, the response and tMuA, the median for tMuA is 0.321 to 0.854, the highest for unthresholded activity. Neither")
add("fig3-model-fit-quality","With a threshold of 5 SD, 11 to 15 targets were left out for the same reason. Tuning reading a and leaving out one channel of each near-identical pair in R32_B7 change no median but that of tMuA by more than 0.005 (0.517 under tuning reading a).")
O["fig3-weights-localized"]["measured"]=85.3
sub("fig3-weights-localized","the components give 85.5 to 100% (mean 94.5; 88.6 to 94.5 over the seeds), (b) along the axes 100% (99.6 to 100),","the components give 44.2 (tMuA) to 100% (mean 85.3; 83.0 to 85.6 over the seeds), (b) along the axes 100% (95.9 to 100),")
sub("fig3-weights-localized","The other readings of [G] give the same picture.","With neighbours that were not regressors counted as weight 0, (a) gives 85.5 to 100% (mean 94.5). Under tuning reading a the means are 48.4, 95.1 and 57.1. No other reading of [G] gives 63 to 77% either.")
O["fig3c-dv-exceeds-ap"]["notes"]=("Which axis is dorsoventral is not in the files. Pooled over recordings, weights at 200 um are larger along y than x in four or five components, depending on the seed (tMuA p 0.105 under the claim's seed), and over all distances in all five. "
 "At 200 um the difference comes mostly from the two recordings of rat R6, where median weights along x are near 0. R18_B12 shows it in three components. "
 "The paper says that Figure 2a and 2b span 1.8 mm anteroposterior, which only the 16-contact axis can hold. If R32_B7 was placed in that way, x is anteroposterior and y dorsoventral, and the two readings conflict. "
 "At 200 um no component is larger along y and three are larger along x (p 0.004 or less), the reverse of the claim. Over all distances the medians are larger along y in all five, with p < 0.05 in three. "
 "The second follows from the shape of the grid, as x has more far electrodes. Over the same distances on both axes none is larger along y and three are larger along x. "
 "The claim stays blocked, as the placement of R32_B7 is an assumption and the other grids are square.")
O["fig3c-dv-exceeds-ap"]["deviations"].append("The likely anteroposterior axis of the 8 x 16 grid is taken from the paper ("+FIG+"). That R32_B7 was placed as in that figure is not known, so it is shown and decides nothing.")
x=O["fig3c-lower-frequencies-spread"]; x.pop("seed_sensitive")
x["notes"]=("The directions are the file's y and x, as the claim does not depend on which is dorsoventral. Along y chi-squared is 20.9, p = 3e-4, medians 0.528, 0.500, 0.500, 0.500 and 0.353, rank correlation -0.97, which meets the criterion under all five seeds. "
 "Along x chi-squared is 12.0, p = 0.017, medians 0.170, 0.191, 0.280, 0.302 and 0.245, rank correlation 0.70, which does not. Over the five seeds the rank correlation along x is 0.60 to 0.70 and p is 0.017 to 0.070, and the outcome is partial under each. "
 "It is also partial with each neighbour as a sample, with near-identical channels left out, and with neighbours that were not regressors counted as weight 0. "
 "With all other electrodes as regressors and one value per electrode, the rank correlation along x is -0.10 or -0.20 and the claim would be reproduced. Under tuning reading a neither direction is significant (p 0.38 and 0.13). "
 "Open question for the paper's authors - are the regressors all other electrodes or only the tuned ones, and is the sample one value per electrode or one per neighbour?")
x=O["fig3ab-tmua-weights-smaller"]; x["outcome"]="partially_reproduced"
x["notes"]=("Adopted reading. The median weight is larger for high gamma at the two neighbours along y (0.464 and 0.513 against 0.347 and 0.309) and smaller at the two along x (0.195 and 0.194 against 0.275 and 0.272), so at two of four positions, for all five seeds and all seven readings of tMuA. "
 "Median held-out R2 is 0.996 for high gamma and 0.638 for tMuA, so that part of the claim holds. Over all 28 combinations of regressors, response and tMuA, high gamma is larger at four positions in 12, at three in 5 and at two in 11. "
 "Counting neighbours that were not regressors as weight 0 gives four of four, but only because fewer neighbours are tuned in tMuA (about half, against 82% in high gamma). In R32_B7 alone high gamma is larger at all four. "
 "Open question for the paper's authors - are the regressors all other electrodes or only the tuned ones, and what is the single-trial response?")
add("fig4f-peak-near-100hz","The criterion defines no partial outcome. It is given here because one of the two peaks is within tolerance; read strictly, the claim is not reproduced.")
O["fig4g-correlation-mean-normalized"]["notes"]=("The outcome depends on the baseline of the simulated spectra. With that of the Methods, which the criterion fixes, median R is 0.775 from 10 to 1100 Hz (interquartile range 0.62 to 0.85) and 0.823 over all bins, below 0.87, under both tuning readings, both levels and all seeds. "
 "With the 0.3 s before each stimulus, which the files store and the paper's code uses, the medians are 0.901 and 0.919, within tolerance, and with the stored rows of R18_B12 and R32_B7 too, as the code would have it, 0.902 and 0.921. The stored rows of the recordings alone give 0.790 and 0.838. "
 "Question for the paper's authors - which baseline was used for the simulated spectra?")
O["fig4g-correlation-zscored"]["notes"]=("The outcome depends on the baseline of the simulated spectra and on the level. With the baseline of the Methods, which the criterion fixes, median R is 0.839 from 10 to 1100 Hz (interquartile range 0.78 to 0.90; 0.834 to 0.839 over the seeds) and 0.872 over all bins, above 0.815, so the agreement is closer than in the paper. It is not lower than with mean normalization (0.775 and 0.823). "
 "With the baseline stored in the simulation, which the paper's code uses, it is 0.785 (within tolerance) and 0.826, and with the stored rows of R18_B12 and R32_B7 too, 0.759 and 0.812, both within tolerance and both lower than with mean normalization (0.902 and 0.921), as in the paper. "
 "At -10 dB the medians are 0.755 and 0.810, also within tolerance. The question about the level under fig1-hg-exceeds-5sd bears on this claim, and so does the one about the baseline under fig4g-correlation-mean-normalized.")
sub("fig5c-curves-correspond","Without the 35 Hz run, whose magnitude sets the scale, the simulated points lie on unity on average (+0.00).","The concave shape of the simulated curve comes from the 35 Hz run, whose magnitude sets the scale and whose file has another background. Without it the simulated points lie on unity on average (+0.0045) and five of seven are within the SD, so neither (a) nor (b) would hold.")
sub("secondary-peak-375hz","The bin at 378 Hz is the only one within tolerance.","The bin at 378 Hz is the only one within tolerance. The evidence is the 46, since other bins above 140 Hz have a local maximum in 2 to 52% of electrodes, and at -70 dB the rule finds one at 378 Hz in 71, of which 8 are above 2 SE. Four simulated runs have one just outside the tolerance (337 Hz in the 29 Hz run, 424 Hz in the 23, 32 and 38 Hz runs).")
sub("fig4c-layer-time-to-peak","There are no spike times.","There are no spike times. The potentials at depths (Poly) could give a rough proxy of multiunit activity, but not a spike rate per cell.")
F=d["findings"]
assert F[2]["output"]=="finding-grid-orientation" and "baseline of the simulations" in F[-1]["statement"]
F[2]["statement"]=("Nothing gives the orientation of the electrode grid. The electrode table has x and y in micrometres without an anatomical direction, and location holds channel numbers. The paper's text implies that the 16-contact axis of an 8 x 16 grid is anteroposterior (Figure 2a and 2b span 1.8 mm on that axis), but not which end is anterior, "
 "nor that R32_B7 was placed in that way, and it says nothing of the three 8 x 8 grids. The paper's claims about the anteroposterior and dorsoventral axes cannot be settled.")
F[-1]["statement"]=("The Methods take the baseline of the simulations from the silence between stimuli without the first 50 ms after each. The code (analysis.py, get_baseline_periods) uses the baseline rows stored in the files, the 0.3 s before each stimulus. With the first the median correlations of recorded and simulated spectra are 0.775 (mean-normalized) and 0.839 (z-scored), "
 "with the second 0.901 and 0.785, near the paper's 0.91 and within its spread of 0.70, and in the paper's order.")
F+= [dict(kind="other",about="data",severity="minor",statement="R32_B7 has line noise at 60 Hz, though the paper says that shielding avoided any significant 60 Hz noise. Its baseline amplitude in the bin at 59.5 Hz is 1.14 times that at 47 Hz, against 0.66 to 0.74 in the other recordings, and 0.64 after a notch. In z-scores the evoked spectrum then dips at 60 Hz and shows a false peak at 47 Hz.",
          notebook="reproduce_baratham_2022.ipynb",output="finding-line-noise"),
     dict(kind="metadata_insufficient",severity="minor",statement="The simulation files hold two series, ECoG_i and Poly, whose description is \"no description\" and which the data set's documentation does not explain. In the 35 Hz files ECoG_i has 100 columns and refers to 4 electrodes, and in the layer and 20 Hz files Poly has 19 columns and refers to 20, so columns cannot be matched to electrodes with certainty.",
          notebook="reproduce_baratham_2022.ipynb",output="finding-simulation-series")]

# ---- round 1, reasons from the report's table
rep=open("transcripts/baratham-2022/verifier-1-report.md").read()
rows=re.findall(r"^\| ([a-z0-9-]+) \| (.+?) \| (.+) \|$",rep,re.M)
R={c:(o,t) for c,o,t in rows if c in O}; assert set(R)==set(O),set(O)-set(R)
NO="No change."
B1="The baseline the authors' code uses passes for both claims of Figure 4g and brings back the paper's order, and any \"not reproduced\" must say that it depends on this choice."
extra={
"fig2c-tonotopy":"(B3) The Results describe Figure 2a/b as spanning \"1.8 mm anteroposterior (AP) and 0.4 mm dorsoventral (DV)\". Eight contacts at 200 um span only 1.4 mm, so AP must be the 16-contact axis, which is x in R32_B7, assuming the recording was placed as in that figure. The direction stays unknown.",
"fig3c-dv-exceeds-ap":"(B3) At 200 um no component is larger along y in R32_B7, and two are significantly larger along x. Over all distances all five are larger along y. The two readings conflict.",
"fig3-weights-localized":"(B2) Electrodes that were not offered to the model get weight 0 instead of missing, which affects the shares.",
"fig3c-lower-frequencies-spread":"(B2) Electrodes that were not offered to the model get weight 0 instead of missing, which lowers tMuA medians.",
"fig3ab-tmua-weights-smaller":"(B2) Electrodes that were not offered to the model get weight 0 instead of missing. In a simple grid test, a true neighbour weight of 0.4 gives a median of 0 when 36% of electrodes are tuned.",
"fig4g-correlation-mean-normalized":"(B1) "+B1,"fig4g-correlation-zscored":"(B1) "+B1,
"fig2h-median-bf":"(B4) The median best frequency cannot separate tuned from untuned. The claim's status should carry this.",
"fig5a-simulation-magnitude-and-frequency":"(B5) The background of the 35 Hz file is 3.7 to 4.9 times that of the other runs, so it may not be the same simulation series.",
"fig5c-curves-correspond":"(B5) Without the 35 Hz file the simulated curve's mean offset from unity prints as +0.00, yet cell 82 reports \"same side True\" from the sign of that rounded-off value. The simulated concavity comes from this file.",
"secondary-peak-375hz":"(B6) A given bin is a local maximum by chance about one third of the time, so 104 of 267 is close to chance. The 46 above 2 SE are the evidence.",
"fig1-hg-exceeds-5sd":"(B7) The stored 100 to 180 ms baseline of R18_B12 and R32_B7 was not run.",
"fig1e-hg-peak":"(B10) The 60 Hz check is on the wrong recording for the 47 Hz peak, as the dip at 60 Hz is mainly in R32_B7. Line noise in the baseline is a possible cause.",
"tuned-electrode-counts":"(B8) Tuning reading a is very conservative, flagging 0% of synthetic areas with no frequency tuning against 5.5% for b, which supports adopting b. In b the second shuffle has no effect on the statistic.",
"fig3-model-fit-quality":"(B9) tMuA readings are only partly crossed. (B11) Five near-duplicate channel pairs in R32_B7 were kept, which inflates some R2 values, and tests treat electrodes as independent.",
"fig4c-layer-time-to-peak":"(B12) The notebook does not mention the series ECoG_i and Poly. Poly could give a rough multiunit proxy, but that is not the cell-averaged spike rate the criterion needs.",
"fig2i-median-bandwidth":"It asked for the bandwidth of shuffled FRAs, as was done for best frequency.",
"fig2d-neighbours-differ":"It asked for [Q-max] from odd and even trials for the 19 pairs.",
}
resp={
"tuned-electrode-counts":"Outcome unchanged. A new control shuffles the tone frequencies among real trials; reading b calls 4.1% of electrodes tuned and reading a 0.3%. The deviation, the header and the helper now say that the second shuffle of b cannot change the statistic.",
"fig1e-hg-peak":"Outcome unchanged. The notch is now run on R32_B7. It removes the 47 Hz maximum there and in the average, so line noise is the cause. This is a new finding (minor).",
"fig1e-multiunit-response":NO,
"fig1-hg-exceeds-5sd":"Outcome unchanged. The stored baseline of R18_B12 and R32_B7 gives 61.6% at 0 dB, and the chance level in silence is 0.48%; both are now in the notebook.",
"fig1-low-frequencies-unmodulated":"No change. The notes and the conclusion already give the three recordings where (a) fails.",
"fig2g-boundaries-overlap":"Outcome unchanged. (B9) Every reading of tMuA is now also run under tuning reading a, with the same result.",
"fig2c-tonotopy":"Still blocked. The passage is now quoted and used to read R32_B7, as an assumption that decides nothing, since the end that is anterior stays unknown. The finding on the grid's orientation says so too. No question to a reader was added, as this is a detail the claims file lacks and not a misreading.",
"fig2d-neighbours-differ":"Outcome unchanged. In odd and even trials apart, 11 of the 19 pairs exceed 1.5 octaves in both halves.",
"fig2h-median-bf":"Outcome unchanged, as the criterion is met. The conclusion, the notes and the README now say first that the test cannot tell tuned electrodes from untuned ones.",
"fig2h-bf-by-component":"Outcome unchanged. (B9) Every reading of tMuA is now also run under tuning reading a, where all give p < 0.05.",
"bf-correlated-across-components":"Outcome unchanged. (B9) Every reading of tMuA is now also run under tuning reading a, and the counts of combinations are updated.",
"fig2i-median-bandwidth":"Outcome unchanged. Shuffled response areas give 0.35 octaves, so noise would not give the match. The conclusion now says that the match depends on the reading, and all readings of tMuA are run under tuning reading a.",
"fig2i-bandwidth-decreases":"Outcome unchanged. (B9) Every reading of tMuA is now also run under tuning reading a, with the same outcome except where nearly all widths are one tone step.",
"fig3-model-fit-quality":"Outcome unchanged. All seven readings of tMuA are now crossed with both regressors and both responses (highest median 0.854), and tuning reading a and a fit without one channel of each near-duplicate pair are added. The summary says that electrodes are not independent.",
"fig3-weights-localized":"Outcome unchanged. An electrode that was not a regressor is now missing and not 0. Pooling (a) gives a mean of 85.3 (it was 94.5), and the old rule is kept as a variant. Tuning reading a and a fit without near-duplicate channels are added.",
"fig3c-dv-exceeds-ap":"Still blocked. The passage is now quoted and R32_B7 read with it, as an assumption that decides nothing. With the weights corrected, three components are larger along x at 200 um. A new comparison over the same distances on both axes finds none larger along y, so the result over all distances comes from the shape of the grid.",
"fig3c-lower-frequencies-spread":"Outcome unchanged. With missing weights in place of 0 it is partial under all five seeds, so it is no longer marked as seed sensitive. It rests on the choice of regressors, as all other electrodes would give a reproduction.",
"fig3ab-tmua-weights-smaller":"Changed to partially reproduced. The author's outcome rested on counting electrodes that were not regressors as weight 0. With them missing, high gamma is larger at two of four positions under the adopted readings, for every seed and every reading of tMuA. All readings of tMuA are now crossed with those of the regressors and the response.",
"fig4f-peak-near-100hz":"Outcome kept as partially reproduced, since one of the two peaks is within tolerance. The conclusion and the notes now say that the criterion defines no partial outcome and that a strict reading gives not reproduced.",
"fig4g-correlation-mean-normalized":"Outcome unchanged, as the criterion fixes the baseline of the Methods. The conclusion, the notes, the summary and the README now say that it depends on this choice. The stored baseline of the recordings is run too (B7), alone (0.790 and 0.838) and with that of the simulation (0.902 and 0.921). No question to a reader was added, as the claims file follows the Methods and lacks only the code's rule.",
"fig4g-correlation-zscored":"Outcome unchanged, as the criterion fixes the baseline of the Methods. The conclusion, the notes, the summary and the README now say that it depends on this choice. With the stored rows of both the recordings and the simulation (B7) the medians are 0.759 and 0.812, both within tolerance and below those of mean normalization.",
"fig5a-simulation-magnitude-and-frequency":"Outcome unchanged. The criterion uses all runs available. The conclusion now adds that the files do not say whether the 35 Hz run belongs to the same series.",
"fig5c-curves-correspond":"Outcome unchanged. The offset is printed to four decimals (+0.0045), and one that rounds to zero is now reported as on unity. The conclusion says that without the 35 Hz file neither condition would hold.",
"fig4c-layer-time-to-peak":"Still blocked. The two series are now listed in the data check and recorded as a finding (minor), and the notes say what Poly could give.",
"secondary-peak-375hz":"Outcome unchanged. The notebook now shows how often other bins have a local maximum and what the rule finds at -70 dB (71 electrodes, 8 above 2 SE), and the conclusion rests on the 46.",
}
res=[]
for c in [o["claim"] for o in d["outcomes"]]:
    o,t=R[c]; t=t.replace("**","").replace("`","")
    out=re.match(r"[a-z_]+",o).group(0); q=re.search(r"\((.+)\)",o)
    pre=f"({q.group(1)}) " if q and out!="blocked" else ""
    if out=="blocked": pre=f"Blocked, {q.group(1)}. "
    was="reproduced" if c=="fig3ab-tmua-weights-smaller" else O[c]["outcome"]
    res.append(dict(claim=c,agrees=out==was,outcome=out,reason=(pre[0].upper()+pre[1:] if pre else "")+t+(" "+extra[c] if c in extra else ""),response=resp.get(c,NO)))
print(sum(r["agrees"] for r in res),[r["claim"] for r in res if not r["agrees"]])
d2={}
for k,v in d.items():
    if k=="findings": d2["findings"]=v; d2["verifications"]=[dict(date="2026-12-25",kind="agent",by="Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)",
      reviewed="The first executed notebook with the conclusion cells and the summary removed, the helper module and the claims file, with the paper's text. The verifier tested helper functions on synthetic data, read the authors' code and queried the archive's listing and file headers. It did not download the data or re-run the notebook. Its report is transcripts/baratham-2022/verifier-1-report.md.",results=res)]
    else: d2[k]=v
s=yaml.safe_dump(d2,sort_keys=False,width=100,allow_unicode=True)
open(p,"w").write(s); print("em",s.count("\u2014"),"rather",len(re.findall(r"\brather\b",s)))
E
cp attempts/baratham-2022-01.yaml $TMPDIR/dev/rec_orig.yaml
python $TMPDIR/dev/rec.py rt; python $TMPDIR/dev/rec.py && python tools/entry.py check entries/baratham-2022 | tail -n 5; git diff --stat
```

```
em dashes 0 rather 0
1
Fri Dec 25 21:14:08 UTC 2026
Installed kernelspec registry-baratham-2022 in executed/baratham-2022/.venv/share/jupyter/kernels/registry-baratham-2022
0 error(s)
pass  reproduce_baratham_2022.ipynb  (1989 s)
{
 "entry": "baratham-2022",
 "python": "3.13",
 "results": [
  {
   "notebook": "reproduce_baratham_2022.ipynb",
   "ok": true,
   "seconds": 1989,
   "error": null
  }
 ]
}
```

```
roundtrip same: True
37 ['fig3ab-tmua-weights-smaller']
em 0 rather 0
0 error(s)
 attempts/baratham-2022-01.yaml                     | 578 +++++++++++++++++----
 entries/baratham-2022/csep.py                      |  47 +-
 .../baratham-2022/reproduce_baratham_2022.ipynb    | 338 +++++++++---
 3 files changed, 776 insertions(+), 187 deletions(-)
```

**Agent calls Bash**

```bash
grep -n "def .*hash\|def .*stamp" -A28 tools/entry.py | head -90; cat executed/baratham-2022/.clean-run.json
python3 - <<'E'
import json,os,re
nb=json.load(open('executed/baratham-2022/reproduce_baratham_2022.ipynb'))
t=open(os.environ['TMPDIR']+'/dev/full.txt').read()
for c in nb['cells']:
    if c['cell_type']!='code': continue
    out=''.join(''.join(o.get('text','')) for o in c['outputs'])
    if any(o['output_type']=='error' for o in c['outputs']): print("ERR",c['id'])
    if any(o.get('name')=='stderr' for o in c['outputs']): print("stderr",c['id'],[ ''.join(o['text'])[:200] for o in c['outputs'] if o.get('name')=='stderr'])
    k="######## "+c['id']
    if k in t:
        dev={l.strip() for l in t.split(k)[1].split("########")[0].splitlines()}
        m=[l[:120] for l in out.splitlines() if l.strip() and l.strip() not in dev]
        if m: print(c['id'],len(m),m[:3])
E
D=$TMPDIR/dev/code; mkdir -p $D; curl -sS -m 40 https://raw.githubusercontent.com/BouchardLab/OriginsOfECoG/199ab7cc7d6fa1c8cf899868572d031a83a05d55/analysis/simulation_analysis/analysis.py -o $D/analysis.py; grep -n "baseline" $D/analysis.py | head -30; date -u
```

Result: the fetched text is not kept.

**Agent**

Every number in the clean run matches the cached run. The README and runtime still need updating, and that means one more run, so I'll proofread everything first.

**Agent calls Bash**

```bash
python3 - <<'E'
import json,os,base64
nb=json.load(open('executed/baratham-2022/reproduce_baratham_2022.ipynb'))
for c in nb['cells']:
    s=''.join(c['source'])
    if c['cell_type']=='markdown' and s.startswith('**Result'): print('\n['+c['id']+']',s)
    if c['cell_type']=='code':
        for o in c['outputs']:
            x=''.join(o.get('text',''))
            for l in x.splitlines():
                if 'min since' in l: print('CLOCK',c['id'],l)
            if 'data' in o and 'image/png' in o['data'] and c['id'] in ('c94357bc','448bd563'):
                open(os.environ['TMPDIR']+f"/dev/{c['id']}.png",'wb').write(base64.b64decode(o['data']['image/png']))
E
```

```
CLOCK 9831adbd [loading and spectral reduction: 11.7 min since the start]

[ecec6b94] **Result: blocked (data missing).** The counts are totals over five placements, and the data set has four, with 320 channels in total against the paper's 333 electrodes tuned in high gamma alone. Under the adopted reading 268 electrodes are tuned in beta, 291 in gamma, 267 in high gamma, 228 in ultra-high gamma and 92 in tMuA. Under reading a the counts are lower (212, 134, 120, 137 and 47). When the tone frequencies are shuffled among trials, reading b still calls 4.1% of electrodes tuned in high gamma, near the 5% that a 95th percentile implies, and reading a 0.3%. Reading a is therefore very conservative, which supports the choice of b.

[292e4f67] **Result: not reproduced.** High gamma never has the most tuned electrodes. Gamma has the most when entries are shuffled within amplitudes and frequencies (287 against 266 for high gamma), and beta has the most when all entries are shuffled together (206 against 119). This holds for all five seeds. High gamma, gamma and beta are close under the first reading, and nearly every electrode is tuned in all three, so the order rests on few electrodes: 126 of 128 in gamma against 107 in high gamma in R32_B7 make most of the difference.
CLOCK e613d025 [preprocessing variants: 16.3 min since the start]

[aec443af] **Result: reproduced.** The average over 267 electrodes peaks at 94.5 Hz (z 8.47), and high gamma has the largest mean of the five components (7.47, against 4.95 for gamma and 3.39 for ultra-high gamma). This holds in each recording, at -10 dB, for both tuning readings, and for the electrodes the code would select. The average is not strictly unimodal: it has smaller local maxima at 47 Hz (5.58), 378 Hz (3.03) and 952 Hz (0.62). The peak ranges from 75 Hz to 168 Hz between recordings. The maximum at 47 Hz comes from line noise in R32_B7, whose baseline is raised at 60 Hz, so that the z-score dips there (next cell). After the code's n
[... 74 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/readme.py <<'E'
p="entries/baratham-2022/README.md"; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
r("| Median best frequency about 8.5 kHz | Reproduced |","| Median best frequency about 8.5 kHz | Reproduced, by a test that cannot tell tuned from untuned electrodes |")
r("| Lower frequencies spread farther | Partially reproduced, on an assumption, seed sensitive |","| Lower frequencies spread farther | Partially reproduced, on an assumption |")
r("| Weights are smaller for multiunit activity than for high gamma | Reproduced, on an assumption |","| Weights are smaller for multiunit activity than for high gamma | Partially reproduced, on an assumption |")
r("| Correlation of recorded and simulated spectra, mean-normalized | Not reproduced |","| Correlation of recorded and simulated spectra, mean-normalized | Not reproduced, depends on the baseline |")
r("| The same, z-scored | Not reproduced, on an assumption |","| The same, z-scored | Not reproduced, on an assumption, depends on the baseline |")
r("attempt record, with the reasons,","\"Depends on the baseline\" marks two claims that are not reproduced with the simulated baseline that the\nMethods describe and would be with the one that the paper's code uses.\n\nThe attempt record, with the reasons,")
r("The notebook runs the other readings too. The\n","The notebook runs the other readings too.\n")
r("channels.\n\n- `rep","channels. Controls show what several tests give by chance: the tuning test, the median best frequency and\nbandwidth, the 5 SD threshold and the peak near 375 Hz.\n\n- `rep")
r("It takes about 41 minutes. About 14 of these read\n  and filter 320 channels, and 20 fit the linear models.","It takes about 33 minutes. About 12 of these read\n  and filter 320 channels, and 15 fit the linear models.")
open(p,"w").write(s)
p="entries/baratham-2022/entry.yaml"; s=open(p).read(); r("runtime_minutes: 41","runtime_minutes: 33"); open(p,"w").write(s)
E
python3 $TMPDIR/dev/readme.py; sed -n 44,80p entries/baratham-2022/README.md
```

```
| Spike timing by layer, segment counts, and the two regressions (four claims) | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

Outcomes "on an assumption" rest on a choice the paper leaves open, such as the level of the tones
or how the boundary of a response area is drawn. The notebook runs the other readings too.
"Depends on the baseline" marks two claims that are not reproduced with the simulated baseline that the
Methods describe and would be with the one that the paper's code uses.

The attempt record, with the reasons, the assumptions and the questions for the authors, is
[`attempts/baratham-2022-01.yaml`](../../attempts/baratham-2022-01.yaml).

Checks made on the data: the marks against the trials tables; the tone sequence of the two
recordings without a trials table, against their neural responses; the frequency and level codes
against the sound itself in R32_B7; the spectral amplitudes against those stored by the authors;
the sum of the simulated parts against the full signal; and duplicates among recordings and
channels. Controls show what several tests give by chance: the tuning test, the median best frequency and
bandwidth, the 5 SD threshold and the peak near 375 Hz.

- `reproduce_baratham_2022.ipynb`: the analysis. It takes about 33 minutes. About 12 of these read
[... 3 more lines not kept]
```

**Agent**

The conclusions match the outputs. I'll clarify one sentence, then do the final run on the finished entry.

**Agent calls Bash**

```bash
python3 - <<'E'
p="entries/baratham-2022/reproduce_baratham_2022.ipynb"; s=open(p).read()
a="With other readings of the regressors and the response it holds at two to four positions: of the 28 combinations 12 give four, 5 give three and 11 give two."
assert s.count(a)==1
s=s.replace(a,"Over all 28 combinations of the readings of the regressors, the response and tMuA, high gamma is larger at four positions in 12, at three in 5 and at two in 11.")
open(p,"w").write(s)
E
python tools/entry.py all entries/baratham-2022 > $TMPDIR/dev/all2.txt 2>&1; tail -n 4 $TMPDIR/dev/all2.txt; date -u; git status --short | head
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json,os,yaml,re
nb=json.load(open('executed/baratham-2022/reproduce_baratham_2022.ipynb'))
t=open(os.environ['TMPDIR']+'/dev/full.txt').read(); bad=0
for c in nb['cells']:
    if c['cell_type']!='code': continue
    assert not any(o['output_type']=='error' for o in c['outputs'])
    out=''.join(''.join(o.get('text','')) for o in c['outputs']); k="######## "+c['id']
    if k in t:
        dev={l.strip() for l in t.split(k)[1].split("########")[0].splitlines()}
        m=[l[:120] for l in out.splitlines() if l.strip() and l.strip() not in dev]
        if m: print(c['id'],len(m),m[0])
d=yaml.safe_load(open('attempts/baratham-2022-01.yaml'))
from collections import Counter
print(Counter(o['outcome'] for o in d['outcomes']), [o['claim'] for o in d['outcomes'] if o.get('seed_sensitive')])
summ=''.join(nb['cells'][-1]['source'])
for o in d['outcomes']:
    row=re.search(r'\| '+o['claim']+r' \| (.+) \|',summ).group(1)
    w=o['outcome'].replace('_',' ')
    if not row.startswith(w) or ('assumed' in row)!=bool(o.get('assumed')): print("MISMATCH",o['claim'],row,w,o.get('assumed'))
tags={x for c in nb['cells'] for x in c['metadata'].get('tags',[])}
print([f['output'] for f in d['findings'] if f.get('output') and f['output'] not in tags], len(d['findings']))
for r in d['verifications'][0]['results'][:4]+[r for r in d['verifications'][0]['results'] if not r['agrees']]: print(r)
E
python tools/entry.py check entries/baratham-2022 | tail -n 2; git diff --stat; git status --short; date -u
```

```
Installed kernelspec registry-baratham-2022 in executed/baratham-2022/.venv/share/jupyter/kernels/registry-baratham-2022
0 error(s)
pass  reproduce_baratham_2022.ipynb  (2038 s)
Fri Dec 25 21:48:54 UTC 2026
 M attempts/baratham-2022-01.yaml
 M entries/baratham-2022/README.md
 M entries/baratham-2022/csep.py
 M entries/baratham-2022/entry.yaml
 M entries/baratham-2022/reproduce_baratham_2022.ipynb
?? .bash_profile
?? .bashrc
?? .gitconfig
?? .idea
?? .mcp.json
```

```
e613d025 7 R18_B12, as analysed: n 54, peak 106.1 Hz, z 8.38; means beta to tMuA [1.66, 4.75, 7.15, 1.64, 0.25]; local maxima ['12 
74add1ff 1 [models: 24.0 min since the start]
Counter({'reproduced': 16, 'partially_reproduced': 9, 'blocked': 7, 'not_reproduced': 6}) []
[] 20
{'claim': 'tuned-electrode-counts', 'agrees': True, 'outcome': 'blocked', 'reason': 'Blocked, data_missing. Four of five placements are archived. The four-recording counts (reading b: 268/291/267/228, tMuA 74–130) cannot be compared with five-placement totals. Beta and gamma landing near 260 and 292 is not a match. (B8) Tuning reading a is very conservative, flagging 0% of synthetic areas with no frequency tuning against 5.5% for b, which supports adopting b. In b the second shuffle has no effect on the statistic.', 'response': 'Outcome unchanged. A new control shuffles the tone frequencies among real trials; reading b calls 4.1% of electrodes tuned and reading a 0.3%. The deviation, the header and the helper now say that the second shuffle of b cannot change the statistic.'}
{'claim': 'hg-most-tuned', 'agrees': True, 'outcome': 'not_reproduced', 'reason': 'High gamma is never the largest under either [T] reading or any seed (cell 23). Gamma leads in reading b (287–289 vs 265–271) and beta in reading a (206–213 vs 117–122).', 'response': 'No change.'}
{'claim': 'fig1e-hg-peak', 'agrees': True, 'outcome': 'reproduced', 'reason': 'The peak is at 94.5 Hz (z 8.47) and high gamma has the largest component mean (cell 26). There is also a local maximum at 47 Hz with 66% of the peak height, and one at 378 Hz, so "unimodal" is loose. (B10) The 60 Hz check is on the wrong recording for the 47 Hz peak, as the dip at 60 Hz is mainly in R32_B7. Line noise in the baseline is a possible cause.', 'response': 'Outcome unchanged. The notch is now run on R32_B7. It removes the 47 Hz maximum there and in the average, so line noise is the cause. This is a new finding (minor).'}
{'claim': 'fig1e-multiunit-response',
[... 25 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la scripts | head; ls -la entries/baratham-2022; date -u
```

```
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 25 19:38 scripts
total 364
drwxr-xr-x   4 runner runner   4096 Dec 25 20:01 .
drwxr-xr-x 541 runner runner  20480 Dec 25 19:43 ..
drwxr-xr-x   3 runner runner   4096 Dec 25 20:01 .claude
-rw-r--r--   1 runner runner   4662 Dec 25 21:14 README.md
drwxr-xr-x   2 runner runner   4096 Dec 25 20:01 __pycache__
-rw-r--r--   1 runner runner  27607 Dec 25 20:01 csep.py
-rw-r--r--   1 runner runner   1024 Dec 25 21:14 entry.yaml
-rw-r--r--   1 runner runner 152044 Dec 25 21:14 reproduce_baratham_2022.ipynb
-rw-r--r--   1 runner runner     86 Dec 25 19:43 requirements.in
-rw-r--r--   1 runner runner 138262 Dec 25 19:43 requirements.lock.txt
Fri Dec 25 21:49:04 UTC 2026
```

**Agent calls Bash**

```bash
find entries/baratham-2022/.claude -ls; rm -r entries/baratham-2022/__pycache__; python3 - <<'E'
import sys,json; sys.path.insert(0,'tools')
from pathlib import Path
import entry
print(entry.entry_hash(Path('entries/baratham-2022'))==json.load(open('executed/baratham-2022/.clean-run.json'))['hash'])
E
git status --short --ignored entries/baratham-2022
```

```
8549785      4 drwxr-xr-x   3 runner   runner       4096 Dec 25 20:01 entries/baratham-2022/.claude
  8549786      4 drwx------   2 runner   runner       4096 Dec 25 20:01 entries/baratham-2022/.claude/.cc-writes
True
 M entries/baratham-2022/README.md
 M entries/baratham-2022/csep.py
 M entries/baratham-2022/entry.yaml
 M entries/baratham-2022/reproduce_baratham_2022.ipynb
```

**Agent**

The round-1 revision of `baratham-2022-01` is done: one outcome changed, to the one the verifier gave. The entry ran cleanly from its locked environment in 34 minutes, and the check gives 0 errors. The record now has 16 claims reproduced, 9 partially reproduced, 6 not reproduced and 7 blocked. Nothing is committed.

## Outcomes
- **`fig3ab-tmua-weights-smaller`:** changed from reproduced to partially reproduced. My code gave weight 0 to electrodes that were never offered to a model. With those treated as missing, high gamma is larger at two of four positions, for every seed.
- **`fig3c-lower-frequencies-spread`:** still partially reproduced. All five seeds now agree, so it is no longer marked seed sensitive.
- **The two `fig4g` claims:** still not reproduced. The conclusions, notes and README now say this depends on the baseline. The paper's code uses the stored baseline, and with that both would match.

## Corrected or added
- **Figure 3:** all tMuA readings are now crossed with the regressor and response readings. I also added variants for the other tuning reading and for leaving out near-identical channels.
- **Grid orientation:** I now use the paper's "1.8 mm by 0.4 mm" passage to read R32_B7, as an assumption that decides nothing. `fig2c-tonotopy` and `fig3c-dv-exceeds-ap` stay blocked. If that reading is right, R32_B7 does not support larger dorsoventral weights.
- **47 Hz peak:** it comes from 60 Hz line noise in R32_B7 and disappears after the notch.
- **Chance levels:** I added controls for the tuning test, the 5 SD share, bandwidth and the 375 Hz peak. Best tones are also compared between odd and even trials: 11 of the 19 differing pairs hold in both halves.
- **Figure 5:** the comparison no longer relies on the sign of a value that rounds to zero.
- **New findings, both minor:** the line noise in R32_B7, and two undescribed series in the simulation files.

## Not done
- **No question for a reader:** the verifier's two points about the claims file are omissions, not misreadings, so the protocol does not send them to a reader.
- **`fig4f-peak-near-100hz`:** kept as partially reproduced, as the verifier also gave. The notes say its criterion defines no partial outcome, and that read strictly it is not reproduced.
- **Electrode independence:** the tests still treat electrodes as independent, as the paper does. The summary now says this makes the p-values too small.

## End of run

44 turns, 110 minutes, $5.00 at API prices, result: success.
