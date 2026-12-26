# baratham-2022 · author-revise-2 · run 51858047836

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; ls -la entries/baratham-2022 entries/baratham-2022/* transcripts/baratham-2022 questions | head -120; cat transcripts/baratham-2022/verifier-2-report.md
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0c304da9-ae46-42bd-a65e-08232b754778/tool-results/b1bs49yj4.txt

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
Fri Dec 25 22:43:47 UTC 2026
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
[... 234 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n '^#' docs/protocol.md; grep -n -i 'critical\|severity' docs/protocol.md
```

```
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
795:### Round 2: with the author's conclusions
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
ls attempts/baratham-2022* claims/baratham* ; f=$(ls attempts/baratham-2022*.yaml attempts/baratham-2022*/* 2>/dev/null|head -1); wc $f; cat $f | head -c 60000 | head -330
```

```
attempts/baratham-2022-01.yaml
claims/baratham-2022.yaml
 1153 12637 79826 attempts/baratham-2022-01.yaml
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
[... 313 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
n=json.load(open('entries/baratham-2022/reproduce_baratham_2022.ipynb'))
for i,c in enumerate(n['cells']):
    s=''.join(c['source'])
    if c['cell_type']=='markdown': print(f'--- {i} md {c.get("id")}'); print(s)
E
cat entries/baratham-2022/README.md entries/baratham-2022/entry.yaml; ls executed | grep barat; ls questions/baratham* transcripts/baratham-2022 summaries | grep -i barath
```

```
<persisted-output>
Output too large (48.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0c304da9-ae46-42bd-a65e-08232b754778/tool-results/bviy5tapf.txt

Preview (first 2KB):
--- 0 md 884dc564
# Reproducing Baratham et al. (2022) from CRCNS ac-7

Paper: Baratham VL, Dougherty ME, Hermiz J, Ledochowitsch P, Maharbiz MM, Bouchard KE (2022). Columnar Localization and Laminar Origin of Cortical Surface Electrical Potentials. *Journal of Neuroscience*. [doi:10.1523/JNEUROSCI.1787-21.2022](https://doi.org/10.1523/JNEUROSCI.1787-21.2022). The claims file was written from the version of record, as the text of its PubMed Central page; no figure was seen.

Dataset: [CRCNS ac-7](https://crcns.org/data-sets/ac/ac-7), [doi:10.6080/K0VT1Q93](https://doi.org/10.6080/K0VT1Q93), relation id `crcns:ac-7/unversioned`. CRCNS does not version its data sets and the paper cites no version, so the version is recorded as `unversioned`. What was read is the only copy in the archive's public bucket, under `ac-7/live/`, with the description of version 0.6 (13 August 2021). The MD5 sums of the files as read for this attempt fix what that was:

| File (`data/*.nwb`) | MD5 |
|---|---|
| R6_B10 | 8cd8c685d2ba5598b4e1735edb930f01 |
| R6_B16 | 7d7c8c4abecdb2c1e15d2c849c2151fe |
| R18_B12 | c802bec72775b6f5a1076926ab84248f |
| R32_B7 | d73ba2a297cccd6f2ada9e2d9dadf3cd |
| ampl_vary_20hz | 6e43e6c2143dfc9488380731a56134aa |
| ampl_vary_23hz | 6bce758f2d4007a78720ac13d7fb9a9b |
| ampl_vary_26hz | 767146286d3cca95e27d150b30aa5adb |
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 330,760p attempts/baratham-2022-01.yaml
```

```
<persisted-output>
Output too large (30.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0c304da9-ae46-42bd-a65e-08232b754778/tool-results/bjwkcoptu.txt

Preview (first 2KB):
    Over all readings of the regressors, the response and tMuA, the median for tMuA is 0.321 to 0.854,
    the highest for unthresholded activity. Neither the full nor the partial criterion is met under any
    reading of the regressors, the response or tMuA. Over the seeds the tMuA median is 0.585 to 0.664
    and the lowest R2 -0.09 to -0.88. One model with a threshold of 4 SD, under the seed plus 3000, was
    left out because the response did not vary. With a threshold of 5 SD, 11 to 15 targets were left out
    for the same reason. Tuning reading a and leaving out one channel of each near-identical pair in R32_B7
    change no median but that of tMuA by more than 0.005 (0.517 under tuning reading a).
  deviations:
  - The regressors are the other electrodes tuned in the component ("all other active electrodes", Methods),
    and the response is the mean within 5 ms of the channel's high gamma peak. The Results say "all other
    electrodes". An assumption; all four combinations are run.
  - UoI Lasso is written out in csep.py, as pyuoi 1.1.1 does not install on this Python, with that package's
    default settings (24 selection and 24 estimation resamples, 48 penalties down to 0.001 of the largest).
    The paper gives no settings. An assumption.
  - tMuA is taken as crossings of 4 SD of the noise (median absolute value / 0.6745) in the 500 to 1100
    Hz band, counted in 2.5 ms bins and z-scored. The paper names a threshold and does not give it. An
[... 7 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 760,1153p attempts/baratham-2022-01.yaml
```

```
output: finding-near-identical-channels
- kind: other
  about: data
  severity: major
  statement: The 35 Hz simulation (simulation_ecp_layers) has a background 3.7 to 4.9 times that of the
    seven ampl_vary runs, though the paper gives one input between stimuli for all. The files do not say
    what differs. Compared across files, its response is larger than that of the 38 and 44 Hz runs. The
    files also state volt for values up to 3.4, which fit millivolts.
  notebook: reproduce_baratham_2022.ipynb
  output: finding-simulation-scale
- kind: data_missing
  severity: major
  statement: The simulation files hold the surface potential by layer and slice only. The spike times,
    somatic membrane potentials, and numbers and depths of neurons and segments that Figures 4c, 6f, 7a,
    7b and 7h need are in neither the data set nor the code repository.
  notebook: reproduce_baratham_2022.ipynb
  output: finding-simulation-inputs-missing
- kind: metadata_error
  severity: minor
  statement: In R6_B16 and R18_B12 the series recorded_stim is a sample-for-sample copy of recorded_mark.
[... 374 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 503,676p docs/protocol.md; sed -n 766,840p docs/protocol.md
```

```
### 5. Record the attempt

Write `attempts/<paper>-<nn>.yaml`, numbered after the paper's earlier attempts.

- **`datasets`**: every dataset the attempt used, each with `archive`, `id`,
  the pinned `version`, its `doi` where the archive gives one, and
  `relation` as `papers/datasets/<paper>.yaml` gives it (`primary` or
  `reuses`). Use as many of the paper's datasets as can be loaded.
- **`missing_datasets`**: each dataset the paper's claims rest on that this
  attempt could not use, with `archive` and `id` where it has them, and
  `why` (not in any open archive, not yet converted, unreadable). A missing
  dataset does not stop the attempt: test what the others allow, and block
  each claim that needs a missing one with `dataset_missing`. The site flags
  the attempt, so that a later one can add the dataset.

- **One outcome per claim**, including blocked ones. The outcome describes the
  result, not the method:
  - `reproduced`: the result matches the claim.
  - `partially_reproduced`: the effect is present but weaker, or holds only in
    part.
[... 208 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/w; python3 - <<'E'
import json,os
n=json.load(open('entries/baratham-2022/reproduce_baratham_2022.ipynb'))
o=open(os.environ['TMPDIR']+'/w/all.txt','w')
for i,c in enumerate(n['cells']):
    s=''.join(c['source'])
    o.write(f'--- {i} {c["cell_type"]} {c.get("id")} {c["metadata"]}\n{s}\n')
    for x in c.get('outputs',[]):
        t=''.join(x.get('text',[])) or ''.join(x.get('data',{}).get('text/plain',[]))
        o.write('>>> OUT\n'+t+'\n')
E
wc $TMPDIR/w/all.txt; sed -n 1,420p $TMPDIR/w/all.txt
```

```
<persisted-output>
Output too large (32.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0c304da9-ae46-42bd-a65e-08232b754778/tool-results/bpshsc6gb.txt

Preview (first 2KB):
  1516  18204 124265 /tmp/claude-1001/w/all.txt
--- 0 markdown 884dc564 {}
# Reproducing Baratham et al. (2022) from CRCNS ac-7

Paper: Baratham VL, Dougherty ME, Hermiz J, Ledochowitsch P, Maharbiz MM, Bouchard KE (2022). Columnar Localization and Laminar Origin of Cortical Surface Electrical Potentials. *Journal of Neuroscience*. [doi:10.1523/JNEUROSCI.1787-21.2022](https://doi.org/10.1523/JNEUROSCI.1787-21.2022). The claims file was written from the version of record, as the text of its PubMed Central page; no figure was seen.

Dataset: [CRCNS ac-7](https://crcns.org/data-sets/ac/ac-7), [doi:10.6080/K0VT1Q93](https://doi.org/10.6080/K0VT1Q93), relation id `crcns:ac-7/unversioned`. CRCNS does not version its data sets and the paper cites no version, so the version is recorded as `unversioned`. What was read is the only copy in the archive's public bucket, under `ac-7/live/`, with the description of version 0.6 (13 August 2021). The MD5 sums of the files as read for this attempt fix what that was:

| File (`data/*.nwb`) | MD5 |
|---|---|
| R6_B10 | 8cd8c685d2ba5598b4e1735edb930f01 |
| R6_B16 | 7d7c8c4abecdb2c1e15d2c849c2151fe |
| R18_B12 | c802bec72775b6f5a1076926ab84248f |
| R32_B7 | d73ba2a297cccd6f2ada9e2d9dadf3cd |
| ampl_vary_20hz | 6e43e6c2143dfc9488380731a56134aa |
| ampl_vary_23hz | 6bce758f2d4007a78720ac13d7fb9a9b |
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/baratham-2022/README.md entries/baratham-2022/entry.yaml; git status --short; ls executed | head -5; find . -path ./node_modules -prune -o -name '*baratham*' -print; sed -n 483,502p docs/protocol.md; df -h . ; nproc; free -g
```

```
# Baratham et al. (2022) from CRCNS ac-7

Tests the findings of [Baratham et al. (2022)](https://doi.org/10.1523/JNEUROSCI.1787-21.2022) on
[CRCNS ac-7](https://doi.org/10.6080/K0VT1Q93), which holds surface (uECoG) recordings of tone
responses in rat auditory cortex and the simulated surface potential of one cortical column. The
data set has four of the paper's five placements, from three of its four rats.

| Claim | Outcome |
|---|---|
| Numbers of electrodes tuned in each component | Blocked: data missing |
| High gamma has the most tuned electrodes | Not reproduced |
| The evoked spectrum peaks in high gamma | Reproduced |
| Responses above 500 Hz | Reproduced |
| High gamma often exceeds 5 SD at the best tone | Reproduced, on an assumption |
| Little modulation below 10 Hz | Reproduced |
| V-shaped tuning in high gamma and multiunit activity | Partially reproduced |
| Boundaries of the response areas overlap between components | Not reproduced, on an assumption |
| Best frequency rises from posterior to anterior | Blocked: metadata insufficient |
| Neighbouring electrodes can differ strongly in tuning | Reproduced, on an assumption |
| Median best frequency about 8.5 kHz | Reproduced, by a test that cannot tell tuned from untuned electrodes |
[... 123 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json,os
n=json.load(open('executed/baratham-2022/reproduce_baratham_2022.ipynb'))
W=os.environ['TMPDIR']+'/w/'
cs=[]
for i,c in enumerate(n['cells']):
    s=f'--- {i} {c["cell_type"]} {c.get("id")} {c["metadata"].get("tags")}\n'+''.join(c['source'])+'\n'
    for x in c.get('outputs',[]):
        t=''.join(x.get('text',[])) or ''.join(x.get('data',{}).get('text/plain',[]))
        s+='>>> OUT\n'+t+'\n'
    cs.append(s)
json.dump(cs,open(W+'cells.json','w'))
print(len(cs),[len(c) for c in cs])
E
cat > $TMPDIR/w/c.py <<'E'
import json,sys,os
cs=json.load(open(os.environ['TMPDIR']+'/w/cells.json'))
for a in sys.argv[1:]:
    p=a.split('-');
    for i in range(int(p[0]),int(p[-1])+1): print(cs[i])
E
python3 $TMPDIR/w/c.py 1-3
```

```
142 [5410, 952, 200, 3402, 2049, 985, 697, 1601, 565, 750, 652, 1139, 1583, 1755, 920, 2849, 1205, 1759, 1717, 3624, 117, 229, 3540, 678, 124, 2433, 565, 221, 170, 4368, 3302, 909, 863, 143, 2314, 345, 213, 4235, 590, 137, 2126, 377, 70, 201, 6834, 591, 182, 17474, 624, 243, 3596, 3322, 1206, 1185, 164, 6974, 991, 117, 10481, 702, 112, 15799, 615, 207, 15023, 490, 172, 13913, 644, 175, 17800, 564, 459, 197, 10290, 684, 267, 7415, 718, 160, 10977, 1447, 228, 18043, 873, 205, 8940, 812, 362, 174, 4019, 1227, 635, 217, 3505, 665, 200, 1842, 826, 185, 3537, 370, 59, 246, 3378, 558, 249, 13814, 695, 199, 9685, 591, 192, 244, 1357, 277, 230, 2192, 376, 171, 918, 205, 190, 1711, 276, 171, 1149, 258, 181, 1320, 206, 174, 5796, 864, 201, 258, 212, 252, 1643, 674, 97, 4714]
--- 1 code 9831adbd None
import os
for v in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[v] = "1"
import itertools
import time
from concurrent.futures import ProcessPoolExecutor

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

import csep
from csep import CFS, CIDX, COMPS, RECS

pd.set_option("display.width", 200)
pd.set_option("display.max_columns", 40)
np.set_printoptions(linewidth=180, suppress=True, legacy="1.25")   # plain numbers in lists
[... 49 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/w/c.py 91-96
```

**Agent calls Bash**

```bash
python3 $TMPDIR/w/c.py 85-88
```

```
--- 91 code c24362f0 None
fig, axs = plt.subplots(1, 2, figsize=(9, 3))
for ax, E, S, name in ((axs[0], RATIO[7][t], r["ratio"], "ratio to baseline mean"), (axs[1], SPEC[7][t], r["z"], "z-score")):
    ax.plot(CFS, (E / E.max(1, keepdims=True)).T, color="0.8", lw=0.3)
    ax.plot(CFS, E.mean(0) / E.mean(0).max(), "k", lw=2, label="recordings")
    ax.plot(CFS, S.mean(0) / S.mean(0).max(), "C3", lw=2, label="simulation, 100-1000 ms baseline")
    q = sim_response(s35, stored=True)["ratio" if E is not SPEC[7][t] and name.startswith("ratio") else "z"].mean(0)
    ax.plot(CFS, q / q.max(), "C3--", lw=1, label="simulation, stored baseline")
    ax.set(xscale="log", title=name + " / maximum", xlabel="Neural frequency (Hz)", ylim=(-0.3, 1.05))
    print(name, "smallest value outside the axes:", round(float((E / E.max(1, keepdims=True)).min()), 2), "; points below -0.3:", int(((E / E.max(1, keepdims=True)) < -0.3).sum()), "of", E.size)
axs[0].legend(frameon=False, fontsize=7)
plt.show()
>>> OUT
ratio to baseline mean smallest value outside the axes: 0.02 ; points below -0.3: 0 of 14364

>>> OUT
z-score smallest value outside the axes: -0.52 ; points below -0.3: 11 of 14364

>>> OUT
<Figure size 900x300 with 2 Axes>
[... 54 more lines not kept]
```

```
--- 85 markdown e523ce9a None
### fig3ab-tmua-weights-smaller

> Weights are larger for high gamma than for tMuA, so the multiunit signal is explained less by surrounding electrodes and is more localized.

--- 86 code c94357bc ['claim:fig3ab-tmua-weights-smaller']
def compare(key, zero=False):
    A, _ = weights(key, zero)
    M = np.nanmedian(A, 0)
    return [(round(float(at(M[2], o)), 3), round(float(at(M[4], o)), 3)) for o in four]
for reg, which in READ:
    for mk in MUA.values():
        v = compare((reg, which, mk, 0, "fig3ab-tmua-weights-smaller") if (reg, which, mk) == ("a", "a", MAIN) else (reg, which, mk))
        print(f"regressors {reg}, response {which}, tMuA {[k for k, x in MUA.items() if x == mk][0]}: median weight (high gamma, tMuA) at +x, -x, +y, -y {v}; larger for high gamma at {sum(a > b for a, b in v)} of 4")
print("Seeds, regressors a, response a:", [sum(a > b for a, b in compare(("a", "a", MAIN, s, "fig3ab-tmua-weights-smaller"))) for s in range(5)])
main = ("a", "a", MAIN, 0, "fig3ab-tmua-weights-smaller")
for lab, key, zero in [("electrodes that were not regressors counted as weight 0", main, True)] + [(k, q, False) for k, q in OTHER.items()]:
    v = compare(key, zero)
    print(f"Variant, {lab}: {v}; larger for high gamma at {sum(a > b for a, b in v)} of 4")
A, r = weights(main)
[... 71 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/w/c.py 80-84
```

```
<persisted-output>
Output too large (30.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0c304da9-ae46-42bd-a65e-08232b754778/tool-results/bzorb96ta.txt

Preview (first 2KB):
--- 80 code 3ecb4d1f ['claim:fig3c-dv-exceeds-ap']
def axis_mean(A, ax, near):
    o = NEAR[ax] if near else [(d, 0) if ax == "x" else (0, d) for d in range(-15, 16) if d and (ax == "x" or abs(d) <= 7)]
    return np.nanmean(np.stack([at(A, q) for q in o]), 0)         # targets x components

def matched(A):
    """Per target, the mean over the distances (200 to 1400 um) at which it has a regressor on both axes."""
    d = np.arange(1, 8)
    x, y = (np.stack([np.nanmean(np.stack([at(A, (s * j, 0) if ax == "x" else (0, s * j)) for s in (1, -1)]), 0) for j in d]) for ax in "xy")
    ok = np.isfinite(x) & np.isfinite(y)
    return tuple(np.nanmean(np.where(ok, v, np.nan), 0) for v in (x, y))

def dv_ap(key, near, which_rec=None, zero=False):
    A, r = weights(key, zero)
    if which_rec is not None:
        A = A[np.isin(r, which_rec)]
[... 18 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/w/c.py 66-68 44-45
```

```
--- 66 markdown a041d6b9 None
### fig2i-median-bandwidth

> The median auditory bandwidth of tuned electrodes, full width at half maximum of the FRA, is about 1.5 octaves.

--- 67 code 23245963 ['claim:fig2i-median-bandwidth']
rows = []
for sc in SC:
    for mode in MODES:
        for name, mk in MUA.items():
            m, pooled, mm = medians(by_component("fig2i-median-bandwidth", BW[sc], mode, mk))
            hit = [n for n, ok in zip("abc", (all(abs(x - 1.5) <= .15 for x in m), abs(pooled - 1.5) <= .15, abs(mm - 1.5) <= .15)) if ok]
            rows.append({"[A] reading": sc, "tuning": mode, "MuA reading": name, **{c: round(x, 2) for c, x in zip(COMPS, m)}, "pooled": round(pooled, 2), "median of medians": round(mm, 2), "within tolerance": ",".join(hit) or "none"})
print("Median bandwidth (octaves); paper 1.5, tolerance 1.35 to 1.65; tones are", round(lf[1] - lf[0], 3), "octaves apart")
print(pd.DataFrame(rows).to_string(index=False))
print("Seeds, reading first-a, tuning b (pooled, median of medians):", [tuple(round(x, 2) for x in medians(by_component("fig2i-median-bandwidth", BW["first-a"], "b", MAIN, s))[1:]) for s in range(5)])
g = by_component("fig2i-median-bandwidth", BW["first-a"], "b", MAIN)
ks, t = groups("fig2i-median-bandwidth", "b", MAIN)
print("Pooled median by recording, reading first-a:", {n: round(float(np.nanmedian(np.concatenate([BW["first-a"][t[:, j] & (rec == i), k] for j, k in enumerate(ks)]))), 2) for i, n in enumerate(RECS)})
rng = np.random.default_rng(csep.seed("fig2i-median-bandwidth", 1))
[... 210 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/w/c.py 140-142 31-32 108 111-113
```

```
Exit code 1
--- 140 code 4d3860ad None
pool.shutdown()
clock("end")
>>> OUT
[end: 32.0 min since the start]


--- 141 markdown a5d88c16 None
## Summary

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

| Claim | Outcome |
|---|---|
| tuned-electrode-counts | blocked: data missing |
| hg-most-tuned | not reproduced |
| fig1e-hg-peak | reproduced |
| fig1e-multiunit-response | reproduced |
| fig1-hg-exceeds-5sd | reproduced (assumed) |
[... 64 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/w/c.py 54-56 4-5 30 74
```

```
--- 54 markdown 6bc998d7 None
### fig2d-neighbours-differ

> Neighbouring electrodes located in different auditory fields can have very different frequency tuning.

--- 55 code 83edcfcc ['claim:fig2d-neighbours-differ']
pairs = []
for i, n in enumerate(RECS):
    idx, m = np.flatnonzero(rec == i), meta[n]
    for a in range(len(idx)):
        for b in range(a):
            if abs(m["x"][a] - m["x"][b]) + abs(m["y"][a] - m["y"][b]) == 200:
                pairs.append((idx[a], idx[b]))
pairs = np.array(pairs)
def differ(v, s=0, mode="b"):
    t = T(mode, seeds("fig2d-neighbours-differ")[s], [2])[:, 0]
    p = pairs[t[pairs].all(1)]
    d = np.abs(np.log2(v[p[:, 0]] / v[p[:, 1]]))
    return p, d
for name, v in [("Eq. 6 (" + ",".join(q) + ")", BF[q][:, 2]) for q in QS] + [("Q-max", F[qmax] / 1000)]:
[... 266 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 390,470p attempts/baratham-2022-01.yaml
```

```
blocked_by: metadata_insufficient
  notebook: reproduce_baratham_2022.ipynb
  output: claim:fig3c-dv-exceeds-ap
  notes: Which axis is dorsoventral is not in the files. Pooled over recordings, weights at 200 um are
    larger along y than x in four or five components, depending on the seed (tMuA p 0.105 under the claim's
    seed), and over all distances in all five. At 200 um the difference comes mostly from the two recordings
    of rat R6, where median weights along x are near 0. R18_B12 shows it in three components. The paper
    says that Figure 2a and 2b span 1.8 mm anteroposterior, which only the 16-contact axis can hold. If
    R32_B7 was placed in that way, x is anteroposterior and y dorsoventral, and the two readings conflict.
    At 200 um no component is larger along y and three are larger along x (p 0.004 or less), the reverse
    of the claim. Over all distances the medians are larger along y in all five, with p < 0.05 in three.
    The second follows from the shape of the grid, as x has more far electrodes. Over the same distances
    on both axes none is larger along y and three are larger along x. The claim stays blocked, as the
    placement of R32_B7 is an assumption and the other grids are square.
  deviations:
  - The regressors are the other electrodes tuned in the component ("all other active electrodes", Methods),
    and the response is the mean within 5 ms of the channel's high gamma peak. The Results say "all other
    electrodes". An assumption; all four combinations are run.
  - A neighbour that was not a regressor of a model (not tuned in the component) has no weight and is
    left out of the medians and means. The paper places "the estimated weights ... for each recording
[... 61 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 470,600p attempts/baratham-2022-01.yaml
```

```
because fewer neighbours are tuned in tMuA (about half, against 82% in high gamma). In R32_B7 alone
    high gamma is larger at all four. Open question for the paper's authors - are the regressors all other
    electrodes or only the tuned ones, and what is the single-trial response?
  deviations:
  - The regressors are the other electrodes tuned in the component ("all other active electrodes", Methods),
    and the response is the mean within 5 ms of the channel's high gamma peak. The Results say "all other
    electrodes". An assumption; all four combinations are run.
  - A neighbour that was not a regressor of a model (not tuned in the component) has no weight and is
    left out of the medians and means. The paper places "the estimated weights ... for each recording
    site (independent variables)" by position (Methods, linear model), and such a site has none. Counting
    it as weight 0 is run as a variant.
  - UoI Lasso is written out in csep.py, as pyuoi 1.1.1 does not install on this Python, with that package's
    default settings (24 selection and 24 estimation resamples, 48 penalties down to 0.001 of the largest).
    The paper gives no settings. An assumption.
  - tMuA is taken as crossings of 4 SD of the noise (median absolute value / 0.6745) in the 500 to 1100
    Hz band, counted in 2.5 ms bins and z-scored. The paper names a threshold and does not give it. An
    assumption; six threshold readings and the unthresholded component are also run.
  - '[T] is taken as reading b, entries shuffled along frequency within each amplitude and then along
    amplitude within each frequency. The paper says "along both the frequency and amplitude axes". Reading
    a leaves no electrode tuned in high gamma in R6_B16, although its high gamma tuning repeats between
[... 111 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 600,762p attempts/baratham-2022-01.yaml
```

```
- Best frequency is [Q-max], the Results' definition, and the peak time is found at each attenuation,
    as tone_power_spectrum.py does for each stimulus. An assumption; the other choices are run.
  - '[T] is taken as reading b, entries shuffled along frequency within each amplitude and then along
    amplitude within each frequency. The paper says "along both the frequency and amplitude axes". Reading
    a leaves no electrode tuned in high gamma in R6_B16, although its high gamma tuning repeats between
    halves of the trials. An assumption. The statistic averages over amplitudes, so the second step of
    reading b cannot change it.'
  - Four placements in three rats are used, not five in four, and each tone has 20 presentations, not
    25. The tone sequence of the two R6 recordings is taken from the other two files.
- claim: fig5c-curves-correspond
  outcome: partially_reproduced
  notebook: reproduce_baratham_2022.ipynb
  output: claim:fig5c-curves-correspond
  assumed: true
  notes: The intermediate points lie above unity by 0.18 in the simulations and 0.32 in the recordings,
    so (a) holds. Five of eight simulated points lie within one SD of the recordings, so (b) does not.
    Other readings give four to eight of eight; with the steepest rise the recordings lie below unity
    on the few electrodes that are left. The concave shape of the simulated curve comes from the 35 Hz
    run, whose magnitude sets the scale and whose file has another background. Without it the simulated
    points lie on unity on average (+0.0045) and five of seven are within the SD, so neither (a) nor (b)
[... 143 more lines not kept]
```

**Agent calls Bash**

```bash
sed -i 's/for i in range(int(p\[0\]),int(p\[-1\])+1)/for i in range(int(p[0]),min(int(p[-1]),141)+1)/' $TMPDIR/w/c.py; python3 $TMPDIR/w/c.py 82-84
```

```
--- 82 markdown c68b4451 None
### fig3c-lower-frequencies-spread

> At 200 um, weights depend on the CSEP component in both directions, with lower frequency components having larger weights, so lower frequencies spread farther.

--- 83 code d7e0fb62 ['claim:fig3c-lower-frequencies-spread']
def spread(key, sample, zero=False):
    A, _ = weights(key, zero)
    res = {}
    for ax in "xy":
        if sample == "a":
            v = axis_mean(A, ax, True)
            g = [v[np.isfinite(v[:, k]), k] for k in range(5)]
        else:
            g = [np.concatenate([(z := at(A, o)[:, k])[np.isfinite(z)] for o in NEAR[ax]]) for k in range(5)]
        h, p = stats.kruskal(*g)
        m = [float(np.median(x)) for x in g]
        rho = stats.spearmanr(range(5), m)[0]
        res[ax] = (h, p, m, rho, p < .05 and m[4] < m[0] and rho < 0)
    return res
[... 87 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/w/c.py 97-98 31-32 108 111-112; python3 $TMPDIR/w/c.py 80 | sed -n '/>>> OUT/,$p' | cut -c1-260 | tail -45
```

```
--- 97 code 62f66ae3 ['claim:fig4g-correlation-zscored']
table("fig4g-correlation-zscored", "z", 0.70, 0.115)
>>> OUT
z, a: 10-1100 Hz: median R 0.839, IQR 0.78 to 0.90, n 265, within 0.7 +/- 0.115: False; by recording [0.84, 0.77, 0.9, 0.85]; seeds [0.838, 0.834, 0.838, 0.835]
     tuning a: median 0.842, within False; by recording [0.84, None, 0.89, 0.82]
     -10 dB: median 0.755, within True; by recording [0.83, 0.6, 0.73, 0.75]
     stored baseline of the simulation: median 0.785, within True; by recording [0.88, 0.6, 0.79, 0.74]
     stored baseline of the recordings R18_B12 and R32_B7: median 0.826, within False; by recording [0.84, 0.77, 0.9, 0.82]
     stored baseline of both, as the code would use: median 0.759, within True; by recording [0.88, 0.6, 0.78, 0.7]
     stored baseline of the simulation, -10 dB: median 0.656, within True; by recording [0.88, 0.48, 0.58, 0.62]
     +/-2.5 ms: median 0.842, within False; by recording [0.86, 0.74, 0.88, 0.84]
z, b: all 54 bins: median R 0.872, IQR 0.82 to 0.91, n 265, within 0.7 +/- 0.115: False; by recording [0.87, 0.82, 0.91, 0.89]; seeds [0.87, 0.866, 0.87, 0.867]
     tuning a: median 0.872, within False; by recording [0.87, None, 0.91, 0.86]
     -10 dB: median 0.810, within True; by recording [0.87, 0.7, 0.77, 0.81]
     stored baseline of the simulation: median 0.826, within False; by recording [0.9, 0.7, 0.82, 0.8]

>>> OUT
     stored baseline of the recordings R18_B12 and R32_B7: median 0.861, within False; by recording [0.87, 0.82, 0.91, 0.86]
     stored baseline of both, as the code would use: median 0.812, within True; by recording [0.9, 0.7, 0.82, 0.77]
     stored baseline of the simulation, -10 dB: median 0.718, within True; by recording [0.9, 0.61, 0.64, 0.72]
[... 80 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/w/c.py 109-110; python3 $TMPDIR/w/c.py 89-90; python3 $TMPDIR/w/c.py 73 75
```

```
--- 109 markdown 7c782bd6 None
### fig5c-curves-correspond

> The concave relation of normalized response frequency to normalized response magnitude is closely similar in simulations and recordings.

--- 110 code 448bd563 ['claim:fig5c-curves-correspond']
c = curve()
norm = lambda v: (v - v.min()) / np.ptp(v)
def curves(c, M, H):
    sm, sf = norm(c[:, 1]), norm(c[:, 2])
    em, ef, es = np.nanmean(M, 0)[2:], np.nanmean(H, 0)[2:], np.nanstd(H, 0)[2:]
    ok = np.isfinite(em) & np.isfinite(ef)
    em, ef, es = em[ok], ef[ok], es[ok]
    o = np.argsort(em)
    ds = (sf - sm)[(sm > 0) & (sm < 1)].mean()
    de = (ef - em)[1:-1].mean()
    lo, hi = np.interp(sm, em[o], (ef - es)[o]), np.interp(sm, em[o], (ef + es)[o])
    inside = (sf >= lo) & (sf <= hi)
    return sm, sf, em, ef, es, ds, de, inside
# A mean offset that rounds to zero at two decimals is on unity, not on a side of it.
[... 147 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/w/c.py 19-23 | cut -c1-1500; grep -n "avg\b\|stored\|def load_all\|cache" entries/baratham-2022/csep.py | head -40; sed -n 215,374p docs/protocol.md | grep -n -i "severity\|proposed\|question" ; sed -n 398,482p docs/protocol.md
```

```
--- 19 code f0182cfa ['sanity']
# Shared quantities. Channels are pooled over recordings in the order of RECS.
cat = lambda k: np.concatenate([D[n][k] for n in RECS])
rec = np.repeat(np.arange(4), [len(D[n]["pk"]) for n in RECS])
lf = np.log2(F.astype(float))
FR = csep.fras(np.concatenate([cat("r20"), cat("mua20")], 2), cond)      # [F]; measures 0-4 [B], 5-10 thresholded activity
MUA = {"component": 4, "500-1100 Hz, 3 SD": 5, "500-1100 Hz, 4 SD": 6, "500-1100 Hz, 5 SD": 7,
       "500-5000 Hz, 3 SD": 8, "500-5000 Hz, 4 SD": 9, "500-5000 Hz, 5 SD": 10}
MAIN = 6                                                                 # adopted reading of [M], an assumption
qmax = np.stack([np.bincount(cond // 8, h, 30) for h in cat("hg50")]).argmax(1)   # [Q-max], index of the tone
AVG, BM, BS, SE, HG50 = cat("avg"), cat("bl_mean"), cat("bl_sd"), cat("se"), cat("hg50")
P0 = csep.PRE
hgpk = lambda a: int(a[P0:P0 + 21][:, CIDX[2]].mean(1).argmax())         # peak time of a tone average

def spectrum(i, f, amp, pk=None):
    """[P]: mean z-score within 5 ms of the high gamma peak for channel i, tone f, amplitude index amp."""
    a = AVG[i, f * 8 + amp]
    p = hgpk(a) if pk is None else pk
    return a[P0 + p - 2:P0 + p + 3].mean(0)

[... 212 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; grep -n -i "critical\|findings_review\|agrees" tools/*.py | head -60; grep -n -B3 -A45 '"findings"' schemas/attempt*.json | head -230; ls schemas
```

```
Fri Dec 25 22:44:27 UTC 2026
tools/build_site.py:47:verification decides, and it counts only if it agrees with every outcome.
tools/build_site.py:172:    "code_mismatch": "Published code disagrees",
tools/build_site.py:188:    results (docs/protocol.md, the attempt record): rated `critical`, and checked against the notebook's outputs by
tools/build_site.py:190:    in round 2; or, for an earlier attempt, the one a later review gave it (`findings_review` in the record), checked
tools/build_site.py:195:        agreed, note = (said[-1]["agrees"], said[-1].get("reason")) if said else (False, None)
tools/build_site.py:196:        return {"severity": own, "changes_results": own == "critical" and agreed, "checked": squash(note) if agreed else None}
tools/build_site.py:197:    review = next((x for x in (record.get("findings_review") or {}).get("findings") or [] if x["finding"] == n), {})
tools/build_site.py:199:    return {"severity": review.get("severity"), "changes_results": review.get("severity") == "critical" and agreed,
tools/build_site.py:225:    agreed = {r["claim"] for r in latest.get("results", []) if r.get("agrees")}
tools/build_site.py:388:        disagreed = {r["claim"] for v in verifications for r in v["results"] if not r.get("agrees")}
tools/build_site.py:453:                "agreed": sum(1 for r in v["results"] if r.get("agrees")),
tools/build_site.py:457:                                  for r in v["results"] if not r.get("agrees")],
tools/build_site.py:1200:            # major, or critical and not confirmed. Those seen only in an earlier version are in neither.
tools/build_site.py:1205:                         and f.get("severity") in ("critical", "major")) if atts else None,
tools/build_site.py:2966:        "labels that are wrong, code that disagrees with the paper.",
tools/build_site.py:3087:    """The papers attempted for which a current attempt found that the published code disagrees with the paper."""
tools/build_site.py:3839:    "critical": "The data a
[... 241 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 175,300p entries/baratham-2022/csep.py; sed -n 525,600p entries/baratham-2022/csep.py; sed -n 1,50p entries/baratham-2022/csep.py
```

```
def windows(onsets, a, b, n):
    i = np.rint(np.asarray(onsets) * FR).astype(int)[:, None] + np.arange(a, b)
    assert i.min() >= 0 and i.max() < n
    return i


def spike_counts(X, n, band, m400):
    """Upward crossings of |x| over multiples of the noise SD (median |x| / 0.6745) in the
    band-passed signal, counted in 2.5 ms bins, for each threshold in MUA_THR. The gain is that of
    an order 8 Butterworth band-pass (preprocess.py), applied without phase shift."""
    f = np.arange(len(X), dtype="f4") * (FS / n)
    lo, hi = band
    with np.errstate(divide="ignore", over="ignore"):
        g = 1 / np.sqrt(1 + ((f * f - lo * hi) / (np.maximum(f, 1e-6) * (hi - lo))) ** 16)
    x = np.abs(sfft.irfft(X * g.astype("f4"), n))
    sd = np.median(x) / 0.6745
    out = []
    for t in MUA_THR:
        up = x > t * sd
        e = np.where(up[1:] & ~up[:-1])[0] + 1
[... 229 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import yaml
c=yaml.safe_load(open('claims/baratham-2022.yaml'))
for x in c['claims']:
    if x['id'] in ('fig3ab-tmua-weights-smaller','fig3c-lower-frequencies-spread','fig4g-correlation-mean-normalized','fig2d-neighbours-differ','fig2i-median-bandwidth','fig4f-peak-near-100hz'): print(yaml.dump(x,width=150))
E
sed -n 1135,1153p attempts/baratham-2022-01.yaml
grep -ln "^  findings:" attempts/*.yaml | head -5; git diff --stat
```

```
criterion: A claim that such pairs exist, shown by the paper with two pairs and no measure. Pairs of adjacent electrodes both tuned in high gamma [T], with
  their FRAs [F] and best frequencies [Q]. The size of a difference that counts is open; a difference in best frequency larger than 1.5 octaves, the paper's
  median bandwidth, is used as an assumption. Reproduced when at least two pairs exceed it, with their FRAs shown. Whether the pair crosses a field border
  is reported where the map allows it.
id: fig2d-neighbours-differ
quote: neighboring electrodes (1 vs 2, 3 vs 4) can have different response properties, with 3 versus 4 being a particularly stark contrast
source: Figure 2d; Results, Robust frequency tuning, paragraph 2; Discussion, paragraph 2
statement: Neighbouring electrodes located in different auditory fields can have very different frequency tuning.

criterion: Full width at half maximum of the FRA boundary ([Q], under each reading of [A]) for electrodes tuned in each component [T]. The one value can
  be read as (a) the median of each component, all within tolerance, (b) the median over all electrodes and components pooled, or (c) the median of the
  five medians. Reproduced when one reading is within tolerance.
expected:
  quantity: median bandwidth
  tolerance: 0.15
  unit: octaves
  value: 1.5
id: fig2i-median-bandwidth
quote: "the median (auditory) BWs (extracted from FRA as full-width at half-maximum) were \u223C1.5 octaves"
source: Figure 2i; Results, Robust frequency tuning, paragraph 3
[... 92 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "SPEC2\|RATIO2\|spectrum2" $TMPDIR/w/all.txt; python3 $TMPDIR/w/c.py 76-79 | cut -c1-900 | head -120; grep -n "B1\b\|B2\b\|baseline" transcripts/baratham-2022/verifier-1-report.md | cut -c1-900; grep -n "fig3c-dv" transcripts/baratham-2022/verifier-1-report.md
```

```
250:def spectrum2(i, f, amp):
254:SPEC2 = np.stack([spectrum2(i, qmax[i], 7) for i in range(len(rec))])
1068:RATIO2 = 1 + SPEC2 * BS2 / BM2                                  # with the baseline rows stored in R18_B12 and R32_B7
1092:print("Recordings, 0 dB, stored baseline in R18_B12 and R32_B7:", fmt(width(RATIO2[t].mean(0))))
1114:    E = (RATIO2 if which == "ratio" else SPEC2)[t] if rec_stored else (RATIO if which == "ratio" else SPEC)[amp][t]
--- 76 markdown 32d538c4 None
### fig3-weights-localized

> About 70% of the model weight magnitude lies at electrodes within 200 um of the target, four of the 143 relative positions with nonzero weights, so evoked signals are localized to about one cortical column.

--- 77 code e12907c0 ['claim:fig3-weights-localized']
OFF = [(dx, dy) for dx in range(-15, 16) for dy in range(-7, 8) if (dx, dy) != (0, 0)]
NEAR = {"x": [(1, 0), (-1, 0)], "y": [(0, 1), (0, -1)]}

def weights(key, zero=False):
    """Weights of every model by relative position (200 um steps), divided by the target's largest weight over
    the components it is tuned in. Array: targets x components x 31 x 15. nan where there is no electrode and
    where the electrode was not a regressor of the model (not tuned in the component, under regressors a);
    zero=True counts the second kind as weight 0, a variant."""
    fits = [fit(*q) for q in key5(*key)]
[... 104 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/test.py <<'E'
import os,sys,time,resource
for v in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS"): os.environ[v]="1"
sys.path.insert(0,'entries/baratham-2022')
import csep, numpy as np
t0=time.time()
m=csep.load_meta("R32_B7"); q=csep.load_meta("R18_B12")
F=np.unique(q["frq"]); cond=np.searchsorted(F,q["frq"])*8+q["amp"]-1
n=None
for ch in (20,60):
    x=csep.read_channel(m,ch)
    N=csep.fast_length(len(x)); M=int(round(N*csep.FR/csep.FS)); df=csep.FS/N
    X=csep.sfft.rfft(np.concatenate([x-x.mean(),np.zeros(N-len(x),"f4")]).astype("f4"))
    W=csep.windows(m["onsets"],-csep.PRE,csep.POST+1,M)
    a=np.mean([(lambda y:(y-y.mean(0).mean())/y.std())(csep.band_amplitude(X,df,M,k)[W]) for k in csep.CIDX[2]],0)
    for b in range(8):
        y=a[600*b:600*b+600].mean(0); print(ch,b,y.argmax()*2.5-5,np.round(y,2)[2:18])
    print(time.time()-t0)
E
executed/baratham-2022/.venv/bin/python $TMPDIR/w/test.py
```

```
20 0 25.0 [-0.24 -0.22 -0.2  -0.16 -0.12 -0.07 -0.02  0.03  0.07  0.09  0.09  0.08
  0.06  0.04  0.   -0.03]
20 1 25.0 [-0.36 -0.34 -0.31 -0.27 -0.23 -0.18 -0.13 -0.08 -0.04 -0.01  0.01  0.01
 -0.01 -0.03 -0.07 -0.1 ]
20 2 25.0 [-0.21 -0.2  -0.17 -0.14 -0.1  -0.06 -0.02  0.03  0.06  0.08  0.09  0.09
  0.07  0.04  0.01 -0.02]
20 3 25.0 [-0.12 -0.1  -0.08 -0.05 -0.02  0.03  0.08  0.12  0.16  0.19  0.2   0.2
  0.19  0.16  0.13  0.09]
20 4 25.0 [-0.17 -0.15 -0.11 -0.07 -0.01  0.04  0.1   0.15  0.2   0.22  0.23  0.23
  0.2   0.17  0.12  0.08]
20 5 27.5 [-0.2  -0.17 -0.13 -0.08 -0.02  0.04  0.1   0.16  0.21  0.25  0.26  0.26
  0.25  0.21  0.17  0.12]
20 6 27.5 [-0.19 -0.15 -0.1  -0.05  0.02  0.09  0.17  0.23  0.29  0.34  0.37  0.38
  0.36  0.33  0.28  0.23]
20 7 27.5 [-0.16 -0.13 -0.09 -0.04  0.03  0.1   0.18  0.26  0.33  0.39  0.44  0.45
  0.45  0.42  0.37  0.31]
126.30592584609985
60 0 32.5 [-0.28 -0.27 -0.25 -0.23 -0.2  -0.18 -0.15 -0.12 -0.09 -0.06 -0.03 -0.01
  0.01  0.01 -0.   -0.03]
60 1 32.5 [-0.27 -0.27 -0.26 -0.24 -0.23 -0.21 -0.19 -0.16 -0.14 -0.11 -0.08 -0.06
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/edit.py <<'E'
import json
P='entries/baratham-2022/reproduce_baratham_2022.ipynb'
raw=open(P).read(); n=json.loads(raw); C=n['cells']
def S(i): return ''.join(C[i]['source'])
def put(i,s): C[i]['source']=s.splitlines(keepends=True)
def rep(i,a,b):
    s=S(i); assert s.count(a)==1,(i,s.count(a),a); put(i,s.replace(a,b))
def app(i,b): put(i,S(i).rstrip('\n')+'\n'+b.strip('\n'))
app(4,'''
# Which clock is off: the time of the high gamma peak after the mark, averaged over channels, in eight successive blocks of 600 tones
for q in RECS:
    y = D[q]["hgt"].mean(0)[:, csep.PRE:csep.PRE + 21]
    print(f"{q}: high gamma peak after the mark in eight blocks of 600 tones (ms, steps of 2.5):", (y.argmax(1) * 2.5).tolist())
print("R32_B7: change of the sound's time against the mark over the same blocks (ms):", rnd([w.iloc[6 * j:6 * j + 6, 5].mean() - w.iloc[:6, 5].mean() for j in range(8)], 1).tolist())
''')
rep(19,'''SPEC2 = np.stack([spectrum2(i, qmax[i], 7) for i in range(len(rec))])''','''SPEC2 = {amp: np.stack([spectrum2(i, qmax[i], amp) for i in range(len(rec))]) for amp in (7, 6)}''')
app(67,'''
pool4 = lambda keep: float(np.nanmedian(np.concatenate([BW["first-a"][t[:, j] & np.isin(rec, keep), k] for j, k in enumerate(ks)])))
one = [pool4([i]) for i in range(4)]
print("Recordings whose own pooled median is within tolerance:", [n for n, x in zip(RECS, one) if abs(x - 1.5) <= .15])
print("Pooled median with one recording left out:", {n: round(pool4([j for j in range(4) if j != i]), 2) for i, n in enumerate(RECS)})
''')
s=S(74); put(74,s.replace('FIT = {}\n','FIT = {}\nclock("Figures 1 and 2")\n',1)); assert 'Figures 1 and 2' in S(74)
app(83,'''
print("How many of the seven readings of tMuA meet the criterion in both directions:")
for reg, which in READ:
    for sample in "ab":
        ok = [name for name, mk in MUA.items() if all(v[4] for v in spread((reg, which, mk), sample).values())]
        print(f"   regressors {reg}, response {which}, sample {sample}: {len(ok)} of 7", ok)
''')
app(86,'''
# Does the mix of recordings decide the comparison? The recordings do not contribute alike to the two components.
def wmedian(x, w):
    i = np.argsort(x)
    c = np.cumsum(w[i])
    return float(x[i][np.searchsorted(c, c[-1] / 2)])
def by_mix(key):
    """At each position: targets by recording; medians over the targets that have both weights; and medians with
    the high gamma targets weighted so that each recording has the share it has among the tMuA targets."""
    A, r = weights(key)
    N, both, mix = [], [], []
    for o in four:
        h, m = at(A, o)[:, 2], at(A, o)[:, 4]
        fh, fm = np.isfinite(h), np.isfinite(m)
        nh, nm = np.bincount(r[fh], minlength=4), np.bincount(r[fm], minlength=4)
        N.append((nh.tolist(), nm.tolist()))
        q = fh & fm
        both.append((int(q.sum()), round(float(np.median(h[q])), 3), round(float(np.median(m[q])), 3)))
        mix.append((round(wmedian(h[fh], (nm / np.maximum(nh, 1))[r[fh]]), 3), round(float(np.median(m[fm])), 3)))
    return N, both, mix
N, both, mix = by_mix(main)
for o, x in zip(("+x", "-x", "+y", "-y"), N):
    print(f"Targets with a weight at {o} by recording {RECS}: high gamma {x[0]}, tMuA {x[1]}")
for lab, key in [(f"tMuA {k}", main if mk == MAIN else ("a", "a", mk)) for k, mk in MUA.items()] + [(f"adopted tMuA, seed +{s * 1000}", ("a", "a", MAIN, s, "fig3ab-tmua-weights-smaller")) for s in range(1, 5)]:
    _, both, mix = by_mix(key)
    print(f"{lab}: same targets (n, high gamma, tMuA) at +x, -x, +y, -y {both}, larger for high gamma at {sum(b > c for _, b, c in both)} of 4; "
          f"high gamma weighted to the recordings of tMuA {mix}, larger at {sum(b > c for b, c in mix)} of 4")
clock("Figure 3")
''')
rep(90,'''RATIO2 = 1 + SPEC2 * BS2 / BM2                                  #''','''RATIO2 = {amp: 1 + SPEC2[amp] * BS2 / BM2 for amp in (7, 6)}   #''')
rep(90,'fmt(width(RATIO2[t].mean(0)))','fmt(width(RATIO2[7][t].mean(0)))')
rep(94,'(RATIO2 if which == "ratio" else SPEC2)[t] if rec_stored else (RATIO if which == "ratio" else SPEC)[amp][t]',
 '((RATIO2 if which == "ratio" else SPEC2) if rec_stored else (RATIO if which == "ratio" else SPEC))[amp][t]')
rep(94,'("stored baseline of both, as the code would use", dict(stored=True, rec_stored=True)), ("stored baseline of the simulation, -10 dB", dict(stored=True, amp=6)),',
 '("stored baseline of both", dict(stored=True, rec_stored=True)), ("stored baseline of the simulation, -10 dB", dict(stored=True, amp=6)),\n                      ("stored baseline of both, -10 dB, the baseline and the level that the code uses", dict(stored=True, rec_stored=True, amp=6)),')
json.dump(n,open(P,'w'),indent=1,ensure_ascii=False); open(P,'a').write('\n')
H='entries/baratham-2022/csep.py'; h=open(H).read()
a='               rpk=C[:, pk - 2:pk + 3].mean(1), hg50=hg.max(1), pk=pk - PRE, sd_raw=sd_raw)\n'
assert h.count(a)==1
h=h.replace(a,a[:-2]+',\n               hgt=np.stack([b.mean(0) for b in np.array_split(C[:, :, 2], 8)]))\n')
a='''    exceeds 5 in a 50 ms window of silence, 150 to 200 ms after onset. notch_too: also avg_n,
    bln_mean and bln_sd, computed after the 60 Hz notch of the code."""'''
assert h.count(a)==1
h=h.replace(a,'''    exceeds 5 in a 50 ms window of silence, 150 to 200 ms after onset; and hgt, the time course of high
    gamma from -5 to 55 ms averaged over each of eight successive blocks of 600 trials. notch_too: also
    avg_n, bln_mean and bln_sd, computed after the 60 Hz notch of the code."""''')
open(H,'w').write(h)
E
cp entries/baratham-2022/reproduce_baratham_2022.ipynb $TMPDIR/w/orig.ipynb
python3 $TMPDIR/w/edit.py && git diff --stat entries; git diff entries/baratham-2022/csep.py
python3 - <<'E'
import json,ast
for i,c in enumerate(json.load(open('entries/baratham-2022/reproduce_baratham_2022.ipynb'))['cells']):
    if c['cell_type']=='code': ast.parse(''.join(c['source']))
E
```

```
entries/baratham-2022/csep.py                      |  8 +--
 .../baratham-2022/reproduce_baratham_2022.ipynb    | 61 ++++++++++++++++++----
 2 files changed, 57 insertions(+), 12 deletions(-)
diff --git a/entries/baratham-2022/csep.py b/entries/baratham-2022/csep.py
index 75707a6f..d258b8dd 100644
--- a/entries/baratham-2022/csep.py
+++ b/entries/baratham-2022/csep.py
@@ -206,8 +206,9 @@ def analyse_channel(x, onsets, cond, do_mua=True, do_notch=False, notch_too=Fals
     peak time [P], taken from its high gamma averaged over all trials; hg50, the maximum of high
     gamma during the stimulus, and hg50_b2, the same against the second baseline; the same r20 and
     rpk for thresholded activity [M](b); and silent5, the share of trials in which high gamma
-    exceeds 5 in a 50 ms window of silence, 150 to 200 ms after onset. notch_too: also avg_n,
-    bln_mean and bln_sd, computed after the 60 Hz notch of the code."""
+    exceeds 5 in a 50 ms window of silence, 150 to 200 ms after onset; and hgt, the time course of high
+    gamma from -5 to 55 ms averaged over each of eight successive blocks of 600 trials. notch_too: also
+    avg_n, bln_mean and bln_sd, computed after the 60 Hz notch of the code."""
     n = fast_length(len(x))
     m = int(round(n * FR / FS))
     df = FS / n
@@ -240,7 +241,8 @@ def analyse_channel(x, onsets, cond, do_mua=True, do_notch=False, notch_too=Fals
[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/smoke.py <<'E'
import json,os,re,numpy as np
C=json.load(open('entries/baratham-2022/reproduce_baratham_2022.ipynb'))['cells']
s=lambda i:''.join(C[i]['source'])
rng=np.random.default_rng(0)
RECS=["R6_B10","R6_B16","R18_B12","R32_B7"]; rnd=lambda x,n=0:np.round(np.asarray(x,float),n)
import pandas as pd
from types import SimpleNamespace
g=dict(np=np,rnd=rnd,RECS=RECS,csep=SimpleNamespace(PRE=2),clock=print,pd=pd)
g['w']=pd.DataFrame(rng.normal(size=(48,6))); g['D']={q:{'hgt':rng.normal(size=(9,8,25))} for q in RECS}
exec(s(4)[s(4).index('# Which clock'):],g)
rec=np.repeat(np.arange(4),[64,64,64,128]); g['rec']=rec
g['BW']={'first-a':np.abs(rng.normal(size=(320,11)))}; g['t']=rng.random((320,5))<.8; g['ks']=[0,1,2,3,6]
exec(s(67)[s(67).index('pool4 ='):],g)
A=rng.normal(size=(320,5,31,15)); A[rng.random(A.shape)<.5]=np.nan; A[128:192,4]=np.nan
g.update(weights=lambda key,zero=False:(A,rec),at=lambda A,o:A[...,o[0]+15,o[1]+7],four=[(1,0),(-1,0),(0,1),(0,-1)],MAIN=6,
 MUA={"component":4,"x":6},main=("a","a",6,0,"c"),READ=[("a","a")],spread=lambda k,s,zero=False:{a:(0,0,0,0,True) for a in "xy"})
exec(s(83)[s(83).index('print("How many of'):],g)
exec(s(86)[s(86).index('# Does the mix'):],g)
E
executed/baratham-2022/.venv/bin/python $TMPDIR/w/smoke.py && cp entries/baratham-2022/requirements.lock.txt $TMPDIR/w/ && (time python tools/entry.py all entries/baratham-2022) 2>&1 | tail -30; date -u
```

```
R6_B10: high gamma peak after the mark in eight blocks of 600 tones (ms, steps of 2.5): [47.5, 22.5, 10.0, 45.0, 50.0, 47.5, 20.0, 25.0]
R6_B16: high gamma peak after the mark in eight blocks of 600 tones (ms, steps of 2.5): [25.0, 20.0, 22.5, 32.5, 2.5, 10.0, 7.5, 30.0]
R18_B12: high gamma peak after the mark in eight blocks of 600 tones (ms, steps of 2.5): [20.0, 50.0, 27.5, 42.5, 5.0, 12.5, 10.0, 10.0]
R32_B7: high gamma peak after the mark in eight blocks of 600 tones (ms, steps of 2.5): [7.5, 7.5, 20.0, 50.0, 25.0, 10.0, 20.0, 47.5]
R32_B7: change of the sound's time against the mark over the same blocks (ms): [0.0, 0.5, 0.5, 0.2, -0.5, 0.0, -0.4, -0.6]
Recordings whose own pooled median is within tolerance: []
Pooled median with one recording left out: {'R6_B10': 0.66, 'R6_B16': 0.67, 'R18_B12': 0.67, 'R32_B7': 0.7}
How many of the seven readings of tMuA meet the criterion in both directions:
   regressors a, response a, sample a: 2 of 7 ['component', 'x']
   regressors a, response a, sample b: 2 of 7 ['component', 'x']
Targets with a weight at +x by recording ['R6_B10', 'R6_B16', 'R18_B12', 'R32_B7']: high gamma [23, 34, 32, 56], tMuA [33, 30, 0, 59]
Targets with a weight at -x by recording ['R6_B10', 'R6_B16', 'R18_B12', 'R32_B7']: high gamma [35, 29, 36, 63], tMuA [28, 38, 0, 58]
Targets with a weight at +y by recording ['R6_B10', 'R6_B16', 'R18_B12', 'R32_B7']: high gamma [31, 33, 34, 75], tMuA [37, 32, 0, 58]
Targets with a weight at -y by recording ['R6_B10', 'R6_B16', 'R18_B12', 'R32_B7']: high gamma [36, 32, 36, 67], tMuA [32, 27, 0, 65]
tMuA component: same targets (n, high gamma, tMuA) at +x, -x, +y, -y [(49, 0.219, 0.105), (64, -0.138, 0.191), (66, 0.038, 0.053), (66, -0.237, 0.186)], larger for high gamma at 1 of 4; high gamma weighted to the recordings of tMuA [(-0.007, 0.075), (0.005, 0.153), (0.09, 0.081), (-0.228, 0.055)], larger at 1 of 4
tMuA x: same targets (n, high gamma, tMuA) at +x, -x, +y, -y [(49, 0.219, 0.105), (64, -0.138, 0.191), (66
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
cp $TMPDIR/w/cells.json $TMPDIR/w/old.json; cat > $TMPDIR/w/dump.py <<'E'
import json,os
n=json.load(open('executed/baratham-2022/reproduce_baratham_2022.ipynb')); cs=[]
for i,c in enumerate(n['cells']):
    s=f'--- {i} {c["cell_type"]} {c.get("id")} {c["metadata"].get("tags")}\n'+''.join(c['source'])+'\n'
    for x in c.get('outputs',[]):
        s+='>>> OUT\n'+(''.join(x.get('text',[])) or ''.join(x.get('data',{}).get('text/plain',[])))+'\n'
    cs.append(s)
json.dump(cs,open(os.environ['TMPDIR']+'/w/cells.json','w'))
E
python3 $TMPDIR/w/dump.py
python3 - <<'E'
import json,os,difflib
W=os.environ['TMPDIR']+'/w/'
a,b=json.load(open(W+'old.json')),json.load(open(W+'cells.json'))
f=lambda s:[l for l in s[s.index('>>> OUT'):].split('\n') if l and l!='>>> OUT'] if '>>> OUT' in s else []
for i,(x,y) in enumerate(zip(a,b)):
    d=[l for l in difflib.unified_diff(f(x),f(y),lineterm='',n=0) if not l.startswith(('---','+++','@@'))]
    if d: print('#',i,*d,sep='\n')
E
```

```
#
1
-[loading and spectral reduction: 12.4 min since the start]
+[loading and spectral reduction: 13.6 min since the start]
#
4
+R6_B10: high gamma peak after the mark in eight blocks of 600 tones (ms, steps of 2.5): [17.5, 17.5, 17.5, 17.5, 17.5, 17.5, 17.5, 17.5]
+R6_B16: high gamma peak after the mark in eight blocks of 600 tones (ms, steps of 2.5): [20.0, 20.0, 22.5, 22.5, 50.0, 22.5, 17.5, 20.0]
+R18_B12: high gamma peak after the mark in eight blocks of 600 tones (ms, steps of 2.5): [17.5, 17.5, 17.5, 17.5, 17.5, 17.5, 17.5, 17.5]
+R32_B7: high gamma peak after the mark in eight blocks of 600 tones (ms, steps of 2.5): [27.5, 27.5, 27.5, 25.0, 25.0, 25.0, 27.5, 27.5]
+R32_B7: change of the sound's time against the mark over the same blocks (ms): [0.0, -2.2, -4.2, -6.4, -8.4, -10.6, -12.6, -14.8]
#
30
-[preprocessing variants: 19.0 min since the start]
+[preprocessing variants: 19.9 min since the start]
#
67
+Recordings whose own pooled median is within tolerance: ['R18_B12']
+Pooled median with one recording left out: {'R6_B10': 2.02, 'R6_B16': 1.27, 'R18_B12': 1.38, 'R32_B7': 1.15}
#
[... 53 more lines not kept]
```

**Agent calls Bash**

```bash
ls paper; grep -n -i -o ".\{500\}less tMuA variance.\{300\}" paper/* | head -3; grep -n -i -o ".\{250\}median weight.\{250\}\|.\{300\}tMuA.\{200\}weights.\{100\}" paper/* | head -8; sed -n 1,60p questions/bellet-2021.yaml | head -20; grep -n -B8 -A8 "findings:" attempts/allen-2026-01.yaml | tail -40; cat .gitignore; git status --short | head -30
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 45,64p transcripts/baratham-2022/verifier-1-report.md; grep -n -B1 -A3 "output: finding-simulation-scale" attempts/baratham-2022-01.yaml; python3 - <<'E'
import yaml
r=yaml.safe_load(open('attempts/baratham-2022-01.yaml'))
for i,f in enumerate(r['findings'],1): print(i,f['kind'],f.get('severity'),f['statement'][:90])
E
python3 - <<'E'
import json
c=json.load(open('entries/baratham-2022/reproduce_baratham_2022.ipynb'))['cells']
s=''.join(c[0]['source']); print(s[s.index('What it holds'):])
E
```

```
| fig7h-slice-regression | blocked (data_missing) | Segment counts and membrane potentials are absent. |
| secondary-peak-375hz | reproduced | 104 of 267 electrodes have a peak at 378 Hz, 46 of them above 2 SE and 44 of those in R32_B7. No simulated run has one there. See B6. |

## B. Problems

1. **[affects a conclusion] Simulation baseline (cells 68, 71, 73).** The main result uses 100–1000 ms after onset, as [Z] says.
   - The authors' code (`analysis.py`, `get_baseline_periods`) uses the trials table's "b" rows. In these files those are the 0.3 s before each stimulus.
   - With that baseline, mean normalization passes under both frequency ranges, z-scoring passes under 10–1100 Hz, and the paper's ordering of the two returns.
   - The notebook shows this only as a variant. Any "not reproduced" for the two fig4g claims must say that it depends on this choice.
   - The claims file does not mention the code's rule in [Z], which I report as an omission.

2. **[affects a conclusion] Excluded neighbours count as zero weight (`fit_component`, `W[t] = 0`).** Under regressors "a", electrodes that were not offered to the model get weight 0 instead of missing.
   - I confirmed this on synthetic data. In a simple grid test, a true neighbour weight of 0.4 gives a median of 0 when 36% of electrodes are tuned, which is the tMuA share in R32_B7.
   - This lowers tMuA medians in fig3ab and fig3c-lower-frequencies. It also affects the shares in fig3-weights-localized and any x–y comparison.
   - Regressors "b" are free of it. There the tMuA median at +x is 0.158, not 0.0.

3. **[affects a conclusion] The grid's orientation is partly recoverable.** The Results describe Figure 2a/b as spanning "1.8 mm anteroposterior (AP) and 0.4 mm dorsoventral (DV)". Eight contacts at 200 um span only 1.4 mm, so AP must be the 16-contact axis, which is x in R32_B7 (3000 x 1400 um).
   - This assumes the archived recording was placed as in that figure. The direction (anterior or posterior) stays un
[... 47 more lines not kept]
```

**Agent calls Bash**

```bash
cat paper/10.1523*.txt | tr '\n' ' ' | grep -o ".\{1400\}less tMuA variance.\{500\}" | head -2; cat paper/10.1523*.txt | tr '\n' ' ' | grep -o -i ".\{400\}median.\{0,60\}weight.\{400\}" | head -4; grep -n -i "outlast\|which.*code selects\|amp == " entries/baratham-2022/reproduce_baratham_2022.ipynb | cut -c1-250 | head; sed -n 215,260p docs/protocol.md | head -5; sed -n 330,374p docs/protocol.md
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/text.py <<'E'
import json,re
P='entries/baratham-2022/reproduce_baratham_2022.ipynb'
n=json.load(open(P)); C=n['cells']
def rep(i,a,b):
    s=''.join(C[i]['source']); assert s.count(a)==1,(i,s.count(a),a); C[i]['source']=s.replace(a,b).splitlines(keepends=True)
def put(i,s):
    assert ''.join(C[i]['source']).startswith('**Result'); C[i]['source']=[s]
rep(0,"This is a variant, and it decides both claims of Figure 4g.","This is a variant, and at 0 dB it decides both claims of Figure 4g. At -10 dB, the level the code selects, only the z-scored claim is met with it.")
rep(5,"Its clock runs apart from the recording's by about 17 ms over the session.","Its clock runs apart from the recording's by about 17 ms over the session. The drift is in the sound: from the first to the last eighth of the session the sound moves by 14.8 ms against the marks, while the high gamma response stays 25 to 27.5 ms after the mark.")
rep(32,"so that the z-score dips there (next cell)","so that the z-score dips there (the cell above)")
rep(45,"narrows from 0 dB down and is centred on 6.6 to 10 kHz where it is softest, as the criterion asks, under every reading of tMuA.","meets the criterion under every reading of tMuA: it narrows from 0 dB down and ends away from both ends of the tone range. Under the adopted reading the tones left at the softest level run from 6.6 to 10.2 kHz; over the other readings they run from 4.3 to 15.6 kHz.")
rep(56,"(5 in R18_B12 and 6 in R32_B7), so at least these are not noise. The support is still modest.","(5 in R18_B12 and 6 in R32_B7). The five in R18_B12 are the firmer support, and enough for the criterion: 47 of its 55 tuned electrodes keep the same best tone in both halves, against 15 of 107 in R32_B7, 10 of 44 in R6_B16 and 56 of 63 in R6_B10. In R32_B7, which has 11 of the 19 pairs, the best tone of most electrodes is not stable. The support is therefore modest.")
rep(68,"The components are not each near 1.5:","The pooled value mixes recordings that differ: their own medians are 0.97 (R6_B10), 2.24 (R6_B16), 1.54 (R18_B12) and 1.99 (R32_B7), so only one of the four is within tolerance, and leaving one recording out gives 1.15 to 2.02. The components are not each near 1.5 either:")
rep(68,"scaling the boundary over all eight amplitudes gives 0.94 octaves or less","scaling the boundary over all eight amplitudes gives 1.01 octaves or less")
rep(84,"With all other electrodes as regressors and one value per target, the rank correlation along x is -0.10 or -0.20, which meets the criterion in both directions, so the outcome rests on the choice of regressors. Under tuning reading a neither direction is significant.",
"The outcome rests on three choices together: the regressors, the response and the threshold of tMuA. With one value per target, the criterion is met in both directions under none of the seven readings of tMuA with the adopted regressors and response, under four with the adopted regressors and the 10 to 20 ms maximum as the response, under four with all other electrodes as regressors and the adopted response, and under all seven with both changed. With the adopted tMuA it is met with all other electrodes as regressors under either response (rank correlation along x -0.10 and -0.20). Where it is met, the rank correlation along x is only -0.10 to -0.20. With each neighbour as a sample it is never met in both directions. Under tuning reading a neither direction is significant.")
rep(87,"In R32_B7 alone, high gamma is larger at all four.",
"The recordings differ. In R32_B7 alone high gamma is larger at all four positions, in the two R6 recordings both components are near 0 along x (at most 0.058), and R18_B12 has no tMuA weight along x. They also contribute unequally: along x R32_B7 has 28 of the 47 tMuA targets and 97 of the 225 high gamma targets. The shares of the recordings do not explain the reversal along x, as giving high gamma the shares of tMuA lowers it further (0.148 and 0.140). The choice of targets does: over the 45 targets that have both weights, high gamma is larger along x too (0.500 and 0.371 against 0.291 and 0.276), and at all four positions, under every reading of tMuA and every seed. The paper's maps take the median over the electrodes tuned in each component (333 and 113), as the outcome here does, so this comparison does not change it.")
put(95,"**Result: not reproduced, and this depends on the baseline and on the level.** With the baseline of the Methods, which the criterion fixes, the median correlation is 0.775 from 10 to 1100 Hz and 0.823 over all bins, below 0.87. With the simulated baseline stored in the files, the 0.3 s before each stimulus, which the paper's code uses, the medians at 0 dB are 0.901 and 0.919, within tolerance, and with the stored rows of R18_B12 and R32_B7 as well 0.902 and 0.921. The code also selects -10 dB. There the stored baseline of the simulation gives 0.830 and 0.865, and the stored baselines of both 0.822 and 0.858, all outside the tolerance. The match with the paper therefore holds for the code's baseline at 0 dB only. The stored rows of the recordings alone hardly matter (0.790 and 0.838). These outputs do not settle where the difference from the paper comes from.")
rep(98,"With the stored rows of the recordings too, as the code would have it, both are within tolerance (0.759 and 0.812) and below those of mean normalization (0.902 and 0.921), which is what the paper reports.","With the stored rows of the recordings too, both are within tolerance (0.759 and 0.812) and below those of mean normalization (0.902 and 0.921), which is the order the paper reports. At -10 dB, the level the code selects, the same baselines give 0.613 and 0.688, also within tolerance and below mean normalization (0.822 and 0.858).")
rep(98,"The outcome also rests on the level: at -10 dB the medians are","The outcome also rests on the level: at -10 dB with the baseline of the Methods the medians are")
rep(108,"226 at -50 dB, 246 at -30 dB and 258 from -20 dB, fall off as the paper's do (206, 289 and 299).","226 at -50 dB, 246 at -30 dB and 258 from -20 dB, fall off less than the paper's (206, 289 and 299): 88% are left at -50 dB, against 69%.")
rep(141,"The two claims of Figure 4g are not reproduced with the baseline of the Methods and would be with the baseline that the paper's code uses.","The two claims of Figure 4g are not reproduced with the baseline of the Methods. With the baseline that the paper's code uses both would be at 0 dB, the level taken here, and only the z-scored one at -10 dB, the level the code selects.")
rep(141,"drifts by about 17 ms against the recording.","drifts by about 17 ms against the recording, and nothing in the file says so. The marks and the trials table keep the recording's time.")
json.dump(n,open(P,'w'),indent=1,ensure_ascii=False); open(P,'a').write('\n')

R='entries/baratham-2022/README.md'; s=open(R).read()
def r(a,b):
    global s; assert s.count(a)==1,a; s=s.replace(a,b)
r('mean-normalized | Not reproduced, depends on the baseline |','mean-normalized | Not reproduced, depends on the baseline and the level |')
r('''"Depends on the baseline" marks two claims that are not reproduced with the simulated baseline that the
Methods describe and would be with the one that the paper's code uses.''','''"Depends on the baseline" marks two claims that are not reproduced with the simulated baseline that the
Methods describe. With the one that the paper's code uses, both would be at 0 dB, the level taken here, and
only the z-scored one at -10 dB, the level the code selects.''')
r("against the sound itself in R32_B7;","against the sound itself in R32_B7; the clock of that sound against the marks and the responses;")
r('''It takes about 33 minutes. About 12 of these read
  and filter 320 channels, and 15 fit the linear models.''','''It takes 32 to 42 minutes. In the longer run, 14 of
  these read and filter 320 channels, 6 run two recordings again with other preprocessing, and 20 fit
  and compare the linear models.''')
open(R,'w').write(s)
Y='entries/baratham-2022/entry.yaml'; s=open(Y).read(); r('runtime_minutes: 33','runtime_minutes: 42'); open(Y,'w').write(s)
E
python3 $TMPDIR/w/text.py && python3 - <<'E'
import yaml
t=open('attempts/baratham-2022-01.yaml').read(); r=yaml.safe_load(t)
for w in (100,101,99,105,110):
    d=yaml.safe_dump(r,sort_keys=False,width=w,allow_unicode=True); print(w,d==t)
print(r['verifications'][0].keys())
E
grep -n "findings\b.*finding\|def finding_\|\"finding\"" tools/build_site.py | head; sed -n 183,202p tools/build_site.py
```

```
100 True
101 False
99 False
105 False
110 False
dict_keys(['date', 'kind', 'by', 'reviewed', 'results'])
186:def finding_severity(record: dict, finding: dict, n: int) -> dict:
194:        said = [x for v in record.get("verifications") or [] for x in v.get("findings") or [] if x["finding"] == n]
197:    review = next((x for x in (record.get("findings_review") or {}).get("findings") or [] if x["finding"] == n), {})
423:                "kind": known.get(o["claim"], {}).get("kind", "finding"),
611:def finding_scope(finding: dict, tested: str | None, latest: str | None) -> tuple[str, list[str]]:
736:                      "statement": then[f["finding"] - 1]["statement"] if f["finding"] <= len(then) else "",
737:                      "kind": then[f["finding"] - 1]["kind"] if f["finding"] <= len(then) else "other",
738:                      "about": then[f["finding"] - 1].get("about", "data") if f["finding"] <= len(then) else "data"}
741:                     and not (f["finding"] <= len(then) and then[f["finding"] - 1].get("severity") == "none")],
1198:            "report_findings": report_path(data, t["key"], findings=True) if atts else None,
CAUTION = "A failure to reproduce is not a finding that the paper is wrong."


def finding_severity(record: dict, finding: dict, n: int) -> dict:
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/rec.py <<'E'
import yaml
P='attempts/baratham-2022-01.yaml'; r=yaml.safe_load(open(P))
O={o['claim']:o for o in r['outcomes']}; F=r['findings']; V1={x['claim']:x for x in r['verifications'][0]['results']}
def rep(d,k,a,b): assert d[k].count(a)==1,(a,d[k].count(a)); d[k]=d[k].replace(a,b)
N=lambda c,a,b: rep(O[c],'notes',a,b)
N('fig2-v-shaped-tuning','(adopted, 12, 3 and 0 tones at 0, -10 and -20 dB)','(adopted, 12, 3 and 0 tones at 0, -10 and -20 dB, the softest from 6.6 to 10.2 kHz; over the other readings the softest tones run from 4.3 to 15.6 kHz)')
N('fig2d-neighbours-differ','(5 in R18_B12, 6 in R32_B7).','(5 in R18_B12, 6 in R32_B7). The five in R18_B12 are the firmer support and meet the criterion alone. There 47 of 55 tuned electrodes keep the same best tone in both halves, against 15 of 107 in R32_B7, 10 of 44 in R6_B16 and 56 of 63 in R6_B10.')
N('fig2i-median-bandwidth','Scaled over the full range of amplitudes the pooled median is 0.94 or less','The pooled value mixes recordings at 0.97 (R6_B10), 2.24 (R6_B16), 1.54 (R18_B12) and 1.99 (R32_B7), of which only one is within tolerance, and with one recording left out it is 1.15 to 2.02. Scaled over the full range of amplitudes the pooled median is 1.01 or less')
N('fig3c-lower-frequencies-spread','With all other electrodes as regressors and one value per electrode, the rank correlation along x is -0.10 or -0.20 and the claim would be reproduced.',
 'The outcome rests on the regressors, the response and the threshold of tMuA together. With one value per electrode, the claim would be reproduced under none of the seven readings of tMuA with the adopted regressors and response, four with the 10 to 20 ms maximum as the response, four with all other electrodes as regressors, and all seven with both. With the adopted tMuA it would be with all other electrodes as regressors under either response (rank correlation along x -0.10 and -0.20). With one value per neighbour it never would be.')
N('fig3ab-tmua-weights-smaller','In R32_B7 alone high gamma is larger at all four.',
 'In R32_B7 alone high gamma is larger at all four, in the two R6 recordings both components are near 0 along x (at most 0.058), and R18_B12 has no tMuA weight there. Along x R32_B7 has 28 of 47 tMuA targets and 97 of 225 high gamma targets. The shares of the recordings do not explain the reversal along x, as giving high gamma those of tMuA lowers it to 0.148 and 0.140. Over the 45 targets that have both weights high gamma is larger along x (0.500 and 0.371 against 0.291 and 0.276) and at all four positions, under every reading of tMuA and every seed. The paper\'s maps take each component over its own tuned electrodes (333 and 113), as the outcome does.')
N('fig4g-correlation-mean-normalized','The outcome depends on the baseline of the simulated spectra.','The outcome depends on the baseline of the simulated spectra and on the level.')
N('fig4g-correlation-mean-normalized',"the medians are 0.901 and 0.919, within tolerance, and with the stored rows of R18_B12 and R32_B7 too, as the code would have it, 0.902 and 0.921.",
 "the medians at 0 dB are 0.901 and 0.919, within tolerance, and with the stored rows of R18_B12 and R32_B7 too 0.902 and 0.921. At -10 dB, the level the code selects, they are 0.830 and 0.865, and 0.822 and 0.858 with the stored rows of the recordings, all outside the tolerance, so the match holds at 0 dB only.")
N('fig4g-correlation-zscored','(0.902 and 0.921), as in the paper. At -10 dB the medians','(0.902 and 0.921), as in the paper. With both stored baselines at -10 dB, the level the code selects, it is 0.613 and 0.688, also within tolerance and below mean normalization (0.822 and 0.858). At -10 dB with the baseline of the Methods the medians')
N('fig5c-experiment-magnitude-and-frequency','The numbers of electrodes are 226, 243, 246, 258, 258 and 258.','The numbers of electrodes are 226, 243, 246, 258, 258 and 258, so 88% are left at -50 dB, against 69% in the paper.')
N('fig5c-curves-correspond','with the steepest rise the recordings lie below unity on the few electrodes that are left.','with the steepest rise and [Q-max] the recordings lie below unity on the few electrodes that are left, and with the steepest rise and Eq. 6 above it (+0.30 and +0.29).')
F[3]['severity']='critical'
rep(F[3],'statement','Responses aligned to the sound would be misplaced by about as much as their latency. The marks and the trials table agree with each other and are safe to use.',
 'The drift is in the sound. From the first to the last eighth of the session the sound moves by 14.8 ms against the marks, while the high gamma response stays 25 to 27.5 ms after the mark. Responses aligned to the sound would be misplaced by up to about 15 ms late in the session. The marks and the trials table agree with each other and are safe to use.')
rep(F[17],'statement','with the second 0.901 and 0.785, near the paper\'s 0.91 and within its spread of 0.70, and in the paper\'s order.',
 'with the second 0.901 and 0.785 at 0 dB, near the paper\'s 0.91 and within its spread of 0.70, and in the paper\'s order. At -10 dB, the level the code selects, the second gives 0.830 and 0.656, so only the z-scored value is then near the paper\'s.')
# round 1, in the report's words
for c in ('fig4g-correlation-mean-normalized','fig4g-correlation-zscored'):
    s=V1[c]['reason']; V1[c]['reason']=s[:s.index('(B1)')]+'(B1) With the baseline the authors\' code uses, mean normalization passes under both frequency ranges, z-scoring passes under 10–1100 Hz, and the paper\'s ordering of the two returns. Any "not reproduced" for the two fig4g claims must say that it depends on this choice.'
V1['fig3c-dv-exceeds-ap']['reason']+=' (B2) Electrodes that were not offered to the model get weight 0 instead of missing, which also affects any x–y comparison.'
# round 2
A='I agree with all 38 outcomes.'
nm='The unmarked outcomes are correctly unmarked.'
Q={
'fig1-hg-exceeds-5sd':('The assumption that 0 dB is the "single amplitude" is reasonable; the effect of -10 dB is stated.',None),
'fig1e-hg-peak':('Cell 32 says "(next cell)" for the raised 60 Hz baseline. That output is in the previous cell, 31.','The conclusion now points to the cell above.'),
'fig2-v-shaped-tuning':('Cell 45 says that the tMuA area is centred on 6.6 to 10 kHz where it is softest under every reading of tMuA. The criterion does hold under every reading, but the range does not. Cell 44 prints 4.3 to 13.5 kHz for 500–1100 Hz at 3 SD, and 7.6 to 15.6 kHz for 500–5000 Hz at 3 SD.','The conclusion and the notes now give the range of the adopted reading and, apart from it, that of the others.'),
'fig2g-boundaries-overlap':('The assumptions (boundary, weight, tuning and tMuA readings) are reasonable; alternatives are run.',None),
'fig2d-neighbours-differ':('The assumption of [Q-max] as best frequency is reasonable; Eq. 6 with the adopted boundary gives 0 pairs, and this is stated. Cell 55 prints that only 15 of 107 electrodes in R32_B7, and 10 of 44 in R6_B16, keep the same best tone in both halves. The text omits this. The five repeatable pairs in R18_B12, where 47 of 55 electrodes repeat, are the firmer support and still meet the criterion.','The conclusion and the notes now give these counts and name the five pairs in R18_B12 as the firmer support.'),
'fig2h-median-bf':('Correctly not marked as assumed, as the criterion accepts a match under one reading. (B4) Resolved in the conclusion, notes and README.',None),
'fig2h-bf-by-component':('The assumptions (boundary, weight, tuning and tMuA readings) are reasonable; alternatives are run.',None),
'bf-correlated-across-components':('Correctly not marked as assumed, as the criterion accepts a match under one reading.',None),
'fig2i-median-bandwidth':('The pooled 1.40 octaves combines recordings at 0.97, 2.24, 1.54 and 1.99 (cell 67). Only one of the four is within tolerance. Neither the conclusion nor the notes say so. Cell 68 says that scaling the boundary over all eight amplitudes gives 0.94 octaves or less, but cell 67 prints 1.01 for first-b under tuning reading a, with two tMuA readings. The conclusion is unaffected.','The conclusion and the notes now give the medians by recording and say that one of four is within tolerance. The notebook also leaves out one recording at a time (1.15 to 2.02). The 0.94 is corrected to 1.01.'),
'fig2i-bandwidth-decreases':('The assumptions (boundary, weight, tuning and tMuA readings) are reasonable; alternatives are run.',None),
'fig3c-dv-exceeds-ap':('The round-1 reason recorded for this claim does not carry my note that B2 affects x–y comparisons, although the response addresses it.','The note is added to the reason recorded for round 1.'),
'fig3c-lower-frequencies-spread':('The assumptions (tuned electrodes as regressors, one value per target) are reasonable, but the stated dependence is too narrow. That the claim is met with all other electrodes as regressors is true for the adopted tMuA. With response a, cell 83 gives +0.20 and a failure for three tMuA readings. With tuned regressors and response b, four tMuA readings meet the criterion in both directions. The outcome therefore also rests on the response and the tMuA threshold.','The conclusion and the notes now say that the outcome rests on the regressors, the response and the threshold of tMuA together. The notebook counts the readings of tMuA that meet the criterion under each combination (0, 4, 4 and 7 of 7).'),
'fig3ab-tmua-weights-smaller':('The one I disagreed with in round 1 is now partially reproduced, and cell 86 supports that (2 of 4 positions, all seeds and all tMuA readings). The outcome is right by the criterion, but the reversal along x may come from pooling recordings. In R32_B7 high gamma is larger at all four positions. In the two R6 recordings both components are near 0 along x (at most 0.058). R18_B12 has no tMuA value along x. R32_B7 supplies 37 of 64 tMuA targets but 105 of 252 high gamma targets. Cell 87 mentions R32_B7 but not this explanation.','The explanation was tested and does not hold as stated. The notebook now prints the targets by recording, and the medians with the high gamma targets weighted to the recordings of tMuA, which leaves the reversal along x and widens it (0.148 and 0.140 against 0.275 and 0.272). Over the targets that have both weights high gamma is larger at all four positions, so the reversal comes from which electrodes are compared. The conclusion and the notes say so. The outcome stays, as the paper takes each component over its own tuned electrodes.'),
'fig4f-peak-near-100hz':('"Partially reproduced" is not defined by the criterion. The record and cell 92 both say so, which is acceptable.',None),
'fig4g-correlation-mean-normalized':('"Not reproduced" is right under the criterion\'s baseline. The explanation given is incomplete. The figures 0.902 and 0.921 are right for 0 dB, but the code also selects amplitude 7, which is -10 dB. Cell 94 prints the stored simulation baseline at -10 dB as 0.830 and 0.865, both outside tolerance. That the difference from the paper most likely comes from the baseline is an inference. Given this, the level matters as well.','The conclusion, the notes, the summary, the README and finding 18 now say that the match holds at 0 dB only. The notebook adds both stored baselines at -10 dB (0.822 and 0.858, outside the tolerance). The sentence on where the difference most likely comes from is removed. The reason recorded for round 1 is corrected on (B1).'),
'fig4g-correlation-zscored':('"Not reproduced" is right under the criterion\'s baseline. The assumption that 0 dB is the "single amplitude" is reasonable; the effect of -10 dB is stated. With the stored simulation baseline at -10 dB the z-scored claim passes (0.656 and 0.718), and the paper\'s order of the two holds.','The conclusion and the notes add both stored baselines at -10 dB (0.613 and 0.688, within tolerance and below mean normalization). The reason recorded for round 1 is corrected on (B1).'),
'fig5c-experiment-magnitude-and-frequency':('The assumptions ([Q-max], peak time per attenuation, 35 Hz run included) are reasonable. Cell 108 says that electrode numbers "fall off as the paper\'s do". At -50 dB, 226 of 258 (88%) remain, against 206 of 299 (69%).','The conclusion and the notes now give both shares and say that the numbers fall off less than the paper\'s.'),
'fig5c-curves-correspond':('The assumptions ([Q-max], peak time per attenuation, 35 Hz run included) are reasonable; the paper\'s text places the Figure 4 input among the Figure 5 simulations. The note that with the steepest rise the recordings lie below unity holds for [Q-max] only. With Eq. 6, steepest-b gives +0.30 and +0.29 (cell 110). (B5) Resolved. The offset prints as +0.0045 and is reported as on unity.','The notes now separate [Q-max] from Eq. 6.'),
'fig4c-layer-time-to-peak':('(B12) Resolved. The undescribed series are listed in cell 18 and recorded as a finding.',None),
'fig2c-tonotopy':('(B3) Resolved. The passage is quoted, used for R32_B7 and decides nothing.',None),
'secondary-peak-375hz':('(B6) Resolved. The conclusion rests on the 46 electrodes, against 8 at -70 dB.',None),
'tuned-electrode-counts':('(B8) Resolved. Shuffled trials give 4.1% (b) and 0.3% (a).',None),
}
res=[]
for o in r['outcomes']:
    q,resp=Q.pop(o['claim'],(None,None))
    res.append(dict(claim=o['claim'],agrees=True,outcome=o['outcome'],reason=A+(' '+q if q else ''),response=resp or 'No change.'))
assert not Q,Q
r['verifications'].append(dict(date='2026-12-25',kind='agent',by=r['verifications'][0]['by'],
 reviewed='The full executed notebook with its conclusions, the helper module, the README, the claims file and this record, after the first revision. The verifier did not download the data or re-run anything. Its report is transcripts/baratham-2022/verifier-2-report.md. It agreed with all 38 outcomes, found each assumption reasonable, found no new misreading in the claims file, and listed sentences and points to correct.',
 results=res,
 findings=[dict(finding=4,agrees=True,severity='critical',
  reason='No finding is rated critical. I would rate finding 4, now major, as critical. Its named output, cell 4, shows what it states. The slope is -11.69 ms per 1000 s, and the offset moves by 16.6 ms from the first to the last sampled tone. "Signals on different clocks" is one of the definition\'s own examples, the finding says nothing in the file mentions the drift, and an analysis aligned to that series would be wrong without warning. The case for major is that the marks and the trials table are correct, and comparing them with the sound reveals the drift.',
  response='The record rated the finding major when it was reviewed. It is changed to critical, the verifier\'s rating. The notebook now also shows which clock is off. The response keeps its time after the mark in all eight blocks of the session while the sound moves by 14.8 ms. Finding 5 (near-identical channels) stays major, as the verifier advised.')]))
open(P,'w').write(yaml.safe_dump(r,sort_keys=False,width=100,allow_unicode=True))
E
python3 $TMPDIR/w/rec.py && git diff attempts | grep '^[-+]' | head -150; python tools/entry.py check entries/baratham-2022; python3 tools/entry.py --help | head -20; git grep -n "—\|rather" -- attempts/baratham-2022-01.yaml entries/baratham-2022 | cut -c1-150
```

```
--- a/attempts/baratham-2022-01.yaml
+++ b/attempts/baratham-2022-01.yaml
-    and 0 tones at 0, -10 and -20 dB). The average high gamma area reaches half its maximum only at 0
-    dB (7 tones), so no narrowing can be seen, under both tuning readings and all seeds. The outcome depends
+    and 0 tones at 0, -10 and -20 dB, the softest from 6.6 to 10.2 kHz; over the other readings the softest
+    tones run from 4.3 to 15.6 kHz). The average high gamma area reaches half its maximum only at 0 dB
+    (7 tones), so no narrowing can be seen, under both tuning readings and all seeds. The outcome depends
-    in R18_B12, 6 in R32_B7). The response areas of the two most different pairs correlate at 0.82 and
-    0.88, so the areas as a whole are alike. With Eq. 6 and the adopted boundary no pair passes (largest
-    1.15); other readings of Eq. 6 give 0 to 21 pairs. Whether pairs cross a field border cannot be told.
-    Open question for the paper's authors - which definition of best frequency do Figure 2c and 2d use?
+    in R18_B12, 6 in R32_B7). The five in R18_B12 are the firmer support and meet the criterion alone.
+    There 47 of 55 tuned electrodes keep the same best tone in both halves, against 15 of 107 in R32_B7,
+    10 of 44 in R6_B16 and 56 of 63 in R6_B10. The response areas of the two most different pairs correlate
+    at 0.82 and 0.88, so the areas as a whole are alike. With Eq. 6 and the adopted boundary no pair passes
+    (largest 1.15); other readings of Eq. 6 give 0 to 21 pairs. Whether pairs cross a field border cannot
+    be told. Open question for the paper's authors - which definition of best frequency do Figure 2c and
+    2d use?
-    and the median of medians is 1.29. Scaled over the full range of amplitudes the pooled median is 0.94
-    or less, and under tuning reading a it is 1.26 (1.25 to 1.37 over the readings of tMuA). Response
[... 151 more lines not kept]
```

**Agent calls Bash**

```bash
cp $TMPDIR/w/cells.json $TMPDIR/w/run1.json; python tools/entry.py all entries/baratham-2022 2>&1 | tail -5; python3 $TMPDIR/w/dump.py
python3 - <<'E'
import json,os,difflib
W=os.environ['TMPDIR']+'/w/'
a,b=json.load(open(W+'run1.json')),json.load(open(W+'cells.json'))
f=lambda s:[l for l in s[s.index('>>> OUT'):].split('\n') if l and l!='>>> OUT'] if '>>> OUT' in s else []
print(len(a),len(b),'errors',sum('Traceback' in x for x in b))
for i,(x,y) in enumerate(zip(a,b)):
    d=[l for l in difflib.unified_diff(f(x),f(y),lineterm='',n=0) if not l.startswith(('---','+++','@@'))]
    if d: print('#',i,*d,sep='\n')
E
python tools/entry.py check entries/baratham-2022; date -u; git status --short entries attempts questions executed; for i in 45 56 68 84 87 95 98 108; do python3 $TMPDIR/w/c.py $i; done
```

```
Installed kernelspec registry-baratham-2022 in executed/baratham-2022/.venv/share/jupyter/kernels/registry-baratham-2022
0 error(s)
pass  reproduce_baratham_2022.ipynb  (2523 s)
142 142 errors 0
#
1
-[loading and spectral reduction: 13.6 min since the start]
+[loading and spectral reduction: 13.5 min since the start]
#
30
-[preprocessing variants: 19.9 min since the start]
+[preprocessing variants: 19.7 min since the start]
#
74
-[Figures 1 and 2: 21.1 min since the start]
+[Figures 1 and 2: 21.0 min since the start]
-[models: 29.2 min since the start]
+[models: 29.1 min since the start]
#
86
[... 38 more lines not kept]
```

**Agent**

The round-2 revision of `baratham-2022-01` is done. The final run of `python tools/entry.py all entries/baratham-2022` passed with 0 errors, and nothing is committed or pushed.

**Outcomes:** none changed and none is proposed. The verifier agreed with all 38: 16 reproduced, 9 partially reproduced, 6 not reproduced and 7 blocked.

**Finding 4 is now `critical`:** this is the drifting clock of the sound in R32_B7, which I had rated `major`; I took the verifier's rating. A new output shows the drift is in the sound. It moves 14.8 ms against the marks over the session, while the neural response stays 25 to 27.5 ms after them.

**Outputs added**
- **fig4g:** correlations with both stored baselines at -10 dB, the level the paper's code selects.
  - The mean-normalized claim matches the paper with the code's baseline at 0 dB only (0.822 and 0.858 at -10 dB, outside tolerance).
  - The z-scored claim is within tolerance at both levels.
- **fig3ab:** a test of the verifier's suggestion that the mix of recordings causes the reversal along x.
  - It does not: matching the mix widens the reversal.
  - Among electrodes with both weights, high gamma is larger at all four positions, so the reversal comes from which electrodes are compared.
  - The paper takes each component over its own tuned electrodes, so the outcome stays partial.
- **fig3c:** how many tMuA readings meet the criterion under each model choice. The outcome rests on the regressors, the response and the tMuA threshold together.
- **fig2i:** medians with one recording left out, 1.15 to 2.02 octaves. Only one of the four recordings is within tolerance on its own.

**Text corrected**
- I fixed every sentence the report found unsupported or too broad, in the notebook, README and record. This includes the 0.94 octaves that should be 1.01, and the unsupported guess about why fig4g differs from the paper.
- fig2d now says how few electrodes in R32_B7 and R6_B16 keep the same best tone across halves.
- Two round-1 reasons that had lost detail are restored.
- Round 2 is recorded under `verifications`.

**Not done**
- No question for a reader was added, because the verifier found no new misreading in the claims file.
- Finding 5 (near-identical channels) stays `major`, as the verifier advised.

The notebook took 42 minutes in this run against 32 before, still under the 60-minute limit. The README and `entry.yaml` give the new time.

## End of run

39 turns, 91 minutes, $2.60 at API prices, result: success.
