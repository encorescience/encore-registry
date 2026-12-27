# jager-2018 · author-revise-1 · run 47044311343

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/jager-2018/verifier-1-report.md; ls entries/jager-2018 entries/jager-2018/*; ls questions | head
```

```
Thu Dec  3 05:48:32 UTC 2026
**A. Outcomes** (26 claims in the claims file: 22 tested in `reproduce_jager_2018.ipynb`, 4 in `reproduce_jager_2018_tpehgdb.ipynb`; no claim is treated as blocked)

| Claim | Outcome | Reason |
|---|---|---|
| tpehgt-composition | partially_reproduced | Cell 19: 15 of 16 values hold. All counts and week means match exactly. The mean length of non-pregnant intervals is 102.2 s against 92 ± 9.2 s. |
| labor-split-counts | reproduced | Cell 21: the "at most 3 weeks" boundary gives 35/12/41/12 exactly. |
| fig5-6-example-spectrograms | reproduced | Cell 24: t011 is higher than p006 for S3 and TOCO on both measures and both filter orders (ratios 2.99 to 37). |
| fig7-b1-peak-frequency | not_reproduced | Cell 27: reading (a) gives 1.014 to 1.439 Hz and reading (b) 1.000 to 1.871 Hz. Neither lies within 1.08 to 1.65 Hz. |
| harmonics-b2-b3 | reproduced | Cell 29: both harmonics match in 44 of 84 intervals (0.524), against 0.29 in the preterm reference. This is one interval above the threshold. |
| table1-contraction-pa-b1 | not_reproduced | Cell 31: at most 5 of 16 values within tolerance under any reading, and the group order fails in every reading. |
| table1-dummy-pa-b1 | not_reproduced | Cell 33: at most 8 of 16 within tolerance (order 2), and the group order fails. |
| table1-ratio-toco-s2 | not_reproduced | Cell 36: TOCO>S2 order holds in 1 of 4 cases (main reading) and 3 of 4 (order 2). Values within tolerance: 1 of 8 (main). |
| fig13-dummy-above-contraction | partially_reproduced | Cell 38: 11 of 12 EHG pairs hold in every reading; S2 preterm labor fails (0.88). The TOCO ratios fit the range except preterm nonlabor in the main reading (0.576). |
| fig13-s1-strongest-dummy | reproduced | Cell 40: S1 is highest in 4 of 4 groups in every reading. |
| term-above-preterm-pa-b1 | partially_reproduced | Cell 42: at the claim's seed 4 of 6 cases hold (S2 and S3 contraction p = 0.011). The other seeds give 6 of 6. Contraction p of 0.008 to 0.0
[... 67 more lines not kept]
```

**Agent calls Bash**

```bash
wc -l docs/protocol.md; grep -n "^#" docs/protocol.md
```

```
819 docs/protocol.md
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
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,42p docs/protocol.md; sed -n 199,330p docs/protocol.md
```

```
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
  only when it believes the file misreads the paper.
[... 154 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 330,819p docs/protocol.md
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
[... 470 more lines not kept]
```

**Agent calls Bash**

```bash
ls attempts | grep jager; ls executed/jager-2018 2>/dev/null; cat entries/jager-2018/entry.yaml; wc -l attempts/jager-2018-01.yaml entries/jager-2018/tpehgt.py; ls questions/jager-2018.yaml claims/ 2>/dev/null | head; ls paper
```

```
jager-2018-01.yaml
reproduce_jager_2018.ipynb
reproduce_jager_2018_tpehgdb.ipynb
result.json
schema_version: 1
name: jager-2018
type: reproduction
title: Preterm and term uterine records (Jager et al. 2018)
description: Tests the findings of Jager, Libensek and Gersak (2018) on PhysioNet tpehgt, the
  Term-Preterm EHG DataSet with Tocogram, which holds 26 uterine records of pregnant women and 5 of
  non-pregnant women with annotated contraction and dummy intervals. It recomputes the sample
  entropy, median frequency and peak amplitude features in four frequency bands, the group
  medians, rankings, feature selection and QDA classification of the paper, and tests the
  paper's four findings on the Term-Preterm EHG Database (PhysioNet tpehgdb) in a second notebook.
license: Apache-2.0
python: "3.13"
notebooks:
- path: reproduce_jager_2018.ipynb
  title: Reproducing Jager et al. (2018) on PhysioNet tpehgt
  runtime_minutes: 17
[... 26 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/jager-2018-01.yaml
```

```
schema_version: 3
id: jager-2018-01
datasets:
- archive: physionet
  id: tpehgt
  version: 1.0.0
  doi: 10.13026/c2166r
  relation: primary
paper: doi:10.1371/journal.pone.0202125
date: '2026-12-03'
entry: jager-2018
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-5
    protocol: pilot-20
  runner:
[... 509 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/jager-2018; python - <<'E'
import json
for f in ["reproduce_jager_2018.ipynb","reproduce_jager_2018_tpehgdb.ipynb"]:
    nb=json.load(open(f))
    print("=====",f,len(nb['cells']))
    for i,c in enumerate(nb['cells']):
        s=''.join(c['source'])
        print(f"--- [{i}] {c['cell_type']} tags={c.get('metadata',{}).get('tags')} len={len(s)}")
        print(s[:300])
E
```

```
<persisted-output>
Output too large (34.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/de5d7d31-1e18-4b4e-96a3-4e14f67b2829/tool-results/bt09vuw5u.txt

Preview (first 2KB):
===== reproduce_jager_2018.ipynb 93
--- [0] markdown tags=None len=11457
# Reproducing Jager et al. (2018) on PhysioNet tpehgt

Paper. Jager F, Libenšek S, Geršak K (2018). Characterization and automatic classification of
preterm and term uterine records. PLoS ONE 13(8): e0202125.
[doi:10.1371/journal.pone.0202125](https://doi.org/10.1371/journal.pone.0202125). The claim
--- [1] code tags=None len=798
import time
import warnings
import zlib

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import scipy.signal as ss
[... 33 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/de5d7d31-1e18-4b4e-96a3-4e14f67b2829/tool-results/bt09vuw5u.txt"
}
```

```
1	===== reproduce_jager_2018.ipynb 93
2	--- [0] markdown tags=None len=11457
3	# Reproducing Jager et al. (2018) on PhysioNet tpehgt
4	
5	Paper. Jager F, Libenšek S, Geršak K (2018). Characterization and automatic classification of
6	preterm and term uterine records. PLoS ONE 13(8): e0202125.
7	[doi:10.1371/journal.pone.0202125](https://doi.org/10.1371/journal.pone.0202125). The claim
8	--- [1] code tags=None len=798
9	import time
10	import warnings
11	import zlib
12	
13	import matplotlib.pyplot as plt
14	import numpy as np
15	import pandas as pd
16	import scipy.signal as ss
17	from scipy import stats
18	
19	import tpehgt as T
20	
[... 558 more lines not kept]
```

**Agent calls Bash**

```bash
cat tpehgt.py
```

```
"""Loading and measures for the Term-Preterm EHG DataSet with Tocogram (PhysioNet tpehgt 1.0.0).

Jager, Libensek, Gersak (2018), "Characterization and automatic classification of preterm and
term uterine records", PLoS ONE, doi:10.1371/journal.pone.0202125.

Each of the 31 records holds eight channels at 20 Hz in mV: the raw signals EHG1, EHG2, EHG3
and TOCO (the paper's S1, S2, S3 and TOCO), and each of them filtered by the depositors
("<name>_Butter-4-bi-0.08-5"). The annotation file `atr` marks contraction intervals (BC to EC)
and dummy intervals (BD to ED); the header comments give the record type, the week of delivery
(`Gestation`) and the week of recording (`Rectime`). Files are streamed from PhysioNet at the
pinned version and checked against SHA256SUMS.txt; nothing is written to disk.

Where the parameters come from. The labels M1 to M9 and O1 to O9 are those of the claims file,
claims/jager-2018.yaml, which cites the paper for each.

- Bands B0 to B3 (M1): Methods, "Feature extraction technique and features".
- Filters (M2, O2): Methods, "Proposed method for predicting preterm birth": "fourth-order
  band-pass digital Butterworth filters ... applied bi-directionally", one for 0.08 to 5.0 Hz
  (R0-3) and one per band (R0 to R3), applied to the whole record before the intervals are cut.
  `FILTER_ORDER` 4 is scipy's order of the band-pass design (four poles per band edge), reading
[... 495 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/cell.py <<'E'
import json,sys
nb=json.load(open(sys.argv[1]))
for i in map(int,sys.argv[2:]):
    c=nb['cells'][i]
    print(f"=== [{i}] {c['cell_type']} {c.get('metadata',{}).get('tags')}")
    print(''.join(c['source']))
    for o in c.get('outputs',[]):
        if 'text' in o: print('>>>',''.join(o['text'])[:6000])
        elif 'data' in o and 'text/plain' in o['data']: print('>>>',''.join(o['data']['text/plain'])[:3000])
E
python $TMPDIR/cell.py executed/jager-2018/reproduce_jager_2018.ipynb 0 1 16 17
```

```
=== [0] markdown None
# Reproducing Jager et al. (2018) on PhysioNet tpehgt

Paper. Jager F, Libenšek S, Geršak K (2018). Characterization and automatic classification of
preterm and term uterine records. PLoS ONE 13(8): e0202125.
[doi:10.1371/journal.pone.0202125](https://doi.org/10.1371/journal.pone.0202125). The claims file
(`claims/jager-2018.yaml`) was written from the version of record (Europe PMC, PMC6112643): main
text, Methods, legends and Tables 1 to 11. The paper links no code.

Dataset. PhysioNet [tpehgt](https://physionet.org/content/tpehgt/1.0.0/), the Term-Preterm EHG
DataSet with Tocogram, version 1.0.0 (doi:10.13026/c2166r). The claims file names this DOI, and
1.0.0 is the only published version, so it is pinned. Files are streamed from
`https://physionet.org/files/tpehgt/1.0.0/` and checked against that version's SHA256SUMS.txt
(sha256 d5af6dcab7758b1d053c8c26770e31a704db25f54b8f9415257b756b61c57dee, as in the registry's
target list). The copy of the paper deposited with the data (`journal.pone.0202125.pdf`) is not
read.

What it holds. 31 records of 30 min at 20 Hz: 13 preterm and 13 term records of pregnant women
and 5 of non-pregnant women, each with the raw signals S1, S2, S3 and TOCO and the depositors'
0.08 to 5 Hz filtered copy of each, and manual annotations of 100 contraction and 153 dummy
[... 261 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n -i "entropy\|r = 0.15\|undefined\|infinit" paper/*.txt | head -60
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  grep -n "^- id:\|^  - id:\|^  id:" claims/jager-2018.yaml | head -50; wc -l claims/jager-2018.yaml
```

```
91:- id: tpehgt-composition
165:- id: labor-split-counts
190:- id: fig5-6-example-spectrograms
208:- id: fig7-b1-peak-frequency
231:- id: harmonics-b2-b3
247:- id: table1-contraction-pa-b1
309:- id: table1-dummy-pa-b1
367:- id: table1-ratio-toco-s2
411:- id: fig13-dummy-above-contraction
428:- id: fig13-s1-strongest-dummy
439:- id: term-above-preterm-pa-b1
480:- id: fig13-term-labor-drop
497:- id: fig15-nonpregnant-like-preterm
512:- id: fig15-dummy-more-separable
546:- id: fig16-se-b1-toco
563:- id: table2-pa-top-ranked
579:- id: table3-pa-b1-classification
666:- id: table4-s2-se-b2-most-selected
684:- id: table5ab-preterm-term-classification
737:- id: table5cd-labor-nonlabor-classification
[... 7 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 1,90p claims/jager-2018.yaml; sed -n 208,231p claims/jager-2018.yaml; sed -n 546,563p claims/jager-2018.yaml; sed -n 666,900p claims/jager-2018.yaml
```

```
# Claims for Jager et al. (2018), "Characterization and automatic classification of preterm and
# term uterine records", PLoS ONE, doi:10.1371/journal.pone.0202125, tested on PhysioNet tpehgt.
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"),
# 2026-12-03, protocol pilot-20 (docs/protocol.md, Reader).
#
# Text read: the version of record, open access, as served by Europe PMC (PMC6112643, JATS
# flattened to text): main text, Methods, figure legends and Tables 1 to 11. The equations for
# sample entropy, median frequency and peak amplitude are lost in the flattened text; their
# definitions are taken from the prose around them. The supplement is six figures (S1 to S6, TIF)
# and two text files of one example interval (S1, S2 File); only their captions are in the text,
# and no claim rests on them. No PDF was available and none was needed: the tables read cleanly,
# except the second "53 non-pregnant / 53 preterm" header of Table 6, which the Results show is
# the non-pregnant against term block. The paper links no code.
#
# Data the paper used. (1) The Term-Preterm EHG DataSet with Tocogram (TPEHGT DS), deposited as
# PhysioNet tpehgt (doi:10.13026/C2166R): 26 30-min records of pregnant women (13 preterm records
# from eight pregnancies, 13 term records from ten pregnancies) and 5 30-min records of
# non-pregnant women. Each record holds three bipolar abdominal EHG signals, S1 (E2-E1, top
# electrodes), S2 (E2-E3, left electrodes) and S3 (E4-E3, lower electrodes), and an external
# tocogram (TOCO), all analog low-passed at 5 Hz and sampled at 20 Hz. Manually annotated
[... 347 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python $TMPDIR/cell.py executed/jager-2018/reproduce_jager_2018.ipynb 73 80 82 83 85 86 | cut -c1-250
```

```
=== [73] code None
def from_ranks(ranks, sigs):
    """A row of Table 4 or 6 (22 ranks, '-' for not selected) to the features in rank order."""
    names_ = [f"{s} {c}" for s in sigs for c in T.FEATURES]
    sel = [(int(r), n) for r, n in zip(ranks.split("|"), names_) if r != "-"]
    return [n for _, n in sorted(sel)]

# Rows of Table 4 (preterm/term "pt", labor/nonlabor "ln") and Table 6 (non-pregnant against preterm
# "np-p" or term "np-t"), copied from the paper; the column order is that of T.FEATURES per signal.
T4 = {
    ("pt", "contraction", "S2+S3"): "-|2|-|9|-|1|3|10|11|-|-|12|5|-|-|6|4|-|-|-|8|7",
    ("pt", "dummy", "S2+S3"): "-|9|7|4|11|1|3|-|2|-|5|-|12|6|8|10|-|-|-|-|-|-",
    ("pt", "contraction", "S2+TOCO"): "-|1|-|-|-|2|6|-|7|-|-|4|8|5|3|-|-|9|-|-|-|-",
    ("pt", "dummy", "S2+TOCO"): "-|9|5|3|-|1|6|-|7|-|4|2|8|11|-|-|-|-|10|-|-|-",
    ("ln", "contraction", "S2+S3"): "5|4|-|3|-|2|8|-|11|6|-|12|9|-|-|-|-|10|-|1|7|-",
    ("ln", "dummy", "S2+S3"): "-|-|9|7|-|11|1|-|2|4|8|-|-|3|-|-|5|-|-|6|10|-",
    ("ln", "contraction", "S2+TOCO"): "-|2|9|8|7|-|3|-|4|-|-|1|5|6|-|-|10|-|-|-|-|-",
    ("ln", "dummy", "S2+TOCO"): "-|6|-|-|-|8|1|-|3|-|-|5|7|4|-|-|2|-|-|-|-|-",
}
T6 = {
[... 229 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python $TMPDIR/cell.py executed/jager-2018/reproduce_jager_2018_tpehgdb.ipynb 0 1 3 4 5 6 9 12 15 16 19 21 22 | cut -c1-300
```

```
=== [0] markdown None
# Jager et al. (2018): the claims on the TPEHG DB

This notebook tests the four claims of the paper on the Term-Preterm EHG Database (PhysioNet
[tpehgdb](https://physionet.org/content/tpehgdb/1.0.1/), version 1.0.1, doi:10.13026/C2FW2V),
which the paper analyses as published data (`data: elsewhere` in the claims file). The paper
cites the database by its PhysioBank address without a version; 1.0.1 is the only published
version and is pinned. Each record's header and signal file are checked against the version's
SHA256SUMS.txt (its SHA-256 is printed below). The main notebook, `reproduce_jager_2018.ipynb`,
holds the claims on PhysioNet tpehgt and the reasons for each choice of method.

The features are those of the main notebook (M4, M7, M9 of the claims file), computed on the
entire signals S1, S2 and S3 of each record. The sample entropy uses r = 0.15 in the units the
values are stored in, the reading the main notebook adopts as an assumption; the other reading,
r = 0.15 times the standard deviation, would take about 5 h on these records (timed below) and is
not run.

| Claim | Tested here |
|---|---|
| tpehgdb-pa-top-ranked | yes |
[... 371 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/jager-2018; date -u; python -c "import numba" 2>&1; nproc; free -g | head -2; cat requirements.in
```

```
Thu Dec  3 05:50:39 UTC 2026
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import numba
ModuleNotFoundError: No module named 'numba'
4
               total        used        free      shared  buff/cache   available
Mem:              15           1          11           0           2          14
fsspec
aiohttp
requests
imbalanced-learn
ipykernel
matplotlib
numpy
pandas
scikit-learn
scipy
wfdb
```

**Agent calls Bash**

```bash
cd entries/jager-2018; cat > $TMPDIR/fastse.py <<'E'
import numpy as np, time, sys
sys.path.insert(0, '.')
import tpehgt as T

def sample_entropy_fast(x, m=3, r=0.15, r_mode="std", block=256):
    x = np.asarray(x, float)
    tol = r * np.std(x) if r_mode == "std" else r
    n = len(x)
    emb = np.lib.stride_tricks.sliding_window_view(x, m + 1)[: n - m]
    emb = emb[np.argsort(emb[:, 0], kind="stable")]
    x0 = emb[:, 0]
    hi = np.searchsorted(x0, x0 + tol, side="right")
    b = a = 0
    K = len(emb)
    for s in range(0, K, block):
        e = min(s + block, K)
        j1 = hi[e - 1]
        if j1 <= s + 1:
            continue
        d = np.abs(emb[s:e, None, 1:m] - emb[None, s:j1, 1:m]).max(-1)
        d0 = emb[None, s:j1, 0] - emb[s:e, None, 0]
        ok = (d <= tol) & (d0 <= tol)
        ok &= (np.arange(s, j1)[None, :] > np.arange(s, e)[:, None])
        b += int(ok.sum())
        a += int((ok & (np.abs(emb[s:e, None, m] - emb[None, s:j1, m]) <= tol)).sum())
    if a == 0 or b == 0:
        return np.nan
    return float(-np.log(a / b))
E
python - <<'E'
import sys, time, numpy as np
sys.path.insert(0,'.'); sys.path.insert(0, sys.argv[0])
exec(open(__import__('os').environ['TMPDIR']+'/fastse.py').read())
import wfdb
rec = wfdb.rdrecord("tpehg546", pn_dir="tpehgdb/1.0.1/tpehgdb")
x = rec.p_signal[:, 0]
for e in T.BANDS.values():
    y = T.bandpass(x, e)
    t=time.time(); f = sample_entropy_fast(y); tf=time.time()-t
    t=time.time(); g = sample_entropy_fast(y*rec.adc_gain[0], r_mode="abs"); tg=time.time()-t
    t=time.time(); g0 = T.sample_entropy(y*rec.adc_gain[0], r_mode="abs"); tg0=time.time()-t
    print(e, f, round(tf,2), g, g0, round(tg,2), round(tg0,2))
# exactness vs old on a short segment in std mode
rng=np.random.default_rng(0)
for _ in range(5):
    a=rng.integers(0,30000); y=T.bandpass(x,(1,2.2))[a:a+1800]
    print(sample_entropy_fast(y), T.sample_entropy(y))
E
```

```
Exit code 1
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
ModuleNotFoundError: No module named 'numpy'
```

**Agent calls Bash**

```bash
cd  ls -a; ls .venv* executed/jager-2018 2>/dev/null; grep -n "venv\|def cmd_run\|uv " tools/entry.py | head -30
```

```
.
..
.bash_profile
.bashrc
.claude
.env
.env.development
.env.development.local
.env.local
.env.production
.env.production.local
.env.test
.env.test.local
.git
.gitconfig
.github
.gitignore
.gitmodules
.idea
.mcp.json
[... 49 more lines not kept]
```

**Agent calls Bash**

```bash
cd  uv venv --quiet --python 3.13 $TMPDIR/venv && uv pip install --quiet --python $TMPDIR/venv/bin/python -r entries/jager-2018/requirements.lock.txt 2>&1 | tail -3; $TMPDIR/venv/bin/python -c "import numpy, wfdb; print(numpy.__version__)"
```

```
2.5.5
```

**Agent calls Bash**

```bash
cd entries/jager-2018; $TMPDIR/venv/bin/python - <<'E'
import sys, time, os, numpy as np
sys.path.insert(0,'.')
exec(open(os.environ['TMPDIR']+'/fastse.py').read())
import wfdb
rec = wfdb.rdrecord("tpehg546", pn_dir="tpehgdb/1.0.1/tpehgdb")
x = rec.p_signal[:, 0]
for e in T.BANDS.values():
    y = T.bandpass(x, e)
    t=time.time(); f = sample_entropy_fast(y); tf=time.time()-t
    t=time.time(); g = sample_entropy_fast(y*rec.adc_gain[0], r_mode="abs"); tg=time.time()-t
    t=time.time(); g0 = T.sample_entropy(y*rec.adc_gain[0], r_mode="abs"); tg0=time.time()-t
    print(e, f, round(tf,2), g, g0, round(tg,2), round(tg0,2))
rng=np.random.default_rng(0)
for _ in range(5):
    a=rng.integers(0,30000); y=T.bandpass(x,(1,2.2))[a:a+1800]
    print(sample_entropy_fast(y), T.sample_entropy(y))
E
```

```
<stdin>:5: FutureWarning: pn_dir is deprecated; use 'physionet://tpehgdb/1.0.1/tpehgdb/tpehg546' as the path instead
(0.08, 1.0) 0.26711627346019984 5.11 1.2288150391205217 1.2288150391205217 0.54 0.17
(1.0, 2.2) 0.16869886860468808 20.84 1.8449379990379313 1.8449379990379313 0.78 0.28
(2.2, 3.5) 0.17702753334916388 15.97 2.516725582496392 2.516725582496392 0.86 0.34
(3.5, 5.0) 0.20160562260772058 14.85 2.835639688400815 2.835639688400815 0.94 0.36
0.14801029888263065 0.14801029888263065
0.7140446913408702 0.7140446913408702
0.7036364866033596 0.7036364866033596
0.7023498289836821 0.7023498289836821
0.08960118601898028 0.08960118601898028
```

**Agent calls Bash**

```bash
cd entries/jager-2018; uv pip install --quiet --python $TMPDIR/venv/bin/python numba 2>&1 | tail -2; $TMPDIR/venv/bin/python -c "import numba, numpy; print(numba.__version__, numpy.__version__)"
```

```
0.68.1 2.5.5
```

**Agent calls Bash**

```bash
cd entries/jager-2018; cat > $TMPDIR/nbse.py <<'E'
import numba, numpy as np

@numba.njit(cache=False)
def _pair_counts(emb, tol):
    # emb sorted by its first column; counts pairs i < j matching in the first m and all m + 1 columns
    K, m1 = emb.shape
    b = 0
    a = 0
    for i in range(K):
        for j in range(i + 1, K):
            if emb[j, 0] - emb[i, 0] > tol:
                break
            ok = True
            for c in range(1, m1 - 1):
                if abs(emb[i, c] - emb[j, c]) > tol:
                    ok = False
                    break
            if ok:
                b += 1
                if abs(emb[i, m1 - 1] - emb[j, m1 - 1]) <= tol:
                    a += 1
    return b, a

def se_nb(x, m=3, r=0.15, r_mode="std"):
    x = np.asarray(x, float)
    tol = r * np.std(x) if r_mode == "std" else r
    n = len(x)
    emb = np.lib.stride_tricks.sliding_window_view(x, m + 1)[: n - m]
    emb = np.ascontiguousarray(emb[np.argsort(emb[:, 0], kind="stable")])
    b, a = _pair_counts(emb, tol)
    if a == 0 or b == 0:
        return np.nan
    return float(-np.log(a / b))
E
$TMPDIR/venv/bin/python - <<'E' 2>&1 | grep -v Warn
import sys, time, os, numpy as np
sys.path.insert(0,'.')
exec(open(os.environ['TMPDIR']+'/nbse.py').read())
import tpehgt as T, wfdb
rec = wfdb.rdrecord("tpehg546", pn_dir="tpehgdb/1.0.1/tpehgdb")
x = rec.p_signal[:, 0]
se_nb(x[:100])
for e in T.BANDS.values():
    y = T.bandpass(x, e)
    t=time.time(); f = se_nb(y); tf=time.time()-t
    t=time.time(); g = se_nb(y*rec.adc_gain[0], r_mode="abs"); tg=time.time()-t
    print(e, f, round(tf,2), g, round(tg,2))
rng=np.random.default_rng(0)
for _ in range(5):
    a=rng.integers(0,30000); y=T.bandpass(x,(1,2.2))[a:a+1800]
    print(se_nb(y), T.sample_entropy(y), se_nb(y*13107,r_mode="abs"), T.sample_entropy(y*13107,r_mode="abs"))
E
```

```
(0.08, 1.0) 0.26711627346019984 0.7 1.2288150391205217 0.01
(1.0, 2.2) 0.16869886860468808 2.98 1.8449379990379313 0.01
(2.2, 3.5) 0.17702753334916388 2.74 2.516725582496392 0.02
(3.5, 5.0) 0.20160562260772058 2.43 2.835639688400815 0.02
0.14801029888263065 0.14801029888263065 1.3862943611198906 1.3862943611198906
0.7140446913408702 0.7140446913408702 2.833213344056216 2.833213344056216
0.7036364866033596 0.7036364866033596 1.2992829841302609 1.2992829841302609
0.7023498289836821 0.7023498289836821 2.8622008809294686 2.8622008809294686
0.08960118601898028 0.08960118601898028 2.639057329615259 2.639057329615259
```

**Agent calls Bash**

```bash
cd entries/jager-2018; cat > $TMPDIR/nbse2.py <<'E'
import numba, numpy as np

@numba.njit(cache=False)
def _pair_counts(emb, cell, starts, tol):
    # emb sorted by (cell of column 1, column 0); starts[c] is the first row of cell c.
    # Counts ordered pairs i != j matching in the first m and in all m + 1 columns.
    K, m1 = emb.shape
    nc = len(starts) - 1
    b = 0
    a = 0
    for i in range(K):
        ci = cell[i]
        for c in range(max(ci - 1, 0), min(ci + 2, nc)):
            lo, hi = starts[c], starts[c + 1]
            j = lo + np.searchsorted(emb[lo:hi, 0], emb[i, 0] - tol)
            while j < hi and emb[j, 0] - emb[i, 0] <= tol:
                if j != i:
                    ok = True
                    for k in range(1, m1 - 1):
                        if abs(emb[i, k] - emb[j, k]) > tol:
                            ok = False
                            break
                    if ok:
                        b += 1
                        if abs(emb[i, m1 - 1] - emb[j, m1 - 1]) <= tol:
                            a += 1
                j += 1
    return b // 2, a // 2

def se_nb(x, m=3, r=0.15, r_mode="std"):
    x = np.asarray(x, float)
    tol = r * np.std(x) if r_mode == "std" else r
    n = len(x)
    emb = np.lib.stride_tricks.sliding_window_view(x, m + 1)[: n - m]
    cell = np.floor((emb[:, 1] - emb[:, 1].min()) / tol).astype(np.int64)
    order = np.lexsort((emb[:, 0], cell))
    emb, cell = np.ascontiguousarray(emb[order]), cell[order]
    starts = np.searchsorted(cell, np.arange(cell[-1] + 2))
    b, a = _pair_counts(emb, cell, starts, tol)
    if a == 0 or b == 0:
        return np.nan
    return float(-np.log(a / b))
E
$TMPDIR/venv/bin/python - <<'E' 2>&1 | grep -v Warn
import sys, time, os, numpy as np
sys.path.insert(0,'.')
exec(open(os.environ['TMPDIR']+'/nbse2.py').read())
import tpehgt as T, wfdb
rec = wfdb.rdrecord("tpehg546", pn_dir="tpehgdb/1.0.1/tpehgdb")
x = rec.p_signal[:, 0]
se_nb(x[:100])
for e in T.BANDS.values():
    y = T.bandpass(x, e)
    t=time.time(); f = se_nb(y); tf=time.time()-t
    t=time.time(); g = se_nb(y*rec.adc_gain[0], r_mode="abs"); tg=time.time()-t
    print(e, f, round(tf,2), g, round(tg,2))
rng=np.random.default_rng(0)
for _ in range(5):
    a=rng.integers(0,30000); y=T.bandpass(x,(1,2.2))[a:a+1800]
    print(se_nb(y), T.sample_entropy(y), se_nb(y*13107,r_mode="abs"), T.sample_entropy(y*13107,r_mode="abs"))
E
```

```
(0.08, 1.0) 0.26711627346019984 1.21 1.2288150391205217 0.01
(1.0, 2.2) 0.16869886860468808 5.17 1.8449379990379313 0.02
(2.2, 3.5) 0.17702753334916388 3.22 2.516725582496392 0.01
(3.5, 5.0) 0.20160562260772058 2.5 2.835639688400815 0.02
0.14801029888263065 0.14801029888263065 1.3862943611198906 1.3862943611198906
0.7140446913408702 0.7140446913408702 2.833213344056216 2.833213344056216
0.7036364866033596 0.7036364866033596 1.2992829841302609 1.2992829841302609
0.7023498289836821 0.7023498289836821 2.8622008809294686 2.8622008809294686
0.08960118601898028 0.08960118601898028 2.639057329615259 2.639057329615259
```

**Agent calls Bash**

```bash
cd  python $TMPDIR/cell.py executed/jager-2018/reproduce_jager_2018.ipynb 30 64 65 75 76 78 79 88 89 | cut -c1-400
```

```
=== [30] code ['claim:fig7-b1-peak-frequency']
tn = feat[(feat.group == "term nonlabor") & (feat.type == "contraction") & feat.signal.isin(["S2", "S3", "TOCO"])]
pk = tn.peakf_B1
lo, hi = np.percentile(pk, [10, 90])
print(f"{len(pk)} interval-signal values ({tn.record.nunique()} records)")
print(f"(a) 10th to 90th percentile: {lo:.3f} to {hi:.3f} Hz; (b) minimum to maximum: {pk.min():.3f} to {pk.max():.3f} Hz")
print("median", round(pk.median(), 3), "Hz")
print(tn.groupby("signal").peakf_B1.describe(percentiles=[0.1, 0.5, 0.9]).round(3).to_string())
print(tn.groupby("record").peakf_B1.median().round(3).to_string())
for name, (a, b) in {"(a)": (lo, hi), "(b)": (pk.min(), pk.max())}.items():
    print(name, "within 1.08 to 1.65 Hz:", bool(a >= 1.08 and b <= 1.65),
          "| lower end within 1.2 +- 0.12:", bool(abs(a - 1.2) <= 0.12),
          "| upper end within 1.5 +- 0.15:", bool(abs(b - 1.5) <= 0.15))
print("values below 1.08 Hz:", int((pk < 1.08).sum()), "above 1.65 Hz:", int((pk > 1.65).sum()))
>>> 123 interval-signal values (10 records)
(a) 10th to 90th percentile: 1.014 to 1.439 Hz; (b) minimum to maximum: 1.000 to 1.871 Hz
median 1.302 Hz
        count   mean    std    min    10%    50%    90%    max
signal                                                        
S2       41.0  1.269  0.211  1.000  1.006  1.302  1.489  1.871
[... 288 more lines not kept]
```

**Agent calls Bash**

```bash
cd  echo numba >> entries/jager-2018/requirements.in; python tools/entry.py lock entries/jager-2018 2>&1 | tail -5; grep -i "^numba\|^llvmlite\|^numpy" entries/jager-2018/requirements.lock.txt; git diff --stat
```

```
wrote jager-2018/requirements.lock.txt (Python 3.13, with hashes)
llvmlite==0.50.0 \
numba==0.68.1 \
numpy==2.5.5 \
 entries/jager-2018/requirements.in       |  1 +
 entries/jager-2018/requirements.lock.txt | 73 ++++++++++++++++++++++++++++++++
 2 files changed, 74 insertions(+)
```

**Agent calls Bash**

```bash
cd entries/jager-2018; python - <<'E'
p='tpehgt.py'; s=open(p).read()
s=s.replace('''  values are stored in, r = 0.15 analog-to-digital units, i.e. 0.15 / gain mV, where the gain
  is 819 per mV in the records of pregnant women and 13107 per mV in those of non-pregnant women.''','''  values are stored in, r = 0.15 analog-to-digital units, i.e. 0.15 / gain mV, where the gain
  is 819 per mV in the records of pregnant women and 13107 per mV in those of non-pregnant women.
  "mv819" is a variant of it that keeps one tolerance in mV for every record, 0.15 / 819 mV (the
  digital tolerance of the pregnant records), so that the non-pregnant records are not compared
  at a tolerance 16 times smaller only because they were stored at another gain.
  `sample_entropy_sorted` counts the same pairs as `sample_entropy` (the notebooks check that
  they agree); it is faster when many templates match, as with r = 0.15 SD on whole records.
  Where no pair of templates of length m + 1 matches, the sample entropy is undefined (NaN
  here); the notebooks say how each reading treats such values (an assumption).''')
s=s.replace('''import fsspec
import numpy as np''','''import fsspec
import numba
import numpy as np''')
s=s.replace('''def spectrum(''','''@numba.njit(cache=False)
def _pair_counts(emb, tol):
    """Pairs i < j of rows of `emb` (sorted by its first column) within `tol` (Chebyshev) in the
    first m columns (b) and in all m + 1 columns (a)."""
    K, m1 = emb.shape
    b = 0
    a = 0
    for i in range(K):
        for j in range(i + 1, K):
            if emb[j, 0] - emb[i, 0] > tol:
                break
            ok = True
            for c in range(1, m1 - 1):
                if abs(emb[i, c] - emb[j, c]) > tol:
                    ok = False
                    break
            if ok:
                b += 1
                if abs(emb[i, m1 - 1] - emb[j, m1 - 1]) <= tol:
                    a += 1
    return b, a


def sample_entropy_sorted(x: np.ndarray, m: int = SE_M, r: float = SE_R, r_mode: str = "std") -> float:
    """As `sample_entropy`, counting pairs over templates sorted by their first value."""
    x = np.asarray(x, float)
    tol = r * np.std(x) if r_mode == "std" else r
    emb = np.lib.stride_tricks.sliding_window_view(x, m + 1)[: len(x) - m]
    emb = np.ascontiguousarray(emb[np.argsort(emb[:, 0], kind="stable")])
    b, a = _pair_counts(emb, tol)
    if a == 0 or b == 0:
        return np.nan
    return float(-np.log(a / b))


def spectrum(''')
s=s.replace('''SE_PREFIX = {"std": "SE", "abs": "SEabs", "digital": "SEdig"}''','''SE_PREFIX = {"std": "SE", "abs": "SEabs", "digital": "SEdig", "mv819": "SEmv"}
PREGNANT_GAIN = 819.0''')
s=s.replace('''                      r_modes=("std", "abs", "digital"), stored_r03: bool = False)''','''                      r_modes=("std", "abs", "digital", "mv819"), stored_r03: bool = False)''')
s=s.replace('''                    row[f"{SE_PREFIX[rm]}_{b}"] = (sample_entropy(seg * gain, r_mode="abs")
                                                   if rm == "digital" else sample_entropy(seg, r_mode=rm))''','''                    if rm == "digital":
                        row[f"{SE_PREFIX[rm]}_{b}"] = sample_entropy(seg * gain, r_mode="abs")
                    elif rm == "mv819":
                        row[f"{SE_PREFIX[rm]}_{b}"] = sample_entropy(seg * PREGNANT_GAIN, r_mode="abs")
                    else:
                        row[f"{SE_PREFIX[rm]}_{b}"] = sample_entropy(seg, r_mode=rm)''')
s=s.replace('''    """Read one TPEHG DB record, check its files, and compute the 11 features per signal on the
    entire signal (SE under the digital-units reading of O1, MF and PA from the spectrum)."""
    name, sums = args''','''    """Read one TPEHG DB record, check its files, and compute the 11 features per signal on the
    entire signal (MF and PA from the spectrum; SE under the digital-units reading of O1, or with
    `r_mode` "std" under O1 a, r = 0.15 SD). `args` is (name, sums) or (name, sums, r_mode)."""
    name, sums = args[:2]
    r_mode = args[2] if len(args) > 2 else "digital"''')
s=s.replace('''            row[f"{s} SE_{b}"] = sample_entropy(bandpass(x, edges) * gain, r_mode="abs")''','''            y = bandpass(x, edges)
            row[f"{s} SE_{b}"] = (sample_entropy(y * gain, r_mode="abs") if r_mode == "digital"
                                  else sample_entropy_sorted(y, r_mode="std"))''')
open(p,'w').write(s)
E
grep -n "mv819\|sample_entropy_sorted\|r_mode = args" tpehgt.py
```

```
30:  "mv819" is a variant of it that keeps one tolerance in mV for every record, 0.15 / 819 mV (the
33:  `sample_entropy_sorted` counts the same pairs as `sample_entropy` (the notebooks check that
211:def sample_entropy_sorted(x: np.ndarray, m: int = SE_M, r: float = SE_R, r_mode: str = "std") -> float:
258:SE_PREFIX = {"std": "SE", "abs": "SEabs", "digital": "SEdig", "mv819": "SEmv"}
263:                      r_modes=("std", "abs", "digital", "mv819"), stored_r03: bool = False) -> pd.DataFrame:
284:                    elif rm == "mv819":
517:    r_mode = args[2] if len(args) > 2 else "digital"
538:                                  else sample_entropy_sorted(y, r_mode="std"))
```

**Agent calls Bash**

```bash
cd entries/jager-2018; $TMPDIR/venv/bin/python - <<'E' 2>&1 | grep -v Warn
import time, resource
from concurrent.futures import ProcessPoolExecutor
import tpehgt as T
sha, sums = T.db_checksums()
names = T.db_record_names()
sub = names[::75][:4] + names[1::75][:4]
t = time.time()
with ProcessPoolExecutor(max_workers=4) as pool:
    rows = list(pool.map(T.db_record_features, [(n, sums, "std") for n in sub]))
dt = time.time() - t
print(len(sub), "records in", round(dt), "s; estimate for 300:", round(dt / len(sub) * 300 / 60), "min")
print({k: round(v, 3) for k, v in rows[0].items() if "SE" in k})
print("maxrss MB", resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024)
E
```

```
rec = wfdb.rdrecord(name, pn_dir=DB_PN_DIR)
  rec = wfdb.rdrecord(name, pn_dir=DB_PN_DIR)
  rec = wfdb.rdrecord(name, pn_dir=DB_PN_DIR)
  rec = wfdb.rdrecord(name, pn_dir=DB_PN_DIR)
  rec = wfdb.rdrecord(name, pn_dir=DB_PN_DIR)
  rec = wfdb.rdrecord(name, pn_dir=DB_PN_DIR)
  rec = wfdb.rdrecord(name, pn_dir=DB_PN_DIR)
  rec = wfdb.rdrecord(name, pn_dir=DB_PN_DIR)
8 records in 21 s; estimate for 300: 13 min
{'S1 SE_B0': 0.294, 'S1 SE_B1': 0.469, 'S1 SE_B2': 0.518, 'S1 SE_B3': 0.6, 'S2 SE_B0': 0.286, 'S2 SE_B1': 0.461, 'S2 SE_B2': 0.66, 'S2 SE_B3': 0.87, 'S3 SE_B0': 0.25, 'S3 SE_B1': 0.496, 'S3 SE_B2': 0.588, 'S3 SE_B3': 0.621}
maxrss MB 214.94140625
```

**Agent calls Bash**

```bash
cd entries/jager-2018; python - <<'E'
p='tpehgt.py'; s=open(p).read()
s=s.replace('''    entire signal (MF and PA from the spectrum; SE under the digital-units reading of O1, or with
    `r_mode` "std" under O1 a, r = 0.15 SD). `args` is (name, sums) or (name, sums, r_mode)."""
    name, sums = args[:2]
    r_mode = args[2] if len(args) > 2 else "digital"''','''    entire signal: MF and PA from the spectrum, and SE under the digital-units reading of O1
    ("<signal> SE_<band>") and under O1 a, r = 0.15 SD ("<signal> SEsd_<band>")."""
    name, sums = args''')
s=s.replace('''            y = bandpass(x, edges)
            row[f"{s} SE_{b}"] = (sample_entropy(y * gain, r_mode="abs") if r_mode == "digital"
                                  else sample_entropy_sorted(y, r_mode="std"))''','''            y = bandpass(x, edges)
            row[f"{s} SE_{b}"] = sample_entropy(y * gain, r_mode="abs")
            row[f"{s} SEsd_{b}"] = sample_entropy_sorted(y, r_mode="std")''')
open(p,'w').write(s)
E
sed -n 505,545p tpehgt.py
```

```
def db_record_names() -> list[str]:
    with fsspec.open(DB_URL + "RECORDS", "rb") as f:
        return [p.split("/")[-1] for p in f.read().decode().split()]


def db_record_features(args) -> dict:
    """Read one TPEHG DB record, check its files, and compute the 11 features per signal on the
    entire signal: MF and PA from the spectrum, and SE under the digital-units reading of O1
    ("<signal> SE_<band>") and under O1 a, r = 0.15 SD ("<signal> SEsd_<band>")."""
    name, sums = args
    ok = True
    for ext in ("hea", "dat"):
        with fsspec.open(DB_URL + f"tpehgdb/{name}.{ext}", "rb", block_size=2**20) as f:
            ok &= hashlib.sha256(f.read()).hexdigest() == sums[f"tpehgdb/{name}.{ext}"]
    rec = wfdb.rdrecord(name, pn_dir=DB_PN_DIR)
    info = _comments(rec)
    sig = pd.DataFrame(rec.p_signal, columns=rec.sig_name)
    row = {"record": name, "sha256_ok": bool(ok), "samples": rec.sig_len, "fs": rec.fs,
           "gestation": pd.to_numeric(info.get("Gestation"), errors="coerce"),
           "rectime": pd.to_numeric(info.get("Rectime"), errors="coerce")}
[... 17 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python $TMPDIR/cell.py entries/jager-2018/reproduce_jager_2018_tpehgdb.ipynb 10 13 17 20
```

```
=== [10] markdown None
**Result: not reproduced, under the digital-units reading of the sample entropy (an assumption).** Ranked by the Bhattacharyya criterion on the ADASYN-balanced sets, the top-ranked feature is a sample entropy in both tasks and under all five seeds (S3 SE in B3, 0.579, for early records; S1 SE in B3, 0.781, for all records). The first PA feature ranks 3rd to 5th, and the top six for all records hold one PA feature (S1 PA in B2, 0.530 against the printed 0.222). S3 PA in B2 for early records is 0.170 against 0.083. The reading r = 0.15 SD was not run on these records (estimated 5.3 h).
=== [13] markdown None
**Result: not reproduced, under the digital-units reading (an assumption); seed sensitive.** Under the claim's seed the first selected feature is a sample entropy in both tasks (S3 SE in B3), but the eight top-ranked features hold 2 sample entropies for early records and 4 for all records, and the criterion needs at least 4 in both. Both tasks hold only under the seed plus 3000. The selection keeps 22 features for early and 33 (32 under one seed) for all records, against the printed 22 and 32, within tolerance; sample entropies and median frequencies are selected equally often (8 and 8 of 22, 12 and 12 of 33).
=== [17] markdown None
**Result: reproduced, under the digital-units reading (an assumption).** With ADASYN applied before cross-validation, as the paper reports, the early records give CA 99.96% and 100.00% (5- and 10-fold) and AUC 100%, and all records CA 94.42% and 94.60% and AUC 98.85% and 98.98% with the paper's 32 features; all eight values are within tolerance under both feature readings and all five seeds (CA for all records 94.42% to 95.67%). With ADASYN on the training folds only, QDA assigns every preterm record to term (Se 0%, AUC 48.6% to 50.0%): the early preterm class, 19 real records and their interpolations, has a covariance of rank 18 in 22 features, so the perfect result before cross-validation depends on synthetic r
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python $TMPDIR/cell.py entries/jager-2018/reproduce_jager_2018_tpehgdb.ipynb 7 14 18 | head -40; date -u
```

```
=== [7] code None
def task(name):
    sub, sigs = (db[db.early], ["S2", "S3"]) if name == "early" else (db, ["S1", "S2", "S3"])
    cols = [f"{s} {f}" for s in sigs for f in T.FEATURES]
    return sub[cols].to_numpy(), sub.preterm.to_numpy(), cols
=== [14] markdown None
## tpehgdb-table10-classification

> On the TPEHG DB the method classifies preterm and term early records with CA and AUC of 100%
> (5- and 10-fold), and all records with CA 95.75% and AUC 99.17% (5-fold) and CA 96.33% and AUC
> 99.44% (10-fold).
=== [18] markdown None
## tpehgdb-outperforms

> On all TPEHG DB records the proposed method gives a classification performance comparable to
> and slightly higher than other published methods, and 100% accuracy on early records.
Thu Dec  3 05:55:12 UTC 2026
```

**Agent calls Bash**

```bash
cd entries/jager-2018; cat > $TMPDIR/edit_db.py <<'PYEOF'
import json
p = "reproduce_jager_2018_tpehgdb.ipynb"
nb = json.load(open(p))
C = nb["cells"]

def setsrc(i, s):
    C[i]["source"] = s.strip("\n").splitlines(keepends=True)

setsrc(0, '''
# Jager et al. (2018): the claims on the TPEHG DB

This notebook tests the four claims of the paper on the Term-Preterm EHG Database (PhysioNet
[tpehgdb](https://physionet.org/content/tpehgdb/1.0.1/), version 1.0.1, doi:10.13026/C2FW2V),
which the paper analyses as published data (`data: elsewhere` in the claims file). The paper
cites the database by its PhysioBank address without a version; 1.0.1 is the only published
version and is pinned. Each record's header and signal file are checked against the version's
SHA256SUMS.txt (its SHA-256 is printed below). The main notebook, `reproduce_jager_2018.ipynb`,
holds the claims on PhysioNet tpehgt and the reasons for each choice of method.

The features are those of the main notebook (M4, M7, M9 of the claims file), computed on the
entire signals S1, S2 and S3 of each record. The sample entropy is computed under both readings
of the tolerance (O1): r = 0.15 in the units the values are stored in (0.15/13107 mV here, the
same for every record), the reading the outcomes rest on as an assumption, as in the main
notebook; and r = 0.15 times the standard deviation of the signal (O1 a). Under the first
reading the sample entropy is undefined for some records; how those values are treated is a
second assumption, and the rankings are shown under three treatments.

| Claim | Tested here |
|---|---|
| tpehgdb-pa-top-ranked | yes |
| tpehgdb-se-most-selected | yes |
| tpehgdb-table10-classification | yes |
| tpehgdb-outperforms | yes |
''')

setsrc(1, '''
import time
import warnings
import zlib
from concurrent.futures import ProcessPoolExecutor

import numpy as np
import pandas as pd

import tpehgt as T

warnings.filterwarnings("ignore")
pd.set_option("display.width", 200)
pd.set_option("display.max_columns", 40)

PAPER = "jager-2018"
OFFSETS = [0, 1000, 2000, 3000, 4000]


def seed_of(claim, offset=0):
    """The claim's seed (docs/protocol.md, Write the entry); offsets 1000 to 4000 for the spread."""
    return zlib.crc32(f"{PAPER}/{claim}".encode()) + offset


started = time.time()
sums_sha, sums = T.db_checksums()
names = T.db_record_names()
with ProcessPoolExecutor(max_workers=4) as pool:
    db = pd.DataFrame(list(pool.map(T.db_record_features, [(n, sums) for n in names])))
print(f"{len(db)} records of PhysioNet {T.DB_SLUG} {T.DB_VERSION} read and reduced to features in "
      f"{time.time() - started:.0f} s; SHA256SUMS.txt sha256 {sums_sha}")
''')

setsrc(3, '''
print("records whose .hea and .dat match SHA256SUMS.txt:", int(db.sha256_ok.sum()), "of", len(db))
print("sampling rates:", db.fs.unique().tolist(), "Hz; gains:", sorted(set(db[["S1 gain", "S2 gain", "S3 gain"]].values.ravel())))
print("record length (min):", (db.samples / 20 / 60).describe().round(2).to_dict())
db["preterm"] = (db.gestation < 37).astype(int)
db["early"] = db.rectime < 26
print("\\nrecords by recording time and outcome (preterm: delivery before the 37th week; early: recorded before the 26th week):")
print(pd.crosstab(db.early.map({True: "early", False: "later"}), db.preterm.map({1: "preterm", 0: "term"})).to_string())
print("\\nweek of recording, early and later:", db.groupby("early").rectime.agg(["min", "max", "mean"]).round(1).to_dict("index"))
se_cols = [c for c in db.columns if " SE_" in c]
sd_cols = [c for c in db.columns if " SEsd_" in c]
db_raw = db.copy()
und = db[se_cols].isna()
print("\\nundefined sample entropies, digital-units reading (no match of length m + 1), records per feature:")
print(und.groupby([db.early.map({True: "early", False: "later"}), db.preterm.map({1: "preterm", 0: "term"})])
      .sum().T.loc[lambda d: d.sum(axis=1) > 0].to_string())
print("records with any undefined value:", int(und.any(axis=1).sum()),
      "; early records (S2 and S3 only):", int(und[[c for c in se_cols if c[:2] in ("S2", "S3")]].any(axis=1)[db.early].sum()))
print("undefined sample entropies with r = 0.15 SD:", int(db[sd_cols].isna().sum().sum()))
K = db.samples - T.SE_M
for c in se_cols:
    db[c] = db[c].fillna(np.log(K * (K - 1) / 2))
print("\\nfeature ranges:")
print(db[[c for c in db.columns if c[:2] in ("S1", "S2", "S3") and "gain" not in c]].describe().T[["min", "50%", "max"]].round(4).to_string())
''')

setsrc(4, '''
The paper gives 162 early records (19 preterm, 143 term) and 138 later records (19 preterm, 119
term). The recording week splits the records at the 26th week into groups of those sizes, with
early records recorded from week 21.6 to 25.4 and later ones from week 27 to 35.6, which is
consistent with "around the 23rd week" and "around the 31st week". All records are stored with
one gain (13107 per mV), so the digital-units reading of the sample entropy tolerance is the same
tolerance in mV for every record here.

Under the digital-units reading the sample entropy is undefined where no pair of templates of
length m + 1 matches; the counts are printed above, all in term records. The paper does not say
how such values were treated, and it keeps all 300 records (its ADASYN counts imply all 143 early
term records). The main treatment sets them to ln(K (K - 1) / 2), the value the sample entropy
would take with one matching pair, an assumption: it keeps every record and gives an undefined
value the largest finite value the measure can reach. Two other treatments are shown beside it
for the rankings: the records with an undefined value left out, and each undefined value set to
the largest finite value of its feature over the other records. Under r = 0.15 SD no value is
undefined.
''')

setsrc(5, '''
The sample entropy under r = 0.15 SD is computed with `T.sample_entropy_sorted`, which counts the
same template pairs as `T.sample_entropy` faster when many templates match. The cell below
checks that the two agree on segments of one record, under both readings.
''')

setsrc(6, '''
import wfdb

rec = wfdb.rdrecord("tpehg546", pn_dir=T.DB_PN_DIR)
x = rec.p_signal[:, 0]
diffs = []
for edges in T.BANDS.values():
    y = T.bandpass(x, edges)
    for a in (2000, 12000, 22000):
        seg = y[a:a + 3000]
        diffs.append(abs(T.sample_entropy(seg) - T.sample_entropy_sorted(seg)))
        diffs.append(abs(T.sample_entropy(seg * rec.adc_gain[0], r_mode="abs")
                         - T.sample_entropy_sorted(seg * rec.adc_gain[0], r_mode="abs")))
print(f"{len(diffs)} comparisons (4 bands x 3 segments x 2 readings), largest absolute difference {max(diffs):.2e}")
''')

setsrc(7, '''
READ = {"digital units": "SE_", "O1 a, r = 0.15 SD": "SEsd_"}


def task(name, reading="digital units", frame=None):
    """Feature matrix of a task; the SE columns of the reading are named '<signal> SE_<band>'."""
    d = db if frame is None else frame
    sub, sigs = (d[d.early], ["S2", "S3"]) if name == "early" else (d, ["S1", "S2", "S3"])
    cols = [f"{s} {f}" for s in sigs for f in T.FEATURES]
    src = [c.replace("SE_", READ[reading]) for c in cols]
    return sub[src].to_numpy(), sub.preterm.to_numpy(), cols
''')

setsrc(9, '''
# The digital-units reading under three treatments of undefined values, and r = 0.15 SD.
capped = db_raw.copy()
for c in se_cols:
    capped[c] = capped[c].fillna(capped[c].max())
treatments = {
    "digital units, undefined set to ln(K(K-1)/2)": ("digital units", db),
    "digital units, records with undefined values left out": ("digital units", db[~und.any(axis=1)]),
    "digital units, undefined set to the feature's largest finite value": ("digital units", capped),
    "O1 a, r = 0.15 SD": ("O1 a, r = 0.15 SD", db),
}
rows = []
for label, (reading, frame) in treatments.items():
    for off in OFFSETS:
        for name in ("early", "all"):
            X, y, cols = task(name, reading, frame)
            Xb, yb = T.adasyn(X, y, seed_of("tpehgdb-pa-top-ranked", off))
            cb = pd.Series([T.bhattacharyya(Xb[yb == 0, j], Xb[yb == 1, j]) for j in range(X.shape[1])],
                           index=cols).sort_values(ascending=False)
            top6 = list(cb.index[:6])
            rows.append({"reading": label, "offset": off, "records": name,
                         "n preterm/term": f"{(yb == 1).sum()}/{(yb == 0).sum()}",
                         "top 6": top6, "first is PA": "PA" in top6[0], "PA in top 6": sum("PA" in t for t in top6),
                         "S1 PA_B2 (exp 0.222, all)": cb.get("S1 PA_B2", np.nan), "S3 PA_B2 (exp 0.083, early)": cb["S3 PA_B2"],
                         "rank of first PA": int(np.flatnonzero(["PA" in c for c in cb.index])[0]) + 1})
            if off == 0:
                print(label, "|", name, "|", ", ".join(f"{k} {v:.3f}" for k, v in cb.head(8).items()))
rk = pd.DataFrame(rows)
rk["holds"] = rk.groupby(["reading", "offset"])["first is PA"].transform("all")
rk.loc[rk.records == "all", "holds"] &= rk.loc[rk.records == "all", "PA in top 6"] >= 4
rk["holds"] = rk.groupby(["reading", "offset"])["holds"].transform("min")
print()
print(rk.drop(columns="top 6").round(3).to_string(index=False))
''')

setsrc(12, '''
t0 = time.time()
jobs, meta = [], []
for reading in READ:
    for off in OFFSETS:
        for name in ("early", "all"):
            X, y, cols = task(name, reading)
            Xb, yb = T.adasyn(X, y, seed_of("tpehgdb-se-most-selected", off))
            jobs.append((Xb, yb, cols, seed_of("tpehgdb-se-most-selected", off) + 1))
            meta.append((reading, off, name))
with ProcessPoolExecutor(max_workers=4) as pool:
    SEL = dict(zip(meta, pool.map(T.selection_job, jobs)))
print(f"selection: {len(SEL)} tasks of 200 SFS runs in {time.time() - t0:.0f} s")
rows = []
for (reading, off, name), r in SEL.items():
    top8 = r["selected"][:8]
    kinds = pd.Series([f.split()[1][:2] for f in r["selected"]]).value_counts().to_dict()
    rows.append({"reading": reading, "offset": off, "records": name, "selected": r["n"], "first": top8[0],
                 "SE in top 8": sum("SE" in f for f in top8), "kinds selected": kinds,
                 "min mean CV MCE": round(float(r["mean_curve"].min()), 4)})
    if off == 0:
        print(reading, "|", name, r["n"], r["selected"])
sel = pd.DataFrame(rows)
sel["holds"] = sel["first"].str.contains("SE") & (sel["SE in top 8"] >= 4)
print()
print(sel.to_string(index=False))
print("\\nboth tasks hold, per reading and seed offset:")
print(sel.groupby(["reading", "offset"]).holds.all().unstack().to_string())
''')

setsrc(15, '''
PAPER_SUBSET = {"early": None, "all": [c for c in task("all")[2] if c != "S3 PA_B2"]}
exp10 = {("early", 5): (100, 100), ("early", 10): (100, 100), ("all", 5): (95.75, 99.17), ("all", 10): (96.33, 99.44)}
rows = []
for se_reading in READ:
    for off in OFFSETS:
        rng = np.random.default_rng(seed_of("tpehgdb-table10-classification", off))
        for name in ("early", "all"):
            X, y, cols = task(name, se_reading)
            Xb, yb = T.adasyn(X, y, seed_of("tpehgdb-se-most-selected", off))
            for reading, subset in [("(a) paper's features", PAPER_SUBSET[name] or cols),
                                    ("(b) selection rerun", SEL[(se_reading, off, name)]["selected"])]:
                idx = [cols.index(c) for c in subset]
                for k in (5, 10):
                    r = T.cv_qda(Xb[:, idx], yb, rng, k=k)
                    ca, auc = exp10[(name, k)]
                    tca = 1 if name == "early" else 0.1 * ca
                    tauc = 1 if name == "early" else 0.1 * auc
                    rows.append({"SE reading": se_reading, "offset": off, "records": name, "features": reading,
                                 "n": len(idx), "folds": k, "Se": r["Se"], "Sp": r["Sp"], "CA": r["CA"],
                                 "AUC": r["AUC_pooled"], "AUC per fold": r["AUC_fold"], "exp CA": ca, "exp AUC": auc,
                                 "CA within": abs(r["CA"] - ca) <= tca, "AUC within": abs(r["AUC_pooled"] - auc) <= tauc})
t10 = pd.DataFrame(rows)
print(t10[t10.offset == 0].drop(columns="offset").round(2).to_string(index=False))
t10["values within"] = t10["CA within"].astype(int) + t10["AUC within"].astype(int)
print("\\nvalues within tolerance (of 4 settings x 2 values), per reading and seed offset:")
print(t10.groupby(["SE reading", "features", "offset"])["values within"].sum().unstack().to_string())
print("\\nrange over the five seeds:")
print(t10.groupby(["SE reading", "records", "features", "folds"])[["CA", "AUC"]].agg(["min", "max"]).round(2).to_string())
''')

setsrc(16, '''
# Variant: ADASYN on the training folds only, so that no synthetic record is tested and no
# synthetic record built from a test record is trained on (digital-units reading).
rows = []
rng = np.random.default_rng(seed_of("tpehgdb-table10-classification", 1))
for name in ("early", "all"):
    X, y, cols = task(name)
    idx = [cols.index(c) for c in (PAPER_SUBSET[name] or cols)]
    for k in (5, 10):
        r = T.cv_qda_inner(X[:, idx], y, rng, T.adasyn, k=k)
        rows.append({"records": name, "folds": k, "n preterm/term": f"{y.sum()}/{(y == 0).sum()}", **r})
print("ADASYN inside the training folds, paper's features, claim seed + 1:")
print(pd.DataFrame(rows).round(2).to_string(index=False))

# Why it fails: one 10-fold split. ADASYN places synthetic preterm records on segments between real
# preterm records, so the training preterm class lies in the affine span of its real records; a
# held-out preterm record off that span gets a vanishing preterm density under QDA.
rng = np.random.default_rng(seed_of("tpehgdb-table10-classification", 2))
for name in ("early", "all"):
    X, y, cols = task(name)
    X = X[:, [cols.index(c) for c in (PAPER_SUBSET[name] or cols)]]
    fold = T.stratified_folds(y, 10, rng)
    d = []
    for f in range(10):
        te = fold == f
        Xb, yb = T.adasyn(X[~te], y[~te], int(rng.integers(2**31)))
        P = Xb[yb == 1]
        ev = np.linalg.eigvalsh(np.cov(P, rowvar=False))
        R = X[~te & (y == 1)]
        basis = np.linalg.svd((R - R.mean(0)).T, full_matrices=False)[0][:, :len(R) - 1]
        res = X[te & (y == 1)] - R.mean(0)
        off_span = np.linalg.norm(res - basis @ (basis.T @ res.T)).item() / np.linalg.norm(res)
        q = T.QDA().fit(Xb, yb)
        post = q.log_posterior(X[te])[:, 1]
        d.append({"fold": f, "real preterm in training": len(R), "features": X.shape[1],
                  "preterm cov. eigenvalue ratio min/max": ev.min() / ev.max(),
                  "test preterm residual off the span (fraction)": off_span,
                  "test preterm posterior, median": np.median(post[y[te] == 1]),
                  "test term posterior, median": np.median(post[y[te] == 0])})
    print(f"\\n{name} records:")
    print(pd.DataFrame(d).to_string(index=False, float_format=lambda v: f"{v:.3g}"))
''')
json.dump(nb, open(p, "w"), indent=1, ensure_ascii=False)
open(p, "a").write("\n")
PYEOF
python $TMPDIR/edit_db.py && git diff --stat
```

```
.../jager-2018/reproduce_jager_2018_tpehgdb.ipynb  | 230 ++++++++++++---------
 entries/jager-2018/requirements.in                 |   1 +
 entries/jager-2018/requirements.lock.txt           |  73 +++++++
 entries/jager-2018/tpehgt.py                       |  63 +++++-
 4 files changed, 269 insertions(+), 98 deletions(-)
```

**Agent calls Bash**

```bash
cd entries/jager-2018; python - <<'PYEOF'
import json
p = "reproduce_jager_2018_tpehgdb.ipynb"
nb = json.load(open(p)); C = nb["cells"]
s = ''.join(C[9]["source"])
s = s.replace('''rk = pd.DataFrame(rows)
rk["holds"] = rk.groupby(["reading", "offset"])["first is PA"].transform("all")
rk.loc[rk.records == "all", "holds"] &= rk.loc[rk.records == "all", "PA in top 6"] >= 4
rk["holds"] = rk.groupby(["reading", "offset"])["holds"].transform("min")
print()
print(rk.drop(columns="top 6").round(3).to_string(index=False))''', '''rk = pd.DataFrame(rows)
print()
print(rk.drop(columns="top 6").round(3).to_string(index=False))
holds = rk.groupby(["reading", "offset"]).apply(
    lambda g: bool(g["first is PA"].all() and (g.loc[g.records == "all", "PA in top 6"] >= 4).all()))
print("\\ncriterion holds (first feature PA in both, at least 4 PA in the top 6 for all records):")
print(holds.unstack().to_string())''')
C[9]["source"] = s.splitlines(keepends=True)
s = ''.join(C[19]["source"])
print(s)
PYEOF
```

```
z = t10[(t10.offset == 0) & (t10.features == "(a) paper's features")].set_index(["records", "folds"])
print(f"all records, 10-fold: CA {z.loc[('all', 10), 'CA']:.2f} (> 96.25?), AUC {z.loc[('all', 10), 'AUC']:.2f} (> 99?)")
print(f"early records: CA {z.loc[('early', 10), 'CA']:.2f} (10-fold), {z.loc[('early', 5), 'CA']:.2f} (5-fold) (> 97?)")
out = []
for (off, reading), g in t10.groupby(["offset", "features"]):
    z = g.set_index(["records", "folds"])
    out.append({"offset": off, "features": reading,
                "holds": bool(z.loc[("all", 10), "CA"] > 96.25 and z.loc[("all", 10), "AUC"] > 99
                              and z.loc[("early", 10), "CA"] > 97)})
print(pd.DataFrame(out).to_string(index=False))
```

**Agent calls Bash**

```bash
cd entries/jager-2018; python - <<'PYEOF'
import json
p = "reproduce_jager_2018_tpehgdb.ipynb"
nb = json.load(open(p)); C = nb["cells"]
s = ''.join(C[9]["source"])
old = '''rk = pd.DataFrame(rows)
rk["holds"] = rk.groupby(["reading", "offset"])["first is PA"].transform("all")
rk.loc[rk.records == "all", "holds"] &= rk.loc[rk.records == "all", "PA in top 6"] >= 4
rk["holds"] = rk.groupby(["reading", "offset"])["holds"].transform("min")
print()
print(rk.drop(columns="top 6").round(3).to_string(index=False))'''
assert old in s
s = s.replace(old, '''rk = pd.DataFrame(rows)
print()
print(rk.drop(columns="top 6").round(3).to_string(index=False))
holds = rk.groupby(["reading", "offset"]).apply(
    lambda g: bool(g["first is PA"].all() and (g.loc[g.records == "all", "PA in top 6"] >= 4).all()))
print("\\ncriterion holds (first feature PA in both, at least 4 PA in the top 6 for all records):")
print(holds.unstack().to_string())''')
C[9]["source"] = s.splitlines(keepends=True)
C[19]["source"] = '''for se_reading in READ:
    z = t10[(t10["SE reading"] == se_reading) & (t10.offset == 0)
            & (t10.features == "(a) paper's features")].set_index(["records", "folds"])
    print(f"{se_reading}: all records, 10-fold: CA {z.loc[('all', 10), 'CA']:.2f} (> 96.25?), "
          f"AUC {z.loc[('all', 10), 'AUC']:.2f} (> 99?); early records: CA {z.loc[('early', 10), 'CA']:.2f} "
          f"(10-fold), {z.loc[('early', 5), 'CA']:.2f} (5-fold) (> 97?)")
out = []
for (se_reading, off, reading), g in t10.groupby(["SE reading", "offset", "features"]):
    z = g.set_index(["records", "folds"])
    out.append({"SE reading": se_reading, "offset": off, "features": reading,
                "all, 10-fold CA": round(z.loc[("all", 10), "CA"], 2),
                "holds": bool(z.loc[("all", 10), "CA"] > 96.25 and z.loc[("all", 10), "AUC"] > 99
                              and z.loc[("early", 10), "CA"] > 97)})
print(pd.DataFrame(out).to_string(index=False))'''.splitlines(keepends=True)
json.dump(nb, open(p, "w"), indent=1, ensure_ascii=False)
open(p, "a").write("\n")
PYEOF
git diff reproduce_jager_2018_tpehgdb.ipynb | head -20
```

```
diff --git a/entries/jager-2018/reproduce_jager_2018_tpehgdb.ipynb b/entries/jager-2018/reproduce_jager_2018_tpehgdb.ipynb
index 9e7396d..c90766e 100644
--- a/entries/jager-2018/reproduce_jager_2018_tpehgdb.ipynb
+++ b/entries/jager-2018/reproduce_jager_2018_tpehgdb.ipynb
@@ -16,10 +16,12 @@
     "holds the claims on PhysioNet tpehgt and the reasons for each choice of method.\n",
     "\n",
     "The features are those of the main notebook (M4, M7, M9 of the claims file), computed on the\n",
-    "entire signals S1, S2 and S3 of each record. The sample entropy uses r = 0.15 in the units the\n",
-    "values are stored in, the reading the main notebook adopts as an assumption; the other reading,\n",
-    "r = 0.15 times the standard deviation, would take about 5 h on these records (timed below) and is\n",
-    "not run.\n",
+    "entire signals S1, S2 and S3 of each record. The sample entropy is computed under both readings\n",
+    "of the tolerance (O1): r = 0.15 in the units the values are stored in (0.15/13107 mV here, the\n",
+    "same for every record), the reading the outcomes rest on as an assumption, as in the main\n",
+    "notebook; and r = 0.15 times the standard deviation of the signal (O1 a). Under the first\n",
+    "reading the sample entropy is undefined for some records; how those values are treated is a\n",
+    "second assumption, and the rankings are shown under three treatments.\n",
     "\n",
     "| Claim | Tested here |\n",
```

**Agent calls Bash**

```bash
cd entries/jager-2018; cat > $TMPDIR/rundev.py <<'PYEOF'
import json, sys, os, pickle
nb = json.load(open(sys.argv[1])); stop = int(sys.argv[2]) if len(sys.argv) > 2 else 999
cache = os.environ["TMPDIR"] + "/db.pkl"
g = {}
for i, c in enumerate(nb["cells"]):
    if i > stop: break
    if c["cell_type"] != "code": continue
    src = "".join(c["source"])
    if i == 1 and os.path.exists(cache):
        src = src.replace("with ProcessPoolExecutor(max_workers=4) as pool:\n    db = pd.DataFrame(list(pool.map(T.db_record_features, [(n, sums) for n in names])))",
                          f"db = pd.read_pickle({cache!r})")
    print(f"##### cell {i}", flush=True)
    exec(compile(src, f"cell{i}", "exec"), g)
    if i == 1 and not os.path.exists(cache):
        g["db"].to_pickle(cache)
PYEOF
date -u; time $TMPDIR/venv/bin/python $TMPDIR/rundev.py reproduce_jager_2018_tpehgdb.ipynb 9 2>&1 | grep -v "pn_dir\|rdrecord"; date -u
```

```
Thu Dec  3 05:56:25 UTC 2026
##### cell 1
Traceback (most recent call last):
  File "/tmp/claude-1001/rundev.py", line 13, in <module>
    exec(compile(src, f"cell{i}", "exec"), g)
    ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "cell1", line 9, in <module>
ModuleNotFoundError: No module named 'tpehgt'

real	0m0.420s
user	0m0.692s
sys	0m0.055s
Thu Dec  3 05:56:25 UTC 2026
```

**Agent calls Bash**

```bash
cd entries/jager-2018; date -u; time PYTHONPATH=. $TMPDIR/venv/bin/python $TMPDIR/rundev.py reproduce_jager_2018_tpehgdb.ipynb 9 2>&1 | grep -v "pn_dir\|rdrecord"; date -u
```

```
Thu Dec  3 05:56:27 UTC 2026
##### cell 1
Traceback (most recent call last):
  File "/tmp/claude-1001/rundev.py", line 13, in <module>
    exec(compile(src, f"cell{i}", "exec"), g)
    ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "cell1", line 26, in <module>
  File "entries/jager-2018/tpehgt.py", line 509, in db_record_names
    return [p.split("/")[-1] for p in f.read().decode().split()]
                                      ~~~~~~^^
  File "/tmp/claude-1001/venv/lib/python3.13/site-packages/fsspec/implementations/http.py", line 649, in read
    return super().read(length)
           ~~~~~~~~~~~~^^^^^^^^
  File "/tmp/claude-1001/venv/lib/python3.13/site-packages/fsspec/spec.py", line 2189, in read
    out = self.cache._fetch(self.loc, self.loc + length)
  File "/tmp/claude-1001/venv/lib/python3.13/site-packages/fsspec/caching.py", line 635, in _fetch
    self.cache = self.fetcher(start, bend)
                 ~~~~~~~~~~~~^^^^^^^^^^^^^
  File "/tmp/claude-1001/venv/lib/python3.13/site-packages/fsspec/asyn.py", line 217, in wrapper
    return sync(self.loop, func, *args, **kwargs)
[... 18 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/jager-2018; sleep 20; date -u; time PYTHONPATH=. $TMPDIR/venv/bin/python $TMPDIR/rundev.py reproduce_jager_2018_tpehgdb.ipynb 9 2>&1 | grep -v "pn_dir\|rdrecord"; date -u
```

```
Thu Dec  3 05:56:54 UTC 2026
##### cell 1
concurrent.futures.process._RemoteTraceback: 
"""
Traceback (most recent call last):
  File "/tmp/claude-1001/venv/lib/python3.13/site-packages/fsspec/implementations/http.py", line 447, in _info
    await _file_info(
    ...<5 lines>...
    )
  File "/tmp/claude-1001/venv/lib/python3.13/site-packages/fsspec/implementations/http.py", line 865, in _file_info
    r.raise_for_status()
    ~~~~~~~~~~~~~~~~~~^^
  File "/tmp/claude-1001/venv/lib/python3.13/site-packages/aiohttp/client_reqrep.py", line 842, in raise_for_status
    raise ClientResponseError(
    ...<5 lines>...
    )
aiohttp.client_exceptions.ClientResponseError: 502, message='Bad Gateway', url='https://physionet.org/files/tpehgdb/1.0.1/tpehgdb/tpehg1031.hea'

The above exception was the direct cause of the following exception:

[... 60 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/jager-2018; python - <<'E'
p='tpehgt.py'; s=open(p).read()
s=s.replace('''import re
import warnings''','''import re
import time
import warnings''')
s=s.replace('''# ---------------------------------------------------------------- reading
''','''# ---------------------------------------------------------------- reading

def retry(fn, *args, tries: int = 6, wait: float = 10.0):
    """Call fn(*args), retrying when PhysioNet answers with a transient error (502 and the like);
    the last failure is raised."""
    for k in range(tries):
        try:
            return fn(*args)
        except Exception:
            if k == tries - 1:
                raise
            time.sleep(wait * (k + 1))

''')
s=s.replace('''def db_record_features(args) -> dict:''','''def db_record_features(args) -> dict:
    return retry(_db_record_features, args)


def _db_record_features(args) -> dict:''')
s=s.replace('''def db_record_names() -> list[str]:
    with fsspec.open(DB_URL + "RECORDS", "rb") as f:
        return [p.split("/")[-1] for p in f.read().decode().split()]''','''def db_record_names() -> list[str]:
    def read():
        with fsspec.open(DB_URL + "RECORDS", "rb") as f:
            return [p.split("/")[-1] for p in f.read().decode().split()]
    return retry(read)''')
s=s.replace('''def db_checksums() -> tuple[str, dict[str, str]]:
    with fsspec.open(DB_URL + "SHA256SUMS.txt", "rb", block_size=2**20) as f:
        data = f.read()''','''def db_checksums() -> tuple[str, dict[str, str]]:
    def read():
        with fsspec.open(DB_URL + "SHA256SUMS.txt", "rb", block_size=2**20) as f:
            return f.read()
    data = retry(read)''')
s=s.replace('''def _read_bytes(path: str) -> bytes:
    with fsspec.open(BASE_URL + path, "rb", block_size=2**20) as f:
        return f.read()''','''def _read_bytes(path: str) -> bytes:
    def read():
        with fsspec.open(BASE_URL + path, "rb", block_size=2**20) as f:
            return f.read()
    return retry(read)''')
s=s.replace('''    rec = wfdb.rdrecord(name, pn_dir=PN_DIR)
    ann = wfdb.rdann(name, "atr", pn_dir=PN_DIR)''','''    rec = retry(lambda: wfdb.rdrecord(name, pn_dir=PN_DIR))
    ann = retry(lambda: wfdb.rdann(name, "atr", pn_dir=PN_DIR))''')
open(p,'w').write(s)
E
grep -n "retry" tpehgt.py | head; sleep 30; date -u; time PYTHONPATH=. $TMPDIR/venv/bin/python $TMPDIR/rundev.py reproduce_jager_2018_tpehgdb.ipynb 9 2>&1 | grep -v "pn_dir\|rdrecord"; date -u
```

```
99:def retry(fn, *args, tries: int = 6, wait: float = 10.0):
100:    """Call fn(*args), retrying when PhysioNet answers with a transient error (502 and the like);
115:    return retry(read)
154:    rec = retry(lambda: wfdb.rdrecord(name, pn_dir=PN_DIR))
155:    ann = retry(lambda: wfdb.rdann(name, "atr", pn_dir=PN_DIR))
515:    data = retry(read)
528:    return retry(read)
532:    return retry(_db_record_features, args)
Thu Dec  3 05:58:35 UTC 2026
##### cell 1
300 records of PhysioNet tpehgdb 1.0.1 read and reduced to features in 1015 s; SHA256SUMS.txt sha256 6da37c0d996bf7706964f291282861449ccb84005500a1c16aefda3d8fcdbf3e
##### cell 3
records whose .hea and .dat match SHA256SUMS.txt: 300 of 300
sampling rates: [20.0, 20.00011] Hz; gains: [np.float64(13107.0)]
record length (min): {'count': 300.0, 'mean': 29.6, 'std': 1.08, 'min': 12.55, '25%': 29.38, '50%': 29.46, '75%': 30.0, 'max': 33.23}

records by recording time and outcome (preterm: delivery before the 37th week; early: recorded before the 26th week):
preterm  preterm  term
early                 
early         19   143
[... 134 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/jager-2018; python - <<'PYEOF'
import json
p = "reproduce_jager_2018_tpehgdb.ipynb"
nb = json.load(open(p)); C = nb["cells"]
def sub(i, old, new):
    s = ''.join(C[i]["source"]); assert old in s, (i, old); C[i]["source"] = s.replace(old, new).splitlines(keepends=True)
sub(3, '''K = db.samples - T.SE_M
for c in se_cols:
    db[c] = db[c].fillna(np.log(K * (K - 1) / 2))''', '''# Main treatment (an assumption): an undefined value is set to the largest finite value of its
# feature over the 300 records. Variant: ln(K (K - 1) / 2), the value with one matching pair.
K = db.samples - T.SE_M
db_ln = db.copy()
for c in se_cols:
    db[c] = db[c].fillna(db[c].max())
    db_ln[c] = db_ln[c].fillna(np.log(K * (K - 1) / 2))''')
sub(4, '''how such values were treated, and it keeps all 300 records (its ADASYN counts imply all 143 early
term records). The main treatment sets them to ln(K (K - 1) / 2), the value the sample entropy
would take with one matching pair, an assumption: it keeps every record and gives an undefined
value the largest finite value the measure can reach. Two other treatments are shown beside it
for the rankings: the records with an undefined value left out, and each undefined value set to
the largest finite value of its feature over the other records. Under r = 0.15 SD no value is
undefined.''', '''how such values were treated, and it keeps all 300 records (its ADASYN counts imply all 143 early
term records). The main treatment sets each undefined value to the largest finite value of its
feature over the other records, an assumption: it keeps every record and ranks an undefined
value (the least regular signal) highest without placing it far outside the range of the
feature. Two other treatments are shown beside it: ln(K (K - 1) / 2), the value with one matching
pair (about 20.3 here, against finite values of at most 4.5), which round 1 of this attempt
used; and, for the rankings, the records with an undefined value left out. Under r = 0.15 SD no
value is undefined.''')
C[7]["source"] = '''READ = {"digital units": (db, "SE_"), "digital units, undefined set to ln(K(K-1)/2)": (db_ln, "SE_"),
        "O1 a, r = 0.15 SD": (db, "SEsd_")}


def task(name, reading="digital units", frame=None):
    """Feature matrix of a task; the SE columns of the reading are named '<signal> SE_<band>'."""
    d, prefix = READ[reading]
    d = d if frame is None else frame
    sub, sigs = (d[d.early], ["S2", "S3"]) if name == "early" else (d, ["S1", "S2", "S3"])
    cols = [f"{s} {f}" for s in sigs for f in T.FEATURES]
    src = [c.replace("SE_", prefix) for c in cols]
    return sub[src].to_numpy(), sub.preterm.to_numpy(), cols'''.splitlines(keepends=True)
sub(9, '''# The digital-units reading under three treatments of undefined values, and r = 0.15 SD.
capped = db_raw.copy()
for c in se_cols:
    capped[c] = capped[c].fillna(capped[c].max())
treatments = {
    "digital units, undefined set to ln(K(K-1)/2)": ("digital units", db),
    "digital units, records with undefined values left out": ("digital units", db[~und.any(axis=1)]),
    "digital units, undefined set to the feature's largest finite value": ("digital units", capped),
    "O1 a, r = 0.15 SD": ("O1 a, r = 0.15 SD", db),
}''', '''# The digital-units reading under three treatments of undefined values, and r = 0.15 SD.
treatments = {
    "digital units, undefined set to the feature's largest finite value": ("digital units", None),
    "digital units, undefined set to ln(K(K-1)/2)": ("digital units, undefined set to ln(K(K-1)/2)", None),
    "digital units, records with undefined values left out": ("digital units", db[~und.any(axis=1)]),
    "O1 a, r = 0.15 SD": ("O1 a, r = 0.15 SD", None),
}''')
sub(16, '''synthetic record built from a test record is trained on (digital-units reading).''', '''synthetic record built from a test record is trained on (digital-units reading, main treatment).''')
json.dump(nb, open(p, "w"), indent=1, ensure_ascii=False)
open(p, "a").write("\n")
PYEOF
date -u; time PYTHONPATH=. $TMPDIR/venv/bin/python $TMPDIR/rundev.py reproduce_jager_2018_tpehgdb.ipynb 99 2>&1 | grep -v "pn_dir\|rdrecord" | sed -n '/##### cell 9/,$p'; date -u
```

```
Thu Dec  3 06:16:11 UTC 2026
##### cell 9
digital units, undefined set to the feature's largest finite value | early | S3 PA_B3 0.442, S3 PA_B1 0.255, S3 PA_B2 0.170, S3 SE_B3 0.169, S2 SE_B0 0.141, S3 SE_B2 0.137, S3 SE_B1 0.112, S2 PA_B1 0.076
digital units, undefined set to the feature's largest finite value | all | S1 PA_B2 0.530, S1 PA_B1 0.261, S3 PA_B1 0.246, S3 PA_B2 0.195, S1 PA_B3 0.189, S3 SE_B3 0.133, S1 SE_B0 0.126, S3 PA_B3 0.121
digital units, undefined set to ln(K(K-1)/2) | early | S3 SE_B3 0.579, S2 SE_B1 0.564, S2 SE_B3 0.473, S2 SE_B2 0.460, S3 PA_B3 0.442, S3 PA_B1 0.255, S3 PA_B2 0.170, S2 SE_B0 0.141
digital units, undefined set to ln(K(K-1)/2) | all | S1 SE_B3 0.781, S1 SE_B0 0.635, S3 SE_B3 0.635, S2 SE_B1 0.563, S1 PA_B2 0.530, S2 SE_B2 0.442, S2 SE_B3 0.331, S1 SE_B2 0.273
digital units, records with undefined values left out | early | S3 PA_B3 0.488, S3 PA_B1 0.205, S3 SE_B3 0.151, S3 PA_B2 0.110, S2 SE_B0 0.082, S3 SE_B2 0.072, S3 SE_B1 0.051, S3 SE_B0 0.049
digital units, records with undefined values left out | all | S1 PA_B2 0.493, S1 PA_B1 0.269, S1 PA_B3 0.219, S3 PA_B1 0.190, S3 PA_B3 0.132, S3 PA_B2 0.128, S3 SE_B3 0.112, S1 SE_B0 0.085
O1 a, r = 0.15 SD | early | S3 PA_B3 0.442, S3 PA_B1 0.278, S3 PA_B2 0.182, S3 SE_B0 0.148, S2 PA_B1 0.081, S2 SE_B0 0.080, S2 SE_B1 0.054, S2 PA_B2 0.053
O1 a, r = 0.15 SD | all | S1 PA_B2 0.515, S1 PA_B1 0.282, S3 PA_B1 0.247, S1 PA_B3 0.198, S3 PA_B2 0.145, S2 PA_B3 0.139, S3 PA_B3 0.089, S2 SE_B1 0.059

                                                           reading  offset records n preterm/term  first is PA  PA in top 6  S1 PA_B2 (exp 0.222, all)  S3 PA_B2 (exp 0.083, early)  rank of first PA
digital units, undefined set to the feature's largest finite value       0   early        140/143         True            3                        NaN                        0.170                 1
digital units, undefined set to the feature's largest finite value       0     all        267/262        
[... 176 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/jager-2018; python - <<'PYEOF'
import json
p = "reproduce_jager_2018_tpehgdb.ipynb"
nb = json.load(open(p)); C = nb["cells"]
s = ''.join(C[16]["source"])
old = "off_span = np.linalg.norm(res - basis @ (basis.T @ res.T)).item() / np.linalg.norm(res)"
assert old in s
s = s.replace(old, "off_span = np.linalg.norm(res - res @ basis @ basis.T) / np.linalg.norm(res)")
C[16]["source"] = s.splitlines(keepends=True)
json.dump(nb, open(p, "w"), indent=1, ensure_ascii=False); open(p, "a").write("\n")
PYEOF
cat > $TMPDIR/run16.py <<'E'
import json, os, sys
nb = json.load(open("reproduce_jager_2018_tpehgdb.ipynb"))
g = {}
for i in (1, 3, 7, 16):
    src = "".join(nb["cells"][i]["source"])
    if i == 1:
        src = src.replace("with ProcessPoolExecutor(max_workers=4) as pool:\n    db = pd.DataFrame(list(pool.map(T.db_record_features, [(n, sums) for n in names])))", f"db = pd.read_pickle({os.environ['TMPDIR'] + '/db.pkl'!r})")
    if i == 3:
        src = src.replace("print(", "(lambda *a, **k: None)(")
    if i == 16:
        g["PAPER_SUBSET"] = {"early": None, "all": [c for c in g["task"]("all")[2] if c != "S3 PA_B2"]}
        src = src[src.index("# Why it fails"):]
    exec(src, g)
E
PYTHONPATH=. $TMPDIR/venv/bin/python $TMPDIR/run16.py 2>&1 | tail -30
```

```
300 records of PhysioNet tpehgdb 1.0.1 read and reduced to features in 2 s; SHA256SUMS.txt sha256 6da37c0d996bf7706964f291282861449ccb84005500a1c16aefda3d8fcdbf3e

early records:
 fold  real preterm in training  features  preterm cov. eigenvalue ratio min/max  test preterm residual off the span (fraction)  test preterm posterior, median  test term posterior, median
    0                        17        22                              -8.25e-18                                          0.143                               0                            0
    1                        17        22                              -1.21e-17                                         0.0679                               0                            0
    2                        17        22                              -2.81e-17                                         0.0688                               0                            0
    3                        17        22                              -6.05e-18                                          0.126                               0                            0
    4                        17        22                              -9.42e-18                                          0.109                               0                            0
    5                        17        22                              -1.09e-17                                           0.05                               0                            0
    6                        17        22                              -2.85e-17                                         0.0522                               0                            0
    7                        17        22                              -6.86e-17                                          0.138                               0                            0
    8                        17        22                              -6.38e-18                                        
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python $TMPDIR/cell.py entries/jager-2018/reproduce_jager_2018.ipynb 67 | head -60
```

```
=== [67] code ['claim:table2-pa-top-ranked']
def task(types, sigs, pos, neg, cols=T.FEATURES, F=None):
    """Feature matrix of one classification task; pos and neg are lists of groups."""
    F = feat if F is None else F
    F = F[F.type.isin(types)]
    W = T.wide(F, sigs, cols).merge(groups[["record", "group"]], on="record")
    W = W[W.group.isin(pos + neg)]
    names = [f"{s} {c}" for s in sigs for c in cols]
    return W[names].to_numpy(), W.group.isin(pos).to_numpy().astype(int), names

PRETERM = ["preterm nonlabor", "preterm labor"]
TERM = ["term nonlabor", "term labor"]
rank_rows = []
for reading, FR in READINGS.items():
  for off in OFFSETS:
    for ty in ("contraction", "dummy"):
        for sigs in (["S2", "S3"], ["S2", "TOCO"]):
            X, y, names_ = task([ty], sigs, PRETERM, TERM, F=FR)
            Xb, yb = T.smote(X, y, seed_of("table2-pa-top-ranked", off))
            cbv = pd.Series([T.bhattacharyya(Xb[yb == 0, j], Xb[yb == 1, j]) for j in range(X.shape[1])],
[... 16 more lines not kept]
```

**Agent**

Now the main notebook edits.

**Agent calls Bash**

```bash
cd entries/jager-2018; cat > $TMPDIR/edit_main.py <<'PYEOF'
import json
p = "reproduce_jager_2018.ipynb"
nb = json.load(open(p)); C = nb["cells"]
def sub(i, old, new):
    s = ''.join(C[i]["source"]); assert old in s, (i, old[:80]); C[i]["source"] = s.replace(old, new).splitlines(keepends=True)
def setsrc(i, s):
    C[i]["source"] = s.strip("\n").splitlines(keepends=True)

# features: the treatments of undefined SE and the fixed-mV variant
sub(16, '''# The feature table under the digital-units reading of O1: the same, with SE from SEdig.
# Where no template pair of length m + 1 matches, sample entropy is undefined (infinite); it is set
# here to its largest finite value, ln(K (K - 1) / 2) for K = N - m templates, a standard choice.
feat_dig = feat.copy()
K = (feat.end - feat.start) - T.SE_M
for b in T.BANDS:
    feat_dig[f"SE_{b}"] = feat[f"SEdig_{b}"].fillna(np.log(K * (K - 1) / 2))
undefined = feat.assign(g=feat.rectype + " " + feat.type)
print("\\nundefined SE under the digital-units reading (intervals), by group and signal:")
print(undefined.groupby(["g", "signal"])[[f"SEdig_{b}" for b in T.BANDS]].agg(lambda v: int(v.isna().sum())).to_string())
READINGS = {"O1 a, r = 0.15 SD": feat, "O1 b, r = 0.15 digital units": feat_dig}''', '''# The feature table under the digital-units reading of O1: the same, with SE from SEdig.
# Where no template pair of length m + 1 matches, sample entropy is undefined. Main treatment (an
# assumption): the value is set to the largest finite value of the feature (band) over all intervals
# of the same signal. Variant: ln(K (K - 1) / 2) for K = N - m templates, the value with one
# matching pair (about 14), the treatment of round 1.
K = (feat.end - feat.start) - T.SE_M


def se_table(prefix, ln_fill=False):
    out = feat.copy()
    for b in T.BANDS:
        v = feat[f"{prefix}_{b}"]
        out[f"SE_{b}"] = (v.fillna(np.log(K * (K - 1) / 2)) if ln_fill
                          else v.fillna(v.groupby(feat.signal).transform("max")))
    return out


feat_dig = se_table("SEdig")
feat_dig_ln = se_table("SEdig", ln_fill=True)
feat_mv = se_table("SEmv")
undefined = feat.assign(g=feat.rectype + " " + feat.type)
for prefix, label in [("SEdig", "digital-units reading"), ("SEmv", "r = 0.15/819 mV for every record")]:
    print(f"\\nundefined SE under the {label} (intervals), by group and signal:")
    print(undefined.groupby(["g", "signal"])[[f"{prefix}_{b}" for b in T.BANDS]]
          .agg(lambda v: int(v.isna().sum())).loc[lambda d: d.sum(axis=1) > 0].to_string())
print("\\nlargest finite SE per signal and band under the digital-units reading (the value an undefined one takes):")
print(feat.groupby("signal")[[f"SEdig_{b}" for b in T.BANDS]].max().round(3).to_string())
# Readings of O1 for the tasks on pregnant intervals (Tables 2 to 5), where no SE is undefined and
# the digital and fixed-mV tolerances are the same; and for the tasks with non-pregnant intervals
# (Fig 16, Tables 6 and 7), where they differ.
READINGS = {"O1 a, r = 0.15 SD": feat, "O1 b, r = 0.15 digital units": feat_dig}
READINGS_NP = {**READINGS, "O1 b, digital units, undefined set to ln(K(K-1)/2)": feat_dig_ln,
               "O1 b, r = 0.15/819 mV for every record": feat_mv}''')

setsrc(17, '''
Three readings of the tolerance r = 0.15 (O1) are computed. With r = 0.15 in the physical
units (mV) every template matches every other, since the band-limited signals are far smaller
than 0.15 mV, and the sample entropy is 0 for every interval (`SEabs_*` above); that reading
carries no information and is shown only for Fig 16. With r = 0.15 in the units the values are
stored in (`SEdig_*`), the tolerance is 0.15/819 mV in the records of pregnant women and
0.15/13107 mV in those of non-pregnant women, 16 times smaller. The claims that use sample
entropy are run under O1 a (0.15 times the standard deviation, `SE_*`) and under the
digital-units reading, and their outcomes rest on the digital-units reading as an assumption: it
is the paper's literal statement, and with it the paper's Table 6 subsets give the accuracies of
Table 7. The 16 times smaller tolerance of the non-pregnant records follows from how they were
stored, not from the signals: relative to the B1 segments' SD (Fig 16 section) it is about 0.007
SD for them and about 0.09 SD for the pregnant records. So the claims with non-pregnant intervals
(Fig 16, Tables 6 and 7) are also run with one tolerance in mV for every record, 0.15/819 mV
(`SEmv_*`), which equals the digital-units reading for the pregnant records.

Under the digital-units reading the sample entropy is undefined (no pair of templates of length
m + 1 matches) in many non-pregnant EHG intervals and in no pregnant interval. The paper does not
say how such values were treated. The main treatment sets each to the largest finite value of its
feature for the same signal, an assumption: it keeps every interval, as the paper's counts imply,
and ranks an undefined value (the least regular segment) highest without placing it far outside
the feature's range. Round 1 of this attempt set them to ln(K (K - 1) / 2), about 14 against
finite values of at most 3.7, which dominates the Bhattacharyya criterion and the medians; that
treatment is kept as a variant for the claims it affects.
''')

# fig7: true local maxima variant
sub(30, '''print("values below 1.08 Hz:", int((pk < 1.08).sum()), "above 1.65 Hz:", int((pk > 1.65).sum()))''', '''print("values below 1.08 Hz:", int((pk < 1.08).sum()), "above 1.65 Hz:", int((pk > 1.65).sum()))

# Variant: the highest local maximum strictly inside B1 (a bin above both neighbours), so that a
# maximum at the band edge, the tail of B0, is not taken for a component.
inner = []
for r in tn.itertuples():
    y = T.bandpass(byname[r.record]["signal"][T.RAW_CHANNEL[r.signal]].to_numpy(), T.FULL_BAND)
    f, P = T.spectrum(y[r.start:r.end])
    k = np.flatnonzero((f >= 1.0) & (f <= 2.2))
    k = k[(k > k[0]) & (k < k[-1])]
    loc = k[(P[k] > P[k - 1]) & (P[k] > P[k + 1])]
    inner.append(f[loc[np.argmax(P[loc])]] if len(loc) else np.nan)
inner = pd.Series(inner, index=tn.index)
edge = (tn.peakf_B1 != inner)
print(f"\\nmaximum within B1 not a local maximum inside the band (at an edge): {int(edge.sum())} of {len(tn)}; "
      f"no local maximum inside B1: {int(inner.isna().sum())}")
pi = inner.dropna()
lo2, hi2 = np.percentile(pi, [10, 90])
print(f"highest inner local maximum: (a) 10th to 90th percentile {lo2:.3f} to {hi2:.3f} Hz; "
      f"(b) minimum to maximum {pi.min():.3f} to {pi.max():.3f} Hz; median {pi.median():.3f} Hz")
for name, (a, b) in {"(a)": (lo2, hi2), "(b)": (pi.min(), pi.max())}.items():
    print(name, "within 1.08 to 1.65 Hz:", bool(a >= 1.08 and b <= 1.65))
print("values below 1.08 Hz:", int((pi < 1.08).sum()), "above 1.65 Hz:", int((pi > 1.65).sum()))''')

# fig16: add the fixed-mV reading and the ln fill
sub(64, '''F["SEdig_filled_B1"] = feat_dig["SE_B1"]
print("undefined SE in B1 under the digital-units reading, set to the largest finite value:",
      F[F.SEdig_B1.isna()].groupby(["g", "signal"]).size().to_dict(), "\\n")
for col, label in [("SE_B1", "O1 a, r = 0.15 SD"), ("SEabs_B1", "O1 b, r = 0.15 mV"),
                   ("SEdig_filled_B1", "O1 b, r = 0.15 digital units"),
                   ("SEdig_B1", "O1 b, r = 0.15 digital units, undefined values left out")]:''', '''F["SEdig_filled_B1"] = feat_dig["SE_B1"]
F["SEdig_ln_B1"] = feat_dig_ln["SE_B1"]
F["SEmv_filled_B1"] = feat_mv["SE_B1"]
print("undefined SE in B1 under the digital-units reading:",
      F[F.SEdig_B1.isna()].groupby(["g", "signal"]).size().to_dict(),
      "; with r = 0.15/819 mV for every record:", F[F.SEmv_B1.isna()].groupby(["g", "signal"]).size().to_dict(), "\\n")
for col, label in [("SE_B1", "O1 a, r = 0.15 SD"), ("SEabs_B1", "O1 b, r = 0.15 mV"),
                   ("SEdig_filled_B1", "O1 b, r = 0.15 digital units (undefined set to the largest finite value)"),
                   ("SEdig_ln_B1", "O1 b, r = 0.15 digital units, undefined set to ln(K(K-1)/2)"),
                   ("SEdig_B1", "O1 b, r = 0.15 digital units, undefined values left out"),
                   ("SEmv_filled_B1", "O1 b, r = 0.15/819 mV for every record (undefined set to the largest finite value)"),
                   ("SEmv_B1", "O1 b, r = 0.15/819 mV for every record, undefined values left out")]:''')

# selection: T6 over READINGS_NP
sub(73, '''for reading in READINGS:
    for claim, keys in [("table4-s2-se-b2-most-selected", list(T4)), ("table6-nonpregnant-one-toco-feature", list(T6))]:
        for off in OFFSETS:
            for key in keys:
                Xb, yb, names_ = balanced(*key, claim, off, reading)
                jobs.append((Xb, yb, names_, seed_of(claim, off) + 1))
                meta.append(((reading, off) + key, int((yb == 1).sum()), int((yb == 0).sum())))
with ProcessPoolExecutor(max_workers=3) as pool:''', '''for claim, keys, readings in [("table4-s2-se-b2-most-selected", list(T4), READINGS),
                               ("table6-nonpregnant-one-toco-feature", list(T6), READINGS_NP)]:
    for reading in readings:
        for off in OFFSETS:
            for key in keys:
                Xb, yb, names_ = balanced(*key, claim, off, reading)
                jobs.append((Xb, yb, names_, seed_of(claim, off) + 1))
                meta.append(((reading, off) + key, int((yb == 1).sum()), int((yb == 0).sum())))
with ProcessPoolExecutor(max_workers=4) as pool:''')
sub(73, '''    X, y, names_ = task_data(tname, ty, sigs.split("+"), READINGS[reading])''',
        '''    X, y, names_ = task_data(tname, ty, sigs.split("+"), READINGS_NP[reading])''')

sub(78, '''for reading in READINGS:
    for off in OFFSETS:''', '''for reading in READINGS_NP:
    for off in OFFSETS:''')
sub(78, '''for reading in READINGS:
    c = SELECTION''', '''for reading in READINGS_NP:
    c = SELECTION''')

sub(80, '''def classify(claim, tasks, sel_claim):
    rows = []
    for reading in READINGS:''', '''def classify(claim, tasks, sel_claim, readings=READINGS):
    rows = []
    for reading in readings:''')

# judge5: count CA and AUC hits apart
sub(82, '''        within = 0
        for key, (ca, auc) in exp5.items():
            if key[0] != tname:
                continue
            within += (abs(z.loc[key, "CA"] - ca) <= 0.1 * ca) + (abs(z.loc[key, "AUC_pooled"] - auc) <= 0.1 * auc)
        d = {s: z.loc[(tname, "dummy", s), "CA"] - z.loc[(tname, "contraction", s), "CA"] for s in ("S2+S3", "S2+TOCO")}
        out.append({"reading": reading, "offset": off, "features from": sub, "values within (of 8)": within,''', '''        ca_in, auc_in = 0, 0
        for key, (ca, auc) in exp5.items():
            if key[0] != tname:
                continue
            ca_in += int(abs(z.loc[key, "CA"] - ca) <= 0.1 * ca)
            auc_in += int(abs(z.loc[key, "AUC_pooled"] - auc) <= 0.1 * auc)
        d = {s: z.loc[(tname, "dummy", s), "CA"] - z.loc[(tname, "contraction", s), "CA"] for s in ("S2+S3", "S2+TOCO")}
        out.append({"reading": reading, "offset": off, "features from": sub, "CA within (of 4)": ca_in,
                    "AUC within (of 4)": auc_in, "values within (of 8)": ca_in + auc_in,''')

sub(88, '''c7 = classify("table7-nonpregnant-classification", list(T6), "table6-nonpregnant-one-toco-feature")''',
        '''c7 = classify("table7-nonpregnant-classification", list(T6), "table6-nonpregnant-one-toco-feature", READINGS_NP)''')
sub(88, '''k = c7[(c7.task == "np-p") & (c7.type == "contraction") & (c7.signals == "S2+S3")]''', '''print("\\nCA of 99.06% is", round(100 * 105 / 106, 2), "% = 105 of 106 intervals correct in every repetition")
k = c7[(c7.task == "np-p") & (c7.type == "contraction") & (c7.signals == "S2+S3")]''')
json.dump(nb, open(p, "w"), indent=1, ensure_ascii=False); open(p, "a").write("\n")
PYEOF
python $TMPDIR/edit_main.py && echo ok
```

```
ok
```

**Agent calls Bash**

```bash
cd entries/jager-2018; cat > $TMPDIR/runmain.py <<'PYEOF'
import json, sys, os, pickle, matplotlib
matplotlib.use("Agg")
nb = json.load(open(sys.argv[1]))
g = {}
for i, c in enumerate(nb["cells"]):
    if c["cell_type"] != "code": continue
    src = "".join(c["source"])
    print(f"##### cell {i}", flush=True)
    exec(compile(src, f"cell{i}", "exec"), g)
PYEOF
date -u; PYTHONPATH=. $TMPDIR/venv/bin/python $TMPDIR/runmain.py reproduce_jager_2018.ipynb > $TMPDIR/main_out.txt 2>&1; echo exit $?; date -u; tail -5 $TMPDIR/main_out.txt
```

```
Thu Dec  3 06:28:57 UTC 2026
exit 0
Thu Dec  3 06:59:49 UTC 2026
            O1 b, r = 0.15/819 mV for every record    3000 (b) selection rerun  96.16       96.92     97.11
            O1 b, r = 0.15/819 mV for every record    4000  (a) paper's subset  84.78       91.25     91.63
            O1 b, r = 0.15/819 mV for every record    4000 (b) selection rerun  96.64       96.92     97.26
##### cell 92
notebook ran in 30.8 min
```

**Agent calls Bash**

```bash
cd entries/jager-2018; awk '/##### cell 16$/,/##### cell 19$/' $TMPDIR/main_out.txt | sed -n '/undefined SE/,$p'; awk '/##### cell 30$/,/##### cell 33$/' $TMPDIR/main_out.txt | tail -8; awk '/##### cell 64$/,/##### cell 67$/' $TMPDIR/main_out.txt
```

```
undefined SE under the digital-units reading (intervals), by group and signal:
                           SEdig_B0  SEdig_B1  SEdig_B2  SEdig_B3
g                  signal                                        
Non-pregnant dummy S1            37        39        46        52
                   S2            33        20        33        43
                   S3            29        26        46        47
                   TOCO           0         0         0         1

undefined SE under the r = 0.15/819 mV for every record (intervals), by group and signal:
Empty DataFrame
Columns: [SEmv_B0, SEmv_B1, SEmv_B2, SEmv_B3]
Index: []

largest finite SE per signal and band under the digital-units reading (the value an undefined one takes):
        SEdig_B0  SEdig_B1  SEdig_B2  SEdig_B3
signal                                        
S1         1.674     2.197     2.485     1.613
S2         2.079     2.773     2.565     3.638
S3         1.792     3.135     2.996     2.442
TOCO       0.971     1.451     2.398     3.689
[... 84 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/jager-2018; awk '/##### cell 78$/,/##### cell 80$/' $TMPDIR/main_out.txt | grep -v "^O1 a\|^O1 b, r = 0.15 digital units ('n\|^O1 b, digital units, undefined set to ln(K(K-1)/2) ('n" ; awk '/##### cell 82$/,/##### cell 88$/' $TMPDIR/main_out.txt | grep -A12 "values within\|CA within"
```

```
##### cell 78



O1 b, r = 0.15/819 mV for every record ('np-p', 'contraction', 'S2+S3') 53/53 n=12 ['S3 MF_B0', 'S3 PA_B2', 'S2 SE_B3', 'S2 MF_B2', 'S3 MF_B3', 'S2 MF_B3', 'S2 PA_B2', 'S2 MF_B1', 'S3 PA_B1', 'S2 MF_B0', 'S3 SE_B2', 'S2 PA_B3'] holdout MCE 0.065 | paper: ['S2 SE_B2', 'S2 SE_B3', 'S3 SE_B3', 'S3 SE_B2', 'S2 SE_B0', 'S3 SE_B0']
O1 b, r = 0.15/819 mV for every record ('np-p', 'dummy', 'S2+S3') 53/53 n=15 ['S2 SE_B3', 'S3 MF_B0', 'S2 SE_B0', 'S2 SE_B2', 'S3 PA_B1', 'S3 MF_B3', 'S3 SE_B2', 'S2 MF_B2', 'S2 MF_B0', 'S2 MF_B3', 'S2 MF_B1', 'S2 SE_B1', 'S2 PA_B1', 'S3 PA_B2', 'S3 SE_B3'] holdout MCE 0.095 | paper: ['S2 SE_B0', 'S3 SE_B0', 'S2 SE_B3']
O1 b, r = 0.15/819 mV for every record ('np-p', 'contraction', 'S2+TOCO') 53/53 n=16 ['TOCO SE_B3', 'TOCO SE_B1', 'TOCO SE_B2', 'TOCO PA_B2', 'TOCO SE_B0', 'S2 MF_B2', 'S2 MF_B0', 'TOCO MF_B1', 'S2 SE_B3', 'TOCO PA_B1', 'S2 MF_B3', 'S2 SE_B0', 'TOCO MF_B0', 'S2 SE_B1', 'S2 PA_B2', 'TOCO MF_B2'] holdout MCE 0.049 | paper: ['TOCO SE_B3']
O1 b, r = 0.15/819 mV for every record ('np-p', 'dummy', 'S2+TOCO') 53/53 n=16 ['TOCO SE_B3', 'TOCO PA_B3', 'TOCO SE_B2', 'TOCO SE_B1', 'S2 MF_B2', 'S2 SE_B2', 'TOCO SE_B0', 'S2 MF_B1', 'TOCO MF_B0', 'S2 SE_B0', 'TOCO MF_B1', 'S2 SE_B3', 'S2 MF_B0', 'TOCO PA_B2', 'S2 PA_B3', 'S2 MF_B3'] holdout MCE 0.085 | paper: ['TOCO SE_B2']
O1 b, r = 0.15/819 mV for every record ('np-t', 'contraction', 'S2+S3') 53/53 n=17 ['S2 MF_B2', 'S3 MF_B0', 'S3 SE_B2', 'S3 PA_B2', 'S3 MF_B3', 'S3 SE_B0', 'S2 PA_B2', 'S2 MF_B1', 'S3 PA_B1', 'S3 SE_B1', 'S2 SE_B2', 'S3 SE_B3', 'S3 MF_B2', 'S2 SE_B1', 'S2 PA_B3', 'S2 PA_B1', 'S2 MF_B3'] holdout MCE 0.062 | paper: ['S2 SE_B3', 'S2 SE_B2', 'S3 MF_B0', 'S2 MF_B2', 'S2 SE_B0']
O1 b, r = 0.15/819 mV for every record ('np-t', 'dummy', 'S2+S3') 53/53 n=16 ['S3 PA_B1', 'S2 PA_B2', 'S3 SE_B3', 'S3 SE_B2', 'S2 MF_B1', 'S2 MF_B2', 'S2 MF_B0', 'S3 MF_B0', 'S2 PA_B1', 'S2 SE_B2', 'S2 SE_B3', 'S3 SE_B0', 'S2 SE_B1', 'S3 MF_B2', 'S3 MF_B1', 'S2 MF_B3'] holdout MCE 0.070 |
[... 59 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/jager-2018; awk '/##### cell 78$/,/##### cell 80$/' $TMPDIR/main_out.txt | grep "^O1 b, r = 0.15 digital units ('n" | cut -c1-250; awk '/##### cell 82$/,/##### cell 85$/' $TMPDIR/main_out.txt | grep "^O1 b, r = 0.15 digital units  *[0-9]"; awk '/##### cell 85$/,/##### cell 88$/' $TMPDIR/main_out.txt | grep "^O1 b, r = 0.15 digital units  *[0-9]"; awk '/##### cell 85$/,/##### cell 88$/' $TMPDIR/main_out.txt | sed -n '/range over/,$p' | grep -A12 "digital"
```

```
O1 b, r = 0.15 digital units ('np-p', 'contraction', 'S2+S3') 53/53 n=3 ['S3 SE_B3', 'S3 SE_B2', 'S2 SE_B3'] holdout MCE 0.010 | paper: ['S2 SE_B2', 'S2 SE_B3', 'S3 SE_B3', 'S3 SE_B2', 'S2 SE_B0', 'S3 SE_B0']
O1 b, r = 0.15 digital units ('np-p', 'dummy', 'S2+S3') 53/53 n=2 ['S3 SE_B3', 'S3 SE_B2'] holdout MCE 0.014 | paper: ['S2 SE_B0', 'S3 SE_B0', 'S2 SE_B3']
O1 b, r = 0.15 digital units ('np-p', 'contraction', 'S2+TOCO') 53/53 n=1 ['TOCO SE_B1'] holdout MCE 0.000 | paper: ['TOCO SE_B3']
O1 b, r = 0.15 digital units ('np-p', 'dummy', 'S2+TOCO') 53/53 n=1 ['TOCO SE_B1'] holdout MCE 0.009 | paper: ['TOCO SE_B2']
O1 b, r = 0.15 digital units ('np-t', 'contraction', 'S2+S3') 53/53 n=12 ['S3 SE_B3', 'S3 SE_B2', 'S2 SE_B3', 'S3 SE_B1', 'S2 SE_B2', 'S2 SE_B1', 'S2 MF_B2', 'S3 SE_B0', 'S2 PA_B1', 'S3 PA_B1', 'S2 PA_B2', 'S3 PA_B2'] holdout MCE 0.003 | paper: ['S2 
O1 b, r = 0.15 digital units ('np-t', 'dummy', 'S2+S3') 53/53 n=11 ['S3 SE_B2', 'S2 SE_B3', 'S3 SE_B3', 'S2 SE_B2', 'S3 SE_B1', 'S3 SE_B0', 'S2 PA_B2', 'S2 PA_B1', 'S2 SE_B1', 'S3 PA_B1', 'S3 PA_B3'] holdout MCE 0.001 | paper: ['S2 SE_B0', 'S2 SE_B2'
O1 b, r = 0.15 digital units ('np-t', 'contraction', 'S2+TOCO') 53/53 n=9 ['TOCO SE_B1', 'TOCO MF_B3', 'TOCO SE_B3', 'S2 SE_B3', 'TOCO SE_B2', 'TOCO SE_B0', 'S2 SE_B2', 'TOCO PA_B3', 'S2 SE_B1'] holdout MCE 0.013 | paper: ['TOCO SE_B2']
O1 b, r = 0.15 digital units ('np-t', 'dummy', 'S2+TOCO') 53/53 n=1 ['TOCO SE_B1'] holdout MCE 0.000 | paper: ['TOCO SE_B2']
O1 b, r = 0.15 digital units       0  (a) paper's subset                 2                  3                     5                           7.86                             6.64
O1 b, r = 0.15 digital units       0 (b) selection rerun                 4                  4                     8                           2.36                             2.30
O1 b, r = 0.15 digital units    1000  (a) paper's subset                 2                  3                     5                           7.80          
[... 26 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/jager-2018; awk '/##### cell 88$/,/##### cell 92$/' $TMPDIR/main_out.txt | grep -v "^ *O1 a" | head -120
```

```
##### cell 88
                                           reading task        type signals       features from  features     Se     Sp     CA  AUC_pooled  AUC_fold  CA_sd
                      O1 b, r = 0.15 digital units np-p contraction   S2+S3  (a) paper's subset         6 100.00  98.11  99.06       99.25     99.24   0.00
                      O1 b, r = 0.15 digital units np-p contraction   S2+S3 (b) selection rerun         3 100.00  98.18  99.09      100.00    100.00   0.17
                      O1 b, r = 0.15 digital units np-p       dummy   S2+S3  (a) paper's subset         3 100.00  98.74  99.37      100.00    100.00   0.66
                      O1 b, r = 0.15 digital units np-p       dummy   S2+S3 (b) selection rerun         2 100.00 100.00 100.00      100.00    100.00   0.00
                      O1 b, r = 0.15 digital units np-p contraction S2+TOCO  (a) paper's subset         1 100.00 100.00 100.00      100.00    100.00   0.00
                      O1 b, r = 0.15 digital units np-p contraction S2+TOCO (b) selection rerun         1 100.00 100.00 100.00      100.00    100.00   0.00
                      O1 b, r = 0.15 digital units np-p       dummy S2+TOCO  (a) paper's subset         1 100.00 100.00 100.00      100.00    100.00   0.00
                      O1 b, r = 0.15 digital units np-p       dummy S2+TOCO (b) selection rerun         1 100.00 100.00 100.00      100.00    100.00   0.00
                      O1 b, r = 0.15 digital units np-t contraction   S2+S3  (a) paper's subset         5 100.00  98.05  99.03      100.00    100.00   0.17
                      O1 b, r = 0.15 digital units np-t contraction   S2+S3 (b) selection rerun        12 100.00  99.56  99.78      100.00    100.00   0.40
                      O1 b, r = 0.15 digital units np-t       dummy   S2+S3  (a) paper's subset         2  99.81  97.99  98.90       99.76     99.82   0.43
                      O1 b, r = 0.15 digital units np-t       dummy   S2+S3 (b) selection rerun        11 100.00  
[... 106 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/jager-2018; awk '/##### cell 75$/,/##### cell 78$/' $TMPDIR/main_out.txt | tail -11; awk '/##### cell 82$/,/##### cell 85$/' $TMPDIR/main_out.txt | grep "^O1 b, r = 0.15 digital units   pt" ; awk '/##### cell 85$/,/##### cell 88$/' $TMPDIR/main_out.txt | grep "^O1 b, r = 0.15 digital units   ln"; awk '/##### cell 82$/,/##### cell 85$/' $TMPDIR/main_out.txt | sed -n '/range over/,$p' | grep -A9 "^O1 b"
```

```
O1 a, r = 0.15 SD       0                         7                         0               S2 MF_B2 3          S2 MF_B3 7                          True       False
           O1 a, r = 0.15 SD    1000                         6                         0               S2 MF_B2 3          S2 MF_B2 7                         False       False
           O1 a, r = 0.15 SD    2000                         6                         0               S3 SE_B2 3          S2 MF_B2 7                         False       False
           O1 a, r = 0.15 SD    3000                         8                         0               S3 SE_B2 3          S2 SE_B2 8                          True       False
           O1 a, r = 0.15 SD    4000                         7                         0               S2 MF_B2 4          S2 MF_B2 7                          True       False
O1 b, r = 0.15 digital units       0                         7                         2               S2 SE_B3 5          S2 SE_B3 8                         False       False
O1 b, r = 0.15 digital units    1000                         8                         2               S2 SE_B3 5          S2 SE_B3 8                          True       False
O1 b, r = 0.15 digital units    2000                         8                         3               S2 SE_B3 5          S2 SE_B3 8                          True       False
O1 b, r = 0.15 digital units    3000                         8                         3               S2 SE_B3 5          S2 SE_B3 8                          True       False
O1 b, r = 0.15 digital units    4000                         8                         3               S2 SE_B3 5          S2 SE_B3 8                          True       False
##### cell 78
O1 b, r = 0.15 digital units   pt contraction   S2+S3  (a) paper's subset        12 84.53 69.87 77.20       88.72     88.63   1.31  (88.68, 94.04)
O1 b, r = 0.15 digital units   pt contraction   S2+S3 (b) selection rerun        11 87.61 
[... 23 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python $TMPDIR/cell.py entries/jager-2018/reproduce_jager_2018.ipynb 31 65 79 89 91
```

```
=== [31] markdown None
**Result: not reproduced.** Over 123 interval and signal values (41 term nonlabor contraction intervals in S2, S3 and TOCO), the B1 peak lies from 1.014 to 1.439 Hz between the 10th and 90th percentiles and from 1.000 to 1.871 Hz overall, median 1.302 Hz. Neither range lies within 1.08 to 1.65 Hz: 24 values lie below 1.08 Hz, most at the band edge of 1.0 Hz, and 2 above 1.65 Hz. The upper end of reading (a), 1.439 Hz, is within 1.5 +- 0.15 Hz; the lower ends, 1.014 and 1.000 Hz, are not within 1.2 +- 0.12 Hz.
=== [65] markdown None
**Result: not reproduced, under the digital-units reading adopted for the sample entropy (an assumption).** With r = 0.15 digital units, (ii) and (iii) hold: the non-pregnant TOCO median (1.230) is above the pregnant TOCO medians (0.286 to 0.314), and in every pregnant group TOCO is below S1, S2 and S3 (0.512 to 0.795). (i) fails: the non-pregnant EHG medians are higher than TOCO (S1 13.86, S2 2.20, S3 3.14), since the sample entropy is undefined in 39, 20 and 26 of their 53 intervals. With r = 0.15 SD (O1 a), (i) and (ii) hold (non-pregnant TOCO 0.689 against EHG at most 0.498 and pregnant TOCO at most 0.568) and (iii) holds in one of four groups, which the criterion calls partially reproduced. With r = 0.15 mV every value is 0.
=== [79] markdown None
**Result: not reproduced.** Under the digital-units reading, the selection with S2 and TOCO keeps a single TOCO sample entropy in three of the four tasks, but in B1, not B2 or B3, and 17 features against term contraction intervals; with S2 and S3 it keeps 2, 2, 3 and 2 features against the printed 6, 3, 5 and 2, two of them within one. With r = 0.15 SD it keeps 9 to 15 features in every task. Sample entropies are selected in all eight tasks under both readings and all seeds. Both readings give the same outcome.
=== [89] markdown None
**Result: reproduced, under the digital-units reading (an assumption).** All eight CA values are at least 98% with the subsets of Table 
[... 65 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat entries/jager-2018/README.md; python $TMPDIR/cell.py entries/jager-2018/reproduce_jager_2018.ipynb 76 83 86 | head -30
```

```
# Jager, Libenšek & Geršak (2018) on PhysioNet tpehgt

Tests the findings of [Jager et al. (2018)](https://doi.org/10.1371/journal.pone.0202125) on
[PhysioNet tpehgt 1.0.0](https://physionet.org/content/tpehgt/1.0.0/), the Term-Preterm EHG
DataSet with Tocogram: 13 preterm and 13 term uterine records of pregnant women and 5 records of
non-pregnant women, each with three EHG signals and a tocogram, and 253 annotated contraction and
dummy intervals. The paper's four findings on the Term-Preterm EHG Database
([PhysioNet tpehgdb 1.0.1](https://physionet.org/content/tpehgdb/1.0.1/)) are tested in a second
notebook.

| Claim | Outcome |
|---|---|
| Counts of records and intervals, weeks, interval lengths | Partially reproduced |
| Split into labor and nonlabor groups (35, 12, 41, 12) | Reproduced |
| Maternal heart activity in two example spectrograms | Reproduced |
| B1 peak of term nonlabor contractions from 1.2 to 1.5 Hz | Not reproduced |
| B2 and B3 peaks are harmonics of the B1 peak | Reproduced |
| Table 1 medians of PA in B1, contraction intervals | Not reproduced |
| Table 1 medians of PA in B1, dummy intervals | Not reproduced |
| Term to preterm ratios highest in TOCO, then S2 | Not reproduced |
[... 50 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/jager-2018; cat > $TMPDIR/md_main.py <<'PYEOF'
import json
p = "reproduce_jager_2018.ipynb"
nb = json.load(open(p)); C = nb["cells"]
def setsrc(i, s):
    assert C[i]["cell_type"] == "markdown"
    C[i]["source"] = s.strip("\n").splitlines(keepends=True)
def sub(i, old, new):
    s = ''.join(C[i]["source"]); assert old in s, (i, old[:80]); C[i]["source"] = s.replace(old, new).splitlines(keepends=True)

sub(0, '''use it are run under r = 0.15 times the standard deviation and under r = 0.15 in the units the
values are stored in, and their outcomes rest on the second as an assumption (see the summary).''', '''use it are run under r = 0.15 times the standard deviation and under r = 0.15 in the units the
values are stored in, and their outcomes rest on the second as an assumption (see the summary).
The claims with non-pregnant intervals are also run with one tolerance in mV for every record,
and the treatment of undefined sample entropies, a second assumption, is shown with its variants.''')

setsrc(31, '''
**Result: not reproduced.** Over 123 interval and signal values (41 term nonlabor contraction intervals in S2, S3 and TOCO), the B1 peak lies from 1.014 to 1.439 Hz between the 10th and 90th percentiles and from 1.000 to 1.871 Hz overall, median 1.302 Hz. Neither range lies within 1.08 to 1.65 Hz: 24 values lie below 1.08 Hz, most at the band edge of 1.0 Hz, and 2 above 1.65 Hz. The upper end of reading (a), 1.439 Hz, is within 1.5 +- 0.15 Hz; the lower ends, 1.014 and 1.000 Hz, are not within 1.2 +- 0.12 Hz. In 13 of the 123 values the maximum within B1 is at the band edge, not a local maximum inside the band. Taking the highest local maximum inside B1 instead, the range is 1.059 to 1.444 Hz (10th to 90th percentile) and 1.014 to 1.985 Hz overall, with 15 values below 1.08 Hz, so this variant does not reproduce the claim either.
''')

setsrc(65, '''
**Result: not reproduced, under the digital-units reading adopted for the sample entropy (an assumption).** With r = 0.15 digital units, (ii) and (iii) hold: the non-pregnant TOCO median (1.230) is above the pregnant TOCO medians (0.286 to 0.314), and in every pregnant group TOCO is below S1, S2 and S3 (0.512 to 0.795). (i) fails: the sample entropy is undefined in 39, 20 and 26 of the 53 non-pregnant intervals of S1, S2 and S3, and the non-pregnant EHG medians are above TOCO under each treatment of these values (2.197, 2.197 and 3.135 with the largest finite value; 13.863, 2.197 and 3.135 with ln(K(K-1)/2); 1.538, 1.504 and 1.723 with them left out). With one tolerance in mV for every record (0.15/819 mV) no value is undefined, and (i) and (ii) fail: the non-pregnant TOCO median, 0.260, is the lowest of all, so the high non-pregnant TOCO sample entropy of the digital-units reading follows from the stored gain. With r = 0.15 SD (O1 a), (i) and (ii) hold (non-pregnant TOCO 0.689 against EHG at most 0.498 and pregnant TOCO at most 0.568) and (iii) holds in one of four groups, which the criterion calls partially reproduced. With r = 0.15 mV every value is 0.
''')

setsrc(76, '''
**Result: not reproduced, under the digital-units reading (an assumption); seed sensitive.** Under the claim's seed S2 SE in B2 is selected in 7 of the 8 tasks and ranks first or second in 2 (at least 4 needed), and S2 SE in B3 is selected in all 8 and ranks first or second in 5, so S2 SE in B2 is not the most often selected feature. Under the other four seeds S2 SE in B2 is selected in all 8 and ties with S2 SE in B3 as the most often selected, ranking first or second in 2 or 3, which the criterion calls partially reproduced. With r = 0.15 SD it is selected in 6 to 8 tasks and never ranks first or second; under the claim's seed it ties as the most often selected (7, with S2 MF in B3), which would be partially reproduced, and S2 MF in B2 or S3 SE in B2 rank first or second 3 or 4 times. No sample entropy is undefined in these tasks, which use pregnant intervals only.
''')

setsrc(79, '''
**Result: not reproduced.** Under the digital-units reading (undefined values set to the largest finite value), the selection with S2 and TOCO keeps a single TOCO sample entropy in three of the four tasks under the claim's seed, but in B1, not B2 or B3, and 9 features against term contraction intervals; with S2 and S3 it keeps 3, 2, 12 and 11 features against the printed 6, 3, 5 and 2, one of them within one. With undefined values set to ln(K(K-1)/2) the S2 and S3 counts are 2, 2, 3 and 2 (two within one) and the single TOCO feature is again in B1. With one tolerance in mV for every record it keeps 12 to 17 features in every task, and with r = 0.15 SD 9 to 15. No reading selects a single TOCO sample entropy in B2 or B3 in any task or seed. Sample entropies are selected in all eight tasks under every reading and seed.
''')

setsrc(83, '''
**Result: reproduced, under the digital-units reading (an assumption); seed sensitive.** With the selection rerun (O9 b), all 8 values are within 10% under every seed: CA 87.70% and 90.06% (S2 and S3, contraction and dummy) and 86.04% and 88.33% (S2 and TOCO), against 88.68%, 88.79%, 90.57% and 91.51%, with AUC 92.64%, 95.73%, 89.13% and 94.30%. Under the claim's seed dummy CA exceeds contraction CA in both signal pairs (by 2.36 and 2.30 points, with SDs over repetitions of 1.00 to 1.66). Under the seeds plus 1000, 2000 and 3000 the dummy CA is below the contraction CA in one pair (by 0.06, 1.01 and 0.57 points), which the criterion calls partially reproduced; under the seed plus 4000 both hold. With the subsets of Table 4 (O9 a), 5 of 8 values hold (CA 77.20% and 77.83% for contraction intervals are low), and dummy CA exceeds contraction CA by 7.86 and 6.64 points. With r = 0.15 SD, 3 of 8 values hold with the Table 4 subsets and 5 to 7 with the rerun, so the outcome rests on the digital-units reading.
''')

setsrc(86, '''
**Result: reproduced, under the digital-units reading (an assumption).** With the subsets of Table 4 (O9 a), all 8 values are within 10% under every seed: CA 87.48%, 92.37%, 84.34% and 86.78% against 88.82%, 93.42%, 92.11% and 92.11%, and AUC 95.11%, 97.58%, 92.09% and 94.66% against 87.79%, 95.02%, 96.14% and 94.61%. For S2 and S3 dummy CA exceeds contraction CA by 4.89 points under the claim's seed and by 1.01 to 4.89 over the five seeds. With the selection rerun (O9 b), 7 of 8 hold (S2 and S3 contraction AUC 99.28% against 87.79%). With r = 0.15 SD, 6 or 7 of 8 values hold under each feature reading and seed, so the outcome rests on the digital-units reading.
''')

setsrc(89, '''
**Result: reproduced, under the digital-units reading (an assumption).** With undefined values set to the largest finite value, all eight CA values are at least 98% with the subsets of Table 6 (lowest 98.90% under the claim's seed, 98.77% over the seeds) and with the selection rerun (lowest 99.06%, 98.99% over the seeds). Against preterm contraction intervals with S2 and S3, the Table 6 subset gives CA 99.06% and AUC 99.25%, against the printed 99.06% and 99.78%; 99.06% is 105 of 106 intervals correct in every repetition, the value any classifier that misses one interval gives. The single TOCO sample entropies of Table 6 give 100% against preterm intervals. With undefined values set to ln(K(K-1)/2) the result is the same (lowest CA 98.96% and 99.06%). With one tolerance in mV for every record the Table 6 subsets give CA 54.59% to 86.26% (none at least 98%) and the rerun 95.28% to 99.81% (3 or 4 of 8 at least 98%), and with r = 0.15 SD 43.52% to 92.86% and 95.94% to 99.94% (three of eight). The near-perfect separation therefore depends on the 16-fold smaller tolerance in mV that the digital-units reading gives the non-pregnant records.
''')

setsrc(91, '''
## Summary

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning
and the differences from the paper's method.

| Claim | Data | Outcome |
|---|---|---|
| tpehgt-composition | dataset | partially reproduced |
| labor-split-counts | dataset | reproduced |
| fig5-6-example-spectrograms | dataset | reproduced |
| fig7-b1-peak-frequency | dataset | not reproduced |
| harmonics-b2-b3 | dataset | reproduced |
| table1-contraction-pa-b1 | dataset | not reproduced |
| table1-dummy-pa-b1 | dataset | not reproduced |
| table1-ratio-toco-s2 | dataset | not reproduced |
| fig13-dummy-above-contraction | dataset | partially reproduced |
| fig13-s1-strongest-dummy | dataset | reproduced |
| term-above-preterm-pa-b1 | dataset | partially reproduced (seed sensitive) |
| fig13-term-labor-drop | dataset | reproduced |
| fig15-nonpregnant-like-preterm | dataset | partially reproduced |
| fig15-dummy-more-separable | dataset | partially reproduced |
| fig16-se-b1-toco | dataset | not reproduced (assumption) |
| table2-pa-top-ranked | dataset | reproduced |
| table3-pa-b1-classification | dataset | not reproduced |
| table4-s2-se-b2-most-selected | dataset | not reproduced (assumption, seed sensitive) |
| table5ab-preterm-term-classification | dataset | reproduced (assumption, seed sensitive) |
| table5cd-labor-nonlabor-classification | dataset | reproduced (assumption) |
| table6-nonpregnant-one-toco-feature | dataset | not reproduced |
| table7-nonpregnant-classification | dataset | reproduced (assumption) |
| tpehgdb-pa-top-ranked | elsewhere | reproduced (assumption), second notebook |
| tpehgdb-se-most-selected | elsewhere | not reproduced (assumption), second notebook |
| tpehgdb-table10-classification | elsewhere | reproduced (assumption), second notebook |
| tpehgdb-outperforms | elsewhere | not reproduced (assumption), second notebook |

How the analysis differs from the paper's. The filters, bands, spectra, sample entropy, labor
boundary, balancing, rankings, QDA and selection follow the Methods as the claims file and
`tpehgt.py` cite them. Where the paper is silent the choices are: SMOTE and ADASYN with five
neighbours, applied to the features of each task before ranking and cross-validation as the
paper's counts imply; the FFT over the interval without padding; a centred moving average of the
odd number of bins nearest 0.1 Hz; the univariate normal Bhattacharyya distance; stratified
folds; and a ridge of 1e-9 times the mean variance in QDA. The labor boundary that gives the
paper's counts is delivery at most three weeks after recording.

The sample entropy tolerance r = 0.15 (O1) is the choice that matters. The paper gives the value
without saying what it is relative to. Read as 0.15 times the standard deviation of the segment,
the field's usual convention, the paper's own Table 6 subsets classify non-pregnant against
pregnant intervals with CA 43.52% to 92.86%, far from Table 7. Read as 0.15 in the units the
values are stored in, the same subsets give 98.90% to 100%, and 99.06% where the paper prints
99.06% (105 of 106 intervals); this is also the paper's literal statement. The outcomes therefore
rest on the digital-units reading, as an assumption, and every claim that uses sample entropy is
shown under both. Under that reading the non-pregnant records, stored with a gain of 13107 per mV
against 819 per mV for the pregnant ones, get a tolerance 16 times smaller in mV, and their sample
entropies are high or undefined although the amplitudes of their band-limited signals are of the
same order as those of the pregnant records (Fig 16 cell). With one tolerance in mV for every
record (0.15/819 mV), no value is undefined, the non-pregnant TOCO sample entropy in B1 is the
lowest of all groups, and the Table 6 subsets give CA 54.59% to 86.26%. The separation of
non-pregnant from pregnant records by sample entropy (Fig 16, Tables 6 and 7) thus follows from the
stored gain. This is a question for the paper's authors. The tasks on pregnant intervals only
(Tables 2 to 5) are not affected, since all those records share one gain.

Under the digital-units reading the sample entropy is undefined in many non-pregnant EHG
intervals (and in 21 term records of the TPEHG DB). The paper does not say how such values were
treated. They are set to the largest finite value of the feature, an assumption; round 1 of this
attempt set them to ln(K(K-1)/2), about 14 for an interval and 20 for a whole record, which
placed them far outside the range of the feature and decided the TPEHG DB rankings. That
treatment is shown as a variant.

What was found about the dataset. The files match the paper in records, intervals, weeks of
recording and delivery, sampling and the depositors' filter (order 4 band-pass, matched away
from the record edges), and the annotations share the clock of the TOCO signal. Two problems:
the interval positions of the five non-pregnant records are those of five term records, which
nothing in the files or the paper says; and the mean length of the non-pregnant dummy intervals
is 102.2 s, where the paper gives 92 s.
''')
json.dump(nb, open(p, "w"), indent=1, ensure_ascii=False); open(p, "a").write("\n")
PYEOF
python $TMPDIR/md_main.py && echo ok
```

```
ok
```

**Agent calls Bash**

```bash
cd entries/jager-2018; python - <<'E'
import json
p="reproduce_jager_2018.ipynb"; nb=json.load(open(p)); C=nb["cells"]
s=''.join(C[83]["source"]); assert "SDs over repetitions of 1.00 to 1.66" in s
C[83]["source"]=s.replace("SDs over repetitions of 1.00 to 1.66","SDs over repetitions of 0.83 to 1.66").splitlines(keepends=True)
json.dump(nb, open(p, "w"), indent=1, ensure_ascii=False); open(p, "a").write("\n")
E
date -u
```

```
Thu Dec  3 07:01:27 UTC 2026
```

**Agent**

Now the tpehgdb notebook conclusions.

**Agent calls Bash**

```bash
cd entries/jager-2018; cat > $TMPDIR/md_db.py <<'PYEOF'
import json
p = "reproduce_jager_2018_tpehgdb.ipynb"
nb = json.load(open(p)); C = nb["cells"]
def setsrc(i, s):
    assert C[i]["cell_type"] == "markdown"
    C[i]["source"] = s.strip("\n").splitlines(keepends=True)

setsrc(10, '''
**Result: reproduced, under the digital-units reading with undefined values set to the largest finite value (an assumption).** Ranked by the Bhattacharyya criterion on the ADASYN-balanced sets, the top-ranked feature is a PA feature in both tasks under all five seeds (S3 PA in B3, 0.442, for early records; S1 PA in B2, 0.530, for all records), and 5 or 6 of the top six for all records are PA features. The same holds with r = 0.15 SD (6 of 6 PA) and with the records holding an undefined value left out (5 or 6). It fails only with undefined values set to ln(K(K-1)/2), the treatment of round 1: the first PA feature then ranks 3rd to 5th, behind the sample entropies of exactly the features with undefined values, so that result came from the fill. The criterion values are larger than printed: S1 PA in B2 (all) is 0.484 to 0.532 over seeds against 0.222, and S3 PA in B2 (early) 0.163 to 0.190 against 0.083 (the Bhattacharyya formula is not given, O8).
''')

setsrc(13, '''
**Result: not reproduced, under the digital-units reading (an assumption).** With undefined values set to the largest finite value, the first selected feature for early records is a PA feature (S3 PA in B3) under four of the five seeds, and the criterion fails for both tasks together under every seed; for all records the eight top-ranked features hold 4 to 7 sample entropies, but the first is S1 PA in B1 under four seeds. With r = 0.15 SD both tasks hold only under the seed plus 3000, and with undefined values set to ln(K(K-1)/2) also only under the seed plus 3000. The selection keeps 22 features for early records and 32 or 33 for all records, against the printed 22 and 32, within tolerance; sample entropies and median frequencies are selected about equally often (8 and 8 of 22; 12 and 11 or 12 of 32 or 33).
''')

setsrc(17, '''
**Result: reproduced, under the digital-units reading (an assumption).** With ADASYN applied before cross-validation, as the paper reports, the early records give CA 99.96% and 100.00% (5- and 10-fold) and AUC 100%, and all records CA 93.76% and 94.16% and AUC 98.96% and 99.09% with the paper's 32 features; all eight values are within tolerance under both feature readings, all five seeds and all three sample entropy readings (CA for all records 93.76% to 96.09%). With ADASYN on the training folds only, QDA assigns every preterm record to term (Se 0%, AUC 47.5% to 50.0%). The diagnostics show why: in the early task the preterm covariance of each training fold is singular (smallest to largest eigenvalue about -1e-17, 17 or 18 real preterm records in 22 features), and the held-out preterm records lie 3% to 14% off the span of the training preterm records, so their preterm density vanishes; in the all-records task the covariance is near singular (ratio 2e-8 to 2e-7), and the posteriors of held-out records of both classes underflow to 0 or near it, which gives an AUC of about 50%. With a ridge of 1e-9 QDA cannot model the preterm class from so few real records, so the near-perfect result with ADASYN before cross-validation depends on synthetic records built from the records they are tested on.
''')

setsrc(20, '''
**Result: not reproduced, under the digital-units reading (an assumption).** For all records with 10 folds, CA is 94.16% and AUC 99.09% under the claim's seed, below Acharya et al.'s 96.25% in CA and above Ahmed et al.'s 99% in AUC; over the five seeds, both feature readings and the three sample entropy readings CA is never above 96.25% (at most 96.09%). The early records give CA 100.00% (10-fold), above 97%.
''')

setsrc(21, '''
## Summary

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning
and the differences from the paper's method.

| Claim | Outcome |
|---|---|
| tpehgdb-pa-top-ranked | reproduced (assumption) |
| tpehgdb-se-most-selected | not reproduced (assumption) |
| tpehgdb-table10-classification | reproduced (assumption) |
| tpehgdb-outperforms | not reproduced (assumption) |

The records split into the paper's groups (19 preterm and 143 term early records, 19 and 119
later), and the selection keeps 22 and 32 features where the paper keeps 22 and 32. The
top-ranked single features are PA features, as in the paper, under r = 0.15 SD and under the
digital-units reading unless undefined sample entropies are given the value ln(K(K-1)/2), far
outside the range of the feature. With ADASYN applied before cross-validation, as the paper
reports, the early records are classified with CA and AUC near 100% and all records with CA about
94% to 96% and AUC about 99%. With ADASYN on the training folds only, no preterm record is
recognised, so these accuracies depend on synthetic records built from the records they are
tested on. The outcomes are marked as resting on the digital-units reading and on the treatment
of undefined values; every claim is also shown under r = 0.15 SD, and only tpehgdb-pa-top-ranked
depends on the treatment.
''')
json.dump(nb, open(p, "w"), indent=1, ensure_ascii=False); open(p, "a").write("\n")
PYEOF
python $TMPDIR/md_db.py && echo ok
```

```
ok
```

**Agent calls Bash**

```bash
cd entries/jager-2018; $TMPDIR/venv/bin/python - <<'E'
import json, pandas as pd, itertools
nb=json.load(open("reproduce_jager_2018_tpehgdb.ipynb"))
READ={"digital units":0,"O1 a, r = 0.15 SD":0}
rows=[]
for se,off,rec,feat,k in itertools.product(READ,[0,1000],["early","all"],["(a) paper's features","(b) selection rerun"],[5,10]):
    rows.append({"SE reading":se,"offset":off,"records":rec,"features":feat,"folds":k,"CA":95.0,"AUC":99.1})
t10=pd.DataFrame(rows)
exec("".join(nb["cells"][19]["source"]))
E
```

```
digital units: all records, 10-fold: CA 95.00 (> 96.25?), AUC 99.10 (> 99?); early records: CA 95.00 (10-fold), 95.00 (5-fold) (> 97?)
O1 a, r = 0.15 SD: all records, 10-fold: CA 95.00 (> 96.25?), AUC 99.10 (> 99?); early records: CA 95.00 (10-fold), 95.00 (5-fold) (> 97?)
       SE reading  offset             features  all, 10-fold CA  holds
O1 a, r = 0.15 SD       0 (a) paper's features             95.0  False
O1 a, r = 0.15 SD       0  (b) selection rerun             95.0  False
O1 a, r = 0.15 SD    1000 (a) paper's features             95.0  False
O1 a, r = 0.15 SD    1000  (b) selection rerun             95.0  False
    digital units       0 (a) paper's features             95.0  False
    digital units       0  (b) selection rerun             95.0  False
    digital units    1000 (a) paper's features             95.0  False
    digital units    1000  (b) selection rerun             95.0  False
```

**Agent calls Bash**

```bash
cd entries/jager-2018; python - <<'E'
p="README.md"; s=open(p).read()
rep = [
("| Preterm against term classification (Table 5A, 5B) | Not reproduced |", "| Preterm against term classification (Table 5A, 5B) | Reproduced (assumption, seed sensitive) |"),
("| Labor against nonlabor classification (Table 5C, 5D) | Not reproduced |", "| Labor against nonlabor classification (Table 5C, 5D) | Reproduced (assumption) |"),
("| TPEHG DB: PA features rank highest | Not reproduced (assumption) |", "| TPEHG DB: PA features rank highest | Reproduced (assumption) |"),
("| TPEHG DB: sample entropies most selected | Not reproduced (assumption, seed sensitive) |", "| TPEHG DB: sample entropies most selected | Not reproduced (assumption) |"),
("""outcomes marked "assumption" rest on the first reading. Under it the separation follows from
the 16-fold difference in stored gain between the non-pregnant and the pregnant records, a
question for the paper's authors.""", """outcomes marked "assumption" rest on the first reading. Under it the separation follows from
the 16-fold difference in stored gain between the non-pregnant and the pregnant records: with one
tolerance in mV for every record it disappears. This is a question for the paper's authors.
Under the first reading the sample entropy is undefined for many non-pregnant intervals and 21
TPEHG DB records; these values are set to the largest finite value of the feature, a second
assumption, and the other treatments are shown."""),
("""- `reproduce_jager_2018.ipynb`: the claims on tpehgt. It takes about 17 minutes, most of it the
  200-run feature selection of Tables 4 and 6 under two readings and five seeds.
- `reproduce_jager_2018_tpehgdb.ipynb`: the claims on the TPEHG DB, about 10 minutes, most of it
  reading the 300 records and computing their sample entropies.""", """- `reproduce_jager_2018.ipynb`: the claims on tpehgt. It takes about 31 minutes, most of it the
  200-run feature selection of Tables 4 and 6 under two to four readings and five seeds.
- `reproduce_jager_2018_tpehgdb.ipynb`: the claims on the TPEHG DB, about 30 minutes, most of it
  reading the 300 records and computing their sample entropies under both readings."""),
]
for a,b in rep:
    assert a in s, a[:50]; s=s.replace(a,b)
open(p,"w").write(s)
p="entry.yaml"; s=open(p).read()
s=s.replace("runtime_minutes: 17","runtime_minutes: 31").replace("runtime_minutes: 10","runtime_minutes: 30")
open(p,"w").write(s)
E
cd ../..; date -u; time python tools/entry.py all entries/jager-2018 2>&1 | tail -30; date -u
```

```
Thu Dec  3 07:02:14 UTC 2026
Installed kernelspec registry-jager-2018 in executed/jager-2018/.venv/share/jupyter/kernels/registry-jager-2018
0 error(s)
pass  reproduce_jager_2018.ipynb  (1882 s)
pass  reproduce_jager_2018_tpehgdb.ipynb  (1708 s)

real	60m2.164s
user	182m25.813s
sys	0m15.831s
Thu Dec  3 08:02:16 UTC 2026
```

**Agent calls Bash**

```bash
cd  python $TMPDIR/cell.py executed/jager-2018/reproduce_jager_2018_tpehgdb.ipynb 1 9 12 15 16 19 22 | grep -v "^ *[0-9]* *\(early\|all\) " | grep -i "criterion holds\|offset  \|^O1\|^digital\|selection:\|values within\|^ *(a)\|^ *(b)\|early records:\|all records:\|fold  \|^ *[0-9]  *1[78] \|^ *[0-9]  *3[45] \|records of\|ran in\|holds\|10-fold" | head -90
```

```
print(f"{len(db)} records of PhysioNet {T.DB_SLUG} {T.DB_VERSION} read and reduced to features in "
>>> 300 records of PhysioNet tpehgdb 1.0.1 read and reduced to features in 1019 s; SHA256SUMS.txt sha256 6da37c0d996bf7706964f291282861449ccb84005500a1c16aefda3d8fcdbf3e
holds = rk.groupby(["reading", "offset"]).apply(
print("\ncriterion holds (first feature PA in both, at least 4 PA in the top 6 for all records):")
print(holds.unstack().to_string())
digital units, undefined set to the feature's largest finite value | all | S1 PA_B2 0.530, S1 PA_B1 0.261, S3 PA_B1 0.246, S3 PA_B2 0.195, S1 PA_B3 0.189, S3 SE_B3 0.133, S1 SE_B0 0.126, S3 PA_B3 0.121
digital units, undefined set to ln(K(K-1)/2) | early | S3 SE_B3 0.579, S2 SE_B1 0.564, S2 SE_B3 0.473, S2 SE_B2 0.460, S3 PA_B3 0.442, S3 PA_B1 0.255, S3 PA_B2 0.170, S2 SE_B0 0.141
digital units, undefined set to ln(K(K-1)/2) | all | S1 SE_B3 0.781, S1 SE_B0 0.635, S3 SE_B3 0.635, S2 SE_B1 0.563, S1 PA_B2 0.530, S2 SE_B2 0.442, S2 SE_B3 0.331, S1 SE_B2 0.273
digital units, records with undefined values left out | early | S3 PA_B3 0.488, S3 PA_B1 0.205, S3 SE_B3 0.151, S3 PA_B2 0.110, S2 SE_B0 0.082, S3 SE_B2 0.072, S3 SE_B1 0.051, S3 SE_B0 0.049
digital units, records with undefined values left out | all | S1 PA_B2 0.493, S1 PA_B1 0.269, S1 PA_B3 0.219, S3 PA_B1 0.190, S3 PA_B3 0.132, S3 PA_B2 0.128, S3 SE_B3 0.112, S1 SE_B0 0.085
O1 a, r = 0.15 SD | early | S3 PA_B3 0.442, S3 PA_B1 0.278, S3 PA_B2 0.182, S3 SE_B0 0.148, S2 PA_B1 0.081, S2 SE_B0 0.080, S2 SE_B1 0.054, S2 PA_B2 0.053
digital units, undefined set to the feature's largest finite value       0   early        140/143         True            3                        NaN                        0.170                 1
digital units, undefined set to the feature's largest finite value       0     all        267/262         True            5                      0.530                        0.195                 1
digital units, undefined set to the feature's larges
[... 76 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python $TMPDIR/cell.py executed/jager-2018/reproduce_jager_2018_tpehgdb.ipynb 19 22 | grep -v "^ \|^for\|^out\|^print\|^z\|^=" ; python $TMPDIR/cell.py executed/jager-2018/reproduce_jager_2018_tpehgdb.ipynb 16 | sed -n '/>>> ADASYN/,/^>>> *$/p' | head -8; python $TMPDIR/cell.py executed/jager-2018/reproduce_jager_2018.ipynb 92; diff <(python $TMPDIR/cell.py executed/jager-2018/reproduce_jager_2018.ipynb $(seq 16 91) | grep -v "read in\|in [0-9]* s\b\|ran in" ) <(echo) | wc -l
```

```
>>> digital units: all records, 10-fold: CA 94.16 (> 96.25?), AUC 99.09 (> 99?); early records: CA 100.00 (10-fold), 99.96 (5-fold) (> 97?)
digital units, undefined set to ln(K(K-1)/2): all records, 10-fold: CA 94.60 (> 96.25?), AUC 98.98 (> 99?); early records: CA 100.00 (10-fold), 99.96 (5-fold) (> 97?)
O1 a, r = 0.15 SD: all records, 10-fold: CA 95.88 (> 96.25?), AUC 99.04 (> 99?); early records: CA 99.57 (10-fold), 99.67 (5-fold) (> 97?)
digital units, undefined set to ln(K(K-1)/2)       0 (a) paper's features            94.60  False
digital units, undefined set to ln(K(K-1)/2)       0  (b) selection rerun            94.98  False
digital units, undefined set to ln(K(K-1)/2)    1000 (a) paper's features            94.77  False
digital units, undefined set to ln(K(K-1)/2)    1000  (b) selection rerun            95.15  False
digital units, undefined set to ln(K(K-1)/2)    2000 (a) paper's features            95.02  False
digital units, undefined set to ln(K(K-1)/2)    2000  (b) selection rerun            95.12  False
digital units, undefined set to ln(K(K-1)/2)    3000 (a) paper's features            95.26  False
digital units, undefined set to ln(K(K-1)/2)    3000  (b) selection rerun            95.55  False
digital units, undefined set to ln(K(K-1)/2)    4000 (a) paper's features            95.64  False
digital units, undefined set to ln(K(K-1)/2)    4000  (b) selection rerun            95.67  False

>>> notebook ran in 28.4 min

>>> ADASYN inside the training folds, paper's features, claim seed + 1:
records  folds n preterm/term  Se     Sp    CA  AUC_pooled
  early      5         19/143 0.0 100.00 88.27       50.00
  early     10         19/143 0.0 100.00 88.27       50.00
[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python $TMPDIR/cell.py executed/jager-2018/reproduce_jager_2018.ipynb 82 85 88 78 64 30 > $TMPDIR/exec_main.txt; for pat in "digital units       0 (b) selection rerun" "digital units       0  (a) paper's subset" "lowest\|98.90\|99.25" "\[3, 2, 12, 11\]" "0.260" "1.059 to 1.444"; do grep -c -- "$pat" $TMPDIR/exec_main.txt; done; grep "^O1 b, r = 0.15 digital units  *0 " $TMPDIR/exec_main.txt
```

```
2
2
4
0
2
1
O1 b, r = 0.15 digital units       0  (a) paper's subset                 2                  3                     5                           7.86                             6.64
O1 b, r = 0.15 digital units       0 (b) selection rerun                 4                  4                     8                           2.36                             2.30
O1 b, r = 0.15 digital units       0  (a) paper's subset                 4                  4                     8                           4.89                             2.43
O1 b, r = 0.15 digital units       0 (b) selection rerun                 4                  3                     7                           1.78                            -1.75
```

**Agent calls Bash**

```bash
cd  grep "digital units  *0 " $TMPDIR/exec_main.txt | grep "\[" ; grep -c "98.90" $TMPDIR/exec_main.txt; date -u
```

```
2
Thu Dec  3 08:02:32 UTC 2026
```

**Agent calls Bash**

```bash
cd  grep -n "O1 b, r = 0.15 digital units  " $TMPDIR/exec_main.txt | grep -v "(a)\|(b)" | head
```

```
(Bash completed with no output)
```

**Agent calls Bash**

```bash
cd  grep -n "12, 11\|2, 2, 3, 2\|exp 6, 3" $TMPDIR/exec_main.txt | head
```

```
190:                     "S2+S3 counts (exp 6, 3, 5, 2)": cnt, "within 1 (of 4)": counts_ok,
```

**Agent calls Bash**

```bash
cd  python - <<'E'
import json
nb=json.load(open("executed/jager-2018/reproduce_jager_2018.ipynb"))
for i in (78,88):
    t=''.join(''.join(o.get('text','')) for o in nb['cells'][i]['outputs'])
    for l in t.splitlines():
        if ("digital units " in l and ("[" in l and "]" in l and "('n" not in l)) or "lowest_CA" in l or (" digital units  " in l and ("(a)" in l or "(b)" in l) and "np-" not in l and i==88):
            print(i, l)
E
```

```
78                       O1 b, r = 0.15 digital units       0                                    0                [3, 2, 12, 11]                1                                 8
78                       O1 b, r = 0.15 digital units    1000                                    0                  [3, 2, 9, 3]                2                                 8
78                       O1 b, r = 0.15 digital units    2000                                    0                  [3, 2, 3, 3]                2                                 8
78                       O1 b, r = 0.15 digital units    3000                                    0                  [3, 2, 3, 3]                2                                 8
78                       O1 b, r = 0.15 digital units    4000                                    0                  [3, 2, 4, 4]                2                                 8
88                                            reading  offset       features from  at_least_98  lowest_CA
88                       O1 b, r = 0.15 digital units       0  (a) paper's subset            8      98.90
88                       O1 b, r = 0.15 digital units       0 (b) selection rerun            8      99.06
88                       O1 b, r = 0.15 digital units    1000  (a) paper's subset            8      98.99
88                       O1 b, r = 0.15 digital units    1000 (b) selection rerun            8      98.99
88                       O1 b, r = 0.15 digital units    2000  (a) paper's subset            8      98.77
88                       O1 b, r = 0.15 digital units    2000 (b) selection rerun            8      99.06
88                       O1 b, r = 0.15 digital units    3000  (a) paper's subset            8      98.90
88                       O1 b, r = 0.15 digital units    3000 (b) selection rerun            8      99.06
88                       O1 b, r = 0.15 digital units    4000  (a) paper's subset            8      98.93
88                       O1 b, r = 0.15 
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
cd  ls schemas; grep -l "verifications:" attempts/*.yaml | head -3; sed -n 893,1004p claims/jager-2018.yaml | grep -A40 "id: tpehgdb-table10" | grep "quantity\|value"
```

```
attempt.schema.json
claims.schema.json
entry.schema.json
paper-match.schema.json
record.schema.json
attempts/allen-2026-01.yaml
attempts/alonso-2020-01.yaml
attempts/amjad-2025-01.yaml
```

**Agent calls Bash**

```bash
cd  sed -n 892,1004p claims/jager-2018.yaml | grep "quantity\|value:\|^- id"; python - <<'E'
import json
s=json.load(open("schemas/attempt.schema.json"))
def find(o,key,path=""):
    if isinstance(o,dict):
        for k,v in o.items():
            if k==key: print(path+"/"+k); print(json.dumps(v,indent=1)[:3500]); return True
            if find(v,key,path+"/"+k): return True
    elif isinstance(o,list):
        for i,v in enumerate(o):
            if find(v,key,path+f"[{i}]"): return True
find(s,"verifications")
E
```

```
- id: tpehgdb-table10-classification
  - quantity: CA, early records, 5-fold
    value: 100
  - quantity: AUC, early records, 5-fold
    value: 100
  - quantity: CA, early records, 10-fold
    value: 100
  - quantity: AUC, early records, 10-fold
    value: 100
  - quantity: CA, all records, 5-fold
    value: 95.75
  - quantity: AUC, all records, 5-fold
    value: 99.17
  - quantity: CA, all records, 10-fold
    value: 96.33
  - quantity: AUC, all records, 10-fold
    value: 99.44
- id: tpehgdb-outperforms
/properties/verifications
{
[... 108 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -A12 "^verifications:" attempts/allen-2026-01.yaml | head -16; sed -n 946,1004p claims/jager-2018.yaml | grep "quantity\|value:"; git log --oneline -1
```

```
verifications:
- date: '2026-11-25'
  kind: agent
  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
  reviewed: The first executed notebook with the conclusion cells and the summary removed, the helper module
    and the claims file, with the paper's full text. The verifier checked the Dryad file list for the blocked
    claims and tested the statistics helpers (dunnett_t3, welch_anova) against independent checks. It had no
    attempt record and took the claims from the claims file. Its report is transcripts/allen-2026/verifier-1-report.md.
  results:
  - claim: fig1b-metabolic-rate
    agrees: true
    outcome: reproduced
    reason: Means 16.88, 18.93 and 23.88, and +41.5%, are all within tolerance. ANOVA p = 0.0375; Tukey control
f5a021a Agent run on jager-2018: verifier-1 (success)
```

**Agent calls Bash**

```bash
cd  sed -n '/id: tpehgdb-outperforms/,$p' claims/jager-2018.yaml | head -50
```

```
- id: tpehgdb-outperforms
  statement: On all TPEHG DB records the proposed method gives a classification performance
    comparable to and slightly higher than other published methods, and 100% accuracy on early
    records.
  source: Discussion, Classification performance of the proposed method with respect to entire
    EHG records, paragraph 1; Table 11
  quote: the proposed method yielded the classification accuracy of 100% for early records, and
    quite comparable and slightly higher classification performance, CA = 96.33%, AUC = 99.44%, for
    all records of the TPEHG DB ( Table 11 ).
  data: elsewhere
  where: PhysioNet tpehgdb, doi:10.13026/C2FW2V
  depends_on:
  - tpehgdb-table10-classification
  criterion: Judged against the published values the paper lists in Table 11 (best for all
    records, CA 96.25% for Acharya et al. with 10 folds, AUC 99% for Ahmed et al.; best for early
    records, CA 97% for Smrdel et al. and 96.5% for Ahmed et al.). Reproduced when the 10-fold
    CA and AUC for all records from tpehgdb-table10-classification exceed 96.25% and 99%, and the
    early-record CA exceeds 97%. Other methods are not rerun.
checks:
- date: '2026-12-03'
[... 30 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python -c "import yaml; print(yaml.__version__)"; head -c 0 /dev/null; grep -n "ruamel" tools/*.py | head -3
```

```
6.0.4
```

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/rec.py <<'PYEOF'
import yaml
p = "attempts/jager-2018-01.yaml"
d = yaml.safe_load(open(p))
O = {o["claim"]: o for o in d["outcomes"]}

O1_DEV = ("The paper gives the sample entropy tolerance as r = 0.15 (Methods, Sample entropy, \"m = 3 and r = 0.15 ... "
          "adopted from the previous study\") without saying what it is relative to (O1). Three readings were run; "
          "r = 0.15 mV gives 0 for every interval. The outcome rests on r = 0.15 in the units the values are stored in "
          "(0.15/819 mV for pregnant, 0.15/13107 mV for non-pregnant records), an assumption; it is the paper's literal "
          "statement, and with it the paper's own Table 6 subsets give the accuracies of Table 7. Results under r = 0.15 "
          "times the segment's SD are shown beside it.")
UNDEF_DEV = ("Undefined sample entropies (no match of length m + 1; under the digital-units reading only in non-pregnant "
             "intervals here and in 21 term records of the TPEHG DB) are set to the largest finite value of the feature "
             "for the same signal, an assumption: the paper does not say how they were treated and keeps every interval "
             "and record. Round 1 set them to ln(K (K - 1) / 2), about 14 per interval and 20 per record, far outside "
             "the feature's range; that treatment, and leaving the values out, are shown as variants.")
MV_DEV = ("Because the digital-units reading gives the non-pregnant records a tolerance 16 times smaller in mV (their "
          "stored gain is 13107 per mV against 819), the claim is also run with one tolerance in mV for every record, "
          "0.15/819 mV, as a variant.")

def dev_replace(o, old_start, new):
    o["deviations"] = [new if x.startswith(old_start) else x for x in o.get("deviations", [])]

# fig7
O["fig7-b1-peak-frequency"]["notes"] += (" In 13 of the 123 values the maximum within B1 is at the band edge, not a local "
    "maximum inside the band; with the highest local maximum inside B1 instead, the range is 1.059 to 1.444 Hz (10th to "
    "90th percentile) and 1.014 to 1.985 Hz overall, 15 values below 1.08 Hz, which does not reproduce the claim either.")
# harmonics
O["harmonics-b2-b3"]["notes"] += " 44 of 84 is one interval above half."
# fig16
o = O["fig16-se-b1-toco"]
o["notes"] = ("Digital-units reading, (ii) and (iii) hold: non-pregnant TOCO median 1.230 above pregnant TOCO medians "
    "(0.286 to 0.314), and TOCO below S1, S2 and S3 in every pregnant group. (i) fails: the sample entropy is undefined in "
    "39, 20 and 26 of the 53 non-pregnant intervals of S1, S2 and S3, and the non-pregnant EHG medians are above TOCO under "
    "each treatment of these values (2.197, 2.197 and 3.135 with the largest finite value; 13.863, 2.197 and 3.135 with "
    "ln(K(K-1)/2); 1.538, 1.504 and 1.723 left out). With one tolerance in mV for every record (0.15/819 mV) no value is "
    "undefined and (i) and (ii) fail, the non-pregnant TOCO median (0.260) being the lowest of all groups. With r = 0.15 SD, "
    "(i) and (ii) hold (TOCO 0.689 against EHG at most 0.498) and (iii) holds in one group of four, which would be "
    "partially reproduced. With r = 0.15 mV every value is 0.")
dev_replace(o, "Undefined sample entropies", UNDEF_DEV)
o["deviations"].append(MV_DEV)
# table4
o = O["table4-s2-se-b2-most-selected"]
o["notes"] = ("Digital-units reading, claim's seed: S2 SE in B2 selected in 7 of 8 tasks, first or second in 2 (4 needed); "
    "S2 SE in B3 selected in 8 and first or second in 5, so S2 SE in B2 is not the most often selected. Other four seeds: "
    "S2 SE in B2 selected in 8 and tied with S2 SE in B3 as most often selected, first or second in 2 or 3, which is "
    "partially reproduced. With r = 0.15 SD it is selected in 6 to 8 tasks and never first or second; under the claim's "
    "seed it ties as most often selected (7, with S2 MF in B3), which would be partially reproduced. These tasks use "
    "pregnant intervals only, where no sample entropy is undefined and all records share one gain.")
# table5ab
o = O["table5ab-preterm-term-classification"]
o["outcome"] = "reproduced"
o["assumed"] = True
o["seed_sensitive"] = True
o["measured"] = [87.70, 92.64, 90.06, 95.73, 86.04, 89.13, 88.33, 94.30]
o["notes"] = ("Digital units, selection rerun (O9 b): all 8 CA and AUC values within 10% under all five seeds (CA 87.70 to "
    "89.37, 88.36 to 90.31, 86.04 to 88.14 and 87.48 to 89.50 over seeds). Under the claim's seed dummy CA exceeds "
    "contraction CA in both signal pairs (2.36 and 2.30 points; SD over repetitions 0.83 to 1.66). Under the seeds plus "
    "1000, 2000 and 3000 dummy CA is below contraction CA in one pair (by 0.06, 1.01 and 0.57 points), which is partially "
    "reproduced; under the seed plus 4000 both hold. With the Table 4 subsets (O9 a) 5 of 8 values hold (CA 77.20 and 77.83 "
    "for contraction are low). With r = 0.15 SD 3 of 8 (Table 4 subsets) and 5 to 7 of 8 (rerun) hold, so the outcome "
    "rests on the digital-units reading. Round 1 reported at most 4 of 8 values within tolerance; its count added the CA "
    "and AUC checks as numpy booleans, which counted a task once when both held.")
# table5cd
o = O["table5cd-labor-nonlabor-classification"]
o["outcome"] = "reproduced"
o["assumed"] = True
o["measured"] = [87.48, 95.11, 92.37, 97.58, 84.34, 92.09, 86.78, 94.66]
o["notes"] = ("Digital units, Table 4 subsets (O9 a): all 8 values within 10% under all five seeds; S2 and S3 contraction "
    "AUC 95.11 against 87.79 (upper bound 96.57). For S2 and S3 dummy CA exceeds contraction CA by 4.89 points under the "
    "claim's seed and 1.01 to 4.89 over seeds. With the selection rerun (O9 b) 7 of 8 hold (S2 and S3 contraction AUC "
    "99.28). With r = 0.15 SD 6 or 7 of 8 hold under each feature reading and seed, so the outcome rests on the "
    "digital-units reading. Round 1 reported 4 of 8 because of a counting error (see table5ab).")
# table6
o = O["table6-nonpregnant-one-toco-feature"]
o["measured"] = [3, 2, 12, 11]
o["notes"] = ("Digital units, undefined values set to the largest finite value, claim's seed: with S2 and TOCO a single TOCO "
    "sample entropy is kept in three of four tasks, but in B1, and 9 features against term contraction intervals; with "
    "S2 and S3, 3, 2, 12 and 11 features against 6, 3, 5 and 2 (one within one; over seeds the last two range 3 to 12 "
    "and 3 to 11). With undefined values set to ln(K(K-1)/2), 2, 2, 3 and 2, and the single TOCO feature again in B1. "
    "With one tolerance in mV for every record 12 to 17 features, with r = 0.15 SD 9 to 15, in every task. No reading "
    "selects a single TOCO SE in B2 or B3 in any task or seed. Sample entropies are selected in all eight tasks under every "
    "reading.")
dev_replace(o, "Undefined sample entropies", UNDEF_DEV)
o["deviations"].append(MV_DEV)
# table7
o = O["table7-nonpregnant-classification"]
o["measured"] = [99.06, 99.25, 98.90]
o["notes"] = ("Digital units, undefined values set to the largest finite value: all eight CA values at least 98% with the "
    "Table 6 subsets (lowest 98.90%, 98.77% over seeds) and with the rerun (lowest 99.06%, 98.99% over seeds), under all "
    "five seeds. Non-pregnant against preterm contraction, S2 and S3, Table 6 subset, CA 99.06% under every seed and AUC "
    "99.06 to 99.25% (printed 99.06% and 99.78%); 99.06% is 105 of 106 intervals correct in every repetition. The same "
    "with undefined values set to ln(K(K-1)/2). With one tolerance in mV for every record the Table 6 subsets give 54.59% "
    "to 86.26% and the rerun 95.28% to 99.81% (3 or 4 of 8 at least 98%); with r = 0.15 SD 43.52% to 92.86% and 95.94% to "
    "99.94% (three of eight). The near-perfect separation depends on the 16-fold smaller tolerance in mV that the "
    "digital-units reading gives the non-pregnant records, which follows from their stored gain.")
dev_replace(o, "Undefined sample entropies", UNDEF_DEV)
o["deviations"].append(MV_DEV)
# tpehgdb
TDB_O1 = ("Sample entropy under both readings of O1, r = 0.15 in stored units (0.15/13107 mV for every record) and r = 0.15 "
          "SD; the outcome rests on the first, as in the main notebook, an assumption. Round 1 ran only the first.")
o = O["tpehgdb-pa-top-ranked"]
o["outcome"] = "reproduced"
o["notes"] = ("Digital units, undefined values set to the largest finite value: the top-ranked feature is a PA feature in "
    "both tasks under all five seeds (S3 PA in B3, 0.442, early; S1 PA in B2, 0.530, all), and 5 or 6 of the top six for "
    "all records are PA features. The same with r = 0.15 SD (6 of 6) and with the 21 records holding an undefined value "
    "left out (5 or 6). With undefined values set to ln(K(K-1)/2), the round 1 treatment, the top features are the sample "
    "entropies with undefined values and the first PA ranks 3rd to 5th, which is why round 1 found not reproduced. S1 PA "
    "in B2 (all) is 0.484 to 0.532 over seeds against 0.222; S3 PA in B2 (early) 0.163 to 0.190 against 0.083 (O8). "
    "ADASYN gives 140 preterm against 143 term (early) and 267 against 262 (all), where the paper reports 140 and 256.")
o["deviations"] = [TDB_O1, UNDEF_DEV, "ADASYN with five neighbours, before ranking (M6, O5)."]
o = O["tpehgdb-se-most-selected"]
o.pop("seed_sensitive", None)
o["measured"] = [22, 32]
o["notes"] = ("Digital units, undefined values set to the largest finite value: the criterion fails under all five seeds. "
    "Claim's seed, early records: first selected S3 PA in B3 and 2 sample entropies in the top eight; all records: first "
    "S1 PA in B1, 7 sample entropies in the top eight. The first feature is a PA feature for early records under four "
    "seeds and for all records under four. With r = 0.15 SD and with undefined values set to ln(K(K-1)/2), both tasks hold "
    "only under the seed plus 3000. Features kept 22 (early) and 32 (all; 33 under the other seeds), against 22 and 32. "
    "Sample entropies and median frequencies are kept about equally often (8 and 8; 12 and 11 or 12).")
o["deviations"] = [TDB_O1, UNDEF_DEV, "ADASYN with five neighbours before selection (M6, O5)."]
o = O["tpehgdb-table10-classification"]
o["measured"] = [99.96, 100.0, 100.0, 100.0, 93.76, 98.96, 94.16, 99.09]
o["notes"] = ("ADASYN before cross-validation, paper's features, digital units: early CA 99.96% and 100.00% (5- and "
    "10-fold), AUC 100%; all records CA 93.76% and 94.16%, AUC 98.96% and 99.09%. All eight values within tolerance under "
    "both feature readings, all five seeds and all three sample entropy readings (all records CA 93.76 to 96.09%). With "
    "ADASYN on the training folds only, Se 0% and AUC 47.5 to 50.0% in both tasks. Diagnostics: in the early task the "
    "preterm covariance of each training fold is singular (17 or 18 real preterm records in 22 features) and held-out "
    "preterm records lie 3% to 14% off the span of the training preterm records, so their preterm density vanishes; for "
    "all records the covariance is near singular (smallest to largest eigenvalue 2e-8 to 2e-7) and the posteriors of "
    "held-out records of both classes underflow, giving AUC about 50%. The result before cross-validation depends on "
    "synthetic records built from the test records.")
o["deviations"] = [TDB_O1, UNDEF_DEV] + [x for x in o["deviations"] if not x.startswith("Sample entropy with")]
o = O["tpehgdb-outperforms"]
o["measured"] = [94.16, 99.09, 100.0]
o["notes"] = ("All records, 10-fold: CA 94.16% and AUC 99.09% under the claim's seed; CA is below 96.25% under every seed, "
    "feature reading and sample entropy reading (at most 96.09%). Early records CA 100.00%, above 97%.")

# findings
F = d["findings"]
F[2]["statement"] = ("The sample entropy tolerance is given as r = 0.15 without saying whether it is in mV, in the stored "
    "digital units, or relative to the segment's standard deviation. In the deposited files the non-pregnant records have a "
    "gain of 13107 per mV and the pregnant ones 819 per mV. With r = 0.15 digital units the paper's Table 6 subsets give "
    "the accuracies of Table 7 (99.06% where it prints 99.06%, 100% with one TOCO sample entropy), but the tolerance in mV "
    "is then 16 times smaller for the non-pregnant records, whose band-limited amplitudes are of the same order; with one "
    "tolerance in mV for every record (0.15/819 mV) the same subsets give 54.59% to 86.26%, and with r = 0.15 SD 43.52% to "
    "92.86%. Question for the authors: which units did the sample entropy use, and were the non-pregnant records "
    "processed at the gain of the deposited files?")
F[3]["statement"] = ("SMOTE and ADASYN were applied to the whole set before ranking and cross-validation, as the balanced "
    "counts the paper reports imply, so synthetic records built from a test record are in its training folds. On the TPEHG "
    "DB the early-record accuracy of about 100% holds this way, and with ADASYN on the training folds only QDA recognises no "
    "preterm record (Se 0%): the 17 or 18 real early preterm records of a training fold give a singular covariance in 22 "
    "features, and held-out preterm records lie off their span. Question for the authors: were the classifiers evaluated "
    "with balancing inside the training folds?")
F.append({"kind": "methods_unavailable", "about": "paper",
    "statement": ("The paper does not say how undefined sample entropies (no matching template pair of length m + 1) were "
    "treated. With r = 0.15 in stored units they occur in most non-pregnant EHG intervals of the TPEHGT DS and in 21 term "
    "records of the TPEHG DB, and the treatment decides the TPEHG DB ranking of Table 8: with the value ln(K (K - 1) / 2) "
    "the sample entropies rank first, with the largest finite value of the feature, or with those records left out, the PA "
    "features do, as the paper reports. Question for the authors: how were undefined sample entropies handled?")})

V = [
 ("tpehgt-composition", True, "partially_reproduced", "Cell 19: 15 of 16 values hold. All counts and week means match exactly. The mean length of non-pregnant intervals is 102.2 s against 92 ± 9.2 s.", "No change. The verifier could not check which annotation set the paper's 92 s came from (report, C), and neither can this attempt; the difference stays recorded as finding 2."),
 ("labor-split-counts", True, "reproduced", "Cell 21: the \"at most 3 weeks\" boundary gives 35/12/41/12 exactly.", "No change."),
 ("fig5-6-example-spectrograms", True, "reproduced", "Cell 24: t011 is higher than p006 for S3 and TOCO on both measures and both filter orders (ratios 2.99 to 37).", "No change."),
 ("fig7-b1-peak-frequency", True, "not_reproduced", "Cell 27: reading (a) gives 1.014 to 1.439 Hz and reading (b) 1.000 to 1.871 Hz. Neither lies within 1.08 to 1.65 Hz. In 24 of 123 values the B1 peak is the lower band edge, the tail of B0 and not a component; the criterion admits these points, a weakness of the criterion that the notebook applies correctly (problem 7).", "Added the output the verifier asked for: the highest local maximum strictly inside B1. 13 of 123 maxima are at a band edge; without them the range is 1.059 to 1.444 Hz (10th to 90th percentile), still outside 1.08 to 1.65 Hz, so the outcome stands."),
 ("harmonics-b2-b3", True, "reproduced", "Cell 29: both harmonics match in 44 of 84 intervals (0.524), against 0.29 in the preterm reference. This is one interval above the threshold.", "No change; the notes now say that 44 of 84 is one interval above half."),
 ("table1-contraction-pa-b1", True, "not_reproduced", "Cell 31: at most 5 of 16 values within tolerance under any reading, and the group order fails in every reading.", "No change."),
 ("table1-dummy-pa-b1", True, "not_reproduced", "Cell 33: at most 8 of 16 within tolerance (order 2), and the group order fails.", "No change."),
 ("table1-ratio-toco-s2", True, "not_reproduced", "Cell 36: TOCO>S2 order holds in 1 of 4 cases (main reading) and 3 of 4 (order 2). Values within tolerance: 1 of 8 (main).", "No change."),
 ("fig13-dummy-above-contraction", True, "partially_reproduced", "Cell 38: 11 of 12 EHG pairs hold in every reading; S2 preterm labor fails (0.88). The TOCO ratios fit the range except preterm nonlabor in the main reading (0.576).", "No change."),
 ("fig13-s1-strongest-dummy", True, "reproduced", "Cell 40: S1 is highest in 4 of 4 groups in every reading.", "No change."),
 ("term-above-preterm-pa-b1", True, "partially_reproduced", "Cell 42: at the claim's seed 4 of 6 cases hold (S2 and S3 contraction p = 0.011). The other seeds give 6 of 6. Contraction p of 0.008 to 0.011 sits far from the printed ≤1e-3.", "No change; the outcome was already marked seed sensitive and the notes give the p-values over seeds and the printed ones."),
 ("fig13-term-labor-drop", True, "reproduced", "Cell 44: all four TOCO conditions hold in every reading.", "No change."),
 ("fig15-nonpregnant-like-preterm", True, "partially_reproduced", "Cell 46: 3 of 4 signals under every reading; TOCO is closer to term.", "No change."),
 ("fig15-dummy-more-separable", True, "partially_reproduced", "Cell 48: dummy is higher for S2, S3 and TOCO and not for S1 (0.109 against 0.474), at all 5 seeds. All six values are about 3 to 4 times the printed ones. The formula in bhattacharyya matches the Gaussian Bhattacharyya distance, so the paper's scale is some other quantity (O8); rankings are unaffected (problem 8).", "No change. The formula of the criterion is asked of the paper's authors (finding 5)."),
 ("fig16-se-b1-toco", False, "partially_reproduced", "Cell 50: under O1a, (i) and (ii) hold and (iii) fails in 3 of 4 groups. The digital reading fails (i), and the mV reading is degenerate.", "Outcome kept as not reproduced, and the disagreement recorded. All sample entropy outcomes rest on one reading, r = 0.15 in stored units, the paper's literal statement, under which the verifier also judged table5 and table7; under it (i) fails with every treatment of undefined values. Added the reading with one tolerance in mV for every record (problem 2), under which (i) and (ii) both fail, and the treatments of undefined values (problem 3). The result under O1a stays in the notes as partially reproduced."),
 ("table2-pa-top-ranked", True, "reproduced", "Cell 52: the top three features are PA in 4 of 4 rankings, for every seed and both O1 readings.", "No change."),
 ("table3-pa-b1-classification", True, "not_reproduced", "Cell 54: 10 of 12 CA within tolerance (both S2+TOCO contraction CAs are out). The all-contraction AUC is 62.9 against 76.8. The all-interval ordering is reversed at every seed.", "No change."),
 ("table4-s2-se-b2-most-selected", False, "partially_reproduced", "Cell 58: at the claim's seed under O1a, S2 SE_B2 is selected in 7 of 8 tasks but only ties for most often selected, and it is never 1st or 2nd. The digital reading fails at the claim's seed (S2 SE_B3 8 against 7). It rests on a tie (problem 9).", "Outcome kept as not reproduced under the digital-units reading, on which all sample entropy outcomes rest (the verifier judged table5 under the same reading), and the disagreement recorded. These tasks use pregnant intervals only, so problems 2 and 3 do not bear on them. The notes give the O1a result, which would be partially reproduced, and the tie."),
 ("table5ab-preterm-term-classification", False, "reproduced", "Recomputed from cell 63 (judge5 adds two numpy bools, so values within can never exceed 4; problem 1). Digital reading with the selection rerun at the claim's seed: all 8 CA and AUC values within tolerance. Dummy minus contraction CA is +2.36 and +2.30, but the sign flips in one variant at 3 of the other 4 seeds.", "Fixed judge5, which now counts CA and AUC hits apart (8 of 8 under the digital reading with the rerun, at all five seeds). Outcome changed from not reproduced to reproduced, marked seed sensitive (partially reproduced under the seeds plus 1000, 2000 and 3000) and resting on the digital-units reading."),
 ("table5cd-labor-nonlabor-classification", False, "reproduced", "Recomputed from cell 65. Digital reading with the paper's subsets: 8 of 8 values within tolerance at all 5 seeds, and S2+S3 dummy CA is above contraction CA at all seeds. O1a fails (contraction S2+S3 AUC ≈ 97 > 96.57).", "Fixed judge5 (problem 1). Outcome changed from not reproduced to reproduced, resting on the digital-units reading."),
 ("table6-nonpregnant-one-toco-feature", True, "not_reproduced", "Cell 60: no task selects a single TOCO SE in B2 or B3 under either reading. Under the digital reading, 3 of 4 tasks select a single feature, but it is TOCO SE_B1. S2+S3 counts are within tolerance in at most 2 of 4. The S2+S3 non-pregnant selections are driven by the filled undefined values, though table6 fails on its S2+TOCO part regardless (problem 3).", "No change of outcome. Added the reading with one tolerance in mV for every record and the revised treatment of undefined values (largest finite value, with ln(K(K-1)/2) as a variant); no reading selects a single TOCO SE in B2 or B3."),
 ("table7-nonpregnant-classification", True, "reproduced", "Cell 67: under the digital reading, 8 of 8 CA ≥ 98 for both feature sources at every seed. The paper's subset gives np-p contraction S2+S3 CA 99.06, matching the paper exactly. The near-perfect separation follows from the storage gain, not the physiology; the exact 99.06% match suggests the paper had the same artefact, so table7 counts as reproduced. The notebook does not say this (problem 2).", "Outcome kept. Added the reading with one tolerance in mV for every record (0.15/819 mV), which gives 54.59% to 86.26% with the Table 6 subsets, and the notebook, the notes and finding 3 now say that the separation follows from the stored gain. Also noted that 99.06% is 105 of 106 intervals, a value any classifier that misses one interval gives."),
 ("tpehgdb-pa-top-ranked", True, "not_reproduced", "tpehgdb notebook, cell 9: the first feature is an SE at every seed (first PA at rank 3 to 5). The undefined sample entropies are filled with ln(K(K−1)/2), about 20.3 per whole record, the author's own assumption and not a standard choice; the top features are exactly the columns with filled values, so the SE-first rankings are probably an imputation artefact (problem 3).", "Outcome changed to reproduced. The output the verifier asked for confirms problem 3: with the undefined values left out, set to the feature's largest finite value, or with r = 0.15 SD (no undefined values), the first feature is a PA feature in both tasks and 5 or 6 of the top six are PA, at every seed. The ln(K(K-1)/2) fill was replaced by the largest finite value as the assumption, and kept as a variant; a methods_unavailable finding asks the authors."),
 ("tpehgdb-se-most-selected", True, "not_reproduced", "tpehgdb notebook, cell 11: at the claim's seed the early task has 2 SE in the top 8 (needs 4). Both tasks hold only at offset 3000. O1 changes the SE features that decide it, and O1a was skipped on runtime grounds (problem 4).", "No change of outcome. Ran O1a on all 300 records (a faster exact pair count, checked against the original). Under the revised treatment both tasks fail at every seed; under O1a and under the round 1 fill both hold only at the seed plus 3000. The outcome is no longer seed sensitive under the adopted reading."),
 ("tpehgdb-table10-classification", True, "reproduced", "tpehgdb notebook, cell 13: every setting is within tolerance at every seed (early 99.3 to 100% CA, all records 94.4 to 95.7% CA, AUC 98.8 to 99.3%). The inside-fold variant gives Se 0 and AUC exactly 50.00, which points to a degenerate QDA, so the variant does not test what it claims to (problem 6).", "No change of outcome; it holds under all three sample entropy readings. Added the QDA diagnostics the verifier asked for: the training-fold preterm covariance is singular for early records and held-out preterm records lie off its span, and for all records it is near singular and posteriors underflow. The notes and finding 4 now describe the variant as showing that QDA with this ridge cannot model the preterm class from the real records alone."),
 ("tpehgdb-outperforms", True, "not_reproduced", "tpehgdb notebook, cell 16: 10-fold CA for all records is 94.60, not above 96.25, at every seed.", "No change; under the revised treatment CA is 94.16 under the claim's seed and at most 96.09 over seeds and readings."),
]
d["verifications"] = [{
    "date": "2026-12-03", "kind": "agent",
    "by": "Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebooks)",
    "reviewed": ("The first executed notebooks with the conclusion cells and the summary removed, the helper module and "
        "the claims file, with the paper's full text. The verifier tested sample_entropy, QDA, the cross-validation error "
        "and the spectrum measures on synthetic inputs and found a counting error in judge5. Its report is "
        "transcripts/jager-2018/verifier-1-report.md. It also noted that the adopted reading was stated inconsistently "
        "(problem 5, fixed in the notebooks) and that SMOTE and selection before cross-validation inflate CA and AUC "
        "(problem 6, finding 4)."),
    "results": [dict(claim=c, agrees=a, outcome=oc, reason=r, response=resp) for c, a, oc, r, resp in V]}]
yaml.safe_dump(d, open(p, "w"), sort_keys=False, allow_unicode=True, width=120)
PYEOF
python $TMPDIR/rec.py && git diff --stat attempts/
```

```
attempts/jager-2018-01.yaml | 672 ++++++++++++++++++++++++++++++--------------
 1 file changed, 459 insertions(+), 213 deletions(-)
```

**Agent calls Bash**

```bash
cd  ls tools; python tools/entry.py check entries/jager-2018 2>&1 | tail -15
```

```
__pycache__
agent_run.py
archive_transcripts.sh
archives
author_notes.py
authors.py
backfill_summaries.py
blind.sh
build_reuse_targets.py
build_site.py
build_targets.py
changed_entries.py
claims_check.py
colab.py
contributors.py
conversion_issue.py
datasets.py
entry.py
flagged.py
get_papers.sh
[... 23 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python - <<'E'
import json, yaml
try:
    import jsonschema
except ImportError:
    print("no jsonschema"); raise SystemExit
s=json.load(open("schemas/attempt.schema.json")); d=yaml.safe_load(open("attempts/jager-2018-01.yaml"))
errs=list(jsonschema.Draft202012Validator(s).iter_errors(d)) if "2020" in s.get("$schema","") else list(jsonschema.Draft7Validator(s).iter_errors(d))
print(len(errs)); [print(e.message[:200], list(e.path)) for e in errs[:10]]
E
grep -n "attempts/\|attempt" tools/entry.py | grep -i "def \|schema" | head
```

```
0
110:def lookup(index: dict, attempt: dict):
```

**Agent calls Bash**

```bash
cd  grep -n "—\|rather" attempts/jager-2018-01.yaml entries/jager-2018/README.md entries/jager-2018/tpehgt.py | head; python - <<'E'
import json
for f in ["entries/jager-2018/reproduce_jager_2018.ipynb","entries/jager-2018/reproduce_jager_2018_tpehgdb.ipynb"]:
    nb=json.load(open(f))
    for i,c in enumerate(nb["cells"]):
        s="".join(c["source"])
        if "—" in s or "rather" in s: print(f,i)
        if c.get("outputs"): print("has outputs", f, i)
E
date -u
```

```
Thu Dec  3 08:04:52 UTC 2026
```

**Agent calls Bash**

```bash
cd  git status --short; rm -rf $TMPDIR/venv
```

```
M attempts/jager-2018-01.yaml
 M entries/jager-2018/README.md
 M entries/jager-2018/entry.yaml
 M entries/jager-2018/reproduce_jager_2018.ipynb
 M entries/jager-2018/reproduce_jager_2018_tpehgdb.ipynb
 M entries/jager-2018/requirements.in
 M entries/jager-2018/requirements.lock.txt
 M entries/jager-2018/tpehgt.py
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
?? scripts
```

**Agent**

I've revised the attempt for round 1. Three outcomes changed, and the entry was re-run with `python tools/entry.py all entries/jager-2018`: both notebooks pass (31 and 28 min), `check` reports 0 errors, and the record validates against the schema. Nothing is committed.

**Outcomes that changed**
- **table5ab-preterm-term-classification**: not reproduced → reproduced. It rests on the stored-units reading of r = 0.15 and depends on the seed: under three of the other four seeds dummy accuracy falls below contraction accuracy in one signal pair, which would be partially reproduced.
- **table5cd-labor-nonlabor-classification**: not reproduced → reproduced, resting on the stored-units reading.
- **tpehgdb-pa-top-ranked**: not reproduced → reproduced. The verifier was right that the round-1 result came from how undefined sample entropies were filled.

**What I corrected or added, by verifier point**
1. **Scoring bug (point 1)**: `judge5` added two numpy booleans, so it could never count more than 4 of 8 values. It now counts CA and AUC separately. That fix is what moves both Table 5 outcomes.
2. **Gain difference (point 2)**: I added a reading with one tolerance in mV for every record (0.15/819 mV) for Fig 16, Table 6 and Table 7. With it, the near-perfect non-pregnant separation of Table 7 disappears (Table 6 subsets give 54.6% to 86.3% accuracy) and the non-pregnant TOCO entropy becomes the lowest of all groups. The notebook, the notes and finding 3 now say the separation comes from the stored gain. I also noted that the matching 99.06% is 105 of 106 intervals, the value any classifier that misses one interval gives.
3. **Filling undefined entropies (point 3)**: the fill ln(K(K−1)/2) is replaced by the largest finite value of the feature, stated as an assumption. The old fill, and leaving those records out, are shown as variants. The notebook prints undefined counts by class and early/later group, as asked. I added a finding asking the authors how undefined values were handled.
4. **TPEHG DB under r = 0.15 SD (point 4)**: now run on all 300 records. This needed a faster exact pair count, which adds `numba` to the requirements; a notebook cell checks that it gives the same values as the original.
5. **Inconsistent statement of the adopted reading (point 5)**: fixed in both notebooks.
6. **Balancing inside the folds (point 6)**: added QDA diagnostics. For early records the preterm covariance of each training fold is singular and held-out preterm records lie off its span; for all records it is nearly singular and the posteriors underflow. That is why sensitivity is 0%.
7. **Fig 7 edge peaks (point 7)**: added a variant using only true peaks inside B1. It still gives 1.059 to 1.444 Hz, so the outcome stands.
- I also added retries on PhysioNet errors, after transient 502 responses during development.
- The round is recorded under `verifications`, with the verifier's reasons in its own words and my response for each claim.

**Disagreements I kept**
- **fig16-se-b1-toco** stays not reproduced.
- **table4-s2-se-b2-most-selected** stays not reproduced. The verifier would give both partially reproduced, using the r = 0.15 SD reading. I kept every sample-entropy outcome on the stored-units reading, the one the verifier itself used for Tables 5 and 7, and recorded the disagreement. The SD-reading results are in the notes.

**Not done**
- The verifier reported no place where the claims file misreads the paper; point 7 is a weakness of the criterion, not a misreading. So nothing was added to `questions/jager-2018.yaml`.
- The 102 s against 92 s non-pregnant interval length stays a recorded finding. Neither the verifier nor I could tell which annotation set the paper's figure came from.

## End of run

72 turns, 137 minutes, $8.71 at API prices, result: success.
