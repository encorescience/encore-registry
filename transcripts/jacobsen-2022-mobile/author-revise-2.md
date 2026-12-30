# jacobsen-2022-mobile · author-revise-2 · run 52708500649

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/jacobsen-2022-mobile/verifier-2-report.md; ls -R entries/jacobsen-2022-mobile transcripts/jacobsen-2022-mobile paper questions | head -80; git show --stat HEAD | head -30
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/fdbb8200-f91d-44ef-9841-ffaa29343688/tool-results/bmpuewmi6.txt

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
Wed Dec 30 08:14:44 UTC 2026
## 1. Outcomes

The claims file has 30 claims and the attempt record has 30 outcomes, in the same order: 16 reproduced, 10 partially reproduced, 3 not reproduced, 1 blocked. The notebook's summary and the README table match the record. **I agree with all 30.**

These need comment:

| Claim | Stated | My view |
|---|---|---|
| gpm-terrain-cluster | reproduced, seed_sensitive | Agree, which changes my round-1 answer. d = 1.332 is inside 1.098–1.342 by 0.01, and three of five seeds exceed it (cell 52). I accept the first-seed rule because the sensitivity is flagged and stated. The protocol was not among my files. |
| gpm-terrain-effect | reproduced | Agree, fragile (cell 49). |
| gpm-no-task-effect | reproduced | Agree, fragile: significant in 4 of 12 variants (cell 55). |
| gpm-no-interaction | reproduced | Agree, fragile (cell 58). See section 2, item 2. |
| supp-pipeline-comparison | not_reproduced (I had partial) | Agree. D exceeds E on both readings (3.09 against 2.54, and 5.45 against 4.14; cell 103). Three of five clustering seeds say the same. |
| supp-dipolar-clustering-similar | partially_reproduced (I had reproduced) | Agree. The windows are −0.035 and +0.111 dB (cell 106). |
| gait-detection-accuracy | blocked | Agree, data missing. |

