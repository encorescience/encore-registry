# nardo-2022 · author-revise-1 · run 50742534254

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/nardo-2022/verifier-1-report.md; ls entries/nardo-2022 entries/nardo-2022/*; wc -l docs/protocol.md
```

```
Mon Dec 21 06:29:33 UTC 2026
**A. Outcomes** (16 claims, from the claims file)

| Claim | Outcome | Reason |
|---|---|---|
| sim-detection-accuracy | not_reproduced | Pooled recall is 97–99.5%, inside tolerance, but pooled precision is 69–81% under every reading and seed, against 100 ± 10 (cell 22). At 5 dB precision falls to 51–63%. |
| sim-ae-5db-higher | reproduced | Reading a with the claim's seed gives 6 of 6 comparisons p < 0.05 with 5 dB higher (cell 24). This is fragile: other seeds and readings give 4–5 of 6, and the 10 dB offset tests sit at p 0.02–0.06. |
| sim-ae-decreases-with-snr | reproduced | With the claim's seed, mean and median AE fall at every step for onset and offset under readings a, b and c (cell 26). Under other seeds, 20 dB is still below 5 dB in every run. |
| sim-ae-stable-above-5db | not_reproduced | The 10/15/20 dB Kruskal-Wallis test is significant for offset in all 15 reading×seed runs, and for onset in 12 of 15 (cell 28). |
| sim-td-within-5ms | partially_reproduced | Reading a with the claim's seed gives 12 of 16 values within ±5.5 ms, which meets the partial cut-off (cell 30). Every other seed and reading gives 7–11, and the 5 dB values reach about ±19 ms. |
| table1-td-values | not_reproduced | At most 6 of 8 means are within the reported SD, and 0 of 8 SDs are within 10% in every run (cell 32). The simulated TD SDs (11–76 ms) are 3–10 times the paper's. |
| snr-denoising-improves | reproduced | In all 36 readings all 60 signals rise, and both non-paired tests give p < 0.05 (cell 36). The SNR levels themselves do not match the paper (see the next row). |
| table2-snr-summary | not_reproduced | The best reading has 2 of 6 means and improvements within tolerance and 5 of 14 values overall. No reading reaches half (cell 38). |
| table2-per-subject-snr | not_reproduced | The most subjects with all four values within 10% is 1 of 30, under any reading or matching (cell 40). |
| stride-count | not_reproduced | Both legs give 13,917 cycle
[... 56 more lines not kept]
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/9126de9b-ad55-49e9-90ac-46951d18f0e3/tool-results/b4qgdk04s.txt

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
cat entries/nardo-2022/entry.yaml; cat entries/nardo-2022/README.md | head -80
```

```
schema_version: 1
name: nardo-2022
type: reproduction
title: Muscle co-contraction in the time-frequency domain (Di Nardo et al. 2022)
description: Tests the findings of Di Nardo, Morbidoni, Fioretti and Strazza (2022) on PhysioNet semg
  version 1.0.1, the walking sEMG and footswitch recordings of 31 young adults. It applies the paper's
  CWT coscalogram detector of TA and GL co-contraction and its double-threshold reference to every
  stride, estimates the SNR before and after wavelet denoising, and repeats the simulation study on
  signals generated as the Methods describe.
license: Apache-2.0
python: "3.13"
notebooks:
- path: reproduce_nardo_2022.ipynb
  title: Reproducing Di Nardo et al. (2022) from PhysioNet semg
  runtime_minutes: 3
helpers:
- cocontraction.py
related:
- id: physionet:semg/1.0.1
  relation: uses_data
[... 48 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "^#" docs/protocol.md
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
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 199,420p docs/protocol.md
```

```
## Author

The workflow puts the paper under `paper/`, as for the reader. Read it to
understand the claims, their data and their figures. The claims file still
decides what is tested: do not change a claim's statement, expected values or
criterion. A method detail the claims file lacks is taken from the paper
(step 6).

**Time.** An author run is stopped five hours after it starts, and whatever
is not recorded by then is lost. The prompt says when the run started and the
time by which to finish. Check the clock (`date -u`) between steps. When that
time comes, stop analysing and finish: record each claim not yet tested as
blocked, `too_large` where the computation is what stopped it, saying how far
it got, then write the attempt record and run the entry's checks. A record
with some claims blocked for time is worth more than a run that is cut off.

### 1. Establish what can be tested

Do this before any analysis.

[... 203 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 483,680p docs/protocol.md
```

````
### 4. Lock, check and run

```bash
python tools/entry.py lock entries/<name>
python tools/entry.py all  entries/<name>    # check, then run from a clean environment
```

`lock` pins every package, with its hashes, for the entry's Python version, and records that version as
`python` in entry.yaml (the registry's current one for a new entry). Commit notebooks without outputs. Read the executed copy in
`executed/<name>/` and confirm the conclusions still match the numbers: counts
near a threshold can move when a random split changes.

`run` keeps a stamp of what it ran from beside the executed copies in
`executed/<name>/`. When nothing it reads has changed since (the entry's files,
which name its Python and its datasets' versions), `run` and `all` reuse those
copies, say so, and execute nothing; `--fresh` executes all the same. A run of
yours starts with the executed copies of the entry as it is, when a run of it
was kept, so a session that changes nothing in the entry need not run it
again. Any edit to the entry makes the next `run` a real one.

[... 179 more lines not kept]
````

**Agent calls Bash**

```bash
cat attempts/nardo-2022-01.yaml; ls questions/ | head; cat questions/nardo-2022.yaml 2>/dev/null
```

```
Exit code 1
schema_version: 3
id: nardo-2022-01
datasets:
- archive: physionet
  id: semg
  version: 1.0.1
  doi: 10.13026/grdj-qx06
  relation: primary
paper: doi:10.3390/s22134886
date: 2026-12-21
entry: nardo-2022
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-5
    protocol: pilot-20
[... 167 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/nardo-2022-01.yaml",
 "offset": 95,
 "limit": 170
}
```

```
95	  assumed: true
96	  seed_sensitive: true
97	  notes: Under reading (a) and the claim's seed, 12 of 16 values are within -5.5 to 5.5 ms; the four outside are at
98	    5 dB (onset mean 19.86, median 20.0 ms; offset mean -18.87, median -15.0 ms). Under the other seeds 10, 10, 11 and
99	    10 of 16 are within (not reproduced); readings (b) and (c) give 7 to 10.
100	  deviations:
101	  - Rests on the assumed simulation settings (see sim-detection-accuracy).
102	- claim: table1-td-values
103	  outcome: not_reproduced
104	  notebook: reproduce_nardo_2022.ipynb
105	  output: claim:table1-td-values
106	  measured:
107	  - 19.86
108	  - -2.74
109	  - -1.56
110	  - -4.99
111	  - -18.87
112	  - -2.04
113	  - -1.26
114	  - 4.34
[... 150 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/nardo-2022-01.yaml",
 "offset": 264,
 "limit": 40
}
```

```
264	  deviations:
265	  - The phase split and occurrence measure are the criterion's; the CWT settings are as for same-number-of-intervals.
266	- claim: fig9-max-frequency-swing-higher
267	  outcome: reproduced
268	  notebook: reproduce_nardo_2022.ipynb
269	  output: claim:fig9-max-frequency-swing-higher
270	  assumed: true
271	  notes: Both the mean and the largest swing bar exceed stance in 9 of the 48 combinations shown (threshold reading,
272	    leg, grouping, frequency reading, and a variant keeping only groups present in at least 10% of strides), for
273	    example CWT (a), right leg, five-phase grouping, frequency reading (b) (means 436.4 against 427.0 Hz, largest 450.0
274	    against 449.4 Hz). The first reading gives only the mean (350.6 against 350.0 Hz; largest bars both 450.0 Hz), 31
275	    of 48 give one of the two, and 8 give neither. Many bars sit at 450 Hz, the top of the analysed band, so the
276	    comparison of peaks is limited by the band. Bars range 165 to 450 Hz across subjects under the first reading, and
277	    the median SD over strides within a subject is 78.3 Hz.
278	  deviations:
279	  - Grouping reading (b) of the claims file, clustering onsets in percent of the gait cycle, is run as grouping by the
280	    five phases of fig7 by onset; grouping (a) is stance or swing and order within the phase.
281	  - CWT settings as for same-number-of-intervals.
282	- claim: fig10-min-frequency-variable-in-stance
283	  outcome: reproduced
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
ls claims/ 2>/dev/null | grep nardo; find . -name "*nardo*" -not -path "./.git/*" | head;
```

```
nardo-2022.yaml
./claims/nardo-2022.yaml
./attempts/nardo-2022-01.yaml
./transcripts/nardo-2022
./executed/nardo-2022
./executed/nardo-2022/reproduce_nardo_2022.ipynb
./executed/nardo-2022/.venv/share/jupyter/kernels/registry-nardo-2022
./entries/nardo-2022
./entries/nardo-2022/reproduce_nardo_2022.ipynb
./papers/datasets/nardo-2022.yaml
```

**Agent calls Bash**

```bash
cat claims/nardo-2022.yaml
```

```
# Claims for Di Nardo, Morbidoni, Fioretti and Strazza (2022), Sensors 22(13), 4886,
# doi:10.3390/s22134886, on PhysioNet semg.
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"),
# 2026-12-08, protocol pilot-20 as stated in docs/protocol.md.
#
# Text read: the version of record, open access, as served by Europe PMC (PMC9269699, JATS
# flattened to paper/10.3390-s22134886.txt). Main text, Materials and Methods, Results,
# Discussion, figure legends, Table 1 (time delay on simulated signals) and Table 2 (SNR per
# subject). The paper has no supplement. No PDF was supplied, so Figures 1 to 10 were not seen,
# only their legends and the sentences that cite them; the per-subject values of Figures 7 to 10
# (bar plots) are therefore not available as numbers, and no claim rests on reading them.
#
# Code read: the paper links no code, and the Data Availability Statement names only the
# PhysioNet dataset. Every method below is from the Methods, the legends and the tables.
#
# Data the paper used. (1) Simulated sEMG (Methods 2.2), generated by the authors and not
# deposited: band-limited (80 to 120 Hz) zero-mean Gaussian noise truncated in time to model
# one muscle's activity, plus independent Gaussian background noise; fs = 1000 Hz, 1 s windows;
# four SNR levels (5, 10, 15, 20 dB); pairs of such signals whose overlap is the ground-truth
# co-contraction. (2) Walking data (Methods 2.3) of 30 healthy young adults from the Movement
[... 486 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper/ entries/nardo-2022/ executed/nardo-2022/; wc -l entries/nardo-2022/cocontraction.py; python -c "
import json;nb=json.load(open('entries/nardo-2022/reproduce_nardo_2022.ipynb'))
for i,c in enumerate(nb['cells']):
  print(i,c['cell_type'],c.get('metadata',{}).get('tags'),repr(''.join(c['source'])[:100]))
"
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "entries/nardo-2022/cocontraction.py"
}
```

```
1	"""Loading and measures for Di Nardo et al. (2022) on PhysioNet semg 1.0.1.
2	
3	Dataset: PHYSIONET:semg, version 1.0.1, DOI 10.13026/grdj-qx06, read with wfdb from
4	pn_dir="semg/1.0.1". Paper: doi:10.3390/s22134886.
5	
6	Where each parameter comes from is said beside it:
7	  [claims]   the claims file, claims/nardo-2022.yaml (its header or a criterion);
8	  [paper]    the passage of the paper quoted (author, step 1.6);
9	  [assumed]  an assumption, with the reason;
10	  [standard] a standard choice for a detail that cannot change a result.
11	"""
12	
13	from __future__ import annotations
14	
15	import hashlib
16	import io
17	import urllib.request
18	
19	import numpy as np
20	import pandas as pd
[... 609 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i "sigma\|σ\|truncat\|SNR\|Bonato\|double" paper/10.3390-s22134886.txt | head -60
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
date -u; python -c "
import json;nb=json.load(open('entries/nardo-2022/reproduce_nardo_2022.ipynb'))
for i,c in enumerate(nb['cells']):
  if i in (0,1,15,16,17,19,20,22,25,34,37,39,40,42,45,48,50,52,55,58,61,64,67,70,72,73):
    print('=====',i,c['cell_type']);print(''.join(c['source']))
"
```

```
<persisted-output>
Output too large (33.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/9126de9b-ad55-49e9-90ac-46951d18f0e3/tool-results/bf81wh0m4.txt

Preview (first 2KB):
Mon Dec 21 06:30:30 UTC 2026
===== 0 markdown
# Reproducing Di Nardo et al. (2022) from PhysioNet semg

**Paper.** Di Nardo F, Morbidoni C, Fioretti S, Strazza A (2022). Muscle co-contraction detection in the
time-frequency domain. *Sensors* 22(13), 4886. [doi:10.3390/s22134886](https://doi.org/10.3390/s22134886).
The claims file was written from the version of record (open access, PMC9269699), with no supplement; the
paper links no code.

**Dataset.** [PHYSIONET:semg](https://physionet.org/content/semg/1.0.1/), "Surface electromyographic signals
collected during long-lasting ground walking of young able-bodied subjects", version 1.0.1, DOI
10.13026/grdj-qx06, read anonymously from `https://physionet.org/files/semg/1.0.1/` with `wfdb`
(`pn_dir="semg/1.0.1"`). The paper cites version 1.0.0 (accessed 30 May 2022). Version 1.0.1 is pinned
because it is the latest published version and the one this attempt was asked to read; the data check below
shows that its signal files are byte for byte those of 1.0.0, so the analysis reads the same signals the
paper could have read. The versions differ in two headers: 1.0.1 renames S1 to S01 and corrects the channel
[... 11 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/9126de9b-ad55-49e9-90ac-46951d18f0e3/tool-results/bf81wh0m4.txt"
}
```

```
1	Mon Dec 21 06:30:30 UTC 2026
2	===== 0 markdown
3	# Reproducing Di Nardo et al. (2022) from PhysioNet semg
4	
5	**Paper.** Di Nardo F, Morbidoni C, Fioretti S, Strazza A (2022). Muscle co-contraction detection in the
6	time-frequency domain. *Sensors* 22(13), 4886. [doi:10.3390/s22134886](https://doi.org/10.3390/s22134886).
7	The claims file was written from the version of record (open access, PMC9269699), with no supplement; the
8	paper links no code.
9	
10	**Dataset.** [PHYSIONET:semg](https://physionet.org/content/semg/1.0.1/), "Surface electromyographic signals
11	collected during long-lasting ground walking of young able-bodied subjects", version 1.0.1, DOI
12	10.13026/grdj-qx06, read anonymously from `https://physionet.org/files/semg/1.0.1/` with `wfdb`
13	(`pn_dir="semg/1.0.1"`). The paper cites version 1.0.0 (accessed 30 May 2022). Version 1.0.1 is pinned
14	because it is the latest published version and the one this attempt was asked to read; the data check below
15	shows that its signal files are byte for byte those of 1.0.0, so the analysis reads the same signals the
16	paper could have read. The versions differ in two headers: 1.0.1 renames S1 to S01 and corrects the channel
17	order of its header, and relabels the units of S01 and S21. Files read whole and their SHA-256:
18	`RECORDS` 3fa7f21e9d564a3dae89c35e9e2a40ab2b9c1b34145851504802dbc36a702e25, `Subject_info.csv`
19	3076c0c3d076fc176664788321494dedf4e501eb2b5fec91e811f730ed444cc7, `SHA256SUMS.txt`
20	3f662005d82543bb2c6369ccf6137174d1be39e8dbdab230ba035f5f2c470aba. The WFDB records (`S01` to `S31`, `.hea`
[... 555 more lines not kept]
```

**Agent calls Bash**

```bash
python -c "
import json;nb=json.load(open('executed/nardo-2022/reproduce_nardo_2022.ipynb'))
for i in (16,20,55,58,74):
  c=nb['cells'][i]
  for o in c.get('outputs',[]):
    print('=====',i); print(''.join(o.get('text',''))[:3000])
"
```

```
===== 16
processed 31 records, both legs, in 118 s

===== 16
records used: 30 ; strides: 13917 ; kept by the outlier rule: 12854
stride duration (s), kept: median 1.069 range 0.888 to 1.4
co-contractions by method:
method
cwt_a             40288
cwt_a_mln         41377
cwt_a_nomerge    543830
cwt_b             36610
cwt_c             39201
dt               103361
dt_mln           104095
dt_rawsigma       71694

===== 20
simulated 15 sets of 400 pairs in 50 s; seed 4265122615

[... 78 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/nardo-2022 && ls ../../executed/nardo-2022/.venv/bin | head -30; cat requirements.in
```

```
activate
activate.bat
activate.csh
activate.fish
activate.nu
activate.ps1
activate.xsh
activate_this.py
cffi-gen-src
deactivate.bat
debugpy
debugpy-adapter
f2py
fonttools
idna
ipython
ipython3
jp.py
jsonschema
jupyter
[... 16 more lines not kept]
```

**Agent**

Now I'll add the Bonato-style SNR-adaptive DT to the helper and prototype it on a few records.

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "entries/nardo-2022/cocontraction.py",
 "old_string": "    n2 = len(x) // 2\n    z = (x[: 2 * n2: 2] ** 2 + x[1: 2 * n2: 2] ** 2) / sigma_n ** 2\n    zeta = -2 * np.log(p_zeta)\n    r0 = next(r for r in range(1, m + 1) if stats.binom.sf(r - 1, m, p_zeta) < alpha)\n    hit = (z > zeta).astype(int)",
 "new_string": "    n2 = len(x) // 2\n    z = (x[: 2 * n2: 2] ** 2 + x[1: 2 * n2: 2] ** 2) / sigma_n ** 2\n    if p_zeta == \"snr\":\n        zeta, r0 = bonato_settings(x, sigma_n, m, alpha, fs, min_ms)\n    else:\n        zeta = -2 * np.log(p_zeta)\n        r0 = next(r for r in range(1, m + 1) if stats.binom.sf(r - 1, m, p_zeta) < alpha)\n    hit = (z > zeta).astype(int)"
}
```

```
The file entries/nardo-2022/cocontraction.py has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "entries/nardo-2022/cocontraction.py",
 "old_string": "def double_threshold(x: np.ndarray, sigma_n: float, fs: float = FS, m: int = 15, p_zeta: float = 0.05,",
 "new_string": "def bonato_settings(x: np.ndarray, sigma_n: float, m: int, alpha: float, fs: float = FS,\n                    min_ms: float = 30.0) -> tuple[float, int]:\n    \"\"\"First threshold zeta and r0 set from the noise variance and the SNR, as Bonato et al.\n    (1998) design the detector ([claims] header: \"m and r0 set from the measured noise\n    variance and SNR\"): for each r0 of 1 to m, zeta is the one that gives an overall false\n    alarm alpha, and the pair with the largest detection probability at the signal's SNR is\n    kept. Under signal the pair statistic is chi-square(2) scaled by 1 + SNR (linear). The\n    SNR is estimated from a first pass of the fixed detector (p_zeta = 0.05): the variance\n    inside its activations over sigma_n^2, less 1. [assumed] this estimate of the SNR.\"\"\"\n    first = double_threshold(x, sigma_n, fs, m, 0.05, alpha, min_ms)\n    snr = max(np.var(x[first]) / sigma_n ** 2 - 1, 1e-3) if first.any() else 1.0\n    best = (0.0, None, None)\n    for r0 in range(1, m + 1):\n        # per-test false alarm p with P(Binom(m, p) >= r0) = alpha\n        p = optimize.brentq(lambda q: stats.binom.sf(r0 - 1, m, q) - alpha, 1e-12, 1 - 1e-12)\n        zeta = -2 * np.log(p)\n        pd_ = stats.binom.sf(r0 - 1, m, np.exp(-zeta / (2 * (1 + snr))))\n        if pd_ > best[0]:\n            best = (pd_, zeta, r0)\n    return best[1], best[2]\n\n\ndef double_threshold(x: np.ndarray, sigma_n: float, fs: float = FS, m: int = 15, p_zeta=0.05,"
}
```

```
The file entries/nardo-2022/cocontraction.py has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
sed -i 's/^from scipy import signal, stats$/from scipy import optimize, signal, stats/' cocontraction.py && grep -n "^from scipy" cocontraction.py && cat > $TMPDIR/proto.py <<'EOF'
import sys, time, numpy as np
sys.path.insert(0, '.')
import cocontraction as cc
t0=time.time()
for r in ["S2","S5","S10"]:
    rec = cc.load(r)
    cmap = cc.channel_map(rec.sig_name, cc.classify_channels(rec.d_signal))
    for leg in ("RT",):
        ch = cmap[leg]
        ph = cc.phases_from_levels(cc.foot_levels(rec, ch["baso"]))
        cyc, ok, ph = cc.strides(ph)
        for m in ("TA","GL"):
            x = cc.bandpass(cc.physical(rec, ch[m])); d = cc.denoise(x)
            sb, sd = cc.noise_sigma(x), cc.noise_sigma(d)
            for name, sig, pz in (("densigma",sd,0.05),("raw fixed",sb,0.05),("raw snr",sb,"snr")):
                a = cc.double_threshold(d, sig, p_zeta=pz)
                # activation profile over gait cycle (% cycle, 10 bins)
                prof = np.zeros(10)
                for s,e in cyc[ok]:
                    idx = (np.arange(e-s)*10//(e-s))
                    prof += np.bincount(idx, a[s:e], 10)/np.bincount(idx, minlength=10)
                prof /= ok.sum()
                extra = cc.bonato_settings(d, sig, 15, 0.05) if pz=="snr" else ""
                print(r, leg, m, name, f"active {a.mean():.2f}", np.round(prof,2), extra)
print(time.time()-t0)
EOF
python $TMPDIR/proto.py
```

```
Exit code 1
23:from scipy import optimize, signal, stats
Traceback (most recent call last):
  File "/tmp/claude-1001/proto.py", line 1, in <module>
    import sys, time, numpy as np
ModuleNotFoundError: No module named 'numpy'
```

**Agent calls Bash**

```bash
../../executed/nardo-2022/.venv/bin/python $TMPDIR/proto.py
```

```
entries/nardo-2022/cocontraction.py:111: FutureWarning: pn_dir is deprecated; use 'physionet://semg/1.0.1/S2' as the path instead
  rec = wfdb.rdrecord(record, pn_dir=PN_DIR, physical=False, sampto=sampto)
entries/nardo-2022/cocontraction.py:111: FutureWarning: pn_dir is deprecated; use 'physionet://semg/1.0.1/S5' as the path instead
  rec = wfdb.rdrecord(record, pn_dir=PN_DIR, physical=False, sampto=sampto)
entries/nardo-2022/cocontraction.py:111: FutureWarning: pn_dir is deprecated; use 'physionet://semg/1.0.1/S10' as the path instead
  rec = wfdb.rdrecord(record, pn_dir=PN_DIR, physical=False, sampto=sampto)
S2 RT TA densigma active 0.83 [0.88 0.54 0.57 0.9  0.59 0.81 1.   0.99 0.96 0.99] 
S2 RT TA raw fixed active 0.64 [0.57 0.21 0.2  0.46 0.28 0.61 0.99 0.98 0.93 0.98] 
S2 RT TA raw snr active 0.64 [0.57 0.21 0.19 0.47 0.28 0.58 0.99 0.97 0.93 0.98] (np.float64(11.35990947880281), 1)
S2 RT GL densigma active 0.78 [0.99 0.99 1.   1.   0.87 0.52 0.58 0.38 0.55 0.94] 
S2 RT GL raw fixed active 0.50 [0.88 0.9  0.96 0.99 0.62 0.04 0.02 0.02 0.17 0.54] 
S2 RT GL raw snr active 0.49 [0.87 0.92 0.96 0.99 0.61 0.04 0.01 0.02 0.17 0.52] (np.float64(11.35990947880281), 1)
S5 RT TA densigma active 0.84 [0.79 0.57 0.85 0.99 0.51 0.83 1.   0.99 0.99 1.  ] 
S5 RT TA raw fixed active 0.72 [0.47 0.3  0.67 0.92 0.32 0.77 1.   0.96 0.97 1.  ] 
S5 RT TA raw snr active 0.74 [0.5  0.33 0.69 0.94 0.35 0.78 1.   0.97 0.97 1.  ] (np.float64(7.440679771206205), 2)
S5 RT GL densigma active 0.75 [0.98 0.95 0.98 1.   0.71 0.51 0.59 0.38 0.47 0.88] 
S5 RT GL raw fixed active 0.48 [0.87 0.71 0.88 1.   0.5  0.09 0.16 0.09 0.08 0.38] 
S5 RT GL raw snr active 0.50 [0.89 0.73 0.9  1.   0.52 0.1  0.18 0.09 0.1  0.42] (np.float64(7.440679771206205), 2)
S10 RT TA densigma active 0.87 [0.96 0.76 0.83 0.96 0.9  0.47 1.   0.99 0.99 1.  ] 
S10 RT TA raw fixed active 0.70 [0.9  0.54 0.5  0.61 0.48 0.24 0.98 0.92 0.94 0.99] 
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "double_threshold(" cocontraction.py; sed -n 380,395p cocontraction.py
```

```
369:    first = double_threshold(x, sigma_n, fs, m, 0.05, alpha, min_ms)
382:def double_threshold(x: np.ndarray, sigma_n: float, fs: float = FS, m: int = 15, p_zeta=0.05,
495:            act[(label, m)] = double_threshold(den[(m, mode)], noise_sigma(ref, fs), fs)
502:                a = double_threshold(d, noise_sigma(ref, fs), fs)


def double_threshold(x: np.ndarray, sigma_n: float, fs: float = FS, m: int = 15, p_zeta=0.05,
                     alpha: float = 0.05, min_ms: float = 30.0) -> np.ndarray:
    """Bonato et al. (1998) double-threshold detector, the paper's ref. 36.

    The test statistic is the sum of squares of two successive samples over the noise
    variance, chi-square with 2 degrees of freedom under noise; the first threshold zeta
    gives a per-test false alarm p_zeta; an activation is declared where at least r0 of m
    successive tests exceed zeta, r0 the smallest giving a false alarm below alpha.
    [claims] header: Bonato's settings, false alarm 0.05, activations shorter than 30 ms
    discarded, stated there as an assumption; m = 15 pair tests (15 ms at 2 kHz) and
    p_zeta = 0.05 are [assumed], as the paper gives no values. Returns a boolean mask.
    """
    n2 = len(x) // 2
    z = (x[: 2 * n2: 2] ** 2 + x[1: 2 * n2: 2] ** 2) / sigma_n ** 2
```

**Agent calls Bash**

```bash
../../executed/nardo-2022/.venv/bin/python - <<'EOF'
p='cocontraction.py'; s=open(p).read()
s=s.replace('''    [claims] header: Bonato's settings, false alarm 0.05, activations shorter than 30 ms
    discarded, stated there as an assumption; m = 15 pair tests (15 ms at 2 kHz) and
    p_zeta = 0.05 are [assumed], as the paper gives no values. Returns a boolean mask.
    """''','''    [claims] header: Bonato's settings, false alarm 0.05, activations shorter than 30 ms
    discarded, stated there as an assumption; m = 15 pair tests (15 ms at 2 kHz) is
    [assumed], as the paper gives no value. p_zeta = "snr" sets zeta and r0 from the noise
    variance and the SNR (bonato_settings), the reading of the claims header; a number fixes
    the per-test false alarm (0.05 in the first round of this attempt, kept as a variant).
    sigma_n is the noise SD of the band-passed signal before denoising (noise_sigma): the
    denoised signal's quiet windows hold almost no noise, so a noise SD taken from them sets
    the threshold far too low. Returns a boolean mask.
    """''')
old_cfg = s[s.index('CWT_CONFIGS = {'):s.index('def process_leg')]
new_cfg = '''CWT_CONFIGS = {
    # label: (denoising, threshold reading, minimum run and gap in ms, scale grid)
    "cwt_a": ("sln", "a", 30.0, "base"),
    "cwt_b": ("sln", "b", 30.0, "base"),
    "cwt_c": ("sln", "c", 30.0, "base"),
    "cwt_a_mln": ("mln", "a", 30.0, "base"),
    "cwt_a_nomerge": ("sln", "a", 0.0, "base"),
    "cwt_a_wide": ("sln", "a", 30.0, "wide"),
    "cwt_b_wide": ("sln", "b", 30.0, "wide"),
    "cwt_c_wide": ("sln", "c", 30.0, "wide"),
}
# Scale grids, as (lowest, highest pseudo-frequency in Hz, number of scales): "base" covers the
# band-pass, 20 to 450 Hz ([claims] header); "wide" runs from 10 Hz to the Nyquist frequency, a
# variant to see whether the maximum and minimum frequencies are set by the edges of the grid.
GRIDS = {"base": (20.0, 450.0, 32), "wide": (10.0, 1000.0, 48)}
DT_CONFIGS = {
    # label: (denoising, where the noise SD comes from, first threshold)
    "dt": ("sln", "bandpassed", "snr"),
    "dt_fixed": ("sln", "bandpassed", 0.05),
    "dt_densigma": ("sln", "denoised", 0.05),
    "dt_mln": ("mln", "bandpassed", "snr"),
}


'''
s=s.replace(old_cfg,new_cfg)
s=s.replace('''      snr: one row per muscle, denoising mode and DT mask, with SNR readings (a), (b), (c) of
        the raw (band-passed, not denoised) and of the denoised signal, all with the activation
        mask of the DT on that denoised signal ([assumed]: the same mask for raw and denoised,
        so that only the signal changes); the DT noise SD from the denoised signal itself or
        from the band-passed signal (`mask`);''','''      snr: one row per muscle, denoising mode and DT setting (`dt`: "dt", "dt_fixed" or
        "dt_densigma" of DT_CONFIGS, run on that denoising), with SNR readings (a), (b), (c) of
        the raw (band-passed, not denoised) and of the denoised signal, all with the activation
        mask of the DT on that denoised signal ([assumed]: the same mask for raw and denoised,
        so that only the signal changes), and the share of samples inside activations;''')
old = s[s.index('    act = {}\n    for label, (mode, src) in DT_CONFIGS.items():'):s.index('    snr = pd.DataFrame(snr_rows)')]
new = '''    act = {}
    for mode in ("sln", "mln"):
        for label, (_, src, pz) in DT_CONFIGS.items():
            for m in sig:
                ref = den[(m, mode)] if src == "denoised" else sig[m]
                act[(label, mode, m)] = double_threshold(den[(m, mode)], noise_sigma(ref, fs), fs, p_zeta=pz)
    snr_rows = []
    for m in sig:
        for mode in ("sln", "mln"):
            d = den[(m, mode)]
            for label in ("dt", "dt_fixed", "dt_densigma"):
                a = act[(label, mode, m)]
                row = {"muscle": m, "denoise": mode, "dt": label, "active_frac": float(a.mean())}
                # share of each tenth of the kept strides inside activations, for the timing check
                prof = np.zeros(10)
                for s, e in cyc[ok]:
                    idx = np.arange(e - s) * 10 // (e - s)
                    prof += np.bincount(idx, a[s:e], 10) / np.bincount(idx, minlength=10)
                for i in range(10):
                    row[f"act_{10 * i}"] = float(prof[i] / max(ok.sum(), 1))
                for kind, x in (("raw", sig[m]), ("den", d)):
                    row[f"{kind}_a"] = snr_db(x, a)
                    per = [snr_db(x[s:e], a[s:e]) for s, e in cyc[ok] if 0.05 < a[s:e].mean() < 0.95]
                    row[f"{kind}_b"] = float(np.mean(per)) if per else np.nan
                    row[f"{kind}_c"] = snr_db_floor(x, a, fs)
                snr_rows.append(row)
'''
s=s.replace(old,new)
old = s[s.index('    scales, freqs = scales_for(fs)\n    lens'):s.index('        rows.append((k, label, j, *iv))')]
new = '''    grids = {g: scales_for(fs, *GRIDS[g]) for g in GRIDS}
    lens = cyc[:, 1] - cyc[:, 0]
    nfft = int(2 ** np.ceil(np.log2(lens.max() + 7 * grids["wide"][0].max() + 2))) if len(lens) else 1024
    banks = {g: CWTBank(grids[g][0], nfft) for g in grids}
    rows, srows = [], []
    for k, (s, e) in enumerate(cyc):
        p = ph[s:e]
        first = {q: (int(np.flatnonzero(p >= q)[0]) if (p >= q).any() else e - s) for q in (1, 2, 3)}
        row = {"stride": k, "start": int(s), "stop": int(e), "h_end": first[1], "f_end": first[2],
               "toe_off": first[3], "ok": bool(ok[k])}
        # Clock check: RMS of each denoised muscle in stance and in swing, from the footswitch
        # times as they are and shifted by half the stride.
        half = (e - s) // 2
        for m in ("TA", "GL"):
            x = den[(m, "sln")]
            for tag, off in (("", 0), ("_shift", half)):
                a0, a1 = s + off, e + off
                if a1 <= len(x):
                    seg = x[a0:a1]
                    row[f"{m}_stance{tag}"] = float(np.sqrt(np.mean(seg[:first[3]] ** 2)))
                    row[f"{m}_swing{tag}"] = float(np.sqrt(np.mean(seg[first[3]:] ** 2)))
        srows.append(row)
        if not ok[k]:
            continue
        w = {(mode, g): (banks[g](den[("TA", mode)][s:e]), banks[g](den[("GL", mode)][s:e]))
             for mode, g in {(c[0], c[3]) for c in CWT_CONFIGS.values()}}
        for label, (mode, reading, min_ms, g) in CWT_CONFIGS.items():
            for j, iv in enumerate(coscalogram_intervals(*w[(mode, g)], grids[g][1], reading,
                                                          n_min=int(min_ms * fs / 1000))):
'''
s=s.replace(old,new)
s=s.replace('''        for label in DT_CONFIGS:
            for j, (a0, a1) in enumerate(overlaps(act[(label, "TA")][s:e], act[(label, "GL")][s:e])):''','''        for label, (mode, _, _) in DT_CONFIGS.items():
            for j, (a0, a1) in enumerate(overlaps(act[(label, mode, "TA")][s:e], act[(label, mode, "GL")][s:e])):''')
open(p,'w').write(s)
EOF
grep -n "def scales_for" -A6 cocontraction.py
```

```
236:def scales_for(fs: float, fmin: float = 20.0, fmax: float = 450.0, n: int = 32):
237-    """Scales whose db4 pseudo-frequency (centre frequency times fs over scale, as MATLAB
238-    scal2frq) spans fmin to fmax, log-spaced. [claims] header, a standard choice."""
239-    cf = pywt.central_frequency("db4")
240-    freqs = np.geomspace(fmax, fmin, n)
241-    return cf * fs / freqs, freqs
242-
```

**Agent calls Bash**

```bash
../../executed/nardo-2022/.venv/bin/python - <<'EOF'
p='cocontraction.py'; s=open(p).read()
s=s.replace('''def simulate_muscle(rng, snr: float, centre: float, sd: float, alpha: float, fs: float = SIM_FS,
                    T: float = 1.0):''','''def simulate_muscle(rng, snr: float, centre: float, sd: float, alpha: float, fs: float = SIM_FS,
                    T: float = 1.0, shape: str = "gauss"):''')
s=s.replace('''    the SD of the activity over its support and sigma_n that of the background noise (1).
    """''','''    the SD of the activity over its support and sigma_n that of the background noise (1).

    shape "rect" is the other reading of the passage ("The variation in sigma was achieved
    according to the desired value of the SNR"): sigma is the amplitude SD of the band-limited
    process, set by the SNR, and the process is truncated in time by a rectangular window over
    the same support, centre +- alpha*sd. The ground truth is the same.
    """''')
s=s.replace('''    env = np.exp(-0.5 * ((t - centre) / sd) ** 2) * ((t >= on) & (t <= off))''','''    env = ((t >= on) & (t <= off)).astype(float)
    if shape == "gauss":
        env *= np.exp(-0.5 * ((t - centre) / sd) ** 2)''')
s=s.replace('''def simulate_pair(rng, snr: float, fs: float = SIM_FS):''','''def simulate_pair(rng, snr: float, fs: float = SIM_FS, shape: str = "gauss"):''')
s=s.replace('''    x1, on1, off1 = simulate_muscle(rng, snr, c1, sd1, a1, fs)
    x2, on2, off2 = simulate_muscle(rng, snr, c2, sd2, a2, fs)''','''    x1, on1, off1 = simulate_muscle(rng, snr, c1, sd1, a1, fs, shape=shape)
    x2, on2, off2 = simulate_muscle(rng, snr, c2, sd2, a2, fs, shape=shape)''')
s=s.replace('''                   denoise_mode: str = "sln", fs: float = SIM_FS) -> pd.DataFrame:''','''                   denoise_mode: str = "sln", fs: float = SIM_FS, shape: str = "gauss") -> pd.DataFrame:''')
s=s.replace('''            x1, x2, (g_on, g_off) = simulate_pair(rng, snr, fs)''','''            x1, x2, (g_on, g_off) = simulate_pair(rng, snr, fs, shape)''')
s=s.replace('''    CWT over 20 to 450 Hz, the 1% rule over the whole 1 s window."""''','''    CWT over 20 to 450 Hz, the 1% rule over the whole 1 s window. shape is that of
    simulate_muscle."""''')
open(p,'w').write(s)
EOF
grep -n "shape" cocontraction.py | head -20
```

```
149:    ph = np.full(lv.shape, 3)
229:    that give the wavelet's shape."""
355:    e = (x[: k * n].reshape(k, n) ** 2).mean(axis=1)
597:                    T: float = 1.0, shape: str = "gauss"):
609:    shape "rect" is the other reading of the passage ("The variation in sigma was achieved
621:    if shape == "gauss":
630:def simulate_pair(rng, snr: float, fs: float = SIM_FS, shape: str = "gauss"):
646:    x1, on1, off1 = simulate_muscle(rng, snr, c1, sd1, a1, fs, shape=shape)
647:    x2, on2, off2 = simulate_muscle(rng, snr, c2, sd2, a2, fs, shape=shape)
652:                   denoise_mode: str = "sln", fs: float = SIM_FS, shape: str = "gauss") -> pd.DataFrame:
658:    CWT over 20 to 450 Hz, the 1% rule over the whole 1 s window. shape is that of
667:            x1, x2, (g_on, g_off) = simulate_pair(rng, snr, fs, shape)
```

**Agent calls Bash**

```bash
cat > $TMPDIR/p2.py <<'EOF'
import sys, time, numpy as np, pandas as pd, warnings
warnings.filterwarnings("ignore")
sys.path.insert(0, '.')
import cocontraction as cc
t0=time.time()
snr, st, co, ch = cc.process_all(["S2"], legs=("RT",))
print("process S2 RT", time.time()-t0)
print(snr[["muscle","denoise","dt","active_frac","raw_a","den_a"]])
print(co.groupby("method").size())
w = co[co.method.str.endswith("wide")]
print(w.groupby("method")[["fmax","fmin","fmax_b","fmin_b"]].describe().T.round(1))
b = co[co.method.isin(["cwt_a","cwt_b","cwt_c"])]
print(b.groupby("method")[["fmax","fmin","fmax_b","fmin_b"]].mean())
for shape in ("gauss","rect"):
  for nm in (30.0, 0.0):
    t0=time.time()
    df = cc.run_simulation(123, n_pairs=50, reading="a", shape=shape, n_min_ms=nm)
    g=df.groupby("snr")
    m=df[df.matched]
    print(shape, nm, time.time()-t0, "prec", (100*g.tp.sum()/g.on.count()).round(1).tolist(), "rec", (2*m.groupby("snr").pair.nunique()).tolist(),
      "TDsd on", m.groupby("snr").td_on.std().round(1).tolist(), "off", m.groupby("snr").td_off.std().round(1).tolist(),
      "TDmean on", m.groupby("snr").td_on.mean().round(1).tolist(), m.groupby("snr").td_off.mean().round(1).tolist())
EOF
../../executed/nardo-2022/.venv/bin/python $TMPDIR/p2.py 2>&1 | grep -v pn_dir
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/p2.py", line 4, in <module>
    import cocontraction as cc
  File "entries/nardo-2022/cocontraction.py", line 561
    rows.append((k, label, j, *iv))
IndentationError: expected an indented block after 'for' statement on line 559
```

**Agent calls Bash**

```bash
sed -n 555,566p cocontraction.py
```

```
continue
        w = {(mode, g): (banks[g](den[("TA", mode)][s:e]), banks[g](den[("GL", mode)][s:e]))
             for mode, g in {(c[0], c[3]) for c in CWT_CONFIGS.values()}}
        for label, (mode, reading, min_ms, g) in CWT_CONFIGS.items():
            for j, iv in enumerate(coscalogram_intervals(*w[(mode, g)], grids[g][1], reading,
                                                          n_min=int(min_ms * fs / 1000))):
        rows.append((k, label, j, *iv))
        for label, (mode, _, _) in DT_CONFIGS.items():
            for j, (a0, a1) in enumerate(overlaps(act[(label, mode, "TA")][s:e], act[(label, mode, "GL")][s:e])):
                rows.append((k, label, j, a0, a1, np.nan, np.nan, np.nan, np.nan))
    cocos = pd.DataFrame(rows, columns=["stride", "method", "n", "on", "off", "fmax", "fmin", "fmax_b", "fmin_b"])
    return snr, pd.DataFrame(srows), cocos
```

**Agent calls Bash**

```bash
sed -i '561s/^        rows.append((k, label, j, \*iv))/                rows.append((k, label, j, *iv))/' cocontraction.py && sed -n 561p cocontraction.py && ../../executed/nardo-2022/.venv/bin/python $TMPDIR/p2.py 2>&1 | grep -v pn_dir
```

```
rows.append((k, label, j, *iv))
process S2 RT 3.982679843902588
   muscle denoise           dt  active_frac      raw_a      den_a
0      TA     sln           dt     0.635108  22.294065  25.352588
1      TA     sln     dt_fixed     0.639432  22.398292  25.542299
2      TA     sln  dt_densigma     0.833640  24.951578  30.821691
3      TA     mln           dt     0.405838  16.615651  26.236368
4      TA     mln     dt_fixed     0.395657  16.261098  25.147390
5      TA     mln  dt_densigma     0.830772  19.034305  47.170019
6      GL     sln           dt     0.494746  26.312434  30.599718
7      GL     sln     dt_fixed     0.499605  26.390748  30.813568
8      GL     sln  dt_densigma     0.783238  27.329049  35.725797
9      GL     mln           dt     0.292761  22.331671  33.519762
10     GL     mln     dt_fixed     0.287197  22.141493  32.708411
11     GL     mln  dt_densigma     0.826386  23.690888  54.272493
method
cwt_a             831
cwt_a_mln         633
cwt_a_nomerge    9212
cwt_a_wide        812
[... 51 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; ../../executed/nardo-2022/.venv/bin/python -c "
import json;nb=json.load(open('reproduce_nardo_2022.ipynb'))
for i in (5,28,31):
    print('=====',i);print(''.join(nb['cells'][i]['source']))
"
```

```
Mon Dec 21 06:32:50 UTC 2026
===== 5
old = cc.checksums("1.0.0").set_index("path").sha256
new = sums.set_index("path").sha256
print("Files only in 1.0.0:", sorted(set(old.index) - set(new.index)))
print("Files only in 1.0.1:", sorted(set(new.index) - set(old.index)))
print("Same path, different content:", [p for p in old.index.intersection(new.index) if old[p] != new[p]])
dat_old = {p.replace("S1.", "S01."): v for p, v in old.items() if p.endswith(".dat")}
print("Every .dat identical between versions (S1 renamed S01):",
      all(dat_old[p] == new[p] for p in new.index if p.endswith(".dat")))
===== 28
def ae_trend(df):
    s = sim_summary(df)
    res = {}
    for q in ("on", "off"):
        mean, med = s[f"AE {q} mean"].values, s[f"AE {q} median"].values
        res[q] = {"mean": np.round(mean, 2), "median": np.round(med, 2),
                  "falls every step": bool(np.all(np.diff(mean) < 0) and np.all(np.diff(med) < 0)),
                  "20 dB below 5 dB": bool(mean[-1] < mean[0] and med[-1] < med[0])}
    return res
[... 18 more lines not kept]
```

**Agent calls Bash**

```bash
../../executed/nardo-2022/.venv/bin/python -c "
import json;nb=json.load(open('reproduce_nardo_2022.ipynb'))
for i in (3,8,13,17):
    print('=====',i);print(''.join(nb['cells'][i]['source'])[:1500])
" | grep -n "heads"
```

```
16:heads = []
19:    heads.append({"record": r, "fs": h.fs, "n_sig": h.n_sig, "minutes": round(h.sig_len / h.fs / 60, 2),
21:heads = pd.DataFrame(heads)
22:print("\nSampling rates:", heads.fs.unique(), "; channels per record:", heads.n_sig.unique())
23:print("Recording length (min): median", heads.minutes.median(), "range", heads.minutes.min(), "to", heads.minutes.max())
24:print(heads[["record", "fs", "minutes", "units"]].to_string(index=False))
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/nb && cat > $TMPDIR/nb/edit1.py <<'PYEOF'
import json
P = "reproduce_nardo_2022.ipynb"
nb = json.load(open(P))
C = nb["cells"]

def src(i):
    return "".join(C[i]["source"])

def setsrc(i, s):
    C[i]["source"] = s.splitlines(keepends=True)

def rep(i, old, new):
    s = src(i)
    assert old in s, (i, old[:60])
    setsrc(i, s.replace(old, new))

def code(s, tags=None):
    c = {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": s.splitlines(keepends=True)}
    if tags:
        c["metadata"]["tags"] = tags
    return c

def md(s):
    return {"cell_type": "markdown", "metadata": {}, "source": s.splitlines(keepends=True)}

inserts = {}  # index -> list of cells to insert after that index

# ---- processing
rep(15, "with the DT reference under its variants (`cc.DT_CONFIGS`). One record\nis read at a time.",
    "with the DT reference under its variants (`cc.DT_CONFIGS`). Readings (a) to (c) are also run on a\n"
    "wider grid of scales, 10 Hz to the Nyquist frequency of 1000 Hz (`cwt_*_wide`), to see whether the frequency\n"
    "measures are set by the edges of the grid. One record is read at a time.")

# ---- simulation
rep(19, "five simulation claims, which depend on sim-detection-accuracy. Its seed is that claim's; it is also run\nunder the seed plus 1000 to 4000.",
    "five simulation claims, which depend on sim-detection-accuracy. Its seed is that claim's; it is also run\n"
    "under the seed plus 1000 to 4000.\n\n"
    "Methods 2.2 can be read two ways. The reading adopted here takes sigma as the SD in time of a Gaussian\n"
    "envelope truncated at plus or minus alpha sigma: the paper gives the \"time support, 2 x alpha x sigma, of the\n"
    "Gaussian distribution\", which has units of time only if sigma does, Figure 2 draws the \"Truncated Gaussian\n"
    "function\" over each signal, and the ground truth is \"the start and the end of the truncated Gaussian\n"
    "function\". The other reading takes sigma as the amplitude SD of the band-limited process, set by the SNR\n"
    "(\"The variation in sigma was achieved according to the desired value of the SNR\"), truncated in time by a\n"
    "rectangular window over the same support. It is run as a variant (`shape=\"rect\"`) under the same seeds, and\n"
    "the 1% rule without the 30 ms merging is run under the claim's seed.")
setsrc(20, '''SEED = zlib.crc32(b"nardo-2022/sim-detection-accuracy")
SEEDS = (0, 1000, 2000, 3000, 4000)
t0 = time.time()
sims = {(r, s): cc.run_simulation(SEED + s, n_pairs=100, reading=r) for r in "abc" for s in SEEDS}
sims_rect = {(r, s): cc.run_simulation(SEED + s, n_pairs=100, reading=r, shape="rect") for r in "abc" for s in SEEDS}
sims_nomerge = {r: cc.run_simulation(SEED, n_pairs=100, reading=r, n_min_ms=0.0) for r in "abc"}
ENVS = (("Gaussian envelope", sims), ("rectangular truncation", sims_rect))
print(f"simulated {len(sims) + len(sims_rect) + len(sims_nomerge)} sets of 400 pairs in {time.time() - t0:.0f} s; seed {SEED}")


def sim_summary(df):
    m = df[df.matched]
    g = df.groupby("snr")
    out = pd.DataFrame({
        "pairs": g.pair.nunique(),
        "detected": m.groupby("snr").pair.nunique(),
        "detections": g.on.count(),
        "true_pos": g.tp.sum()})
    out["recall %"] = 100 * out.detected / out.pairs
    out["precision %"] = 100 * out.true_pos / out.detections
    # at most one true positive per pair: a burst split in two counts once
    out["strict precision %"] = 100 * out.detected / out.detections
    for q in ("on", "off"):
        out[f"TD {q} mean"] = m.groupby("snr")[f"td_{q}"].mean()
        out[f"TD {q} SD"] = m.groupby("snr")[f"td_{q}"].std()
        out[f"TD {q} median"] = m.groupby("snr")[f"td_{q}"].median()
        out[f"AE {q} mean"] = m.groupby("snr")[f"td_{q}"].apply(lambda v: v.abs().mean())
        out[f"AE {q} median"] = m.groupby("snr")[f"td_{q}"].apply(lambda v: v.abs().median())
    return out
''')
inserts[20] = [code('''# One simulated pair under each reading of Methods 2.2 at 10 dB, drawn as Figure 2 of the paper draws it:
# the two signals, the ground-truth co-contraction (shaded) and the CWT intervals, reading (a) (black).
fig, axes = plt.subplots(2, 1, figsize=(9, 5), sharex=True)
scales, freqs = cc.scales_for(cc.SIM_FS)
bank = cc.CWTBank(scales, 4096)
for ax, (shape, name) in zip(axes, (("gauss", "Gaussian envelope"), ("rect", "rectangular truncation"))):
    rng = np.random.default_rng(SEED + 1)   # the claim's second generator
    x1, x2, (g_on, g_off) = cc.simulate_pair(rng, 10, shape=shape)
    d1, d2 = (cc.denoise(cc.bandpass(x, cc.SIM_FS)) for x in (x1, x2))
    iv = cc.coscalogram_intervals(bank(d1), bank(d2), freqs, "a", n_min=30)
    t = np.arange(len(x1))
    ax.plot(t, x1 + 12, lw=0.5)
    ax.plot(t, x2 - 12, lw=0.5)
    ax.axvspan(g_on, g_off, color="gold", alpha=0.4)
    for s, e, *_ in iv:
        ax.plot([s, e], [0, 0], color="k", lw=3)
    ax.set_title(f"{name}, 10 dB", fontsize=9)
    print(f"{name}: ground truth {g_on} to {g_off} ms; detected", [(int(s), int(e)) for s, e, *_ in iv])
axes[1].set_xlabel("ms")
plt.show()
''')]

setsrc(22, '''def pooled_row(df):
    summ = sim_summary(df)
    return {"recall %": 100 * summ.detected.sum() / summ.pairs.sum(),
            "precision %": 100 * summ.true_pos.sum() / summ.detections.sum(),
            "strict precision %": 100 * summ.detected.sum() / summ.detections.sum()}


cols = ["pairs", "detected", "detections", "true_pos", "recall %", "precision %", "strict precision %"]
pooled = pd.DataFrame([{"envelope": env, "reading": r, "seed": SEED + s, **pooled_row(S[(r, s)])}
                       for env, S in ENVS for r in "abc" for s in SEEDS])
for r in ("a", "b", "c"):
    print(f"reading {r}, claim's seed, per SNR:")
    print(sim_summary(sims[(r, 0)])[cols].round(1).to_string())
print("\\npooled over SNRs, every reading and seed:")
print(pooled.round(1).to_string(index=False))
print("\\nrange over the five seeds:")
print(pooled.groupby(["envelope", "reading"])[["recall %", "precision %", "strict precision %"]].agg(["min", "max"]).round(1).to_string())
print("\\nrectangular truncation, reading (a), claim's seed, per SNR:")
print(sim_summary(sims_rect[("a", 0)])[cols].round(1).to_string())
print("\\nwithout the 30 ms merging (Gaussian envelope, claim's seed):")
for r in "abc":
    print(f"reading {r}:", {k: round(v, 1) for k, v in pooled_row(sims_nomerge[r]).items()},
          "; precision per SNR", sim_summary(sims_nomerge[r])["precision %"].round(1).tolist())
print("\\nexpected: recall 100 +- 10 %, precision 100 +- 10 %")
''')

setsrc(25, '''def ae_tests(df):
    m = df[df.matched]
    out = []
    for q in ("on", "off"):
        a5 = m[m.snr == 5][f"td_{q}"].abs()
        for snr in (10, 15, 20):
            b = m[m.snr == snr][f"td_{q}"].abs()
            test, p = cc.compare(a5, b)
            out.append({"event": q, "vs": snr, "AE 5 dB mean": a5.mean(), "AE other mean": b.mean(),
                        "AE 5 dB median": a5.median(), "AE other median": b.median(), "test": test, "p": p,
                        "holds": p < 0.05 and a5.mean() > b.mean()})
    return pd.DataFrame(out)


for r in ("a", "b", "c"):
    t = ae_tests(sims[(r, 0)])
    print(f"reading {r}, claim's seed:")
    print(t.round(4).to_string(index=False))
    print("comparisons that hold:", int(t.holds.sum()), "of 6\\n")
for env, S in ENVS:
    print(f"comparisons that hold (of 6), by seed and reading, {env}:")
    print(pd.DataFrame({r: [int(ae_tests(S[(r, s)]).holds.sum()) for s in SEEDS] for r in "abc"},
                       index=[SEED + s for s in SEEDS]).to_string())
''')

setsrc(28, '''def ae_trend(df):
    s = sim_summary(df)
    res = {}
    for q in ("on", "off"):
        mean, med = s[f"AE {q} mean"].values, s[f"AE {q} median"].values
        res[q] = {"mean": np.round(mean, 2), "median": np.round(med, 2),
                  "falls every step": bool(np.all(np.diff(mean) < 0) and np.all(np.diff(med) < 0)),
                  "20 dB below 5 dB": bool(mean[-1] < mean[0] and med[-1] < med[0])}
    return res


for env, S in ENVS:
    print(f"{env}:")
    for r in ("a", "b", "c"):
        for s in SEEDS:
            res = ae_trend(S[(r, s)])
            print(f"reading {r} seed {SEED + s}:", {q: (v["falls every step"], v["20 dB below 5 dB"]) for q, v in res.items()})
        print(f"  claim's seed, AE (ms) at 5, 10, 15, 20 dB:", ae_trend(S[(r, 0)]))
''')

setsrc(31, '''for env, S in ENVS:
    print(f"{env}:")
    for r in ("a", "b", "c"):
        for s in SEEDS:
            m = S[(r, s)][lambda d: d.matched]
            line = []
            for q in ("on", "off"):
                groups = [m[m.snr == snr][f"td_{q}"].abs() for snr in (10, 15, 20)]
                test, p = cc.compare_many(groups)
                pairs = [cc.compare(groups[i], groups[j])[1] for i, j in ((0, 1), (0, 2), (1, 2))]
                line.append(f"{q}: {test} p={p:.3g}, medians {[round(g.median(), 1) for g in groups]}, pairwise p {np.round(pairs, 3).tolist()}")
            print(f"reading {r} seed {SEED + s}: " + " | ".join(line))
''')

setsrc(34, '''for env, S in ENVS:
    print(f"{env}:")
    for r in ("a", "b", "c"):
        for s in SEEDS:
            summ = sim_summary(S[(r, s)])
            vals = summ[["TD on mean", "TD on median", "TD off mean", "TD off median"]]
            n_in = int((vals.abs() <= 5.5).values.sum())
            if s == 0:
                print(f"reading {r}, claim's seed, TD (ms):")
                print(vals.round(2).to_string())
            print(f"reading {r} seed {SEED + s}: {n_in} of 16 within -5.5 to 5.5 ms; range {vals.values.min():.1f} to {vals.values.max():.1f}")
''')

setsrc(37, '''paper_mean = {"on": [0.52, 0.96, 0.10, -1.16], "off": [-1.80, 0.76, 0.52, 0.20]}
paper_sd = {"on": [14.6, 6.9, 6.4, 4.3], "off": [7.9, 4.3, 4.0, 2.5]}
for env, S in ENVS:
    print(f"{env}:")
    for r in ("a", "b", "c"):
        for s in SEEDS:
            summ = sim_summary(S[(r, s)])
            means_ok = sum(abs(summ[f"TD {q} mean"].values[i] - paper_mean[q][i]) <= paper_sd[q][i] for q in ("on", "off") for i in range(4))
            sd_ok = sum(abs(summ[f"TD {q} SD"].values[i] - paper_sd[q][i]) <= 0.1 * paper_sd[q][i] for q in ("on", "off") for i in range(4))
            falls = all(np.all(np.diff(summ[f"TD {q} SD"].values) < 0) for q in ("on", "off"))
            if s == 0:
                print(f"reading {r}, claim's seed:")
                print(pd.DataFrame({f"{q} {k}": summ[f"TD {q} {k}"].values for q in ("on", "off") for k in ("mean", "SD")},
                                   index=summ.index).round(2).to_string())
            print(f"reading {r} seed {SEED + s}: means within tolerance {means_ok} of 8, SDs within 10% {sd_ok} of 8, SD falls 5 to 20 dB for both: {falls}")
''')

# ---- SNR
rep(39, "(b) the same per stride, averaged, (c) noise from the quietest 10% of 50 ms windows), the leg (right, left,\n"
        "both averaged), and, as a variant of the DT settings, the noise SD that sets the DT threshold (from the\n"
        "denoised signal itself, or from the band-passed signal).",
    "(b) the same per stride, averaged, (c) noise from the quietest 10% of 50 ms windows), the leg (right, left,\n"
    "both averaged), and the DT whose activations separate signal from noise: `dt`, Bonato's detector with its\n"
    "first threshold and r0 set from the noise variance and the SNR and the noise SD taken from the band-passed\n"
    "signal; `dt_fixed`, the same with a fixed per-test false alarm of 0.05; and `dt_densigma`, the first round's\n"
    "DT, with the noise SD taken from the denoised signal, which marks most of each stride active (see\n"
    "same-number-of-intervals).")
rep(40, 'def snr_table(denoise, mask, reading, leg):\n    d = snr_df[(snr_df.denoise == denoise) & (snr_df["mask"] == mask)]',
    'DT_MASKS = ("dt", "dt_fixed", "dt_densigma")\n\n\ndef snr_table(denoise, dt, reading, leg):\n    d = snr_df[(snr_df.denoise == denoise) & (snr_df.dt == dt)]')
rep(40, '    for mask in ("denoised", "bandpassed"):\n        for rd in "abc":\n            for leg in ("RT", "LT", "both"):\n                t = snr_table(dn, mask, rd, leg)\n                row = {"denoise": dn, "dt_noise": mask,',
    '    for dtm in DT_MASKS:\n        for rd in "abc":\n            for leg in ("RT", "LT", "both"):\n                t = snr_table(dn, dtm, rd, leg)\n                row = {"denoise": dn, "dt": dtm,')
rep(42, 'main = grid[(grid.denoise == "sln") & (grid.dt_noise == "denoised") & (grid.snr == "a") & (grid.leg == "RT")].iloc[0]\nprint("first reading (sln, DT noise from the denoised signal, SNR (a), right leg):",',
    'main = grid[(grid.denoise == "sln") & (grid.dt == "dt") & (grid.snr == "a") & (grid.leg == "RT")].iloc[0]\nprint("first reading (sln, DT dt, SNR (a), right leg):",')
rep(45, '    for mask in ("denoised", "bandpassed"):\n        for rd in "abc":\n            for leg in ("RT", "LT", "both"):\n                t = snr_table(dn, mask, rd, leg)',
    '    for dtm in DT_MASKS:\n        for rd in "abc":\n            for leg in ("RT", "LT", "both"):\n                t = snr_table(dn, dtm, rd, leg)')
rep(45, 'summ_rows.append({"denoise": dn, "dt_noise": mask,', 'summ_rows.append({"denoise": dn, "dt": dtm,')
rep(45, 'best[["denoise", "dt_noise",', 'best[["denoise", "dt",')
rep(45, 'print(summ.round(1).to_string(index=False))', 'print(summ.round(1).to_string(index=False))\nfirst = summ[(summ.denoise == "sln") & (summ.dt == "dt") & (summ.snr == "a") & (summ.leg == "RT")].iloc[0]\nprint("\\nfirst reading (sln, DT dt, SNR (a), right leg):", first[[k for k, _ in expected]].round(1).to_dict())')
rep(48, 'def ours(dn, mask, rd, leg):\n    t = snr_table(dn, mask, rd, leg)', 'def ours(dn, dtm, rd, leg):\n    t = snr_table(dn, dtm, rd, leg)')
rep(48, '    for mask in ("denoised", "bandpassed"):\n        for rd in "abc":\n            for leg in ("RT", "LT", "both"):\n                o = ours(dn, mask, rd, leg)',
    '    for dtm in DT_MASKS:\n        for rd in "abc":\n            for leg in ("RT", "LT", "both"):\n                o = ours(dn, dtm, rd, leg)')
rep(48, 'res = {"denoise": dn, "dt_noise": mask,', 'res = {"denoise": dn, "dt": dtm,')
rep(48, 'o = ours("sln", "denoised", "a", "RT")', 'o = ours("sln", "dt", "a", "RT")')

# ---- co-contraction
setsrc(50, '''## Walking data: co-contraction

The CWT readings (`cwt_a`, `cwt_b`, `cwt_c`: the three threshold readings, gaps and runs under 30 ms merged
and dropped; `cwt_a_mln`: denoising (b); `cwt_a_nomerge`: reading (a) without the 30 ms rule; `cwt_*_wide`: the
three readings on scales from 10 to 1000 Hz) and the DT reference (`dt`: Bonato's detector on the denoised
signal, the noise SD from the band-passed signal, the first threshold and r0 set from the noise variance and the
SNR; `dt_fixed`: a fixed per-test false alarm of 0.05; `dt_densigma`: the first round's DT, the noise SD from the
denoised signal; `dt_mln`: denoising (b)). Right leg first, left leg and both legs as the other readings.

The first round took the DT noise SD from the denoised signal. The verifier showed that this sets the
threshold far too low (the denoised signal's quiet windows hold almost no noise), so that DT marks 75 to 84% of
the samples active. The noise SD now comes from the band-passed signal, and the first threshold and r0 are set
from the SNR, as the claims header describes Bonato's settings. The cell below checks the DT activations against
the known timing of TA and GL in walking.
''')
inserts[50] = [code('''# DT activation timing over the gait cycle: share of samples inside activations in each tenth of the
# kept strides (0 = heel strike), averaged over subjects, right leg, sln denoising. In walking the GL is active in
# stance (about 10 to 50% of the cycle) and quiet in swing; the TA is active in swing and early stance and
# lower in mid stance (the paper's ref. 19, Di Nardo et al. 2015, and Perry's gait atlas).
acols = [f"act_{10 * i}" for i in range(10)]
a = snr_df[(snr_df.denoise == "sln") & (snr_df.leg == "RT")]
print("mean share active by tenth of the gait cycle (%):")
print((100 * a.groupby(["dt", "muscle"])[acols].mean()).round(0).to_string())
print("\\nshare of samples inside activations over the whole recording, both legs:")
print(snr_df[snr_df.denoise == "sln"].groupby(["dt", "muscle"]).active_frac.describe()[["mean", "min", "max"]].round(2).to_string())
per = a.pivot_table(index="record", columns=["dt", "muscle"], values=acols)
tim = pd.DataFrame({(dtm, k): v for dtm in DT_MASKS for k, v in (
    ("GL stance 10-50%", per.loc[:, [(c, dtm, "GL") for c in acols[1:5]]].mean(axis=1)),
    ("GL swing 70-100%", per.loc[:, [(c, dtm, "GL") for c in acols[7:]]].mean(axis=1)),
    ("TA swing 70-100%", per.loc[:, [(c, dtm, "TA") for c in acols[7:]]].mean(axis=1)),
    ("TA mid stance 20-50%", per.loc[:, [(c, dtm, "TA") for c in acols[2:5]]].mean(axis=1)))})
print("\\nper subject (right leg), share active (%):")
print((100 * tim).round(0).to_string())
for dtm in DT_MASKS:
    t = tim[dtm]
    print(f"{dtm}: subjects with GL more active in stance than in swing {int((t['GL stance 10-50%'] > t['GL swing 70-100%']).sum())} of 30;",
          f"TA more active in swing than in mid stance {int((t['TA swing 70-100%'] > t['TA mid stance 20-50%']).sum())} of 30;",
          f"GL active in more than half of late swing {int((t['GL swing 70-100%'] > 0.5).sum())}")
''', ["sanity"])]

rep(52, 'print("expected 16315 +- 1632, i.e.", 16315 - 1632, "to", 16315 + 1632)',
    '''print("expected 16315 +- 1632, i.e.", 16315 - 1632, "to", 16315 + 1632)
with28 = strides_all.groupby("leg").size()
print("all cycles with S28 (the copy of S13) counted as well:", with28.to_dict(), "; both legs", int(with28.sum()))
rate = strides_all.groupby("record").size().rename("cycles, both legs").to_frame().join(heads.set_index("record").minutes)
rate["cycles per min, per leg"] = rate["cycles, both legs"] / 2 / rate.minutes
print("\\ncycles per record and per minute of recording (S28 included):")
print(rate.round(1).T.to_string())
print("cycles per minute per leg: median", round(rate["cycles per min, per leg"].median(), 1),
      "; 31 records x their own minutes hold", int(rate["cycles, both legs"].sum()), "cycles over both legs")''')

setsrc(55, '''counts = co.groupby(["method", "leg"]).size().unstack()
counts["both"] = counts.sum(axis=1)
print(counts.to_string())
rows = []
for cw in ("cwt_a", "cwt_b", "cwt_c", "cwt_a_mln", "cwt_a_nomerge", "cwt_a_wide"):
    for dt in ("dt", "dt_fixed", "dt_densigma", "dt_mln"):
        for leg in ("RT", "LT", "both"):
            a, b = counts.loc[cw, leg], counts.loc[dt, leg]
            rows.append({"cwt": cw, "dt": dt, "leg": leg, "cwt n": a, "dt n": b, "difference %": 100 * (a - b) / b})
cmp_ = pd.DataFrame(rows)
print(cmp_.round(1).to_string(index=False))
print("\\nsmallest absolute difference under the claims file's readings (cwt_a/b/c against dt):",
      cmp_[cmp_.cwt.isin(["cwt_a", "cwt_b", "cwt_c"]) & (cmp_.dt == "dt")]["difference %"].abs().min().round(1), "%")
print("smallest over every variant:", cmp_["difference %"].abs().min().round(1), "%",
      cmp_.loc[cmp_["difference %"].abs().idxmin(), ["cwt", "dt", "leg"]].tolist())
n_kept = int(st.ok.sum())
print("intervals per kept stride:", (counts.both / n_kept).round(2).to_dict())
# share of each kept stride inside the intervals of each method (strides with none count as 0)
cover = ((co.off - co.on) / co.dur).groupby(co.method).sum() / n_kept
print("mean share of the stride inside co-contraction intervals:", cover.round(3).to_dict())
''')

rep(58, 'pop = pd.DataFrame([population(cw, dt, leg) for cw in ("cwt_a", "cwt_b", "cwt_c", "cwt_a_mln")\n                    for dt in ("dt", "dt_rawsigma", "dt_mln") for leg in ("RT", "LT")])',
    'pop = pd.DataFrame([population(cw, dt, leg) for cw in ("cwt_a", "cwt_b", "cwt_c", "cwt_a_mln")\n                    for dt in ("dt", "dt_fixed", "dt_densigma", "dt_mln") for leg in ("RT", "LT")])')
rep(61, 'for dt in ("dt", "dt_rawsigma"):', 'for dt in ("dt", "dt_fixed", "dt_densigma"):')

# ---- frequency
rep(67, '''rows = []
for method in ("cwt_a", "cwt_b", "cwt_c"):''', '''# How often the maximum and minimum frequencies sit on the edges of the scale grid.
TOP = {"": 450.0, "_wide": 1000.0}
BOTTOM = {"": 20.0, "_wide": 10.0}
sat = []
for method in ("cwt_a", "cwt_b", "cwt_c", "cwt_a_wide", "cwt_b_wide", "cwt_c_wide"):
    g = "_wide" if method.endswith("_wide") else ""
    c = co[co.method == method]
    sat.append({"method": method, "grid": f"{BOTTOM[g]:.0f}-{TOP[g]:.0f} Hz",
                **{f"{f} at top %": 100 * np.isclose(c[f], TOP[g]).mean() for f in ("fmax", "fmax_b")},
                **{f"{f} at bottom %": 100 * np.isclose(c[f], BOTTOM[g]).mean() for f in ("fmin", "fmin_b")},
                **{f"{f} mean": c[f].mean() for f in ("fmax", "fmax_b", "fmin", "fmin_b")}})
print("share of co-contractions whose frequency is on an edge of the grid (both legs):")
print(pd.DataFrame(sat).round(1).to_string(index=False))

rows = []
for method in ("cwt_a", "cwt_b", "cwt_c", "cwt_a_wide", "cwt_b_wide", "cwt_c_wide"):''')
rep(67, '''print("\\nreadings with both higher in swing:", int((f9["mean higher"] & f9["peak higher"]).sum()), "of", len(f9),
      "; with one of the two:", int((f9["mean higher"] ^ f9["peak higher"]).sum()), "; neither:", int((~f9["mean higher"] & ~f9["peak higher"]).sum()))''',
'''for grid_, sub in f9.groupby(f9.method.str.endswith("_wide")):
    both_ = sub["mean higher"] & sub["peak higher"]
    print(f"\\n{'wide' if grid_ else '20-450 Hz'} grid: readings with both higher in swing:", int(both_.sum()), "of", len(sub),
          "; with one of the two:", int((sub["mean higher"] ^ sub["peak higher"]).sum()),
          "; neither:", int((~sub["mean higher"] & ~sub["peak higher"]).sum()),
          "; mean higher in swing:", int(sub["mean higher"].sum()))
    if both_.any():
        print("   largest bars where both hold (stance, swing):", sub[both_][["max stance", "max swing"]].round(1).values.tolist())''')
rep(70, 'for method in ("cwt_a", "cwt_b", "cwt_c"):', 'for method in ("cwt_a", "cwt_b", "cwt_c", "cwt_a_wide", "cwt_b_wide", "cwt_c_wide"):')
rep(70, 'print("\\nreadings where the SD across stance bars exceeds that across swing bars:", int(f10["stance more variable"].sum()), "of", len(f10))',
    '''for grid_, sub in f10.groupby(f10.method.str.endswith("_wide")):
    print(f"{'wide' if grid_ else '20-450 Hz'} grid: readings where the SD across stance bars exceeds that across swing bars:",
          int(sub["stance more variable"].sum()), "of", len(sub))''')

for i in sorted(inserts, reverse=True):
    C[i + 1:i + 1] = inserts[i]
json.dump(nb, open(P, "w"), indent=1, ensure_ascii=False)
open(P, "a").write("\n")
print("ok", len(C))
PYEOF
cp reproduce_nardo_2022.ipynb $TMPDIR/nb/backup.ipynb
../../executed/nardo-2022/.venv/bin/python $TMPDIR/nb/edit1.py
```

```
ok 77
```

**Agent calls Bash**

```bash
git diff --stat; head -c 300 $TMPDIR/nb/backup.ipynb; tail -c 100 $TMPDIR/nb/backup.ipynb | od -c | tail -3
```

```
entries/nardo-2022/cocontraction.py           | 140 +++++++----
 entries/nardo-2022/reproduce_nardo_2022.ipynb | 323 +++++++++++++++++++-------
 2 files changed, 331 insertions(+), 132 deletions(-)
{
 "cells": [
  {
   "cell_type": "markdown",
   "id": "490310da",
   "metadata": {},
   "source": [
    "# Reproducing Di Nardo et al. (2022) from PhysioNet semg\n",
    "\n",
    "**Paper.** Di Nardo F, Morbidoni C, Fioretti S, Strazza A (2022). Muscle co-contraction detection in the\n",
    "time0000120   b   f   o   r   m   a   t   _   m   i   n   o   r   "   :    
0000140   5  \n   }  \n
0000144
```

**Agent calls Bash**

```bash
../../executed/nardo-2022/.venv/bin/python - <<'EOF'
import json, uuid
P="reproduce_nardo_2022.ipynb"; nb=json.load(open(P))
for c in nb["cells"]:
    if "id" not in c:
        c["id"]=uuid.uuid4().hex[:8]
s=json.dumps(nb, indent=1, ensure_ascii=False)+"\n"
open(P,"w").write(s)
EOF
git diff reproduce_nardo_2022.ipynb | head -30; date -u
```

```
diff --git a/entries/nardo-2022/reproduce_nardo_2022.ipynb b/entries/nardo-2022/reproduce_nardo_2022.ipynb
index ad4e5421..decc5fbc 100644
--- a/entries/nardo-2022/reproduce_nardo_2022.ipynb
+++ b/entries/nardo-2022/reproduce_nardo_2022.ipynb
@@ -344,8 +344,9 @@
     "\n",
     "Each leg of each record is band-pass filtered (20 to 450 Hz), denoised, cut into strides from its own\n",
     "footswitch, and in each kept stride the db4 CWT of TA and GL, the coscalogram and its intervals are computed\n",
-    "under every reading (`cc.CWT_CONFIGS`), with the DT reference under its variants (`cc.DT_CONFIGS`). One record\n",
-    "is read at a time."
+    "under every reading (`cc.CWT_CONFIGS`), with the DT reference under its variants (`cc.DT_CONFIGS`). Readings (a) to (c) are also run on a\n",
+    "wider grid of scales, 10 Hz to the Nyquist frequency of 1000 Hz (`cwt_*_wide`), to see whether the frequency\n",
+    "measures are set by the edges of the grid. One record is read at a time."
    ]
   },
   {
@@ -425,7 +426,16 @@
     "`data: elsewhere`. They are tested on signals generated here as Methods 2.2 describes, with the values the\n",
     "paper does not give set as assumptions (`cc.simulate_pair`): 100 pairs per SNR. One simulation serves the\n",
     "five simulation claims, which depend on sim-detection-accuracy. Its seed is that claim's; it is also run\n",
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
time ../../executed/nardo-2022/.venv/bin/jupyter nbconvert --to notebook --execute reproduce_nardo_2022.ipynb --output-dir $TMPDIR/nb --output run1.ipynb --ExecutePreprocessor.timeout=3000 --ExecutePreprocessor.kernel_name=python3 2>&1 | tail -5
```

```
[32m   1335[39m     r = h.getresponse()
[32m   1336[39m [38;5;28;01mexcept[39;00m:

[31mURLError[39m: <urlopen error [Errno 110] Connection timed out>


real	2m18.473s
user	0m3.320s
sys	0m0.270s
```

**Agent calls Bash**

```bash
env | grep -i proxy | sed 's/=.*/=.../'; timeout 60 ../../executed/nardo-2022/.venv/bin/python -c "
import urllib.request;print(len(urllib.request.urlopen('https://physionet.org/files/semg/1.0.1/RECORDS').read()))"
```

```
Exit code 124
```

**Agent calls Bash**

```bash
timeout 60 ../../executed/nardo-2022/.venv/bin/python -c "
import requests;print(len(requests.get('https://physionet.org/files/semg/1.0.1/RECORDS').content))"; timeout 30 curl -sI https://physionet.org/files/semg/1.0.1/RECORDS | head -3
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
timeout 20 curl -sI https://pypi.org | head -1; timeout 40 curl -s -o /dev/null -w "%{http_code} %{time_total}\n" https://physionet.org/files/semg/1.0.1/RECORDS
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
../../executed/nardo-2022/.venv/bin/python -c "
import json;nb=json.load(open('reproduce_nardo_2022.ipynb'))
for i,c in enumerate(nb['cells']):
  print(i,c['cell_type'],c.get('metadata',{}).get('tags'),repr(''.join(c['source'])[:60]))
