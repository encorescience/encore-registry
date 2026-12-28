# decramer-2019 · author-revise-2 · run 52164797734

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/decramer-2019/verifier-2-report.md; ls -R entries/decramer-2019 | head -80; ls transcripts/decramer-2019 questions; git log --stat -1 | head -40
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c99459e9-d4a7-42b2-9c33-3ac2af66d931/tool-results/b36h3uble.txt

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
Sun Dec 27 20:25:21 UTC 2026
# Round 2 verifier report: decramer-2019-01

## 1. Outcomes and assumptions

I agree with all 41 stated outcomes. Counted from the claims file and the attempt record:

| Outcome | Claims |
|---|---|
| reproduced | 10 |
| partially_reproduced | 2 |
| not_reproduced | 2 |
| blocked, data_missing | 25 |
| blocked, metadata_insufficient | 2 |

**Outcomes marked `assumed: true`**

| Claim | Assumption | Stated? | Reasonable? |
|---|---|---|---|
| mua-selectivity-latency | The deposited `se` is over channels and stands in for the paper's undefined standard error | Yes (cells 36, 39; notes) | Yes. The 125 ms holds in all but one of the pooled variants (175 ms, patient 1). It needs shapes and lines pooled, which is stated. |
[... 478 more lines not kept]
```

**Agent calls Bash**

```bash
P=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c99459e9-d4a7-42b2-9c33-3ac2af66d931/tool-results/b36h3uble.txt; wc $P; head -c 25000 $P
```

```
819  8295 50016 /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c99459e9-d4a7-42b2-9c33-3ac2af66d931/tool-results/b36h3uble.txt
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
  understand the claims, but the claims file binds it: it cannot change a
  claim's statement, expected values or criterion. A method detail the file
  lacks it takes from the paper, citing the passage, and it asks a reader
[... 382 more lines not kept]
```

**Agent calls Bash**

```bash
P=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c99459e9-d4a7-42b2-9c33-3ac2af66d931/tool-results/b36h3uble.txt; tail -c +25001 $P
```

**Agent calls Bash**

```bash
wc attempts/decramer-2019-01.yaml; head -c 28000 attempts/decramer-2019-01.yaml
```

```
nts.in`, one or more notebooks, and usually a helper
module.

- **Stream the data** from the archive, at a pinned version of the dataset
  ([archives.md](archives.md)). Do not download files to disk or read local
  paths.
- **Compute every result from the data.** No embedded numbers, arrays or
  images, and no figures read from files.
- **Take every random seed from the claim.** Do not choose one. The seed of a
  claim's generator is `zlib.crc32(b"<paper key>/<claim id>")`, for example
  `np.random.default_rng(zlib.crc32(b"sohn-2019/initial-speed-biased"))`. A
  second generator for the same claim adds 1 to the seed, a third adds 2. Two
  attempts on a claim then start from the same seed, and each claim's section
  has its own generator, so that adding a cell earlier does not change its
  numbers. Never make a generator without a seed.
- **Say how much the seed matters.** A result that depends on random draws (a
  shuffle or permutation test, a bootstrap, a random split, a random start)
  is computed under the claim's seed and under four more: the seed plus 1000,
  2000, 3000 and 4000. Give the range of the measured value over the five in
  the notes. The outcome is the one under the claim's own seed: the criterion
[... 399 more lines not kept]
```

```
944  8017 54027 attempts/decramer-2019-01.yaml
schema_version: 3
id: decramer-2019-01
datasets:
- archive: dryad
  id: qd4vd71
  version: '38603'
  doi: 10.5061/dryad.qd4vd71
  relation: primary
paper: doi:10.1371/journal.pbio.3000280
date: 2026-12-27
entry: decramer-2019
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-6
    protocol: pilot-20
[... 445 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +28001 attempts/decramer-2019-01.yaml
```

```
the criterion's for (a) alone and does not say that (b) fails. The preference
    is defined on the same trials and the selection excludes reversals, so (a) is favored by construction.
  deviations:
  - The longer window is 0 to 800 ms, all the file holds, in place of the whole 1,000 ms presentation.
  - The permutation test was not run.
  - The claim depends on a blocked claim for its selection of units or channels. It is tested all the
    same, because the deposited curves were made on the authors' own selection.
- claim: fig8c-mua-convex
  outcome: blocked
  blocked_by: data_missing
  notebook: reproduce_decramer_2019.ipynb
  output: finding-no-trials
  notes: The deposit holds averages only, with no single trials, spike times or values per single unit
    (cell finding-no-trials). The number of selective sites cannot be counted.
- claim: 3d-latencies
  outcome: blocked
  blocked_by: data_missing
  notebook: reproduce_decramer_2019.ipynb
  output: claim:3d-latencies
  notes: The averages of Figure 8C have no standard error, which the latency criterion needs, and no values
[... 461 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/decramer-2019/README.md entries/decramer-2019/entry.yaml; ls -la executed/decramer-2019 2>&1; cat questions/README.md; ls questions/decramer* ; head -40 questions/ashworth-2025.yaml; grep -n -A45 "fig7-average-rf-bilateral" claims/decramer-2019.yaml; ls paper
```

```
# Decramer et al. (2019) from DRYAD:qd4vd71

Tests the findings of [Decramer et al. (2019)](https://doi.org/10.1371/journal.pbio.3000280) on
[DRYAD:qd4vd71](https://doi.org/10.5061/dryad.qd4vd71) (version id 38603), recordings from two patients with Utah arrays in
the lateral occipital complex. The deposit holds the values behind the figures, not trials or single units, so 14 of the
paper's 41 claims can be tested.

| Claim | Outcome |
|---|---|
| Multi-unit activity becomes selective at 125 ms | Reproduced, on an assumption |
| The LFP shows a broad-band power increase in all four conditions | Reproduced; not established below 30 Hz |
| Average high-gamma power is higher for intact than for scrambled images | Reproduced |
| Single-unit responses rise with stimulus rank, scrambled controls do not (Table 2) | Reproduced |
| Single-unit half-maximum at rank 17 (shapes) and 16 (lines) | Reproduced |
| No single-unit tuning for scrambled controls | Reproduced, on an assumption |
| The same rank tuning in multi-unit activity | Reproduced |
| The same rank tuning in high gamma | Reproduced |
| Best shape 3 to 4 times the worst in high gamma, half-maximum at rank 15 | Partially reproduced |
| No high-gamma tuning for scrambled controls | Not reproduced, on an assumption |
| Neighboring electrodes share little of the shape preference | Reproduced |
[... 188 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/decramer-2019; python3 - <<'E'
import json
nb=json.load(open('reproduce_decramer_2019.ipynb'))
for i,c in enumerate(nb['cells']):
    s=''.join(c['source'])
    if i in (0,3,7,10,11,12,13,14,15,16,17,18,19) or i>=95 or 27<=i<=39 or 57<=i<=73: print(f"\n=== {i} {c['cell_type']} {c.get('metadata',{}).get('tags')}\n{s}")
E
```