**Assumptions (`assumed: true`).** There are five. All are stated in the deviations and are reasonable.
- terrain-cluster-topography (unsigned difference): the signed reading reverses the outcome, and this is stated.
- terrain-cluster-sources (sensorimotor mean above the whole-cortex mean).
[... 216 more lines not kept]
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
[... 761 more lines not kept]
```

**Agent calls Bash**

```bash
ls transcripts/jacobsen-2022-mobile entries/*jacobsen* attempts* claims* 2>/dev/null | head -60; ls; grep -rl "jacobsen-2022-mobile" --include=* . -s | grep -v "^./.git/" | head -40; nproc; free -g; df -h .
```

```
attempts:
abramson-2023-01.yaml
adams-2017-01.yaml
agarwal-2018-01.yaml
aimon-2019-01.yaml
aksenov-2026-01.yaml
alagapan-2016-01.yaml
alasfour-2024-01.yaml
alatorre-cruz-2022-01.yaml
ali-2023-01.yaml
allen-2026-01.yaml
alonso-2020-01.yaml
alvarez-estevez-2022-01.yaml
amjad-2025-01.yaml
amjad-2025-02.yaml
ammann-2025-01.yaml
anderson-2025-01.yaml
andreassen-2022-01.yaml
andrews-2024-01.yaml
arbabi-2023-01.yaml
[... 116 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la executed/jacobsen-2022-mobile transcripts/jacobsen-2022-mobile claims/jac* questions/jac* attempts/jac*; cat executed/jacobsen-2022-mobile/result.json | head -40; wc attempts/jacobsen-2022-mobile-01.yaml; cat entries/jacobsen-2022-mobile/README.md entries/jacobsen-2022-mobile/entry.yaml questions/jacobsen-2022-mobile.yaml
```

```
-rw-r--r-- 1 runner runner 42210 Dec 30 08:05 attempts/jackson-2019-01.yaml
-rw-r--r-- 1 runner runner 49769 Dec 30 08:05 attempts/jacobsen-2022-01.yaml
-rw-r--r-- 1 runner runner 59292 Dec 30 08:05 attempts/jacobsen-2022-02.yaml
-rw-r--r-- 1 runner runner 80389 Dec 30 08:06 attempts/jacobsen-2022-mobile-01.yaml
-rw-r--r-- 1 runner runner 36050 Dec 30 08:05 claims/jackson-2019.yaml
-rw-r--r-- 1 runner runner 53744 Dec 30 08:06 claims/jacobsen-2022-mobile.yaml
-rw-r--r-- 1 runner runner 46944 Dec 30 08:05 claims/jacobsen-2022.yaml
-rw-r--r-- 1 runner runner  2557 Dec 30 08:05 questions/jackson-2019.yaml
-rw-r--r-- 1 runner runner  2416 Dec 30 08:06 questions/jacobsen-2022-mobile.yaml
-rw-r--r-- 1 runner runner  3089 Dec 30 08:05 questions/jacobsen-2022.yaml

executed/jacobsen-2022-mobile:
total 944
drwxr-xr-x 3 runner runner   4096 Dec 30 07:46 .
drwxr-xr-x 3 runner runner   4096 Dec 30 08:14 ..
-rw-r--r-- 1 runner runner    335 Dec 30 07:46 .clean-run.json
drwxr-xr-x 5 runner runner   4096 Dec 30 07:11 .venv
-rw-r--r-- 1 runner runner 942293 Dec 30 07:46 reproduce_jacobsen_2022_mobile.ipynb
-rw-r--r-- 1 runner runner    189 Dec 30 07:46 result.json

[... 147 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/jacobsen-2022-mobile-01.yaml",
 "allow_large": true
}
```

```
1	# Attempt to reproduce Jacobsen et al. (2022) on OPENNEURO:ds003039, snapshot 1.0.2.
2	schema_version: 3
3	id: jacobsen-2022-mobile-01
4	datasets:
5	  - archive: openneuro
6	    id: ds003039
7	    version: 1.0.2
8	    doi: 10.18112/openneuro.ds003039.v1.0.2
9	    relation: primary
10	paper: doi:10.3389/fspor.2022.945341
11	date: '2026-12-30'
12	entry: jacobsen-2022-mobile
13	provenance:
14	  kind: agent
15	  accountable:
16	    name: CatalystNeuro
17	  agent:
18	    harness: Claude Code
19	    model: claude-opus-5-6
20	    protocol: pilot-20
[... 1106 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR; cat > $TMPDIR/dump.py <<'E'
import json,sys
nb=json.load(open(sys.argv[1]))
for i,c in enumerate(nb['cells']):
    print(f"##### [{i}] {c['cell_type']} id={c.get('id')} tags={c['metadata'].get('tags')}")
    print(''.join(c['source']))
    for o in c.get('outputs',[]):
        if 'text' in o: print('>>>',''.join(o['text']))
        elif 'data' in o: print('>>>',''.join(o['data'].get('text/plain','')))
E
python3 $TMPDIR/dump.py executed/jacobsen-2022-mobile/reproduce_jacobsen_2022_mobile.ipynb > $TMPDIR/ex.txt; wc $TMPDIR/ex.txt; ls -a entries/jacobsen-2022-mobile; git status --short | head
```

```
1921  23561 181976 /tmp/claude-1001/ex.txt
.
..
README.md
entry.yaml
gaiteeg.py
reproduce_jacobsen_2022_mobile.ipynb
requirements.in
requirements.lock.txt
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
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
a=json.load(open('executed/jacobsen-2022-mobile/reproduce_jacobsen_2022_mobile.ipynb'));b=json.load(open('entries/jacobsen-2022-mobile/reproduce_jacobsen_2022_mobile.ipynb'))
print(len(a['cells']),len(b['cells']),[i for i,(x,y) in enumerate(zip(a['cells'],b['cells'])) if x['source']!=y['source']])
E
grep -n "^#####" $TMPDIR/ex.txt | sed -n '1,120p'
```

```
110 110 []
1:##### [0] markdown id=c000 tags=None
48:##### [1] code id=c001 tags=None
75:##### [2] markdown id=c002 tags=None
79:##### [3] code id=c003 tags=['sanity']
137:##### [4] code id=c004 tags=['finding-duplicate-recordings']
156:##### [5] code id=c005 tags=['finding-truncated-recording']
171:##### [6] code id=c006 tags=['finding-sub-018-description']
189:##### [7] code id=c007 tags=['finding-gait-event-order']
228:##### [8] markdown id=c008 tags=None
232:##### [9] code id=c009 tags=['finding-gait-event-clock']
301:##### [10] markdown id=c010 tags=None
307:##### [11] code id=c011 tags=['finding-paper-counts-duplicates']
342:##### [12] markdown id=c012 tags=None
349:##### [13] code id=c013 tags=None
401:##### [14] markdown id=c014 tags=None
407:##### [15] code id=c015 tags=['claim:terrain-difficulty-rating']
425:##### [16] markdown id=c016 tags=None
427:##### [17] markdown id=c017 tags=None
431:##### [18] code id=c018 tags=['claim:stride-time-terrain']
[... 91 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,430p $TMPDIR/ex.txt
```

```
<persisted-output>
Output too large (35.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/fdbb8200-f91d-44ef-9841-ffaa29343688/tool-results/bhdicusi3.txt

Preview (first 2KB):
##### [0] markdown id=c000 tags=None
# Walking over even and uneven terrain, alone and with a second task: Jacobsen et al. (2022) from ds003039

This notebook tests the findings of Jacobsen, Blum, Scanlon, Witt and Debener (2022), "Mobile electroencephalography captures differences of walking over even and uneven terrain but not of single and dual-task gait", Frontiers in Sports and Active Living, [doi:10.3389/fspor.2022.945341](https://doi.org/10.3389/fspor.2022.945341), on [OpenNeuro ds003039](https://openneuro.org/datasets/ds003039/versions/1.0.2).

Dataset version. Snapshot 1.0.2 (doi:10.18112/openneuro.ds003039.v1.0.2) is the one the paper cites and the newest. Variants also read four recordings from the published snapshot 1.0.0, because 1.0.2 lost them (see the data check). Every file is read at its versioned address.

Claims. They come from `claims/jacobsen-2022-mobile.yaml`, written from the version of record in PubMed Central (PMC9582531), its supplement and the authors' code. The criteria used below are in that file.

Files read. From 1.0.2: `participants.tsv`; the `eeg.json`, `eeg.fdt` and `events.tsv` files of sub-001 to sub-019 (the EEG of sub-005, sub-006, sub-009 and sub-019 is only compared by checksum and size); one electrode table, and the channel table and event description of sub-018. From 1.0.0: `participants.tsv`, and the same files of sub-07, sub-08, sub-13 and sub-26, with the events of sub-17. The checksums of the EEG files are printed below.

From outside the dataset. The authors' [analysis code](https://github.com/NadineJac/gaitEEG_task_terrain), tag v1.0.1 (commit ac695c5): the difficulty ratings, the per-participant stride times (for comparison only) and the source model's kernel. The cortex atlas of [Brains
[... 6 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 430,1000p $TMPDIR/ex.txt
```

```
<persisted-output>
Output too large (52.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/fdbb8200-f91d-44ef-9841-ffaa29343688/tool-results/b0pc6z6f0.txt

Preview (first 2KB):
> identified main effects of terrain ( F (1.18) = 102.15.21, p < 0.001, η p 2 = 0.85) ... Participants walked slower on uneven than even terrain ( d = −2.32)
##### [18] code id=c018 tags=['claim:stride-time-terrain']
anova_rows("stride time", "terrain")
d = main_values["stride time"]
diff = d[["ST uneven", "DT uneven"]].mean(axis=1) - d[["ST even", "DT even"]].mean(axis=1)
print("\nParticipants with longer strides on uneven terrain:", int((diff > 0).sum()), "of", len(diff), f"; differences {1000 * diff.min():.0f} to {1000 * diff.max():.0f} ms")
>>>                                         F    df        p  eta2p      d
main, 16 distinct  order and time   73.25  15.0  3.7e-07  0.830 -2.140
                   time only        77.26  15.0  2.7e-07  0.837 -2.197
19 restored        order and time   66.09  18.0  1.9e-07  0.786 -1.865
                   time only        68.91  18.0  1.4e-07  0.793 -1.904
paper's 19 folders order and time   97.85  18.0  1.1e-08  0.845 -2.269
                   time only       101.83  18.0  7.8e-09  0.850 -2.315
authors' file                      102.15  18.0  7.6e-09  0.850 -2.319

Participants with longer strides on uneven terrain: 16 of 16 ; differences 4 to 78 ms
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1000,1240p $TMPDIR/ex.txt
```

```
judge("gpm-terrain-cluster", beta_cluster)
CLUSTER = chosen("terrain", MAIN, np.random.default_rng(seed_of("gpm-terrain-cluster")))
fig, axes = plt.subplots(1, 3, figsize=(11, 3), sharey=True)
two = [maps[:2].mean(0), maps[2:].mean(0)]
for ax, m, name in zip(axes, (*two, two[0] - two[1]), ("even", "uneven", "even minus uneven")):
    im = ax.imshow(m.T, origin="lower", aspect="auto", extent=(0, 100, 5, 41), cmap=DIVERGE, vmin=-1.2, vmax=1.2)
    ax.contour(np.arange(100) + .5, TEST_F, CLUSTER["mask"], levels=[.5], colors="k", linewidths=1.5)
    ax.set(title=name, xlabel="gait cycle (%)")
axes[0].set_ylabel("frequency (Hz)")
fig.colorbar(im, ax=axes, label="GPM at Cz (dB)"); plt.show()
>>>                                         extent mean Hz  mean % GPM even GPM uneven      d   sign d, 38-pair cluster               outcome
main, 15 distinct              20-28 Hz, 3-16%    24.0   9.472    -0.04      -0.38  1.332  13/15                1.3            reproduced
raw threshold 600              20-28 Hz, 3-16%    24.0   9.472    -0.04      -0.38  1.332  13/15                1.3            reproduced
gait clocks corrected                      NaN     NaN     NaN      NaN        NaN    NaN    NaN                NaN        not_reproduced
without sub-011, sub-017       20-28 Hz, 4-15%  23.628   9.395   -0.067     -0.428  1.212  11/13              1.192            reproduced
ICA high-pass 2 Hz             20-28 Hz, 3-17%  23.889   9.593   -0.038     -0.382  1.384  13/15              1.374  partially_reproduced
2 Hz, no zapline               20-28 Hz, 3-17%  23.926   9.463   -0.041     -0.384  1.369  14/15              1.338  partially_reproduced
released code                  20-30 Hz, 4-16%  24.449   9.163   -0.058     -0.388  1.403  13/15              1.353  partially_reproduced
19 restored                    22-30 Hz, 5-16%  25.156  10.044   -0.113     -0.418  1.104  16/19              1.069            reproduced
19 restored, clocks corrected  6-14 Hz, 22-45%   9.094  33.
[... 221 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1685,1921p $TMPDIR/ex.txt
```

```
##### [100] markdown id=c100 tags=None
## The five pipelines of the supplement

Pipelines A and B reject components by their IClabel probabilities. C and D cluster the components of the 15 distinct recordings 1000 times and project the best cluster back.

The authors' script for C and D does something else than the supplement says. In `task_gaitERSP_cluster.m` of [gaitEEG_postICAopt](https://github.com/NadineJac/gaitEEG_postICAopt) (commit b05a668), `kpClust` lists a participant's components in the best cluster, and `pop_subcomp(EEG, find(kpClust), 0)` removes the components at the positions 1 to n of that list, where the number 0 stands for no plot. So the first n components are removed and the others kept. The supplement's text is followed here, and the script's call is run as a variant, with components in order of variance as EEGLAB sorts them.
##### [101] code id=c101 tags=None
maps_ = np.concatenate([RESULTS[k]["ica"]["maps"] for k in DISTINCT], 1)
owner = np.concatenate([[k] * RESULTS[k]["ica"]["maps"].shape[1] for k in DISTINCT])
index = np.concatenate([np.arange(RESULTS[k]["ica"]["maps"].shape[1]) for k in DISTINCT])
mni, RV = g.dipoles(maps_, LABELS)
TAL = g.talairach(mni)
sign = np.sign(maps_[np.abs(maps_).argmax(0), np.arange(len(owner))])      # polarity of a component is arbitrary
shape = (maps_ * sign / np.linalg.norm(maps_, axis=0)).T
erp = np.concatenate([RESULTS[k]["features"]["erp"] for k in DISTINCT]) * sign[:, None]
spec = np.concatenate([RESULTS[k]["features"]["spec"] for k in DISTINCT])
pools = {"C": np.ones(len(RV), bool), "D": RV < .15}
print(f"components per participant: all {len(RV) / 15:.1f} (paper 60.6), dipolar {pools['D'].sum() / 15:.1f} (paper 23.0); brain >= 70%: {ic.loc[DISTINCT, 'brain >= 0.7'].mean():.1f} (paper 13.9); "
      f"eye {ic.loc[DISTINCT, 'eye ICs'].mean():.2f} (2.63); muscle {ic.loc[DISTINCT, 'muscle >= 0.9'].mean():.2f} (6.74)")
seeds_ = {"C": "supp-pipeline-comparison", "D": "supp-dipolar-clustering-similar"}
[... 216 more lines not kept]
```

**Agent**

The report agrees with all 30 outcomes, so what remains is wording fixes plus a few extra outputs. I'm reading the cells those fixes touch.

**Agent calls Bash**

```bash
sed -n 48,235p $TMPDIR/ex.txt | cut -c1-900
```

```
##### [1] code id=c001 tags=None
import json
import time
import warnings
import zipfile
import io
import zlib
from concurrent.futures import ThreadPoolExecutor

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.colors import LinearSegmentedColormap
from scipy import stats

import gaiteeg as g

warnings.filterwarnings("ignore")
pd.set_option("display.width", 220, "display.max_columns", 40, "display.max_colwidth", 70, "display.max_rows", 200)
STARTED = time.time()
[... 168 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 232,430p $TMPDIR/ex.txt | cut -c1-1100
```

**Agent calls Bash**

```bash
sed -n 491,660p $TMPDIR/ex.txt | cut -c1-1100
```

```
##### [9] code id=c009 tags=['finding-gait-event-clock']
DISTINCT = [s for s in SUBJECTS if s not in ("sub-005", "sub-006", "sub-009", "sub-019")]   # readable, each once
SEEDS = [seed_of("gpm-cz-pattern-all-conditions", k) for k in range(5)]
JOBS = g.make_jobs(FILES, EARLIER, DISTINCT, OLD, SEEDS)
with ThreadPoolExecutor(3) as pool:
    HEAD = dict(zip(JOBS, pool.map(g.head_acceleration, JOBS.values())))
unit = lambda w: w / np.linalg.norm(w)
part = lambda k, c: JOBS[k]["strides"][JOBS[k]["strides"].cond == c]
WAVE = {k: {c: g.stride_waveform(*HEAD[k], part(k, c), points=50) for c in g.CONDS} for k in JOBS}
SUSPECT = ["sub-011", "sub-017"]
template = lambda k: np.mean([unit(WAVE[o][c][0]) for o in JOBS if o not in (k, *SUSPECT) for c in g.CONDS], 0)
rows = []
for k in JOBS:
    lags = [g.circular_lag(unit(WAVE[k][c][0]), template(k)) for c in g.CONDS]
    shifted = np.mean([g.stride_waveform(*HEAD[k], part(k, c), offset=10)[1] for c in g.CONDS])
    rows.append([k, *[WAVE[k][c][1] for c in g.CONDS], shifted, *[v[0] for v in lags]])
clock_table = pd.DataFrame(rows, columns=["recording", *["lock " + c for c in g.CONDS], "lock, events 10 s late", *["lag " + c for c in g.CONDS]])
print(clock_table.round(2).to_string(index=False))
CLOCKS = {k: g.fit_clock(*HEAD[k], JOBS[k]["strides"], template(k)) for k in SUSPECT}
print()
[... 179 more lines not kept]
```

```
##### [27] code id=c027 tags=['claim:stride-variability-terrain']
anova_rows("variability", "terrain")
d = main_values["variability"]
diff = d[["ST uneven", "DT uneven"]].mean(axis=1) - d[["ST even", "DT even"]].mean(axis=1)
print("\nParticipants with larger variability on uneven terrain:", int((diff > 0).sum()), "of", len(diff))
>>>                                        F    df        p  eta2p      d
main, 16 distinct  order and time   8.97  15.0   0.0091  0.374 -0.749
                   time only        9.76  15.0    0.007  0.394 -0.781
19 restored        order and time   7.52  18.0    0.013  0.295 -0.629
                   time only        8.50  18.0   0.0092  0.321 -0.669
paper's 19 folders order and time  10.19  18.0    0.005  0.362 -0.732
                   time only       12.12  18.0   0.0027  0.402 -0.799
authors' file                      16.20  18.0  0.00079  0.474 -0.924

Participants with larger variability on uneven terrain: 12 of 16

##### [28] markdown id=c028 tags=None
**Result: partially reproduced.** Variability is higher on uneven terrain (F(1, 15) = 8.97, p = 0.0091, 12 of 16 participants), but the effect is smaller than stated: partial eta squared 0.374 and d = -0.749, against 0.474 and -0.924 in the authors' file, outside the tolerance. The effect is significant in every sample. Even the paper's 19 folders with the time limits alone give less than the authors' file (0.402 and -0.799), as a few long or short strides weigh heavily in this measure.
##### [29] markdown id=c029 tags=None
### stride-variability-no-task-effect
[... 150 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 660,820p $TMPDIR/ex.txt | cut -c1-900
```

```
FOLDERS = ["sub-001", "sub-002", "sub-003", "sub-004", "sub-007", "sub-008~", "sub-007", "sub-008", "sub-013",
           *[f"sub-{i:03d}" for i in range(10, 19)], "sub-019*"]    # what sub-001 to sub-019 hold, sub-019 whole
clocked = lambda members: [m + "~" if m in SUSPECT else m for m in members]
make = lambda members, **k: g.sample(RESULTS, TABLES, members, **k)
CODE = dict(version="nozap", rule="300+-1s", raw_rule="600+-1s", zero_rows=True)
VARIANTS = {
    "main, 15 distinct": make(DISTINCT),
    "raw threshold 600": make(DISTINCT, raw_rule="600"),
    "gait clocks corrected": make(clocked(DISTINCT)),
    "without sub-011, sub-017": make([s for s in DISTINCT if s not in SUSPECT]),
    "ICA high-pass 2 Hz": make(DISTINCT, version="hp2"),
    "2 Hz, no zapline": make(DISTINCT, version="nozap"),
    "released code": make(DISTINCT, **CODE),
    "19 restored": make(RESTORED),
    "19 restored, clocks corrected": make(clocked(RESTORED)),
    "19 restored, released code": make(RESTORED, **CODE),
    "paper's 19 folders": make(FOLDERS),
    "19 folders, released code": make(FOLDERS, **CODE),
}
MAIN = VARIANTS["main, 15 distinct"]
[... 141 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 820,1000p $TMPDIR/ex.txt | cut -c1-2500
```

```
## Gait-phase related power modulations (GPMs)
##### [45] markdown id=c045 tags=None
### gpm-cz-pattern-all-conditions

> GPMs at Cz showed patterns of alternating power modulations from 6 to 40 Hz across different frequency bands in all conditions. Theta (6 to 8 Hz) and alpha/mu (10 to 16 Hz) GPMs increased approximately during double support (0 to 16% and 50 to 66%) and decreased during single support ... Beta (20 to 40 Hz) GPMs decreased during double support and increased during single support
##### [46] code id=c046 tags=['claim:gpm-cz-pattern-all-conditions']
DOUBLE, SINGLE = np.r_[0:16, 50:66], np.r_[16:50, 66:100]
BANDS = {"theta": band(6, 8), "alpha": band(10, 16), "beta": band(20, 40)}
def phases(m, double=DOUBLE, single=SINGLE, bands=BANDS):
    return {b: (m[double][:, f].mean(), m[single][:, f].mean()) for b, f in bands.items()}
def pattern(s, rng):
    m = g.gpm(s["cond"]).mean(0)[:, :, CZ]
    row, ok = {}, []
    for k, c in enumerate(g.CONDS):
        p = phases(m[k])
        row[c + ": th, al, be in double | single"] = " ".join(f"{p[b][0]:+.2f}" for b in p) + " | " + " ".join(f"{p[b][1]:+.2f}" for b in p)
        ok.append([p["theta"][0] > 0 > p["theta"][1], p["alpha"][0] > 0 > p["alpha"][1], p["beta"][0] < 0 < p["beta"][1]])
    ok = np.array(ok)
    row["outcome"] = grade(ok.all(), ok[:, 1:].all() or ok.all(1).sum() >= 2)
    return row
[... 161 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/jacobsen-2022-mobile.yaml | grep -n -A45 "id: supp-dipolar\|id: gpm-terrain-effect\|id: supp-pipeline" ; pdftotext -layout paper/*Data_Sheet_1.pdf - | grep -n -i -B3 -A6 "single support\|not visible\|back.project\|projected" | head -150
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat transcripts/jacobsen-2022-mobile/verifier-1-report.md; grep -n "^def \|snapshot\|1\.0\.0" entries/jacobsen-2022-mobile/gaiteeg.py | head -70; grep -n "round\|findings\|agrees" -i schemas/*attempt* | head -40
```

```
## A. Outcomes

The main sample is 16 distinct recordings for behaviour and 15 for EEG. All 30 claims are listed: 16 reproduced, 11 partially reproduced, 2 not reproduced, 1 blocked.

| Claim | My outcome | Reason |
|---|---|---|
| terrain-difficulty-rating | reproduced | Medians are 2 and 1, T = 171, p = 0.00015, R = 1 (cell 15). The ratings come from the authors' JASP file, not the dataset. |
| stride-time-terrain | reproduced | p = 3.7e-7, ηp² = 0.830 and d = −2.14, both within tolerance (cell 17). With 19 restored people d = −1.87, outside tolerance. |
| stride-time-task | partially_reproduced | The effect holds (p = 0.0009). ηp² = 0.532 (needs 0.54 or more) and d = −1.03 (needs 1.07 or more in size) both miss (cell 19). The paper's values return only with its repeated recordings. |
| stride-time-no-interaction | reproduced | p = 0.25; every sample gives p ≥ 0.13 (cell 21). |
| stride-variability-terrain | partially_reproduced | p = 0.009 in the claimed direction, but ηp² = 0.374 and d = −0.75 miss (cell 23). |
| stride-variability-no-task-effect | reproduced | p = 0.17 (cell 25). One variant (19 restored, time limits only) gives p = 0.048. |
| stride-variability-no-interaction | reproduced | p = 0.77 (cell 27). |
| gait-detection-accuracy | blocked (data_missing) | There is no motion capture in snapshots 1.0.0 or 1.0.2, or in the OSF record. |
| gait-cycles-detected | reproduced | Reading (a) gives 211.2, 227.6, 236.5, 191.6 and 189.2, all within tolerance (cell 29). |
| eeg-preprocessing-yield | partially_reproduced | Six of seven values fit. Channels removed average 4.3, against 2 ± 0.5 (cell 34). |
| gpm-cz-pattern-all-conditions | reproduced | All signs hold in all four conditions, all variants and all seeds (cell 37). The ST-even beta effect is tiny (−0.07 and +0.03 dB). |
| gpm-terrain-effect | reproduced, fragile | p = 0.008, 20–28 Hz, 4–16% (cell 39). It becomes p = 0.087 once two misaligned gait clocks are corrected (B1). |
| gpm-terrain-cluster | part
[... 153 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1351,1407p $TMPDIR/ex.txt | cut -c1-1500; ls executed/jacobsen-2022-mobile/.venv/lib/python3.13/site-packages | head -90 | tr '\n' ' '; which uv pdftotext mutool qpdf; python3 -c "import pypdf" ; python3 -c "import fitz"; date -u
```

```
##### [77] code id=c077 tags=['claim:ersp-cz-power-decreases']
def spectrum(s):
    return s["raw"].mean(0)[:, CZ].mean(0), s["all"].mean(0)[:, CZ].mean(0)
def decreases(s, rng):
    row, n = {}, {"a": 0, "b": 0}
    for name, m in zip(("without", "with"), spectrum(s)):
        v = [m[band(8, 12)].mean(), m[band(18, 32)].mean(), m[F == 50][0], m[band(48, 52)].mean()]
        row[name + ": 8-12, 18-32, 50, 48-52 Hz"] = " ".join(f"{x:+.2f}" for x in v)
        n["a"] += sum(x < 0 for x in v[:3]); n["b"] += sum(x < 0 for x in (v[0], v[1], v[3]))
    row["below 0 dB (a), (b)"] = (n["a"], n["b"])
    row["r of spectra"] = r3(np.corrcoef(*spectrum(s))[0, 1])
    row["outcome"] = grade(max(n.values()) == 6, max(n.values()) >= 4)
    return row
judge("ersp-cz-power-decreases", decreases)
print("\nThe two faults of the released code, one at a time, on the 15 recordings:")
print(pd.DataFrame({"neither (main)": decreases(MAIN, None), "rejected strides as zeros": decreases(make(DISTINCT, zero_rows=True), None),
                    "zapline output unused (and 2 Hz)": decreases(make(DISTINCT, version="nozap"), None),
                    "both, 350 microvolts": decreases(make(DISTINCT, version="nozap", zero_rows=True), None)}).T.to_string())
fig, axes = plt.subplots(1, 2, figsize=(9, 3), sharey=True)
for ax, name in zip(axes, ("main, 15 distinct", "19 folders, released code")):
[... 47 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 40,120p entries/jacobsen-2022-mobile/gaiteeg.py; sed -n 762,808p entries/jacobsen-2022-mobile/gaiteeg.py; sed -n 420,508p schemas/attempt*.json; sed -n 310,345p schemas/attempt*.json; cat executed/jacobsen-2022-mobile/.clean-run.json; grep -ln "^      findings:\|^    findings:" attempts/*.yaml | head -3
```

```
EARLIER = "1.0.0"
CODE_URL = "https://raw.githubusercontent.com/NadineJac/gaitEEG_task_terrain/v1.0.1/"
BST_URL = ("https://raw.githubusercontent.com/brainstorm-tools/brainstorm3/"
           "c7a8356442d100f2986785a2685c1de263cd7f78/defaults/anatomy/ICBM152/tess_cortex_pial_low.mat")

CONDITIONS = {"ST even": "easy", "DT even": "easy_button", "ST uneven": "difficult",
              "DT uneven": "difficult_button"}
CONDS = list(CONDITIONS)
ORDER = ["RightHS", "LeftTO", "LeftHS", "RightTO", "RightHS"]
# sub-018 of 1.0.2 names its gait events differently (IC = initial contact, TO = toe-off)
ALIASES = {"IC_Right": "RightHS", "IC_Left": "LeftHS", "TO_Right": "RightTO", "TO_Left": "LeftTO"}
FREQS = np.arange(2, 61, 2)
FS = 250
LATERAL = ("Fp1 Fp2 Fpz AF7 AF8 F7 F8 F9 F10 FT7 FT8 FT9 FT10 T7 T8 TP7 TP8 TP9 TP10 P7 P8 P9 P10 "
           "PO7 PO8 PO9 PO10 O1 Oz O2 I1 I2").split()
NECK_L, NECK_R = ["PO9", "PO7", "O1", "I1"], ["PO10", "PO8", "O2", "I2"]
RHS_PNTS, LHS_PNTS = np.arange(0, 18), np.arange(49, 68)  # points 1 to 18 and 50 to 68


# ---------------------------------------------------------------- reading
[... 249 more lines not kept]
```

**Agent**

Next I check item 5 against the supplement itself, and look at how far the variability gap (item 9) can be explained from the behavioural data.

**Agent calls Bash**

```bash
cd $TMPDIR && uv venv -q pdfv 2>&1 | tail -1; uv pip install -q --python pdfv/bin/python pypdf 2>&1 | tail -2; cat > ext.py <<'E'
import sys,pypdf
print("\n".join(p.extract_text() for p in pypdf.PdfReader(sys.argv[1]).pages))
E
pdfv/bin/python ext.py paper/10.3389-fspor.2022.945341.supp-Data_Sheet_1.pdf > supp.txt; wc supp.txt; grep -n -i "visible\|single support\|2\.6\|Cz" supp.txt; grep -n "1.2\b\|^3\b" supp.txt | head -20
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/cv.py <<'E'
import sys,re,json
sys.path.insert(0,'entries/jacobsen-2022-mobile')
import numpy as np,pandas as pd,io,zipfile,gaiteeg as g
src=open('entries/jacobsen-2022-mobile/reproduce_jacobsen_2022_mobile.ipynb').read()
nb=json.loads(src); s=''.join(nb['cells'][11]['source']); exec(s[:s.index('COLS =')])
C={"ST even":"STeasy","DT even":"DTeasy","ST uneven":"STdifficult","DT uneven":"DTdifficult"}
S=[f"sub-{i:03d}" for i in range(1,20)]
F=g.list_files("1.0.2")
T={k:g.strides(g.read_events(g.recording(F,k,"events.tsv"))) for k in S}
th=jasp("sub-all_strideTimeVar.jasp")[list(C.values())].set_axis(g.CONDS,axis=1).set_axis(S)
cv=lambda x:100*x.std(ddof=1)/x.mean()
y=pd.DataFrame({k:T[k][T[k].time_ok].groupby("cond").dt.agg(cv).reindex(g.CONDS) for k in S}).T
print((y-th).round(2).to_string()); print(g.rm_anova(y)); print(g.rm_anova(th))
y2=pd.DataFrame({k:T[k][T[k].time_ok].groupby("cond").dt.agg(lambda x:cv(x[(x-x.median()).abs()<=.2*x.median()])).reindex(g.CONDS) for k in S}).T
print("no strides >20% off the median",g.rm_anova(y2).loc['terrain'].to_dict(), y2.mean().to_dict())
y3=y.copy(); d=(y-th).abs().max(axis=1).sort_values(ascending=False); print(d.head(6))
for n in (1,2,3):
    y3=y.copy(); y3.loc[d.index[:n]]=th.loc[d.index[:n]]; print(n,g.rm_anova(y3).loc['terrain'].to_dict())
E
time executed/jacobsen-2022-mobile/.venv/bin/python -I $TMPDIR/cv.py
```

```
cond     ST even  DT even  ST uneven  DT uneven
sub-001    -0.00    -0.00      -0.01      -0.01
sub-002    -0.00    -0.01      -0.01      -0.00
sub-003    -0.00    -0.00      -0.01      -0.01
sub-004    -0.00    -0.01      -0.00      -0.00
sub-005    -0.01    -0.01      -0.01      -0.01
sub-006    -0.01    -0.01      -0.01      -0.01
sub-007    -0.01    -0.01      -0.01      -0.01
sub-008    -0.01    -0.01      -0.02      -0.01
sub-009    -0.00    -0.01      -0.01      -0.01
sub-010    -0.01    -0.01      -0.00      -0.00
sub-011    -0.01    -0.01      -0.01      -0.01
sub-012    -0.01    -0.00      -0.01      -0.01
sub-013    -0.00    -0.01      -0.01      -0.01
sub-014    -0.01    -0.00      -0.01      -0.01
sub-015    -0.00    -0.00      -0.01      -0.01
sub-016    -0.06    -0.00      -0.01      -0.01
sub-017    -0.00    -0.01      -0.01      -0.01
sub-018     0.34    -0.08      -1.45      -1.06
sub-019    -0.01    -0.01      -0.01      -0.01
[... 23 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 108,160p $TMPDIR/supp.txt; grep -n "supp-dipolar\|sub-018\|Cz (E\|not visible" entries/jacobsen-2022-mobile/gaiteeg.py; cat >> $TMPDIR/cv.py <<'E'
print("=======")
B=[k for k in S if k not in("sub-005","sub-006","sub-009")]
def an(col,members,sw=None):
    q=pd.DataFrame({k:T[k][T[k][col]].groupby("cond").dt.agg(cv).reindex(g.CONDS) for k in members}).T
    if sw is not None: q.loc["sub-018"]=sw
    return g.rm_anova(q).round(4).loc['terrain'].to_dict()
for m,n in ((S,'19f'),(B,'16')):
    for col in("time_ok","plausible"): print(n,col,an(col,m),'swap',an(col,m,th.loc["sub-018"]),'drop',an(col,[k for k in m if k!="sub-018"]))
print(th.loc["sub-018"].to_dict(), y.loc["sub-018"].to_dict())
a=T["sub-018"]; print(a.groupby("cond").dt.describe().round(3).to_string())
mt=jasp("sub-all_strideTime.jasp")[list(C.values())].set_axis(g.CONDS,axis=1).set_axis(S); print("their mean time 018",mt.loc["sub-018"].to_dict())
E1,E0=g.list_files("1.0.1"),g.list_files("1.0.0")
for tag,f in (("1.0.0",E0),("1.0.1",E1)):
    for k in ("sub-018","sub-017","sub-011"):
        i=g.recording(F,k,"eeg.fdt")["id"]; print(tag,k,[n for n,v in f.items() if v["id"]==i])
for tag,f in (("1.0.0",E0),("1.0.1",E1),("1.0.2",F)):
    print(tag,sorted({n.split('/')[0] for n in f if n.startswith('sub')}))
print([ (n,E0[n]['id']==E1.get(n,{}).get('id')) for n in E0 if n.startswith('sub-17')])
e18=g.read_events(g.recording(F,"sub-018","events.tsv")); print(e18[e18.name.isin(g.ORDER)] if 0 else e18["value"].value_counts().head(20)); print(e18.head(10).to_string())
for lim in (1.15,1.2,1.25,1.3,1.4):
    print(lim,{c:round(cv(v[(v>=.5)&(v<=lim)]),2) for c,v in a.groupby("cond").dt})
o=a[(a.dt>1.5)|(a.dt<.5)|(~a.order_ok)]; print(o.round(3).to_string())
E
executed/jacobsen-2022-mobile/.venv/bin/python -I $TMPDIR/cv.py | sed -n '/=====/,$p'
```

```
2.4 Pipeline D: Repetitive clustering of dipolar ICs 
On average 23.00 ICs (range 9 - 33 ICs) were kept per participant and submitted to the repetitive 
clustering. The best-fitting cluster contained 14 ICs from 12 subjects, so on average 1.17 ICs per 
participant. The mean RV was 7.1%, the cluster spread was 218.3, and the distance to the ROI 
was 19.42 Talairachian coordinate units (see Supplementary Figure 2b). 
The cluster topography displayed the most activity around the vertex, slightly more posterior than 
cluster C (see Supplementary Figure 2d). The cluster ERSP was dominated by 
desynchronizations from 4 to 60 Hz over the whole gait cycle and dominated by a strong power 
decrease around 50 Hz (see Supplementary Figure 2f). The cluster GPM displayed small, 
broadband power increases during double support (approximately 0 to 16% and 50 to 66% of the 
gait cycle), strongest between approximately 40 to 60 Hz. During single support, small beta 
power increases from around 24 to 32 Hz and 25 to 50%, and 75% to 95% of the gait cycle 
emerged (see Supplementary Figure 2h). 
2.5 Pipeline E: spectral cleaning 
On average 2.63 ICs (range 2 – 4 ICs) per participant were identified as representing eye artifacts 
and rejected. 
  
2.6 Evaluation of artifact attenuation 
Descriptively, some features of the gait artifact footprint were altered by artifact attenuation 
while others were not. Feature B, the explained variance across frequencies remained largely 
[... 126 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -A40 "id: stride-variability-terrain\|id: stride-time-terrain" claims/jacobsen-2022-mobile.yaml | head -90; cat >> $TMPDIR/cv.py <<'E'
print("#######")
for k in S:
    e=g.read_table(g.recording(F,k,"events.tsv")); v=e.value.value_counts(); print(k,{n:int(v.get(n,0)) for n in("RightHS","LeftHS","RightTO","LeftTO","RightStep","LeftStep","IC_Right","TO_Right")})
def step(k,right="RightStep"):
    e=g.read_table(g.recording(F,k,"events.tsv")); r=[]
    for c,key in g.CONDITIONS.items():
        n=e.assign(name=e.value); a0,b0=g.bounds(n,key); t=e.onset[(e.value==right)&(e.onset>=a0)&(e.onset<=b0)].to_numpy()
        r+= [(c,x,y) for x,y in zip(t[:-1],t[1:])]
    q=pd.DataFrame(r,columns=["cond","start","stop"]); q["dt"]=q.stop-q.start; return q
for k in ("sub-018","sub-001","sub-010"):
  for r in ("RightStep","LeftStep","IC_Left","LeftHS"):
    q=step(k,r); 
    if len(q)==0: continue
    ok=q[q.dt.between(.5,1.5)]
    print(k,r,len(q),len(ok),ok.groupby("cond").dt.mean().round(4).to_dict(),ok.groupby("cond").dt.agg(cv).round(3).to_dict())
print("theirs",th.loc["sub-018"].round(3).to_dict(),mt.loc["sub-018"].round(4).to_dict())
E
executed/jacobsen-2022-mobile/.venv/bin/python -I $TMPDIR/cv.py | sed -n '/#####/,$p'
grep -n -i "sub-018\|IC_Right\|step" transcripts/jacobsen-2022-mobile/author.md | head -30
```

```
78:- id: stride-time-terrain
79-  statement: Stride times are longer on uneven than on even terrain (main effect of terrain in a
80-    2 x 2 repeated measures ANOVA, partial eta squared 0.85, d = -2.32 for even minus uneven).
81-  source: Results, Gait performance, Stride time; Figure 3A
82-  quote: identified main effects of terrain ( F (1.18) = 102.15.21, p < 0.001, η p 2 = 0.85) ...
83-    Participants walked slower on uneven than even terrain ( d = −2.32)
84-  statistics:
85-  - about: main effect of terrain on stride time
86-    test: 2 x 2 repeated measures ANOVA
87-    statistic: F(1.18) = 102.15.21 as printed, partial eta squared = 0.85
88-    p: 0.001
89-    p_relation: "<"
90-    n: 19 participants
91-  expected:
92-  - quantity: partial eta squared, main effect of terrain on stride time
93-    value: 0.85
94-    tolerance: 0.085
95-  - quantity: Cohen's d, stride time, even minus uneven
96-    value: -2.32
97-    tolerance: 0.232
[... 119 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 737,762p entries/jacobsen-2022-mobile/gaiteeg.py; sed -n 883,930p entries/jacobsen-2022-mobile/gaiteeg.py; python3 - <<'E'
import yaml
p='attempts/jacobsen-2022-mobile-01.yaml'; t=open(p).read()
class D(yaml.SafeDumper):
    def increase_indent(self,flow=False,indentless=False): return super().increase_indent(flow,False)
d=yaml.safe_load(t)
for w in (100,105,108,110):
    o=yaml.dump(d,Dumper=D,sort_keys=False,allow_unicode=True,width=w)
    a=t.split('\n',1)[1].split('\n'); b=o.split('\n')
    import difflib; print(w,sum(1 for l in difflib.unified_diff(a,b,lineterm='',n=0)))
E
grep -n -A25 "yaml.dump\|safe_dump" transcripts/jacobsen-2022-mobile/author-revise-1.md | head -60; sed -n 1,60p tools/entry.py; grep -n "def \|hash" tools/entry.py | head -60
```

```
def cluster_maps(job):
    """ERSPs of a participant's components in the best cluster: projected to the 64 channels and
    summed (for the footprint), and each component's own (for the cluster GPM). With `channels_only`
    the first alone."""
    from threadpoolctl import threadpool_limits
    with threadpool_limits(1):
        src, begin = job["sources"], job["t_sources"]
        t0 = min(begin.values())
        n = max(int((begin[k] - t0) * FS) + v.shape[1] for k, v in src.items())
        act = np.zeros((job["maps"].shape[1], n), np.float32)
        for k, v in src.items():
            i = int((begin[k] - t0) * FS)
            act[:, i:i + v.shape[1]] = v
        rule, stand, seg = {"350": (350, 0, "plausible")}, job["stand"], job["segments"]
        x = (job["maps"] @ act).astype(np.float32)
        if job.get("channels_only"):
            return gait_ersp(x, t0, stand, seg, job["strides"], rule, np.abs(x).max(0))["350"]["all"]
        own = gait_ersp(act, t0, stand, seg, job["strides"], rule, np.abs(x).max(0), center=False)["350"]["all"]
        if len(act) == 1:  # one component: its change from standing is the same at every channel
            chan = np.repeat(own, 64, axis=1)
[... 182 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import yaml,difflib
p='attempts/jacobsen-2022-mobile-01.yaml'; t=open(p).read()
class D(yaml.SafeDumper):
    def increase_indent(self,flow=False,indentless=False): return super().increase_indent(flow,False)
d=yaml.safe_load(t)
o=yaml.dump(d,Dumper=D,sort_keys=False,allow_unicode=True,width=100)
print('\n'.join(list(difflib.unified_diff(t.split('\n',1)[1].split('\n'),o.split('\n'),lineterm='',n=0))[:40]))
E
grep -n "^      findings:" -A14 attempts/garavaglia-2021-01.yaml attempts/chang-2023-02.yaml | cut -c1-300 | head -50; grep -n "round\|Round 2" attempts/garavaglia-2021-01.yaml | head
```

```
--- 
+++ 
@@ -65,2 +65,2 @@
-      - Strides are kept by the order and time limits of the Methods, where the released code applies only
-        the time limits. Both are shown.
+      - Strides are kept by the order and time limits of the Methods, where the released code applies
+        only the time limits. Both are shown.
@@ -77,2 +77,2 @@
-      and -1.190, so the difference comes from the recordings counted twice. With 19 different people they
-      are 0.440 and -0.862.
+      and -1.190, so the difference comes from the recordings counted twice. With 19 different people
+      they are 0.440 and -0.862.
@@ -83,2 +83,2 @@
-      - Strides are kept by the order and time limits of the Methods, where the released code applies only
-        the time limits. Both are shown.
+      - Strides are kept by the order and time limits of the Methods, where the released code applies
+        only the time limits. Both are shown.
@@ -89,2 +89,2 @@
-    notes: The interaction is not significant (F(1, 15) = 1.46, p = 0.25), nor in any other sample or with
-      the time limits alone (p from 0.13 to 0.29).
[... 24 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/nbedit.py <<'E'
import json
P='entries/jacobsen-2022-mobile/reproduce_jacobsen_2022_mobile.ipynb'
raw=open(P).read(); nb=json.loads(raw)
C={c['id']:c for c in nb['cells']}
def sub(i,*pairs):
    s=''.join(C[i]['source'])
    for a,b in pairs:
        assert s.count(a)==1,(i,s.count(a),a[:70]); s=s.replace(a,b)
    C[i]['source']=s.splitlines(keepends=True) if isinstance(C[i]['source'],list) else s
def new(i,kind,src,tags,after):
    c={'cell_type':kind,'id':i,'metadata':{'tags':tags} if tags else {},'source':src.splitlines(keepends=True) if isinstance(nb['cells'][0]['source'],list) else src}
    if kind=='code': c.update(execution_count=None,outputs=[])
    k=next(k for k,x in enumerate(nb['cells']) if x['id']==after); nb['cells'].insert(k+1,c)

# amplitudes of every recording
sub('c003',('print("\\nUnits: microvolts and seconds in the sidecars;','''level = {}
for s in SUBJECTS:
    f, start = g.recording(FILES, s, "eeg.fdt"), g.bounds(g.read_events(g.recording(FILES, s, "events.tsv")), "standing")[0]
    n = 73 if s == "sub-018" else 67                       # the channels the binary really holds, see below
    a = int((start + 60) * 500) * n * 4
    level[s] = np.median(np.frombuffer(g.get(f["urls"][0], a, a + 2500 * n * 4), "<f4").reshape(-1, n)[:, :64].std(0)) if a + 2500 * n * 4 <= f["size"] else np.nan
print("\\nAmplitude, 5 s of standing, SD of the median EEG channel in the file's units (nan where the file ends before it):")
print(" ".join(f"{s} {v:.1f}" for s, v in level.items()))
print("\\nUnits: microvolts and seconds in the sidecars;'''))

# clocks, by version
sub('c009',('''print("sub-011 has the same right heel strikes as sub-17 of 1.0.0:", len(rhs(same)) == len(rhs(now)) and np.allclose(rhs(same), rhs(now), atol=1e-3))''',
'''print("sub-011 has the same right heel strikes as sub-17 of 1.0.0:", len(rhs(same)) == len(rhs(now)) and np.allclose(rhs(same), rhs(now), atol=1e-3))
print("The same EEG binaries in the earlier snapshots:")
for tag in ("1.0.0", "1.0.1"):
    files = g.list_files(tag)
    print(tag, {k: [n.split("/")[0] for n, f in files.items() if f["id"] == g.recording(FILES, k, "eeg.fdt")["id"]] for k in SUSPECT},
          "; events file of sub-17 as in 1.0.0:", g.recording(files, "sub-17", "events.tsv")["id"] == g.recording(EARLIER, "sub-17", "events.tsv")["id"])'''))
sub('c010',('The criterion takes the gait events','The recording of sub-011 is also in 1.0.0 and 1.0.1, as sub-17 with the same heel strikes, so those snapshots hold one affected recording. The recording of sub-017 is in neither.\n\nThe criterion takes the gait events'))

sub('c012',('**19 restored**: these with the four recordings that 1.0.2 lost, read from the published snapshot 1.0.0, so 19 different people;',
 '**19 restored**: these with the recordings that 1.0.2 lost, read from the published snapshot 1.0.0, so 19 different people. For behaviour that is three recordings, as the events of sub-019 are whole in 1.0.2; for the EEG it is four, with that of sub-019;'))
new('c011b','code','''# sub-018: its stored gait events do not give the stride time variability in the authors' file; every other recording's do.
cv_of = lambda s, event=None: (TABLES[s][TABLES[s].time_ok] if event is None else event).groupby("cond").dt.agg(lambda x: 100 * x.std(ddof=1) / x.mean()).reindex(g.CONDS)
ours_cv = pd.DataFrame({s: cv_of(s) for s in SUBJECTS}).T
off = (ours_cv - theirs_cv).abs().max(axis=1).sort_values(ascending=False)
print("Largest difference in variability from the authors' file over the four conditions, in % points:", off.head(4).round(3).to_dict(), "; all others at most", round(off.iloc[4:].max(), 3))
def intervals(events, code):
    """Every interval of 0.5 to 1.5 s between successive events of one name, per walking condition."""
    rows = []
    for c, key in g.CONDITIONS.items():
        a, b = g.bounds(events, key)
        t = events.onset[(events.value == code) & events.onset.between(a, b)].to_numpy()
        rows += [(c, v) for v in np.diff(t) if .5 <= v <= 1.5]
    return pd.DataFrame(rows, columns=["cond", "dt"])
ev18 = g.read_events(g.recording(FILES, "sub-018", "events.tsv"))
print("\\nsub-018, variability (%) from each of its stored series of events, and in the authors' file:")
print(pd.DataFrame({**{code: cv_of("sub-018", intervals(ev18, code)) for code in ("IC_Right", "IC_Left", "RightStep", "LeftStep")}, "authors' file": theirs_cv.loc["sub-018"]}).T.round(2).to_string())
print("\\nTerrain effect on variability in the 19 folders, time limits only:")
swapped = ours_cv.copy(); swapped.loc["sub-018"] = theirs_cv.loc["sub-018"]
for name, y in (("as stored", ours_cv), ("sub-018 from the authors' file", swapped), ("authors' file", theirs_cv)):
    e = g.rm_anova(y).loc["terrain"]
    print(f"{name:32s} F {e.F:.2f}, partial eta squared {e.eta2p:.3f}, d {e.d:.3f}")''',['finding-sub-018-stride-variability'],'c011')
sub('c027',('print("\\nParticipants with larger variability','''print("\\nWithout sub-018, whose stored events do not give the authors' variability (see the data check):")
for label, members in SAMPLES.items():
    for rule, col in (("order and time", "plausible"), ("time only", "time_ok")):
        y = pd.DataFrame({s: TABLES[s][TABLES[s][col]].groupby("cond").dt.agg(cv).reindex(g.CONDS) for s in members if s != "sub-018"}).T
        e = g.rm_anova(y).loc["terrain"]
        print(f"{label:19s} {rule:15s} n {len(y)}, F {e.F:.2f}, p {e.p:.2g}, partial eta squared {e.eta2p:.3f}, d {e.d:.3f}")
print("\\nParticipants with larger variability'''))
sub('c028',("(0.402 and -0.799), as a few long or short strides weigh heavily in this measure.",
 "(0.402 and -0.799). That gap comes from one recording, sub-018. Its stored gait events give another variability than the authors' file, and with the authors' values for it the 19 folders give 0.475 and -0.925. Without sub-018 the 15 other distinct participants give 0.508 and -0.983, both within tolerance, so the size of the effect here depends on that recording. The criterion takes the stored events, which are kept."))
sub('c034',("nor in any other sample (smallest p 0.16).","nor in any other sample computed here (p from 0.19 to 0.98). The authors' file gives p = 0.16."))
sub('c037',("With the four restored recordings the ranges are exactly those of the paper (202 to 281, 206 to 285, 160 to 291 and 160 to 234), and the 19 folders of 1.0.2 do not reach the lowest counts.",
 "With the three recordings restored from 1.0.0 the ranges are exactly those of the paper (202 to 281, 206 to 285, 160 to 291 and 160 to 234). The 19 folders of 1.0.2 do not reach the lowest counts of the two dual-task conditions (212 against 206 and 168 against 160); in the single-task conditions the lowest counts are the same."))
sub('c043',("and the rewritten step gives the same shares of windows as a line by line port of clean_channels.m.","and on sub-001, the one recording where this was checked, the rewritten step gives the same shares of windows as a line by line port of clean_channels.m."))
sub('c050',("With both clocks corrected, no cluster is significant in the 15 recordings; the smallest p is 0.084, at 6 to 10 Hz and 30 to 46%, and the beta cluster has p = 0.105.",
 "With both clocks corrected, the test on participant means, which decides this claim, finds no significant cluster in the 15 recordings; the smallest p is 0.084, at 6 to 10 Hz and 30 to 46%, and the beta cluster has p = 0.105. The code's test with 38 pairs still finds the beta cluster there (p = 0.014, 20 to 28 Hz, 3 to 15%)."),
 ("With 19 people and corrected clocks a cluster is significant (p = 0.015), but at 6 to 14 Hz and 22 to 45%, not in beta.","With 19 people and corrected clocks a cluster is significant (p = 0.015), but at 6 to 14 Hz and 22 to 45%, not in beta, and there the test with 38 pairs places it at 6 to 12 Hz too (p = 0.005)."),
 ("and with aligned events its place in beta is not robust.","and with aligned events its place in beta depends on the test and the sample."))
sub('c053',("under three of them (1.378, 1.354 and 1.359), which would be partially reproduced, so this outcome depends on the seed. The outcome is the one under the claim's own seed, as the protocol asks. With corrected gait clocks the beta cluster is not significant.",
 "under three of them (1.378, 1.354 and 1.359), which would be partially reproduced, so this outcome depends on the seed. The seed that moves d is that of the channel rejection, which all EEG claims share and which is the seed of `gpm-cz-pattern-all-conditions`; the permutations use this claim's own. The outcome is the one under the first of the five seeds, as the protocol asks. With corrected gait clocks the beta cluster is not significant in the test on participant means."))
sub('c059',("The usual interaction finds none either (p = 0.173).","The usual interaction finds none either in this sample (p = 0.173) or in 19 different people (0.512), but it is significant on the paper's 19 folders (p = 0.04, 26 to 30 Hz, 18 to 40%), and with the released code's settings there (p = 0.001)."))
sub('c065',("With 19 people and the deposited events, or the paper's 19 folders, Cz comes first on both readings.",
 "With 19 people, the deposited events and the settings of the Methods, Cz comes first on both readings. With the released code's settings I1 comes first there (-0.31 against +0.30 dB), and with corrected clocks I2 does, on both readings. On the paper's 19 folders Cz comes first on both readings with either settings."))
sub('c078',("leaving the zapline output unused takes three,","leaving the zapline output unused takes three (that row also has the 2 Hz high-pass before the ICA, which alone leaves the count at two),"))

# pipeline D under this claim's own seed, and at Cz
sub('c100',("with components in order of variance as EEGLAB sorts them.","with components in order of variance as EEGLAB sorts them.\n\nSeeds. The clustering of C uses the seed of `supp-pipeline-comparison`. The one of D is shared by both claims of this section and uses the seed of `supp-dipolar-clustering-similar`. The clustering of D is also run under the seed of `supp-pipeline-comparison` plus 1, the second generator of that claim, and under the four seeds that follow from it."))
sub('c101',('todo = [(p, k) for p in "CD" for k in range(5)]','seeds_["D, own seed"] = "supp-pipeline-comparison"\npools["D, own seed"] = pools["D"]\nsecond = {"C": 0, "D": 0, "D, own seed": 1}                   # a claim\'s second generator adds 1 to its seed\ntodo = [(p, k) for p in seeds_ for k in range(5)]'),
 ('seed_of(seeds_[p], k)) for p, k in todo]','seed_of(seeds_[p], k) + second[p]) for p, k in todo]'))
sub('c103',('def table2(k, low=2, thr="350", call=False):','def table2(k, low=2, thr="350", call=False, d="D"):'),
 ('np.mean(CLUST[p, k]["chan"], 0) for p in "CD"}}','np.mean(CLUST[d if p == "D" else p, k]["chan"], 0) for p in "CD"}}'),
 ('**{f"clustering seed + {1000 * k}": verdict(table2(k)) for k in range(5)}})','**{f"clustering seed + {1000 * k}": verdict(table2(k)) for k in range(5)},\n                    **{f"D under this claim\'s seed, + {1000 * k}": verdict(table2(k, d="D, own seed")) for k in range(5)}})'))
sub('c106',('cz = g.gpm(MAIN["all"]','''print("\\nPipeline D projected back to channel Cz, mean of its participants, the two windows (dB):")
for k in range(5):
    back = g.gpm(np.mean(CLUST["D", k]["chan"], 0).astype(float))[:, CZ][:, band(24, 32)].mean(1)
    print(f"seed + {1000 * k}: {back[25:50].mean():+.3f} and {back[75:95].mean():+.3f}")
cz = g.gpm(MAIN["all"]'''))
sub('c104',("D comes first under three of the five seeds, and under the other two","The first and the last of the five seeds give the same cluster for D, so there are four distinct results. D comes first under three of the five seeds, and under the other two"),
 ("Run that way here, C and D stay close to the data without attenuation (distances 0.40 and 0.98), as their printed columns do, and E comes first.","Run that way here, C stays close to the data without attenuation (distance 0.40), as its printed column does, D moves about as far from them as pipeline A (0.98 against 0.99), and E comes first."))
sub('c107',("The cluster is small and changes with the channel rejection: in the first version of this analysis, with a stricter limit and not run here, it had more components and a weak increase in both windows. At Cz in the main analysis both windows are above 0 (+0.178 and +0.153 dB), where the supplement says the increase is not visible.",
 "The first and the last seed give the same cluster. The cluster is small, about half the size of the paper's. At Cz the main analysis (pipeline E) has both windows above 0 (+0.178 and +0.153 dB), which agrees with the supplement: its section 2.6 says that beta power increases during single support with pipeline E. What it calls not visible at Cz is the pattern of pipeline D (section 3)."))
sub('c108',("Once their clocks are corrected it is no longer significant in the 15 recordings, and in 19 different people the significant cluster then lies at 6 to 14 Hz and 22 to 45% of the cycle, not in beta. The size of the effect is at the edge of the tolerance and passes it under three of five seeds.",
 "Once their clocks are corrected it is no longer significant in the 15 recordings in the test on participant means (p = 0.105 for the beta cluster, 0.084 for the smallest), while the code's test with 38 pairs still finds it (p = 0.014). In 19 different people the significant cluster then lies at 6 to 14 Hz and 22 to 45% of the cycle, not in beta. The size of the effect is at the edge of the tolerance and exceeds its upper limit under three of five seeds."),
 ("and the absence of an interaction does not hold with 19 different people.","and the test that the authors wrote for the interaction becomes significant with 19 different people. That test compares DT even with ST uneven, so this shows no interaction; the usual interaction has p = 0.512 in those people, and is significant only on the paper's 19 folders (p = 0.04)."),
 ("`terrain-cluster-topography` would be, and the d of","`terrain-cluster-topography` would be with the settings of the Methods and the deposited gait events (not with the released code's settings or corrected clocks), and the d of"),
 ("would fall outside its tolerance.\n","would fall outside its tolerance. Without sub-018, whose stored gait events do not give the authors' stride time variability, `stride-variability-terrain` would be reproduced.\n\nWhat stays open. More channels are rejected here than in the paper (3.3 against 2 on average), for a reason not found, and this feeds every EEG result. The IClabel, dipole and clustering steps were not tested against the originals, and the two claims of the supplement rest on clusters of 7 or 8 components where the paper has 14.\n"),
 ("- The gait events of sub-011 are late by 0.6 to 0.9 s,","- The gait events of sub-011 are late by 0.6 to 0.9 s (the same recording in 1.0.0 and 1.0.1, sub-17, has the same events),"),
 ("and its gait events have names that nothing describes.","and its gait events have names that nothing describes. They do not give the stride time variability in the authors' file, as those of all other recordings do."))
json_out=json.dumps(nb,indent=1,ensure_ascii=False)+'\n'
open(P,'w').write(json_out)
E
python3 - <<'E'
import json
r=open('entries/jacobsen-2022-mobile/reproduce_jacobsen_2022_mobile.ipynb').read()
print(json.dumps(json.loads(r),indent=1,ensure_ascii=False)+'\n'==r)
E
python3 $TMPDIR/nbedit.py && git diff --stat && grep -c "—\|\brather\b" entries/jacobsen-2022-mobile/*.ipynb; date -u
```

```
True
 .../reproduce_jacobsen_2022_mobile.ipynb           | 115 ++++++++++++++++-----
 1 file changed, 91 insertions(+), 24 deletions(-)
0
Wed Dec 30 08:17:54 UTC 2026
```

**Agent**

I'll run every cell before the EEG processing as a quick check, then do the full run.

**Agent calls Bash**

```bash
cat > $TMPDIR/part.py <<'E'
import json,sys,os
os.chdir(sys.argv[1]); sys.path.insert(0,sys.argv[1])
import matplotlib; matplotlib.use("Agg")
nb=json.load(open('reproduce_jacobsen_2022_mobile.ipynb')); G={'__name__':'nb'}
show={'c003','c009','c011b','c027','c033'}
import io,contextlib
for c in nb['cells']:
    if c['id']=='c038': break
    if c['cell_type']!='code': continue
    b=io.StringIO()
    with contextlib.redirect_stdout(b): exec(compile(''.join(c['source']),c['id'],'exec'),G)
    if c['id'] in show: print('##',c['id']); print(b.getvalue()[-2600:])
for c in nb['cells']:
    if c['cell_type']=='code': compile(''.join(c['source']),c['id'],'exec')
E
time executed/jacobsen-2022-mobile/.venv/bin/python -I $TMPDIR/part.py $PWD/entries/jacobsen-2022-mobile; ls entries/jacobsen-2022-mobile
```

**Agent calls Bash**

```bash
python3 tools/entry.py all entries/jacobsen-2022-mobile 2>&1 | tail -15; date -u; python3 $TMPDIR/dump.py executed/jacobsen-2022-mobile/reproduce_jacobsen_2022_mobile.ipynb > $TMPDIR/ex2.txt; diff <(grep -v "onnx\|^>>> sub-\|^$" $TMPDIR/ex.txt) <(grep -v "onnx\|^>>> sub-\|^$" $TMPDIR/ex2.txt) | cut -c1-900
```

```
## c003
63 MD5E-s451953592--c5b3dc921a90b.fdt
sub-009     3438.9        67  3438.9    5379        3438.9       240.0   243.6          258.7        218.0               232.2  819 MD5E-s460812064--ddaedbc8406b0.fdt
sub-010     3457.4        67  3457.4    5267        3457.4       240.0   291.1          289.0        248.3               244.2  869 MD5E-s463288384--fd7db5d99e5e6.fdt
sub-011     3459.5        67  3459.5    5122        3459.5       240.0   254.0          272.8        211.4               238.7  879 MD5E-s463571660--926f089ebfd8a.fdt
sub-012     2926.8        67  2926.8    4976        2926.7       240.0   252.3          253.2        211.0               215.8  824 MD5E-s392184768--7547ce9c43ff5.fdt
sub-013     3438.9        67  3438.9    5379        3438.9       240.0   243.6          258.7        218.0               232.2  819 MD5E-s460812064--ddaedbc8406b0.fdt
sub-014     3429.5        67  3429.5    4796        3429.5       240.0   250.1          259.4        212.1               217.2  837 MD5E-s459553804--b7f6817bfb7bd.fdt
sub-015     3366.1        67  3366.1    6669        3366.1       240.0   312.9          329.4        273.9               276.2 1032 MD5E-s451062760--3d1589d15480d.fdt
sub-016     3492.3        67  3492.3    4613        3492.3       240.0   333.7          310.1        237.8               256.5  826 MD5E-s467968736--4246b992b11ce.fdt
sub-017     2730.1        67  2730.1    5904        2730.1       240.0   224.5          323.6        192.8               215.9  842 MD5E-s365831256--747bfe5ccfed2.fdt
sub-018     3260.8        67  3552.8    6111        3260.7       240.0   262.4          264.4        213.6               223.2  800 MD5E-s476070668--06ed653129da4.fdt
sub-019     3554.7        67   810.2    4450        3554.7       240.0   241.4          255.4        202.2               217.6  748 MD5E-s108569620--dd2dbef267de1.fdt

Amplitude, 5 s of standing, SD of the median EEG channel in the file's units (nan where the file ends before it):
su
[... 86 more lines not kept]
```

```
<persisted-output>
Output too large (134.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/fdbb8200-f91d-44ef-9841-ffaa29343688/tool-results/bry0dtg4w.txt

Preview (first 2KB):
Installed kernelspec registry-jacobsen-2022-mobile in executed/jacobsen-2022-mobile/.venv/share/jupyter/kernels/registry-jacobsen-2022-mobile
0 error(s)
pass  reproduce_jacobsen_2022_mobile.ipynb  (2943 s)
Wed Dec 30 09:08:01 UTC 2026
84a85,92
> level = {}
> for s in SUBJECTS:
>     f, start = g.recording(FILES, s, "eeg.fdt"), g.bounds(g.read_events(g.recording(FILES, s, "events.tsv")), "standing")[0]
>     n = 73 if s == "sub-018" else 67                       # the channels the binary really holds, see below
>     a = int((start + 60) * 500) * n * 4
>     level[s] = np.median(np.frombuffer(g.get(f["urls"][0], a, a + 2500 * n * 4), "<f4").reshape(-1, n)[:, :64].std(0)) if a + 2500 * n * 4 <= f["size"] else np.nan
> print("\nAmplitude, 5 s of standing, SD of the median EEG channel in the file's units (nan where the file ends before it):")
> print(" ".join(f"{s} {v:.1f}" for s, v in level.items()))
116a125,127
> >>> 
> Amplitude, 5 s of standing, SD of the median EEG channel in the file's units (nan where the file ends before it):
[... 10 more lines not kept]
```

**Agent**

The full run passes in 49 min. Now I compare its outputs with the previous run, numbers only.

**Agent calls Bash**

```bash
cat > $TMPDIR/cmp.py <<'E'
import json,sys,difflib,re
def outs(p):
    d={}
    for c in json.load(open(p))['cells']:
        t=''.join(''.join(o.get('text',[])) for o in c.get('outputs',[]))
        d[c['id']]=[l for l in t.split('\n') if l.strip() and 'onnx' not in l]
    return d
b=outs('executed/jacobsen-2022-mobile/reproduce_jacobsen_2022_mobile.ipynb')
old={}
cur=None
for l in open(sys.argv[1]):
    m=re.match(r'##### \[\d+\] (\w+) id=(\w+)',l)
    if m: cur=m[2]; old[cur]=[]; on=False; continue
    if l.startswith('>>>'): on=True; l=l[4:]
    if on and l.strip() and 'onnx' not in l: old[cur].append(l.rstrip('\n'))
for k,v in b.items():
    if k in('c039',): continue
    x=[l.rstrip() for l in old.get(k,[]) if not l.startswith('<Figure')]; y=[l.rstrip() for l in v]
    x=[l.lstrip() for l in x]; y=[l.lstrip() for l in y]
    df=[l for l in difflib.unified_diff(x,y,lineterm='',n=0) if l[:3] not in('---','+++') and l[:2]!='@@']
    if df: print('##',k); print('\n'.join(s[:330] for s in df))
E
python3 $TMPDIR/cmp.py $TMPDIR/ex.txt; grep -o "sub-0[0-9*]* [0-9]* s$" $TMPDIR/ex2.txt | tr '\n' ' '
```

```
<persisted-output>
Output too large (93.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/fdbb8200-f91d-44ef-9841-ffaa29343688/tool-results/bh9u6r3qv.txt

Preview (first 2KB):
## c003
+Amplitude, 5 s of standing, SD of the median EEG channel in the file's units (nan where the file ends before it):
+sub-001 11.7 sub-002 21.4 sub-003 25.7 sub-004 16.4 sub-005 11.2 sub-006 22.2 sub-007 11.2 sub-008 22.2 sub-009 13.7 sub-010 15.2 sub-011 53.5 sub-012 16.8 sub-013 13.7 sub-014 22.3 sub-015 17.4 sub-016 13.9 sub-017 19.0 sub-018 14.0 sub-019 nan
## c009
+The same EEG binaries in the earlier snapshots:
+1.0.0 {'sub-011': ['sub-17'], 'sub-017': []} ; events file of sub-17 as in 1.0.0: True
+1.0.1 {'sub-011': ['sub-17'], 'sub-017': []} ; events file of sub-17 as in 1.0.0: True
## c011b
+Largest difference in variability from the authors' file over the four conditions, in % points: {'sub-018': 1.449, 'sub-016': 0.058, 'sub-008': 0.019, 'sub-019': 0.009} ; all others at most 0.008
+sub-018, variability (%) from each of its stored series of events, and in the authors' file:
+ST even  DT even  ST uneven  DT uneven
+IC_Right          4.61     2.58       3.16       2.83
+IC_Left           4.25     2.60       4.17       3.73
+RightStep         4.62     2.57       3.86       2.61
+LeftStep          4.27     2.82       2.72       2.48
+authors' file     4.26     2.67       4.61       3.89
[... 11 more lines not kept]
```

**Agent**

The EEG numbers also moved, though nothing upstream of them changed. I'll see how much.

**Agent calls Bash**

```bash
python3 $TMPDIR/cmp.py $TMPDIR/ex.txt > $TMPDIR/cmp.txt; grep "^##" $TMPDIR/cmp.txt | tr '\n' ' '; awk '/^## /{k=$2} k=="c040"||k=="c042"||k=="c046"{print}' $TMPDIR/cmp.txt | cut -c1-230 | head -90
```

```
## c003 ## c009 ## c011b ## c027 ## c040 ## c042 ## c046 ## c049 ## c052 ## c055 ## c058 ## c061 ## c064 ## c067 ## c071 ## c074 ## c077 ## c080 ## c083 ## c086 ## c089 ## c092 ## c095 ## c098 ## c101 ## c103 ## c106 ## c109 ## c040
-sub-001                 3  [3, 3, 2, 2, 2]               Fz FC1 PO8  60       2           13             5       1473/1798        0.83          744   746
-sub-002                 1  [1, 2, 1, 1, 1]                      TP9  62       2           11             0       1593/1916        0.61          866   870
+sub-001                 3  [3, 3, 2, 2, 2]               Fz FC1 PO8  60       2           14             4       1484/1798        0.83          744   746
+sub-002                 1  [1, 2, 1, 1, 1]                      TP9  62       2           12             0       1593/1916        0.61          866   870
-sub-004                 2  [2, 2, 3, 2, 2]                    T7 T8  61       2           17             1       1420/1883        0.56          774   827
-sub-007                 2  [2, 2, 3, 4, 2]                   Fz TP7  61       2           10             5       1579/1994        0.75          879   879
+sub-004                 2  [2, 2, 3, 2, 2]                    T7 T8  61       2           18             1       1417/1883        0.56          774   827
+sub-007                 2  [2, 2, 3, 4, 2]                   Fz TP7  61       2           10             5       1577/1994        0.75          879   879
-sub-011                 2  [2, 2, 1, 2, 2]                   Fz FC2  61       2           10             2       1564/1965        0.84          868   875
-sub-012                 2  [2, 2, 1, 2, 2]                    Fz I2  61       2           11             7       1583/1954        0.86          819   820
-sub-013                 1  [1, 1, 0, 1, 0]                       Fz  62       2           14             4       1615/1938        0.81          813   815
+sub-011                 2  [2, 2, 1, 2, 2]                   
[... 77 more lines not kept]
```

**Agent calls Bash**

```bash
awk '/^## /{k=$2} k=="c049"||k=="c052"||k=="c055"||k=="c058"||k=="c101"||k=="c103"||k=="c106"{print}' $TMPDIR/cmp.txt | cut -c1-250 | grep -v "^-"
```

```
## c049
+main, 15 distinct                  0.011  20-28 Hz, 4-16%  169.638                    1       0.006      reproduced           0.001              0.001   20-30 Hz, 3-17%
+raw threshold 600                  0.011  20-28 Hz, 4-16%  169.638                    1       0.006      reproduced           0.001              0.001   20-30 Hz, 3-17%
+gait clocks corrected              0.088  6-10 Hz, 30-46%  112.818                    0       0.044  not_reproduced           0.013              0.007   20-28 Hz, 3-15%
+without sub-011, sub-017           0.032  20-28 Hz, 4-15%  131.765                    1       0.016      reproduced           0.004              0.002   20-28 Hz, 3-15%
+ICA high-pass 2 Hz                 0.005  20-30 Hz, 3-16%  176.536                    1       0.002      reproduced           0.001              0.001   20-30 Hz, 3-17%
+2 Hz, no zapline                   0.006  20-28 Hz, 3-17%  175.705                    1       0.003      reproduced           0.002              0.001   20-30 Hz, 3-17%
+released code                      0.018  20-30 Hz, 4-16%  151.992                    1       0.009      reproduced           0.002              0.001   20-30 Hz, 3-16%
+19 restored                        0.027  22-30 Hz, 5-16%  147.953                    2       0.014      reproduced           0.004              0.002   20-30 Hz, 4-16%
+19 restored, clocks corrected      0.012  6-14 Hz, 22-45%  164.214                    1       0.006      reproduced           0.005              0.002   6-12 Hz, 21-46%
+19 restored, released code         0.017  22-30 Hz, 5-17%  151.284                    2       0.008      reproduced           0.004              0.002   22-30 Hz, 4-16%
+paper's 19 folders                 0.033  22-26 Hz, 4-16%  113.535                    1       0.016      reproduced           0.007              0.004  22-28 Hz, 69-97%
+19 folders, released code          0.036  22-28 Hz, 5-16%  111.271                    1       0.018      reproduced      
[... 140 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 388,442p entries/jacobsen-2022-mobile/gaiteeg.py; sed -n 209,234p entries/jacobsen-2022-mobile/gaiteeg.py; sed -n 513,655p entries/jacobsen-2022-mobile/gaiteeg.py; lscpu | grep "Model name\|Flags" | cut -c1-400; grep -n -i "determin\|varies between\|CPU\|machine" transcripts/jacobsen-2022-mobile/author*.md | head -20
```

```
def decompose(x, n_comp, passband, labels, start=None):
    """ICA on clean 1-s epochs of a high-passed copy; returns unmixing, maps and IClabel output.
    `start` is an unmixing matrix to begin from, which saves iterations; without it the ICA begins
    at the whitened axes, so nothing here is random."""
    import mne
    from picard import picard
    mne.set_log_level("ERROR")
    h = highpass(x, passband)
    n_ep = h.shape[1] // FS
    e = h[:, :n_ep * FS].reshape(len(h), n_ep, FS)
    e = e[:, (np.abs(e) <= 350).all(axis=(0, 2))]
    local = np.array([joint_probability(c) for c in e])
    glob = joint_probability(e.transpose(1, 0, 2).reshape(e.shape[1], -1))
    ok = (np.abs(local) <= 3).all(0) & (np.abs(glob) <= 3)
    train = e[:, ok].reshape(len(x), -1).astype(float)
    del h, e
    train -= train.mean(1, keepdims=True)
    d, v = np.linalg.eigh(train @ train.T / train.shape[1])
    d, v = d[::-1][:n_comp], v[:, ::-1][:, :n_comp]
    white, back = (v / np.sqrt(d)).T, v * np.sqrt(d)
[... 210 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/blas.py <<'E'
import sys,os,time
sys.path.insert(0,sys.argv[1]); which=sys.argv[2]; sys.argv[3:]
import numpy as np, hashlib, gaiteeg as g, zlib
from scipy import signal
from threadpoolctl import threadpool_limits, threadpool_info
import numexpr; numexpr.set_num_threads(1)
h=lambda a: hashlib.md5(np.ascontiguousarray(a).tobytes()).hexdigest()[:8]
with threadpool_limits(1):
    t=time.time()
    F,E=g.list_files("1.0.2"),g.list_files("1.0.0")
    job=g.make_jobs(F,E,[],{"sub-006*":"sub-08"},[zlib.crc32(b"jacobsen-2022-mobile/gpm-cz-pattern-all-conditions")])["sub-006*"]
    ev=job["events"]; stand=g.bounds(ev,"standing"); t0=ev.onset[ev["name"]=="start_restEEG"].iloc[0]-60
    x=g.load_eeg(job["fdt"],job["n_chan"],t0,min(ev.onset.max(),job["duration"]-.1)); s=[h(x)]
    x=signal.resample_poly(x-x[:,:1],1,2,axis=1).astype(np.float32); s.append(h(x)); x=g.fir(g.highpass(x,.2),56,67.5,"low"); s.append(h(x))
    bad=g.bad_channels(x,job["pos"],np.random.default_rng(job["seeds"][0]))[0]
    a,b=(int((v-t0)*250) for v in stand)
    y,ch=g.asr(x[~bad],x[~bad][:,a:b]); s.append(h(y))
    print(which,sorted({(i["internal_api"],i.get("architecture")) for i in threadpool_info()}),"bad",int(bad.sum()),"asr changed",round(float(ch),4),s,round(time.time()-t),"s",flush=True)
E
PY=executed/jacobsen-2022-mobile/.venv/bin/python; D=$PWD/entries/jacobsen-2022-mobile
run(){ env $2 $PY -I $TMPDIR/blas.py $D "$1" 2>&1 | grep -v onnx; }
run default A=1 & run haswell OPENBLAS_CORETYPE=Haswell & run default2 A=1 & wait
run sandy OPENBLAS_CORETYPE=Sandybridge & run nehalem OPENBLAS_CORETYPE=Nehalem & run npyoff "NPY_DISABLE_CPU_FEATURES=X86_V3" & wait; date -u
sed -n 289,345p entries/jacobsen-2022-mobile/gaiteeg.py; $PY -c "
import numpy; numpy.show_config(); import numpy._core._multiarray_umath as m; print(m.__cpu_baseline__,m.__cpu_dispatch__)" | tail -40
```

```
default2 [('openblas', 'Haswell')] bad 2 asr changed 0.4745 ['050deac4', 'c24dde18', 'c2d00c93', '7b8f33aa'] 27 s
haswell [('openblas', 'Haswell')] bad 2 asr changed 0.4745 ['050deac4', 'c24dde18', 'c2d00c93', '7b8f33aa'] 31 s
default [('openblas', 'Haswell')] bad 2 asr changed 0.4745 ['050deac4', 'c24dde18', 'c2d00c93', '7b8f33aa'] 33 s
sandy [('openblas', 'Sandybridge')] bad 2 asr changed 0.3488 ['050deac4', 'c24dde18', 'c2d00c93', '23b31eec'] 29 s
npyoff [('openblas', 'Haswell')] bad 2 asr changed 0.4745 ['050deac4', 'c24dde18', 'c2d00c93', '7b8f33aa'] 33 s
nehalem [('openblas', 'Nehalem')] bad 2 asr changed 0.3387 ['050deac4', 'c24dde18', 'c2d00c93', '7a03434f'] 35 s
Wed Dec 30 09:10:00 UTC 2026
def asr(x, calibration, cutoff=20):
    """Artifact subspace reconstruction (clean_asr 2.3), calibrated on the standing baseline."""
    from asrpy import asr_calibrate
    from asrpy.asr import yulewalk_filter
    m, t = asr_calibrate(calibration.astype(float), FS, cutoff=cutoff)
    c, n = x.shape
    win, look, step = FS // 2, FS // 4, FS // 4
    ext = np.concatenate([x, 2 * x[:, -1:] - x[:, -2:-2 - look:-1]], axis=1).astype(float)
    filtered = yulewalk_filter(ext, FS)[0]
    out, floor = x.copy(), np.arange(c) + 1 < c - round(0.66 * c)
    last, last_trivial, begin, changed = np.eye(c), True, 0, 0
    for end in range(step, n + step, step):
        end = min(end, n)
[... 86 more lines not kept]
```

**Agent calls Bash**

```bash
awk '/^## /{k=$2} k=="c040"||k=="c042"||k=="c061"||k=="c064"||k=="c067"||k=="c071"||k=="c074"{print}' $TMPDIR/cmp.txt | grep "^[+#]" | grep -v "^+sub-0" | cut -c1-330; python3 $TMPDIR/dump.py executed/jacobsen-2022-mobile/reproduce_jacobsen_2022_mobile.ipynb | awk '/^##### /{k=$3} k=="id=c042"' | tail -14 | cut -c1-500
```

```
## c040
## c042
+300, 1 s each side (code)              3.3     57.5  199.1   216.2   234.3     175.0     171.0              6.0
+19 restored 350 (Methods)                          3.3     57.6  200.5   216.6   232.0     179.4     173.9              6.0
+300, 1 s each side (code)              3.3     57.6  189.5   207.4   222.4     166.3     161.9              6.0
+300, 1 s each side (code)              3.2     57.7  196.1   210.7   230.5     178.6     164.7              6.0
## c061
+main, 15 distinct              0.330 0.441         11  0.54 1.11  0.405 0.459         10  0.91 1.02  0.278 0.307        11  0.44 0.62  reproduced
+raw threshold 600              0.330 0.441         11  0.54 1.11  0.405 0.459         10  0.91 1.02  0.278 0.307        11  0.44 0.62  reproduced
+gait clocks corrected          0.341 0.469         12  0.65 1.30  0.416 0.467          9  1.00 1.16  0.294 0.325        11  0.61 0.78  reproduced
+without sub-011, sub-017       0.352 0.475         10  0.68 1.30  0.438 0.482          8  1.07 1.17  0.281 0.317        10  0.55 0.72  reproduced
+ICA high-pass 2 Hz             0.328 0.439         11  0.53 1.11  0.404 0.461         10  0.90 1.02  0.279 0.309        11  0.44 0.62  reproduced
+2 Hz, no zapline               0.327 0.440         11  0.53 1.11  0.404 0.459         10  0.90 1.02  0.280 0.309        11  0.44 0.62  reproduced
+released code                  0.329 0.445         11  0.54 1.12  0.404 0.456         10  0.90 1.01  0.281 0.313        11  0.44 0.62  reproduced
+19 restored                    0.317 0.428         14  0.53 1.08  0.377 0.429         12  0.77 0.96  0.282 0.305        14  0.44 0.63  reproduced
+19 restored, clocks corrected  0.326 0.450         15  0.62 1.23  0.386 0.436         11  0.83 1.10  0.294 0.319        14  0.59 0.75  reproduced
+19 restored, released code     0.320 0.437         15  0.55 1.03  0.380 0.440         13  0.76 0.97  0.284 0.317        15  0.43 0.64  reproduced
+paper's 19 folders             0.318 0.46
[... 72 more lines not kept]
```

**Agent calls Bash**

```bash
awk '/^## /{k=$2} k>="c077"&&k<="c098"{print}' $TMPDIR/cmp.txt | grep "^[+#]" | cut -c1-330; for i in 16 19 22 25 28 31 34 37 43 47 50 53 56 59 62 65 68 72 75 78 81 84 87 90 93 96 99; do awk -v k="id=c0$i" '/^##### /{q=$4} q==k' $TMPDIR/ex.txt | grep "Result" ; done | tail -14
```

```
## c077
+main, 15 distinct                        +0.87 +0.53 -0.50 -0.06         +0.54 -0.82 +0.38 +0.39              (2, 2)        0.802        not_reproduced
+raw threshold 600                        +0.94 +0.57 -0.41 +0.03         +0.54 -0.82 +0.38 +0.39              (2, 1)        0.815        not_reproduced
+without sub-011, sub-017                 +0.98 +0.54 -0.56 -0.12         +0.61 -0.76 +0.33 +0.34              (2, 2)        0.777        not_reproduced
+ICA high-pass 2 Hz                       +0.87 +0.53 -0.50 -0.06         +0.51 -0.87 +0.40 +0.41              (2, 2)        0.807        not_reproduced
+2 Hz, no zapline                         +0.87 +0.53 -0.50 -0.06         +0.60 -0.52 -1.74 -1.33              (3, 3)        0.931        not_reproduced
+released code                            +0.12 -0.25 -1.22 -0.78         +0.18 -0.59 -1.64 -1.23              (4, 4)        0.976  partially_reproduced
+19 restored                              +0.84 +0.57 -0.24 +0.20         +0.44 -0.98 +0.52 +0.53              (2, 1)        0.758        not_reproduced
+19 restored, clocks corrected            +0.84 +0.57 -0.25 +0.19         +0.45 -0.97 +0.52 +0.52              (2, 1)        0.757        not_reproduced
+19 restored, released code               +0.18 -0.10 -0.85 -0.41         -0.33 -0.73 -1.55 -1.14              (5, 5)        0.993  partially_reproduced
+paper's 19 folders                       +0.81 +0.63 -0.27 +0.15         +0.47 -0.72 +0.34 +0.35              (2, 1)        0.821        not_reproduced
+19 folders, released code                -0.04 -0.24 -1.07 -0.66         +0.01 -0.53 -1.52 -1.13              (5, 5)        0.979  partially_reproduced
+seed + 0               +0.87 +0.53 -0.50 -0.06         +0.54 -0.82 +0.38 +0.39              (2, 2)        0.802  not_reproduced
+seed + 1000            +0.94 +0.52 -0.22 +0.18         +0.58 -0.85 +0.41 +0.42              (2, 1)        0.822  not_reproduced
+seed + 2000            +1.00 +0.53 -0.22 +0.19    
[... 100 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/dump.py executed/jacobsen-2022-mobile/reproduce_jacobsen_2022_mobile.ipynb > $TMPDIR/ex2.txt; for k in c080 c086 c089 c092 c098 c106; do echo "== $k"; awk -v k="id=$k" '/^##### /{q=$4} q==k' $TMPDIR/ex2.txt | grep -E "^(>>>)? *(main, 15|2 Hz, no|19 restored, rel|19 folders, rel|released|seed)|participants" | cut -c1-260; done; grep -A9 "^19 folders, released code$\|^19 restored, released code$" $TMPDIR/ex2.txt | head -20
F="AVX512F AVX512CD AVX512_SKX AVX512_CLX AVX512_CNL AVX512_ICL AVX512_SPR"; NPY_DISABLE_CPU_FEATURES="$F" executed/jacobsen-2022-mobile/.venv/bin/python -c "
import numpy as np; print('ok',np.__version__)"; executed/jacobsen-2022-mobile/.venv/bin/python -W error -c "
import os; os.environ['NPY_DISABLE_CPU_FEATURES']='$F'; os.environ['OPENBLAS_CORETYPE']='Haswell'
import numpy as np, scipy.linalg; from threadpoolctl import threadpool_info; print({i.get('architecture') for i in threadpool_info()})"; sed -n 1,38p entries/jacobsen-2022-mobile/gaiteeg.py
```

```
== c080
main, 15 distinct                     2.02 0.43         0.84 0.08          15          15  reproduced
2 Hz, no zapline                      2.02 0.46         0.84 0.08          15          15  reproduced
released code                         1.30 0.36         0.86 0.08          13          15  reproduced
19 restored, released code            1.47 0.20         0.86 0.06          17          18  reproduced
19 folders, released code             1.28 0.33         0.90 0.07          16          19  reproduced
seed + 0            2.02 0.43         0.84 0.08          15          15  reproduced
seed + 1000         2.06 0.43         0.84 0.09          15          15  reproduced
seed + 2000         2.09 0.46         0.85 0.10          15          15  reproduced
seed + 3000         2.05 0.46         0.84 0.09          15          15  reproduced
seed + 4000         2.02 0.43         0.84 0.08          15          15  reproduced
== c086
main, 15 distinct               temp 133 occi 154 pari 99 fron 77 pref 119 cent 68 limb 145  temp 25 occi 35 pari 27 fron 19 pref 20 cent 27 limb 43  partially_reproduced
2 Hz, no zapline                temp 133 occi 154 pari 99 fron 77 pref 119 cent 68 limb 145  temp 31 occi 44 pari 46 fron 21 pref 15 cent 41 limb 35            reproduced
released code                  temp 134 occi 157 pari 100 fron 76 pref 118 cent 67 limb 147  temp 31 occi 44 pari 45 fron 21 pref 15 cent 40 limb 34            reproduced
19 restored, released code     temp 134 occi 177 pari 105 fron 87 pref 130 cent 81 limb 159  temp 29 occi 42 pari 47 fron 20 pref 13 cent 36 limb 38            reproduced
19 folders, released code       temp 125 occi 141 pari 97 fron 69 pref 100 cent 68 limb 126  temp 28 occi 41 pari 43 fron 18 pref 11 cent 39 limb 28            reproduced
seed + 0     temp 133 occi 154 pari 99 fron 77 pref 119 cent 68 limb 145  temp 25 occi 35 pari 27 fron 19 pref 20 cent 27 limb 43  partially_reproduced
seed + 1000  temp 133 occi 154 pari 94 fron 77 
[... 104 more lines not kept]
```

**Agent**

The kernel pin works. Now I rewrite the conclusions with this run's numbers. The pipeline comparison will use its own claim seed for D, the rule I set before seeing the result.

**Agent calls Bash**

```bash
sed '/^# amplitudes/,/^json_out/d; /^open(P/d' $TMPDIR/nbedit.py > $TMPDIR/nbedit2.py; cat >> $TMPDIR/nbedit2.py <<'E'
def res(i,t):
    s=''.join(C[i]['source']); assert s.startswith('**Result'),i
    C[i]['source']=t.splitlines(keepends=True)
sub('c001',("import json\nimport time","import json\nimport os\nimport time"),
 ("import matplotlib.pyplot as plt\nimport numpy as np","# One set of linear-algebra routines on every x86 processor, chosen before numpy loads (see EEG processing).\nos.environ[\"OPENBLAS_CORETYPE\"] = \"Haswell\"\nos.environ[\"NPY_DISABLE_CPU_FEATURES\"] = \"AVX512F AVX512CD AVX512_SKX AVX512_CLX AVX512_CNL AVX512_ICL AVX512_SPR\"\nimport matplotlib.pyplot as plt\nimport numpy as np"),
 ("from scipy import stats\n","from scipy import stats\nfrom threadpoolctl import threadpool_info\n"),
 ('{g.EARLIER}: {len(EARLIER)} files")','{g.EARLIER}: {len(EARLIER)} files; OpenBLAS kernels: {sorted({i[\'architecture\'] for i in threadpool_info() if \'architecture\' in i})}")'))
sub('c038',("Permutations and k-means use the seed of their own claim.","Permutations and k-means use the seed of their own claim.\n\nThe chain also amplifies rounding. OpenBLAS picks other routines on other processors, the last digits then differ, and the thresholds of ASR, the stopping point of the ICA and k-means turn that into small differences in the results. The first cell therefore fixes the routines. Without that, runs of the same code on two processors differed (not run here), about as much as two seeds do. Results near a limit should be read with that in mind."))
sub('c028',("give 0.508 and -0.983","give 0.508 and -0.982"))
res('c050',"""**Result: reproduced.** One cluster is significant, p = 0.011, at 20 to 28 Hz and 4 to 16% of the gait cycle. All five seeds agree (p from 0.007 to 0.029), and so does the code's test with pairs of both tasks (p = 0.001). The result is fragile, because the gait events of sub-011 and sub-017 are not aligned with their EEG. With both clocks corrected, the test on participant means, which decides this claim, finds no significant cluster in the 15 recordings; the smallest p is 0.088, at 6 to 10 Hz and 30 to 46%, and the beta cluster has p = 0.109. Correcting sub-011 alone gives p = 0.063. The code's test with 38 pairs still finds the beta cluster with both clocks corrected (p = 0.013, 20 to 28 Hz, 3 to 15%). The two recordings do not create the effect, as it is still there without them (p = 0.032) and without any single recording (p at most 0.023), always in beta. With 19 people and corrected clocks a cluster is significant (p = 0.012), but at 6 to 14 Hz and 22 to 45%, not in beta, and there the test with 38 pairs places it at 6 to 12 Hz too (p = 0.005). So a terrain effect is found with the deposited events, and with aligned events its place in beta depends on the test and the sample. The authors' plotting code compares the p of one tail with 0.05, which is a two-sided level of 0.10. By that rule the main result stands (0.006), and the test with corrected clocks is significant too (0.044), at 6 to 10 Hz.""")
res('c053',"""**Result: reproduced.** The cluster lies at a mean of 24.1 Hz and 9.6% of the cycle. Its mean GPM is -0.05 dB on even and -0.39 dB on uneven terrain, and d is 1.328 (paper 1.22, tolerance 1.098 to 1.342), with 13 of 15 participants in the same direction. The value of d is at the edge of the tolerance. The placement and signs hold under all five seeds. d is 1.328, 1.308, 1.332, 1.262 and 1.342, and the last is just over the limit, which would be partially reproduced, so this outcome depends on the seed. The seed that moves d is that of the channel rejection, which all EEG claims share and which is the seed of `gpm-cz-pattern-all-conditions`; the permutations use this claim's own. The outcome is the one under the first of the five seeds, as the protocol asks. With corrected gait clocks the beta cluster is not significant in the test on participant means.""")
res('c056',"""**Result: reproduced.** No cluster is significant (smallest p 0.115), under all five seeds (0.092 to 0.203). The absence is not firm. A cluster at 18 to 26 Hz and about 70 to 80% of the cycle recurs in most variants. It is significant in five of twelve: without the zapline step (p = 0.031), with the released code's settings (p = 0.009), on the paper's 19 folders (p = 0.028), with both together (p = 0.008), and in 19 different people with the released code's settings (p = 0.026). It is so too in the main sample by the code's test with 38 pairs (p = 0.034). The authors' own settings on their own folders therefore find a task effect here, where the paper reports none. In 19 different people with the settings of the Methods the test finds none (p = 0.212, and 0.282 with corrected clocks). By the code's rule for p, which takes one tail, the main test stays above 0.05 (0.058), and one of the five seeds falls below it (0.046).""")
res('c059',"""**Result: reproduced.** The test as written finds no significant cluster (smallest p 0.273; 0.259 to 0.381 under five seeds). The usual interaction finds none either in this sample (p = 0.315) or in 19 different people (0.54), but it is significant on the paper's 19 folders (p = 0.042, 26 to 30 Hz, 18 to 40%), and with the released code's settings there (p = 0.001). With 19 different people the test as written is significant (p = 0.023, 14 to 20 Hz), and it stays so with corrected clocks (0.016) and with the released code's settings (0.015). On the paper's 19 folders it is significant with the settings of the Methods (p = 0.045) and not with those of the code (0.081). So with either sample of 19 the claim would not be reproduced. By the code's rule for p, which takes one tail, the main test has 0.137. As the claims file explains, the test as written is the difference between DT even and ST uneven, so a significant result there is no interaction.""")
sub('c062',("from 0.278 to 0.308 dB","from 0.278 to 0.307 dB"),("(p = 0.277 and 0.169)","(p = 0.277 and 0.188)"),("(0.329 to 0.441 dB","(0.330 to 0.441 dB"))
res('c065',"""**Result: not reproduced.** The largest absolute difference is at I1, at the back of the neck (-0.38 dB), under all five seeds, and Cz comes second (+0.34 dB), or third under one seed. The outcome turns on taking the difference without its sign, as the criterion does; the paper does not say which it means. On the signed reading, where the effect is less power on uneven terrain, Cz is the largest in the main analysis and under all five seeds, with C1, FC1 and C2 next, and the claim would be reproduced. The difference at I1 has the opposite sign, which fits muscle activity left over the neck. With 19 people and the deposited events Cz comes first on both readings, with the released code's settings by only 0.01 dB (+0.29 against -0.28 at I1). With 19 people and corrected clocks I2 comes first on both readings, and the claim would not be reproduced. On the paper's 19 folders Cz comes first on both readings with either settings. So the miss is narrow, and it depends on the sample, the gait clocks and the reading.""")
sub('c068',("(ratio 0.893)","(ratio 0.899)"),("(0.865 to 0.893)","(0.844 to 0.899)"),("(ratio 1.106,","(ratio 1.103,"))
sub('c072',("D in 12 and E in 12","D in 12 and E in 11"))
sub('c075',("its median is 2.115","its median is 2.117"),("without F it is 1.112","without F it is 1.106"))
sub('c078',("correlate at 0.801","correlate at 0.802"))
sub('c084',("the lateral mean is -0.053 dB","the lateral mean is -0.056 dB"),("though CPz (-0.84)","though CPz (-0.85)"),("just above 0 (0.067)","just above 0 (0.068)"),
 ("All four parts hold with the released code's settings, on the 15 recordings and on 19 different people, but not on the paper's 19 folders (lateral mean 0.019).","All four parts hold with the released code's settings on 19 different people, but not on the 15 recordings (lateral mean 0.000) or the paper's 19 folders (0.019)."))
sub('c087',("are highest (42)","are highest (43)"),("on 15 recordings and, with the released code's settings, on the paper's 19 folders.","on 15 recordings and, with the released code's settings, in all three samples."))
sub('c100',"Seeds. The clustering of C uses".join(["",""]) and ("Seeds. The clustering of C uses the seed of `supp-pipeline-comparison`. The one of D is shared by both claims of this section and uses the seed of `supp-dipolar-clustering-similar`. The clustering of D is also run under the seed of `supp-pipeline-comparison` plus 1, the second generator of that claim, and under the four seeds that follow from it.",
 "Seeds. For `supp-pipeline-comparison`, the clustering of C uses the seed of that claim and the one of D the seed plus 1, as its second generator. For `supp-dipolar-clustering-similar` the clustering of D is run under the seed of that claim. The comparison is shown with that clustering of D too, which an earlier version of this notebook used for both claims. The variant with the script's call uses it as well."))
sub('c103',('call=False, d="D"):','call=False, d="D, own seed"):'),
 ('"C and D by the authors\' call": verdict(table2(0, call=True))','"C and D by the authors\' call": verdict(table2(0, call=True))'),
 ('**{f"D under this claim\'s seed, + {1000 * k}": verdict(table2(k, d="D, own seed")) for k in range(5)}','**{f"D as in the next claim, seed + {1000 * k}": verdict(table2(k, d="D")) for k in range(5)}'))
res('c104',"""**Result: not reproduced.** Pipeline D, not E, changes the footprint most, under both readings: distances of 3.85 for D, 2.54 for E, 1.97 for C, 0.97 for A and 0.58 for B. Of the 10 expected values, 4 are within tolerance. The order depends on the random clustering. D comes first on both readings under four of the five seeds, and under the other E comes first by the fall of the sum (4.14 against 4.01), which would be partially reproduced. With the clustering of D from the next claim, D comes first on both readings under two of five seeds, and under the first and the other two E comes first by the fall of the sum. By the distance D comes before E in all ten. The paper's order may come from a fault in its code. The script for C and D (task_gaitERSP_cluster.m) calls pop_subcomp with the positions 1 to n of the n components in the best cluster, so it removes the first n components and does not keep the cluster. Run that way here, C and D stay much closer to the data without attenuation than E (distances 1.06 and 0.39 against 2.54), and E comes first. This analysis follows the supplement's text. E does reduce the footprint more than the two pipelines that reject components, A and B. With the released code's settings the paper's 19 folders match all five printed values without attenuation (0.98, 1.93, 1.57, 1.00, 1.83) and two of the five for E, while 19 different people match three and all five. So the printed values fit those settings, and they do not settle which sample gave them.""")
res('c107',"""**Result: partially reproduced.** This is the outcome that the second verification round agreed with, and a change to reproduced is proposed. The criterion asks for a mean above 0 at 24 to 32 Hz in both windows. In this run, under the claim's own seed, the best cluster meets it, but barely: +0.009 dB in the first window (3 of 7 components above 0) and +0.030 dB in the second (4 of 7). Under the other four seeds the first window is below 0 (-0.031 to -0.077 dB) and the second above it (+0.061 to +0.076 dB), which is partially reproduced. The run that was verified, made without fixed linear-algebra routines and not run here, had only the second window above 0 under the claim's seed. So by the protocol's rule for seeds the outcome would now be reproduced, while most draws support partially reproduced. The cluster has 7 components from 7 participants, a mean residual variance of 4% and lies 15.5 mm from the region of interest (paper: 14 from 12, 7.1%, 19.4 mm). Projected back to Cz, pipeline D gives the same small values (+0.009 and +0.030 dB), as each participant has one component in this cluster; the supplement (section 3) says that the pattern of pipeline D is not visible at Cz. The main analysis (pipeline E) has both windows above 0 at Cz (+0.179 and +0.152 dB), which agrees with the supplement: its section 2.6 says that beta power increases during single support with pipeline E.""")
sub('c108',("(p = 0.105 for the beta cluster, 0.084 for the smallest), while the code's test with 38 pairs still finds it (p = 0.014)","(p = 0.109 for the beta cluster, 0.088 for the smallest), while the code's test with 38 pairs still finds it (p = 0.013)"),
 ("exceeds its upper limit under three of five seeds","just exceeds its upper limit under one of five seeds"),
 ("and the test that the authors wrote for the interaction becomes significant with 19 different people. That test compares DT even with ST uneven, so this shows no interaction; the usual interaction has p = 0.512 in those people, and is significant only on the paper's 19 folders (p = 0.04).",
  "and the test that the authors wrote for the interaction becomes significant with 19 different people and on the paper's 19 folders. That test compares DT even with ST uneven, so this shows no interaction; the usual interaction has p = 0.54 in 19 different people, and is significant only on the paper's 19 folders (p = 0.042)."),
 ("`terrain-cluster-topography` would be with the settings of the Methods and the deposited gait events (not with the released code's settings or corrected clocks), and","`terrain-cluster-topography` would be with the deposited gait events (not with corrected clocks), and"),
 ("Clustering dipolar components gives a similar beta increase | Partially reproduced (differs between seeds) |","Clustering dipolar components gives a similar beta increase | Partially reproduced (differs between seeds; reproduced is proposed) |"),
 ("rest on clusters of 7 or 8 components where the paper has 14.","rest on small random clusters (7 to 12 components for pipeline D, where the paper has 14), so their outcomes are the least certain. Fixing the linear-algebra routines makes runs repeat, but the values near a limit remain sensitive to small changes in the processing."))
json_out=json.dumps(nb,indent=1,ensure_ascii=False)+'\n'
open(P,'w').write(json_out)
E
sed -i 's/^sub(.c100.,"Seeds.*and (/sub("c100",(/' $TMPDIR/nbedit2.py
cp entries/jacobsen-2022-mobile/reproduce_jacobsen_2022_mobile.ipynb $TMPDIR/nb_bak.ipynb
python3 $TMPDIR/nbedit2.py && grep -c "—\|\brather\b" entries/jacobsen-2022-mobile/*.ipynb
awk '/^## /{k=$2} k=="c103"' $TMPDIR/cmp.txt | grep -c . ; python3 - <<'E'
s=open('entries/jacobsen-2022-mobile/reproduce_jacobsen_2022_mobile.ipynb').read()
import json
for c in json.loads(s)['cells']:
    t=''.join(c['source'])
    if c['id'] in('c001','c100','c103'): print(t[:1900],'\n----')
    if c['id'] in ('c068','c084','c087','c093'): print(t,'\n---')
E
```

```
0
60
import json
import os
import time
import warnings
import zipfile
import io
import zlib
from concurrent.futures import ThreadPoolExecutor

# One set of linear-algebra routines on every x86 processor, chosen before numpy loads (see EEG processing).
os.environ["OPENBLAS_CORETYPE"] = "Haswell"
os.environ["NPY_DISABLE_CPU_FEATURES"] = "AVX512F AVX512CD AVX512_SKX AVX512_CLX AVX512_CNL AVX512_ICL AVX512_SPR"
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.colors import LinearSegmentedColormap
from scipy import stats
from threadpoolctl import threadpool_info
[... 46 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/readme.py <<'E'
import json
def ed(p,*pairs):
    s=open(p).read()
    for a,b in pairs:
        assert s.count(a)==1,(p,s.count(a),a[:60]); s=s.replace(a,b)
    open(p,'w').write(s)
E='entries/jacobsen-2022-mobile/'
ed(E+'reproduce_jacobsen_2022_mobile.ipynb',("Without sub-018, whose stored gait events do not give the authors' stride time variability, `stride-variability-terrain` would be reproduced.","In the main sample without sub-018, whose stored gait events do not give the authors' stride time variability, `stride-variability-terrain` would be reproduced."))
ed(E+'README.md',
("gives a similar beta increase | Partially reproduced (differs between seeds) |","gives a similar beta increase | Partially reproduced (differs between seeds; a change to reproduced is proposed) |"),
("the gait events of those two corrected, the terrain effect on beta power is no longer significant.\nThe main\nresults","the gait events of those two corrected, the terrain effect on beta power is no longer significant in\nthe test on participant means that the Methods describe (p = 0.109), while the released code's test\nwith 38 pairs still finds it (p = 0.013). The gait events of sub-018 do not give the stride time\nvariability in the authors' file, as those of all other recordings do. The main results"),
("Most claims are also\nshown with the lost recordings restored from snapshot 1.0.0,","Most claims are also\nshown with the lost recordings restored from snapshot 1.0.0,"),
("file size against the stated duration and channel count, amplitudes, participant table,","file size against the stated duration and channel count, amplitudes during standing in every recording\nbut sub-019, participant table,"),
("It takes about 45 minutes, most of it the\n  EEG processing of 19 recordings.","It takes 35 to 50 minutes, depending on the\n  processor, most of it the EEG processing of 19 recordings. It fixes the linear-algebra routines, as\n  the EEG results otherwise differ slightly between processors."))
ed(E+'entry.yaml',("runtime_minutes: 45","runtime_minutes: 50"))
ed(E+'gaiteeg.py',("and D.\n\"\"\"","and D.\n\nRounding. ASR thresholds, the ICA and k-means amplify differences in the last digits, which depend on the\nroutines that OpenBLAS and numpy pick for the processor. Set OPENBLAS_CORETYPE=Haswell before numpy\nloads, as the notebook does, to get its numbers on another x86 processor.\n\"\"\""))
E
python3 $TMPDIR/readme.py && sed -n 44,75p entries/jacobsen-2022-mobile/README.md; date -u; python3 tools/entry.py all entries/jacobsen-2022-mobile 2>&1 | tail -4; cp $TMPDIR/ex2.txt $TMPDIR/ex2b.txt; python3 $TMPDIR/cmp.py $TMPDIR/ex2b.txt | cut -c1-260; date -u
```

```
Before using the dataset, note that snapshot 1.0.2 holds three recordings twice (sub-005 = sub-007,
sub-006 = sub-008, sub-009 = sub-013), as the paper's own analysis does. The gait events of sub-011
and sub-017 are not on the clock of the EEG, and the EEG file of sub-019 is cut short. With
the gait events of those two corrected, the terrain effect on beta power is no longer significant in
the test on participant means that the Methods describe (p = 0.109), while the released code's test
with 38 pairs still finds it (p = 0.013). The gait events of sub-018 do not give the stride time
variability in the authors' file, as those of all other recordings do. The main results rest on the distinct recordings, 16 for behaviour and 15 for the EEG. Most claims are also
shown with the lost recordings restored from snapshot 1.0.0, on the paper's 19 folders, and with
the settings of the released code.

Checks made on the data: checksums of every EEG file against each other and the earlier snapshots,
file size against the stated duration and channel count, amplitudes during standing in every recording
but sub-019, participant table, block
lengths, stride counts and event order, and the clock of the gait events against the head's
accelerometer in the EEG file. In 17 of the 19 recordings processed the two clocks are consistent. The order of the EEG channels
is the same in all recordings and in the authors' source model.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/jacobsen-2022-mobile-01.yaml`](../../attempts/jacobsen-2022-mobile-01.yaml).

[... 62 more lines not kept]
```

**Agent**

The repeat run gives identical numbers with the routines fixed, and the notebook's conclusions match them. Now the attempt record and the questions file.

**Agent calls Bash**

```bash
cat > $TMPDIR/rec.py <<'E'
import yaml,json,re
P='attempts/jacobsen-2022-mobile-01.yaml'; t=open(P).read(); head=t.split('\n',1)[0]; d=yaml.safe_load(t)
class D(yaml.SafeDumper):
    def increase_indent(self,flow=False,indentless=False): return super().increase_indent(flow,False)
O={o['claim']:o for o in d['outcomes']}
nb=json.load(open('entries/jacobsen-2022-mobile/reproduce_jacobsen_2022_mobile.ipynb'))
CELL={}; last=None
for c in nb['cells']:
    for g in c['metadata'].get('tags',[]):
        if g.startswith('claim:'): last=g[6:]
    s=''.join(c['source'])
    if s.startswith('**Result'): CELL[last]=re.sub(r'^\*\*Result: [^*]*\*\*\s*','',s).replace('`','')
OLD={k:o.get('notes','') for k,o in O.items()}
flat=lambda s: re.sub(r': (?=\S)','; ',s)
tail=lambda k: ('Question for'+OLD[k].split('Question for',1)[1]) if 'Question for' in OLD[k] else ''
def note(k,extra=''):
    O[k]['notes']=' '.join(x for x in (flat(CELL[k]),extra,tail(k)) if x)
def nsub(k,*pairs):
    s=O[k]['notes']
    for a,b in pairs:
        assert s.count(a)==1,(k,s.count(a),a); s=s.replace(a,b)
    O[k]['notes']=s
for k in ('stride-variability-terrain','stride-variability-no-interaction','gait-cycles-detected','eeg-preprocessing-yield','gpm-terrain-effect','gpm-terrain-cluster','gpm-no-task-effect','gpm-no-interaction','gpm-modulation-greater-uneven','footprint-features-decrease','footprint-distance','ersp-cz-power-decreases','ersp-beta-topography'):
    note(k)
note('terrain-cluster-topography'); O['terrain-cluster-topography']['notes']+=''
assert 'also asked of a reader' in O['terrain-cluster-topography']['notes']
KA="The kernel and atlas come from outside the dataset. The paper publishes no source values, so the outputs do not show whether a difference comes from them or from the EEG."
note('terrain-cluster-sources',"The ratio under the five seeds is 0.899, 0.887, 0.844, 0.860 and 0.879, with the peak in the lingual gyrus under the first, third and fifth. "+KA)
note('ersp-beta-sources',KA)
note('supp-pipeline-comparison',"D against E under the five seeds of the clustering, distance then fall of the sum, is 3.85 and 7.05, 2.63 and 4.01, 3.18 and 5.83, 3.24 and 5.95, 3.29 and 6.10, against 2.54 and 4.14 for E; the ten values do not depend on it. Under the claim's seed the double to single support ratio of D (feature E) turns negative (-1.78), as its denominator changes sign, and adds to its distance; its feature F also moves furthest (from 2.61 to 0.02).")
note('supp-dipolar-clustering-similar',"The two windows under the five seeds are 0.009 and 0.030, -0.068 and 0.062, -0.077 and 0.061, -0.031 and 0.076, -0.046 and 0.073 dB.")
O['gpm-terrain-cluster']['measured']=1.328; O['footprint-distance']['measured']=2.117
O['supp-dipolar-clustering-similar']['proposed']={'outcome':'reproduced','reason':
 "The protocol makes the outcome the one under the claim's own seed. With the linear-algebra routines fixed, which makes runs repeat exactly, the best cluster under that seed has a mean above 0 at 24 to 32 Hz in both windows (+0.009 and +0.030 dB), which the criterion calls reproduced. It is a narrow result. Only 3 and 4 of the 7 components are above 0, and the other four seeds give an increase in the second window only, which is partially reproduced, as did the verified run under the claim's own seed (-0.035 and +0.111 dB), made before the routines were fixed. The outcome would stay seed_sensitive. The analysis is in the cell claim:supp-dipolar-clustering-similar."}
for o in d['outcomes']:
    for i,v in enumerate(o.get('deviations',[])):
        if v.startswith('EEG processing in Python.'):
            o['deviations'][i]=v+" The linear-algebra routines are fixed (OPENBLAS_CORETYPE=Haswell), as the results otherwise differ slightly between processors."
        if 'Only the clustering is repeated under five seeds here' in v:
            o['deviations'][i]=v+(" C uses the claim's seed and D the seed plus 1, as the second generator. Round 2 reviewed the comparison with the clustering of D under the seed of supp-dipolar-clustering-similar, which is still shown." if o['claim']=='supp-pipeline-comparison' else " It uses this claim's own seed.")
O['stride-variability-terrain']['deviations'].append("The stored gait events of sub-018 are used as they are, as the criterion asks, although they do not give the variability in the authors' file. The result without this recording is shown.")
f=d['findings']
def fsub(i,a,b):
    assert f[i-1]['statement'].count(a)==1,(i,a); f[i-1]['statement']=f[i-1]['statement'].replace(a,b)
fsub(2,"The gait events of two recordings are not on the clock of the EEG.","The gait events of two recordings of 1.0.2, sub-011 and sub-017, are not on the clock of the EEG.")
s=f[1]['statement']; s=s[:s.index('sub-011 is sub-17 of 1.0.0')]
f[1]['statement']=s+"Snapshots 1.0.0 and 1.0.1 have one affected recording, not two; their sub-17 is sub-011, with the same EEG file and the same heel strikes, and the EEG of sub-017 is in neither. The correction removes the significant beta cluster of the terrain effect in the 15 distinct recordings when participant means are tested (p = 0.109), and not when the 38 pairs of the released code are (p = 0.013), as the cell claim:gpm-terrain-effect shows; leaving the two out does not remove it."
i=next(k for k,x in enumerate(f) if x['statement'].startswith("The paper's 19 participants include"))+1
fsub(i,"and in three with 19 different people.","and in three with 19 different people, while the one with attenuation is matched in two of five with them and in all five with 19 different people.")
i=next(k for k,x in enumerate(f) if x['statement'].startswith('The script for pipelines C and D'))+1
fsub(i,"C and D stay close to the data without attenuation, as their printed columns in Supplementary Table 2 do,","C and D stay much closer to the data without attenuation than pipeline E does (distances 1.06 and 0.39 against 2.54), as their printed columns in Supplementary Table 2 do,")
f.append({'kind':'other','about':'data','severity':'major','statement':
 "The gait events stored for sub-018 do not give the stride time variability in the authors' statistics file. The variability of the other 18 folders agrees with that file within 0.06 percentage points in every condition; for sub-018 it is 3.16 and 2.83% on uneven terrain where the file has 4.61 and 3.89%. None of its four stored series of heel strikes or steps gives the file's values. This one recording explains the whole difference in the terrain effect on variability in the 19 folders (d = -0.799 as stored, -0.925 with the file's values for it, -0.924 in the file). Its events are named differently from all others, so they may come from another detection run. Which events did the paper use?",
 'notebook':'reproduce_jacobsen_2022_mobile.ipynb','output':'finding-sub-018-stride-variability','versions':['1.0.2']})
# round 1: two parts of the reasons that round 2 found missing
R1={r['claim']:r for r in d['verifications'][0]['results']}
R1['terrain-cluster-topography']['reason']+=" B2. The 19 restored people change terrain-cluster-topography to reproduced."
R1['eeg-preprocessing-yield']['reason']+=" It decides eeg-preprocessing-yield and feeds every EEG result."
AG="I agree with all 30."
NUM="No change to the outcome. The numbers are those of the new run, with the linear-algebra routines fixed."
S2={
'stride-variability-terrain':("%s Cell 28 and its note, \"as a few long or short strides weigh heavily in this measure\". No output tests this explanation."%AG,
  "The explanation was tested and is wrong, and is removed. The difference from the authors' file comes from sub-018 alone, whose stored gait events do not give the authors' variability. Added a data check (finding-sub-018-stride-variability), the effect without sub-018 in every sample (0.508 and -0.982 in the main sample, both within tolerance), and a finding. The criterion takes the stored events, so the outcome is kept."),
'stride-variability-no-interaction':(AG+" Cell 34 and its note, \"nor in any other sample (smallest p 0.16)\". The 0.16 is from the authors' file. The smallest p computed here is 0.19 (cell 33).","Corrected in the notebook and the note."),
'gait-detection-accuracy':("Agree, data missing.","No change needed."),
'gait-cycles-detected':(AG+" Cell 37 and its note, \"With the four restored recordings the ranges are exactly those of the paper\". Three are restored for behaviour. The events of sub-019 come from 1.0.2 (cell 13). Cell 12 has the same slip. \"the 19 folders of 1.0.2 do not reach the lowest counts\" is true only of the two dual-task conditions (212 against 206, and 168 against 160; cell 36).","Corrected in both cells and the note."),
'eeg-preprocessing-yield':(AG+" Cell 43 and its note, \"the rewritten step gives the same shares of windows as a line by line port\". This was checked on sub-001 only (cell 40), and the sentence should say so. B4. Resolved as far as possible. The mean falls from 4.3 to 3.3, still above 2.5. The rest is unexplained, and this is stated.","The sentence now says sub-001 only. The summary now says that the unexplained excess feeds every EEG result."),
'gpm-terrain-effect':("Agree, fragile (cell 49). Cell 50, and the same note in the record, \"With both clocks corrected, no cluster is significant in the 15 recordings\". This holds only for the test on participant means. In the same row of cell 49, the 38-pair test gives p = 0.014 at 20–28 Hz, 3–15%, which is the beta cluster. Each should name the test and give the 38-pair result. One error remains from round 1 (B5). The gpm-terrain-effect criterion gives the authors' defaults as \"a two-sided test at 0.05 overall\". Their code thresholds a one-tail p at 0.05. No main outcome depends on it.",
  "The conclusion, the note, the summary, the README and finding 2 now name the test and give the 38-pair result (p = 0.013 in the new run). B5 was asked of a reader after round 1, in questions/jacobsen-2022-mobile.yaml, whose numbers are updated; the claims file is not the author's to change."),
'gpm-terrain-cluster':("Agree, which changes my round-1 answer. d = 1.332 is inside 1.098–1.342 by 0.01, and three of five seeds exceed it (cell 52). I accept the first-seed rule because the sensitivity is flagged and stated. d varies with the channel-rejection seed, which belongs to gpm-cz-pattern-all-conditions. Cell 53's \"the claim's own seed\" is therefore loose, though the deviations state it correctly. Cell 108, \"passes it under three of five seeds\". This can be read as meeting the tolerance. \"Exceeds\" would be clear.",
  "The conclusion and the note now say which seed moves d, and the summary says exceeds. In the new run d is 1.328 and one of the five seeds is just over the limit (1.342), so the outcome stays seed_sensitive."),
'gpm-no-task-effect':("Agree, fragile, significant in 4 of 12 variants (cell 55).","Outcome kept. In the new run it is significant in 5 of 12 variants; the fifth is 19 different people with the released code's settings (p = 0.026). The conclusion and the note say so."),
'gpm-no-interaction':("Agree, fragile (cell 58). See section 2, item 2. Cell 59 and its note, \"The usual interaction finds none either (p = 0.173)\". This is true of the main sample only. Cell 58 shows the usual interaction significant on the paper's 19 folders (p = 0.04), and with the released code's settings there (p = 0.001). Neither is mentioned. Cell 108, \"the absence of an interaction does not hold with 19 different people\". Cell 59 itself says a significant result in this contrast \"is no interaction\". The sentence should say that the test as written becomes significant.",
  "Both are corrected, with the usual interaction in each sample. In the new run the test as written is also significant on the paper's 19 folders with the settings of the Methods (p = 0.045, before 0.052), which the conclusion and the summary now say."),
'terrain-cluster-topography':(AG+" The signed reading reverses the outcome, and this is stated. Cell 108 and cell 65, on the lost recordings restored from 1.0.0. This holds only with the Methods' settings. With the released code's settings I1 comes first, and with corrected clocks I2 does (cell 64).",
  "Corrected for the clocks in the conclusion, the note and the summary. With the released code's settings Cz now comes first by 0.01 dB (+0.29 against -0.28 at I1), where the run that was reviewed had I1 first by 0.01, so the text gives that margin."),
'terrain-cluster-sources':(AG+" The assumption (sensorimotor mean above the whole-cortex mean) is stated and reasonable.",NUM),
'ersp-cz-power-decreases':(AG+" B9. Resolved (cell 77). The \"zapline output unused\" row also includes the 2 Hz high-pass, as its label says. That filter alone changes little.","The conclusion and the note now say that the row includes the 2 Hz high-pass."),
'ersp-beta-sources':(AG+" The assumption (parietal lobe highest after attenuation) is stated and reasonable. This is a strict reading of \"persisted\".",NUM),
'ersp-beta-topography':(AG,"Outcome kept. In the new run all four parts hold with the released code's settings on 19 different people only (lateral mean 0.000 on the 15 recordings), and the conclusion says so."),
'gpm-cz-spectra-high-frequency-reduction':(AG+" The assumption (10% limit) is stated and reasonable.",NUM),
'gpm-beta-topography':(AG+" The assumption (neck mean above the median channel) is stated and reasonable. This part holds, so the partial outcome comes from Oz instead.",NUM),
'supp-pipeline-comparison':("Agree. D exceeds E on both readings (3.09 against 2.54, and 5.45 against 4.14; cell 103). Three of five clustering seeds say the same. Pipeline D's clustering in supp-pipeline-comparison uses the seed of supp-dipolar-clustering-similar, not the claim's own. The response to my round-1 point says \"under the claim's seed\". For D, seeds +0 and +4000 give identical results, so there are four distinct results, not five. Cell 104, its note and the C/D code finding, \"C and D stay close to the data without attenuation (distances 0.40 and 0.98)\". This is fair for C. D's 0.98 equals pipeline A's 0.99 (cell 103).",
  "The round-1 response was wrong on the seed. The clustering of D for this claim now uses the claim's own second generator (seed plus 1), and the outcome is the same, with D above E on both readings under that seed and three of the four others. The clustering that round 2 reviewed is still shown; in the new run its first seed gives E first by one reading, which would be partially reproduced, and two of its five seeds give D first on both. In the new run all seeds give different clusters. The sentence on C and D and the finding give the new distances (1.06 and 0.39 against 2.54 for E)."),
'supp-dipolar-clustering-similar':("Agree. The windows are −0.035 and +0.111 dB (cell 106). Cell 107 and its note, \"At Cz in the main analysis both windows are above 0 … where the supplement says the increase is not visible\". This misreads the supplement. Section 3 says the pattern of pipeline D is not visible when D is projected back to Cz. For pipeline E, section 2.6 says beta \"increased during single support\". The positive values at Cz agree with the supplement. Cell 107 and its note, \"in the first version … it had more components\". No output shows this.",
  "The passage was read again and the sentence corrected; pipeline D projected back to Cz is now printed. The sentence on the first version is removed. In the new run the windows under the claim's own seed are +0.009 and +0.030 dB, which the criterion calls reproduced. The verified outcome is kept, and the change is under proposed."),
}
assert set(S2)<=set(O)
nochange={'terrain-difficulty-rating','stride-time-terrain','stride-time-task','stride-time-no-interaction','stride-variability-no-task-effect'}
res=[]
for o in d['outcomes']:
    k=o['claim']; r,a=S2.get(k,(AG,"No change needed." if k in nochange else NUM))
    res.append({'claim':k,'agrees':True,'outcome':o['outcome'],'reason':r,'response':a})
d['verifications'].append({'date':'2026-12-30','kind':'agent','by':d['verifications'][0]['by'],'reviewed':
 "Round 2. The full executed notebook after the first revision, with the conclusions and the summary, the attempt record, the README, the helper module and the claims file, with the paper. Report in transcripts/jacobsen-2022-mobile/verifier-2-report.md. Cell numbers in the reasons are those of that copy; one cell was added since, after cell 11. Points without a claim of their own, with the response. The README said 45 minutes where the notebook printed 35, and now says 35 to 50, as the last runs took 36 and 49. The README claimed a check of amplitudes that was printed for sub-018 only; the data check now prints them for every recording but sub-019, whose file ends before the part read. Two parts were missing from the round-1 reasons (B2 under terrain-cluster-topography, B4 under eeg-preprocessing-yield) and are added there. Found in this revision. The run that was reviewed did not repeat exactly on another processor, because OpenBLAS picks other routines there and ASR, ICA and k-means amplify the last digits. The routines are now fixed, and two runs gave the same numbers. All EEG numbers are those of the new run, and one outcome would change (supp-dipolar-clustering-similar, under proposed). Not done, as in round 1, a separate test of the IClabel, dipole and clustering steps, and the excess of rejected channels stays unexplained; the summary says both.",
 'results':res,
 'findings':[
  {'finding':1,'agrees':True,'reason':"critical is right. The cell it names shows it. There are 19 EEG files and 16 distinct checksums in 1.0.2, with the three pairs as stated. One recording is deposited as two people, and nothing in the files says so.",'response':'No change needed.'},
  {'finding':2,'agrees':True,'reason':"critical is right. The cell it names (cell 9) shows it for 1.0.2. Its last sentence, on the terrain effect, is shown by cell 49 and not cell 9. It holds for the participant-mean test only (item 1). Versions are only partly shown by the outputs. The version list is correct, but 1.0.0 and 1.0.1 have one affected recording, not two. The notebook should print this, and the finding should say it.",
   'response':"The cell now prints which folder of 1.0.0 and 1.0.1 holds each of the two EEG files, and that the events file of sub-17 is the same in both. The finding says that those snapshots have one affected recording, names the test for the terrain effect with the 38-pair result, and points at the cell that shows it."}]})
for o in d['outcomes']: assert not re.search(r'—|\brather\b',str({k:v for k,v in o.items()})),o['claim']
open(P,'w').write(head+'\n'+yaml.dump(d,Dumper=D,sort_keys=False,width=105,allow_unicode=True))
q='questions/jacobsen-2022-mobile.yaml'; s=open(q).read(); h=''.join(l+'\n' for l in s.split('\n') if l.startswith('#')); y=yaml.safe_load(s)
y['questions'][0]['why']="The main outcomes are the same under both rules (undoubled p 0.006 for terrain, 0.058 for task and 0.137 for the interaction). Some variants are not. With the gait clocks of two recordings corrected the terrain test has 0.088 two-sided and 0.044 undoubled, and the interaction test on the paper's 19 folders with the released code's settings has 0.081 and 0.041. Verifier round 2 repeats that the criterion misdescribes the code on this point."
y['questions'][1]['why']=y['questions'][1]['why'].replace('(-0.39 dB','(-0.38 dB'); assert '-0.38' in y['questions'][1]['why']
open(q,'w').write(h+yaml.dump(y,Dumper=D,sort_keys=False,width=105,allow_unicode=True))
E
cp attempts/jacobsen-2022-mobile-01.yaml $TMPDIR/rec_bak.yaml; python3 $TMPDIR/rec.py && python3 tools/entry.py check entries/jacobsen-2022-mobile; python3 - <<'E'
import yaml
d=yaml.safe_load(open('attempts/jacobsen-2022-mobile-01.yaml')); b=yaml.safe_load(open('/tmp/claude-1001/rec_bak.yaml'))
print([ (o['claim']) for o,p in zip(d['outcomes'],b['outcomes']) if o['outcome']!=p['outcome']])
for o,p in zip(d['outcomes'],b['outcomes']):
    if o.get('notes')!=p.get('notes'): print('##',o['claim'],'|',o['notes'],'\n')
for i,(x,y) in enumerate(zip(d['findings'],b['findings'])):
    if x!=y: print('F',i+1,x['statement'],'\n')
E
grep -nE "^ +[a-z_]+: [^'\"|>].*: " attempts/jacobsen-2022-mobile-01.yaml | head; grep -n "—" attempts/jacobsen-2022-mobile-01.yaml | head -3; ls tools tests | head -40
```

```
0 error(s)
[]
## stride-variability-terrain | Variability is higher on uneven terrain (F(1, 15) = 8.97, p = 0.0091, 12 of 16 participants), but the effect is smaller than stated; partial eta squared 0.374 and d = -0.749, against 0.474 and -0.924 in the authors' file, outside the tolerance. The effect is significant in every sample. Even the paper's 19 folders with the time limits alone give less than the authors' file (0.402 and -0.799). That gap comes from one recording, sub-018. Its stored gait events give another variability than the authors' file, and with the authors' values for it the 19 folders give 0.475 and -0.925. Without sub-018 the 15 other distinct participants give 0.508 and -0.982, both within tolerance, so the size of the effect here depends on that recording. The criterion takes the stored events, which are kept. 

## stride-variability-no-interaction | The interaction is not significant (F(1, 15) = 0.09, p = 0.77), nor in any other sample computed here (p from 0.19 to 0.98). The authors' file gives p = 0.16. 

## gait-cycles-detected | Counting every interval between right heel strikes, reading (a), gives 211.2 cycles over all conditions and 227.6, 236.5, 191.6 and 189.2 for ST even, DT even, ST uneven and DT uneven. The paper has 209, 227, 235, 189 and 188. Reading (b) is within tolerance too (204.6; 219.1, 235.1, 185.2, 178.8). With the three recordings restored from 1.0.0 the ranges are exactly those of the paper (202 to 281, 206 to 285, 160 to 291 and 160 to 234). The 19 folders of 1.0.2 do not reach the lowest counts of the two dual-task conditions (212 against 206 and 168 against 160); in the single-task conditions the lowest counts are the same. This suggests that the paper counted these cycles in the 19 different people, unlike its stride times. 

## eeg-preprocessing-yield | Six of the seven means are within tolerance. The mean number of components kept is 57.5 (paper 58), and 204.3 cycles are kept (paper 193), with 219.5, 236.4, 183.9 and
[... 75 more lines not kept]
```

**Agent**

Two notes kept their old per-seed numbers after the question, and one phrase about a denominator isn't shown by any output. I'll fix those and run the final checks.

**Agent calls Bash**

```bash
python3 - <<'E'
s=open('/tmp/claude-1001/rec.py').read()
def r(a,b):
    global s
    assert s.count(a)==1,a[:50]; s=s.replace(a,b)
r("tail=lambda k: ('Question for'+OLD[k].split('Question for',1)[1])","tail=lambda k: ('Question for'+re.split(r'(?<=\\?) (?=D against|The two windows)',OLD[k].split('Question for',1)[1])[0])")
r(" turns negative (-1.78), as its denominator changes sign, and adds to its distance;"," turns negative (-1.78), which adds to its distance;")
r("O['gpm-terrain-cluster']['measured']=1.328;","nsub('supp-pipeline-comparison',('clustering of D from the next claim,','clustering of D from supp-dipolar-clustering-similar,')); O['gpm-terrain-cluster']['measured']=1.328;")
open('/tmp/claude-1001/rec.py','w').write(s)
E
cp $TMPDIR/rec_bak.yaml attempts/jacobsen-2022-mobile-01.yaml; python3 $TMPDIR/rec.py && python3 tools/entry.py all entries/jacobsen-2022-mobile | tail -4
python3 - <<'E'
import yaml,json
d=yaml.safe_load(open('attempts/jacobsen-2022-mobile-01.yaml')); b=yaml.safe_load(open('/tmp/claude-1001/rec_bak.yaml'))
O={o['claim']:o for o in d['outcomes']}
for k in('supp-pipeline-comparison','supp-dipolar-clustering-similar'): print(O[k]['notes'][-420:],'\n',O[k].get('proposed'),'\n')
v=d['verifications']; print(len(v),len(v[1]['results']),[f['finding'] for f in v[1]['findings']],[a['statement'][:30]==c['statement'][:30] for a,c in zip(d['findings'],b['findings'])],len(d['findings']))
E
git diff questions | head -40; git status --short | grep -v "^??"; git status --short | grep "^??" | grep -v " \.\w" ; date -u
```

```
0 error(s)
pass  reproduce_jacobsen_2022_mobile.ipynb  (2921 s, reused)
reused the executed copies of 2026-12-30 10:01 UTC: nothing the run reads has changed since (hash a66534ce2fe4). Nothing was executed and no environment was built; --fresh runs it again.
alues do not depend on it. Under the claim's seed the double to single support ratio of D (feature E) turns negative (-1.78), which adds to its distance; its feature F also moves furthest (from 2.61 to 0.02). Question for the paper's authors. How do the five features combine into the decrease that ranks the pipelines, and were the printed values of C and D computed with the call to pop_subcomp in the released script? 
 None 

ows above 0 at Cz (+0.179 and +0.152 dB), which agrees with the supplement; its section 2.6 says that beta power increases during single support with pipeline E. The two windows under the five seeds are 0.009 and 0.030, -0.068 and 0.062, -0.077 and 0.061, -0.031 and 0.076, -0.046 and 0.073 dB. Question for the paper's authors. How many principal components did each clustering measure keep, and how was similar judged? 
 {'outcome': 'reproduced', 'reason': "The protocol makes the outcome the one under the claim's own seed. With the linear-algebra routines fixed, which makes runs repeat exactly, the best cluster under that seed has a mean above 0 at 24 to 32 Hz in both windows (+0.009 and +0.030 dB), which the criterion calls reproduced. It is a narrow result. Only 3 and 4 of the 7 components are above 0, and the other four seeds give an increase in the second window only, which is partially reproduced, as did the verified run under the claim's own seed (-0.035 and +0.111 dB), made before the routines were fixed. The outcome would stay seed_sensitive. The analysis is in the cell claim:supp-dipolar-clustering-similar."} 

2 30 [1, 2] [True, True, True, True, True, True, True, True, True, True, True, True, True, True, True, True] 17
diff --git a/questions/jacobsen-2022-mobile.yaml b/questions/ja
[... 45 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la scripts | head; grep -n "scripts" $TMPDIR/ex2.txt | head -2; grep -nE "seed_sensitive|proposed" attempts/jacobsen-2022-mobile-01.yaml
```

```
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 30 08:04 scripts
311:    seed_sensitive: true
474:    seed_sensitive: true
783:    seed_sensitive: true
789:      proposed. The criterion asks for a mean above 0 at 24 to 32 Hz in both windows. In this run, under the
817:    seed_sensitive: true
818:    proposed:
825:        seed (-0.035 and +0.111 dB), made before the routines were fixed. The outcome would stay seed_sensitive.
1072:          the claim's own seed and marks the others with seed_sensitive, which is set. After the correction
1113:          two of the five seeds, so the outcome is now marked as seed_sensitive. The ratio is 0.893.
1207:      under proposed). Not done, as in round 1, a separate test of the IClabel, dipole and clustering steps,
1302:          seed_sensitive.
1433:          kept, and the change is under proposed.
```

**Agent**

The round-2 revision is finished. The verifier agreed with all 30 outcomes, and none has changed. One change is proposed for a third round. The entry's checks give 0 errors, and the full notebook ran in 49 minutes.

**Outcomes**
- **Unchanged:** 16 reproduced, 10 partially reproduced, 3 not reproduced, 1 blocked.
- **Proposed:** `supp-dipolar-clustering-similar`, from partially reproduced to reproduced. Under the claim's own seed both windows are now just above 0 (+0.009 and +0.030 dB). The case is weak, because the other four seeds still give partially reproduced. The record says so.

**Found in this revision**
- **EEG results depended on the processor.** Different processors use different linear-algebra routines, and small rounding differences grew through the EEG processing. I fixed the routines, and two runs here then gave identical numbers. All EEG numbers are from the new run.
- **sub-018 explains the stride variability gap.** The verifier questioned my explanation, and it was wrong. This one recording's stored gait events cause the whole difference from the authors' file. Without it, `stride-variability-terrain` would be reproduced. I added a data check and a new finding rated `major`.

**Corrected or added**
- **Wording:** all 14 points on unsupported sentences are fixed in the notebook, record and README. This includes the 38-pair terrain result and the misread supplement passage.
- **Critical findings:** the verifier agreed with both. The gait-clock finding now says that 1.0.0 and 1.0.1 have one affected recording, and the notebook prints this.
- **Pipeline comparison:** pipeline D is now clustered under the claim's own seed, and the outcome is the same. The earlier clustering is still shown; under its first seed the result would be partially reproduced.
- **More fragile results:** some variants moved in the new run. The task effect is now significant in 5 of 12 variants. The interaction test as written is now also significant on the paper's 19 folders.
- **Reader question:** the verifier's remaining point on the claims file (the test level) was already asked. I updated its numbers.

**Not done**
- The IClabel, dipole and clustering steps are still not tested separately against the originals.
- More channels are rejected than in the paper (3.3 against 2 on average), and the cause is still unknown. This feeds every EEG result.

## End of run

44 turns, 109 minutes, $4.29 at API prices, result: success.