" | sed -n 18,45p
```

```
17 code ['sanity'] '# Clock check: GL should be active in stance and TA in swing'
18 markdown None 'In every leg of every record the gastrocnemius is stronger i'
19 markdown None "## Simulated signals (Methods 2.2)\n\nThe paper's simulated si"
20 code None 'SEED = zlib.crc32(b"nardo-2022/sim-detection-accuracy")\nSEED'
21 code None '# One simulated pair under each reading of Methods 2.2 at 10'
22 markdown None '### sim-detection-accuracy\n\n> On simulated sEMG pairs at eve'
23 code ['claim:sim-detection-accuracy'] 'def pooled_row(df):\n    summ = sim_summary(df)\n    return {"'
24 markdown None '**Result: not reproduced.** Pooled over the four SNRs, recal'
25 markdown None '### sim-ae-5db-higher\n\n> On simulated signals the absolute e'
26 code ['claim:sim-ae-5db-higher'] 'def ae_tests(df):\n    m = df[df.matched]\n    out = []\n    fo'
27 markdown None "**Result: reproduced.** Under reading (a) and the claim's se"
28 markdown None '### sim-ae-decreases-with-snr\n\n> The absolute error of the s'
29 code ['claim:sim-ae-decreases-with-snr'] 'def ae_trend(df):\n    s = sim_summary(df)\n    res = {}\n    f'
30 markdown None "**Result: reproduced.** Under the claim's seed, the mean and"
31 markdown None '### sim-ae-stable-above-5db\n\n> For SNR above 5 dB the CWT de'
32 code ['claim:sim-ae-stable-above-5db'] 'for env, S in ENVS:\n    print(f"{env}:")\n    for r in ("a", '
33 markdown None "**Result: not reproduced.** The paper's multi-group test ove"
34 markdown None '### sim-td-within-5ms\n\n> The mean and median time delay of s'
35 code ['claim:sim-td-within-5ms'] 'for env, S in ENVS:\n    print(f"{env}:")\n    for r in ("a", '
36 markdown None '**Result: partially reproduced.** Under reading (a) and the '
[... 8 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/simrun.py <<'EOF'
import json, sys, matplotlib
matplotlib.use("Agg")
sys.path.insert(0, ".")
nb = json.load(open("reproduce_nardo_2022.ipynb"))
g = {}
for i in (1, 20, 21, 23, 26, 29, 32, 35, 38):
    print(f"\n######## cell {i}")
    exec("".join(nb["cells"][i]["source"]), g)
EOF
time ../../executed/nardo-2022/.venv/bin/python $TMPDIR/simrun.py > $TMPDIR/sim_out.txt 2>&1; tail -3 $TMPDIR/sim_out.txt
```

```
real	1m6.837s
user	1m7.267s
sys	0m0.161s
reading c seed 4265124615: means within tolerance 2 of 8, SDs within 10% 0 of 8, SD falls 5 to 20 dB for both: True
reading c seed 4265125615: means within tolerance 2 of 8, SDs within 10% 0 of 8, SD falls 5 to 20 dB for both: False
reading c seed 4265126615: means within tolerance 2 of 8, SDs within 10% 0 of 8, SD falls 5 to 20 dB for both: False
```

**Agent calls Bash**

```bash
cat $TMPDIR/sim_out.txt | head -150
```

```
######## cell 1
PhysioNet semg version 1.0.1 (DOI 10.13026/grdj-qx06), read from https://physionet.org/files/semg/1.0.1/

######## cell 20
simulated 33 sets of 400 pairs in 64 s; seed 4265122615

######## cell 21
Gaussian envelope: ground truth 334 to 435 ms; detected [(329, 439)]
rectangular truncation: ground truth 334 to 435 ms; detected [(315, 443)]

######## cell 23
reading a, claim's seed, per SNR:
     pairs  detected  detections  true_pos  recall %  precision %  strict precision %
snr                                                                                  
5      100        93         164        95      93.0         57.9                56.7
10     100        98         134        99      98.0         73.9                73.1
15     100       100         100       100     100.0        100.0               100.0
20     100       100         100       100     100.0        100.0               100.0
reading b, claim's seed, per SNR:
     pairs  detected  detections  true_pos  recall %  precision %  strict precision %
[... 129 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 150,400p $TMPDIR/sim_out.txt | grep -v "^reading [abc] seed" ; grep -c . $TMPDIR/sim_out.txt
```

```
claim's seed, AE (ms) at 5, 10, 15, 20 dB: {'on': {'mean': array([43.61, 32.71, 17.72, 12.92]), 'median': array([31.5, 19. , 15. , 11. ]), 'falls every step': True, '20 dB below 5 dB': True}, 'off': {'mean': array([27.88, 26.57, 14.1 , 10.43]), 'median': array([18., 16., 11.,  9.]), 'falls every step': True, '20 dB below 5 dB': True}}
  claim's seed, AE (ms) at 5, 10, 15, 20 dB: {'on': {'mean': array([53.39, 38.42, 18.79, 15.26]), 'median': array([34. , 19.5, 17.5, 13.5]), 'falls every step': True, '20 dB below 5 dB': True}, 'off': {'mean': array([35.49, 28.08, 17.2 , 12.3 ]), 'median': array([23. , 17.5, 13.5, 11. ]), 'falls every step': True, '20 dB below 5 dB': True}}
rectangular truncation:
  claim's seed, AE (ms) at 5, 10, 15, 20 dB: {'on': {'mean': array([24.05, 17.99, 16.08, 14.88]), 'median': array([15.5, 15. , 15. , 14. ]), 'falls every step': False, '20 dB below 5 dB': True}, 'off': {'mean': array([18.16, 12.55, 13.56, 15.76]), 'median': array([12. , 11.5, 12. , 16.5]), 'falls every step': False, '20 dB below 5 dB': False}}
  claim's seed, AE (ms) at 5, 10, 15, 20 dB: {'on': {'mean': array([26.33, 21.01, 19.11, 18.25]), 'median': array([18. , 18. , 17.5, 17. ]), 'falls every step': False, '20 dB below 5 dB': True}, 'off': {'mean': array([18.56, 14.53, 14.56, 17.62]), 'median': array([12., 13., 13., 18.]), 'falls every step': False, '20 dB below 5 dB': False}}
  claim's seed, AE (ms) at 5, 10, 15, 20 dB: {'on': {'mean': array([27.26, 20.21, 21.14, 19.78]), 'median': array([21.5, 18. , 20. , 19.5]), 'falls every step': False, '20 dB below 5 dB': True}, 'off': {'mean': array([18.39, 16.19, 15.83, 19.4 ]), 'median': array([12. , 12.5, 14. , 19. ]), 'falls every step': False, '20 dB below 5 dB': False}}

######## cell 32
Gaussian envelope:
rectangular truncation:

######## cell 35
Gaussian envelope:
reading a, claim's seed, TD (ms):
     TD on mean  TD on median  TD off mean  TD off median
snr                                                      
5         19.8
[... 86 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; timeout 40 curl -s -o /dev/null -w "%{http_code} %{time_total}\n" https://physionet.org/files/semg/1.0.1/RECORDS
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
timeout 40 curl -s -o /dev/null -w "%{http_code} %{time_total}\n" https://physionet.org/files/semg/1.0.1/RECORDS; timeout 20 curl -s -o /dev/null -w "%{http_code}\n" https://physionet.org/
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd ../..; grep -l "^verifications:" attempts/*.yaml | head -5; f=$(grep -l "^verifications:" attempts/*.yaml | head -1); awk '/^verifications:/,0' $f | head -60
```

```
attempts/adams-2017-01.yaml
attempts/aimon-2019-01.yaml
attempts/alasfour-2024-01.yaml
attempts/allen-2026-01.yaml
attempts/alonso-2020-01.yaml
verifications:
- date: '2026-12-03'
  kind: agent
  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
  reviewed: Round 1. The first executed notebook with the conclusion cells and the summary removed, the
    helper module tappy.py and the claims file, with the paper's full text. The verifier re-ran parts of
    the analysis (evaluate and welch_anova on pure-noise features, a hand-written Welch ANOVA, synthetic
    separable data) and checked the nqmitcsxpd file list. It had no attempt record. Its report is
    transcripts/adams-2017/verifier-1-report.md.
  results:
  - claim: table3-all-participants
    agrees: true
    outcome: reproduced
    reason: Cell 16 gives 217 participants, 162 PD, 55 non-PD; Mild 64, Medium 70, Severe 24. All are
      within tolerance (Mild 64 against 68 +/- 6.8).
[... 45 more lines not kept]
```

**Agent calls Bash**

```bash
ls tools/ schemas 2>/dev/null; grep -rn "verifications" tools/*.py | head -20
```

```
schemas:
attempt.schema.json
claims.schema.json
entry.schema.json
paper-match.schema.json
record.schema.json

tools/:
__pycache__
agent_run.py
api_schemas
archive_transcripts.sh
archives
author_notes.py
authors.py
backfill_summaries.py
blind.sh
build_dryad_targets.py
build_ebrains_targets.py
build_figshare_targets.py
[... 59 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 380,460p tools/entry.py; python3 -c "
import json;s=json.load(open('schemas/attempt.schema.json'))
import pprint
d=s.get('properties',{}).get('verifications') or s.get('\$defs',{})
print(json.dumps(s['properties']['verifications'],indent=1)[:3000])"
```

```
report.error(where, f"finding {n}: `versions` and `fixed_in` are for a finding about the data")
                elif len(f.get("datasets") or used) > 1:
                    report.error(where, f"finding {n}: `versions` and `fixed_in` name versions of one dataset; give "
                                        f"the finding the one dataset they are of (`datasets:`)")
                if f.get("fixed_in") in (f.get("versions") or []):
                    report.error(where, f"finding {n}: version {f['fixed_in']} is both one it was seen in and the "
                                        f"one it was fixed in")
            # The code that shows a finding: a tagged cell of one of the entry's notebooks, as for an outcome. From
            # pilot-19 a critical or major finding about the data names its cell; an earlier attempt was not asked.
            shown, tag = f.get("notebook"), f.get("output")
            if bool(shown) != bool(tag):
                report.error(where, f"finding {n}: give the notebook that shows it and its cell together "
                                    f"(`notebook` and `output`)")
            if (version and int(version[1]) >= 19 and about == "data" and f.get("severity") in ("critical", "major")
                    and not shown):
                report.error(where, f"finding {n}: it is {f['severity']}; name the notebook and the tagged cell whose "
                                    f"output shows it (`notebook`, `output`)")
            # As for an outcome, only the latest attempt's cells are checked against the entry as it is now.
            if shown and path == mine[-1]:
                if shown not in listed:
[... 170 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; timeout 40 curl -s -o /dev/null -w "%{http_code} %{time_total}\n" https://physionet.org/files/semg/1.0.1/RECORDS
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
for i in 1 2 3 4 5 6; do r=$(timeout 25 curl -s -o /dev/null -w "%{http_code}" https://physionet.org/files/semg/1.0.1/RECORDS); echo "$(date -u +%T) $r"; [ "$r" = "200" ] && break; sleep 5; done
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
getent hosts physionet.org; timeout 15 curl -sv https://physionet.org/ -o /dev/null 2>&1 | head -8
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd entries/nardo-2022; ../../executed/nardo-2022/.venv/bin/python -c "
import json;nb=json.load(open('reproduce_nardo_2022.ipynb'))
for i in (24,27,30,33,36,39):
    print('=====',i);print(''.join(nb['cells'][i]['source']))
"
```

```
===== 24
**Result: not reproduced.** Pooled over the four SNRs, recall is 97.8% and precision 79.1% under threshold reading (a) and the claim's seed; recall stays within 97.2 to 99.5% and precision within 69.4 to 80.8% over every reading and the five seeds. Recall is within the claim's tolerance; precision is not, because the method finds extra intervals at 5 and 10 dB (164 and 134 detections for 100 pairs under reading (a)). At 15 and 20 dB both are 100% under reading (a). The simulation's parameters are assumptions (`cc.simulate_pair`), since the paper gives none.
===== 27
**Result: reproduced.** Under reading (a) and the claim's seed, the absolute error at 5 dB is larger than at 10, 15 and 20 dB in all six comparisons, each with p below 0.05 (the 5 dB against 10 dB offset comparison has p = 0.0189). Over the five seeds, 6, 6, 5, 5 and 4 of the six comparisons hold under reading (a); readings (b) and (c) give 5 of 6 under the claim's seed, the offset at 10 dB missing (p = 0.064 and 0.052).
===== 30
**Result: reproduced.** Under the claim's seed, the mean and the median absolute error fall at every step from 5 to 20 dB for both onset and offset under all three readings (reading (a), onset means 38.55, 30.87, 15.94 and 10.91 ms). Under three of the four other seeds one step rises in reading (a), while the error at 20 dB stays below that at 5 dB in every case.
===== 33
**Result: not reproduced.** The paper's multi-group test over 10, 15 and 20 dB (Kruskal-Wallis, as the errors are not normal) finds the errors differ, under the claim's seed and reading (a) for the onset (p = 3.1e-05, medians 16.5, 12.0 and 9.0 ms) and for the offset (p = 0.00018, medians 16.0, 11.0 and 9.0 ms). The offset test is significant under every reading and seed shown.
===== 36
**Result: partially reproduced.** Under reading (a) and the claim's seed, 12 of the 16 mean and median time delays lie within -5.5 to 5.5 ms; the four outside are the 5 dB values (onset mean 19.86 and median 20.0 ms, of
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
awk '/######## cell 32/,/######## cell 35/' $TMPDIR/sim_out.txt | grep -E "rect|seed 4265122615|Gauss" ; awk '/######## cell 35/,0' $TMPDIR/sim_out.txt | grep -E "of 16|of 8|rect"
```

```
Gaussian envelope:
reading a seed 4265122615: on: Kruskal-Wallis p=3.09e-05, medians [np.float64(16.5), np.float64(12.0), np.float64(9.0)], pairwise p [0.013, 0.0, 0.02] | off: Kruskal-Wallis p=0.000184, medians [np.float64(16.0), np.float64(11.0), np.float64(9.0)], pairwise p [0.011, 0.0, 0.105]
reading b seed 4265122615: on: Kruskal-Wallis p=0.000456, medians [np.float64(19.0), np.float64(15.0), np.float64(11.0)], pairwise p [0.054, 0.0, 0.011] | off: Kruskal-Wallis p=0.00562, medians [np.float64(16.0), np.float64(11.0), np.float64(9.0)], pairwise p [0.06, 0.001, 0.195]
reading c seed 4265122615: on: Kruskal-Wallis p=0.00259, medians [np.float64(19.5), np.float64(17.5), np.float64(13.5)], pairwise p [0.038, 0.001, 0.12] | off: Kruskal-Wallis p=0.00971, medians [np.float64(17.5), np.float64(13.5), np.float64(11.0)], pairwise p [0.106, 0.003, 0.112]
rectangular truncation:
reading a seed 4265122615: on: Kruskal-Wallis p=0.727, medians [np.float64(15.0), np.float64(15.0), np.float64(14.0)], pairwise p [0.803, 0.442, 0.586] | off: Kruskal-Wallis p=0.00151, medians [np.float64(11.5), np.float64(12.0), np.float64(16.5)], pairwise p [0.592, 0.001, 0.006]
reading b seed 4265122615: on: Kruskal-Wallis p=0.72, medians [np.float64(18.0), np.float64(17.5), np.float64(17.0)], pairwise p [0.579, 0.414, 0.909] | off: Kruskal-Wallis p=0.000182, medians [np.float64(13.0), np.float64(13.0), np.float64(18.0)], pairwise p [0.614, 0.0, 0.001]
reading c seed 4265122615: on: Kruskal-Wallis p=0.872, medians [np.float64(18.0), np.float64(20.0), np.float64(19.5)], pairwise p [0.631, 0.974, 0.673] | off: Kruskal-Wallis p=2.37e-05, medians [np.float64(12.5), np.float64(14.0), np.float64(19.0)], pairwise p [0.268, 0.0, 0.001]
reading a seed 4265122615: 12 of 16 within -5.5 to 5.5 ms; range -18.9 to 20.0
reading a seed 4265123615: 10 of 16 within -5.5 to 5.5 ms; range -16.1 to 16.0
reading a seed 4265124615: 10 of 16 within -5.5 to 5.5 ms; range -15.0 to 18.3
reading a seed 4265125615: 11 of 1
[... 58 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/nb/edit2.py <<'PYEOF'
import json
P = "reproduce_nardo_2022.ipynb"
nb = json.load(open(P)); C = nb["cells"]
def setsrc(i, s, start):
    assert "".join(C[i]["source"]).startswith(start), i
    C[i]["source"] = s.splitlines(keepends=True)
setsrc(24, """**Result: not reproduced.** Pooled over the four SNRs, recall is 97.8% and precision 79.1% under threshold reading (a), the Gaussian envelope and the claim's seed; recall stays within 97.2 to 99.5% and precision within 69.4 to 80.8% over every threshold reading and the five seeds. Recall is within the claim's tolerance; precision is not, because the method finds extra intervals at 5 and 10 dB (164 and 134 detections for 100 pairs under reading (a)). At 15 and 20 dB both are 100% under reading (a). Counting at most one true positive per pair (strict precision) lowers precision slightly, to 78.5%. Without the 30 ms merging precision falls to 49.4 to 65.8%.

Under the amplitude reading of sigma (rectangular truncation) recall is 100% and precision 92.2 to 96.9% over the threshold readings and seeds (95.7% under reading (a) and the claim's seed), within tolerance. The two readings of Methods 2.2 therefore give different outcomes. The Gaussian envelope is kept as the reading the paper supports best (the time support 2 x alpha x sigma, the truncated Gaussian function of Figure 2 and its start and end as the ground truth), so the outcome rests on that assumption, as on the other simulation settings (`cc.simulate_pair`), which the paper does not give.
""", "**Result: not reproduced.**")
setsrc(27, """**Result: reproduced.** Under reading (a), the Gaussian envelope and the claim's seed, the absolute error at 5 dB is larger than at 10, 15 and 20 dB in all six comparisons, each with p below 0.05 (the 5 dB against 10 dB offset comparison has p = 0.0189). The result depends on the seed: over the five seeds, 6, 6, 5, 5 and 4 of the six comparisons hold under reading (a), so under three of the other four seeds the outcome would be partially reproduced. Readings (b) and (c) give 5 of 6 under the claim's seed, the offset at 10 dB missing (p = 0.064 and 0.052). Under the rectangular truncation 0 or 1 of the six hold, in every reading and seed: with sharp edges the error no longer grows at low SNR.
""", "**Result: reproduced.**")
setsrc(30, """**Result: reproduced.** Under the claim's seed and the Gaussian envelope, the mean and the median absolute error fall at every step from 5 to 20 dB for both onset and offset under all three readings (reading (a), onset means 38.55, 30.87, 15.94 and 10.91 ms). Under three of the four other seeds one step rises in reading (a) (partially reproduced), while the error at 20 dB stays below that at 5 dB in every case. Under the rectangular truncation the offset error at 20 dB is above that at 5 dB in every reading (reading (a), means 18.2, 12.6, 13.6 and 15.8 ms), which would make the claim not reproduced.
""", "**Result: reproduced.**")
setsrc(33, """**Result: not reproduced.** The paper's multi-group test over 10, 15 and 20 dB (Kruskal-Wallis, as the errors are not normal) finds the errors differ, under the claim's seed, the Gaussian envelope and reading (a) for the onset (p = 3.1e-05, medians 16.5, 12.0 and 9.0 ms) and for the offset (p = 0.00018, medians 16.0, 11.0 and 9.0 ms). The offset test is significant under every reading and seed shown. Under the rectangular truncation the onset test is not significant (p = 0.73, reading (a)) but the offset test is (p = 0.0015, the error rising to 20 dB), so the outcome is the same under both readings of Methods 2.2.
""", "**Result: not reproduced.**")
setsrc(36, """**Result: partially reproduced.** Under reading (a), the Gaussian envelope and the claim's seed, 12 of the 16 mean and median time delays lie within -5.5 to 5.5 ms; the four outside are the 5 dB values (onset mean 19.86 and median 20.0 ms, offset mean -18.87 and median -15.0 ms). The result depends on the seed: under the other four seeds 10 or 11 lie within the range, which would make the claim not reproduced, and readings (b) and (c) give 7 to 10. Under the rectangular truncation 1 to 3 of 16 lie within the range: the onset is found 10 to 20 ms early and the offset as late at 10 to 20 dB.
""", "**Result: partially reproduced.**")
setsrc(39, """**Result: not reproduced.** Under reading (a), the Gaussian envelope and the claim's seed, 5 of the 8 mean time delays are within the paper's SD of its means and none of the 8 SDs is within 10% of the paper's: the SDs here are 11.2 to 56.2 ms, against 2.5 to 14.6 ms in Table 1. Under every reading and seed at most 6 of the 8 means are within tolerance. The rectangular truncation gives smaller SDs (7.8 to 35.2 ms, reading (a)) but only 1 or 2 of the 8 means within tolerance.
""", "**Result: not reproduced.**")
json.dump(nb, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n")
PYEOF
../../executed/nardo-2022/.venv/bin/python $TMPDIR/nb/edit2.py; date -u; timeout 25 curl -s -o /dev/null -w "%{http_code}\n" https://physionet.org/files/semg/1.0.1/RECORDS
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd ../..; grep -n -i -A3 "physionet" docs/archives.md | head -60
```

```
(Bash completed with no output)
```

**Agent calls Bash**

```bash
ls docs/ docs/archives* 2>/dev/null; grep -rn -i -l "physionet" docs/ | head
```

```
docs/archives.md

docs/:
agents
archives
archives.md
author-responses.md
badges.md
conversion-tracker.md
design.md
encore.md
fixing-conversions.md
outside-runs.md
paper-first.md
pilot-notes
pilot-notes.md
pipeline.md
protocol.md
queue.md
replicates.md
[... 22 more lines not kept]
```

**Agent calls Bash**

```bash
cat docs/archives/physionet.md | head -80
```

```
# PhysioNet

- **Datasets.** A published project on PhysioNet (`physionet.org`), the MIT
  Laboratory for Computational Physiology's repository of physiological
  signals and clinical data, named by its slug:
  `https://physionet.org/content/sleep-accel/1.0.0/` is
  `PHYSIONET:sleep-accel`, in folders `physionet-sleep-accel`. Most of it is
  outside neuroscience: ECG, gait, sleep, respiration, wearables, and tables
  from clinical studies. PhysioNet also holds software, challenges and
  models, and many projects are a resource with no single paper, so the
  registry's list, `targets/physionet.json`, is built from chosen slugs by
  `tools/build_physionet_targets.py`, which reads each project's metadata
  from PhysioNet's API (`https://physionet.org/api/v1/project/published/`)
  and its files from the version's `SHA256SUMS.txt`. The API names no paper,
  and a project's page gives its papers only as prose, so give the paper's
  DOI to the builder (`<slug>=<paper DOI>`): the research paper that reports
  findings from the data, not PhysioNet's own citation (Goldberger et al.
  2000) and not only a data descriptor.
- **Open access only.** Every project has an access policy. Only `Open`
  projects are targets: anyone can read their files without an account. A
[... 46 more lines not kept]
```

**Agent calls Bash**

```bash
timeout 25 curl -s -o /dev/null -w "%{http_code} %{time_total}\n" https://physionet-open.s3.amazonaws.com/semg/1.0.1/RECORDS
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd entries/nardo-2022; ../../executed/nardo-2022/.venv/bin/python -c "
import wfdb, inspect; print(wfdb.__version__); from wfdb.io import download; print([n for n in dir(download) if 'url' in n.lower()]); print(download.config.db_index_url)"; grep -n "physionet.org\|BASE\|pn_dir\|PN_DIR" cocontraction.py reproduce_nardo_2022.ipynb | head -30
```

```
6.3.0
['PN_CONTENT_URL', 'PN_INDEX_URL', '_url', 'set_db_index_url']
https://physionet.org/files/
cocontraction.py:4:pn_dir="semg/1.0.1". Paper: doi:10.3390/s22134886.
cocontraction.py:26:PN_DIR = f"{SLUG}/{VERSION}"
cocontraction.py:27:BASE = f"https://physionet.org/files/{SLUG}/{VERSION}/"
cocontraction.py:40:    data = urllib.request.urlopen(f"https://physionet.org/files/{SLUG}/{version}/{path}").read()
cocontraction.py:111:    rec = wfdb.rdrecord(record, pn_dir=PN_DIR, physical=False, sampto=sampto)
reproduce_nardo_2022.ipynb:15:    "**Dataset.** [PHYSIONET:semg](https://physionet.org/content/semg/1.0.1/), \"Surface electromyographic signals\n",
reproduce_nardo_2022.ipynb:17:    "10.13026/grdj-qx06, read anonymously from `https://physionet.org/files/semg/1.0.1/` with `wfdb`\n",
reproduce_nardo_2022.ipynb:18:    "(`pn_dir=\"semg/1.0.1\"`). The paper cites version 1.0.0 (accessed 30 May 2022). Version 1.0.1 is pinned\n",
reproduce_nardo_2022.ipynb:83:    "print(f\"PhysioNet {cc.SLUG} version {cc.VERSION} (DOI {cc.DOI}), read from {cc.BASE}\")"
reproduce_nardo_2022.ipynb:126:    "    h = cc.wfdb.rdheader(r, pn_dir=cc.PN_DIR)\n",
reproduce_nardo_2022.ipynb:182:    "h13, h28 = (cc.wfdb.rdheader(r, pn_dir=cc.PN_DIR) for r in (\"S13\", \"S28\"))\n",
reproduce_nardo_2022.ipynb:255:    "        h = cc.wfdb.rdheader(r, pn_dir=f\"{cc.SLUG}/{v}\")\n",
reproduce_nardo_2022.ipynb:276:    "h0 = cc.wfdb.rdheader(\"S1\", pn_dir=f\"{cc.SLUG}/1.0.0\")\n",
```

**Agent calls Bash**

```bash
for p in semg/1.0.0/SHA256SUMS.txt semg/1.0.0/S1.hea semg/1.0.1/S01.hea semg/1.0.1/S13.dat; do timeout 25 curl -s -o /dev/null -w "$p %{http_code}\n" -r 0-10 https://physionet-open.s3.amazonaws.com/$p; done
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
../../executed/nardo-2022/.venv/bin/python - <<'EOF'
p='cocontraction.py'; s=open(p).read()
s=s.replace('''Dataset: PHYSIONET:semg, version 1.0.1, DOI 10.13026/grdj-qx06, read with wfdb from
pn_dir="semg/1.0.1". Paper: doi:10.3390/s22134886.''','''Dataset: PHYSIONET:semg, version 1.0.1, DOI 10.13026/grdj-qx06, read with wfdb from
pn_dir="semg/1.0.1". Paper: doi:10.3390/s22134886.

The files are read from PhysioNet's public bucket physionet-open on S3, where
https://physionet.org/files/<slug>/<version>/ redirects for most projects (docs/archives/physionet.md);
physionet.org itself did not answer from the runner during the revision of this attempt. The files
read whole are checked against the version's SHA256SUMS.txt.''')
s=s.replace('''BASE = f"https://physionet.org/files/{SLUG}/{VERSION}/"''','''ARCHIVE = "https://physionet-open.s3.amazonaws.com/"
BASE = f"{ARCHIVE}{SLUG}/{VERSION}/"
wfdb.io.download.set_db_index_url(ARCHIVE)  # wfdb's pn_dir reads from the same bucket''')
s=s.replace('''urllib.request.urlopen(f"https://physionet.org/files/{SLUG}/{version}/{path}")''','''urllib.request.urlopen(f"{ARCHIVE}{SLUG}/{version}/{path}")''')
open(p,'w').write(s)
EOF
grep -n "ARCHIVE\|wfdb.io" cocontraction.py; sed -n 10,22p reproduce_nardo_2022.ipynb
```

```
32:ARCHIVE = "https://physionet-open.s3.amazonaws.com/"
33:BASE = f"{ARCHIVE}{SLUG}/{VERSION}/"
34:wfdb.io.download.set_db_index_url(ARCHIVE)  # wfdb's pn_dir reads from the same bucket
47:    data = urllib.request.urlopen(f"{ARCHIVE}{SLUG}/{version}/{path}").read()
    "**Paper.** Di Nardo F, Morbidoni C, Fioretti S, Strazza A (2022). Muscle co-contraction detection in the\n",
    "time-frequency domain. *Sensors* 22(13), 4886. [doi:10.3390/s22134886](https://doi.org/10.3390/s22134886).\n",
    "The claims file was written from the version of record (open access, PMC9269699), with no supplement; the\n",
    "paper links no code.\n",
    "\n",
    "**Dataset.** [PHYSIONET:semg](https://physionet.org/content/semg/1.0.1/), \"Surface electromyographic signals\n",
    "collected during long-lasting ground walking of young able-bodied subjects\", version 1.0.1, DOI\n",
    "10.13026/grdj-qx06, read anonymously from `https://physionet.org/files/semg/1.0.1/` with `wfdb`\n",
    "(`pn_dir=\"semg/1.0.1\"`). The paper cites version 1.0.0 (accessed 30 May 2022). Version 1.0.1 is pinned\n",
    "because it is the latest published version and the one this attempt was asked to read; the data check below\n",
    "shows that its signal files are byte for byte those of 1.0.0, so the analysis reads the same signals the\n",
    "paper could have read. The versions differ in two headers: 1.0.1 renames S1 to S01 and corrects the channel\n",
    "order of its header, and relabels the units of S01 and S21. Files read whole and their SHA-256:\n",
```

**Agent calls Bash**

```bash
../../executed/nardo-2022/.venv/bin/python - <<'EOF'
import json
P="reproduce_nardo_2022.ipynb"; nb=json.load(open(P)); c=nb["cells"][0]
s="".join(c["source"])
old='''10.13026/grdj-qx06, read anonymously from `https://physionet.org/files/semg/1.0.1/` with `wfdb`
(`pn_dir="semg/1.0.1"`).'''
assert old in s
s=s.replace(old,'''10.13026/grdj-qx06, read anonymously with `wfdb` (`pn_dir="semg/1.0.1"`) from PhysioNet's public bucket
`https://physionet-open.s3.amazonaws.com/semg/1.0.1/`, where `https://physionet.org/files/semg/1.0.1/`
redirects (physionet.org did not answer from the runner during the revision).''')
c["source"]=s.splitlines(keepends=True)
json.dump(nb, open(P,"w"), indent=1, ensure_ascii=False); open(P,"a").write("\n")
EOF
date -u; time ../../executed/nardo-2022/.venv/bin/jupyter nbconvert --to notebook --execute reproduce_nardo_2022.ipynb --output-dir $TMPDIR/nb --output run1.ipynb --ExecutePreprocessor.timeout=3000 --ExecutePreprocessor.kernel_name=python3 2>&1 | tail -5
```

```
Mon Dec 21 06:49:02 UTC 2026
[NbConvertApp] Converting notebook reproduce_nardo_2022.ipynb to notebook
[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.
[NbConvertApp] Writing 523900 bytes to /tmp/claude-1001/nb/run1.ipynb

real	4m34.675s
user	4m14.481s
sys	0m1.840s
```

**Agent calls Bash**

```bash
cat > $TMPDIR/show.py <<'EOF'
import json, sys
nb = json.load(open(sys.argv[1]))
for i in map(int, sys.argv[2:]):
    c = nb["cells"][i]
    print(f"===== {i} {c.get('metadata',{}).get('tags')}")
    for o in c.get("outputs", []):
        if "text" in o: print("".join(o["text"]))
        elif o.get("output_type") == "error": print("ERROR", o["ename"], o["evalue"])
        elif "data" in o and "text/plain" in o["data"]: print("".join(o["data"]["text/plain"])[:500])
EOF
python3 $TMPDIR/show.py $TMPDIR/nb/run1.ipynb 16 17 43 | cut -c1-250
```

```
===== 16 ['sanity']
processed 31 records, both legs, in 163 s
records used: 30 ; strides: 13917 ; kept by the outlier rule: 12854
stride duration (s), kept: median 1.069 range 0.888 to 1.4
co-contractions by method:

method
cwt_a             40288
cwt_a_mln         41377
cwt_a_nomerge    543830
cwt_a_wide        39586
cwt_b             36610
cwt_b_wide        36397
cwt_c             39201
cwt_c_wide        38866
dt                72733
dt_densigma      103361
dt_fixed          71694
dt_mln             2796

[... 73 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/show.py $TMPDIR/nb/run1.ipynb 46 49 | cut -c1-260 | grep -v "^ *mln\|^ *sln" ; python3 $TMPDIR/show.py $TMPDIR/nb/run1.ipynb 46 | grep -E "^ *(sln|mln) +dt +a +RT|^ *(sln|mln) +dt +b +RT|denoise"
```

```
===== 46 ['claim:table2-snr-summary']
denoise          dt snr  leg  TA raw mean  TA den mean  GL raw mean  GL den mean  TA raw SD  TA den SD  GL raw SD  GL den SD  TA raw median  TA den median  GL raw median  GL den median  TA improvement %  GL improvement %  means+impr within  all within  den min

first reading (sln, DT dt, SNR (a), right leg): {'TA raw mean': 18.4, 'TA den mean': 21.3, 'GL raw mean': 19.3, 'GL den mean': 22.3, 'TA raw SD': 3.5, 'TA den SD': 4.1, 'GL raw SD': 4.1, 'GL den SD': 4.5, 'TA raw median': 18.0, 'TA den median': 20.6, 'GL raw m

expected: {'TA raw mean': 14.5, 'TA den mean': 19.5, 'GL raw mean': 14.0, 'GL den mean': 18.7, 'TA raw SD': 7.0, 'TA den SD': 8.0, 'GL raw SD': 5.5, 'GL den SD': 7.1, 'TA raw median': 13.8, 'TA den median': 18.9, 'GL raw median': 14.4, 'GL den median': 18.4, '

most values within tolerance: {'denoise': 'mln', 'dt': 'dt_densigma', 'snr': 'b', 'leg': 'RT', 'means+impr within': 2, 'all within': 5}
readings with all four means and both improvements within tolerance: 0
readings with at least 7 of the 14 values within tolerance: 0
largest number within tolerance in any reading: means and improvements 2 of 6; all values 5 of 14

===== 49 ['claim:table2-per-subject-snr']
Table 2 means, as a check of the typing: {'TA raw': 14.5, 'TA den': 19.5, 'GL raw': 14.0, 'GL den': 18.7} (paper: 14.5, 19.5, 14.0, 18.7)

denoise          dt snr  leg  number, S28 out  number S1-S30  best matching

largest number of subjects with all four values within 10%: 1 of 30

first reading, per record (dB):
[... 41 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/show.py $TMPDIR/nb/run1.ipynb 52 54 | cut -c1-250
```

```
===== 52 ['sanity']
mean share active by tenth of the gait cycle (%):
                    act_0  act_10  act_20  act_30  act_40  act_50  act_60  act_70  act_80  act_90
dt          muscle                                                                               
dt          GL       61.0    74.0    91.0    99.0    67.0    14.0    18.0     7.0    13.0    53.0
            TA       65.0    45.0    40.0    65.0    33.0    70.0    97.0    87.0    89.0    98.0
dt_densigma GL       89.0    93.0    98.0   100.0    85.0    53.0    65.0    39.0    51.0    90.0
            TA       84.0    71.0    74.0    92.0    63.0    82.0    99.0    93.0    95.0    99.0
dt_fixed    GL       61.0    74.0    91.0    99.0    67.0    15.0    19.0     7.0    13.0    54.0
            TA       65.0    45.0    41.0    66.0    33.0    70.0    97.0    87.0    88.0    98.0

share of samples inside activations over the whole recording, both legs:
                    mean   min   max
dt          muscle                  
dt          GL      0.49  0.23  0.59
            TA      0.67  0.21  0.81
dt_densigma GL      0.75  0.54  0.84
            TA      0.83  0.48  0.89
dt_fixed    GL      0.49  0.22  0.61
            TA      0.67  0.20  0.81
[... 69 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/show.py $TMPDIR/nb/run1.ipynb 57 60 | cut -c1-260 | grep -v "^ *cwt_\(b\|c\|a_mln\|a_nomerge\|a_wide\) "
```

```
===== 57 ['claim:same-number-of-intervals']
leg                LT      RT    both
method                               
cwt_a           20598   19690   40288
cwt_b_wide      18635   17762   36397
cwt_c_wide      19908   18958   38866
dt              36329   36404   72733
dt_densigma     52121   51240  103361
dt_fixed        35929   35765   71694
dt_mln           1444    1352    2796
          cwt          dt  leg  cwt n   dt n  difference %
        cwt_a          dt   RT  19690  36404         -45.9
        cwt_a          dt   LT  20598  36329         -43.3
        cwt_a          dt both  40288  72733         -44.6
        cwt_a    dt_fixed   RT  19690  35765         -44.9
        cwt_a    dt_fixed   LT  20598  35929         -42.7
        cwt_a    dt_fixed both  40288  71694         -43.8
        cwt_a dt_densigma   RT  19690  51240         -61.6
        cwt_a dt_densigma   LT  20598  52121         -60.5
        cwt_a dt_densigma both  40288 103361         -61.0
[... 22 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/show.py $TMPDIR/nb/run1.ipynb 57 | grep "mean share"; python3 $TMPDIR/show.py $TMPDIR/nb/run1.ipynb 63 66 | cut -c1-250
```

```
mean share of the stride inside co-contraction intervals: {'cwt_a': 0.802, 'cwt_a_mln': 0.487, 'cwt_a_nomerge': 0.68, 'cwt_a_wide': 0.81, 'cwt_b': 0.839, 'cwt_b_wide': 0.84, 'cwt_c': 0.812, 'cwt_c_wide': 0.815, 'dt': 0.288, 'dt_densigma': 0.646, 'dt_fixed': 0.289, 'dt_mln': 0.006}
===== 63 ['claim:fig8-cwt-dt-each-subject']
  cwt          dt leg  tests  significant  significant, Bonferroni
cwt_a          dt  RT     60           53                       48
cwt_a          dt  LT     60           51                       43
cwt_a    dt_fixed  RT     60           52                       47
cwt_a    dt_fixed  LT     60           52                       43
cwt_a dt_densigma  RT     60           50                       46
cwt_a dt_densigma  LT     60           55                       50
cwt_b          dt  RT     60           52                       49
cwt_b          dt  LT     60           50                       48
cwt_b    dt_fixed  RT     60           55                       47
cwt_b    dt_fixed  LT     60           50                       47
cwt_b dt_densigma  RT     60           48                       44
cwt_b dt_densigma  LT     60           52                       47
cwt_c          dt  RT     60           48                       44
cwt_c          dt  LT     60           51                       46
cwt_c    dt_fixed  RT     60           51                       44
cwt_c    dt_fixed  LT     60           52                       43
cwt_c dt_densigma  RT     60           58                       53
[... 67 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/show.py $TMPDIR/nb/run1.ipynb 69 72 | cut -c1-250 | grep -v "^ *cwt_.* \(order\|phase5\) "; python3 $TMPDIR/show.py $TMPDIR/nb/run1.ipynb 69 | grep -E "cwt_a +RT +phase5 +fmax_b|cwt_a +RT +order +fmax |method"
```

```
===== 69 ['claim:fig9-max-frequency-swing-higher']
share of co-contractions whose frequency is on an edge of the grid (both legs):
    method       grid  fmax at top %  fmax_b at top %  fmin at bottom %  fmin_b at bottom %  fmax mean  fmax_b mean  fmin mean  fmin_b mean
     cwt_a  20-450 Hz           39.0             77.5              86.7                99.8      364.4        432.6       21.2         20.0
     cwt_b  20-450 Hz           41.2             78.0              87.0                99.8      367.4        433.1       21.2         20.0
     cwt_c  20-450 Hz           39.8             77.4              82.7                99.8      364.0        432.7       21.7         20.0
cwt_a_wide 10-1000 Hz           29.4             65.4              23.2                45.2      556.8        825.6       15.3         11.5
cwt_b_wide 10-1000 Hz           31.2             65.8              24.5                46.0      569.2        827.9       15.2         11.5
cwt_c_wide 10-1000 Hz           30.3             64.8              17.5                45.6      558.5        822.3       16.4         11.5

    method leg grouping   freq  min share bars stance/swing  mean stance  mean swing  max stance  max swing  mean higher  peak higher bar range  median SD within

20-450 Hz grid: readings with both higher in swing: 9 of 48 ; with one of the two: 31 ; neither: 8 ; mean higher in swing: 28
   largest bars where both hold (stance, swing): [[449.4, 450.0], [449.4, 450.0], [449.2, 450.0], [449.0, 450.0], [449.7, 450.0], [449.4, 450.0], [434.3, 450.0], [449.1, 450.0], [449.1, 450.0]]

wide grid: readings with both higher in swing: 18 of 48 ; with one of the two: 20 ; neither: 10 ; mean higher in swing: 30
   largest bars where both hold (stance, swing): [[974.3, 1000.0], [965.8, 976.9], [965.8, 976.9], [980.2, 1000.0], [991.6, 995.4], [991.6, 995.4], [958.2, 1000.0], [965.5, 1000.0], [965.5, 975.3], [884.4, 1000.0], [955.8, 992.1], [987.7, 994.2], [98

===== 72 ['claim:fig10-min-fr
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/show.py $TMPDIR/nb/run1.ipynb 72 | grep -E "True|cwt_a_wide +RT|cwt_a +RT"
```

```
cwt_a  RT    order   fmin        0.0           2.653          4.735       21.427      22.800                 False
     cwt_a  RT    order   fmin        0.1           1.003          1.730       20.896      21.997                 False
     cwt_a  RT    order fmin_b        0.0           0.021          0.027       20.003      20.008                 False
     cwt_a  RT    order fmin_b        0.1           0.006          0.034       20.002      20.014                 False
     cwt_a  RT   phase5   fmin        0.0           1.782          3.549       21.092      22.731                 False
     cwt_a  RT   phase5   fmin        0.1           1.052          2.652       20.950      22.436                 False
     cwt_a  RT   phase5 fmin_b        0.0           0.009          0.032       20.002      20.012                 False
     cwt_a  RT   phase5 fmin_b        0.1           0.009          0.033       20.002      20.013                 False
     cwt_a  LT    order   fmin        0.0           1.935          1.920       21.110      21.798                  True
cwt_a_wide  RT    order   fmin        0.0           5.145          6.789       16.199      18.182                 False
cwt_a_wide  RT    order   fmin        0.1           2.395          2.971       14.918      16.874                 False
cwt_a_wide  RT    order fmin_b        0.0           0.966          1.333       11.699      11.767                 False
cwt_a_wide  RT    order fmin_b        0.1           0.645          0.935       11.614      11.606                 False
cwt_a_wide  RT   phase5   fmin        0.0           3.555          5.467       15.204      18.007                 False
cwt_a_wide  RT   phase5   fmin        0.1           2.571          4.461       14.945      17.626                 False
cwt_a_wide  RT   phase5 fmin_b        0.0           0.791          0.898       11.632      11.647                 False
cwt_a_wide  RT   phase5 fmin_b        0.1           0.731          0.925       11.610
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/show.py $TMPDIR/nb/run1.ipynb 46 | grep "first reading"; python3 $TMPDIR/show.py $TMPDIR/nb/run1.ipynb 46 | awk 'NR>2 && NF>20 {print $5, $6, $7, $8, $17, $18, $19, $20, $21, $22}' | sort -n | sed -n '1p;$p'; python3 $TMPDIR/show.py $TMPDIR/nb/run1.ipynb 46 | awk 'NR>2 && NF>20' | sort -k17 -n | awk '{print $17,$18}' | sed -n '1p;$p'; python3 $TMPDIR/show.py $TMPDIR/nb/run1.ipynb 49 | grep -E "^ *(sln|mln)" | awk '{print $5,$6,$7}' | sort | uniq -c
```

```
first reading (sln, DT dt, SNR (a), right leg): {'TA raw mean': 18.4, 'TA den mean': 21.3, 'GL raw mean': 19.3, 'GL den mean': 22.3, 'TA raw SD': 3.5, 'TA den SD': 4.1, 'GL raw SD': 4.1, 'GL den SD': 4.5, 'TA raw median': 18.0, 'TA den median': 20.6, 'GL raw median': 18.7, 'GL den median': 21.7, 'TA improvement %': 15.9, 'GL improvement %': 15.5}
dt, SNR (a), right 21.3, 'GL raw mean': 19.3, 'GL
26.5 52.2 27.1 57.6 97.1 112.6 0 0 46.7 65.9
15.3 15.7
224.6 213.6
     46 0 0 0
      1 0 0 1
      7 1 1 0
```

**Agent calls Bash**

```bash
../../executed/nardo-2022/.venv/bin/python - <<'EOF'
import json, io, pandas as pd, os
nb=json.load(open(os.environ["TMPDIR"]+"/nb/run1.ipynb"))
txt="".join(nb["cells"][46]["outputs"][0]["text"])
tab=txt.split("\n\nfirst reading")[0]
df=pd.read_csv(io.StringIO(tab), sep=r"\s+")
print(df[["TA raw mean","GL raw mean","TA den mean","GL den mean","TA improvement %","GL improvement %","den min","den max"]].agg(["min","max"]))
print(df.sort_values("all within").tail(3)[["denoise","dt","snr","leg","means+impr within","all within"]])
print(df[(df.denoise=="mln")&(df.dt=="dt")][["snr","leg","TA raw mean","TA den mean","GL raw mean","GL den mean"]])
EOF
```

```
Exit code 1
Traceback (most recent call last):
  File "<stdin>", line 6, in <module>
  File "executed/nardo-2022/.venv/lib/python3.13/site-packages/pandas/core/frame.py", line 4336, in __getitem__
    indexer = self.columns._get_indexer_strict(key, "columns")[1]
              ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^
  File "executed/nardo-2022/.venv/lib/python3.13/site-packages/pandas/core/indexes/base.py", line 6557, in _get_indexer_strict
    self._raise_if_missing(keyarr, indexer, axis_name)
    ~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "executed/nardo-2022/.venv/lib/python3.13/site-packages/pandas/core/indexes/base.py", line 6606, in _raise_if_missing
    raise KeyError(f"None of [{key}] are in the [{axis_name}]")
KeyError: "None of [Index(['TA raw mean', 'GL raw mean', 'TA den mean', 'GL den mean',\n       'TA improvement %', 'GL improvement %', 'den min', 'den max'],\n      dtype='str')] are in the [columns]"
```

**Agent calls Bash**

```bash
../../executed/nardo-2022/.venv/bin/python - <<'EOF'
import json, io, pandas as pd, os
nb=json.load(open(os.environ["TMPDIR"]+"/nb/run1.ipynb"))
txt="".join(nb["cells"][46]["outputs"][0]["text"])
tab=txt.split("\n\nfirst reading")[0]
df=pd.read_fwf(io.StringIO(tab))
print(df.columns.tolist()[:6])
print(df[["TA raw mean","GL raw mean","TA den mean","GL den mean","TA improvement %","GL improvement %","den min","den max"]].agg(["min","max"]))
print(df.sort_values("all within").tail(3)[["denoise","dt","snr","leg","means+impr within","all within"]])
print(df[(df.denoise=="mln")&(df.dt=="dt")][["snr","leg","TA raw mean","TA den mean","GL raw mean","GL den mean"]])
EOF
```

```
Exit code 1
['denoise', 'dt', 'snr', 'leg', 'TA', 'raw']
Traceback (most recent call last):
  File "<stdin>", line 7, in <module>
  File "executed/nardo-2022/.venv/lib/python3.13/site-packages/pandas/core/frame.py", line 4336, in __getitem__
    indexer = self.columns._get_indexer_strict(key, "columns")[1]
              ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^
  File "executed/nardo-2022/.venv/lib/python3.13/site-packages/pandas/core/indexes/base.py", line 6557, in _get_indexer_strict
    self._raise_if_missing(keyarr, indexer, axis_name)
    ~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "executed/nardo-2022/.venv/lib/python3.13/site-packages/pandas/core/indexes/base.py", line 6609, in _raise_if_missing
    raise KeyError(f"{not_found} not in index")
KeyError: "['TA raw mean', 'GL raw mean', 'TA den mean', 'GL den mean', 'TA improvement %', 'GL improvement %'] not in index"
```

**Agent calls Bash**

```bash
../../executed/nardo-2022/.venv/bin/python -c "
import json;nb=json.load(open('reproduce_nardo_2022.ipynb'))
for i in (44,47,50,55,58,61,64,67,70,73,74,75,76):
    print('=====',i);print(''.join(nb['cells'][i]['source'])[:3000])
"
```

```
===== 44
**Result: reproduced.** Under every one of the 36 readings, denoising raises the SNR of all 30 TA and all 30 GL signals, and the paper's test (Mann-Whitney or t-test by Shapiro-Wilk) gives p below 0.05 for both muscles; under the first reading (sln denoising, SNR (a), right leg) p = 3e-05 for TA and 0.00043 for GL.
===== 47
**Result: not reproduced.** No reading gives the paper's values. Under the first reading (sln, SNR (a), right leg) the mean SNR is 21.1 dB raw and 26.5 dB denoised for TA and 20.2 and 25.0 dB for GL, improvements of 25.8% and 24.0%, against 14.5, 19.5, 14.0 and 18.7 dB and 34.5% and 33.6% in the paper. At most two of the four means and two improvements, and at most five of the 14 listed values, are within tolerance under any of the 36 readings. The SNR depends strongly on how signal and noise are separated, which the paper does not say.
===== 50
**Result: not reproduced.** Under any reading and any of the three ways of matching records to the paper's subjects, at most 1 of the 30 subjects has all four SNR values within 10% of Table 2. The per-record values follow the summary above: under the first reading raw TA SNR runs from 5.5 to 26.8 dB, where Table 2 has 2.4 to 27.3 dB.
===== 55
**Result: not reproduced.** The 30 distinct recordings hold 6946 strides on the left leg and 6971 on the right, 13,917 in all (12,854 after the outlier rule), below the tolerance range of 14,683 to 17,947 around the paper's 16,315. Every subject has at least 246 CWT co-contractions on each leg under every threshold reading, so the second part holds. The recordings total 129.2 min; 5 min per subject would give about 16,838 strides.
===== 58
**Result: not reproduced.** Over all kept strides of both legs CWT finds 40,288 co-contraction intervals (reading (a)) and DT 103,361, 61.0% fewer by CWT; over the claims file's readings the smallest difference is 60.5%, and over every variant here 41.5%. Without the 30 ms rule CWT finds 543,830.
===== 61
**Result: not rep
[... 79 more lines not kept]
```

**Agent calls Bash**

```bash
../../executed/nardo-2022/.venv/bin/python - <<'EOF'
import json, pandas as pd, os
nb=json.load(open(os.environ["TMPDIR"]+"/nb/run1.ipynb"))
txt="".join(nb["cells"][46]["outputs"][0]["text"])
names=["dn","dt","snr","leg","TArm","TAdm","GLrm","GLdm","TArs","TAds","GLrs","GLds","TArmed","TAdmed","GLrmed","GLdmed","TAimp","GLimp","w6","w14","dmin","dmax"]
rows=[l.split() for l in txt.splitlines() if l.strip().startswith(("sln","mln"))]
df=pd.DataFrame([r for r in rows if len(r)==22],columns=names)
for c in names[4:]: df[c]=df[c].astype(float)
print(len(df)); print(df[names[4:]].agg(["min","max"]).T)
print(df.sort_values(["w6","w14"]).tail(4)[["dn","dt","snr","leg","w6","w14"]])
print(df[(df.dt=="dt")][["dn","snr","leg","TArm","TAdm","GLrm","GLdm","TAimp","GLimp","dmin","dmax"]].to_string())
EOF
```

```
54
         min    max
TArm    11.8   26.5
TAdm    20.0   52.2
GLrm    15.3   27.1
GLdm    21.6   57.6
TArs     2.0    4.2
TAds     2.5    6.8
GLrs     3.0    4.8
GLds     3.9    7.1
TArmed  11.0   26.6
TAdmed  19.8   52.3
GLrmed  14.5   27.2
GLdmed  21.0   57.8
TAimp   15.3  224.6
GLimp   15.5  217.8
w6       0.0    2.0
w14      0.0    5.0
dmin     6.6   46.7
dmax    30.7   66.2
[... 24 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/nb/edit3.py <<'PYEOF'
import json
P = "reproduce_nardo_2022.ipynb"
nb = json.load(open(P)); C = nb["cells"]
def setsrc(i, s, start):
    assert "".join(C[i]["source"]).startswith(start), (i, "".join(C[i]["source"])[:50])
    C[i]["source"] = s.strip("\n").splitlines(keepends=True)
def rep(i, old, new):
    s = "".join(C[i]["source"]); assert old in s, (i, old[:50]); C[i]["source"] = s.replace(old, new).splitlines(keepends=True)

rep(46, 'print("readings with all four means and both improvements within tolerance:"',
    '''print("range over the readings: raw means TA", round(summ["TA raw mean"].min(), 1), "to", round(summ["TA raw mean"].max(), 1),
      "and GL", round(summ["GL raw mean"].min(), 1), "to", round(summ["GL raw mean"].max(), 1), "dB; improvements",
      round(summ[["TA improvement %", "GL improvement %"]].min().min(), 1), "to", round(summ[["TA improvement %", "GL improvement %"]].max().max(), 1),
      "%; subject SDs", round(summ[["TA raw SD", "GL raw SD"]].min().min(), 1), "to", round(summ[["TA raw SD", "GL raw SD"]].max().max(), 1), "dB (raw)")
print("readings with all four means and both improvements within tolerance:"''')

setsrc(44, """
**Result: reproduced.** Under every one of the 54 readings (denoising, DT setting, SNR estimate and leg), denoising raises the SNR of all 30 TA and all 30 GL signals, and the paper's test (Mann-Whitney or t-test by Shapiro-Wilk) gives p below 0.05 for both muscles; under the first reading (sln denoising, DT `dt`, SNR (a), right leg) p = 0.0012 for TA and 0.0092 for GL. Raw here is the band-passed signal before denoising, as the paper does not define it; the SNR levels themselves do not match Table 2 (next claim).
""", "**Result: reproduced.**")
setsrc(47, """
**Result: not reproduced.** No reading gives the paper's values. Under the first reading (sln, DT `dt`, SNR (a), right leg) the mean SNR is 18.4 dB raw and 21.3 dB denoised for TA and 19.3 and 22.3 dB for GL, improvements of 15.9% and 15.5%, against 14.5, 19.5, 14.0 and 18.7 dB and 34.5% and 33.6% in the paper; the SD over subjects is 3.5 to 4.5 dB against 5.5 to 8.0 dB. At most two of the four means and two improvements, and at most five of the 14 listed values, are within tolerance under any of the 54 readings, and those best readings use the first round's DT (`dt_densigma`), which marks most of each stride active. Raw means run from 11.8 to 26.5 dB and improvements from 15% to over 200% across readings: the SNR depends on how signal and noise are separated, which the paper does not say.
""", "**Result: not reproduced.**")
setsrc(50, """
**Result: not reproduced.** Under any reading and any of the three ways of matching records to the paper's subjects, at most 1 of the 30 subjects has all four SNR values within 10% of Table 2. Under the first reading raw TA SNR runs from 6.2 to 23.7 dB, where Table 2 has 2.4 to 27.3 dB. For the paper's subject 28 the recording is not in the dataset (S28 is a copy of S13), so that row cannot be matched in any case. S31, kept here, has no age, height or weight in `Subject_info.csv` and may be the subject the paper left out; the matching "number S1-S30" leaves it out, with the same result.
""", "**Result: not reproduced.**")
setsrc(55, """
**Result: not reproduced.** The 30 distinct recordings hold 6946 strides on the left leg and 6971 on the right, 13,917 in all (12,854 after the outlier rule), below the tolerance range of 14,683 to 17,947 around the paper's 16,315. Counting S28, the copy of S13, as well gives 14,358, still below it. The records hold 47 to 61 cycles per minute per leg (median 53.9), so the shortfall comes from the length of the recordings (129.2 min over the 30; 5 min per subject would give about 16,838 strides). Every subject has at least 246 CWT co-contractions on each leg under every threshold reading, so the second part holds.
""", "**Result: not reproduced.**")
setsrc(58, """
**Result: not reproduced.** Over all kept strides of both legs CWT finds 40,288 co-contraction intervals (reading (a)) and DT 72,733, 44.6% fewer by CWT; over the claims file's readings the smallest difference is 43.3%, and over every variant here 41.5%. Without the 30 ms rule CWT finds 543,830. The two methods mark very different parts of the stride: CWT intervals cover 80 to 84% of each stride under readings (a) to (c), DT overlaps 29%, in 5.7 pieces per stride. With the DT of the first round (`dt_densigma`), whose activations cover 75 to 83% of the samples, the difference is 61.0%.
""", "**Result: not reproduced.**")
setsrc(61, """
**Result: not reproduced.** Over the 30 subject means, the CWT early-stance co-contraction ends at 369 ms after heel strike on the right leg and the DT one at 68 ms (Mann-Whitney p = 4.1e-11), and the onsets differ too (16.0 against 26.4 ms, p = 0.016). In none of the 32 combinations of readings and DT variants are both tests non-significant; the offset differs in every one. The CWT interval under the 1% rule runs on through most of stance, while the DT overlap of TA and GL ends in loading response, where the DT timing is as expected (GL active in stance and TA in swing in all 30 subjects, cell above).
""", "**Result: not reproduced.**")
setsrc(64, """
**Result: not reproduced.** In the first reading (CWT (a) against DT, right leg) 53 of the 60 per-subject tests are significant (48 after Bonferroni correction); over the readings shown, 48 to 59 of 60 are (43 to 56 after Bonferroni).
""", "**Result: not reproduced.**")
setsrc(67, """
**Result: reproduced.** Co-contraction is found in early stance (H) in 29 of 30 subjects and in late swing in all 30, and late swing has the highest mean occurrence rate, 0.9992 on the right leg under reading (a), above mid stance (0.9824), push off (0.9957) and early swing (0.9847); the same holds for every threshold reading and both legs. This carries little weight. The CWT intervals cover about 80% of each stride (same-number-of-intervals), so the rates are near 1 in every phase but early stance (0.845), and the ranking rests on differences under 0.005. The 1% rule also marks stretches where one muscle is active and the other holds only residual noise. With denoising (b) late swing (0.8613) falls below push off (0.8825).
""", "**Result: reproduced.**")
setsrc(70, """
**Result: partially reproduced.** The mean over swing bars exceeds the mean over stance bars in 28 of the 48 combinations of readings on the 20 to 450 Hz grid (first reading, CWT (a), right leg, order grouping, frequency reading (a): 350.6 against 350.0 Hz). The largest bars cannot be compared: 39 to 41% of co-contractions have their maximum frequency (reading (a)) and 77 to 78% (reading (b)) on the top of the grid, 450 Hz. The 9 combinations where both conditions hold do so with a largest swing bar of 450.0 Hz against 434 to 449.7 Hz. On the wider grid (10 to 1000 Hz) the maxima move to the new top (fmax_b at 1000 Hz in 65% of co-contractions, mean 826 Hz, above the 450 Hz band-pass), so the maximum frequency under the 1% rule is set by the grid and the wavelet's spread, not by the signal. The mean condition holds; the peak condition is not measured here, so the claim is partially reproduced. Bars range from 165 to 450 Hz across subjects and the median SD over strides within a subject is 78.3 Hz.
""", "**Result: reproduced.**")
setsrc(73, """
**Result: reproduced.** The SD across stance bars exceeds that across swing bars under 1 of the 48 combinations of readings (CWT (a), left leg, order grouping, frequency reading (a): 1.935 against 1.920 Hz), which the criterion's rule (under one reading) makes reproduced; under the other 47 the swing bars vary more (first reading 2.653 against 4.735 Hz). On the 20 to 450 Hz grid the minimum frequency sits on the bottom edge, 20 Hz, in 83 to 87% of co-contractions (reading (a)) and in 99.8% (reading (b)). On the wider grid, where 17 to 25% sit on its bottom edge (reading (a)), the same single combination passes (4.03 against 3.90 Hz) and the other 47 do not. The claim passes by its own rule on one combination of 48, with the opposite in the rest, and the evidence for it is weak.
""", "**Result: reproduced.**")
json.dump(nb, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n")
PYEOF
../../executed/nardo-2022/.venv/bin/python $TMPDIR/nb/edit3.py && echo ok; date -u
```

```
ok
Mon Dec 21 06:55:23 UTC 2026
```

**Agent calls Bash**

```bash
cat > $TMPDIR/nb/edit4.py <<'PYEOF'
import json
P = "reproduce_nardo_2022.ipynb"
nb = json.load(open(P)); C = nb["cells"]
def rep(i, old, new):
    s = "".join(C[i]["source"]); assert old in s, (i, old[:50]); C[i]["source"] = s.replace(old, new).splitlines(keepends=True)
rep(73, "where 17 to 25% sit on its bottom edge", "where 18 to 25% sit on its bottom edge")
s = "".join(C[75]["source"])
start = s.index("| Claim | Outcome |"); end = s.index("**What was found about the dataset.**")
new = """| Claim | Outcome | Rests on an assumption |
|---|---|---|
| sim-detection-accuracy | not reproduced (precision 79.1%; reproduced under the rectangular truncation) | yes, simulation settings and the reading of sigma |
| sim-ae-5db-higher | reproduced (6 of 6; 4 to 6 over seeds) | yes, simulation settings and the reading of sigma |
| sim-ae-decreases-with-snr | reproduced (seed-sensitive) | yes, simulation settings and the reading of sigma |
| sim-ae-stable-above-5db | not reproduced | yes, simulation settings |
| sim-td-within-5ms | partially reproduced (12 of 16; seed-sensitive) | yes, simulation settings and the reading of sigma |
| table1-td-values | not reproduced | yes, simulation settings |
| snr-denoising-improves | reproduced | yes, SNR estimate and DT settings |
| table2-snr-summary | not reproduced | yes, SNR estimate and DT settings |
| table2-per-subject-snr | not reproduced | yes, SNR estimate and DT settings |
| stride-count | not reproduced (13,917 strides) | yes, stride rule |
| same-number-of-intervals | not reproduced | yes, DT settings and 30 ms rule |
| fig8-cwt-dt-population | not reproduced | yes, DT settings and 30 ms rule |
| fig8-cwt-dt-each-subject | not reproduced | yes, DT settings and 30 ms rule |
| fig7-early-stance-late-swing | reproduced (rates near 1 in every phase) | yes, 30 ms rule |
| fig9-max-frequency-swing-higher | partially reproduced (mean higher; peaks set by the grid) | yes, 30 ms rule, grouping and scales |
| fig10-min-frequency-variable-in-stance | reproduced (1 of 48 readings, on both grids) | yes, 30 ms rule, grouping and scales |

**How the analysis differs from the paper's.** The paper links no code and leaves open most settings of the
detectors. The simulated signals are generated here with assumed durations, overlaps and counts, and sigma is read
as the SD of a Gaussian envelope in time; read as the amplitude SD of a rectangularly truncated process, the
detection claim would be reproduced and the error claims would not. Several simulation outcomes change with the
seed. The 1% coscalogram rule, applied as written, splits each burst into many runs, because the coefficients of
the real db4 wavelet oscillate; runs and gaps under 30 ms (the DT's minimum activation) are merged and dropped.
The DT settings are not in the paper; Bonato's detector is run with its first threshold and r0 set from the noise
variance and the SNR, and the noise SD taken from the band-passed signal (the first round took it from the denoised
signal, which set the threshold far too low). Its activations follow the known timing of GL and TA in walking. The
CWT intervals cover about 80% of each stride, the DT overlaps about 29%, which is why the two disagree on counts and
on the early-stance offset. SNR is estimated three ways, as the claims file names, because the paper does not say
how signal and noise were separated. Under the 1% rule the frequency content of a co-contraction reaches the edges of
any scale grid tried (20 to 450 Hz and 10 to 1000 Hz), so the maximum and minimum frequencies largely measure the
grid.

"""
C[75]["source"] = (s[:start] + new + s[end:]).splitlines(keepends=True)
json.dump(nb, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n")
PYEOF
../../executed/nardo-2022/.venv/bin/python $TMPDIR/nb/edit4.py && echo ok
```

```
ok
```

**Agent calls Bash**

```bash
cd  && date -u && time python tools/entry.py all entries/nardo-2022 2>&1 | tail -30
```

```
Mon Dec 21 06:55:43 UTC 2026
Installed kernelspec registry-nardo-2022 in executed/nardo-2022/.venv/share/jupyter/kernels/registry-nardo-2022
0 error(s)
pass  reproduce_nardo_2022.ipynb  (274 s)

real	4m42.618s
user	4m22.092s
sys	0m4.432s
```

**Agent calls Bash**

```bash
E=executed/nardo-2022/reproduce_nardo_2022.ipynb; python3 $TMPDIR/show.py $E 46 | tail -6; python3 $TMPDIR/show.py $E 57 | tail -4 | cut -c1-300; python3 $TMPDIR/show.py $E 60 | tail -2; python3 $TMPDIR/show.py $E 23 | grep -A3 "without"; python3 $TMPDIR/show.py $E 78; for i in 69 72; do python3 $TMPDIR/show.py $E $i | grep grid: ; done
```

```
most values within tolerance: {'denoise': 'mln', 'dt': 'dt_densigma', 'snr': 'b', 'leg': 'RT', 'means+impr within': 2, 'all within': 5}
range over the readings: raw means TA 11.8 to 26.5 and GL 15.3 to 27.1 dB; improvements 15.3 to 224.6 %; subject SDs 2.0 to 4.8 dB (raw)
readings with all four means and both improvements within tolerance: 0
readings with at least 7 of the 14 values within tolerance: 0
largest number within tolerance in any reading: means and improvements 2 of 6; all values 5 of 14

intervals per kept stride: {'cwt_a': 3.13, 'cwt_a_mln': 3.22, 'cwt_a_nomerge': 42.31, 'cwt_a_wide': 3.08, 'cwt_b': 2.85, 'cwt_b_wide': 2.83, 'cwt_c': 3.05, 'cwt_c_wide': 3.02, 'dt': 5.66, 'dt_densigma': 8.04, 'dt_fixed': 5.58, 'dt_mln': 0.22}

mean share of the stride inside co-contraction intervals: {'cwt_a': 0.802, 'cwt_a_mln': 0.487, 'cwt_a_nomerge': 0.68, 'cwt_a_wide': 0.81, 'cwt_b': 0.839, 'cwt_b_wide': 0.84, 'cwt_c': 0.812, 'cwt_c_wide': 0.815, 'dt': 0.288, 'dt_densigma': 0.646, 'dt_fixed': 0.289, 'dt_mln': 0.006}

readings where neither subject-mean test is significant: 0 of 32

without the 30 ms merging (Gaussian envelope, claim's seed):
reading a: {'recall %': np.float64(98.5), 'precision %': np.float64(56.5), 'strict precision %': np.float64(21.2)} ; precision per SNR [44.0, 51.7, 67.6, 72.6]
reading b: {'recall %': np.float64(99.0), 'precision %': np.float64(49.4), 'strict precision %': np.float64(18.1)} ; precision per SNR [39.2, 46.2, 60.4, 64.8]
reading c: {'recall %': np.float64(99.5), 'precision %': np.float64(65.8), 'strict precision %': np.float64(9.7)} ; precision per SNR [49.7, 57.3, 77.2, 80.4]
Traceback (most recent call last):
  File "/tmp/claude-1001/show.py", line 4, in <module>
    c = nb["cells"][i]
        ~~~~~~~~~~~^^^
[... 5 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/nardo-2022-01.yaml",
 "offset": 20,
 "limit": 75
}
```

```
20	  runner:
21	    platform: GitHub Actions
22	    url: https://github.com/encorescience/encore-registry/actions/runs/50734577009
23	inputs:
24	- what: Simulated sEMG pairs for the six simulation claims, generated in the notebook as Methods 2.2 of the paper
25	    describes (80 to 120 Hz band-limited Gaussian noise modulated by a truncated Gaussian, plus Gaussian background
26	    noise, 1000 Hz, 1 s, SNR 5 to 20 dB), with the values the paper leaves open set as assumptions
27	    (cocontraction.simulate_pair); the paper's own simulated signals were not deposited.
28	  source: doi:10.3390/s22134886
29	outcomes:
30	- claim: sim-detection-accuracy
31	  outcome: not_reproduced
32	  notebook: reproduce_nardo_2022.ipynb
33	  output: claim:sim-detection-accuracy
34	  measured:
35	  - 97.8
36	  - 79.1
37	  assumed: true
38	  notes: Pooled over the four SNRs (100 pairs each), recall 97.8% and precision 79.1% under threshold reading (a) and
39	    the claim's seed. Over the three threshold readings and five seeds, recall is 97.2 to 99.5% and precision 69.4 to
[... 55 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/rec1.py <<'PYEOF'
P = "attempts/nardo-2022-01.yaml"
s = open(P).read()
def rep(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:70])
    s = s.replace(old, new)

rep("""    noise, 1000 Hz, 1 s, SNR 5 to 20 dB), with the values the paper leaves open set as assumptions
    (cocontraction.simulate_pair); the paper's own simulated signals were not deposited.""",
"""    noise, 1000 Hz, 1 s, SNR 5 to 20 dB), with the values the paper leaves open set as assumptions
    (cocontraction.simulate_pair), and as a variant with a rectangular truncation in time; the paper's own simulated
    signals were not deposited.""")

# sim-detection-accuracy
rep("""    Seeds give precision 77.4 to 80.1% under reading (a), all outside the tolerance.
  deviations:
  - The simulated signals are generated here;""",
"""    Seeds give precision 77.4 to 80.1% under reading (a), all outside the tolerance. Counting at most one true positive
    per pair gives 78.5% (reading (a)). Without the 30 ms merging precision is 49.4 to 65.8% over the readings. Under
    the amplitude reading of sigma (a rectangular truncation in time) recall is 100% and precision 92.2 to 96.9% over
    readings and seeds (95.7% under reading (a) and the claim's seed), within tolerance, so the outcome depends on how
    Methods 2.2 is read; the Gaussian envelope is kept as the better supported reading (see deviations).
  deviations:
  - Methods 2.2 says "Different simulated sEMG signals were created by varying the standard deviation, sigma, and the
    time support, 2 x alpha x sigma, of the Gaussian distribution" and "The variation in sigma was achieved according
    to the desired value of the SNR". Sigma is assumed to be the SD in time of a Gaussian envelope truncated at plus
    or minus alpha sigma, because the time support 2 x alpha x sigma has units of time only if sigma does, Figure 2
    draws a "Truncated Gaussian function" over each signal, and the ground truth is "the start and the end of the
    truncated Gaussian function". The other reading, sigma as the amplitude SD set by the SNR and the process cut by a
    rectangular window over the same support, is run as a variant under the same seeds.
  - The simulated signals are generated here;""")

# sim-ae-5db-higher
rep("""    (p = 0.064 and 0.052). The detection claim this depends on is not reproduced on precision; the AE is taken from
    the detection that overlaps the ground truth most.
  deviations:
  - Rests on the assumed simulation settings (see sim-detection-accuracy).""",
"""    (p = 0.064 and 0.052). Under three of the four other seeds the outcome would be partially reproduced. Under the
    rectangular truncation 0 or 1 of the six hold in every reading and seed, which would make the claim not
    reproduced. The detection claim this depends on is not reproduced on precision; the AE is taken from the
    detection that overlaps the ground truth most.
  deviations:
  - Rests on the assumed simulation settings and the reading of sigma (see sim-detection-accuracy).""")

# sim-ae-decreases
rep("""    seeds plus 1000, 3000 and 4000 one step rises in reading (a) (partially reproduced), and under every seed and
    reading the AE at 20 dB is below that at 5 dB.
  deviations:
  - Rests on the assumed simulation settings (see sim-detection-accuracy).""",
"""    seeds plus 1000, 3000 and 4000 one step rises in reading (a) (partially reproduced), and under every seed and
    reading the AE at 20 dB is below that at 5 dB. Under the rectangular truncation the offset AE at 20 dB is above
    that at 5 dB in every reading (reading (a) means 18.2, 12.6, 13.6 and 15.8 ms), which would make the claim not
    reproduced.
  deviations:
  - Rests on the assumed simulation settings and the reading of sigma (see sim-detection-accuracy).""")

# sim-ae-stable
rep("""    The outcome is the same under all seeds. The pairwise variant mostly finds 10 against 20 dB significant.""",
"""    The outcome is the same under all seeds. The pairwise variant mostly finds 10 against 20 dB significant. Under the
    rectangular truncation the onset test is not significant (p = 0.73, reading (a)) and the offset test is (p =
    0.0015), so the outcome is the same under both readings of sigma.""")

# sim-td
rep("""    5 dB (onset mean 19.86, median 20.0 ms; offset mean -18.87, median -15.0 ms). Under the other seeds 10, 10, 11 and
    10 of 16 are within (not reproduced); readings (b) and (c) give 7 to 10.
  deviations:
  - Rests on the assumed simulation settings (see sim-detection-accuracy).""",
"""    5 dB (onset mean 19.86, median 20.0 ms; offset mean -18.87, median -15.0 ms). Under the other seeds 10, 10, 11 and
    10 of 16 are within, which would make the claim not reproduced; readings (b) and (c) give 7 to 10. Under the
    rectangular truncation 1 to 3 of 16 are within (onset 10 to 20 ms early and offset as late at 10 to 20 dB).
  deviations:
  - Rests on the assumed simulation settings and the reading of sigma (see sim-detection-accuracy).""")

# table1
rep("""    events under 2 of the 5 seeds in reading (a). The SDs depend on the simulation settings the paper does not give.""",
"""    events under 2 of the 5 seeds in reading (a). The SDs depend on the simulation settings the paper does not give.
    The rectangular truncation gives SDs of 7.8 to 35.2 ms (reading (a)) and 1 or 2 of the 8 means within tolerance.""")

open(P, "w").write(s)
print("ok")
PYEOF
python3 $TMPDIR/rec1.py
```

```
ok
```

**Agent calls Bash**

```bash
sed -n '/^- claim: snr-denoising-improves/,/^findings:/p' attempts/nardo-2022-01.yaml | head -5; grep -n "^- claim: snr-denoising-improves\|^findings:" attempts/nardo-2022-01.yaml
```

```
- claim: snr-denoising-improves
  outcome: reproduced
  notebook: reproduce_nardo_2022.ipynb
  output: claim:snr-denoising-improves
  assumed: true
150:- claim: snr-denoising-improves
314:findings:
```

**Agent calls Bash**

```bash
cat > $TMPDIR/walk.yaml <<'EOF'
- claim: snr-denoising-improves
  outcome: reproduced
  notebook: reproduce_nardo_2022.ipynb
  output: claim:snr-denoising-improves
  assumed: true
  notes: Under all 54 combinations of denoising (sln, mln), DT setting (dt, dt_fixed, dt_densigma), SNR reading (a, b,
    c) and leg, the SNR rises in all 30 TA and 30 GL signals, and the paper's unpaired test gives p below 0.05 for both
    muscles. First reading (sln, DT dt, SNR (a), right leg) TA Mann-Whitney p = 0.0012, GL t-test p = 0.0092; the
    paired Wilcoxon variant gives p = 1.9e-09 for both. Raw is the band-passed signal before denoising, as the paper
    does not define it. The SNR levels do not match Table 2 (table2-snr-summary).
  deviations:
  - The paper does not say how sigma_s and sigma_n are separated; the three readings of the claims file are run, with
    activations from the DT on the denoised signal and the same mask for the raw and the denoised signal (assumed).
  - The denoising wavelet and depth are not stated (Methods 2.1 gives db4 and 6 levels for the CWT); db4 with 6 levels
    and the universal soft threshold, with one noise level (sln) or one per level (mln), as the claims file names.
    The CWT-coefficient reading (c) of the claims file was not run, as a db4 CWT has no inverse in PyWavelets.
  - DT settings assumed (see same-number-of-intervals).
  - S28, a copy of S13, is left out; the paper's 30 subjects are taken as the 30 distinct recordings.
- claim: table2-snr-summary
  outcome: not_reproduced
  notebook: reproduce_nardo_2022.ipynb
  output: claim:table2-snr-summary
  measured:
  - 18.4
  - 21.3
  - 19.3
  - 22.3
  - 3.5
  - 4.1
  - 4.1
  - 4.5
  - 18.0
  - 20.6
  - 18.7
  - 21.7
  - 15.9
  - 15.5
  assumed: true
  notes: Measured values are the first reading (sln, DT dt, SNR (a), right leg). Under none of the 54 readings are all
    four means and both improvements within tolerance; at most two of these six, and at most five of the 14 listed
    values, are within tolerance in any reading (mln denoising, the first round's DT dt_densigma, SNR (b), right leg),
    short of the half needed for partially reproduced. Raw SNR means run from 11.8 to 26.5 dB and improvements from
    15% to 225% across readings, so the result is driven by the SNR estimate, which the paper does not describe. The
    SD over subjects is 2.0 to 4.8 dB for the raw SNR in every reading, against 7.0 and 5.5 dB in Table 2. Denoised
    SNR ranges 7.3 to 30.7 dB under the first reading (paper 4.3 to 39.1).
  deviations:
  - As for snr-denoising-improves; every reading of the claims file was run, with the DT setting as an added variant.
- claim: table2-per-subject-snr
  outcome: not_reproduced
  notebook: reproduce_nardo_2022.ipynb
  output: claim:table2-per-subject-snr
  assumed: true
  notes: Under every SNR reading and three matchings of records to subjects (by number with S28 left out, by number
    S1 to S30 with S28 as S13 and S31 left out, and the assignment that best matches raw TA and GL SNR), at most 1 of
    30 subjects has all four values within 10% of Table 2, far below the 15 needed for partially reproduced. The
    paper's subjects 13 and 28 have different SNRs (TA raw 17.2 and 5.4 dB), while the dataset's S13 and S28 are one
    recording, so the recording of the paper's subject 28 is not in the dataset and that row cannot be tested
    (data_missing for that row). S31, kept in the first matching, has no age, height or weight in Subject_info.csv
    and may be the subject the paper left out. Under the first reading raw TA SNR runs from 6.2 to 23.7 dB, against
    2.4 to 27.3 dB in Table 2.
  deviations:
  - As for snr-denoising-improves. The reference values are the paper's Table 2, typed into the notebook.
- claim: stride-count
  outcome: not_reproduced
  notebook: reproduce_nardo_2022.ipynb
  output: claim:stride-count
  measured:
  - 13917
  - 246
  assumed: true
  notes: Heel strike to heel strike cycles in the 30 distinct recordings number 6946 (left) and 6971 (right), 13,917
    for both legs, below the tolerance range (14,683 to 17,947); 12,854 are kept by the outlier rule. Counting S28, the
    copy of S13, as well gives 14,358, still below. Per leg the count is less than half the paper's. The records hold
    47 to 61 cycles per minute per leg (median 53.9) and total 129.2 min over the 30; at the median stride of 1.069 s,
    5 min per subject would give about 16,838 strides, so the shortfall comes from the length of the recordings. The
    fewest CWT co-contractions in any subject on one leg are 246 (reading (b), right leg; 254 under reading (a)),
    above 90, so that part holds.
  deviations:
  - The paper does not say whether strides of one leg or both are counted, nor how strides are selected; heel strike is
    the start of a stance after swing in the footswitch phases, phases under 20 ms are merged (a standard choice), and
    the outlier rule (order H, F, P, S; 0.6 to 2.0 s; within 3 MAD of the median) follows the paper's ref. 35 in spirit
    with thresholds assumed.
  - The footswitch code is read from the data (level = 7 - 4 heel - 2 fifth metatarsal - 1 first metatarsal); the
    paper gives only the four phases.
- claim: same-number-of-intervals
  outcome: not_reproduced
  notebook: reproduce_nardo_2022.ipynb
  output: claim:same-number-of-intervals
  measured:
  - 40288
  - 72733
  assumed: true
  notes: Over all kept strides of both legs CWT reading (a) finds 40,288 intervals and DT 72,733 (44.6% fewer by CWT;
    right leg 19,690 against 36,404). Over the claims file's readings the smallest difference is 43.3%, and over every
    variant shown 41.5% (CWT with mln denoising against DT with a fixed first threshold, right leg). The 1% rule
    without the 30 ms merging gives 543,830 runs. CWT intervals cover 80 to 84% of each stride under readings (a) to
    (c), and DT overlaps 29%, in 5.7 pieces per stride. With the first round's DT (noise SD from the denoised signal,
    activations over 75 to 83% of the samples) the difference is 61.0%. The DT now used follows the known timing in
    every subject (GL more active in stance than in swing in 30 of 30, TA more active in swing than in mid stance in 30
    of 30, right leg).
  deviations:
  - The 1% coscalogram rule applied literally splits each burst into about 42 runs per stride, because the
    coefficients of the real db4 wavelet oscillate. Runs and gaps under 30 ms are merged and dropped, the minimum
    activation the claims file gives for the DT; this is an assumption, and the literal rule is shown as a variant.
  - Bonato's DT settings are not in the paper. Following the claims header (Bonato's settings, false alarm 0.05, m and
    r0 set from the noise variance and the SNR, activations under 30 ms dropped), the test of two successive samples is
    used with a window of m = 15 tests (assumed); for each r0 the first threshold giving an overall false alarm of 0.05
    is found, and the pair with the largest detection probability at the signal's SNR is kept, the SNR estimated from a
    first pass with a per-test false alarm of 0.05 (assumed). The noise SD is that of the quietest 10% of 50 ms windows
    of the band-passed signal (assumed). The fixed per-test false alarm, the noise SD from the denoised signal (the
    first round's setting) and the mln denoising are shown as variants.
  - CWT scales cover 20 to 450 Hz in 32 log-spaced steps (pseudo-frequency as MATLAB scal2frq), a standard choice from
    the claims file; the db4 wavelet is the cascade at 6 levels, reading "factorization in 6 levels" (Methods 2.1). A
    grid from 10 to 1000 Hz in 48 steps is run as a variant.
- claim: fig8-cwt-dt-population
  outcome: not_reproduced
  notebook: reproduce_nardo_2022.ipynb
  output: claim:fig8-cwt-dt-population
  assumed: true
  notes: On subject means of the right leg (first reading) the CWT early-stance co-contraction starts at 16.0 ms and
    ends at 369 ms after heel strike, the DT one at 26.4 and 68 ms (Mann-Whitney p = 0.016 for the onset and 4.1e-11
    for the offset). In all 32 combinations shown (CWT readings and mln, four DT settings, two legs) the offset differs
    (p below 1e-07); none has both tests non-significant. Pooled strides give smaller p still. The CWT interval under
    the 1% rule runs through most of stance, while the DT overlap ends in loading response.
  deviations:
  - As for same-number-of-intervals. Early stance is the first co-contraction with onset in H or F, as the criterion
    reads it.
- claim: fig8-cwt-dt-each-subject
  outcome: not_reproduced
  notebook: reproduce_nardo_2022.ipynb
  output: claim:fig8-cwt-dt-each-subject
  assumed: true
  notes: First reading (CWT (a) against DT, right leg) 53 of 60 per-subject tests significant, 48 after Bonferroni; over
    the readings and variants shown 48 to 59 of 60 (43 to 56 after Bonferroni).
  deviations:
  - As for fig8-cwt-dt-population.
- claim: fig7-early-stance-late-swing
  outcome: reproduced
  notebook: reproduce_nardo_2022.ipynb
  output: claim:fig7-early-stance-late-swing
  assumed: true
  notes: Under reading (a), right leg, co-contraction overlaps early stance (H) in 29 of 30 subjects at a rate above 0.1
    (S5 right leg has no H phase) and late swing in all 30; mean occurrence rates are 0.845 (H), 0.9824 (F), 0.9957
    (P), 0.9847 (early swing) and 0.9992 (late swing), late swing highest. The same holds under readings (b) and (c)
    and on the left leg. The result carries little weight. CWT intervals cover about 80% of each stride, so the rates
    are near 1 in every phase after heel contact and the ranking rests on differences under 0.005, and the 1% rule
    also marks stretches where only one muscle is active. With mln denoising late swing (0.861) is below push off
    (0.883), which would make the claim partially reproduced.
  deviations:
  - The phase split and occurrence measure are the criterion's; the CWT settings are as for same-number-of-intervals.
- claim: fig9-max-frequency-swing-higher
  outcome: partially_reproduced
  notebook: reproduce_nardo_2022.ipynb
  output: claim:fig9-max-frequency-swing-higher
  assumed: true
  notes: The mean over swing bars exceeds that over stance bars in 28 of the 48 combinations on the 20 to 450 Hz grid
    (threshold reading, leg, grouping, frequency reading, and a variant keeping only groups present in at least 10% of
    strides); first reading 350.6 against 350.0 Hz. The largest bars cannot be compared. 39 to 41% of co-contractions
    have their maximum frequency (reading (a)) and 77 to 78% (reading (b)) on the top of the grid, 450 Hz, and the 9
    combinations where both conditions hold have a largest swing bar of 450.0 Hz against 434 to 449.7 Hz in stance.
    On a grid from 10 to 1000 Hz the maxima move to the new top (reading (b) at 1000 Hz in 65% of co-contractions, mean
    826 Hz, above the 450 Hz band-pass); there 18 of 48 combinations meet both conditions, again with largest bars at
    or near 1000 Hz. The maximum frequency under the 1% rule is set by the grid and the wavelet's spread, so only the
    mean condition is measured, and the claim is partially reproduced. The first round recorded reproduced, from the
    9 combinations; the verifier showed these rest on the grid edge. Bars range 165 to 450 Hz across subjects under the
    first reading, and the median SD over strides within a subject is 78.3 Hz.
  deviations:
  - Grouping reading (b) of the claims file, clustering onsets in percent of the gait cycle, is run as grouping by the
    five phases of fig7 by onset; grouping (a) is stance or swing and order within the phase.
  - CWT settings as for same-number-of-intervals; the peak condition of the criterion is judged not measurable, as its
    values are the top of the scale grid.
- claim: fig10-min-frequency-variable-in-stance
  outcome: reproduced
  notebook: reproduce_nardo_2022.ipynb
  output: claim:fig10-min-frequency-variable-in-stance
  assumed: true
  notes: The SD across stance bars exceeds that across swing bars in 1 of the 48 combinations (CWT (a), left leg, order
    grouping, frequency reading (a), all groups - 1.935 against 1.920 Hz), which the criterion's rule (under one
    reading) makes reproduced. In the other 47 the swing bars vary more (first reading 2.653 against 4.735 Hz). On the
    20 to 450 Hz grid the minimum frequency is on the bottom edge, 20 Hz, in 83 to 87% of co-contractions (reading (a))
    and 99.8% (reading (b)). On a grid from 10 to 1000 Hz, where 18 to 25% are on its bottom edge (reading (a)), the
    same single combination passes (4.03 against 3.90 Hz) and the other 47 do not. The evidence for the claim is weak.
  deviations:
  - As for fig9-max-frequency-swing-higher.
EOF
python3 - <<'EOF'
import os
P="attempts/nardo-2022-01.yaml"; s=open(P).read()
a=s.index("- claim: snr-denoising-improves"); b=s.index("findings:\n")
s=s[:a]+open(os.environ["TMPDIR"]+"/walk.yaml").read()+s[b:]
open(P,"w").write(s)
EOF
date -u
```

```
Mon Dec 21 07:01:29 UTC 2026
```

**Agent calls Bash**

```bash
../../executed/nardo-2022/.venv/bin/python - <<'EOF'
import json
nb=json.load(open("executed/nardo-2022/reproduce_nardo_2022.ipynb"))
txt="".join(nb["cells"][60]["outputs"][0]["text"])
rows=[l.split() for l in txt.splitlines() if l.strip().startswith("cwt")]
print(len(rows)); print(max(float(r[11]) for r in rows), sum(float(r[7])>=0.05 for r in rows))
EOF
```

```
Exit code 127
/bin/bash: line 1: ../../executed/nardo-2022/.venv/bin/python: No such file or directory
```

**Agent calls Bash**

```bash
executed/nardo-2022/.venv/bin/python - <<'EOF'
import json
nb=json.load(open("executed/nardo-2022/reproduce_nardo_2022.ipynb"))
txt="".join(nb["cells"][60]["outputs"][0]["text"])
rows=[l.split() for l in txt.splitlines() if l.strip().startswith("cwt")]
print(len(rows)); print(rows[0]); print(max(float(r[12]) for r in rows), sum(float(r[7])>=0.05 for r in rows))
EOF
```

```
Exit code 1
33
['cwt', 'dt', 'leg', 'on_ms', 'cwt', 'on_ms', 'dt', 'on_ms', 'test', 'on_ms', 'p', 'on_ms', 'pooled', 'p', 'off_ms', 'cwt', 'off_ms', 'dt', 'off_ms', 'test', 'off_ms', 'p', 'off_ms', 'pooled', 'p', 'strides', 'with', 'one,', 'cwt/dt']
Traceback (most recent call last):
  File "<stdin>", line 5, in <module>
  File "<stdin>", line 5, in <genexpr>
ValueError: could not convert string to float: 'pooled'
```

**Agent calls Bash**

```bash
executed/nardo-2022/.venv/bin/python - <<'EOF'
import json
nb=json.load(open("executed/nardo-2022/reproduce_nardo_2022.ipynb"))
txt="".join(nb["cells"][60]["outputs"][0]["text"])
rows=[l.split() for l in txt.splitlines() if l.strip().startswith("cwt_")]
print(len(rows), rows[0])
print("max off p", max(float(r[11]) for r in rows), "onset ns", sum(float(r[7])>=0.05 for r in rows))
EOF
```

```
32 ['cwt_a', 'dt', 'RT', '16', '26.4', 'Mann-Whitney', '0.0163', '7.35e-35', '369', '68', 'Mann-Whitney', '4.08e-11', '0', '6398/5981']
max off p 0.0291 onset ns 0
```

**Agent calls Bash**

```bash
executed/nardo-2022/.venv/bin/python - <<'EOF'
import json
nb=json.load(open("executed/nardo-2022/reproduce_nardo_2022.ipynb"))
txt="".join(nb["cells"][60]["outputs"][0]["text"])
rows=[l.split() for l in txt.splitlines() if l.strip().startswith("cwt_")]
for r in rows:
    if float(r[11])>1e-7 or float(r[6])>=0.05: print(r)
print("onset ns", sum(float(r[6])>=0.05 for r in rows))
EOF
```

```
['cwt_a', 'dt', 'LT', '16.7', '26', 'Mann-Whitney', '0.186', '1.81e-19', '355', '65.6', 'Mann-Whitney', '3.69e-11', '0', '6393/6126']
['cwt_a', 'dt_fixed', 'LT', '16.7', '26.3', 'Mann-Whitney', '0.122', '1.56e-18', '355', '66.8', 'Mann-Whitney', '3.69e-11', '0', '6393/6107']
['cwt_c', 'dt', 'LT', '13.9', '26', 'Mann-Whitney', '0.13', '4.77e-05', '379', '65.6', 'Mann-Whitney', '3.02e-11', '0', '6398/6126']
['cwt_c', 'dt_fixed', 'LT', '13.9', '26.3', 'Mann-Whitney', '0.0701', '0.000141', '379', '66.8', 'Mann-Whitney', '3.02e-11', '0', '6398/6107']
['cwt_a_mln', 'dt_mln', 'RT', '56.3', '152', 'Mann-Whitney', '5.87e-06', '2.75e-52', '234', '176', 'Mann-Whitney', '0.0291', '1.93e-69', '5898/626']
['cwt_a_mln', 'dt_mln', 'LT', '64.5', '144', 'Mann-Whitney', '0.00212', '1.11e-47', '238', '167', 't-test', '0.00189', '9.91e-45', '5887/651']
onset ns 4
```

**Agent calls Bash**

```bash
python3 - <<'EOF'
P="attempts/nardo-2022-01.yaml"; s=open(P).read()
old="""    for the offset). In all 32 combinations shown (CWT readings and mln, four DT settings, two legs) the offset differs
    (p below 1e-07); none has both tests non-significant."""
new="""    for the offset). In all 32 combinations shown (CWT readings and mln, four DT settings, two legs) the offset differs
    (p below 0.03, and below 1e-07 in 30); the onset is not significant in 4, and none has both tests non-significant."""
assert old in s; s=s.replace(old,new); open(P,"w").write(s)
EOF
python3 -c "import yaml;yaml.safe_load(open('attempts/nardo-2022-01.yaml'))" && echo yaml ok
```

```
yaml ok
```

**Agent calls Bash**

```bash
python3 - <<'EOF'
P="attempts/nardo-2022-01.yaml"; s=open(P).read()
def rep(old,new):
    global s
    assert s.count(old)==1, old[:60]; s=s.replace(old,new)
rep("""    or point by point? (2) Which CWT scales were used? (3) Which settings of Bonato's double-threshold detector (window
    m, r0, first threshold, minimum activation and gap) and which noise estimate, on the denoised or the raw signal?
    Here runs and gaps under 30 ms were merged and dropped and the DT settings assumed; under them CWT finds 61% fewer
    co-contractions than DT, and the early-stance offsets differ by about 260 ms.""",
"""    or point by point? (2) Which CWT scales were used? Under the 1% rule the maximum and minimum frequencies reach the
    edges of every grid tried here (20 to 450 Hz and 10 to 1000 Hz), so Figures 9 and 10 depend on them. (3) Which
    settings of Bonato's double-threshold detector (window m, r0, first threshold, minimum activation and gap) and
    which noise estimate, on the denoised or the raw signal? Here runs and gaps under 30 ms were merged and dropped and
    the DT settings assumed; under them CWT finds 45% fewer co-contractions than DT, and the early-stance offsets differ
    by about 300 ms.""")
rep("""    sigma and alpha, how the two activities were placed to overlap, which band-pass filter, and how detections were
    matched to the ground truth? Under the settings assumed here precision is about 79% and the time-delay SDs are 3 to
    10 times those of Table 1.""",
"""    sigma and alpha, how the two activities were placed to overlap, which band-pass filter, and how detections were
    matched to the ground truth? Was sigma the SD in time of a Gaussian envelope, or the amplitude SD of a process cut
    by a rectangular window? Under the settings assumed here precision is about 79% and the time-delay SDs are 3 to 10
    times those of Table 1; with a rectangular window precision is about 96%, but the error no longer grows at low
    SNR and the time delays are biased by 10 to 20 ms.""")
open(P,"w").write(s)
EOF
grep -n "^findings:" -A3 attempts/nardo-2022-01.yaml | head; grep -c "^- kind" attempts/nardo-2022-01.yaml
```

```
334:findings:
335-- kind: other
336-  about: data
337-  severity: critical
10
```

**Agent calls Bash**

```bash
python3 - <<'EOF'
P="attempts/nardo-2022-01.yaml"; s=open(P).read()
old="""    reports 16,315 strides for its 30 subjects. Whether part of the walking was not deposited cannot be told from the
    files."""
new="""    reports 16,315 strides for its 30 subjects (14,358 with S28, the copy of S13, counted too). The cadence is normal
    (47 to 61 cycles per minute per leg), so the shortfall comes from the length of the recordings. Whether part of
    the walking was not deposited cannot be told from the files."""
assert old in s; s=s.replace(old,new); open(P,"w").write(s)
EOF
tail -5 attempts/nardo-2022-01.yaml
```

```
- kind: methods_unavailable
  statement: Which data and grouping the walking results use is not given. For the authors - which leg or legs, which
    of the dataset's 31 records are the paper's 30 subjects (S13 and S28 are the same recording), how strides were
    selected (the deposited recordings hold 13,917 cycles against 16,315), and how co-contractions were grouped across
    strides into the bars of Figures 7, 9 and 10?
```

**Agent calls Bash**

```bash
cat >> attempts/nardo-2022-01.yaml <<'EOF'
verifications:
- date: '2026-12-21'
  kind: agent
  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
  reviewed: Round 1. The first executed notebook with the conclusion cells and the summary removed, the helper module
    cocontraction.py and the claims file, with the paper's full text. The verifier ran its own synthetic tests of the
    DT noise estimate, the coscalogram rule and the CWT time shift, and checked the methods, quotes and statistics
    passages of the claims file against the paper. It had no attempt record. Its report is
    transcripts/nardo-2022/verifier-1-report.md.
  results:
  - claim: sim-detection-accuracy
    agrees: true
    outcome: not_reproduced
    reason: Pooled recall is 97 to 99.5%, inside tolerance, but pooled precision is 69 to 81% under every reading and
      seed, against 100 +- 10 (cell 22). At 5 dB precision falls to 51 to 63%. (Problem 3) sigma is treated as the SD
      of the time envelope, while "the variation in sigma was achieved according to the desired value of the SNR"
      suggests an amplitude parameter; the overlap and duration ranges are the author's own, so all simulation
      outcomes depend on this one design. (Problem 10) Every fragment that overlaps the ground truth counts as a true
      positive, which is lenient. (C) Simulation precision without the 30 ms rule, a run under the amplitude reading
      of sigma and a plot of one simulated pair were not available.
    response: The amplitude reading of sigma (a rectangular truncation in time over the same support) is now run under
      every threshold reading and the five seeds. It gives recall 100% and precision 92.2 to 96.9%, within tolerance,
      so the two readings give different outcomes. The Gaussian envelope is kept as the better supported reading (the
      time support 2 x alpha x sigma, the truncated Gaussian function of Figure 2 and its start and end as the ground
      truth), recorded as an assumption with its reasons, and the question added to the simulation finding for the
      authors. Also added - precision without the 30 ms merging (49.4 to 65.8%), a strict precision counting one true
      positive per pair (78.5%), and a plot of one simulated pair under each reading. Outcome unchanged.
  - claim: sim-ae-5db-higher
    agrees: true
    outcome: reproduced
    reason: Reading a with the claim's seed gives 6 of 6 comparisons p < 0.05 with 5 dB higher (cell 24). This is
      fragile - other seeds and readings give 4 to 5 of 6, and the 10 dB offset tests sit at p 0.02 to 0.06. (Problem
      4) The other four seeds would downgrade the claim, and the notebook does not say this. (Problem 3) The outcome
      rests on the one simulation design.
    response: The result text and notes now say that under three of the four other seeds the outcome would be partially
      reproduced, and the outcome is marked seed-sensitive. Under the rectangular truncation 0 or 1 of the six
      comparisons hold, which is now reported. Outcome unchanged, as the claim's seed decides it.
  - claim: sim-ae-decreases-with-snr
    agrees: true
    outcome: reproduced
    reason: With the claim's seed, mean and median AE fall at every step for onset and offset under readings a, b and c
      (cell 26). Under other seeds, 20 dB is still below 5 dB in every run.
    response: The rectangular truncation is now run; under it the offset AE at 20 dB is above that at 5 dB, which is
      reported as a variant. Outcome unchanged.
  - claim: sim-ae-stable-above-5db
    agrees: true
    outcome: not_reproduced
    reason: The 10/15/20 dB Kruskal-Wallis test is significant for offset in all 15 reading x seed runs, and for onset
      in 12 of 15 (cell 28).
    response: The rectangular truncation gives the same outcome (offset p = 0.0015, onset not significant), now
      reported. Outcome unchanged.
  - claim: sim-td-within-5ms
    agrees: true
    outcome: partially_reproduced
    reason: Reading a with the claim's seed gives 12 of 16 values within +-5.5 ms, which meets the partial cut-off (cell
      30). Every other seed and reading gives 7 to 11, and the 5 dB values reach about +-19 ms. (Problem 4) Only the
      claim's seed gives 12 of 16, and the notebook does not say this.
    response: The result text and notes now say that the other seeds would make the claim not reproduced. The
      rectangular truncation gives 1 to 3 of 16, now reported. Outcome unchanged.
  - claim: table1-td-values
    agrees: true
    outcome: not_reproduced
    reason: At most 6 of 8 means are within the reported SD, and 0 of 8 SDs are within 10% in every run (cell 32). The
      simulated TD SDs (11 to 76 ms) are 3 to 10 times the paper's.
    response: The rectangular truncation gives SDs of 7.8 to 35.2 ms and 1 or 2 of the 8 means within tolerance, now
      reported. Outcome unchanged.
  - claim: snr-denoising-improves
    agrees: true
    outcome: reproduced
    reason: In all 36 readings all 60 signals rise, and both non-paired tests give p < 0.05 (cell 36). The SNR levels
      themselves do not match the paper. (Problem 1) The "denoised" DT mask sets its noise level from the denoised
      signal, which marks far too much as active. (Problem 8) "Raw" SNR is measured after the 20 to 450 Hz band-pass;
      the paper does not define raw.
    response: The DT now takes its noise SD from the band-passed signal and sets its first threshold and r0 from the
      SNR; the first round's DT is kept as a variant. All 54 readings still give a rise in all 60 signals and p below
      0.05. The notes say that raw is the band-passed signal. Outcome unchanged.
  - claim: table2-snr-summary
    agrees: true
    outcome: not_reproduced
    reason: The best reading has 2 of 6 means and improvements within tolerance and 5 of 14 values overall. No reading
      reaches half (cell 38). (Problem 1) The "denoised" mask drives the primary reading; only the "bandpassed" variant
      is sound.
    response: The first reading now uses the corrected DT. Under the 54 readings at most 2 of 6 and 5 of 14 values are
      within tolerance, and the best reading uses the first round's DT. Measured values and notes updated. Outcome
      unchanged.
  - claim: table2-per-subject-snr
    agrees: true
    outcome: not_reproduced
    reason: The most subjects with all four values within 10% is 1 of 30, under any reading or matching (cell 40).
      (Problem 7) The archive's S28.dat is byte-identical to S13.dat, so the recording of the paper's subject 28 is
      missing (data_missing for that row); the notebook keeps S31, which has no age, height or weight in
      Subject_info.csv and may be the subject the paper excluded on BMI. No outcome changes.
    response: The notes and result text now say that the row of subject 28 cannot be tested, that S31 lacks its
      subject data, and that the matching by number S1 to S30 leaves S31 out with the same result. With the corrected
      DT at most 1 of 30 subjects match. Outcome unchanged.
  - claim: stride-count
    agrees: true
    outcome: not_reproduced
    reason: Both legs give 13,917 cycles (12,854 kept), below the 14,683 lower bound; per leg about 6.9k. Bursts per
      subject (at least 180) do pass (cell 43). (C) The stride count with S28 included and strides per minute per
      record were not printed; as a rough check, 129 minutes at 1.07 s per stride is about 14,500 over both legs.
    response: The notebook now prints the count with S28 included (14,358, still below the bound) and the cycles per
      minute per leg of every record (47 to 61, median 53.9), which show that the shortfall comes from the length of
      the recordings. Outcome unchanged.
  - claim: fig8-cwt-dt-population
    agrees: true
    outcome: not_reproduced
    reason: 0 of 24 readings have both subject-mean tests non-significant. The CWT early-stance offset is about 370 ms
      against 70 to 115 ms by DT (cell 47). The DT reference is miscalibrated (problem 1), so confidence is low. (C)
      The notebook needs the active fraction for dt_rawsigma and the per-subject TA and GL activation timing as percent
      of gait cycle compared with known patterns.
    response: The DT is corrected (noise SD from the band-passed signal, first threshold and r0 from the SNR). A new
      cell prints the active fraction of every DT setting (now 0.49 for GL and 0.67 for TA, against 0.75 and 0.83
      before) and the activation timing by tenth of the gait cycle per subject; GL is more active in stance than in
      swing and TA more in swing than in mid stance in 30 of 30 subjects. With it the offsets are 369 against 68 ms (p
      = 4.1e-11) and 0 of 32 combinations pass. Outcome unchanged.
  - claim: fig8-cwt-dt-each-subject
    agrees: true
    outcome: not_reproduced
    reason: 48 to 59 of the 60 per-subject tests are significant in every reading, and 43 to 56 after Bonferroni (cell
      49). (Problem 9) An impulse peaks 0 to 6 samples (up to 3 ms) early at the larger scales of the CWT, small next to
      the AE values.
    response: Rerun with the corrected DT, 53 of 60 in the first reading and 48 to 59 over all. The CWT time shift is
      left as is, as it is under 3 ms. Outcome unchanged.
  - claim: same-number-of-intervals
    agrees: true
    outcome: not_reproduced
    reason: CWT finds 41 to 65% fewer intervals than DT under the claims-file readings, and the closest of any variant
      is 41.5% (cell 45). (Problem 1) DT marks 75 to 84% of samples active. (C) The fraction of each stride covered by
      CWT intervals for every reading was not printed.
    response: With the corrected DT CWT finds 44.6% fewer (43.3% at closest under the claims file's readings, 41.5%
      over all variants). The notebook now prints the share of each stride inside the intervals of every method (CWT
      80 to 84%, DT 29%) and the intervals per stride. Outcome unchanged.
  - claim: fig7-early-stance-late-swing
    agrees: true
    outcome: reproduced
    reason: Late swing has the highest mean occurrence, and early stance and late swing appear in 29 to 30 subjects, for
      cwt_a, cwt_b and cwt_c (cell 51). This carries little weight - occurrence is 0.84 to 1.00 in every phase (problem
      4). (Problem 5) The ranking rests on differences of about 0.003, and the 1% rule marks regions where one muscle
      is active and the other carries only residual noise, so the pass is not evidence that co-contraction is specific
      to those phases.
    response: The result text and notes now say the result carries little weight, give the CWT stride coverage (about
      80%) and the single-muscle stretches the 1% rule marks. Outcome unchanged, as the criterion gives it.
  - claim: fig9-max-frequency-swing-higher
    agrees: false
    outcome: partially_reproduced
    reason: Read literally, 9 of 48 readings meet both conditions, which would count as reproduced. But each "peak
      higher" in those rows is 449.x against 450.0 Hz at the top of the scale grid. "Mean higher in swing" holds in
      most fmax_b readings (cell 53). (Problem 2) fmax_b is often exactly 450 Hz, the outcome is set by the grid limits,
      and no other scale range is run. (C) The share of co-contractions whose fmax is 450 Hz, and a rerun with a wider
      scale range, were not available.
    response: Changed to partially reproduced. The notebook now prints the share of co-contractions on each edge of the
      grid (fmax 39 to 41% and fmax_b 77 to 78% at 450 Hz) and reruns readings (a) to (c) on a grid from 10 to 1000 Hz.
      There the maxima move to the new top (fmax_b mean 826 Hz, above the 450 Hz band-pass), so the peak condition
      measures the grid; only the mean condition is measured, and it holds in 28 of 48 combinations.
  - claim: fig10-min-frequency-variable-in-stance
    agrees: false
    outcome: not_reproduced
    reason: Stance SD exceeds swing SD in 1 of 48 readings, and fmin is pinned near the 20 Hz bottom of the grid (cell
      55). (Problem 2) fmin_b averages 20.00 Hz and fmin about 21 Hz, so the outcome is set by the grid limits.
    response: Kept as reproduced, with the disagreement recorded. On the wider grid (10 to 1000 Hz) fmin sits on the
      bottom edge in 18 to 25% of co-contractions (reading (a)) where it is there in 83 to 87% on the 20 to 450 Hz
      grid, and the same single combination passes (4.03 against 3.90 Hz), so the pass is not only an effect of the
      grid edge. The criterion makes the claim reproduced when one reading passes, and that combination is one of the
      claims file's readings. The notes and result text say the evidence is weak - 1 of 48 combinations on each grid,
      the opposite in the other 47.
EOF
python3 -c "import yaml;d=yaml.safe_load(open('attempts/nardo-2022-01.yaml'));print(len(d['verifications'][0]['results']))"
```

```
16
```

**Agent calls Bash**

```bash
python3 - <<'EOF'
P="entries/nardo-2022/README.md"; s=open(P).read()
def rep(o,n):
    global s
    assert o in s, o; s=s.replace(o,n)
rep("| Maximum frequency higher in swing | Reproduced |","| Maximum frequency higher in swing | Partially reproduced |")
rep("""- `reproduce_nardo_2022.ipynb`: the analysis. It takes about three minutes, about half of it reading the
  records.""","""- `reproduce_nardo_2022.ipynb`: the analysis. It takes about five minutes, about half of it reading and processing
  the records. The files are read from PhysioNet's public bucket `physionet-open` on S3, where
  `physionet.org/files/semg/1.0.1/` redirects.""")
open(P,"w").write(s)
P="entries/nardo-2022/entry.yaml"; s=open(P).read(); s=s.replace("runtime_minutes: 3","runtime_minutes: 5"); open(P,"w").write(s)
EOF
grep -n "three minutes\|3 min" entries/nardo-2022/reproduce_nardo_2022.ipynb | head
```

```
143:    "a footswitch, a goniometer and five sEMG channels per leg. The record lengths run from about 2 to 5.3 min.\n",
1603:    "- The recordings last 2.0 to 5.3 min (median 4.26), against \"around 5 min\" in the description, and hold 13,917\n",
```

**Agent calls Bash**

```bash
date -u && python tools/entry.py all entries/nardo-2022 2>&1 | tail -8
```

```
Mon Dec 21 07:02:50 UTC 2026
Installed kernelspec registry-nardo-2022 in executed/nardo-2022/.venv/share/jupyter/kernels/registry-nardo-2022
0 error(s)
pass  reproduce_nardo_2022.ipynb  (272 s)
```

**Agent calls Bash**

```bash
E=executed/nardo-2022/reproduce_nardo_2022.ipynb; python3 $TMPDIR/show.py $E 21 76 | head; python3 $TMPDIR/show.py $E 57 | grep smallest; grep -n "—\|rather" attempts/nardo-2022-01.yaml entries/nardo-2022/README.md entries/nardo-2022/cocontraction.py | head; grep -c "—\|rather" entries/nardo-2022/reproduce_nardo_2022.ipynb; git status --short
```

```
===== 21 None
Gaussian envelope: ground truth 334 to 435 ms; detected [(329, 439)]
rectangular truncation: ground truth 334 to 435 ms; detected [(315, 443)]

<Figure size 900x500 with 2 Axes>
===== 76 None
notebook ran in 4.4 min

smallest absolute difference under the claims file's readings (cwt_a/b/c against dt): 43.3 %
smallest over every variant: 41.5 % ['cwt_a_mln', 'dt_fixed', 'RT']
0
 M attempts/nardo-2022-01.yaml
 M entries/nardo-2022/README.md
 M entries/nardo-2022/cocontraction.py
 M entries/nardo-2022/entry.yaml
 M entries/nardo-2022/reproduce_nardo_2022.ipynb
?? .bash_profile
?? .bashrc
?? .gitconfig
?? .idea
[... 7 more lines not kept]
```

**Agent**

I've revised the attempt against the round-1 report and re-ran the entry with `python tools/entry.py all entries/nardo-2022`. It passed with 0 errors, and every conclusion matches the new numbers. Nothing is committed.

**Outcome changes**
- **fig9-max-frequency-swing-higher: reproduced → partially reproduced**, as the verifier proposed. 39–78% of maximum frequencies sit exactly on the 450 Hz top of the scale grid. On a wider grid (10–1000 Hz) they move to the new top, averaging 826 Hz, which is above the 450 Hz band-pass. So the "peak higher" condition measures the grid, not the signal. Only the "mean higher" condition is measured, and it holds in 28 of 48 combinations.
- **fig10-min-frequency-variable-in-stance: kept as reproduced**, with the verifier's disagreement recorded (it would give not reproduced). On the wider grid the minimum frequency is no longer pinned at the bottom edge, and the same single combination still passes. The criterion counts one passing reading as reproduced. The record says the evidence is weak: 1 of 48 combinations on each grid, the opposite in the other 47.
- **No other outcome changed.**

**What I fixed or added**
- **Double-threshold (DT) reference (problem 1):**
  - The noise level now comes from the band-passed signal, not the denoised one.
  - The first threshold and r0 are set from the signal-to-noise ratio, as the claims header describes Bonato's method.
  - The first round's DT setting is kept as a variant.
  - Active share is now 0.49 for GL and 0.67 for TA, against 0.75 and 0.83 before.
  - A new cell shows activation timing across the gait cycle for every subject: GL is more active in stance and TA in swing in 30 of 30.
  - The comparison claims still fail. CWT finds 44.6% fewer intervals than DT. The early-stance offsets are 369 ms against 68 ms.
- **Simulation (problems 3, 4, 10):**
  - I ran the verifier's amplitude reading of σ, where the signal is cut by a rectangular window in time.
  - Under it, precision is 92–97%, so the detection claim would be reproduced. But the error claims then fail: 0–1 of 6 comparisons hold, and time delays are biased by 10–20 ms.
  - I kept the Gaussian-envelope reading. The paper gives a "time support 2×α×σ", which only has units of time if σ does, and Figure 2 draws a "truncated Gaussian function". This is recorded as an assumption, and the question is added to the simulation finding for the paper's authors.
  - Also added: precision without the 30 ms merging rule (49–66%), a strict precision that counts one true positive per pair (78.5%), and a plot of one simulated pair under each reading.
  - The text now says which outcomes would drop under other random seeds.
- **Other outputs the verifier asked for:**
  - Share of each stride covered by intervals: CWT about 80%, DT about 29%.
  - Stride count with S28 included: 14,358, still below the paper's range.
  - Cycles per minute per record, which are normal, so the shortfall comes from short recordings.
  - Shares of frequencies sitting on the grid edges, and the fig9/fig10 rerun on the wider grid.
  - Notes that the paper's subject 28 recording is missing from the dataset and that S31 has no subject data.
  - A note on how "raw" SNR is defined.
- **Record and README:** the attempt record now has updated notes and measured values, two revised findings, and the round-1 `verifications` block. The README table is updated and the runtime is now 5 min.

**Things to know**
- physionet.org stopped answering from this runner partway through, even outside the sandbox. I switched reading to PhysioNet's public S3 bucket (`physionet-open`), which the registry's archive notes say physionet.org redirects to. Whole files are still checked against `SHA256SUMS.txt`. Revert this if physionet.org should stay the source.
- I left the CWT time shift (problem 9, under 3 ms) as it was.
- I added no question for a reader, because the verifier found no place where the claims file misreads the paper.
- There are untracked files at the repository root (`.bashrc`, `.idea`, `scripts` and others) that I did not create. I left them alone.

## End of run

92 turns, 38 minutes, $6.17 at API prices, result: success.