```
<persisted-output>
Output too large (47.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c99459e9-d4a7-42b2-9c33-3ac2af66d931/tool-results/b1gd2b9iz.txt

Preview (first 2KB):
=== 0 markdown None
# Reproducing Decramer et al. (2019) from DRYAD:qd4vd71

**Paper.** Decramer T, Premereur E, Uytterhoeven M, Van Paesschen W, van Loon J, Janssen P, Theys T (2019).
Single-cell selectivity and functional architecture of human lateral occipital complex. *PLoS Biology*.
[doi:10.1371/journal.pbio.3000280](https://doi.org/10.1371/journal.pbio.3000280). The claims file was written from the
version of record (PMC6759181).

**Dataset.** [DRYAD:qd4vd71](https://doi.org/10.5061/dryad.qd4vd71), version id 38603. The paper cites the DOI and no
version. This is the only published version. The files are read in place, where the registry stages them; their MD5
digests, the ones Dryad lists, and their SHA-256 are printed below.

**What the dataset is.** The values behind the figures: averages over units, channels or trials. It has no spike times,
no LFP traces, no single trials and no values per single unit. So 14 of the paper's 41 claims can be
tested and 27 are blocked.

[... 25 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i "hemifield\|receptive field" paper/*.txt | cut -c1-600 | head -40
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
head -c 24000 /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c99459e9-d4a7-42b2-9c33-3ac2af66d931/tool-results/b1gd2b9iz.txt | tail -c +2000
```

