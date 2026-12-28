# yu-2021 · author-revise-2 · run 51911945468

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/yu-2021/verifier-2-report.md; ls -R entries/yu-2021 questions paper transcripts/yu-2021 | head -80; wc docs/protocol.md
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4200f076-668a-42c2-a04b-bca2df174c81/tool-results/bx8j5ds2o.txt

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
Sat Dec 26 07:08:03 UTC 2026
# Verifier report, round 2: Yu et al. 2021, FIGSHARE:14150336 v2

I counted 48 claims and 48 outcomes with matching ids: 9 reproduced, 1 partially reproduced, 3 not reproduced and 35 blocked. I worked from printed outputs, `tfus.py`, the claims file and the paper text, and re-ran nothing. Cell numbers are 0-based positions in the round-2 notebook. `docs/protocol.md` was not supplied.

## 1. Outcomes and assumptions

I agree with all 48 outcomes.

| Claim | Agree | Assumption stated and reasonable? |
|---|---|---|
| fig5ab-unit-classes, fig5a-rsu-prf-effect, fig5b-fsu-no-prf-effect, fig5c-interaction, fig5e-sshk100-rsu-no-effect, fig5f-sshk100-fsu-no-effect | yes, reproduced | None flagged, none needed. The script as written gives the same outcomes for the five rate claims (cell 22, cell 40). |
| fig5a-rsu-posthoc | yes, reproduced | Yes. The printed p-values are read as uncorrected, and the match in cell 34 supports this. |
| fig5eg-sshk-unit-classes | yes, reproduced | Yes. The durations are taken as unscaled, with 99.7% and 99.4% agreement with the labels (cell 43). |
| fig5gh-sshk43-no-effect | yes, partially reproduced, low confidence | Stated and defensible. It departs from the most literal reading of M2, where the deposited code is the main result. That reading gives "reproduced". |
| supp6ad-firing-only-with-tfus | yes, not reproduced | Yes. The claims file sets the rule, and the claim fails in both windows and on both time scales (cell 55). |
| fig3a-mua-time-locked | yes, not reproduced (SSHK part) | Yes. The dependence on the bin is stated. |
| arf-range | yes, not reproduced | None flagged. The missing Supplementary Table 1 is disclosed. |
| safety-low-mi-and-heating | yes, reproduced | None flagged. |
| The 35 blocked claims | yes, data_missing | Not applicable. |
[... 169 more lines not kept]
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
ls transcripts/yu-2021 questions/yu* ; cat questions/yu-2021.yaml entries/yu-2021/README.md; wc entries/yu-2021/*; git log --oneline | head -3; git status --short
```

```
questions/yu-2017.yaml
questions/yu-2021.yaml
questions/yuan-2025.yaml

questions/yu-2016:
000005.yaml
crcns-ssc-7.yaml

transcripts/yu-2021:
author-report.md
author-revise-1-report.md
author-revise-1.md
author.md
claims-check-report.md
claims-check.md
claims-report.md
claims.md
verifier-1-report.md
verifier-1.md
verifier-2-report.md
[... 77 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/yu-2021/entry.yaml | head -c 60000 | sed -n '1,330p'
```

```
schema_version: 1
name: yu-2021
type: reproduction
title: Cell-type-selective responses to focused ultrasound in rat S1 (Yu et al. 2021)
description: Tests the findings of Yu, Niu, Krook-Magnuson and He (2021) that can be tested on
  FIGSHARE:14150336, the sorted spikes of ten rats under isoflurane during focused ultrasound at the
  somatosensory cortex and at the electrode shank (Figure 5). It repeats the paper's own
  normalized spike rate and tests, and checks the deposited spike trains. The recordings under
  ketamine/xylazine, at a constant duty cycle and in mice (Figures 3b to 4, 6 and 7) are not in the
  deposit.
license: Apache-2.0
python: "3.13"
notebooks:
- path: reproduce_yu_2021.ipynb
  title: Reproducing Yu et al. (2021) from FIGSHARE:14150336
  runtime_minutes: 2
helpers:
- tfus.py
related:
- id: figshare:14150336/2
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/yu-2021/tfus.py; python3 - <<'E'
import json
n=json.load(open('entries/yu-2021/reproduce_yu_2021.ipynb'))
for i,c in enumerate(n['cells'][:28]):
    print(f"=== {i} {c['cell_type']} id={c.get('id')} tags={c['metadata']}");print(''.join(c['source']))
    for o in c.get('outputs',[]): print('--out:',''.join(o.get('text',o.get('data',{}).get('text/plain',[''])))[:3500])
E
```

```
<persisted-output>
Output too large (40.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4200f076-668a-42c2-a04b-bca2df174c81/tool-results/b5rua95ge.txt

Preview (first 2KB):
"""Loading and measures for the sorted spikes of FIGSHARE:14150336, version 2.

Yu, Niu, Krook-Magnuson & He (2021), Nature Communications 12, 2519,
doi:10.1038/s41467-021-22743-7.

The deposit is one zip file. It holds one MATLAB file per condition (tFUS, SSHK_100, SSHK_43), animal
(1 to 10) and pulse repetition frequency (PRF), each a list of sorted units with the initial phase
(IP) and afterhyperpolarization (AHP) durations in seconds, a class label (RSU or FSU), and the spike
times of every trial from -67 to 67 ms around ultrasound onset. The zip is read into memory.

Where the parameters come from:

- WINDOW, 67 ms before and after onset, and the normalized rate, the mean rate after onset divided by
  the mean rate before it, each over all trials: Determine_Normalized_Spike_Rate.m in the deposit, which
  the paper's Code availability names, and steps 1 to 3 of its closing comment. The claims file (M2)
  makes that code the main reading.
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la executed/yu-2021 executed/yu-2021/handover 2>&1; sed -n '30,257p' entries/yu-2021/tfus.py
```

```
ls: cannot access 'executed/yu-2021/handover': No such file or directory
executed/yu-2021:
total 276
drwxr-xr-x 3 runner runner   4096 Dec 26 06:43 .
drwxr-xr-x 3 runner runner   4096 Dec 26 07:07 ..
-rw-r--r-- 1 runner runner    308 Dec 26 06:43 .clean-run.json
drwxr-xr-x 5 runner runner   4096 Dec 26 06:42 .venv
-rw-r--r-- 1 runner runner 261968 Dec 26 06:43 reproduce_yu_2021.ipynb
-rw-r--r-- 1 runner runner    162 Dec 26 06:43 result.json
  says nothing of them. The ratio of the scales before and after onset is measured. Their absolute size
  assumes that unscaled times are multiples of 0.1 sample, the coarsest step found in the deposit (assumption,
  used only for variants).
"""

from __future__ import annotations

import hashlib
import io
import itertools
import re
[... 217 more lines not kept]
```

**Agent calls Bash**

```bash
wc attempts/yu-2021-01.yaml; head -c 28000 attempts/yu-2021-01.yaml
```

```
907  8112 53403 attempts/yu-2021-01.yaml
schema_version: 3
id: yu-2021-01
datasets:
- archive: figshare
  id: '14150336'
  version: '2'
  doi: 10.6084/m9.figshare.14150336.v2
  relation: primary
paper: doi:10.1038/s41467-021-22743-7
date: 2026-12-26
entry: yu-2021
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-6
    protocol: pilot-20
[... 399 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +28001 attempts/yu-2021-01.yaml | head -c 29000
```

```
fig7c-pv-camkii-waveforms
  outcome: blocked
  blocked_by: data_missing
  notes: The mouse recordings are not in the deposit. The paper's Data availability offers other data on request.
    It also names a Source Data file, which could not be fetched here (the journal's site answered 503, and Europe
    PMC could not be reached), so what it holds is not known.
- claim: fig7d-pv-prefer-30hz
  outcome: blocked
  blocked_by: data_missing
  notes: The mouse recordings are not in the deposit. The paper's Data availability offers other data on request.
    It also names a Source Data file, which could not be fetched here (the journal's site answered 503, and Europe
    PMC could not be reached), so what it holds is not known.
- claim: fig7e-camkii-prefer-300hz
  outcome: blocked
  blocked_by: data_missing
  notes: The mouse recordings are not in the deposit. The paper's Data availability offers other data on request.
    It also names a Source Data file, which could not be fetched here (the journal's site answered 503, and Europe
    PMC could not be reached), so what it holds is not known.
- claim: supp2-a1-not-activated
  outcome: blocked
[... 470 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +57001 attempts/yu-2021-01.yaml | head -c 29500
```

```
(Bash completed with no output)
```

**Agent**

Now the executed notebook.

**Agent calls Bash**

```bash
cat > $TMPDIR/show.py <<'E'
import json,sys
n=json.load(open(sys.argv[1]));a,b=int(sys.argv[2]),int(sys.argv[3])
for i,c in enumerate(n['cells'][a:b],a):
    print(f"=== {i} {c['cell_type']} {c['metadata'].get('tags','')}");print(''.join(c['source']))
    for o in c.get('outputs',[]): print('--out:',''.join(o.get('text',o.get('data',{}).get('text/plain',['']))))
E
python3 $TMPDIR/show.py executed/yu-2021/reproduce_yu_2021.ipynb 0 15
```

```
<persisted-output>
Output too large (31.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4200f076-668a-42c2-a04b-bca2df174c81/tool-results/b6t791f28.txt

Preview (first 2KB):
=== 0 markdown 
# Reproducing Yu et al. (2021) from FIGSHARE:14150336

Paper: Yu K, Niu X, Krook-Magnuson E, He B (2021). Intrinsic functional neuron-type selectivity of
transcranial focused ultrasound neuromodulation. Nature Communications 12, 2519.
[doi:10.1038/s41467-021-22743-7](https://doi.org/10.1038/s41467-021-22743-7). The claims file was
written from the version of record (main text and Methods). The supplement was not supplied.

Dataset: [FIGSHARE:14150336](https://doi.org/10.6084/m9.figshare.14150336.v2), version 2, the newest.
The paper cites the record without a version. Versions 1 and 2 hold the same single file (id 26670974,
MD5 9273355423001a311e2d605ac5e9899d), so the choice does not change any result.

The deposit holds the sorted spikes of ten rats under isoflurane, for ultrasound at S1 (tFUS) and at the
electrode shank at 100% and 43% (SSHK_100, SSHK_43), at five pulse repetition frequencies (PRF). That is the
experiment of Figure 5. It also holds the paper's script for the normalized spike rate and the script's
output for tFUS. RSU is a regular-spiking unit and FSU a fast-spiking unit.
[... 22 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/show.py executed/yu-2021/reproduce_yu_2021.ipynb 15 36
```

```
<persisted-output>
Output too large (31.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4200f076-668a-42c2-a04b-bca2df174c81/tool-results/bntf5jsa1.txt

Preview (first 2KB):
=== 15 code ['finding-refractory']
# Intervals between successive spikes of one unit.
short, smallest = [], []
for ts in units.trials:
    d = np.concatenate([np.diff(t) for t in ts])
    short.append((d < 0.001).mean())
    smallest.append(d.min())
print("Fraction of a unit's intervals below 1 ms:")
print(units.assign(short=short).groupby(["cond", "type"]).short.describe(percentiles=[0.05, 0.5, 0.95]).round(3).to_string())
print(f"Units with more than 1% of intervals below 1 ms: {(np.array(short) > 0.01).sum()} of {len(units)}")
print(f"Smallest interval {min(smallest) * 1000:.3f} ms; one sample is {1000 / units.fs.iloc[0]:.3f} ms")
print(f"Rate before onset: median {units.rate_pre.median():.1f} spikes/s; above 50 spikes/s in {(units.rate_pre > 50).sum()} units")
--out: Fraction of a unit's intervals below 1 ms:
               count   mean    std    min     5%    50%    95%    max
cond     type                                                        
SSHK_100 FSU   194.0  0.155  0.109  0.035  0.046  0.124  0.386  0.578
[... 17 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/show.py executed/yu-2021/reproduce_yu_2021.ipynb 36 54
```

```
=== 36 markdown 
## fig5b-fsu-no-prf-effect

> Under isoflurane the normalized spike rates of fast-spiking units do not differ across PRF levels.
=== 37 code ['claim:fig5b-fsu-no-prf-effect']
print("Paper: chi-squared 6.16, p = 0.19")
print(readings("tFUS", "FSU").to_string(index=False))
print("\n", group_means("tFUS", "FSU").to_string())
by_animal("tFUS", "FSU")
on_restored_time(units[(units.cond == "tFUS") & (units.type == "FSU")], "tFUS FSUs")
--out: Paper: chi-squared 6.16, p = 0.19

--out:                 classes                                   rate   n  chi2     p
deposited labels (main) deposited code's formula, 67 ms (main) 347  6.01 0.199
deposited labels (main)                  ratio of means, 50 ms 347  5.90 0.207
deposited labels (main)                 ratio per trial, 67 ms 347  4.48 0.345
deposited labels (main)                 ratio per trial, 50 ms 347  4.91 0.296
deposited labels (main)                      script as written 347  6.21 0.184
      k-means, unscaled deposited code's formula, 67 ms (main) 348  6.44 0.169
      k-means, unscaled                  ratio of means, 50 ms 348  6.35 0.174
[... 363 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/show.py executed/yu-2021/reproduce_yu_2021.ipynb 54 70
```

```
=== 54 markdown 
## supp6ad-firing-only-with-tfus

> Firing rises in time with the ultrasound only when tFUS is directed at the recorded neurons, not when it is directed at the electrode shank.

The PSTH bin is 50 ms, so the first bin is 0 to 50 ms. (a) is the unit with the largest ratio of first bin to baseline in each condition, (b) the mean over units with its 95% interval over units. The whole 67 ms is a variant.
=== 55 code ['claim:supp6ad-firing-only-with-tfus']
rows = []
for cond in tfus.CONDITIONS:
    for kind in ("RSU", "FSU"):
        g = units[(units.cond == cond) & (units.type == kind)]
        first = np.array([tfus.bin_counts(ts, 0, tfus.BIN).mean() / tfus.BIN for ts in g.trials])
        base = g.rate_pre.to_numpy()
        i = int(np.argmax(first / base))
        ma, ca = tfus.mean_ci(tfus.bin_counts(g.trials.iloc[i], 0, tfus.BIN) / tfus.BIN)
        mb, cb = tfus.mean_ci(first)
        mr, cr = tfus.mean_ci(first / base)
        mw, cw = tfus.mean_ci(g.rate_post)
        mn, cn = tfus.mean_ci(g.norm)
        rows.append({"condition": cond, "class": kind, "(a) unit": f"{g.file.iloc[i]} #{g.unit.iloc[i]}", "(a) first bin": f"{ma:.1f} +/- {ca:.1f}", "(a) before": round(base[i], 1), "(a) rises": ma - ca > base[i],
[... 326 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/show.py executed/yu-2021/reproduce_yu_2021.ipynb 1 9 | cut -c1-1500
```

```
=== 1 code 
import io
import json
import time
import zlib

import fsspec
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

import tfus

pd.set_option("display.width", 200)
pd.set_option("display.max_columns", 40)
pd.set_option("display.max_rows", 200)
plt.rcParams.update({"axes.spines.top": False, "axes.spines.right": False, "axes.edgecolor": "#e7e7e7", "axes.labelcolor": "#666666",
                     "xtick.color": "#666666", "ytick.color": "#666666", "text.color": "#191919"})

[... 275 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/show.py executed/yu-2021/reproduce_yu_2021.ipynb 9 23
```

```
=== 9 markdown 
The files hold no stimulus record, so the onset at time 0 cannot be checked against one. The response shows
that the spike times follow the stimulus, but its delay depends on the condition. In deposited time the rate under tFUS is below
baseline for the first 45 ms and then rises, to 2.80 times baseline at 55 ms. Under SSHK_100 it
rises from 5 ms and peaks at 1.63 at 10 ms. Whether this is physiology, or an onset marked differently, the
deposit does not settle. It matters for any analysis that uses a 50 ms bin.
These are the deposited times. The section on the scale of the time axis below shows that they were scaled, and repeats this on restored time.
=== 10 markdown 
### Recordings and units deposited more than once
=== 11 code ['sanity']
pairs = tfus.shared_spikes(units)
null = tfus.shared_spikes(units, shift=1)
for side in "ab":
    pairs = pairs.join(units[["file", "cond", "prf", "type", "unit", "ip", "ahp"]].add_suffix(f"_{side}"), on=side)
print(f"{len(pairs)} pairs of units of one animal. Largest shared fraction with trials shifted by one: {null.shared.max():.4f}")
between = pairs[(pairs.file_a != pairs.file_b) & (pairs.shared > 0.2)]
print("\nPairs from different recordings sharing more than 20% of the smaller unit's spikes:")
print(between.groupby(["cond_a", "cond_b"]).size().to_string())
print("Pairs within one recording above 20%:", ((pairs.file_a == pairs.file_b) & (pairs.shared > 0.2)).sum())
--out: 184278 pairs of units of one animal. Largest shared fraction with trials shifted by one: 0.0062
[... 272 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/show.py executed/yu-2021/reproduce_yu_2021.ipynb 23 36; sed -n 1,40p <(python3 $TMPDIR/show.py executed/yu-2021/reproduce_yu_2021.ipynb 0 1 | tail -40)
```

```
=== 23 markdown 
The script's closing comment describes the normalized rate as the mean rate after onset over the mean rate
before it, over a unit's trials. The script does not clear its two arrays between units, so a unit with fewer
trials than an earlier one is averaged together with the last trials of earlier units. The deposited
tFUS.csv has these values: where the two calculations disagree, it follows the script to a median of 0.08%.

For tFUS and SSHK_100 this changes no test. For the RSUs of SSHK_43 it changes p from 0.0215 to 0.382. The claims
file makes the formula of the script the main reading (M2). It is applied here as the script's comment
describes it, to each unit's own trials, because the paper normalizes to a "trail-specific baseline" (Discussion, Study
limitation, paragraph 1) and the leftover trials belong to other units. This is a choice (assumption). The paper's numbers were
probably made with the script as written, which gives the printed 8.39 for the FSUs of SSHK_100, and tFUS.csv gives the printed 6.16
for the FSUs of tFUS. Both results are given wherever they differ.
=== 24 markdown 
## Shared measures

The readings of the claims file (M2 to M4) are run side by side for every claim on normalized rates.
=== 25 code 
CLASS_SEED = {"tFUS": seed("fig5ab-unit-classes"), "SSHK_100": seed("fig5eg-sshk-unit-classes"), "SSHK_43": seed("fig5eg-sshk-unit-classes") + 1}
units["raw"], units["scaled"] = "", ""
for cond in tfus.CONDITIONS:
[... 297 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i "isoflurane\|cease\|trials" paper/*.txt | cut -c1-500 | head -40; curl -s -m 30 https://api.figshare.com/v2/articles/14150336/versions/1 | head -c 3000; echo; for u in https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-021-22743-7/MediaObjects/41467_2021_22743_MOESM1_ESM.pdf https://www.nature.com/articles/s41467-021-22743-7 "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8085236/supplementaryFiles"; do curl -s -m 60 -L -o /dev/null -w "%{http_code} %{size_download} $u\n" "$u"; done
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
date -u; sed -n '/roblem/,$p' transcripts/yu-2021/verifier-1-report.md | cut -c1-1200; ls schema* tools; grep -n "M2\b" -A14 claims/yu-2021.yaml | head -60; grep -n "id: fig5gh" -A40 claims/yu-2021.yaml
```

```
Sat Dec 26 07:09:46 UTC 2026
| fig5gh-sshk43-no-effect | partially_reproduced | On each unit's own trials, RSUs give p = 0.0215 and FSUs p = 0.731 (cell 35). The outcome depends on problem 1: the script as written gives RSU p = 0.382, which would be "reproduced". Without the 76 copies, p is 0.14 and 0.119. |
| supp6ad-firing-only-with-tfus | not_reproduced | Under deciding reading (b), tFUS RSUs do not rise in the first 50 ms (60.7 ± 6.4 against 64.2), while SSHK_100 RSUs do (108.4 ± 9.4 against 88.1). Over 67 ms tFUS rises, but so does SSHK_100, so the claim fails there too (cell 37). |
| fig3a-mua-time-locked | not_reproduced (SSHK part only) | In the criterion's bin no tFUS recording rises at 1500 Hz and only animal 2 does at 3000 Hz. SSHK_100 rises in several animals (cell 39). This depends on the bin: over 67 ms, animal 2 shows the pattern at both PRFs. SFLP and SSKF are untestable. |
| arf-range | not_reproduced | Eq. 6 gives 1.12 nN and 169 nN, against 10.9 nN and 1.65 µN, about 9.7 times lower (cell 41). The ratio of highest to lowest agrees (150.7 against 151.4), which suggests a scale error. Supplementary Table 1 was not available. |
| safety-low-mi-and-heating | reproduced | The temperature rise is 1.7e-4 °C in brain and 2.4e-3 °C in skull. The mechanical index is 0.112 at 79 kPa and 0.141 at the paper's 100 kPa bound (cell 43). |

### Blocked claims

I queried the Figshare API. Version 2 has one file, the zip (id 26670974), with the MD5 the notebook read. The description covers 10 rats under isoflurane in three conditions: tFUS, SSHK 100% and SSHK 43%.

| Claims | My outcome | Can any part be tested? |
|---|---|---|
| fig2-pressure-field, fig2de-simulated-field | blocked, data_missing | There are no hydrophone scans or simulations. 20·log10(79/148) = −5.45 dB agrees with the printed −5.5 dB, but that only checks the paper against itself. |
| fig3cd-example-rsu, fig3fg-example-fsu, supp4-rsu-bursting-peak, supp5-fsu-spiking-pattern | blocked, data_missing
[... 220 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i "verification" -A60 schemas/attempt*.json 2>/dev/null | head -150; grep -rn "verifications" tools/*.py | head -20; grep -ln "Round 2\|round 2" attempts/*.yaml | head -3; python3 - <<'E'
import yaml,glob
for f in sorted(glob.glob('attempts/*.yaml'))[:80]:
    d=yaml.safe_load(open(f))
    for v in d.get('verifications',[])[1:2]:
        if v.get('findings'):
            print(f,{k:(v[k] if k not in('results',) else v[k][:1]) for k in v}); raise SystemExit
E
```

```
205:          "description": "Where the attempt was run: the platform, and the run that wrote this record. Its other runs (verification rounds, revisions) are linked from their transcripts.",
206-          "type": "object",
207-          "additionalProperties": false,
208-          "required": [
209-            "platform"
210-          ],
211-          "properties": {
212-            "platform": {
213-              "description": "The platform that ran it, e.g. GitHub Actions, or local for a person's machine.",
214-              "type": "string",
215-              "minLength": 1
216-            },
217-            "url": {
218-              "description": "The run that wrote the record, e.g. https://github.com/<owner>/<repo>/actions/runs/<id>.",
219-              "type": "string",
220-              "pattern": "^https://"
221-            }
222-          }
223-        },
224-        "author_notes": {
[... 151 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 420,520p schemas/attempt.schema.json; sed -n 395,450p tools/entry.py
```

```
"paper_author"
            ]
          },
          "by": {
            "type": "string"
          },
          "results": {
            "type": "array",
            "items": {
              "type": "object",
              "additionalProperties": false,
              "required": [
                "claim",
                "agrees"
              ],
              "properties": {
                "claim": {
                  "type": "string"
                },
                "agrees": {
[... 137 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/t.py <<'E'
import sys,time,json,re,html
sys.path.insert(0,'entries/yu-2021')
import tfus,numpy as np,fsspec
t0=time.time()
A,_=tfus.open_archive(); u=tfus.load_units(A); print(time.time()-t0)
def largest_step(times,fs,low=1/16,high=4.0):
    x=np.asarray(times)[:400]*fs
    f=np.arange(1/high,1/low+.2,1/(20*np.ptp(x)))
    s=np.concatenate([abs(np.exp(2j*np.pi*np.outer(c,x)).mean(1)) for c in np.array_split(f,1+len(f)//5000)])
    good=np.flatnonzero(s>0.95)
    return (1/f[good[0]+s[good[0]:good[0]+40].argmax()] if len(good) else None), s[:good[0] if len(good) else None].max()
u[["a","b"]]=tfus.time_scales(u)
for k,g in u.groupby(["cond","a","b"]):
    r=g.loc[g.n_trials.mul(g.rate_pre).idxmax()]
    t=np.concatenate(r.trials)
    t1=time.time()
    print(k,r.file,r.unit,largest_step(t[t<0],r.fs),largest_step(t[t>0],r.fs),time.time()-t1)
print([1/15,2/27,1/12,.1])
m=u.groupby("file").n_trials.agg(["min","max"]).query("max-min>5"); print(m.groupby(["min","max"]).size())
E
timeout 300 executed/yu-2021/.venv/bin/python $TMPDIR/t.py
```

```
14.818781852722168
('SSHK_100', '1/15', '2/27') SSHK100_Animal10_PRF1500 6 (np.float64(0.06666671240465816), np.float64(0.9277011429000208)) (np.float64(0.0740740678072356), np.float64(0.9432944778949818)) 16.51412320137024
('SSHK_43', '1/15', '1/12') SSHK43_Animal4_PRF1500 0 (np.float64(0.06666666666661344), np.float64(0.9349841734712105)) (np.float64(0.08333340454384056), np.float64(0.9323022484859445)) 16.446219444274902
('SSHK_43', '2/27', '1/10') SSHK43_Animal4_PRF4500 6 (np.float64(0.07407409915731289), np.float64(0.9332713588685659)) (np.float64(0.09999984676706555), np.float64(0.9213709113450926)) 16.660831928253174
('tFUS', '1/15', '2/27') tFUS_Animal10_PRF300 10 (np.float64(0.06666662111249694), np.float64(0.9434138534443511)) (np.float64(0.07407413068755597), np.float64(0.9269426841158541)) 16.30333971977234
[0.06666666666666667, 0.07407407407407407, 0.08333333333333333, 0.1]
min  max
184  503     2
403  502     1
     503    21
480  503     1
489  503     1
dtype: int64
```

**Agent calls Bash**

```bash
grep -n -i "figshare" tools/entry.py docs/archives.md | head -20
cat > $TMPDIR/t2.py <<'E'
import sys,time
sys.path.insert(0,'entries/yu-2021')
import tfus,numpy as np
def largest_step(times, fs, biggest=4.0, smallest=1 / 16):
    n = 2**22
    x = np.asarray(times)[:1000] * fs
    x = np.round((x - x.min()) * 256).astype(int)
    score = np.abs(np.fft.rfft(np.bincount(x, minlength=n).astype(np.float32))) / len(x)
    f = np.arange(len(score)) * 256 / n
    ok = np.flatnonzero((score > 0.95) & (f >= 1 / biggest) & (f <= 1 / smallest))
    if not len(ok):
        return np.nan
    near = np.arange(ok[0], ok[0] + 60)
    return 1 / f[near[score[near].argmax()]]
A,_=tfus.open_archive()
import io,re
u=tfus.load_units(A)
t0=time.time(); i=0
for f,g in list(u.groupby("file"))[::12]:
    r=g.loc[[sum(map(len,ts)) for ts in g.trials].index(max(sum(map(len,ts)) for ts in g.trials))+g.index[0]]
    t=np.concatenate(r.trials); i+=1
    print(f,tfus.time_step(t[t<0],r.fs),largest_step(t[t<0],r.fs)*1,tfus.time_step(t[t>0],r.fs),largest_step(t[t>0],r.fs))
print((time.time()-t0)/i,"s per recording")
rng=np.random.default_rng(0)
for s in (1/15,.1,.5,1,2.5,3.9): print("synthetic",s,largest_step(np.unique(rng.integers(0,int(1600/s),900))*s/24414.0625,24414.0625))
print("random",largest_step(rng.uniform(0,.067,900),24414.0625))
E
timeout 200 executed/yu-2021/.venv/bin/python $TMPDIR/t2.py; date -u
```

```
SSHK100_Animal10_PRF1500 1/15 0.06666666666666667 2/27 0.07407407407407407
SSHK100_Animal2_PRF4500 1/15 0.06666666666666667 2/27 0.07407407407407407
SSHK100_Animal6_PRF3000 1/15 0.06666666666666667 2/27 0.07407407407407407
SSHK100_Animal9_PRF4500 1/15 0.06666666666666667 2/27 0.07407407407407407
SSHK43_Animal2_PRF30 1/15 0.06666666666666667 1/12 0.08333333333333333
SSHK43_Animal4_PRF4500 2/27 0.07407407407407407 1/10 0.1
SSHK43_Animal7_PRF300 1/15 0.06666666666666667 1/12 0.08333333333333333
SSHK43_Animal9_PRF4500 2/27 0.07407407407407407 1/10 0.1
tFUS_Animal2_PRF30 1/15 0.06666666666666667 2/27 0.07407407407407407
tFUS_Animal4_PRF3000 1/15 0.06666666666666667 2/27 0.07407407407407407
tFUS_Animal7_PRF1500 1/15 0.06666666666666667 2/27 0.07407407407407407
tFUS_Animal9_PRF300 1/15 0.06666666666666667 2/27 0.07407407407407407
0.2575714389483134 s per recording
synthetic 0.06666666666666667 0.06666666666666667
synthetic 0.1 0.1
synthetic 0.5 0.5
synthetic 1 1.0
synthetic 2.5 2.4998474214220323
synthetic 3.9 3.9000238038562247
random nan
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/edit.py <<'E'
import json,re
P='entries/yu-2021/reproduce_yu_2021.ipynb'
raw=open(P).read(); n=json.loads(raw); C=n['cells']
def sub(i,old,new):
    s=''.join(C[i]['source']); assert s.count(old)==1,(i,old[:60],s.count(old)); C[i]['source']=s.replace(old,new).splitlines(True)
# trial counts
sub(3,'print("Recordings whose units differ by more than 5 trials:", len(mixed), "of", units.file.nunique())',
 'print("Recordings whose units differ by more than 5 trials:", len(mixed), "of", units.file.nunique())\nprint("Their smallest and largest number of trials, and how many recordings have them:", mixed.value_counts().to_dict())')
sub(4,"the units differ in their number of trials by more than 5 (for example 184 and 503), with no explanation.",
 "the units differ in their number of trials by more than 5, with no explanation. Most mix units of 403 and 503 trials, and two mix 184 and 503.")
# shared spikes
sub(13,'print("SSHK_100 pairs of the same kind:", len(s), s.shared.round(3).tolist())',
 'print("SSHK_100 pairs of the same kind:")\nprint(s.assign(pair=s.file_a + " #" + s.unit_a.astype(str) + " / " + s.file_b + " #" + s.unit_b.astype(str))[["pair", "shared", "type_a", "type_b"]].round(3).to_string(index=False))')
C[14]['source']=(''.join(C[14]['source']).rstrip()+'''
double = set(s.a) | set(s.b)
print("\\nKruskal-Wallis over PRF without the SSHK_100 units that share spikes across recordings:")
for kind in ("RSU", "FSU"):
    g = units[(units.cond == "SSHK_100") & (units.type == kind)]
    k = tfus.kruskal_prf(g[~g.index.isin(double)].norm, g[~g.index.isin(double)].prf)
    print(f"  {kind}: {g.index.isin(double).sum()} left out, chi2 {k.statistic:.2f}, p = {k.pvalue:.3g}")''').splitlines(True)
sub(16,"It involves 13 units, all RSUs.","It involves 13 units, all RSUs.\nTwo pairs of SSHK_100 units from different recordings do the same, sharing 20% and 20.9%.")
sub(17,"No unit shares spikes with a unit of another animal.","No unit shares more than 1.2% of its spikes before onset with a unit of another animal (as a fraction of the\nsmaller unit's spikes), so no copy is filed under another animal.")
# time step
sub(18,'print("\\nUnits by the largest step that divides their times (samples):")',
'''scan = []
for name, g in units.groupby("file"):
    r = g.loc[(g.rate_pre * g.n_trials).idxmax()]
    x = np.concatenate(r.trials)
    scan.append([tfus.largest_step(x[x < 0], r.fs) - tfus.STEPS[r.step_pre], tfus.largest_step(x[x > 0], r.fs) - tfus.STEPS[r.step_post]])
scan = np.abs(np.array(scan))
print(f"Largest step of any size from 1/16 to 4 samples, one unit per recording: within {np.nanmax(scan):.1e} samples of the one below in {(scan < 1e-4).all(axis=1).sum()} of {len(scan)} recordings")
print("\\nUnits by the largest of the steps 1/15, 2/27, 1/12 and 1/10 that divides their times (samples):")''')
sub(19,"The spike times are not on the sampling grid. Before and after onset they are multiples of different steps, one pair of steps\nper recording.",
"The spike times are not on the sampling grid. Before and after onset they are multiples of different steps, one pair of steps\nper recording. A search over all steps up to 4 samples, in one unit of each recording, finds none larger.")
sub(19,"and the shortest interval is the same\n0.135 ms everywhere.","and the shortest interval is the same\n0.135 ms everywhere. That agreement supports the ratios between groups, not the absolute scale, as any common factor would keep it.")
sub(21,"On restored time the three groups of SSHK recordings respond at the same delay, which supports the scale. The tFUS response\nstill comes much later, from 60 ms, close to the end of the 67 ms of ultrasound.",
"""On restored time the three groups of SSHK recordings respond at the same delay. That supports the scale of each group relative to
the others. It does not support the absolute scale, because any common factor would keep them aligned. The tFUS response
still comes much later than the SSHK response, whatever the common factor. On the assumed scale it starts at 60 ms and is largest at 70 ms,
after the 67 ms of ultrasound. In deposited time it starts at 45 ms, within them. Which is right cannot be told from the files.""")
# fig5gh
C[52]['source']=(''.join(C[52]['source']).rstrip()+'''

print("\\nThe claim under each reading (reproduced when both classes have p of 0.05 or more, partially when one does):")
rows = []
for c, cname in CLASSES.items():
    for v, vname in RATES.items():
        p = [tfus.kruskal_prf(g[v], g.prf).pvalue for g in (units[(units.cond == "SSHK_43") & (units[c] == kind)] for kind in ("RSU", "FSU"))]
        rows.append({"classes": cname, "rate": vname, "RSU p": f"{p[0]:.3g}", "FSU p": f"{p[1]:.3g}", "claim": ("not reproduced", "partially reproduced", "reproduced")[sum(q >= 0.05 for q in p)]})
rows = pd.DataFrame(rows)
print(rows.to_string(index=False))
print(rows.claim.value_counts().to_dict())''').splitlines(True)
sub(53,"0.802 for FSUs, and the claim would be reproduced. The outcome rests on the choice of own trials (assumption).",
"""0.802 for FSUs, and the claim would be reproduced. The outcome rests on the choice of own trials (assumption), and also on the rate formula and
the classes. Of the 15 readings 7 would give reproduced, 5 partially reproduced and 3 not reproduced.""")
sub(53,"- Without the 76 copies neither",
"""- With the ratio taken per trial over 67 ms neither class shows an effect (RSU p = 0.152, FSU p = 0.132). Over 50 ms both do (0.0402 and 0.00191).
- With z-scored classes and the main rate neither class shows an effect (RSU p = 0.0952, FSU p = 0.236).
- Without the 76 copies neither""")
sub(56,"and tFUS RSUs do not (42.3 +/- 4.6 against 43.0).","and tFUS RSUs do not (42.3 +/- 4.6 against 43.0). tFUS FSUs do\nrise there (64.7 +/- 4.2 against 57.9), but the criterion is about RSUs.")
sub(59,"with its two shank shams flat.","with its two shank shams below baseline (0.93 and 0.80 times).")
sub(59,"On restored time no animal shows the pattern at both PRFs in either window.",
"On restored time three tFUS recordings rise in the first 50 ms at each PRF\n(animals 5, 9 and 10 at 1500 Hz, animals 2, 4 and 6 at 3000 Hz), and of these only animal 4 at 3000 Hz has no rise under its shank shams. No animal shows the pattern at both PRFs in either window.")
sub(66,"mostly from the end of the deposited window, which on the restored scale lies after the ultrasound.",
"""mostly from the end of the deposited window. If unscaled times are multiples of 0.1 sample (assumption), that part lies after the ultrasound. The
absolute scale is not measured, so whether the tFUS response falls inside or after the ultrasound stays open. No outcome depends on it.

The outcome of fig5gh should carry little weight. It changes with the trials used, the 76 copies, the time scale, the rate formula, the classes and the
correction for multiple tests.""")
sub(66,"- Seven pairs of tFUS units filed under different PRFs share 20% to 38% of their spikes.",
"- Seven pairs of tFUS units and two pairs of SSHK_100 units filed under different PRFs share 20% to 38% of their spikes.")
sub(66,"in deposited time, at 60 and 10 ms in restored time.","in deposited time, at 60 and 10 ms in restored time (assumed scale). The files\n  hold no stimulus record to check the onset against.")
sub(0,"Versions 1 and 2 hold the same single file (id 26670974,\nMD5 9273355423001a311e2d605ac5e9899d), so","Versions 1 and 2 hold the same single file (id 26670974,\nMD5 9273355423001a311e2d605ac5e9899d, printed under Data check), so")
# new cell
new=json.loads(json.dumps(C[3])); new['outputs']=[]; new['execution_count']=None
new['metadata']={'tags':['sanity','finding-isoflurane-level']}
if 'id' in new: new['id']='versions-isoflurane'
new['source']='''# The file listed in versions 1 and 2, and the isoflurane level the archive gives.
for number in (1, 2):
    with fsspec.open(tfus.VERSION_URL.replace("versions/2", f"versions/{number}")) as f:
        v = json.load(f)
    print(f"version {v['version']}:", [(x["id"], x["name"], x["size"], x["computed_md5"]) for x in v["files"]])
    text = " ".join(re.sub("<[^>]+>", " ", v["description"]).split())
    print("  description:", re.findall(r"[^.]*?[0-9.]+-[0-9.]+% isoflurane[^.]*", text))
text = " ".join(archive.read("README.txt").decode("utf-8", "replace").split())
print("README:", re.findall(r"[^.]*?[0-9.]+-[0-9.]+% isoflurane[^.]*", text))'''.splitlines(True)
md=json.loads(json.dumps(C[4])); 
if 'id' in md: md['id']='versions-isoflurane-note'
md['source']='''Both versions list the same file, so every problem found in the data is in both. The archive's description and
the README give 2.5-2% isoflurane, and the paper gives "1.5-2% isoflurane" during recordings (Methods, animal preparation).'''.splitlines(True)
sub(1,"import json\n","import json\nimport re\n")
C[5:5]=[new,md]
ind=len(re.match(r'\{\n( *)',raw).group(1))
open(P,'w').write(json.dumps(n,indent=ind,ensure_ascii=False)+('\n' if raw.endswith('\n') else ''))
Q='entries/yu-2021/tfus.py'; s=open(Q).read()
a='''def time_scales(units):'''
assert s.count(a)==1
s=s.replace(a,'''def largest_step(times, fs, smallest=1 / 16, biggest=4.0):
    """The largest step of any size between the two limits, in samples, of which the first 1000 times are all multiples
    (the same score as time_step, over 0.95), or nan. A search by Fourier transform, so that the steps of STEPS are
    not taken for granted."""
    n = 2**22
    x = np.asarray(times)[:1000] * fs
    x = np.round((x - x.min()) * 256).astype(int)
    score = np.abs(np.fft.rfft(np.bincount(x, minlength=n).astype(np.float32))) / len(x)
    f = np.arange(len(score)) * 256 / n
    hit = np.flatnonzero((score > 0.95) & (f >= 1 / biggest) & (f <= 1 / smallest))
    if not len(hit):
        return np.nan
    near = np.arange(hit[0], hit[0] + 60)  # the first peak
    return 1 / f[near[score[near].argmax()]]


def time_scales(units):''')
open(Q,'w').write(s)
E
python3 $TMPDIR/edit.py && git diff --stat; sed -n 273p paper/*.txt; sed -n 20,33p entries/yu-2021/tfus.py; grep -n "^Animal\|preparation" paper/*.txt | tail -5; sed -n 265,272p paper/*.txt | cut -c1-200
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -i 's/(Methods, animal preparation)/(Methods, Stimulation at primary\\nsomatosensory cortex in rats)/' entries/yu-2021/reproduce_yu_2021.ipynb
sed -i 's/the coarsest step found in the deposit (assumption,/the largest step found in the deposit (assumption,/' entries/yu-2021/tfus.py
grep -n "in rats)" entries/yu-2021/reproduce_yu_2021.ipynb; time python tools/entry.py all entries/yu-2021 2>&1 | tail -30
python3 - <<'E'
import json
n=json.load(open('executed/yu-2021/reproduce_yu_2021.ipynb'))
for i in (5,3,15,16,20,54):
    c=n['cells'][i]; print('==',i,c['metadata'].get('tags'))
    t=''.join(''.join(o.get('text',o.get('data',{}).get('text/plain',''))) for o in c['outputs']); print(t[-1900:])
print(''.join(n['cells'][-1]['outputs'][0]['text']))
E
```

```
203:    "the README give 2.5-2% isoflurane, and the paper gives \"1.5-2% isoflurane\" during recordings (Methods, Stimulation at primary\nsomatosensory cortex in rats)."
Installed kernelspec registry-yu-2021 in executed/yu-2021/.venv/share/jupyter/kernels/registry-yu-2021
0 error(s)
pass  reproduce_yu_2021.ipynb  (157 s)

real	2m54.762s
user	2m47.259s
sys	0m6.759s
== 5 ['sanity', 'finding-isoflurane-level']
version 1: [(26670974, 'tFUS modulation in rat S1.zip', 69953687, '9273355423001a311e2d605ac5e9899d')]
  description: [' All recordings are obtained under 2.5-2% isoflurane anesthesia']
version 2: [(26670974, 'tFUS modulation in rat S1.zip', 69953687, '9273355423001a311e2d605ac5e9899d')]
  description: [' All recordings are obtained under 2.5-2% isoflurane anesthesia']
README: [' All recordings are obtained under 2.5-2% isoflurane anesthesia']

== 3 ['sanity']
.0
         4        4.0   7.0  11.0  14.0   9.0
         5        4.0   7.0   1.0   8.0  16.0
         6        7.0   6.0   8.0   5.0  11.0
[... 116 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import yaml
s=open('attempts/yu-2021-01.yaml').read(); d=yaml.safe_load(s)
for w in range(105,125):
    if yaml.dump(d,sort_keys=False,allow_unicode=True,width=w)==s: print('same at',w)
E
grep -n -i "bonferroni" claims/yu-2021.yaml; grep -n -A32 "id: fig6b-rsu-prf-effect-constant-dc" claims/yu-2021.yaml; sed -n '/^# M6/,/^# M8/p' claims/yu-2021.yaml; grep -n -i "bonferroni" paper/*.txt | grep -o -i ".\{220\}bonferroni.\{120\}"
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -h -i -o ".\{0,200\}bonferroni.\{0,130\}" paper/*.txt | sort -u | cut -c1-360 | head -20; sed -n '/^# M6/,/^# M8/p' claims/yu-2021.yaml; python3 -c "
from math import exp
x=70.61/2;print(exp(-x)*(1+x))"
```

Result: not kept, because it reads the paper's text.

**Agent**

Now the attempt record, README, questions, and a faster version of the step search.

**Agent calls Bash**

```bash
cat > $TMPDIR/rec.py <<'E'
import yaml
P='attempts/yu-2021-01.yaml'; d=yaml.safe_load(open(P)); O={o['claim']:o for o in d['outcomes']}; F=d['findings']
def rep(obj,k,a,b):
    assert obj[k].count(a)==1,(a,obj[k].count(a)); obj[k]=obj[k].replace(a,b)
rep(O['fig3a-mua-time-locked'],'notes','its two shank shams flat)','its two shank shams 0.93 and 0.80 times)')
rep(O['fig3a-mua-time-locked'],'notes','On restored time none shows it at both PRFs in either window.',
 'On restored time three tFUS recordings rise in the first 50 ms at each PRF (animals 5, 9 and 10 at 1500 Hz, 2, 4 and 6 at 3000 Hz), but none shows the pattern at both PRFs in either window.')
rep(O['fig5a-rsu-prf-effect'],'notes','On restored time the deposited window ends','On restored time (assumed absolute scale) the deposited window ends')
rep(O['fig5e-sshk100-rsu-no-effect'],'notes','On restored time p is 0.626 or more.','On restored time p is 0.626 or more. Without the 4 RSUs that share spikes across recordings p is 0.722.')
g=O['fig5gh-sshk43-no-effect']
rep(g,'notes','Without the 76 rescaled copies','The rate formula and the classes change the result too. With the ratio per trial over 67 ms neither class shows an effect (RSU p = 0.152, FSU p = 0.132), over 50 ms both do (0.0402 and 0.00191), and with z-scored classes and the main rate neither does (0.0952 and 0.236). Of the 15 readings of rate and class, 7 would give reproduced, 5 partially reproduced and 3 not reproduced. Without the 76 rescaled copies')
rep(g,'notes','This is not good evidence for or against an effect at 43%.','This is not good evidence for or against an effect at 43%, and the outcome should carry little weight.')
rep(O['supp6ad-firing-only-with-tfus'],'notes','and tFUS RSUs do not (42.3 +/- 4.6 against 43.0).','and tFUS RSUs do not (42.3 +/- 4.6 against 43.0). tFUS FSUs rise there too (64.7 +/- 4.2 against 57.9), but the criterion is about RSUs.')
rep(F[1],'statement','Unrelated trains share','Two pairs of SSHK_100 units do the same (20% and 20.9%, 4 RSUs, animals 9 and 10). Unrelated trains share')
rep(F[1],'statement','does not change the test of Figure 5a.','does not change the tests of Figure 5a and 5e.')
rep(F[3],'statement','On restored time the rise starts','On restored time (assumed scale) the rise starts')
rep(F[7],'statement','(by more than 5 in 26 of 135 recordings, for example 184 and 503)','(by more than 5 in 26 of 135 recordings, 403 and 503 in 21 of them, 184 and 503 in two)')
f=F[8]; v=f.pop('versions'); f['notebook']='reproduce_yu_2021.ipynb'; f['output']='finding-isoflurane-level'; f['versions']=v
R={r['claim']:r for r in d['verifications'][0]['results']}
rep(R['fig5gh-sshk43-no-effect'],'reason','which the claims file does not mention.','which the claims file does not mention. The printed p-values for 5e and 5f are uncorrected (chi-squared of 1.99 and 8.39 with 4 df give 0.74 and 0.078), so it kept the uncorrected reading.')
r=R['fig5a-rsu-posthoc']; r['reason']+=' (Problem 4) The deposit contains Stat_for_Normalized_Spike_Rate.R, which the notebook lists but never prints, cites or compares with its own tests. It is the likeliest source for the open points in M6 and M7 (tail, correction and ANOVA type).'
r['response']+=' The R script is printed in full with the MATLAB script and the README. It uses kruskal.test with no correction and leaves the Wilcoxon tail and the ANOVA open.'
r=R['fig5ab-unit-classes']; r['reason']+=' (Problem 8) In 1502 of 1503 units more than 1% of intervals are below 1 ms, and the median baseline rate is 73 spikes/s. The "single units" are doubtful, which limits what the RSU/FSU results mean even where the numbers reproduce.'
r['response']+=' The data check says that the units are probably not single neurons and that this limits what the results say about cell types. It is a finding in the record.'
r=R['fig5eg-sshk-unit-classes']; r['reason']+=' (Problem 9) The duplicate search covers only units of the same animal, so copies filed under another animal would be missed. Six within-recording pairs sharing more than 20% of spikes are counted but not discussed.'
r['response']+=' The search now covers units of different animals, which share at most 1.2% of their spikes before onset, and the six pairs within a recording are listed and discussed.'

D={ # claim: (reason, response)
'fig5a-rsu-posthoc':('Yes, reproduced. The printed p-values are read as uncorrected, and the match in cell 34 supports this. The assumption is stated and reasonable.','No change.'),
'fig5eg-sshk-unit-classes':('Yes, reproduced. The durations are taken as unscaled, with 99.7% and 99.4% agreement with the labels (cell 43). The assumption is stated and reasonable.','No change.'),
'fig5gh-sshk43-no-effect':('Yes, partially reproduced, low confidence. The assumption is stated and defensible. It departs from the most literal reading of M2, where the deposited code is the main result. That reading gives "reproduced". "The outcome rests on the choice of own trials (assumption)" is incomplete, because cell 52 shows other readings that change the result (RSU p is 0.152 with the ratio per trial over 67 ms, and 0.0952 with z-scored classes; FSU p is 0.00191 with the ratio per trial over 50 ms). The result changes with own trials, copies, time scale, rate formula and correction. The outcome label should carry little weight. M6 and fig5gh still omit that the Figure 5e to h legend describes the Kruskal-Wallis tests as "with Bonferroni correction". The Figure 6b text and legend use similar wording.',
 'Outcome kept. The conclusion and the notes name these readings, and the notebook now prints the outcome under each of the 15 readings of rate and class (7 reproduced, 5 partially reproduced, 3 not reproduced). The summary says the outcome should carry little weight. The question to a reader in questions/yu-2021.yaml stays open, and the wording of Figure 6b was added to it.'),
'supp6ad-firing-only-with-tfus':('Yes, not reproduced. The claims file sets the rule, and the claim fails in both windows and on both time scales (cell 55). On restored time, tFUS FSUs rise in the first 50 ms (64.7 +/- 4.2 against 57.9), and cell 56 does not say so. The criterion concerns RSUs, so the outcome stands. The late tFUS onset cannot be checked without a stimulus record.','The conclusion and the notes state the rise of the tFUS FSUs. The summary says that the files hold no stimulus record to check the onset against.'),
'fig3a-mua-time-locked':('Yes, not reproduced (SSHK part). The dependence on the bin is stated. Cell 59 and the note call animal 2\'s shank shams "flat". They are 0.93 and 0.80 times baseline (cell 58), so they are below baseline. On restored time, three tFUS recordings rise in the first 50 ms at each PRF (cell 58), and cell 59 reports only that no animal shows the full pattern at both PRFs. The late tFUS onset cannot be checked without a stimulus record.','The conclusion and the notes now give the two values in place of "flat", and name the tFUS recordings that rise on restored time. The late onset stays unexplained.'),
'arf-range':('Yes, not reproduced. No assumption flagged. The missing Supplementary Table 1 is disclosed.','No change. The supplement was tried again and the journal\'s site still answered 503.'),
'safety-low-mi-and-heating':('Yes, reproduced. No assumption flagged.','No change.'),
}
plain='Yes, reproduced. No assumption flagged, none needed.'
code=' The script as written gives the same outcomes for the five rate claims (cell 22, cell 40).'
end=' Cell 66 says the fig5a and fig5c effects come mostly from the end of the window, "which on the restored scale lies after the ultrasound". The first half holds whatever the absolute scale. The second half depends entirely on the assumed absolute scale, and the Summary does not say so.'
endr='The summary now says that this rests on an assumed absolute scale, that whether the tFUS response falls inside or after the ultrasound stays open, and that no outcome depends on it.'
D['fig5ab-unit-classes']=(plain,'No change.')
D['fig5a-rsu-prf-effect']=(plain+code+end,endr); D['fig5c-interaction']=(plain+code+end,endr)
D['fig5b-fsu-no-prf-effect']=D['fig5f-sshk100-fsu-no-effect']=(plain+code,'No change.')
D['fig5e-sshk100-rsu-no-effect']=(plain+code+' Cell 13 prints two pairs of SSHK_100 units from different recordings sharing 20% and 20.9% of spikes. No text or finding mentions them.',
 'The two pairs are named in the notebook, the summary and the finding on shared spikes. Without their 4 RSUs p is 0.722.')
res=[]
for o in d['outcomes']:
    c=o['claim']
    why,resp=D.get(c) or ('Yes, data_missing.','No change.')
    if c not in D: assert o['outcome']=='blocked',c
    res.append({'claim':c,'agrees':True,'outcome':o['outcome'],'reason':why,'response':resp})
d['verifications'].append({'date':'2026-12-26','kind':'agent','by':d['verifications'][0]['by'],
'reviewed':"The full executed notebook of the first revision, the helper module, the claims file, the attempt record and the paper's text (round 2). The verifier re-ran nothing. Its report is transcripts/yu-2021/verifier-2-report.md, and the cell numbers are those of the notebook it was given.",
'results':res,
'findings':[
{'finding':1,'agrees':True,'reason':'Shown by cell 12, which prints 76 pairs in animals 1, 2, 5, 6, 8, 9 and 10, all pre-onset spikes, IP and AHP identical, a post-onset ratio of 1.12500 throughout with no trial where SSHK_43 has more spikes, 54 pairs under another PRF and 35 going from RSU to FSU. The link between 1.125 and the two time scales comes from cell 18, not cell 12. The outputs show the same units filed twice. The fewer late spikes fit SSHK_43 being the truncated copy, but they do not prove which condition was really recorded. "critical" is right. One unit is deposited as two, under different conditions and often different PRFs and labels, and nothing in the files says so. The outputs show the problem only in version 2, and printing the version 1 listing would close this.',
 'response':'Severity kept. The statement now says that the files do not show which condition was recorded, and names the cell the factor comes from. The notebook prints the listings of versions 1 and 2, which hold the same file with the same MD5.'},
{'finding':14,'agrees':True,'reason':'Shown by cell 18, which prints all 1,503 units assigned a pair of steps with one pair per recording, ratios of 0.9, 0.8 (292 units) and 0.741 (233 units), matching ratios from shortest intervals and from rates around onset, and the split by PRF in SSHK_43 with SSHK43_Animal6_PRF300 the only exception. The README\'s silence on scaling is shown in cell 6. The window lengths are correctly presented as conditional. "critical" is right. Times before and after onset are on different clocks with no notice. Normalized rates are biased everywhere, and comparisons across PRFs in SSHK_43 are confounded. Comparisons across PRFs within tFUS and within SSHK_100 are unaffected. `time_step` tries only four candidate steps, so "largest step" means the largest of those four. The aligned SSHK delays and the equal 0.135 ms intervals support the relative scales between groups, not the absolute 0.1-sample scale. The outputs show the problem only in version 2, and printing the version 1 listing would close this.',
 'response':'Severity kept. A search over all steps from 1/16 to 4 samples, in one unit of each of the 135 recordings, finds the same steps and none larger. The notebook now says that the aligned delays and the equal intervals support the relative scales only. It prints the listings of versions 1 and 2, which hold the same file with the same MD5. The statement says that comparisons across PRFs within tFUS and within SSHK_100 are not affected.'}]})
rep(F[0],'statement','They cannot be separate recordings at 43%, and nothing in the files says so. The factor equals the ratio of the time scales of the two groups of files (see the finding on time scales).',
 'They cannot be separate recordings, and nothing in the files says so. The files do not show which of the two conditions was recorded. The factor equals the ratio of the time scales of the two groups of files (see the finding on time scales, cell finding-time-scales).')
rep(F[13],'statement','The ratios are measured.','Comparisons across PRFs within tFUS and within SSHK_100 are not affected. The ratios are measured.')
open(P,'w').write(yaml.dump(d,sort_keys=False,allow_unicode=True,width=110))

def ed(p,*prs):
    s=open(p).read()
    for a,b in prs: assert s.count(a)==1,(p,a); s=s.replace(a,b)
    open(p,'w').write(s)
ed('entries/yu-2021/README.md',('It takes about a minute.','It takes about two minutes.'),
 ('variants and decide no outcome. The problems\nthey found','variants and decide no outcome. Their absolute size is assumed, not measured. The problems\nthey found'))
ed('entries/yu-2021/tfus.py',('n = 2**22','n = 2**21'),('hit[0] + 60','hit[0] + 30'))
ed('questions/yu-2021.yaml',
 ('    one (Results, Rat somatosensory cortex, paragraph 8).\n','    one (Results, Rat somatosensory cortex, paragraph 8). The text on Figure 6b uses similar wording for its\n    Kruskal-Wallis test, "significantly different spiking rates of RSUs with Bonferroni correction for multiple\n    comparisons", and its printed values (70.61, 1.69e-14) also agree without a correction.\n'),
 ('Times four it is 0.0861 and the claim would be reproduced.','Times four it is 0.0861 and the claim would be reproduced. The verifier reported\n    the omission again in round 2.'))
nb='entries/yu-2021/reproduce_yu_2021.ipynb'
ed(nb,('Two\\n",\n    "separate recordings cannot give this, so these 76 are not independent recordings at 43%.','Two\\n",\n    "separate recordings cannot give this, so these 76 are not independent recordings. Which of the two conditions was recorded the files do not show.'))
E
python3 $TMPDIR/rec.py && python3 -c "
import yaml;print(len(yaml.safe_load(open('questions/yu-2021.yaml'))['questions']))"
python tools/entry.py all entries/yu-2021 2>&1 | tail; git diff questions entries/yu-2021/README.md entries/yu-2021/reproduce_yu_2021.ipynb; ls tools | grep -i check; grep -nP "—|\brather\b" attempts/yu-2021-01.yaml entries/yu-2021/{README.md,tfus.py} questions/yu-2021.yaml
```

```
Exit code 1
1
Installed kernelspec registry-yu-2021 in executed/yu-2021/.venv/share/jupyter/kernels/registry-yu-2021
0 error(s)
pass  reproduce_yu_2021.ipynb  (133 s)
diff --git a/entries/yu-2021/README.md b/entries/yu-2021/README.md
index b4f7984e..50d0903a 100644
--- a/entries/yu-2021/README.md
+++ b/entries/yu-2021/README.md
@@ -30,10 +30,10 @@ Checks made on the data: file MD5, unit counts by condition and label, animals a
 time range and order, units of IP and AHP, sampling rate, trials per unit, response after onset, spikes shared
 between units, intervals between spikes, the step and scale of the time axis, and the deposited script against the deposited
 table. The spike times before and after onset turned out to be on different scales; results on a restored scale are shown as
-variants and decide no outcome. The problems
+variants and decide no outcome. Their absolute size is assumed, not measured. The problems
 they found, the reasons for each outcome and the differences from the paper's method are in
 [`attempts/yu-2021-01.yaml`](../../attempts/yu-2021-01.yaml).
 
-- `reproduce_yu_2021.ipynb`: the analysis. It takes about a minute.
+- `reproduce_yu_2021.ipynb`: the analysis. It takes about two minutes.
[... 133 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
p='entries/yu-2021/reproduce_yu_2021.ipynb'; s=open(p).read()
for a,b in (("(assumption), that part lies after the ultrasound.","(assumption), most of that part lies after the ultrasound."),
 ('"correction for multiple tests. Units are treated as independent, as in\\n",\n    "the paper,','"correction for multiple tests.\\n",\n    "\\n",\n    "Units are treated as independent, as in the paper,')):
    assert s.count(a)==1,a; s=s.replace(a,b)
open(p,'w').write(s)
E
python tools/entry.py all entries/yu-2021 2>&1 | tail -4
python3 - <<'E'
import json,yaml,re
n=json.load(open('executed/yu-2021/reproduce_yu_2021.ipynb'))
print([''.join(o['text']) for o in n['cells'][20]['outputs']][0][:520]); print(''.join(n['cells'][-2]['source'])[3200:4300])
print(''.join(n['cells'][-1]['outputs'][0]['text']))
d=yaml.safe_load(open('attempts/yu-2021-01.yaml')); v=d['verifications'][1]
print(len(v['results']),sum(r['agrees'] for r in v['results']))
old=yaml.safe_load(__import__('subprocess').check_output(['git','show','HEAD:attempts/yu-2021-01.yaml']))
print([o['outcome'] for o in d['outcomes']]==[o['outcome'] for o in old['outcomes']], [f['kind'] for f in d['findings']]==[f['kind'] for f in old['findings']])
# every decimal in changed conclusions appears in outputs
out=' '.join(''.join(''.join(o.get('text',o.get('data',{}).get('text/plain',''))) for o in c.get('outputs',[])) for c in n['cells'])
miss=set()
for i,c in enumerate(n['cells']):
    if c['cell_type']=='markdown':
        for x in re.findall(r'\d+\.\d{2,}',''.join(c['source'])):
            if x not in out: miss.add((i,x))
print(sorted(miss))
for o in d['outcomes']:
    if o['outcome']!='blocked':
        m=[x for x in re.findall(r'\d+\.\d{2,}(?:e-\d+)?',o['notes']) if x not in out]
        if m: print(o['claim'],m)
E
grep -nP "—|\brather\b" attempts/yu-2021-01.yaml entries/yu-2021/{README.md,tfus.py,reproduce_yu_2021.ipynb} questions/yu-2021.yaml | head; git status --short | grep -v '^??'; date -u
```

```
Installed kernelspec registry-yu-2021 in executed/yu-2021/.venv/share/jupyter/kernels/registry-yu-2021
0 error(s)
pass  reproduce_yu_2021.ipynb  (133 s)
Fraction of times within 0.02 of a whole sample, before and after onset (0.04 for times at random): {'tFUS': [0.066, 0.037], 'SSHK_100': [0.067, 0.037], 'SSHK_43': [0.054, 0.091]}

a, the classes and the
correction for multiple tests.

Units are treated as independent, as in the paper, though they come from ten animals that contribute unevenly.

"Assumption" marks an outcome that rests on a method choice the paper leaves open.

Differences from the paper's method. The normalized rate uses each unit's own trials, where the paper's
script mixes in trials of earlier units. Results on restored time are variants and decide no outcome. The tests are in Python with the same definitions as R's. The two claims on
time-locked firing use pooled or averaged sorted spikes in 50 ms bins, as the paper gives no test for them.

What was found about the dataset:

- Spike times before and after onset were scaled by different factors, and in SSHK_43 the factors go with PRF.
- 76 of 525 SSHK_43 units are SSHK_100 units with the times after onset multiplied by 1.125.
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
grep -o "Largest step of any size[^\"]*" executed/yu-2021/reproduce_yu_2021.ipynb; grep -n -A22 "finding-time-scales$" attempts/yu-2021-01.yaml | tail -12
```

```
Largest step of any size from 1/16 to 4 samples, one unit per recording: within 0.0e+00 samples of the one below in 135 of 135 recordings\n
Largest step of any size from 1/16 to 4 samples, one unit per recording: within {np.nanmax(scan):.1e} samples of the one below in {(scan < 1e-4).all(axis=1).sum()} of {len(scan)} recordings\
627-verifications:
628-- date: '2026-12-26'
629-  kind: agent
630-  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
631-  reviewed: The first executed notebook with the conclusion cells and the summary removed, the helper module and
632-    the claims file. The verifier queried the Figshare API for the file list of version 2 and tested the helpers
633-    on synthetic data. Its report is transcripts/yu-2021/verifier-1-report.md, and the cell numbers are those of
634-    the notebook it was given.
635-  results:
636-  - claim: fig2-pressure-field
637-    agrees: true
638-    outcome: blocked
```

**Agent**

The round-2 revision of `yu-2021-01` is finished. The entry re-runs cleanly (0 errors, notebook 133 s), and I compared the stated numbers with the new outputs. Nothing is committed.

## Outcomes
No outcome changed. The verifier agreed with all 48: 9 reproduced, 1 partially reproduced, 3 not reproduced and 35 blocked. I proposed no changes, so a third round isn't needed.

## Corrected wording
- **Shared spikes across animals:** the text now says no unit shares more than 1.2% of its pre-onset spikes with a unit of another animal.
- **Time scale:** aligned SSHK delays and equal shortest intervals support only the relative scales. The summary now says the absolute scale is assumed, and that whether the tFUS response falls inside or after the ultrasound stays open.
- **fig5gh:** the conclusion names the other readings that change the result and says the outcome should carry little weight.
- **fig3a and supp6ad:** "flat" is replaced by 0.93 and 0.80 times baseline. The rises on restored time that the verifier found missing are now stated.

## Added outputs
- **Versions:** the listings of versions 1 and 2 show the same file with the same MD5. The archive's isoflurane level is printed too.
- **Trial counts:** each mixed recording's range is counted. 21 recordings mix 403 and 503 trials, and two mix 184 and 503.
- **Time step:** a search over all steps from 1/16 to 4 samples, in one unit per recording, finds the same steps and none larger.
- **fig5gh readings:** of 15 readings, 7 give reproduced, 5 partially reproduced and 3 not reproduced.
- **SSHK_100 pairs:** the two pairs sharing spikes are now in the text and the finding. Without those units, fig5e gives p = 0.722.

## Record
- **Round 2:** it is recorded for every claim. Both `critical` findings were agreed and keep their severity, with their limits added to the statements.
- **Round 1:** I added the missing responses to problems 4, 8 and 9, and the verifier's conclusion on the Bonferroni point.
- **Reader question:** the open Bonferroni question now also cites the Figure 6b wording. The claims file is unchanged.

## Not done
- **Supplement and Source Data:** the journal's site still answers 503 and Europe PMC did not respond, so neither was read.
- **Late tFUS onset and absolute time scale:** the deposit has no stimulus record, so neither can be settled. Both are questions for the paper's authors.

## End of run

32 turns, 14 minutes, $2.14 at API prices, result: success.