```
ma-shape-selective` | blocked: data missing |
| `fig6cd-high-gamma-ranking` | tested |
| `fig6cd-high-gamma-range` | tested |
| `fig6cd-scrambled-no-tuning` | tested |
| `high-gamma-scrambling-clustered` | blocked: data missing |
| `mua-scrambling-clustered` | blocked: data missing |
| `fig6-shape-preference-clustered` | tested |
| `fig7a-rf-size` | tested |
| `rf-preferred-hemifield` | blocked: data missing |
| `rf-bilateral-units` | blocked: data missing |
| `fig7-average-rf-bilateral` | tested |
| `fig8b-array-near-stereo-activation` | blocked: metadata insufficient |
| `fig8c-example-neuron` | blocked: data missing |
| `fig8c-3d-selective-units` | blocked: data missing |
| `fig8c-selectivity-across-depth` | tested |
| `fig8c-mua-convex` | blocked: data missing |
| `3d-latencies` | blocked: data missing |
| `high-gamma-3d-selective` | blocked: data missing |
| `fig8d-example-channel` | blocked: data missing |
| `stereo-behavior` | blocked: data missing |
[... 299 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +24001 /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c99459e9-d4a7-42b2-9c33-3ac2af66d931/tool-results/b1gd2b9iz.txt
```

```
annel. The deposited averages are already over the responsive channels, so the claim does not need the
blocked claim it depends on.

**Assumption.** The Methods do not say what the standard error is over. The claims file takes it over trials. The files give one
without a description, which is taken to be over channels and used here, so the test departs from the claims file in this. For shapes and lines pooled, the standard error of the mean of two curves lies between that of
independent curves and that of fully correlated ones; both are shown. Bins stepped by 25 ms cannot be made from 50 ms bins.

=== 37 code ['claim:mua-selectivity-latency']
def pooled(r, kind, how):
    names = [f"shapes_{kind}", f"lines_{kind}"]
    a, s = (np.array([r[n][f] for n in names]) for f in ("avg", "se"))
    return a.mean(0), (np.sqrt((s ** 2).sum(0)) if how == "independent" else s.sum(0)) / 2

def curves(r, stim, how):
    if stim == "pooled":
        return pooled(r, "nsc", how), pooled(r, "scr", how)
    return tuple((r[f"shapes_{k}"]["avg"], r[f"shapes_{k}"]["se"]) for k in ("nsc", "scr"))

t = np.arange(-175, 476, 50.0)
cut = {c: {f: m1[c][f][2:16] for f in ("avg", "se")} for c in la.CONDITIONS}      # patient 1 on patient 2's bins
[... 329 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n -i "hemifield\|average RF\|central visual" paper/*.txt | cut -c1-1500 | head -40; python3 - <<'E'
import json
nb=json.load(open('executed/decramer-2019/reproduce_decramer_2019.ipynb'))
for i in (3,15,18,27,29,36,38,39,58,69,72,90,95):
    c=nb['cells'][i]
    print(f"\n=== {i} {c.get('metadata',{}).get('tags')}")
    for o in c.get('outputs',[]):
        print(''.join(o.get('text') or o.get('data',{}).get('text/plain',''))[:5000])
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
date -u; python3 - <<'E'
import json
nb=json.load(open('entries/decramer-2019/reproduce_decramer_2019.ipynb'))
ex=json.load(open('executed/decramer-2019/reproduce_decramer_2019.ipynb'))
for i in (1,2,20,21,22,23,24,25,26,89,90,91,92,93,94):
    c=nb['cells'][i]
    print(f"\n=== {i} {c['cell_type']} {c.get('metadata',{}).get('tags')}\n{''.join(c['source'])}")
    for o in ex['cells'][i].get('outputs',[]):
        print('---OUT', ''.join(o.get('text') or o.get('data',{}).get('text/plain',''))[:3500])
E
grep -n "def \|STAGED\|md5\|MD5" entries/decramer-2019/loc_arrays.py; grep -rn "8fc6b18cd153" --include=*.yaml --include=*.json --include=*.py . | head; grep -ln "dryad" questions/*.yaml | head; grep -n "questions" tools/*.py | head -20
```

```
Sun Dec 27 20:25:51 UTC 2026

=== 1 code None
import time
import zlib
from concurrent.futures import ProcessPoolExecutor
from itertools import product

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

import loc_arrays as la

pd.set_option("display.width", 220)
pd.set_option("display.max_columns", 40)
pd.set_option("display.max_rows", 200)
pd.set_option("display.max_colwidth", 90)
started = time.time()
[... 325 more lines not kept]
```

**Agent calls Bash**

```bash
f=$(grep -l "answer:" $(grep -ln "^archive\|dryad\|^paper" questions/*.yaml) | xargs grep -L "^dandiset" | head -2); echo $f; head -12 $f; grep -L "answered" questions/*.yaml | head; sed -n '/def figure2_workbook/,/^def /p;/def digests/,/^def /p;/^STAGED/p' entries/decramer-2019/loc_arrays.py; grep -ln "kind: agent" attempts/*.yaml | xargs grep -l "Round 2" | head -3; python3 - <<'E'
import yaml,glob
n=0
for f in sorted(glob.glob('attempts/*.yaml'))[:60]:
    d=yaml.safe_load(open(f)); v=d.get('verifications') or []
    if len(v)>1 and n<2:
        n+=1; print(f,{k:x for k,x in v[1].items() if k!='results'}, v[1]['results'][:2])
E
```

```
questions/allen-2026.yaml questions/alvarez-estevez-2022.yaml
==> questions/allen-2026.yaml <==
# Questions from attempt allen-2026-01 (author, 2026-11-25) about the claims file
# claims/allen-2026.yaml. Each is asked under docs/protocol.md, Author, step 1.6. The attempt applied
# the criteria as written and showed the reading the questions propose as a variant.
dataset: DRYAD:rjdfn2zqz
paper: doi:10.1038/s42003-025-09506-6
questions:
- claim: fig4b-shared-down-sets
  asked: 2026-11-25
  question: The criterion reads "36" as (a) the sets down-regulated in either treatment or (b) all sets
    of the Venn diagram. The Results sentence goes on to cite "the intersect GSEA ridgeplot", and the
    deposited script (squid.zip, R_scritps.Rmd, Figure 4C chunk) plots the sets significant in both
    treatments with showCategory = 36. Should the criterion's readings include the sets significant

==> questions/alvarez-estevez-2022.yaml <==
# Questions from attempt alvarez-estevez-2022-01 (author, 2026-12-03) about the claims file
# claims/alvarez-estevez-2022.yaml. Each is asked under docs/protocol.md, Author, step 1.6. The
# attempt applied the criteria as written and showed the reading the question proposes as a variant.
dataset: PHYSIONET:psg-ipa
[... 48 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la /tmp/dryad/*/* | head; sed -n 1,48p entries/decramer-2019/loc_arrays.py; grep -n -i "digest\|md5" docs/archives.md tools/*.py | head -20
cat > $TMPDIR/a.py <<'E'
import sys; sys.path.insert(0,'entries/decramer-2019')
import numpy as np, loc_arrays as la
np.set_printoptions(linewidth=200,precision=4,suppress=True)
for t,f in (("avg SUA patient 1","Pt1_spikerateSUA.mat"),("avg MUA patient 1","Pt1_spikerateMUA.mat"),("avg MUA patient 2","Pt2_spikerateMUA.mat")):
    r=la.rates(f); b=la.figure2_workbook(t); k=4 if t.endswith("2") else 6
    for c in la.CONDITIONS:
        a,s=r[c]["avg"][k:k+10],r[c]["se"][k:k+10]
        A,S=b[c]["avg"],b[c]["se"]
        print(t,c,"d avg",(A-a),"max",abs(A-a).max(),"d se max",abs(S-s).max())
        if "MUA" in t:
            for i in np.where(np.maximum(abs(A+S-a-s),abs(A-S-a+s))>.001)[0]: print("   bin",i*50,"mat",a[i],s[i],"up",A[i]+S[i],a[i]+s[i],"low",A[i]-S[i],a[i]-s[i])
E
entries_py=$(ls executed/decramer-2019/.venv/bin/python 2>/dev/null); ${entries_py:-python3} $TMPDIR/a.py
```

```
total 1018676
drwxr-xr-x 2 runner runner       4096 Dec 27 17:55 .
drwxr-xr-x 3 runner runner       4096 Dec 27 20:11 ..
-rw-r--r-- 1 runner runner 1025157542 Dec 27 17:55 Neurophysiology_data.zip
-rw-r--r-- 1 runner runner        623 Dec 27 17:55 README_for_Neurophysiology_data.txt
-rw-r--r-- 1 runner runner   17948386 Dec 27 17:54 fMRI_Tmaps_anatomy.zip
"""Loading and measures for DRYAD:qd4vd71 (Decramer et al. 2019), version 38603.

The files are read in place from the directory where the registry stages a Dryad version
(docs/archives/dryad.md), into memory. They hold figure values, not trials.

Where the parameters come from:
- HIGH_GAMMA, 80 to 120 Hz: the claims file (Methods, LFP analysis).
- WINDOWS, 0 to 400 ms and 50 to 300 ms after onset: the two readings of the claims file.
- Rows of the spectra are taken as 1 to 120 Hz in steps of 1 Hz. ASSUMPTION: the files give no
  frequency axis. There are 120 rows and the paper's high-gamma band ends at 120 Hz.
- ONSET, the sample of stimulus onset: ASSUMPTION, derived from the data. Power was divided by its mean
  in the interval before onset (Methods, LFP analysis), so the mean over that interval is exactly 1. In
  patient 1 it is exactly 1 over samples 0 to 199 and in patient 2 over samples 0 to 99, at 1,000 Hz.
- BANDS below 80 Hz: the conventional limits, a standard choice; the paper names no lower bands.
[... 71 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i "175\|workbook\|MD5" transcripts/decramer-2019/verifier-1-report.md; grep -n "finding-\|verifications\|agrees\|'findings'\|\"findings\"" tools/entry.py tools/*.py | head -50; ls schemas schema 2>/dev/null; grep -n -A60 '"verifications"' schema*/attempt*.json | head -120
```

```
16:| mua-selectivity-latency | reproduced | Reading (b), pooled stimuli, gives 125 ms in both patients and combined (cell 25). Shapes alone gives 75 or 175 ms at bin centers. The SE is over channels, not over trials as the claims file says. |
33:I checked the archive through the Dryad API. Version 38603 is the only version listed and has three files. Their MD5 digests match cell 3. The README and the array shapes in cell 5 show no trials, no per-unit tables, no behavior and no CT.
65:3. **[does not affect a conclusion] Unused source discrepancy (cells 13, 25).** Patient 1's `lines_scr` differs from the workbook by up to 0.172 in the 100–150 ms bin, the bin that sets the 125 ms latency. By my estimate the workbook value could move patient 1's pooled latency to 175 ms. Patient 2 and the combined average should still give 125 ms. The workbook version was not run.
97:- **Helpers that read the files.** I did not download the data, so parsing (`rankings`, `rf_maps`, `stereo_curves`) and `place_array` are checked only by reading and by their printed results. Printing the raw rows of each workbook would settle the parsing.
99:- **Patient 1's latency with the workbook values.** This needs the workbook's `lines_scr` row and the latency recomputed from it.
tools/entry.py:291:                n_then, n_now = len(earlier.get("findings") or []), len(attempt.get("findings") or [])
tools/entry.py:292:                numbers = [f.get("finding") for f in rec.get("findings") or []]
tools/entry.py:296:                for f in rec.get("findings") or []:
tools/entry.py:309:            kinds = {f.get("kind") for f in attempt.get("findings") or []}
tools/entry.py:355:        for n, f in enumerate(attempt.get("findings") or [], 1):
tools/entry.py:408:        for item in (attempt.get("findings_review") or {}).get("findings") or []:
tools/entry.py:409:            number, its = item["finding"], attempt.get("findings") or []
tools/entry.py:417:        for r, rnd in enumerate(attempt.get("verific
[... 109 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
nb=json.load(open('executed/decramer-2019/reproduce_decramer_2019.ipynb'))
for i in range(40,57):
    c=nb['cells'][i]
    if c['cell_type']=='markdown': print(i,''.join(c['source'])[:1500],'\n')
E
```

```
40 ## Ranking (Figures 5 and 6, Table 2)

The deposited curves are means over channels at each rank. Rank 1 is the least and rank 20 the most effective stimulus. The
normalization and the response window were fixed by the authors before deposit, so their readings cannot be varied. The same trials
rank the stimuli and give the responses, so a rising curve for the ranked stimuli themselves is expected even without selectivity. 

42 ### fig5-sua-ranking

> shape selectivity was nonetheless robust ... No significant tuning was present for the corresponding scrambled controls (see
> Table 2 for linear regression slopes) 

44 **Result: reproduced.** Both slopes are within tolerance of Table 2, and each is above the slope of its scrambled control with
95% intervals apart. This repeats the paper's regression on the paper's own curve. It does not test the selection, the normalization or
the ranking behind the curve. 

45 ### fig5-half-maximum-rank

> the half-maximum response was measured for rank 17 (shapes) and 16 (lines), and the least-preferred shapes even evoked inhibitory
> responses 

[... 29 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/edit.py <<'E'
import json
P='entries/decramer-2019/reproduce_decramer_2019.ipynb'
raw=open(P).read(); nb=json.loads(raw)
assert json.dumps(nb,indent=1,ensure_ascii=False)+"\n"==raw, "format"
def sub(i,*pairs):
    c=nb['cells'][i]; s=''.join(c['source'])
    for a,b in pairs:
        assert s.count(a)==1,(i,a,s.count(a)); s=s.replace(a,b)
    c['source']=s.splitlines(True)
def app(i,t):
    c=nb['cells'][i]; c['source']=(''.join(c['source']).rstrip("\n")+"\n"+t.strip("\n")).splitlines(True)
sub(0,("digests, the ones Dryad lists, and their SHA-256 are printed below.","and SHA-256\ndigests are printed below, so that they can be compared with the ones Dryad lists; the notebook does not make that comparison."))
app(15,'''
print("\\nThe same comparison for the mean (half the sum of the two rows) and se (half their difference), largest difference over the 10 bins:")
for title, r in blocks.items():
    b, first = la.figure2_workbook(title), 4 if title.endswith("patient 2") else 6
    print(f"   {title:22s}", {c: tuple(round(float(np.abs(b[c][k] - r[c][k][first:first + 10]).max()), 3) for k in ("avg", "se")) for c in la.CONDITIONS}, "(mean, se)")
print("\\nMulti-unit bins that differ, each row of the workbook against the .mat file:")
for title in ("avg MUA patient 1", "avg MUA patient 2"):
    r, b, first = blocks[title], la.figure2_workbook(title), 4 if title.endswith("patient 2") else 6
    for c in la.CONDITIONS:
        a, s = r[c]["avg"][first:first + 10], r[c]["se"][first:first + 10]
        up, down = b[c]["avg"] + b[c]["se"], b[c]["avg"] - b[c]["se"]
        for n in np.where(np.maximum(np.abs(up - a - s), np.abs(down - a + s)) > 0.001)[0]:
            print(f"   {title} {c:11s}{50 * n:3d} ms: upper row {up[n]:.4f} (mean + se is {a[n] + s[n]:.4f}), lower row {down[n]:.4f} (mean - se is {a[n] - s[n]:.4f}, mean is {a[n]:.4f})")
''')
sub(16,('''The two sources are the same for the example unit and, but for five
bins, for the multi-unit averages. The single-unit averages differ slightly in nearly every bin, so they come from two versions of the
analysis. The `.mat` files are used below, with the workbook's values as a check on the multi-unit latency, and no tested claim uses the single-unit averages.''',
'''The two sources are the same for the example unit and, but for five
bins, for the multi-unit averages. In each of the five only one of the two rows is off and the other agrees with the `.mat` file, so the
workbook looks mis-entered there and the averages themselves do not seem to differ. In the first three bins of patient 1's scrambled lines the lower row
holds 0.0934, 0.2218 and 0.0270 where the means are 0.0934, 0.2218 and 0.2700: it seems to hold the mean in place of the mean less `se`, with a
slipped decimal point in the third. Half the sum of the two rows is then not the mean in those bins. The single-unit rows differ in every
bin and in both the mean (by up to 0.055) and `se`, so they may come from two versions of the
analysis. The `.mat` files are used below, with the workbook's values as a check on the multi-unit latency, and no tested claim uses the single-unit averages.'''))
sub(32,("passes in seven of the eight and not for the scrambled lines of patient 2. A\nresponse","passes in seven of the eight and not for the scrambled lines of patient 2.\nIn that condition the mean over 4 to 120 Hz of channels 182 to 268 is not above the simulated noise either (-0.01, against 0.42 in channels 1 to 181). A\nresponse"))
sub(39,('''With the workbook's values, which differ from the `.mat` file in patient 1's scrambled lines in the bin that sets
the latency (0.184 against 0.270, with a larger standard error), every latency is the same.''',
'''With the mean and standard error computed from the workbook's two rows, every latency is the same. They differ from the `.mat` file in
patient 1's scrambled lines in the bin that sets the latency (0.184 against 0.270, with a larger standard error), but that difference is most
likely an artifact of a mis-entered row (see the data check), so it is no evidence of a different average.'''))
sub(59,('''the half-maximum falls at rank 14 under readings (b) and (c),
within one rank of 15.''','''the half-maximum falls at rank 14 under reading (b),
within one rank of 15. Under reading (c) it is at rank 14 when the first rank at or above is taken and at rank 13 when the nearest is, which is
outside the tolerance.'''))
app(72,'''
print("\\nContralateral positions of the average single-unit map: highest value", round(float(maps["avg sua patient 1"][:, :2].max() / maps["avg sua patient 1"].max()), 2), "of the maximum of the map")
''')
sub(73,("the foveal position itself is at 0.08 of the\nmaximum. Both","the foveal position itself is at 0.08 of the\nmaximum. No contralateral position of this map is above half (0 of 10, with or without the filter), so for single units the average field reaches into the\nipsilateral hemifield only. That is what the quoted sentence says and what the criterion asks. The claim's statement, \"both hemifields\", is broader and does not\nhold for the single units; this is put to a reader in `questions/decramer-2019.yaml`. Both"))
app(90,'''
avg = la.rf_maps()["avg sua patient 1"]
high = avg > avg.max() / 2
print(f"Average single-unit map, positions above half of its maximum: {int(high[:, :2].sum())} in columns 1 and 2, {int(high[:, 2].sum())} in the middle one, {int(high[:, 3:].sum())} in columns 4 and 5. "
      f"With the array in the right hemisphere, that is {int(high[:, 3:].sum())} ipsilateral positions if column 5 is the right side and {int(high[:, :2].sum())} if column 1 is")
''')
app(91,"") if False else None
sub(101,("have about half of the printed mean area.","have 35 to 55% of the printed mean area (164 to 258 of 473 square degrees)."),
 ("and the workbook of Figure 2 differs from the `.mat` files.","and the workbook of Figure 2 differs from the `.mat` files in every bin of the single-unit averages and in five bins of the multi-unit ones, where it looks mis-entered."))
s=''.join(nb['cells'][101]['source'])
nb['cells'][23]['metadata']['tags']=['finding-table2']
open(P,'w').write(json.dumps(nb,indent=1,ensure_ascii=False)+"\n")

R='entries/decramer-2019/README.md'; t=open(R).read()
for a,b in (("| The average receptive field includes the fovea and both hemifields | Reproduced, on an assumption |",
 "| The average receptive field includes the fovea and the ipsilateral hemifield (single units, patient 1) or both hemifields (high gamma) | Reproduced, on an assumption |"),
 ("Checks that were made: the files' MD5 digests against Dryad's list, the shape","The average single-unit receptive field has no contralateral position above half of its maximum, and its foveal position is at 0.08 of\nit; a midline position next to the fovea and two ipsilateral ones are above half. The high-gamma maps are above half everywhere, which\nthe normalization makes almost certain.\n\nChecks that were made: the shape"),
 ("against regressions on the deposited means. The","against regressions on the deposited means. The notebook prints the files' MD5 digests; the verifier compared them with Dryad's list,\nand they match. The")):
    assert t.count(a)==1,a; t=t.replace(a,b)
open(R,'w').write(t)
E
python3 $TMPDIR/edit.py && git diff --stat && (time python tools/entry.py all entries/decramer-2019) 2>&1 | tail -20; date -u
```

```
entries/decramer-2019/README.md                    | 11 ++--
 .../decramer-2019/reproduce_decramer_2019.ipynb    | 59 +++++++++++++++++-----
 2 files changed, 53 insertions(+), 17 deletions(-)
Installed kernelspec registry-decramer-2019 in executed/decramer-2019/.venv/share/jupyter/kernels/registry-decramer-2019
0 error(s)
pass  reproduce_decramer_2019.ipynb  (137 s)

real	2m28.652s
user	5m52.628s
sys	0m14.721s
Sun Dec 27 20:29:18 UTC 2026
```

**Agent**

The notebook re-ran cleanly. Next I'm comparing its outputs with the previous numbers and reading the new prints.

**Agent calls Bash**

```bash
python3 - <<'E'
import json
nb=json.load(open('executed/decramer-2019/reproduce_decramer_2019.ipynb'))
def out(i): return ''.join(''.join(o.get('text') or o.get('data',{}).get('text/plain','')) for o in nb['cells'][i].get('outputs',[]))
print(out(15)[-3200:]); print(out(72)[-420:]); print(out(90)[-420:])
for i,s in ((26,'1.7447'),(29,"'lines_scr, 1-181': 0.42, 'lines_scr, 182-268': -0.01"),(38,'0.184'),(58,'3.41'),(69,'164 to 258'),(23,'1.8088'),(27,'1.27'),(30,'')): print(i, s in out(i))
print(out(30)[-1300:])
E
git diff entries/decramer-2019/reproduce_decramer_2019.ipynb | grep -c '^[-+]'
sed -n 255,440p tools/entry.py
```

```
st difference 0.048 in the bin from 50 ms
   avg SUA patient 1     shapes_scr  (from element 7 of avg) bins that differ by more than 0.001: 10/10, largest difference 0.044 in the bin from 300 ms
   avg SUA patient 1     lines_nsc   (from element 7 of avg) bins that differ by more than 0.001: 10/10, largest difference 0.056 in the bin from 300 ms
   avg SUA patient 1     lines_scr   (from element 7 of avg) bins that differ by more than 0.001: 10/10, largest difference 0.049 in the bin from 150 ms
   avg MUA patient 1     shapes_nsc  (from element 7 of avg) bins that differ by more than 0.001:  0/10, largest difference 0.000 in the bin from 250 ms
   avg MUA patient 1     shapes_scr  (from element 7 of avg) bins that differ by more than 0.001:  0/10, largest difference 0.000 in the bin from 0 ms
   avg MUA patient 1     lines_nsc   (from element 7 of avg) bins that differ by more than 0.001:  0/10, largest difference 0.000 in the bin from 400 ms
   avg MUA patient 1     lines_scr   (from element 7 of avg) bins that differ by more than 0.001:  3/10, largest difference 0.172 in the bin from 100 ms
   avg MUA patient 2     shapes_nsc  (from element 5 of avg) bins that differ by more than 0.001:  0/10, largest difference 0.000 in the bin from 200 ms
   avg MUA patient 2     shapes_scr  (from element 5 of avg) bins that differ by more than 0.001:  1/10, largest difference 0.036 in the bin from 100 ms
   avg MUA patient 2     lines_nsc   (from element 5 of avg) bins that differ by more than 0.001:  1/10, largest difference 0.010 in the bin from 0 ms
   avg MUA patient 2     lines_scr   (from element 5 of avg) bins that differ by more than 0.001:  0/10, largest difference 0.000 in the bin from 300 ms

The same comparison for the mean (half the sum of the two rows) and se (half their difference), largest difference over the 10 bins:
   example SUA patient 1  {'shapes_nsc': (0.0, 0.0), 'shapes_scr': (0.0, 0.0), 'lines_nsc': (0.0, 0.0), 'lines_scr': (0.0, 0.0)} (mean, se)
   av
[... 232 more lines not kept]
```

**Agent**

Results are identical to before, and the new prints back the corrected text. Now I'm updating the record and adding the question for a reader.

**Agent calls Bash**

```bash
cat > $TMPDIR/rec.py <<'E'
import yaml
P='attempts/decramer-2019-01.yaml'
raw=open(P).read(); d=yaml.safe_load(raw)
dump=lambda x: yaml.safe_dump(x,sort_keys=False,width=W,allow_unicode=True)
for W in range(90,121):
    if dump(d)==raw: break
else: W=105; print("no exact round trip")
print("width",W)
O={o['claim']:o for o in d['outcomes']}; F=d['findings']
def rep(o,k,a,b):
    assert o[k].count(a)==1,(a,o[k]); o[k]=o[k].replace(a,b)
rep(O['mua-selectivity-latency'],'notes',"The Figure 2 workbook differs from the .mat file in patient 1's scrambled lines (0.184 against 0.270 in the bin at 125 ms); all latencies are the same with its values.",
 "The mean computed from the two rows of the Figure 2 workbook differs from the .mat file in patient 1's scrambled lines (0.184 against 0.270 in the bin at 125 ms), most likely because the workbook's lower row is mis-entered there (finding 9). All latencies are the same with its values.")
b=O['fig3-broadband-response']
rep(b,'notes',"The deposited power is above the noise already in the first 50 ms,","The deposited power is above the noise already in the first 50 ms in every band but the high gamma of patient 2 (1.23 against 1.27),")
rep(b,'notes',"(not patient 2, scrambled lines).","(not patient 2, scrambled lines, where channels 182 to 268 are not above the simulated noise either, at -0.01 against 0.42 in channels 1 to 181).")
b['deviations'][2]+=" In channels 182 to 268 of patient 2 no window has a mean of exactly 1, so onset at sample 100 is assumed for them; their high gamma leaves 1 at the same step as in the other channels, which is consistent with it and does not prove it."
b=O['fig7-average-rf-bilateral']
rep(b,'notes',"so reading (a) fails. Both","so reading (a) fails. No contralateral position of this map is above half (0 of 10; the highest is at 0.31 of the maximum), so for single units the field reaches into the ipsilateral hemifield only. The quoted sentence and the criterion ask for no more, but the claim's statement says both hemifields for the single units too, which these data do not show. That wording is asked of a reader in questions/decramer-2019.yaml. Both")
rep(F[3],'statement',"The side decides whether the average single-unit map reaches into the ipsilateral hemifield.","The side decides whether the average single-unit map reaches into the ipsilateral hemifield (2 positions above half if the columns run from left to right, 0 if they run from right to left).")
F[8]['statement']=("The Figure 2 workbook gives two rows per curve, the mean plus and minus the standard error, and they do not all match the .mat files. For the single units of patient 1 they differ in every bin of all four curves, by up to 0.056 (the means by up to 0.055). For the multi-unit activity they differ in five bins, by up to 0.172 (patient 1, scrambled lines, 100 to 150 ms). In each of the five only one of the two rows is off, so the workbook looks mis-entered there and the averages do not seem to differ. In the first three bins of patient 1's scrambled lines the lower row holds the mean in place of the mean less the standard error, with a slipped decimal point in the third (0.027 for 0.270).")
V=d['verifications'][0]; R={r['claim']:r for r in V['results']}
rep(R['mua-selectivity-latency'],'reason',"the workbook version was not run.","by my estimate the workbook value could move patient 1's pooled latency to 175 ms; the workbook version was not run.")
rep(R['mua-selectivity-latency'],'response',"All are the same as with the .mat files, patient 1 included.","All are the same as with the .mat files, patient 1 included, so the estimate of 175 ms was refuted. The 175 ms appears for pooled stimuli only with the correlated standard error of the scrambled curve, where the .mat values give it too.")
rep(R['fig3-broadband-response'],'response',"one below 30 Hz does not hold under the stricter one.","one below 30 Hz mostly does not hold under the stricter one (beta passes under all five seeds in one of the eight cases, theta under four of five in another, alpha in none).")

base="I agree with all 41 stated outcomes."
DM=base+" (The report lists this one among the 25 blocked as data_missing.)"
reason={
'mua-selectivity-latency':"The assumption is stated and reasonable. The 125 ms holds in all but one of the pooled variants (175 ms, patient 1). It needs shapes and lines pooled, which is stated. The workbook's lower row looks mis-entered; it seems to hold the mean instead of mean - se, with a slipped decimal in the third value. If so, the averages do not differ there, and the \"workbook\" mean and se are artifacts. The latency is the same either way. The record leaves out my round-1 estimate that the workbook values could move patient 1's pooled latency to 175 ms, which cell 38 shows was wrong for the independent standard error.",
'fig3-broadband-response':"It also rests on inferred axes, rows as Hz and onset at sample 100 for patient 2's channels 182-268. The unproved onset for those channels is stated only in cell 11. I would not change the outcome or require the flag. The round-1 point on ratio bias is resolved. \"The deposited power is above the noise already in the first 50 ms\" is not true of patient 2's high gamma, mean 1.23 against 1.27 for noise. \"One below 30 Hz does not hold under the stricter one\" is not fully supported, as beta passes under all five seeds in patient 1's intact lines and theta under four of five in patient 2's scrambled lines. In patient 2's channels 182-268, mean 4-120 Hz power for scrambled lines is not above simulated noise (-0.01), and the text does not say so.",
'fig3-high-gamma-average':base+" The round-1 points are resolved, as far as the files allow. Groups of 10 are in file order, not by electrode. No window is exact for channels 182-268, and high gamma leaves 1 at sample 100; this is stated as consistent, not proved.",
'fig5-sua-ranking':base+" The round-1 point that the ranking claims are a recomputation is resolved.",
'fig6ab-mua-ranking':base+" The round-1 point that the ranking claims are a recomputation is resolved.",
'fig6cd-high-gamma-ranking':base+" The round-1 point that the ranking claims are a recomputation is resolved.",
'fig5-scrambled-no-tuning':"The assumption that Table 2 regressed the 20 rank means is stated and reasonable. 23 of 28 rows match in slope and both bounds.",
'fig6cd-scrambled-no-tuning':"The assumption that Table 2 regressed the 20 rank means is stated and reasonable, for the same reason as for fig5-scrambled-no-tuning (23 of 28 rows match in slope and both bounds).",
'fig6cd-high-gamma-range':base+" Cell 59 says that in patient 1 the half-maximum falls at rank 14 under readings (b) and (c), within one rank of 15. Under (c) the nearest rank is 13, which is outside tolerance. The record's notes give \"13 or 14\" correctly.",
'fig6-shape-preference-clustered':base+" The round-1 point on the neighbor slope of 0.0296 is resolved. It is discussed, and left unexplained.",
'fig7a-rf-size':base+" The field area at a level of 0.5 is resolved; the means are 164 to 292. Cell 101 says the 4 example receptive fields have about half of the printed mean area; the range is 35 to 55% (164 to 258 of 473).",
'fig7-average-rf-bilateral':"The assumption that the workbook's columns run left to right is stated and reasonable. The positions above half, (4,3), (4,4) and (5,5), fit Figure 7A as the claims file describes it. The outcome also needs the lenient fovea reading (b), which is stated. For single units, cell 72 prints 0/10 contralateral positions above half, and neither cell 73 nor the record's notes mention this. They should. The claim's statement says the average field extends into both hemifields for single units and for high-gamma power, and the quoted sentence says only \"the fovea and the ipsilateral hemifield\" for single units. The criterion follows the quote, so the outcome stands, but the statement is broader than the paper.",
'3d-latencies':base+" The round-1 point on the bound is resolved. Both bin readings are scanned.",
'fig1-array-in-loc':base+" The array position on slices is partly resolved. Slices were added but not matched to the paper's figures. Both claims stay blocked.",
'fig8b-array-near-stereo-activation':base+" The array position on slices is partly resolved. Slices were added but not matched to the paper's figures. Both claims stay blocked.",
}
resp={
'mua-selectivity-latency':"Checked and confirmed. The notebook now prints both rows of the workbook against the .mat file for the five bins that differ. In each only one row is off, and in the first three bins of patient 1's scrambled lines the lower row holds the mean. The conclusion, the data check, the notes and finding 9 now say so. The round-1 estimate and its refutation were added to the round-1 record.",
'fig3-broadband-response':"Corrected the sentence on the first 50 ms in the notes and the round-1 response on the bands below 30 Hz. Added the result of channels 182 to 268 for scrambled lines to the conclusion and the notes, and the assumed onset of those channels to the deviations.",
'fig6cd-high-gamma-range':"The conclusion now gives rank 14 under (b), and rank 14 (first at or above) or 13 (nearest, outside the tolerance) under (c).",
'fig7a-rf-size':"The summary now gives 35 to 55% (164 to 258 of 473 square degrees).",
'fig7-average-rf-bilateral':"The conclusion, the notes and the README now say that the average single-unit map has no contralateral position above half (0 of 10), and the README's table no longer says both hemifields for the single units. The highest contralateral value was added to the output. The wording of the statement is asked of a reader in questions/decramer-2019.yaml; the claim is unchanged.",
'fig1-array-in-loc':"No change. The run has the paper's text only and the figures' coordinates are not given, so the slices could not be matched to the figures.",
}
resp['fig8b-array-near-stereo-activation']=resp['fig1-array-in-loc']
d['verifications'].append({'date':'2026-12-27','kind':'agent','by':V['by'],
 'reviewed':"Round 2. The full executed notebook after the round-1 revision, with its conclusions and summary, the helper module, the claims file, the README and the attempt record, with the paper's text. Its report is transcripts/decramer-2019/verifier-2-report.md. The verifier agreed with all 41 outcomes. No finding is rated critical and it would raise none to critical, so the round has no findings to record. It listed seven sentences that the outputs do not fully support, none of which changes an outcome. Those about a claim are answered under it. Of the others, finding 9 (the Figure 2 workbook) is rewritten, and the notebook's header and the README no longer say that the notebook compares the MD5 digests with Dryad's list; the verifier made that comparison in round 1. It also said that findings 4 and 13 cite a cell that does not show everything they state. The cell of finding 4 now prints how the side of the grid changes the average map, and the cell with the value of 1.809 now carries the tag that finding 13 cites. No cell was added, so the cell numbers in its report still hold.",
 'results':[{'claim':c,'agrees':True,'outcome':o['outcome'],'reason':reason.get(c,DM if o.get('blocked_by')=='data_missing' else base),'response':resp.get(c,'No change.')} for c,o in O.items()]})
assert set(reason)|set(resp)<=set(O)
open(P,'w').write(dump(d))
Q={'dataset':'DRYAD:qd4vd71','paper':'doi:10.1371/journal.pbio.3000280','questions':[{'claim':'fig7-average-rf-bilateral','asked':'@D',
'question':"The statement says that the average receptive field \"extends into both hemifields, for single units in patient 1 and for high-gamma power in both patients\". The sentence it quotes gives both hemifields for high gamma only, and \"the fovea and the ipsilateral hemifield\" for the single units. Should the statement say, for the single units, that the average field includes the fovea and the ipsilateral hemifield? The criterion already asks only for an ipsilateral position there.",
'passage':"\"The average RF (rightmost panel in Fig 7A) at the single-neuron level included the fovea and the ipsilateral hemifield. The average RF profile was similar when determined using the high-gamma responses (Fig 7B): in both patients, the high-gamma RF contained the center of the visual field, and visual responses (at >50% of the maximum response) were present both contra- and ipsilaterally. Thus, the average RF in this part of the human LOC was consistently large and bilateral.\" (Results, the paragraph on receptive fields that cites Figure 7.) The last sentence could be read as support for the broader statement.",
'why':"The outcome does not change under the criterion as written, which is met. In the deposited average single-unit map 0 of 10 contralateral positions and 2 of 10 ipsilateral ones are above half of the maximum. If the criterion were brought in line with the statement and asked for a contralateral position in the single-unit map too, only the two high-gamma maps would pass and the claim would be partially reproduced."}]}
s="# Question from attempt decramer-2019-01 (raised by the verifier in round 2, 2026-12-27) about the claims file\n# claims/decramer-2019.yaml. Asked under docs/protocol.md, Author, step 1.6. The attempt applied the criterion as\n# written.\n"+dump(Q).replace("'@D'","2026-12-27")
open('questions/decramer-2019.yaml','w').write(s)
E
cp attempts/decramer-2019-01.yaml $TMPDIR/bak.yaml; python3 $TMPDIR/rec.py && git diff --stat && cat questions/decramer-2019.yaml && grep -nP "—|\brather\b" questions/decramer-2019.yaml attempts/decramer-2019-01.yaml entries/decramer-2019/*.{md,ipynb,py}; (python tools/entry.py check entries/decramer-2019; python tools/entry.py all entries/decramer-2019) 2>&1 | tail; git status --short; date -u
```

```
width 100
 attempts/decramer-2019-01.yaml                     | 339 +++++++++++++++++++--
 entries/decramer-2019/README.md                    |  11 +-
 .../decramer-2019/reproduce_decramer_2019.ipynb    |  59 +++-
 3 files changed, 364 insertions(+), 45 deletions(-)
# Question from attempt decramer-2019-01 (raised by the verifier in round 2, 2026-12-27) about the claims file
# claims/decramer-2019.yaml. Asked under docs/protocol.md, Author, step 1.6. The attempt applied the criterion as
# written.
dataset: DRYAD:qd4vd71
paper: doi:10.1371/journal.pbio.3000280
questions:
- claim: fig7-average-rf-bilateral
  asked: 2026-12-27
  question: The statement says that the average receptive field "extends into both hemifields, for single
    units in patient 1 and for high-gamma power in both patients". The sentence it quotes gives both hemifields
    for high gamma only, and "the fovea and the ipsilateral hemifield" for the single units. Should the
    statement say, for the single units, that the average field includes the fovea and the ipsilateral
    hemifield? The criterion already asks only for an ipsilateral position there.
  passage: '"The average RF (rightmost panel in Fig 7A) at the single-neuron level included the fovea
    and the ipsilateral hemifield. The average RF profile was similar when determined using the high-gamma
[... 30 more lines not kept]
```

**Agent calls Bash**

```bash
ls -ld scripts .idea; ls -A scripts | head; git diff entries/decramer-2019/README.md; python3 - <<'E'
import yaml
a=yaml.safe_load(open('attempts/decramer-2019-01.yaml'));import os
b=yaml.safe_load(open(os.environ['TMPDIR']+'/bak.yaml'))
print([o['outcome'] for o in a['outcomes']]==[o['outcome'] for o in b['outcomes']], len(a['verifications']), len(a['verifications'][1]['results']), len(a['findings'])==len(b['findings']))
E
```

```
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 27 20:09 .idea
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 27 20:09 scripts
scripts
diff --git a/entries/decramer-2019/README.md b/entries/decramer-2019/README.md
index dfba31f1..dc1a3cd2 100644
--- a/entries/decramer-2019/README.md
+++ b/entries/decramer-2019/README.md
@@ -19,7 +19,7 @@ paper's 41 claims can be tested.
 | No high-gamma tuning for scrambled controls | Not reproduced, on an assumption |
 | Neighboring electrodes share little of the shape preference | Reproduced |
 | Receptive fields of 473 square degrees on average | Not reproduced |
-| The average receptive field includes the fovea and both hemifields | Reproduced, on an assumption |
+| The average receptive field includes the fovea and the ipsilateral hemifield (single units, patient 1) or both hemifields (high gamma) | Reproduced, on an assumption |
 | 3D preference is kept at every position in depth | Partially reproduced |
 | Position of the arrays in the fMRI activations (two claims) | Blocked: metadata insufficient |
 | Counts, latencies and tests over units, channels or trials, example units, behavior (25 claims) | Blocked: data missing |
@@ -30,9 +30,14 @@ paper's method.
 The ranking claims start from the deposited means over channels. They show that Table 2 follows from those curves, not that the
 curves follow from the recordings.
 
[... 14 more lines not kept]
```

**Agent**

The round-2 revision of `decramer-2019-01` is finished. The entry re-ran cleanly (137 s), its checks give 0 errors, and nothing is committed.

## Outcomes
No outcome changed and none is proposed for change, so no third round is needed. The verifier agreed with all 41:

| Outcome | Claims |
|---|---|
| Reproduced | 10 |
| Partially reproduced | 2 |
| Not reproduced | 2 |
| Blocked | 27 |

No finding is rated `critical`, so there was none to review.

## Corrected or added
- **Average receptive field:** the notebook, notes and README now say that the single-unit map has no contralateral position above half of its maximum (0 of 10; the highest is 0.31 of it).
- **Question for a reader:** `questions/decramer-2019.yaml` asks about this claim's statement, which says "both hemifields" for single units where the quoted sentence says only the ipsilateral one. The claim itself is unchanged.
- **Figure 2 workbook (finding 9, rewritten):** the verifier's suspicion holds. In each of the five multi-unit bins that differ, only one of the two rows is off. In three of them the row holds the mean where the mean minus the standard error belongs, once with a slipped decimal. The 125 ms latency is unaffected.
- **High-gamma half-maximum:** the conclusion now gives rank 13 or 14 for patient 1 under reading (c), and says that 13 is outside the tolerance.
- **Broad-band response:**
  - The sentences on the first 50 ms and on the bands below 30 Hz are corrected.
  - The missing result for patient 2's channels 182 to 268 is added.
  - The assumed onset for those channels is now listed as a deviation.
- **Smaller fixes:**
  - The example receptive fields are given as 35 to 55% of the printed area.
  - The text no longer says the notebook compares the MD5 digests with Dryad's list; the verifier did that.
  - The cells cited by findings 4 and 13 now show what those findings state.
- **Round-1 record:** it now includes the verifier's 175 ms latency estimate and says it was refuted. I also corrected my reply on the bands below 30 Hz.

## Not done
- **Array slices:** they were not matched to the paper's Figures 1B and 8B. This run had only the paper's text, and the figures' coordinates are not given. Both array-position claims stay blocked.
- **MD5 comparison:** I corrected the wording and did not add the comparison to the notebook.

## End of run

22 turns, 5 minutes, $1.71 at API prices, result: success.
