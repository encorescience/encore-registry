# bellet-2021 · author-revise-1 · run 51009823023

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/bellet-2021/verifier-1-report.md; ls -R entries/bellet-2021 paper questions | head -80; ls transcripts/bellet-2021
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md"
}
```

```
1	# Protocol for an attempt
2	
3	Version: `pilot-20`. Record this version in the attempt's provenance.
4	
5	This is what agents, or people, do to attempt a target and deposit the
6	result. A target is a dataset in a public archive and a paper it names. How
7	each archive's datasets are named, versioned and read is in
8	[archives.md](archives.md); the examples here are from DANDI, the first. It is written from the pilot attempts
9	([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.
10	
11	An attempt has three roles, each a separate run with a separate context:
12	
13	- The **reader** reads the paper and writes the claims file: every finding,
14	  and how each is to be tested, taken from the paper. A second reader checks
15	  it against the paper. Readers never see the dataset's data.
16	- The **author** tests the claims on the dataset. It reads the paper to
17	  understand the claims, but the claims file binds it: it cannot change a
18	  claim's statement, expected values or criterion. A method detail the file
19	  lacks it takes from the paper, citing the passage, and it asks a reader
20	  only when it believes the file misreads the paper.
[... 800 more lines not kept]
```

```
Tue Dec 22 08:36:36 UTC 2026
## A. Outcomes

The claims file has 38 claims. My outcomes are 28 reproduced, 6 partially reproduced, 1 not reproduced and 3 blocked. "Seeds n/5" is the number of the five seeds that gave the outcome in the table.

| Claim | Outcome | Reason |
|---|---|---|
| tables2-trial-counts | reproduced | 16/16 session totals and 128/128 cells equal Table S2 without habituation (cell 15). |
| fig2d-selectivity-types | partially_reproduced | Holm-Sidak gives 25.3 / 5.6 / 36.8 / 32.4% against 28 / 4 / 33 / 35, so 2 of 4 are within tolerance. BH gives 0 of 4 (cell 18). |
| fig2-selectivity-variables | reproduced | The required order holds under both corrections. Under Holm-Sidak, local x global and stimulus alone are outside tolerance; these are listed only (cell 20). |
| figs2-informative-channels | not_reproduced | At best 2 of 6 named channels rank first; at least 3 are needed for partial (cell 54). |
| fig3af-stimulus-identity | partially_reproduced | Items 1–3 peak at 0.93–0.97. The last item peaks at 0.830 in A, below the 0.9 bound, and 0.866 in H. On xY trials alone it reaches 0.716 and 0.822. The first 1–2 bins after the last onset are not significant. Only the xx\|xx variant V3 passes (cell 23). |
| fig3bg-serial-position | reproduced | xx trials give 0.70/0.41/0.34/0.51 in A and 0.64/0.32/0.30/0.43 in H, against chance 0.25, which matches the claims file. Variant V4 drops item 4 in A to 0.240 (cell 32). |
| fig3bg-first-item-reactivation | reproduced | Differences are +0.23 to +0.34, positive in every session (cell 34). |
| figs3-last-item-incomplete-trials | reproduced | Holds for all stop positions in both monkeys under reading (a). Reading (b) fails in H for all three (cell 36). |
| fig3ch-global-context | reproduced | 4/4 bins before onset and 72/72 bins from 0 to 1.8 s are significant in both monkeys (cell 25). |
| tables3-s4-context-channels | reproduced | Holm-Sidak on test trials puts 8 of 8 counts within tolerance; BH puts 0 of 8 (c
[... 183 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/bellet-2021-01.yaml; cat questions/bellet-2021.yaml; ls executed/bellet-2021 executed/bellet-2021/*; cat entries/bellet-2021/entry.yaml entries/bellet-2021/README.md; nproc; free -g
```

```
<persisted-output>
Output too large (45.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5a20057a-2c45-4880-bd92-6b05677a6d79/tool-results/b2h5i6xto.txt

Preview (first 2KB):
schema_version: 3
id: bellet-2021-01
datasets:
- archive: ebrains
  id: cj9n-6cz
  version: v1
  doi: 10.25493/CJ9N-6CZ
  relation: primary
paper: doi:10.1101/2021.10.04.463064
date: '2026-12-22'
entry: bellet-2021
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 35 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/bellet-2021; wc -l *.py; cat localglobal.py claims_more.py
```

```
<persisted-output>
Output too large (33.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5a20057a-2c45-4880-bd92-6b05677a6d79/tool-results/b8yyn762o.txt

Preview (first 2KB):
  306 claims_more.py
  579 claims_mua.py
  254 control.py
  406 localglobal.py
 1545 total
"""Loading and measures for Bellet et al. (2024) on EBRAINS CJ9N-6CZ (visual local-global paradigm).

Where each parameter comes from is said where it is used. "Methods" is the STAR Methods of the paper
(Cell Reports 43, 113952), "code" is github.com/mebellet/PFCSequenceModels at tag v1.2, M1 to M5,
O1 to O6 and V1 to V6 are the numbered items in the header of claims/bellet-2021.yaml.

Time is in seconds from the onset of the first item; the last item starts at 1.8 s. A bin is named
by its end, as in the code's figures (M1).
"""
import io
import pickle
[... 38 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/bellet-2021; cat claims_mua.py control.py; tail -120 ../../transcripts/bellet-2021/author-report.md; ls ../../attempts | head -30; grep -ln "verifications" ../../attempts/*.yaml | head -5
```

```
<persisted-output>
Output too large (47.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5a20057a-2c45-4880-bd92-6b05677a6d79/tool-results/bjgora87h.txt

Preview (first 2KB):
/bin/bash: line 1: cd: entries/bellet-2021: No such file or directory
"""One function per claim on the multi-unit data. Each takes the two prepared monkeys and a seed and
returns (outcome, lines to print, measured values). The criteria are those of claims/bellet-2021.yaml;
the outcome is computed by its rule, so that it can be computed again under other seeds."""
import numpy as np
from scipy import stats
from scipy.stats import linregress, ttest_ind, ttest_rel
from sklearn.linear_model import LogisticRegression
from statsmodels.stats.multitest import multipletests

import localglobal as lg
from localglobal import LAST, SOA, Curve, auroc, fmt, sign

R, P, N = "reproduced", "partially_reproduced", "not_reproduced"
CORR = {"BH": "fdr_bh", "Holm-Sidak": "hs"}  # O1: the Methods cite the first, the code runs the second

[... 31 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "entries/bellet-2021/localglobal.py"
}
```

```
1	"""Loading and measures for Bellet et al. (2024) on EBRAINS CJ9N-6CZ (visual local-global paradigm).
2	
3	Where each parameter comes from is said where it is used. "Methods" is the STAR Methods of the paper
4	(Cell Reports 43, 113952), "code" is github.com/mebellet/PFCSequenceModels at tag v1.2, M1 to M5,
5	O1 to O6 and V1 to V6 are the numbered items in the header of claims/bellet-2021.yaml.
6	
7	Time is in seconds from the onset of the first item; the last item starts at 1.8 s. A bin is named
8	by its end, as in the code's figures (M1).
9	"""
10	import io
11	import pickle
12	import zlib
13	
14	import fsspec
15	import numpy as np
16	import pandas as pd
17	from scipy.ndimage import convolve1d, label
18	from scipy.stats import rankdata
19	from sklearn.linear_model import LogisticRegression
20	
[... 387 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "entries/bellet-2021/claims_more.py"
}
```

```
1	"""Claims on the serial position decoder, the participation ratio and the isolated neurons, with the
2	criteria of claims/bellet-2021.yaml. Same form as claims_mua.py."""
3	import numpy as np
4	import pandas as pd
5	from joblib import Parallel, delayed
6	from scipy.stats import f as fdist
7	from scipy.stats import ttest_rel
8	from sklearn.linear_model import LogisticRegression
9	
10	import localglobal as lg
11	from claims_mua import CORR, N, P, R, channel_tests, correct, verdict
12	from localglobal import LAST, SOA, sign
13	
14	
15	# ---------------------------------------------------------------- serial position
16	def _fit_position(X4):
17	    """X4: trials x channels x 4 items. Multinomial, L2 with C = 1, no intercept (O6)."""
18	    n = len(X4)
19	    return LogisticRegression(fit_intercept=False, max_iter=1000).fit(
20	        np.moveaxis(X4, 2, 1).reshape(n * 4, -1), np.tile(np.arange(4), n)).coef_
[... 287 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "entries/bellet-2021/claims_mua.py"
}
```

```
1	"""One function per claim on the multi-unit data. Each takes the two prepared monkeys and a seed and
2	returns (outcome, lines to print, measured values). The criteria are those of claims/bellet-2021.yaml;
3	the outcome is computed by its rule, so that it can be computed again under other seeds."""
4	import numpy as np
5	from scipy import stats
6	from scipy.stats import linregress, ttest_ind, ttest_rel
7	from sklearn.linear_model import LogisticRegression
8	from statsmodels.stats.multitest import multipletests
9	
10	import localglobal as lg
11	from localglobal import LAST, SOA, Curve, auroc, fmt, sign
12	
13	R, P, N = "reproduced", "partially_reproduced", "not_reproduced"
14	CORR = {"BH": "fdr_bh", "Holm-Sidak": "hs"}  # O1: the Methods cite the first, the code runs the second
15	
16	
17	def correct(p, how):
18	    return multipletests(p, method=CORR[how])[1]
19	
20	
[... 560 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "entries/bellet-2021/control.py"
}
```

**Agent calls Read**

```json
{
 "file_path": "attempts/bellet-2021-01.yaml"
}
```

```
1	"""Loading and decoders for the control experiment of Bellet et al. (2024), Figshare 24311929 v1.
2	
3	Follows "Decoding of deviance or change in control data" of the Methods and Figure 6.ipynb of
4	github.com/mebellet/PFCSequenceModels at tag v1.2 ("code" below).
5	"""
6	import io
7	import re
8	import struct
9	import zipfile
10	import zlib
11	from concurrent.futures import ThreadPoolExecutor
12	
13	import fsspec
14	import h5py
15	import numpy as np
16	import pandas as pd
17	import scipy.io as sio
18	from joblib import Parallel, delayed
19	from scipy.stats import ttest_ind
20	from sklearn.linear_model import LogisticRegression
[... 235 more lines not kept]
```

```
1	schema_version: 3
2	id: bellet-2021-01
3	datasets:
4	- archive: ebrains
5	  id: cj9n-6cz
6	  version: v1
7	  doi: 10.25493/CJ9N-6CZ
8	  relation: primary
9	paper: doi:10.1101/2021.10.04.463064
10	date: '2026-12-22'
11	entry: bellet-2021
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 603 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat questions/bellet-2021.yaml; ls -la executed/bellet-2021 executed/bellet-2021/*; cat entries/bellet-2021/entry.yaml entries/bellet-2021/README.md; nproc; free -g; git status --short | head
```

```
# Questions from attempt bellet-2021-01 (author, 2026-12-22) about the claims file
# claims/bellet-2021.yaml. The attempt applied the criterion as written.
dataset: ebrains:cj9n-6cz
paper: doi:10.1101/2021.10.04.463064
questions:
- claim: tables2-trial-counts
  asked: '2026-12-22'
  question: The criterion counts habituation trials, because the counts of frequent trials in Table S2
    exceed the 120 that a block has after habituation. Blocks can be longer than 200 completed trials,
    so the counts do not show that habituation is included. Should the criterion compare the table with
    the completed trials after the first 50 of each block? The header's O2 rests on the same reading,
    that the N of Tables S3 and S4 add up to totals with habituation included.
  passage: Table S2 legend, "N represents number of completed trials in each recording session. ... For
    regression analysis, the total N was divided into 10 folds and folds were balanced so that the trial
    number was the same for all trial types." The regression uses test trials only (Results, vlPFC ensembles
    form a rich representation of visual sequences, paragraph 1).
  why: With habituation none of the 16 session totals matches and the claim is not reproduced. Without
    it all 16 match exactly and the claim would be reproduced.
  answered: '2026-12-22'
  answer: >-
[... 139 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dump.py <<'E'
import json,sys
nb=json.load(open(sys.argv[1])); a,b=int(sys.argv[2]),int(sys.argv[3])
for i,c in enumerate(nb['cells']):
    if a<=i<b:
        print(f"=== {i} {c['cell_type']} {c.get('id')} {c['metadata'].get('tags')}")
        print(''.join(c['source']))
        for o in c.get('outputs',[]):
            t=''.join(o.get('text',[]) or o.get('data',{}).get('text/plain',[]))
            print('--- out'); print(t[:6000])
E
python3 $TMPDIR/dump.py executed/bellet-2021/reproduce_bellet_2021.ipynb 0 38 > $TMPDIR/a.txt; python3 $TMPDIR/dump.py executed/bellet-2021/reproduce_bellet_2021.ipynb 38 200 > $TMPDIR/b.txt;python3 $TMPDIR/dump.py executed/bellet-2021/control_experiment.ipynb 0 200 > $TMPDIR/c.txt; wc $TMPDIR/?.txt; echo $TMPDIR
```

```
663   7327  47701 /tmp/claude-1001/a.txt
   865  10426  64858 /tmp/claude-1001/b.txt
   291   2488  16740 /tmp/claude-1001/c.txt
  1819  20241 129299 total
/tmp/claude-1001
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/a.txt"
}
```

```
1	=== 0 markdown cell-000 None
2	# Reproducing Bellet et al. (2024) from EBRAINS CJ9N-6CZ
3	
4	**Paper.** Bellet ME, Gay M, Bellet J, Jarraya B, Dehaene S, van Kerkoerle T, Panagiotaropoulos TI
5	(2024). Spontaneously emerging internal models of visual sequences combine abstract and
6	event-specific information in the prefrontal cortex. *Cell Reports* 43, 113952. First posted as
7	[bioRxiv 2021.10.04.463064](https://doi.org/10.1101/2021.10.04.463064). The claims file was written
8	from the version of record with its supplement, and the paper's code
9	(github.com/mebellet/PFCSequenceModels, tag v1.2).
10	
11	**Dataset.** [EBRAINS CJ9N-6CZ](https://doi.org/10.25493/CJ9N-6CZ), version v1, read from the EBRAINS
12	data proxy. It is the only version found (its record is titled v1 and no other is registered), and so the one
13	pinned. The paper itself cites a Figshare deposit
14	(10.6084/m9.figshare.24311767.v1), whose four data files have the same names and sizes in bytes.
15	
16	**What it holds.** Multi-unit spike times of 96 prefrontal channels around every stimulus of the
17	local-global experiment, in all 6 sessions of monkey A (A11) and 10 of monkey H (H07), with isolated
18	neurons in separate files. It has no eye position, so three claims are blocked. The control
19	experiment (Figure 6) is on Figshare and is tested in `control_experiment.ipynb`.
20	
[... 644 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/b.txt",
 "limit": 440
}
```

```
1	=== 38 markdown cell-038 None
2	### fig3bg-serial-position
3	
4	> The serial position of an item could be predicted from population activity, best for the first and last items and above chance for positions 2 and 3.
5	
6	*Results, vlPFC ensembles form a rich representation of visual sequences, paragraph 4; Figure 3B and 3G.* Chance is 0.25.
7	=== 39 code cell-039 ['claim:fig3bg-serial-position']
8	r = report("fig3bg-serial-position", more.position, ms)
9	report("fig3bg-serial-position", more.position, ms, "variant V4, all trials and 575 ms per item", (0,), all_trials=True, long_window=True);
10	--- out
11	fig3bg-serial-position | seed 321120507: reproduced
12	  A11 xx trials: probability of the shown position, items 1 to 4: 0.697 (0.64 to 0.76), 0.407 (0.37 to 0.44), 0.344 (0.30 to 0.37), 0.514 (0.47 to 0.54)
13	  A11 xY trials: probability of the shown position, items 1 to 4: 0.701 (0.66 to 0.74), 0.392 (0.35 to 0.43), 0.333 (0.30 to 0.36), 0.369 (0.24 to 0.51)
14	  H07 xx trials: probability of the shown position, items 1 to 4: 0.642 (0.60 to 0.67), 0.319 (0.28 to 0.35), 0.299 (0.26 to 0.36), 0.428 (0.27 to 0.53)
15	  H07 xY trials: probability of the shown position, items 1 to 4: 0.665 (0.64 to 0.70), 0.320 (0.27 to 0.35), 0.295 (0.25 to 0.35), 0.358 (0.13 to 0.59)
16	Outcome under the five seeds: reproduced, reproduced, reproduced, reproduced, reproduced
17	  range of the measured values over the seeds: 0.6958 to 0.6989; 0.4056 to 0.4073; 0.3437 to 0.3455; 0.5138 to 0.5159; 0.641 to 0.642; 0.3167 to 0.3185; 0.2972 to 0.3009; 0.4278 to 0.4288
18	
19	
20	--- out
[... 420 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/b.txt",
 "offset": 441
}
```

```
441	    peak without interactions 0.948, difference -8.6%
442	
443	
444	--- out
445	figs5cd-interactions-main-effects | variant V1, cluster threshold 4 | seed 2793667493: partially_reproduced
446	  A11 local, with interactions: significant above 0.5 -0.040 to -0.040, 0.080 to 1.400 s; peak 0.965 at 0.190 s (sessions 0.94 to 0.99)
447	    peak without interactions 0.986, difference -2.1%
448	  A11 global, with interactions: significant above 0.5 0.140 to 0.280, 0.320 to 0.320, 0.350 to 0.360, 0.470 to 0.770, 0.800 to 0.800, 0.830 to 0.830 s; peak 0.623 at 0.590 s (sessions 0.55 to 0.69)
449	    peak without interactions 0.666, difference -6.4%
450	  A11 stimulus, with interactions: significant above 0.5 0.070 to 0.890, 0.920 to 0.970 s; peak 0.797 at 0.220 s (sessions 0.71 to 0.96)
451	    peak without interactions 0.913, difference -12.8%
452	  H07 local, with interactions: significant above 0.5 0.070 to 1.300, 1.360 to 1.400 s; peak 0.835 at 0.150 s (sessions 0.71 to 0.91)
453	    peak without interactions 0.900, difference -7.2%
454	  H07 global, with interactions: significant above 0.5 0.220 to 0.220, 0.240 to 0.240, 0.300 to 0.390, 0.490 to 0.550, 0.580 to 0.580, 0.650 to 0.660, 0.730 to 0.730, 0.790 to 0.790 s; peak 0.550 at 0.540 s (sessions 0.51 to 0.63)
455	    peak without interactions 0.606, difference -9.2%
456	  H07 stimulus, with interactions: significant above 0.5 0.080 to 0.990, 1.010 to 1.050, 1.080 to 1.080, 1.110 to 1.200, 1.270 to 1.270, 1.360 to 1.400 s; peak 0.794 at 0.170 s (sessions 0.67 to 0.94)
457	    peak without interactions 0.895, difference -11.3%
458	
459	
460	=== 79 markdown cell-079 None
[... 406 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/c.txt"
}
```

```
1	=== 0 markdown cell-000 None
2	# The control experiment of Bellet et al. (2024): deviance or adaptation (Figures 6 and S6)
3	
4	**Paper.** Bellet ME, Gay M, Bellet J, Jarraya B, Dehaene S, van Kerkoerle T, Panagiotaropoulos TI
5	(2024). Spontaneously emerging internal models of visual sequences combine abstract and
6	event-specific information in the prefrontal cortex. *Cell Reports* 43, 113952. First posted as
7	[bioRxiv 2021.10.04.463064](https://doi.org/10.1101/2021.10.04.463064). The claims file was written
8	from the version of record with its supplement, and the paper's code
9	(github.com/mebellet/PFCSequenceModels, tag v1.2).
10	
11	**Data.** These claims do not rest on EBRAINS CJ9N-6CZ. The paper deposited the control experiment (two sessions of
12	monkey A) at Figshare, [10.6084/m9.figshare.24311929.v1](https://doi.org/10.6084/m9.figshare.24311929.v1),
13	the version the paper cites and the only one. It is one archive of 7.3 GB; each file in it is
14	streamed into memory and checked against its checksum, and only spike times are kept.
15	
16	Each claim's random numbers start from the seed `crc32("bellet-2021/<claim>")`; every result that
17	draws random numbers is computed again under that seed plus 1000, 2000, 3000 and 4000.
18	
19	| Claim | Data | Status |
20	|---|---|---|
[... 272 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,140p claims/bellet-2021.yaml; grep -n "^- id\|^  - id" claims/bellet-2021.yaml | head -60
```

```
# Claims for Bellet et al. (2024), Cell Reports 43, 113952, first posted as bioRxiv 2021.10.04.463064,
# "Spontaneously emerging internal models of visual sequences combine abstract and event-specific
# information in the prefrontal cortex".
# Written by an agent (model claude-opus-5-6, Claude Code, runner GitHub Actions), 2026-12-22,
# protocol as stated in docs/protocol.md (Reader).
#
# Text read: paper/10.1101-2021.10.04.463064.txt. Its header calls it a preprint, but the PDF is the
# version of record (Cell Reports 43, 113952, March 26, 2024), with STAR Methods, and the supplement
# (Figures S1 to S6, Tables S1 to S4). The second supplement PDF repeats the article and the
# supplement. Figures 3, 4, 5, 6, S3, S4, S5 and S6 were looked at in the PDF.
#
# Code read: github.com/mebellet/PFCSequenceModels, tag v1.2 (commit a799d3e), which Zenodo record
# 10665315 (the paper's key resources table) archives. One notebook per figure (preprocessing,
# Figure 2, Figure 2_supplement, Figure 3, Figure 3_supplement, Figure 3-supplement2, Figure 4,
# Figure 5, Figure 6). It has no code for the eye movements (Figure S5A,B), the incomplete trials
# (Figure S3), the cross-condition decoder (Figure S4E,F), the local-axis decoding of global
# deviance (Figure S4G,H), spike sorting, or the MUA channel tests of Tables S3 and S4.
# The notebooks keep some printed outputs, for monkey A only.
#
# Data the paper used.
[... 158 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 520,535p claims/bellet-2021.yaml; sed -n 583,667p claims/bellet-2021.yaml; sed -n 735,937p claims/bellet-2021.yaml; sed -n 121,158p claims/bellet-2021.yaml;  sed -n 938,1070p claims/bellet-2021.yaml
```

```
statement: The late response to pure global deviants (rare xx trials) was not encoded in the subspace
    that codes local deviance.
  source: Results, vlPFC ensembles form a rich representation of visual sequences, paragraph 7; Figure
    S4G and S4H, right
  quote: the late global mismatch response was indeed not encoded in the subspace that showed a late
    local mismatch response
  depends_on:
  - fig3di-local-deviance
  - fig3ej-global-deviance
  criterion: A claim of absence, judged on the paper's test. AUROC of rare against frequent xx trials
    from held-out projections on the local axis of the same bin, permutation test M5. "Late" is after
    the first phase the Results define for the global response, from 300 ms in monkey A and 200 ms in
    monkey H to 1.4 s. Reproduced when in neither monkey a significant cluster above 0.5 begins in that
    period; an early cluster in monkey H is described by the legend and does not count. Not reproduced
    when one does. Significant values below 0.5, which the legend reports for monkey A, are given, with
    the AUROC from the global axis as reference.
- id: participation-ratio
  statement: Each population subspace was distributed over most responsive sites, with participation
    ratios of 66% to 74% for stimulus, context, local deviance, global deviance and the four item positions.
  source: Results, vlPFC ensembles form a rich representation of visual sequences, paragraph 8
[... 455 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i "permut\|surrogate\|shuffl\|participation ratio\|images that occurred\|occurr\|habituation" paper/*.txt | cut -c1-600; mkdir -p $TMPDIR/code; cd $TMPDIR/code; curl -sSL -m 120 -o c.tgz https://codeload.github.com/mebellet/PFCSequenceModels/tar.gz/refs/tags/v1.2; ls -la; tar xzf c.tgz && find . | head -40
```

**Agent calls Bash**

```bash
grep -n "verifications" -A70 schemas/*.json schema/* tools/*.py 2>/dev/null | head -150; for f in attempts/*.yaml; do grep -q "^verifications" $f && echo $f; done | tail -3
```

Result: the fetched text is not kept.

```
schemas/attempt.schema.json:400:    "verifications": {
schemas/attempt.schema.json-401-      "type": "array",
schemas/attempt.schema.json-402-      "items": {
schemas/attempt.schema.json-403-        "type": "object",
schemas/attempt.schema.json-404-        "additionalProperties": false,
schemas/attempt.schema.json-405-        "required": [
schemas/attempt.schema.json-406-          "date",
schemas/attempt.schema.json-407-          "kind",
schemas/attempt.schema.json-408-          "by",
schemas/attempt.schema.json-409-          "results"
schemas/attempt.schema.json-410-        ],
schemas/attempt.schema.json-411-        "properties": {
schemas/attempt.schema.json-412-          "date": {
schemas/attempt.schema.json-413-            "type": "string",
schemas/attempt.schema.json-414-            "format": "date"
schemas/attempt.schema.json-415-          },
schemas/attempt.schema.json-416-          "kind": {
schemas/attempt.schema.json-417-            "enum": [
schemas/attempt.schema.json-418-              "agent",
schemas/attempt.schema.json-419-              "person",
[... 133 more lines not kept]
```

**Agent**

The code repo is reachable. Extracting the relevant code: Figure 5 (across sessions), Figure 3_supplement (PR), Figure 4 (slope), Figure 2 (neuron selection), preprocessing.

**Agent calls Bash**

```bash
cat > $TMPDIR/src.py <<'E'
import json,sys
nb=json.load(open(sys.argv[1]))
for i,c in enumerate(nb['cells']):
    print(f"=== {i} {c['cell_type']}")
    print(''.join(c['source']))
    if len(sys.argv)>2:
        for o in c.get('outputs',[]):
            t=''.join(o.get('text',[]) or o.get('data',{}).get('text/plain',[]))
            print('--- out'); print(t[:1500])
E
D=$TMPDIR/code/PFCSequenceModels-1.2
for f in "Figure 5" "Figure 3_supplement" "Figure 4" "Figure 2" "Figure 3" preprocessing "Figure 6"; do python3 -I $TMPDIR/src.py "$D/$f.ipynb" 1 > "$TMPDIR/$(echo $f|tr ' ' _).txt"; done; wc $TMPDIR/*.txt
cat $TMPDIR/Figure_3_supplement.txt
```

**Agent calls Bash**

```bash
cat $TMPDIR/Figure_5.txt
```

**Agent calls Bash**

```bash
cat $TMPDIR/Figure_4.txt | head -420
```

```
1112   3925  50224 /tmp/claude-1001/Figure_2.txt
  1045   3340  39076 /tmp/claude-1001/Figure_3.txt
   304    950   9270 /tmp/claude-1001/Figure_3_supplement.txt
   803   2599  31897 /tmp/claude-1001/Figure_4.txt
   250    787   9527 /tmp/claude-1001/Figure_5.txt
  1510   5036  48484 /tmp/claude-1001/Figure_6.txt
   663   7327  47701 /tmp/claude-1001/a.txt
   865  10426  64858 /tmp/claude-1001/b.txt
   291   2488  16740 /tmp/claude-1001/c.txt
   166    581   5972 /tmp/claude-1001/preprocessing.txt
  7009  37459 323749 total
=== 0 code
# imports
import numpy as np
from matplotlib import pyplot as plt
from scipy import signal
import pandas as pd
from glob import glob as glob
import os
from neo import io
[... 294 more lines not kept]
```

```
=== 0 code
# imports
import numpy as np
from matplotlib import pyplot as plt
from scipy import signal
import pandas as pd
from glob import glob as glob
import os
from neo import io
import seaborn as sb
from sklearn import preprocessing
import matplotlib as mpl
mpl.rcParams['pdf.fonttype'] = 42
mpl.rcParams['ps.fonttype'] = 42
plt.rcParams["font.size"]= 12
plt.rcParams["font.family"] = "Arial"
from skimage.measure import label

def clustertest(true,permutations,thresh):
    nperm = permutations.shape[-1]
[... 229 more lines not kept]
```

```
=== 0 code
# imports
import numpy as np
from matplotlib import pyplot as plt
from scipy import signal
import pandas as pd
from glob import glob as glob
import os
from neo import io
import seaborn as sb
from sklearn import preprocessing
import matplotlib as mpl
mpl.rcParams['pdf.fonttype'] = 42
mpl.rcParams['ps.fonttype'] = 42
plt.rcParams["font.size"]= 12
plt.rcParams["font.family"] = "Arial"
from sklearn.metrics import roc_auc_score

# functions 
from skimage.measure import label
[... 400 more lines not kept]
```

**Agent calls Bash**

```bash
head -330 $TMPDIR/Figure_2.txt; echo; echo PREPROC; cat $TMPDIR/preprocessing.txt
```

```
=== 0 code
# imports
import numpy as np
from matplotlib import pyplot as plt
from scipy import signal
import scipy
import pandas as pd
from glob import glob as glob
import os
from neo import io
import seaborn as sb
import matplotlib as mpl
import h5py
from scipy.stats import ttest_rel
from statsmodels.stats.multitest import multipletests
from statsmodels.formula.api import ols
import statsmodels.api as sm
mpl.rcParams['pdf.fonttype'] = 42
mpl.rcParams['ps.fonttype'] = 42
plt.rcParams["font.size"]= 12
[... 477 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; sed -n 420,803p Figure_4.txt
```

```
sb.despine(trim=True)
plt.tight_layout()
plt.savefig(os.path.join(out_path,'plots','Projections_Late_Global_%s_%s.pdf'%(exp,soa)),bbox_inches='tight')
plt.show()


fig,ax = plt.subplots(2,1,figsize=(3,4),sharex=True)

# plot AUC
m = AUC_glob_block
ax[1].plot(time_bins+binsize,m,'k',linewidth=1)
ymin,ymax = ax[1].get_ylim()
for i in range(4):
    ax[1].fill_between(np.linspace(i*soa/1000,i*soa/1000+soa/1000/2,2),
                        np.ones(2)*ymin,np.ones(2)*ymax,alpha=.05,color='k',linewidth=0)

# stats
p = clustertest(AUC_glob_block,RandAUC_glob_block,threshold)

# stats:
[... 364 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; grep -n "^===" Figure_3.txt | tail -50; grep -n "perm\|Item\|LogisticReg" Figure_3.txt | head -80; sed -n 1690,1735p paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR; grep -n "alt\|isin\|occur\|both" Figure_6.txt | head -60; cd -; grep -n -i "images\b" paper/*.txt | sed -n 1,60p | cut -c1-260; sed -n 1690,1696p paper/*.txt | head -5; grep -n "Figure S4\." -A22 paper/*.txt | head -60
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR; sed -n 75,240p Figure_3.txt; sed -n 287,352p Figure_3.txt
```

```
ntr = len(local)
    loc = local.copy();
    glob = globdev.copy()
    if include_stim:
        stim = stimulus.copy()
        X = np.vstack((loc,glob,stim,np.ones(ntr))).astype(float).T
    else:
        X = np.vstack((loc,glob,np.ones(ntr))).astype(float).T
        
    return X

def designMatrix_first3(blocks,stimulus):
    '''
    design matrix of nsamples x nvariables
    Variables are: Stimulus, Local deviance, Global deviance, Blocktype (xx or xY)'''
    
    ntr = len(blocks)
    context = blocks.copy()
    stim = stimulus.copy()
    X = np.vstack((context,stim,np.ones(ntr))).astype(float).T
[... 211 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; sed -n 441,710p Figure_3.txt; sed -n 813,896p Figure_3.txt; sed -n 215,245p Figure_6.txt; sed -n 340,425p Figure_6.txt; sed -n 1676,1689p paper/*.txt; sed -n 2040,2075p paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 306,350p claims/bellet-2021.yaml; ls executed/bellet-2021/.venv/bin | head -30; sed -n 1,60p tools/entry.py; f=attempts/zhu-2023-02.yaml; grep -n "^verifications" -A60 $f | cut -c1-400; curl -sS -m 60 "https://search.kg.ebrains.eu/api/instances/c1f8fad9-0ea8-4a15-aace-e1c11c418f10" | head -c 1500
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cat > $TMPDIR/idx.py <<'E'
import numpy as np
bs=.025
tb=np.arange(-.3,3*.6+1.6,bs)
b=np.round(np.mean(np.diff(tb)),3); t=tb+b; soa=.6
wf=np.arange(0,np.argmin(abs(t))); ws=np.arange(int((abs(t[0])+3*soa)/b), int((abs(t[0])*2+3*soa)/b))
print(len(tb), tb[wf[0]], tb[wf[-1]]+bs, ws[0],ws[-1], tb[ws[0]], tb[ws[-1]]+bs)
tl=np.arange(-.3,1.6,bs)+b
k=(tl>0)&(tl<1); print(tl[k][0]-bs, tl[k][-1], tl[k][0], k.sum())
E
executed/bellet-2021/.venv/bin/python $TMPDIR/idx.py; date -u
python3 - <<'E'
import re
p='entries/bellet-2021/localglobal.py'; s=open(p).read()
s=s.replace('''def auroc(y, x, rng=None, nperm=NPERM):
    """AUROC of y (trials, or trials x bins) for each bin of x, and with nperm shuffles of the trials."""''','''def auroc(y, x, rng=None, nperm=NPERM, perms=None):
    """AUROC of y (trials, or trials x bins) for each bin of x, and with nperm shuffles of the trials.
    perms gives the shuffles (orders of the trials) in place of drawing them."""''')
s=s.replace('''    if rng is None:
        return auc
    perms = np.array(''','''    if rng is None and perms is None:
        return auc
    if perms is None:
        perms = np.array(''')
open(p,'w').write(s)
E
git diff entries | head -40
cat > $TMPDIR/cache.py <<'E'
import sys,pickle,os,resource
sys.path.insert(0,'entries/bellet-2021')
import localglobal as lg
n=sys.argv[1]
m=lg.Prepared(lg.Monkey(n)); pickle.dump(m,open(os.environ['TMPDIR']+f'/{n}.pkl','wb'),protocol=5)
print(n,resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
E
(executed/bellet-2021/.venv/bin/python $TMPDIR/cache.py A11 & executed/bellet-2021/.venv/bin/python $TMPDIR/cache.py H07 & wait); ls -la $TMPDIR/*.pkl; date -u
```

```
148 -0.3 -0.024999999999999765 82 92 1.7500000000000016 2.025000000000002
-0.024999999999999745 0.9750000000000011 2.5673907444456745e-16 40
Tue Dec 22 08:38:50 UTC 2026
diff --git a/entries/bellet-2021/localglobal.py b/entries/bellet-2021/localglobal.py
index c4393792..04ea3439 100644
--- a/entries/bellet-2021/localglobal.py
+++ b/entries/bellet-2021/localglobal.py
@@ -258,8 +258,9 @@ def project_fixed(Y, axes, folds):
 
 
 # ---------------------------------------------------------------- decoding and tests
-def auroc(y, x, rng=None, nperm=NPERM):
-    """AUROC of y (trials, or trials x bins) for each bin of x, and with nperm shuffles of the trials."""
+def auroc(y, x, rng=None, nperm=NPERM, perms=None):
+    """AUROC of y (trials, or trials x bins) for each bin of x, and with nperm shuffles of the trials.
+    perms gives the shuffles (orders of the trials) in place of drawing them."""
     x = np.asarray(x)
     r = rankdata(x, axis=0)
     y = np.asarray(y, float)
@@ -268,9 +269,10 @@ def auroc(y, x, rng=None, nperm=NPERM):
[... 17 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
p='entries/bellet-2021/claims_mua.py'; s=open(p).read()
# channel_tests: code windows
s=s.replace('''def channel_tests(m, how, trials, end=LAST):
    """tables3-s4: responsive channels, then the context test. trials: 'test', which decides (O2 as
    amended 2026-12-22), or 'all', habituation included, a variant."""''','''def channel_tests(m, how, trials, end=LAST, code_bins=False):
    """tables3-s4: responsive channels, then the context test. trials: 'test', which decides (O2 as
    amended 2026-12-22), or 'all', habituation included, a variant. code_bins takes the responsiveness
    windows that the bin indices of the code (Figure 3_supplement.ipynb) come to: -0.3 to -0.025 s, and
    1.75 to 2.025 s, which starts 50 ms before the last onset."""''')
s=s.replace('''    pre, post, f3 = (lg.mean_rate(m.mk.counts, a, b) for a, b in ((-0.3, 0), (LAST, LAST + 0.3), (0, end)))
    sess, block''','''    w = lg.CODE_WINDOWS[:2] if code_bins else ((-0.3, 0), (LAST, LAST + 0.3))
    pre, post, f3 = (lg.mean_rate(m.mk.counts, a, b) for a, b in (*w, (0, end)))
    sess, block''')
# across
a=s.index('def across('); b=s.index('# ---------------------------------------------------------------- running a claim')
s=s[:a]+'''def across(ms, seed, var, bal=8, std_only=False):
    """fig5: axes of one session applied to the others. The surrogates are built in two ways. Shared:
    one set of 100 shuffles of the labels per test session, used for the axes of all training sessions,
    as the Methods word it (Random permutation test: "we generated 100 surrogate datasets by shuffling
    the trial conditions of test trials", then averaged "for each test session the performance based on
    the decoder trained on the different possible training sessions"). Separate: new shuffles for every
    pair of sessions, as in the code (Figure 3.ipynb). The projections of one test session on several
    axes are correlated, and only shared shuffles keep that correlation in the null. Shared decides."""
    lines, ok, vals, sep = [], [], [], []
    for m in ms:
        rng, rng2 = np.random.default_rng(seed), np.random.default_rng(seed + 1)
        names = m.mk.rows.groupby(m.mk.rows.date.astype(str)).StimName.agg(lambda s: tuple(sorted(set(s))))
        pair = [names[d] for d in m.mk.dates]
        if var == "context":
            ax, Y, y, v, time = m.axes_before(rng, bal), m.seq, m.block, 0, m.time
        else:
            v = 0 if var == "local" else 1
            ax, Y, y, time = m.axes_after(rng, bal), m.last, m.local if var == "local" else m.glob, m.t_last
        keep = m.glob == 0 if std_only else np.ones(len(y), bool)
        idx = [np.flatnonzero(keep & (m.sess == s)) for s in range(m.nsess)]
        lo, hi = (0, LAST) if var == "context" else (0, 9)
        w = (time > lo + 1e-6) & (time <= hi + 1e-6)
        shuffles = [np.array([rng2.permutation(len(i)) for _ in range(lg.NPERM)]) for i in idx]
        res, proj = {}, {}
        for tr in range(m.nsess):
            a = lg.unit(ax[tr][0][0, v], 0)
            for te in range(m.nsess):
                if te != tr:
                    i = idx[te]
                    pr = np.einsum("tcb,c->tb", Y[i], a) if var == "context" else np.einsum("tcb,cb->tb", Y[i], a)
                    auc, sur = auroc(y[i], pr, rng)
                    res[tr, te] = auc, sur, auroc(y[i], pr, perms=shuffles[te])[1]
                    z = pr[:, w] - pr[:, w].mean(0)
                    proj[tr, te] = z / z.std(0)
        for same in (False, True):
            A, S, C, r = [], [], [], []
            for te in range(m.nsess):
                tr = [k for k in range(m.nsess) if k != te and (pair[k] == pair[te]) == same]
                if tr:
                    A.append(np.mean([res[k, te][0] for k in tr], 0))
                    S.append(np.mean([res[k, te][1] for k in tr], 0))
                    C.append(np.mean([res[k, te][2] for k in tr], 0))
                    r += [(proj[j, te] * proj[k, te]).mean() for n, j in enumerate(tr) for k in tr[n + 1:]]
            shared, separate = Curve(time, A, C), Curve(time, A, S)
            nm = f"{m.name}, {'same' if same else 'different'} pair ({len(A)} test sessions)"
            for how, c in (("shared shuffles", shared), ("separate shuffles", separate)):
                p = np.nanmin(np.where((c.auc > 0.5) & w, c.p, np.nan)) if (np.isfinite(c.p) & (c.auc > 0.5) & w).any() else np.nan
                lines.append(show(f"{nm}, {how}", c, lo, hi) + f"; {(c.above & w).sum()} of {w.sum()} bins; smallest cluster p above 0.5 {p:.2f}, largest t {c.t[w].max():.1f}")
            t = stats.ttest_1samp([x[w].mean() for x in A], 0.5)
            lines.append(f"    surrogate SD {shared.sur[:, w].std(0).mean():.4f} shared, {separate.sur[:, w].std(0).mean():.4f} separate; correlation between the projections of two training axes "
                         + (f"{np.mean(r):.2f} ({np.min(r):.2f} to {np.max(r):.2f} over {len(r)} pairs)" if r else "not defined (one training session each)")
                         + f"; mean AUROC of the period per test session " + ", ".join(f"{x[w].mean():.3f}" for x in A) + f", against 0.5 t {t.statistic:.2f}, p {t.pvalue:.2g}")
            if not same:
                ok.append(bool(shared.spans(lo, hi)))
                sep.append(bool(separate.spans(lo, hi)))
                vals.append(shared.peak(lo, hi)[0])
    lines.append(f"  outcome with shared shuffles (decides) {verdict(all(ok), any(ok))}, with separate shuffles {verdict(all(sep), any(sep))}")
    return verdict(all(ok), any(ok)), lines, vals


'''+s[b:]
open(p,'w').write(s)
p='entries/bellet-2021/localglobal.py'; s=open(p).read()
s=s.replace('''NPERM = 100  # Methods, Random permutation test
''','''NPERM = 100  # Methods, Random permutation test
# Windows that the code's bin indices come to (Figure 2.ipynb and Figure 3_supplement.ipynb): before the
# sequence, around the last onset, and for the ANOVA after the last onset. Used by variants only.
CODE_WINDOWS = ((-0.3, -0.025), (LAST - 0.05, LAST + 0.225), (LAST - 0.025, LAST + 0.975))
''')
open(p,'w').write(s)
E
cat > $TMPDIR/ld.py <<'E'
import sys,pickle,os,time,warnings
os.environ["OMP_NUM_THREADS"]="1"
warnings.filterwarnings("ignore")
sys.path.insert(0,'entries/bellet-2021')
import numpy as np
import localglobal as lg, claims_mua as mua, claims_more as more
T=os.environ['TMPDIR']
def L(n): return pickle.load(open(f'{T}/{n}.pkl','rb'))
E
cat > $TMPDIR/ac.py <<'E'
from ld import *
n,var=sys.argv[1:3]; m=L(n); t0=time.time()
for s in lg.SEED_STEPS:
    r=mua.across([m],lg.seed_of({"context":"fig5-generalization-context","local":"fig5-generalization-local-deviance","global":"fig5-generalization-global-deviance"}[var],s),var)
    print("SEED",s,r[0]); print("\n".join(r[1] if s==0 or var=="context" else r[1][-1:]))
print(time.time()-t0)
E
PY=executed/bellet-2021/.venv/bin/python
($PY $TMPDIR/ac.py A11 context > $TMPDIR/ac1.log 2>&1 & $PY $TMPDIR/ac.py H07 context > $TMPDIR/ac2.log 2>&1 & wait); cut -c1-520 $TMPDIR/ac1.log $TMPDIR/ac2.log; date -u
```

```
SEED 0 reproduced
  A11, different pair (6 test sessions), shared shuffles: significant above 0.5 0.050 to 1.800 s; peak 0.566 at 0.250 s (sessions 0.50 to 0.66); 71 of 72 bins; smallest cluster p above 0.5 0.00, largest t 15.8
  A11, different pair (6 test sessions), separate shuffles: significant above 0.5 0.050 to 1.800 s; peak 0.566 at 0.250 s (sessions 0.50 to 0.66); 71 of 72 bins; smallest cluster p above 0.5 0.00, largest t 16.9
    surrogate SD 0.0045 shared, 0.0042 separate; correlation between the projections of two training axes 0.09 (-0.64 to 0.61 over 44 pairs); mean AUROC of the period per test session 0.598, 0.528, 0.561, 0.538, 0.490, 0.526, against 0.5 t 2.69, p 0.043
  A11, same pair (4 test sessions), shared shuffles: significant above 0.5 0.050 to 0.450, 0.600 to 1.000, 1.275 to 1.550 s; peak 0.592 at 0.200 s (sessions 0.55 to 0.64); 46 of 72 bins; smallest cluster p above 0.5 0.00, largest t 8.9
  A11, same pair (4 test sessions), separate shuffles: significant above 0.5 0.050 to 0.450, 0.600 to 1.000, 1.275 to 1.525 s; peak 0.592 at 0.200 s (sessions 0.55 to 0.64); 45 of 72 bins; smallest cluster p above 0.5 0.00, largest t 8.7
    surrogate SD 0.0102 shared, 0.0104 separate; correlation between the projections of two training axes not defined (one training session each); mean AUROC of the period per test session 0.533, 0.547, 0.577, 0.523, against 0.5 t 3.82, p 0.032
  outcome with shared shuffles (decides) reproduced, with separate shuffles reproduced
SEED 1000 reproduced
  A11, different pair (6 test sessions), shared shuffles: significant above 0.5 0.050 to 1.800 s; peak 0.574 at 0.250 s (sessions 0.51 to 0.66); 71 of 72 bins; smallest cluster p above 0.5 0.00, largest t 15.3
  A11, different pair (6 test sessions), separate shuffles: significant above 0.5 0.025 to 1.800 s; peak 0.574 at 0.250 s (sessions 0.51 to 0.66); 72 of 72 bins; smallest cluster p above 0.5 0.00, largest t 17.8
    surrogate SD 0.0049 shared, 0.0042 separate; correlat
[... 71 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
p='entries/bellet-2021/claims_mua.py'; s=open(p).read()
s=s.replace('''they alone keep''','''they alone keep''')
s=s.replace(''' only shared shuffles keep that correlation in the null. Shared decides."""''',''' only shared shuffles keep that correlation in the null. The outcome returned is that of the
    shared shuffles; the last line gives both."""''').replace("outcome with shared shuffles (decides) ","outcome with shared shuffles ")
# slope scale + block hold-out after habituation
new='''def slope_scale(ms, seed, bal=8):
    """fig4gh: length of the unscaled context axis per session, and the slope under other scales of the
    regressors or of the difference. With regressors 0 and 1 the coefficients are twice those with -1
    and 1. None of these scales is stated by the paper or used by its code."""
    exp, lines = {"A11": (0.0069, 8.87), "H07": (0.0031, 8.65)}, []
    for m in ms:
        rng, t = np.random.default_rng(seed), m.mk.trials
        ax = [c[:, 0] for c, _ in m.axes_before(rng, bal)]
        w = (m.time > 1e-6) & (m.time <= 1.6 + 1e-6)
        d = []
        for s, a in enumerate(ax):
            p = [m.seq_all[np.flatnonzero((t.sess == s) & (t.blockType == b))[:lg.NHAB]][:, :, w].mean(2) @ a.mean(0) for b in range(4)]
            d.append((p[1] + p[3]) / 2 - (p[0] + p[2]) / 2)
        r = linregress(np.arange(lg.NHAB), np.mean(d, 0))
        n = [np.linalg.norm(a, axis=1).mean() for a in ax]
        e, z = exp[m.name]
        lines += [f"  {m.name}: length of the unscaled context axis per session (mean of ten folds) " + ", ".join(f"{x:.2f}" for x in n) + f"; mean {np.mean(n):.2f}",
                  f"    slope with regressors -1 and 1 {r.slope:.4f} ({r.slope / e:.2f} times the paper's {e}), with regressors 0 and 1 {2 * r.slope:.4f} ({2 * r.slope / e:.2f} times), "
                  f"with the difference between blocks halved {r.slope / 2:.4f} ({r.slope / 2 / e:.2f} times); Z {r.slope / r.stderr:.2f} for all three, paper {z}"]
    return lines


def context_blocks(ms, seed):
    """Context decoding with whole blocks held out, against slow drift. The axis is fitted on the xx and
    the xY block that start with one image and tested on the two that start with the other, then the
    reverse; AUROCs of the two halves are averaged. No block is in both training and test. Not in the
    paper. It also asks the axis to generalize over the image, so a drop can come from either."""
    lines = []
    for m in ms:
        rng = np.random.default_rng(seed)
        A, S = [], []
        for s in range(m.nsess):
            a, b = [], []
            for f in (0, 1):
                tr = lg.balance(m.types, np.flatnonzero((m.sess == s) & (m.first == f)), rng)
                te = np.flatnonzero((m.sess == s) & (m.first != f))
                x = m.first3[tr]
                ax = x[m.block[tr] == 1].mean(0) - x[m.block[tr] == 0].mean(0)
                u, v = auroc(m.block[te], np.einsum("tcb,c->tb", m.seq[te], lg.unit(ax, 0)), rng)
                a.append(u)
                b.append(v)
            A.append(np.mean(a, 0))
            S.append(np.mean(b, 0))
        c = Curve(m.time, A, S)
        pre, dur = m.time <= 1e-6, (m.time > 1e-6) & (m.time <= LAST + 1e-6)
        order = [" ".join(lg.BLOCKS[b] for b in g.drop_duplicates("blockID").blockType) for _, g in m.mk.trials.groupby("sess")]
        for nm, w in (("before the sequence", pre), ("0 to 1.8 s", dur)):
            x = c.sessions[:, w].mean(1)
            t = stats.ttest_1samp(x, 0.5)
            lines.append(f"  {m.name} {nm}: {c.above[w].sum()} of {w.sum()} bins significant, AUROC {c.auc[w].min():.3f} to {c.auc[w].max():.3f}, mean {x.mean():.3f}; "
                         f"per session " + ", ".join(f"{v:.2f}" for v in x) + f"; sessions against 0.5 t {t.statistic:.2f}, p {t.pvalue:.2g}")
        lines.append(f"    order of the blocks per session: " + "; ".join(order))
    return lines


def deviance_axis('''
s=s.replace("def deviance_axis(",new,1)
s=s.replace('''        lines.append(f"  {m.name}: xx|xY within 0.1 s''','''        d, who = x[:, pk].mean(1) - x[:, w].mean(1), m.sess[keep & (m.local == 0) & (m.glob == 1)]
        t = stats.ttest_1samp(d, 0)
        each = [d[who == k].mean() for k in range(m.nsess)]
        lines.append(f"  {m.name}: xx|xY within 0.1 s''')
s=s.replace('''        vals += [late - own, late - other]
''','''        lines.append(f"    rare xx, peak minus own mean over trials {d.mean():+.3f}, 95% interval {d.mean() - 1.96 * t.statistic ** -1 * d.mean():+.3f} to {d.mean() + 1.96 * t.statistic ** -1 * d.mean():+.3f}, t {t.statistic:.2f}, p {t.pvalue:.2g}; "
                     f"per session " + ", ".join(f"{v:+.2f}" for v in each) + f" (above 0 in {sum(v > 0 for v in each)} of {m.nsess})")
        z = (y[:, pk].mean(1), x[:, pk].mean(1))
        q = ttest_ind(z[1], z[0], equal_var=False)
        lines.append(f"    rare xx minus frequent xY at the peak {z[1].mean() - z[0].mean():+.3f}, t {q.statistic:.2f}, p {q.pvalue:.2g}")
        vals += [late - own, late - other]
''')
open(p,'w').write(s)

p='entries/bellet-2021/claims_more.py'; s=open(p).read()
s=s.replace('''# ---------------------------------------------------------------- isolated neurons
''','''def participation_code(ms, seed, bal=8, code_bins=False):
    """Measure (b) with the code's inputs. Figure 3_supplement.ipynb loads the coefficients of the code's
    own item decoder (V4: all completed trials, 575 ms) and takes the responsive channels from all
    completed trials. Every combination of these two with those of participation is given. bal=4 (V2)
    and code_bins (its responsiveness windows) complete the code's choices. The regression coefficients
    are drawn as in participation."""
    exp, fits, lines, outs, vals = np.array(PR_PAPER["A11"] + PR_PAPER["H07"]), {}, [], {}, {}
    for m in ms:
        rng = np.random.default_rng(seed)
        pre, post = m.axes_before(rng, bal), m.axes_after(rng, bal)
        w = m.t_last > 1e-6
        bins = []
        for v, y in ((0, m.local), (1, m.glob)):
            pr = m.held_out(post, v, m.last, False)
            bins.append([int(np.argmax(np.where(w, lg.auroc(y[m.sess == s], pr[m.sess == s]), 0))) for s in range(m.nsess)])
        items = {"300 ms, test trials": position_decoder(m, seed)[1], "575 ms, all trials (V4)": position_decoder(m, seed, all_trials=True, long_window=True)[1]}
        fits[m.name] = pre, post, bins, items
    for dec in ("300 ms, test trials", "575 ms, all trials (V4)"):
        for tr in ("test", "all"):
            for how in CORR:
                got = []
                for m in ms:
                    pre, post, bins, items = fits[m.name]
                    resp = channel_tests(m, how, tr, code_bins=code_bins)["resp"]
                    got.append(np.mean([[_pr_b(x[:, resp[s]]) for x in [pre[s][0][:, 1], pre[s][0][:, 0], post[s][0][:, 0, :, bins[0][s]], post[s][0][:, 1, :, bins[1][s]]]
                                         + [items[dec][s][:, j] for j in range(4)]] for s in range(m.nsess)], 0))
                got = np.concatenate(got)
                hit = np.abs(got - exp) <= 0.1 * exp
                outs[dec, tr, how] = verdict(hit.all(), hit.sum() >= 8)
                vals[dec, tr, how] = got
                lines.append(f"  item decoder {dec}; responsive on {tr} trials, {how}: {hit.sum()} of 16 within 10%; monkey A " + " ".join(f"{x:.0f}" for x in got[:8]) + ", monkey H " + " ".join(f"{x:.0f}" for x in got[8:])
                             + "; outside: " + (", ".join(f"{'AH'[i // 8]} {SUBSPACES[i % 8]}" for i in np.flatnonzero(~hit)) or "none"))
    return outs, lines, vals


# ---------------------------------------------------------------- isolated neurons
''')
s=s.replace('''        out.append(dict(date=g.date.iloc[0], trials=g.reset_index(drop=True), pre=rate(g.r0, -0.3, 0), post=rate(g.r3, 0, 0.3),
                        resp=rate(g.r3, 0, 1.0), channels=list(d.Channel.iloc[g.r3.iloc[0]])))''','''        w = lg.CODE_WINDOWS
        out.append(dict(date=g.date.iloc[0], trials=g.reset_index(drop=True), pre=rate(g.r0, -0.3, 0), post=rate(g.r3, 0, 0.3),
                        resp=rate(g.r3, 0, 1.0), channels=list(d.Channel.iloc[g.r3.iloc[0]]), code_pre=rate(g.r0, *w[0]),
                        code_post=rate(g.r3, w[1][0] - LAST, w[1][1] - LAST), code_resp=rate(g.r3, w[2][0] - LAST, w[2][1] - LAST)))''')
s=s.replace('''def selectivity(units, seed, k=100):
    """P values''','''def with_code_bins(units):
    """The neurons with rates in the windows that the code's bin indices come to (variant)."""
    return [dict(u, pre=u["code_pre"], post=u["code_post"], resp=u["code_resp"]) for u in units]


def responsive_neurons(units):
    """Corrected p of the responsiveness test of every neuron, in the criterion's windows and the code's."""
    lines = []
    for how in CORR:
        for nm, us in (("windows of the criterion", units), ("windows of the code", with_code_bins(units))):
            p = [correct(ttest_rel(u["pre"], u["post"], axis=0).pvalue, how) for u in us]
            lines.append(f"  {how}, {nm}: {[int((x < 0.05).sum()) for x in p]} responsive, {sum(int((x < 0.05).sum()) for x in p)} in all")
            if how == "Holm-Sidak":
                lines += [f"    {u['date']}: " + ", ".join(f"ch {c} {x:.2g}{'' if x < 0.05 else ' (no)'}" for c, x in zip(u["channels"], q)) for u, q in zip(us, p)]
    return lines


def selectivity(units, seed, k=100):
    """P values''')
open(p,'w').write(s)
E
cat > $TMPDIR/pr.py <<'E'
from ld import *
s=int(sys.argv[1]); m=[L(n) for n in ("A11","H07")]; 
import joblib
b=lg.seed_of("participation-ratio",s)
for kw in (dict(),dict(bal=4,code_bins=True)):
    t=time.time(); r=more.participation_code(m,b,**kw); print("SEED",s,kw,round(time.time()-t)); print("\n".join(r[1]))
E
cat > $TMPDIR/un.py <<'E'
from ld import *
u=more.load_units("A11"); pickle.dump(u,open(T+'/u.pkl','wb'))
print("\n".join(more.responsive_neurons(u)))
from claims_mua import report
report("fig2d-selectivity-types", more.types, more.with_code_bins(u),"code bins")
report("fig2-selectivity-variables", more.variables, more.with_code_bins(u),"code bins")
E
cat > $TMPDIR/misc.py <<'E'
from ld import *
n=sys.argv[1]; m=[L(n)]
for b in (8,4): print("bal",b); print("\n".join(mua.slope_scale(m,lg.seed_of("fig4gh-habituation-slope"),b)))
print("\n".join(mua.context_blocks(m,lg.seed_of("fig3ch-global-context",1))))
for s in lg.SEED_STEPS: print(s,"\n".join(mua.rare_xx_extra(m,lg.seed_of("fig4ij-rare-xx-extra-deviation",s))[1]))
E
PY=executed/bellet-2021/.venv/bin/python
$PY $TMPDIR/un.py > $TMPDIR/un.log 2>&1 &
($PY $TMPDIR/misc.py A11; $PY $TMPDIR/misc.py H07) > $TMPDIR/misc.log 2>&1 &
wait; cat $TMPDIR/un.log $TMPDIR/misc.log; date -u
```

**Agent calls Bash**

```bash
PY=executed/bellet-2021/.venv/bin/python; $PY $TMPDIR/pr.py 0 2>&1 | cut -c1-420; date -u
```

```
BH, windows of the criterion: [11, 11, 10, 12, 13, 13] responsive, 70 in all
  BH, windows of the code: [11, 12, 10, 13, 11, 12] responsive, 69 in all
  Holm-Sidak, windows of the criterion: [11, 11, 10, 12, 13, 13] responsive, 70 in all
    20200226: ch 10 3.4e-46, ch 11 1.1e-75, ch 23 4.5e-86, ch 24 3.1e-56, ch 30 1.6e-211, ch 30 9.7e-61, ch 52 0.14 (no), ch 55 1.6e-64, ch 56 4.4e-116, ch 57 0.21 (no), ch 58 5e-37, ch 64 3.7e-10, ch 72 1.6e-56
    20200228: ch 11 2.7e-43, ch 20 0.19 (no), ch 23 4.8e-231, ch 24 9.4e-88, ch 24 2.4e-31, ch 54 1.3e-39, ch 55 2.7e-16, ch 56 1.8e-135, ch 57 4.8e-11, ch 72 2.5e-71, ch 75 2.2e-19, ch 77 4.5e-144
    20200305: ch 11 1.8e-86, ch 12 1.9e-17, ch 13 2.5e-185, ch 20 7.3e-20, ch 23 4.6e-171, ch 55 0.32 (no), ch 58 1.2e-26, ch 59 0.74 (no), ch 61 4.2e-95, ch 64 0.043, ch 72 1.1e-27, ch 86 3.3e-05
    20200306: ch 9 0.031, ch 11 1.1e-104, ch 12 2.6e-27, ch 13 7e-150, ch 17 9e-183, ch 17 1.5e-131, ch 20 0.67 (no), ch 23 3.5e-134, ch 38 1.7e-264, ch 55 5.5e-11, ch 57 1.6e-15, ch 58 3.7e-28, ch 59 1.8e-09
    20200311: ch 11 1.8e-19, ch 11 8.1e-87, ch 12 0.032, ch 13 5e-165, ch 17 7.2e-188, ch 17 1.2e-252, ch 20 0.13 (no), ch 23 9e-208, ch 24 1.3e-204, ch 56 1.5e-29, ch 56 1.7e-13, ch 57 0.0063, ch 58 3.9e-10, ch 58 1.5e-39
    20200312: ch 11 2e-10, ch 11 6.6e-28, ch 13 2e-91, ch 13 3.1e-81, ch 17 3.6e-234, ch 17 1.3e-156, ch 20 0.6 (no), ch 23 1.5e-160, ch 24 4e-46, ch 56 7.1e-33, ch 57 2.6e-07, ch 58 1.4e-12, ch 61 4.4e-14, ch 61 0.033, ch 64 0.6 (no)
  Holm-Sidak, windows of the code: [11, 12, 10, 13, 11, 11] responsive, 68 in all
    20200226: ch 10 1e-24, ch 11 3.9e-33, ch 23 1.6e-85, ch 24 7.6e-93, ch 30 5.9e-203, ch 30 1.2e-84, ch 52 0.00038, ch 55 1.8e-38, ch 56 6.5e-104, ch 57 0.11 (no), ch 58 1e-24, ch 64 0.11 (no), ch 72 1.5e-42
    20200228: ch 11 1.1e-11, ch 20 2e-06, ch 23 1e-229, ch 24 2.3e-122, ch 24 0.00013, ch 54 7.8e-54, ch 55 2e-05, ch 56 2.5e-111, ch 57 1.1e-07, ch 72 9.3e-46, ch 75 1.6e-24, ch 77 2.1e-98
    20
[... 76 more lines not kept]
```

```
SEED 0 {} 14
  item decoder 300 ms, test trials; responsive on test trials, BH: 12 of 16 within 10%; monkey A 74 71 73 74 74 70 72 73, monkey H 72 70 67 70 59 55 54 58; outside: H item 1, H item 2, H item 3, H item 4
  item decoder 300 ms, test trials; responsive on test trials, Holm-Sidak: 12 of 16 within 10%; monkey A 75 71 74 73 72 70 71 72, monkey H 74 71 68 71 60 61 55 59; outside: H item 1, H item 2, H item 3, H item 4
  item decoder 300 ms, test trials; responsive on all trials, BH: 12 of 16 within 10%; monkey A 74 71 74 74 73 70 70 73, monkey H 73 70 68 70 58 55 54 59; outside: H item 1, H item 2, H item 3, H item 4
  item decoder 300 ms, test trials; responsive on all trials, Holm-Sidak: 13 of 16 within 10%; monkey A 76 72 73 73 73 70 71 72, monkey H 74 72 69 71 61 62 56 60; outside: H item 1, H item 2, H item 3
  item decoder 575 ms, all trials (V4); responsive on test trials, BH: 14 of 16 within 10%; monkey A 74 71 73 74 79 74 73 74, monkey H 72 70 67 70 62 58 62 62; outside: H item 1, H item 2
  item decoder 575 ms, all trials (V4); responsive on test trials, Holm-Sidak: 14 of 16 within 10%; monkey A 75 71 74 73 78 74 72 74, monkey H 74 71 68 71 63 59 63 61; outside: H item 1, H item 2
  item decoder 575 ms, all trials (V4); responsive on all trials, BH: 14 of 16 within 10%; monkey A 74 71 74 74 77 74 73 74, monkey H 73 70 68 70 60 58 61 61; outside: H item 1, H item 2
  item decoder 575 ms, all trials (V4); responsive on all trials, Holm-Sidak: 15 of 16 within 10%; monkey A 76 72 73 73 78 74 73 74, monkey H 74 72 69 71 64 60 63 62; outside: H item 2
SEED 0 {'bal': 4, 'code_bins': True} 12
  item decoder 300 ms, test trials; responsive on test trials, BH: 14 of 16 within 10%; monkey A 73 72 69 73 73 68 69 74, monkey H 72 72 74 72 68 60 62 56; outside: H item 2, H item 4
  item decoder 300 ms, test trials; responsive on test trials, Holm-Sidak: 15 of 16 within 10%; monkey A 74 71 67 72 73 68 70 73, monkey H 77 76 77 73 68 66 62 62; outside: H local
  item
[... 6 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
p='entries/bellet-2021/claims_mua.py'; s=open(p).read()
s=s.replace('''95% interval {d.mean() - 1.96 * t.statistic ** -1 * d.mean():+.3f} to {d.mean() + 1.96 * t.statistic ** -1 * d.mean():+.3f}, t''','''95% interval {d.mean() - 1.96 * stats.sem(d):+.3f} to {d.mean() + 1.96 * stats.sem(d):+.3f}, t''')
s=s.replace('''        z = (y[:, pk].mean(1), x[:, pk].mean(1))
        q = ttest_ind(z[1], z[0], equal_var=False)
        lines.append(f"    rare xx minus frequent xY at the peak {z[1].mean() - z[0].mean():+.3f}, t {q.statistic:.2f}, p {q.pvalue:.2g}")
''','''        q = ttest_ind(x[:, pk].mean(1), y[:, pk].mean(1), equal_var=False)
        lines.append(f"    rare xx minus frequent xY at the peak {late - other:+.3f}, t {q.statistic:.2f}, p {q.pvalue:.2g}")
''')
s=s.replace('''        if len({r[0] for r in res}) > 1:''','''        if len({r[0] for r in res}) > 1 and not isinstance(res[0][2], dict):''')
s=s.replace('''paper. It also asks the axis to generalize over the image, so a drop can come from either."""''','''paper. It is a hard test for two reasons: the axis must also generalize over the image, and in most
    sessions the blocks run xY, xx, xx, xY, so that a steady drift points one way in training and the
    other way in test, and pulls the AUROC below 0.5."""''')
open(p,'w').write(s)
p='entries/bellet-2021/control.py'; s=open(p).read()
s=s.replace('''def change_decoder(''','''def deviance_decoder_both(t, Z, seed):
    """As deviance_decoder, trained only on images that are the last item of both XXXY and XXXX chunks. The
    Methods (Decoding of deviance or change in control data) say "we only included stimuli for training
    that occured in XXXY and XXXX chunks, resulting in 757 unique images"; the code trains on every XXXY
    and XXXX chunk, and its 757 are the images at the last item of any chunk. Variant."""
    k = masks(t)
    a, b = (np.unique(t.stim[k["dev_pool"] & (t.repeats == r)]) for r in (2, 3))
    both = np.intersect1d(a, b)
    pool = k["dev_pool"] & np.isin(t.stim, both)
    info = (f"images at the last item: {t.stim[k['last']].nunique()} in any chunk, {len(a)} in XXXY, {len(b)} in XXXX, {len(both)} in both, {len(np.union1d(a, b))} in either; "
            f"{pool.sum()} of {k['dev_pool'].sum()} training chunks have an image that is in both")
    return decoder(t, Z, pool, t.alt.to_numpy(), np.random.default_rng(seed), False, both), info


def change_decoder(''')
s+='''

def diverse_split(t, Z, rates, curve, seed):
    """fig6d with separate trials for ranking and testing. The chunks of each kind are split in halves;
    the classifier (one per bin, no intercept) and the ranking come from one half, the t tests from the
    other, and the reverse. Variant."""
    b = np.flatnonzero(curve.above & (curve.time > 0))[:13]
    k, rng, y = masks(t), np.random.default_rng(seed), t.alt.to_numpy()
    halves = [np.concatenate(x) for x in zip(*[np.array_split(rng.permutation(np.flatnonzero(k[n])), 2) for n in ("XXXY", "XXXX")])]
    lines, ok = [], []
    for h in (0, 1):
        tr, te = halves[h], halves[1 - h]
        coef = np.mean([LogisticRegression(fit_intercept=False, max_iter=1000).fit(Z[tr][:, :, j], y[tr]).coef_[0] for j in b], 0)
        order, x = np.argsort(coef), rates[te][:, :, b].mean(2)
        r = ttest_ind(x[y[te] == 1], x[y[te] == 0])
        low, high = order[:5], order[::-1][:5]
        n = [int(((sg * r.statistic[c] > 0) & (r.pvalue[c] < 0.01)).sum()) for c, sg in ((low, -1), (high, 1))]
        ok.append(min(n) > 0)
        lines.append(f"  ranked on half {h + 1}, tested on the other: lowest five " + ", ".join(f"{c} (t {r.statistic[c]:+.1f})" for c in low) + f", {n[0]} fire less at p < 0.01; highest five "
                     + ", ".join(f"{c} (t {r.statistic[c]:+.1f})" for c in high) + f", {n[1]} fire more")
    return ok, lines
'''
open(p,'w').write(s)
E
cat > $TMPDIR/ctl.py <<'E'
from ld import *
import control as ctl
x=ctl.load(); pickle.dump(x,open(T+'/ctl.pkl','wb'),protocol=5); print("ctl cached")
E
cat > $TMPDIR/pr2.py <<'E'
from ld import *
m=[L(n) for n in ("A11","H07")]
for s in map(int,sys.argv[1:]):
  for kw in (dict(),dict(bal=4,code_bins=True)):
    r=more.participation_code(m,lg.seed_of("participation-ratio",s),**kw); print("SEED",s,kw); print("\n".join(r[1]),flush=True)
E
PY=executed/bellet-2021/.venv/bin/python
(nohup $PY $TMPDIR/ctl.py > $TMPDIR/ctl.log 2>&1 &)
$PY $TMPDIR/pr2.py 1000 2000 3000 4000 2>&1 | grep -v "300 ms" | cut -c1-330; date -u; cat $TMPDIR/ctl.log
```

```
SEED 1000 {}
  item decoder 575 ms, all trials (V4); responsive on test trials, BH: 13 of 16 within 10%; monkey A 74 74 74 73 78 75 71 74, monkey H 72 72 67 72 63 58 54 60; outside: H item 1, H item 2, H item 3
  item decoder 575 ms, all trials (V4); responsive on test trials, Holm-Sidak: 13 of 16 within 10%; monkey A 75 73 74 73 79 74 70 74, monkey H 73 73 70 71 62 60 57 63; outside: H item 1, H item 2, H item 3
  item decoder 575 ms, all trials (V4); responsive on all trials, BH: 12 of 16 within 10%; monkey A 73 73 74 73 76 75 71 74, monkey H 72 72 66 72 63 57 54 59; outside: H item 1, H item 2, H item 3, H item 4
  item decoder 575 ms, all trials (V4); responsive on all trials, Holm-Sidak: 13 of 16 within 10%; monkey A 75 73 74 74 79 75 71 74, monkey H 72 72 71 72 63 61 58 63; outside: H item 1, H item 2, H item 3
SEED 1000 {'bal': 4, 'code_bins': True}
  item decoder 575 ms, all trials (V4); responsive on test trials, BH: 15 of 16 within 10%; monkey A 75 75 73 71 78 74 71 75, monkey H 76 72 66 72 69 62 65 67; outside: H item 2
  item decoder 575 ms, all trials (V4); responsive on test trials, Holm-Sidak: 16 of 16 within 10%; monkey A 75 75 71 70 79 74 70 74, monkey H 77 73 67 73 71 65 66 67; outside: none
  item decoder 575 ms, all trials (V4); responsive on all trials, BH: 15 of 16 within 10%; monkey A 75 75 72 71 76 74 71 74, monkey H 76 71 66 73 69 62 65 67; outside: H item 2
  item decoder 575 ms, all trials (V4); responsive on all trials, Holm-Sidak: 16 of 16 within 10%; monkey A 75 75 71 70 78 74 70 74, monkey H 76 72 66 72 71 65 67 68; outside: none
SEED 2000 {}
  item decoder 575 ms, all trials (V4); responsive on test trials, BH: 15 of 16 within 10%; monkey A 73 73 69 75 74 74 72 77, monkey H 72 68 67 67 65 61 62 63; outside: H item 2
  item decoder 575 ms, all trials (V4); responsive on test trials, Holm-Sidak: 16 of 16 within 10%; monkey A 73 73 69 75 73 73 74 76, monkey H 73 73 69 68 67 65 63 63; outside: none
  item decoder 575 ms, all trials (V4); 
[... 27 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/c1.py <<'E'
from ld import *
import control as ctl
t,rates,_=pickle.load(open(T+'/ctl.pkl','rb')); Z=ctl.normalise(rates).astype(np.float32); s0=lg.seed_of("fig6b-deviance-decoder")
t0=time.time(); f,info=ctl.deviance_decoder_both(t,Z,s0); print(info, f[2],len(f[1]),time.time()-t0)
print(*ctl.three_contrasts(t,f[0],s0+1)[:2]); new=ctl.against_new(t,f[0],lg.seed_of("fig6c-deviance-not-adaptation")); print(new[:3]); print(ctl.declines(t,f[0])[:2]); print(ctl.diverse(t,rates,f[1],new[3])[:2])
# curve bins as in fig6d main are 0.12-0.24; use this curve
for s in lg.SEED_STEPS: print(s,*ctl.diverse_split(t,Z,rates,new[3],lg.seed_of("fig6d-diverse-mua",s)),sep="\n")
E
while [ ! -s $TMPDIR/ctl.log ]; do sleep 3; done; cat $TMPDIR/ctl.log; date -u; executed/bellet-2021/.venv/bin/python $TMPDIR/c1.py; date -u
```

```
Exit code 143
Command timed out after 1h 0m 0s
```

**Agent calls Bash**

```bash
date -u; ls -la $TMPDIR/*.pkl $TMPDIR/ctl.log; time timeout 600 executed/bellet-2021/.venv/bin/python $TMPDIR/ctl.py; date -u
```

```
Tue Dec 22 09:45:01 UTC 2026
-rw-r--r-- 1 runner runner 1772964481 Dec 22 08:39 /tmp/claude-1001/A11.pkl
-rw-r--r-- 1 runner runner 2471672964 Dec 22 08:39 /tmp/claude-1001/H07.pkl
-rw-r--r-- 1 runner runner          0 Dec 22 08:42 /tmp/claude-1001/ctl.log
-rw-r--r-- 1 runner runner    4470577 Dec 22 08:41 /tmp/claude-1001/u.pkl
ctl cached

real	3m55.529s
user	1m8.389s
sys	0m15.660s
Tue Dec 22 09:48:57 UTC 2026
```

**Agent calls Bash**

```bash
timeout 400 executed/bellet-2021/.venv/bin/python $TMPDIR/c1.py; date -u
```

```
images at the last item: 757 in any chunk, 380 in XXXY, 390 in XXXX, 38 in both, 732 in either; 85 of 864 training chunks have an image that is in both 80 38 7.18549108505249
reproduced ['  XXXY against XXXX: significant above 0.5 0.190 to 0.360, 0.380 to 0.390 s, below 0.5 none s; peak 0.659 at 0.25 s (n 431 and 431)', '  WXYZ against XXXX: significant above 0.5 0.200 to 0.290, 0.310 to 0.360 s, below 0.5 none s; peak 0.602 at 0.25 s (n 418 and 431)', '  XY against XX: significant above 0.5 0.110 to 0.380 s, below 0.5 none s; peak 0.584 at 0.27 s (n 1371 and 1374)']
('not_reproduced', ['  XXXY against WXYZ: significant above 0.5 none s, below 0.5 none s; peak 0.585 at 0.27 s (n 431 and 418)'], [0.5851363802884135])
('reproduced', ['  (a) mean probability at positions 1 to 4: 0.527, 0.505, 0.502, 0.492; all above 0.5: False; falls at every step: True (n 418)', '  (b) peak probability at positions 1 to 4: 0.683, 0.606, 0.563, 0.547; all above 0.5: True; falls at every step: True (n 418)'])
('not_reproduced', ['  no significant bins to average over'])
0
[False, False]
['  ranked on half 1, tested on the other: lowest five 0 (t +nan), 0 fire less at p < 0.01; highest five 0 (t +nan), 0 fire more', '  ranked on half 2, tested on the other: lowest five 0 (t +nan), 0 fire less at p < 0.01; highest five 0 (t +nan), 0 fire more']
1000
[False, False]
['  ranked on half 1, tested on the other: lowest five 0 (t +nan), 0 fire less at p < 0.01; highest five 0 (t +nan), 0 fire more', '  ranked on half 2, tested on the other: lowest five 0 (t +nan), 0 fire less at p < 0.01; highest five 0 (t +nan), 0 fire more']
2000
[False, False]
['  ranked on half 1, tested on the other: lowest five 0 (t +nan), 0 fire less at p < 0.01; highest five 0 (t +nan), 0 fire more', '  ranked on half 2, tested on the other: lowest five 0 (t +nan), 0 fire less at p < 0.01; highest five 0 (t +nan), 0 fire more']
3000
[False, False]
['  ranked on half 1, tested on the other: lowest five 0 (t +nan), 0 fire 
[... 4 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/c2.py <<'E'
from ld import *
import control as ctl
from types import SimpleNamespace as N_
t,rates,_=pickle.load(open(T+'/ctl.pkl','rb')); Z=ctl.normalise(rates).astype(np.float32)
c=N_(time=ctl.TIME,above=(ctl.TIME>0.115)&(ctl.TIME<0.245))
for s in lg.SEED_STEPS: ok,l=ctl.diverse_split(t,Z,rates,c,lg.seed_of("fig6d-diverse-mua",s)); print(s,ok,*l,sep="\n")
E
timeout 300 executed/bellet-2021/.venv/bin/python $TMPDIR/c2.py; date -u
python3 - <<'E'
import json
for f in ("reproduce_bellet_2021","control_experiment"):
    nb=json.load(open(f'entries/bellet-2021/{f}.ipynb')); print(len(nb['cells']), nb['cells'][3].get('id'), type(nb['cells'][3]['source']), nb['cells'][3].keys())
E
head -c 600 entries/bellet-2021/reproduce_bellet_2021.ipynb; grep -n '"required"' -A25 schemas/attempt.schema.json | sed -n 1,60p
```

```
0
[True, True]
  ranked on half 1, tested on the other: lowest five 54 (t -2.1), 47 (t +0.3), 23 (t -4.4), 84 (t -0.5), 46 (t -0.8), 1 fire less at p < 0.01; highest five 27 (t +2.2), 30 (t +1.2), 21 (t +3.4), 41 (t +2.5), 42 (t +3.1), 2 fire more
  ranked on half 2, tested on the other: lowest five 9 (t -1.0), 23 (t -3.0), 54 (t -2.9), 49 (t -0.5), 76 (t -0.6), 2 fire less at p < 0.01; highest five 63 (t +1.1), 24 (t +3.7), 71 (t +0.6), 42 (t +3.8), 11 (t +3.6), 3 fire more
1000
[True, True]
  ranked on half 1, tested on the other: lowest five 23 (t -3.0), 9 (t +0.1), 18 (t -2.0), 72 (t +0.3), 54 (t -4.0), 2 fire less at p < 0.01; highest five 41 (t +3.4), 42 (t +3.1), 21 (t +4.4), 30 (t +1.6), 33 (t +2.4), 3 fire more
  ranked on half 2, tested on the other: lowest five 54 (t -1.2), 50 (t +0.3), 23 (t -4.3), 47 (t -0.6), 46 (t -1.3), 1 fire less at p < 0.01; highest five 21 (t +3.6), 16 (t +1.7), 24 (t +3.8), 63 (t +2.1), 79 (t +1.7), 2 fire more
2000
[True, True]
  ranked on half 1, tested on the other: lowest five 54 (t -3.0), 23 (t -4.0), 18 (t -1.9), 47 (t +0.2), 9 (t -1.0), 2 fire less at p < 0.01; highest five 59 (t +0.6), 21 (t +4.8), 24 (t +2.6), 27 (t +2.9), 41 (t +4.1), 3 fire more
  ranked on half 2, tested on the other: lowest five 23 (t -3.4), 54 (t -2.1), 8 (t +1.9), 72 (t -0.5), 43 (t -1.0), 1 fire less at p < 0.01; highest five 30 (t +1.2), 79 (t +1.7), 63 (t +1.7), 42 (t +2.7), 21 (t +3.2), 2 fire more
3000
[False, True]
  ranked on half 1, tested on the other: lowest five 54 (t -1.6), 47 (t -0.7), 84 (t +0.5), 7 (t +1.5), 3 (t +0.7), 0 fire less at p < 0.01; highest five 21 (t +4.0), 41 (t +2.7), 24 (t +3.8), 42 (t +3.4), 16 (t +1.6), 4 fire more
  ranked on half 2, tested on the other: lowest five 23 (t -2.0), 9 (t -1.4), 72 (t +0.4), 54 (t -3.5), 46 (t -0.5), 1 fire less at p < 0.01; highest five 63 (t +2.3), 79 (t +1.7), 21 (t +4.1), 19 (t +1.0), 42 (t +3.5), 2 fire more
4000
[True, True]
  ranked on half 1, tested on the other: lowest five 54
[... 77 more lines not kept]
```

**Agent**

Everything works. Now the notebook edits: new cells and variants first. I'll get their numbers from the cached data, write the conclusions, then do one full clean run.

**Agent calls Bash**

```bash
python3 - <<'E'
p='entries/bellet-2021/claims_more.py'; s=open(p).read()
s=s.replace('''def participation(ms, seed, dec, reading_a=True, n_jobs=4):
''','''def participation(ms, seed, dec, dec_code, reading_a=True, n_jobs=4):
    """participation-ratio, readings (a) and (b) of O3. (a) takes the item features of the Methods (300
    ms, test trials; dec). (b) is the code's measure, and takes the item coefficients the code takes,
    those of its own decoder (575 ms, all completed trials; dec_code). Responsive channels are those of
    tables3-s4-context-channels, on test trials, for both."""
''')
s=s.replace("co, b, codeglob = dec[m.name][1], [], []","co, b, codeglob = dec_code[m.name][1], [], []")
open(p,'w').write(s)

import json
p='entries/bellet-2021/reproduce_bellet_2021.ipynb'; nb=json.load(open(p)); C={c['id']:c for c in nb['cells']}
def lines(t): return t.strip('\n').splitlines(True)
def setc(i,t): C[i]['source']=lines(t)
def app(i,t): C[i]['source']=lines(''.join(C[i]['source']).rstrip('\n')+'\n'+t)
def after(i,new,t,kind='code',tags=None):
    c=dict(cell_type=kind,id=new,metadata={'tags':tags} if tags else {},source=lines(t))
    if kind=='code': c.update(execution_count=None,outputs=[])
    k=[x['id'] for x in nb['cells']].index(i); nb['cells'].insert(k+1,c)
app('cell-019','''print("Responsive neurons of each session with their channel and corrected p (the code prints 11, 12, 9, 13, 11, 11; 67 in all):")
print("\\n".join(more.responsive_neurons(units)))
report("fig2d-selectivity-types", more.types, more.with_code_bins(units), "variant, windows that the code's bin indices come to");''')
app('cell-022','''report("fig2-selectivity-variables", more.variables, more.with_code_bins(units), "variant, windows that the code's bin indices come to", (0,));''')
app('cell-029','''print("Not in the paper: axes fitted on two blocks and tested on the two others")
print("\\n".join(mua.context_blocks(ms, lg.seed_of("fig3ch-global-context", 1))))''')
setc('cell-075','''
# Values are percent, the paper's in brackets. (a) uses the item decoder trained as above, (b) that of the code.
def pr(ms, seed, **kw):
    return more.participation(ms, seed, {m.name: more.position_decoder(m, seed) for m in ms},
                              {m.name: more.position_decoder(m, seed, all_trials=True, long_window=True) for m in ms}, **kw)
r = report("participation-ratio", pr, ms)
s = lg.seed_of("participation-ratio")
print("Measure (b) under each choice of item decoder and of trials for the responsive channels, seed", s)
print("\\n".join(more.participation_code(ms, s)[1]))
print("\\nMeasure (b) with the code's other choices too: axes balanced over 4 cells (V2), its responsiveness windows")
for k in lg.SEED_STEPS:
    o, l, _ = more.participation_code(ms, s + k, bal=4, code_bins=True)
    print(f"seed {s + k}", *[x for x in l if "V4" in x and "on all trials" in x], sep="\\n")''')
app('cell-096','''for bal in (8, 4):
    print(f"\\nScale of the slopes, training balanced over {bal} cells")
    print("\\n".join(mua.slope_scale(ms, lg.seed_of("fig4gh-habituation-slope"), bal)))''')
json.dump(nb,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write('\n')

p='entries/bellet-2021/control_experiment.ipynb'; nb=json.load(open(p)); C={c['id']:c for c in nb['cells']}
print({i:''.join(c['source'])[:50] for i,c in C.items() if c['cell_type']=='code'})
app('cell-006','''both, info = ctl.deviance_decoder_both(stimuli, Z, s0)
print(f"\\nvariant, trained only on images that are the last item of both XXXY and XXXX chunks ({both[2]} training trials after balancing):\\n  {info}")
print(*ctl.three_contrasts(stimuli, both[0], s0 + 1)[:1], *ctl.three_contrasts(stimuli, both[0], s0 + 1)[1], sep="\\n")''')
app('cell-009','''print("\\nvariant, trained only on images in both XXXY and XXXX:", *ctl.against_new(stimuli, both[0], s1)[1], sep="\\n")''')
app('cell-012','''print("\\nvariant, trained only on images in both XXXY and XXXX:", *ctl.declines(stimuli, both[0])[1], sep="\\n")''')
app('cell-016','''print("\\nvariant, channels ranked on one half of the chunks and tested on the other, in the same bins:")
for step in lg.SEED_STEPS:
    print(f"seed {lg.seed_of('fig6d-diverse-mua', step)}", *ctl.diverse_split(stimuli, Z, rates, new[0][3], lg.seed_of("fig6d-diverse-mua", step))[1], sep="\\n")''')
json.dump(nb,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write('\n')
E
git diff --stat
cat > $TMPDIR/nbrun.py <<'E'
from ld import *
import json, io, contextlib
from claims_mua import report
which=sys.argv[1].split(',')
nb=json.load(open('entries/bellet-2021/reproduce_bellet_2021.ipynb'))
ms=[L(n) for n in ("A11","H07")]; units=pickle.load(open(T+'/u.pkl','rb'))
for c in nb['cells']:
    if c['id'] in which:
        t=time.time(); print('#####',c['id']); exec(''.join(c['source'])); print('time',round(time.time()-t),flush=True)
E
PY=executed/bellet-2021/.venv/bin/python
(timeout 500 $PY $TMPDIR/nbrun.py cell-019,cell-022,cell-029,cell-096,cell-101 > $TMPDIR/n1.log 2>&1 & timeout 500 $PY $TMPDIR/nbrun.py cell-075,cell-105,cell-108,cell-111 > $TMPDIR/n2.log 2>&1 & wait); cat $TMPDIR/n1.log | cut -c1-600; date -u
```

**Agent calls Bash**

```bash
cut -c1-520 $TMPDIR/n2.log
```

```
{'cell-001': 'import os\nos.environ["OMP_NUM_THREADS"] = "1"  # m', 'cell-002': 'print("\\n".join(notes))\nt, k = stimuli, ctl.masks(', 'cell-004': 's0 = lg.seed_of("fig6b-deviance-decoder")\nfits = [', 'cell-006': 'show("fig6b-deviance-decoder", [ctl.three_contrast', 'cell-009': 's1 = lg.seed_of("fig6c-deviance-not-adaptation")\nn', 'cell-012': 'show("fig6a-change-response-declines", [ctl.declin', 'cell-014': '# Figure: the three contrasts of Figure 6B with th', 'cell-016': 'show("fig6d-diverse-mua", [ctl.diverse(stimuli, ra', 'cell-019': 's2 = lg.seed_of("figs6-change-decoder")\nres = []\nf', 'cell-021': 'print(f"notebook time {(time.time() - started) / 6'}
 entries/bellet-2021/claims_more.py              |  64 ++++++++++++-
 entries/bellet-2021/claims_mua.py               | 122 +++++++++++++++++++++---
 entries/bellet-2021/control.py                  |  35 +++++++
 entries/bellet-2021/control_experiment.ipynb    |  16 +++-
 entries/bellet-2021/localglobal.py              |  13 ++-
 entries/bellet-2021/reproduce_bellet_2021.ipynb |  31 ++++--
 6 files changed, 248 insertions(+), 33 deletions(-)
##### cell-019
fig2d-selectivity-types | seed 2173835558: partially_reproduced
  BH, subsampled: 70 neurons ([11, 11, 10, 12, 13, 13] per session); non-linear mixed 52.5, linear mixed 10.4, classical 28.6, not selective 8.5%; 0 of 4 within tolerance
  BH, all test trials: 70 neurons ([11, 11, 10, 12, 13, 13] per session); non-linear mixed 83.1, linear mixed 12.7, classical 4.2, not selective 0.0%; 0 of 4 within tolerance (variant)
  Holm-Sidak, subsampled: 70 neurons ([11, 11, 10, 12, 13, 13] per session); non-linear mixed 25.3, linear mixed 5.6, classical 36.8, not selective 32.4%; 2 of 4 within tolerance
  Holm-Sidak, all test trials: 70 neurons ([11, 11, 10, 12, 13, 13] per session); non-linear mixed 62.0, linear mixed 19.4, classical 14.1, not selective 4.4%; 0 of 4 within tolerance (variant)
Outcome under the five seeds: partially_reproduced, partially_reproduced, part
[... 122 more lines not kept]
```

```
##### cell-075
participation-ratio | seed 1196181273: partially_reproduced
  (b) BH, A11: stimulus 74 [73], context 71 [72], local 73 [72], global 74 [74], item 1 79 [74], item 2 74 [72], item 3 73 [74], item 4 74 [72]; global at the local peak bin, as the code: 71
  (a) BH, A11: stimulus 51 [73], context 22 [72], local 56 [72], global 11 [74], item 1 33 [74], item 2 13 [72], item 3 12 [74], item 4 24 [72]
  (b) BH, H07: stimulus 72 [74], context 70 [73], local 67 [69], global 70 [69], item 1 62 [70], item 2 58 [70], item 3 62 [67], item 4 62 [66]; global at the local peak bin, as the code: 68
  (a) BH, H07: stimulus 52 [74], context 28 [73], local 43 [69], global 12 [69], item 1 31 [70], item 2 20 [70], item 3 17 [67], item 4 19 [66]
    (a) BH: 0 of 16 within 10%
    (b) BH: 14 of 16 within 10%
  (b) Holm-Sidak, A11: stimulus 75 [73], context 71 [72], local 74 [72], global 73 [74], item 1 78 [74], item 2 74 [72], item 3 72 [74], item 4 74 [72]; global at the local peak bin, as the code: 70
  (a) Holm-Sidak, A11: stimulus 51 [73], context 18 [72], local 55 [72], global 10 [74], item 1 26 [74], item 2 8 [72], item 3 7 [74], item 4 19 [72]
  (b) Holm-Sidak, H07: stimulus 74 [74], context 71 [73], local 68 [69], global 71 [69], item 1 63 [70], item 2 59 [70], item 3 63 [67], item 4 61 [66]; global at the local peak bin, as the code: 72
  (a) Holm-Sidak, H07: stimulus 53 [74], context 22 [73], local 42 [69], global 8 [69], item 1 28 [70], item 2 15 [70], item 3 14 [67], item 4 18 [66]
    (a) Holm-Sidak: 0 of 16 within 10%
    (b) Holm-Sidak: 14 of 16 within 10%
Outcome under the five seeds: partially_reproduced, partially_reproduced, reproduced, partially_reproduced, partially_reproduced
  ('a', 'BH'):  range of the measured values over the seeds: 50.36 to 52.81; 22.36 to 24.55; 54.87 to 56.47; 9.514 to 11.82; 32.75 to 34.8; 12.52 to 15.94; 9.7 to 12.27; 21.22 to 25.59; 51.56 to 57.33; 21.71 to 27.75; 40.92 to 43.66; 11.79 to 14.35; 30.54 to 35.37; 15.29 to 20.04; 11.
[... 133 more lines not kept]
```

**Agent**

All outcomes hold. The participation ratio now becomes seed-sensitive. I'm writing the conclusions, then starting the clean run.

**Agent calls Bash**

```bash
cat > $TMPDIR/concl.py <<'E'
import json
def load(p): return json.load(open(p))
def save(p,nb): json.dump(nb,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write('\n')
p='entries/bellet-2021/reproduce_bellet_2021.ipynb'; nb=load(p); C={c['id']:c for c in nb['cells']}
def rep(i,a,b):
    t=''.join(C[i]['source']); assert t.count(a)==1,(i,a,t.count(a)); C[i]['source']=t.replace(a,b).splitlines(True)
def app(i,t): C[i]['source']=(''.join(C[i]['source']).rstrip('\n')+'\n'+t.strip('\n')).splitlines(True)
app('cell-020','''
The selection of neurons differs a little from the code's, which prints 67. The bin indices of the code come
to windows of -0.3 to -0.025 s and 1.75 to 2.025 s, the second starting 50 ms before the last onset, where
the criterion asks for the 300 ms before the sequence and after the last onset. With the code's windows 68
neurons are responsive (11, 12, 10, 13, 11, 11 against its 11, 12, 9, 13, 11, 11; the extra one, channel 20
of 20200305, has p = 0.048), and three of four shares are within tolerance: 26.6, 2.9, 36.4 and 34.1%. The
classical share misses by 0.1 points, and two of the five seeds would give a full reproduction. The criterion's
windows decide.''')
app('cell-023','''With the windows the code's bin indices come to, the order is the same.''')
app('cell-030','''
Random folds put trials of the same four blocks in training and in test. As a check that the paper does not
make, axes were fitted on the two blocks that start with one image and tested on the other two. Context is
then not decoded before the sequence (mean AUROC 0.505 and 0.484, no significant bin). From 0 to 1.8 s it is
at 0.543 in monkey A (62 of 72 bins, but above 0.5 in only 3 of 6 sessions, p = 0.29 across sessions) and at
0.500 in monkey H (no bin). This check is hard on the claim, since the axis must also generalize over the
image, and in most sessions the blocks run xY, xx, xx, xY, so a steady drift lowers the AUROC. It does not show
that the decoding above is drift. It does show that the decoding above, before the sequence above all, cannot be
told from differences between single blocks.''')
app('cell-033','''The T of that row is -8.7 here and -8.13 over 0 to 1.5 s, against -7.97. So the paper's rates of
Table S3 seem to come from a window that ends before 1.8 s, which the Methods do not say; the counts stay close
to the paper's with either.''')
app('cell-063','''One detail of the legend of Figure S4 is not seen: it has the response to rare xx trials
earlier in monkey H than in monkey A, and here it starts later (0.175 against 0.100 s).''')
app('cell-069','''The legend finds the reversed effect significant in monkey A only; here monkey H is
also below 0.5, from 1.200 to 1.400 s. The positive cluster of monkey H runs to 0.325 s, past the 0.2 s that
bounds its early phase.''')
C['cell-076']['source']='''**Result: partially reproduced.** With the code's measure (b), 14 of 16 values are within 10% of the
paper's: all eight of monkey A (71 to 79%) and, in monkey H, the four regression subspaces (67 to 72%) and
items 3 and 4 (62%). Items 1 and 2 of monkey H are lower (62 and 58%, against 70%). With the measure the
Methods describe (a), none is: the share of significant sites is 11 to 56% in monkey A and 12 to 52% in monkey
H. These are the values with Benjamini-Hochberg; Holm-Sidak also gives 14 and 0.

The outcome depends on the seed: one of the other four brings all 16 within 10%, and would be a full
reproduction. For (b) the item coefficients are those of the code's own decoder (575 ms, all trials), which
its notebook loads. An earlier version of this notebook took the decoder of the Methods (300 ms, test trials),
with which 12 or 13 of 16 are within 10%. With the responsive channels taken from all completed trials, as in
the code, 14 or 15 are. With every choice of the code (also V2 and its responsiveness windows) 15 are under
this claim's seed, and all 16 are under each of the other four seeds with one of the two corrections. So the
printed values come from the code's measure, and what is missed here is within its spread over random folds.'''.splitlines(True)
app('cell-092','''The drop of fig4ef-context-weakened is itself not seen among those isolated deviants except in
this case.''')
C['cell-095']['source']='''**Result: partially reproduced.** The separation of xY and xx blocks grows over habituation in both
monkeys (Z = 8.15 and 9.60), but the slopes are about twice the paper's: 0.0127 and 0.0064 per trial
with unscaled axes, against 0.0069 and 0.0031, and larger with unit axes. The outcome is the same under all
five seeds. The next cell shows that the difference is a scale factor, not another effect. With training
balanced as in the code the Z values are 8.84 and 8.76, close to the paper's 8.87 and 8.65, while the slopes
are 1.93 and 2.04 times the paper's. Halving the difference between blocks gives 0.0067 and 0.0032 (0.0063 and
0.0032 with the balance used here), inside the paper's intervals. Regressors of 0 and 1 in place of -1 and 1
would double the slopes. Neither the Methods nor the code halves the difference, so this does not change the
outcome.'''.splitlines(True)
app('cell-102','''
The two monkeys differ in strength. In monkey A the rise over the first three items is 1.26 (95% interval over
trials 1.13 to 1.39) and positive in 6 of 6 sessions. In monkey H it is 0.027 (-0.063 to 0.117, p = 0.56) and
positive in 6 of 10 sessions, so it is not told from zero. The criterion compares means and asks for no
test. The other comparison, with frequent xY trials, is clear in both (p < 1e-21).''')
C['cell-106']['source']='''**Result: reproduced.** Context axes from one session decode context in sessions with another image
pair during the first three items, in both monkeys, but weakly: peak AUROC 0.566 in monkey A and
0.521 in monkey H (0.592 and 0.533 for the same pair). All five seeds and variant V3 agree.

The surrogates were built in two ways, since projections of one test session on several axes are correlated.
With one set of shuffles shared by all training axes, 71 of 72 bins are significant in monkey A and 41 in
monkey H; with separate shuffles for each pair of sessions, as in the code, 71 and 46. The outcome is the same
with both. The correlation between projections is small on average (0.09 and 0.03), so the shared
shuffles are hardly wider (SD 0.0026 against 0.0025 in monkey H). The effect in monkey H is small and not
consistent over sessions: the mean AUROC of the period is above 0.5 in 7 of 10 test sessions, and the sessions do
not differ from 0.5 as a group (p = 0.24; monkey A p = 0.043).'''.splitlines(True)
app('cell-109','''Here the projections on different axes correlate more (0.66 and 0.22), and shared
shuffles are wider than separate ones, but every bin after the onset is significant with both.''')
app('cell-112','''The outcome is the same with shared and with separate shuffles.''')
rep('cell-114','''second. No code is published for the aborted trials and the cross-condition decoder.''','''second. No code is published for the aborted trials and the cross-condition decoder. For decoding across
sessions the label shuffles were shared by all training axes of a test session, and also drawn separately for
each pair as in the code; the outcomes are the same.''')
rep('cell-114','''**Seeds.** The outcomes of fig3ej-global-deviance, figs4cd-global-deviance-by-sequence,
figs4ef-cross-condition and fig4ef-context-weakened are not the same under all five seeds.''','''**Seeds.** The outcomes of fig3ej-global-deviance, figs4cd-global-deviance-by-sequence,
figs4ef-cross-condition, fig4ef-context-weakened and participation-ratio are not the same under all five seeds.

**Where support is thin.** Three outcomes meet their criterion with little margin or on a test that leaves
something open. Context decoding uses folds that mix trials of the same blocks, and with whole blocks held out it
is not seen before the sequence (fig3ch-global-context; fig4a-d-context-after-any-trial uses the same axes). In
monkey H the generalization of context over sessions is small (fig5-generalization-context), and the further
deviation of rare xx trials is not told from zero (fig4ij-rare-xx-extra-deviation).''')
save(p,nb)

p='entries/bellet-2021/control_experiment.ipynb'; nb=load(p); C={c['id']:c for c in nb['cells']}
app('cell-007','''
The Methods say that only images that occur in XXXY and in XXXX chunks were used for training, "resulting in 757
unique images". The code has no such restriction, and neither has this decoder: 757 is the number of images at the
last item of any chunk, and only 38 images are the last item of both kinds. A decoder trained on those 38 has 80
training trials. Its three contrasts are still significant, with lower peaks (0.659, 0.602 and 0.584).''')
app('cell-010','''With training restricted to the 38 images that are in both XXXY and XXXX chunks,
the peak is 0.585 and not significant. That decoder has 80 training trials, against 860.''')
app('cell-013','''With the restricted training of the variant, the peaks also fall at each step.''')
app('cell-017','''
Two cautions. Channels are ranked by a decoder fitted on the trials that are then tested. When they are ranked on
one half of the chunks and tested on the other, at least one of the lowest five fires less at p < 0.01 in 9 of
10 splits, and at least one of the highest five fires more in all 10. And most channels that change fire more
to the deviant (22 against 3), so the few that fire less, channels 23 and 54 above all, carry the claim.''')
save(p,nb)
E
python3 $TMPDIR/concl.py
sed -i 's/^    lines.append(f"  outcome with shared/    lines.append(f"  outcome with shared/' entries/bellet-2021/claims_mua.py
python3 - <<'E'
p='entries/bellet-2021/entry.yaml'; s=open(p).read(); s=s.replace("runtime_minutes: 8","runtime_minutes: 12").replace("runtime_minutes: 18","runtime_minutes: 19"); open(p,'w').write(s)
E
python tools/entry.py check entries/bellet-2021 | tail -5; date -u
(time timeout 5400 python tools/entry.py all entries/bellet-2021) 2>&1 | tail -15; date -u
```

```
0 error(s)
Tue Dec 22 09:54:06 UTC 2026
Installed kernelspec registry-bellet-2021 in executed/bellet-2021/.venv/share/jupyter/kernels/registry-bellet-2021
0 error(s)
pass  reproduce_bellet_2021.ipynb  (595 s)
pass  control_experiment.ipynb  (1232 s)

real	30m43.877s
user	76m37.019s
sys	2m9.030s
Tue Dec 22 10:24:50 UTC 2026
[This command modified 1 file you've previously read: entries/bellet-2021/claims_mua.py. Call Read before editing.]
```

**Agent**

The clean run passed (10 and 21 minutes). Checking that existing numbers didn't move and that the new conclusions match the executed outputs.

**Agent calls Bash**

```bash
cd $TMPDIR; R=
sed 's/6000/60000/' dump.py > dump2.py
python3 dump2.py $R/executed/bellet-2021/reproduce_bellet_2021.ipynb 0 300 > A2.txt; python3 dump2.py $R/executed/bellet-2021/control_experiment.ipynb 0 300 > C2.txt
echo "--- lines of old outputs missing in new:"; cat a.txt b.txt | grep "^  \|^Outcome" | sort -u > o1; sort -u A2.txt > o2; comm -23 o1 o2 | cut -c1-260
echo ---control; grep "^  \|^Outcome" c.txt | sort -u > o3; sort -u C2.txt > o4; comm -23 o3 o4 | cut -c1-200
echo "--- new cached logs vs executed:"; cat n1.log n2.log | grep "^  " | sort -u > o5; comm -23 o5 o2 | cut -c1-200
grep -n "variant" -A6 C2.txt | grep -v "^--$" | cut -c1-420 | sed -n 1,70p; grep -n "notebook time" A2.txt C2.txt; tail -20 A2.txt; ls executed/bellet-2021
```

```
--- lines of old outputs missing in new:
    (b) BH: 12 of 16 within 10%
    (b) Holm-Sidak: 12 of 16 within 10%
    return more.participation(ms, seed, {m.name: more.position_decoder(m, seed) for m in ms}, **kw)
  ('a', 'Holm-Sidak'):  range of the measured values over the seeds: 47.69 to 51.11; 16.14 to 18.96; 52.62 to 54.68; 5.226 to 10.22; 25.64 to 28.51; 7.779 to 11.82; 5.635 to 8.206; 17.62 to 21.18; 53.29 to 57.16; 16.5 to 23.82; 39.25 to 43.52; 7.687 to 9.933; 
  ('b', 'BH'):  range of the measured values over the seeds: 69.57 to 74.46; 70.73 to 73.57; 69.26 to 73.89; 71.55 to 75.54; 73.75 to 76.34; 69.35 to 72.78; 67.17 to 74.87; 67.21 to 73.47; 70.48 to 76.54; 68.32 to 72.97; 65.92 to 70.79; 66.21 to 72.37; 56.1 to
  ('b', 'Holm-Sidak'):  range of the measured values over the seeds: 68.74 to 75.19; 71.12 to 73.46; 68.73 to 73.84; 71.16 to 75.31; 71.95 to 76.29; 67.95 to 73.73; 66.88 to 74.55; 65.41 to 72.53; 72.23 to 77.54; 69.71 to 77.12; 68.49 to 73.15; 67.48 to 71.92;
  (b) BH, A11: stimulus 74 [73], context 71 [72], local 73 [72], global 74 [74], item 1 74 [74], item 2 70 [72], item 3 72 [74], item 4 72 [72]; global at the local peak bin, as the code: 71
  (b) BH, H07: stimulus 72 [74], context 70 [73], local 67 [69], global 70 [69], item 1 59 [70], item 2 55 [70], item 3 54 [67], item 4 58 [66]; global at the local peak bin, as the code: 68
  (b) Holm-Sidak, A11: stimulus 75 [73], context 71 [72], local 74 [72], global 73 [74], item 1 72 [74], item 2 70 [72], item 3 71 [74], item 4 71 [72]; global at the local peak bin, as the code: 70
  (b) Holm-Sidak, H07: stimulus 74 [74], context 71 [73], local 68 [69], global 71 [69], item 1 60 [70], item 2 61 [70], item 3 55 [67], item 4 59 [66]; global at the local peak bin, as the code: 72
  A11, different pair (6 test sessions): significant above 0.5 0.025 to 1.400 s; peak 0.979 at 0.175 s (sessions 0.95 to 1.00)
  A11, different pair (6 test sessions): significant above 0.5 0.025 to 1.400 s; peak 0.979 at 0.
[... 127 more lines not kept]
```

**Agent**

Only logistic-regression results moved, in the last digits (a different CPU). Checking whether any quoted number needs updating.

**Agent calls Bash**

```bash
cd $TMPDIR; for k in figs4ef-cross fig3bg-serial fig3bg-first figs3-last; do grep -n "^$k.* | seed" -A22 A2.txt | grep "range of\|measured values under\|Outcome under\|  A11\|  H07\| AUROC 0.3" | cut -c1-560 | head -20; done; cd - ; grep -rn "0.5668\|0.567, 0.538" attempts/bellet-2021-01.yaml | head
python3 - <<'E'
import yaml
p='attempts/bellet-2021-01.yaml'; s=open(p).read(); d=yaml.safe_load(s)
o=yaml.safe_dump(d,sort_keys=False,width=100,allow_unicode=True)
import difflib
print(len([l for l in difflib.unified_diff(s.splitlines(),o.splitlines(),n=0)]))
E
curl -sS -m 40 "https://core.kg.ebrains.eu/v3/health" | head -c 200; curl -sS -m 40 "https://search.kg.ebrains.eu/api/groups/public/search?q=CJ9N-6CZ" | head -c 300; curl -sS -m 40 -L "https://doi.org/api/handles/10.25493/CJ9N-6CZ" | head -c 600; curl -sS -m 40 "https://api.datacite.org/dois/10.25493/cj9n-6cz" | python3 -c "import json,sys; a=json.load(sys.stdin)['data']['attributes']; print({k:a[k] for k in ('titles','version','relatedIdentifiers','versionCount','versionOfCount','registered','updated','url')})"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
grep -n "def .*hash" -A40 tools/entry.py | head -90; curl -sS -m 40 "https://api.datacite.org/dois?query=titles.title:%22local-global%20no-report%22&page%5Bsize%5D=10" | python3 -c "import json,sys; [print(x['id'],x['attributes']['titles'][0]['title'],x['attributes']['registered']) for x in json.load(sys.stdin)['data']]"; grep -n '"proposed"\|"seed_sensitive"\|"deviations"' schemas/attempt.schema.json; date -u
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
python3 - <<'E'
import json
p='entries/bellet-2021/reproduce_bellet_2021.ipynb'; nb=json.load(open(p)); C={c['id']:c for c in nb['cells']}
def rep(i,a,b):
    t=''.join(C[i]['source']); assert t.count(a)==1,(i,a,t.count(a)); C[i]['source']=t.replace(a,b).splitlines(True)
rep('cell-000','data proxy. It is the only version found (its record is titled v1 and no other is registered), and so the one\npinned.','data proxy. It is the only version found (its record is titled v1, and DataCite lists no other DOI for the\ndataset), and so the one pinned.')
rep('cell-030','''It does not show
that the decoding above is drift. It does show that the decoding above, before the sequence above all, cannot be
told from differences between single blocks.''','''So it
does not show that the decoding with random folds is drift. It shows that this decoding, most of all before the
sequence, cannot be told from differences between single blocks.''')
json.dump(nb,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write('\n')
p='entries/bellet-2021/entry.yaml'; s=open(p).read(); s=s.replace("runtime_minutes: 12","runtime_minutes: 10").replace("runtime_minutes: 19","runtime_minutes: 21"); open(p,'w').write(s)
p='entries/bellet-2021/README.md'; s=open(p).read()
s=s.replace("dataset, about 8 minutes","dataset, about 10 minutes").replace("S6, about 18 minutes","S6, about 21 minutes")
s=s.replace('''The attempt record, with''','''Five outcomes change under some of the five seeds: fig3ej-global-deviance,
figs4cd-global-deviance-by-sequence, figs4ef-cross-condition, fig4ef-context-weakened and participation-ratio.
In monkey H, context generalizes over sessions only weakly, and the further deviation of rare xx trials is not
told from zero. Context decoding uses folds that mix trials of the same blocks; with whole blocks held out it is
not seen before the sequence.

The attempt record, with''')
open(p,'w').write(s)
E
grep -rn "—\|\brather\b" entries/bellet-2021/*.{py,ipynb,md} | head; git diff entries/bellet-2021/README.md entries/bellet-2021/entry.yaml | grep "^[+-]"
python tools/entry.py check entries/bellet-2021 | tail -2; date -u
(time timeout 5400 python tools/entry.py all entries/bellet-2021) 2>&1 | tail -8; date -u
```

```
--- a/entries/bellet-2021/README.md
+++ b/entries/bellet-2021/README.md
+Five outcomes change under some of the five seeds: fig3ej-global-deviance,
+figs4cd-global-deviance-by-sequence, figs4ef-cross-condition, fig4ef-context-weakened and participation-ratio.
+In monkey H, context generalizes over sessions only weakly, and the further deviation of rare xx trials is not
+told from zero. Context decoding uses folds that mix trials of the same blocks; with whole blocks held out it is
+not seen before the sequence.
+
-- `reproduce_bellet_2021.ipynb`: all claims on the EBRAINS dataset, about 8 minutes.
-- `control_experiment.ipynb`: Figures 6 and S6, about 18 minutes. It streams 7.3 GB and holds up to
+- `reproduce_bellet_2021.ipynb`: all claims on the EBRAINS dataset, about 10 minutes.
+- `control_experiment.ipynb`: Figures 6 and S6, about 21 minutes. It streams 7.3 GB and holds up to
--- a/entries/bellet-2021/entry.yaml
+++ b/entries/bellet-2021/entry.yaml
-  runtime_minutes: 8
+  runtime_minutes: 10
-  runtime_minutes: 18
+  runtime_minutes: 21
0 error(s)
Tue Dec 22 10:26:21 UTC 2026
[... 9 more lines not kept]
```

**Agent**

The final run passed. Now the attempt record: notes, deviations, findings and the round-1 verification.

**Agent calls Bash**

```bash
cat > $TMPDIR/rec.py <<'E'
import yaml,re,subprocess
p='attempts/bellet-2021-01.yaml'
d=yaml.safe_load(subprocess.check_output(['git','show','HEAD:'+p]))
O={o['claim']:o for o in d['outcomes']}
def note(c,t): O[c]['notes']=O[c]['notes'].rstrip()+' '+' '.join(t.split())
def dev(c,t): O[c].setdefault('deviations',[]).append(' '.join(t.split()))
def sub(c,a,b,key='notes'):
    assert O[c][key].count(a)==1,(c,a); O[c][key]=O[c][key].replace(a,b)
note('fig2d-selectivity-types','''With the windows that the code's bin indices come to, a variant, 68 neurons are responsive and three
of four shares are within tolerance (26.6, 2.9, 36.4 and 34.1%; the classical share misses by 0.1 points), and two of the five seeds
would give a full reproduction.''')
D=O['fig2d-selectivity-types']['deviations']; assert D[1].startswith('70 neurons')
D[1]=("70 neurons pass the responsiveness test here; the paper's code prints 67 and Table S1 lists 66. The bin indices of the code (Figure 2.ipynb) come to windows of -0.3 to -0.025 s "
      "and 1.75 to 2.025 s, the second starting 50 ms before the last onset. The windows of the criterion decide; those of the code, which give 68 neurons, are a variant.")
note('fig2-selectivity-variables','The order also holds with the windows that the bin indices of the code come to.')
note('fig3ch-global-context','''With axes fitted on two blocks and tested on the two others, a check that is not in the paper, context is not
decoded before the sequence (mean AUROC 0.505 and 0.484, no significant bin). From 0 to 1.8 s it is at 0.543 in monkey A (62 of 72 bins, above 0.5 in 3 of 6
sessions, p = 0.29 across sessions) and 0.500 in monkey H (no bin). That check also asks the axis to generalize over the image, and the usual order of the blocks (xY, xx,
xx, xY) makes a steady drift lower the AUROC. The outcome follows the criterion; the decoding with random folds cannot be told from differences between single blocks.''')
dev('fig3ch-global-context','''As in the paper, folds are drawn from shuffled trials, so trials of the same four blocks are in training and test. Whole blocks held out is a
variant that does not decide.''')
note('fig4a-d-context-after-any-trial','''The axes are those of fig3ch-global-context, whose folds mix trials of the same blocks, so the caution given there holds here too.''')
sub('tables3-s4-context-channels','(4.14 and 6.29);','(4.14 and 6.29), and T is -8.13 and -8.70 against the paper\'s -7.97;')
note('figs4cd-global-deviance-by-sequence','''The legend of Figure S4 has the response to rare xx trials earlier in monkey H than in monkey A; here it starts later (0.175
against 0.100 s). The criterion does not test this.''')
note('figs4gh-local-axis-no-global','''The legend finds the reversed effect significant in monkey A only; here monkey H is also below 0.5, from 1.200 to 1.400 s. The positive
cluster of monkey H runs to 0.325 s.''')
o=O['participation-ratio']; o['measured']=[74,72,71,70,73,67,74,70,79,62,74,58,73,62,74,62]; o['seed_sensitive']=True
o['notes']=' '.join('''With the code's measure (b), 14 of 16 values are within 10% of the paper's: all eight of monkey A (71 to 79%) and, in monkey H, the
four regression subspaces (67 to 72%) and items 3 and 4 (62%). Items 1 and 2 of monkey H are lower (62 and 58%, against 70%). With the measure the Methods describe (a), none is: the
share of significant sites is 11 to 56% in monkey A and 12 to 52% in monkey H. These values are with Benjamini-Hochberg; Holm-Sidak also gives 14 and 0. The outcome depends on the seed. Over the five
seeds, 14, 13, 15, 14 and 15 of 16 values are within 10% with Benjamini-Hochberg and 14, 13, 16, 15 and 15 with Holm-Sidak, so the third seed would be a full reproduction. The values of (b) range from
69.3 to 78.6% in monkey A, and in monkey H from 65.9 to 76.5% for the regression subspaces and 54.1 to 67.6% for the item positions (Benjamini-Hochberg). With every choice of the code (item decoder, all
completed trials for the responsive channels, its windows and 4 balanced cells), 15 of 16 are within 10% under this claim's seed, and all 16 under each of the other four seeds with one of the
two corrections. With the item decoder of the Methods, used before the first verification, 12 or 13 are.'''.split())
o['deviations']+=[' '.join('''For (b) the item coefficients are those of the code's own decoder (V4, 575 ms and all completed trials), which Figure 3_supplement.ipynb loads
(ItemNumber_Coef). The decoder of the Methods (300 ms, test trials) is shown as a variant.'''.split()),
 ' '.join('''Responsive channels are those of tables3-s4-context-channels, on test trials, as the criterion asks. The code takes them from all completed trials; both are shown.'''.split())]
sub('fig4gh-habituation-slope','so the difference looks like a constant scale factor near 2.','''so the difference looks like a constant scale factor near 2. With the difference between blocks halved, the slopes would be 0.0063 and 0.0032 (0.0067 and
0.0032 with the balance of the code), inside the paper's intervals; regressors of 0 and 1 would double them. The unscaled axes have a mean length of 0.57 and 0.50.'''.replace('\n',' '))
dev('fig4gh-habituation-slope','Halving the difference between blocks, and regressors of 0 and 1, are shown to locate the factor. Neither the Methods nor the code does this, so they do not decide.')
note('fig4ij-rare-xx-extra-deviation','''In monkey A the rise over the first three items has a 95% interval over trials of 1.13 to 1.39 and is positive in 6 of 6 sessions. In
monkey H it is 0.027 with an interval of -0.063 to 0.117 (p = 0.56) and positive in 6 of 10 sessions, so it is not told from zero. The criterion compares means and asks for no test. The
difference from xY|xY is clear in both (p < 1e-21).''')
note('fig5-generalization-context','''These hold with label shuffles shared by all training axes of a test session (71 and 41 of 72 bins significant) and with separate shuffles for each pair of
sessions (71 and 46). Projections on two training axes correlate at 0.09 and 0.03 on average. In monkey H the effect is small and not consistent over sessions: the mean AUROC of the period is above 0.5 in 7 of
10 test sessions, and the sessions do not differ from 0.5 as a group (p = 0.24; monkey A p = 0.043).''')
note('fig5-generalization-local-deviance','With shared and with separate label shuffles every bin after the onset is significant.')
note('fig5-generalization-global-deviance','Shared and separate label shuffles give the same outcome.')
for c in ('context','local-deviance','global-deviance'):
    dev('fig5-generalization-'+c,'''The surrogates use one set of label shuffles per test session for all training axes, as the Methods word it ("we generated 100 surrogate
datasets by shuffling the trial conditions of test trials", Random permutation test). The code draws new shuffles for each pair of sessions. Both were run and agree.''')
x='''The Methods say that training used only images that occur in XXXY and XXXX chunks. As in the code and in the criterion (757 images), no such restriction is applied. Training on the 38 images that are the last item of both is a variant '''
dev('fig6b-deviance-decoder',x+'(80 training trials, against 860), with the same outcome and lower peaks (0.659, 0.602 and 0.584).')
dev('fig6c-deviance-not-adaptation',x+'(80 training trials, against 860), in which the contrast peaks at 0.585 and is not significant.')
dev('fig6a-change-response-declines',x+'(80 training trials, against 860), with the same outcome.')
note('fig6d-diverse-mua','''When channels are ranked on one half of the chunks and tested on the other, at least one of the lowest five fires less at p < 0.01 in 9 of 10 splits and at
least one of the highest five fires more in all 10. Few channels fire less, channels 23 and 54 above all, so the support for diversity is thin.''')
dev('fig6d-diverse-mua','As in the code, channels are ranked by a decoder fitted on trials that are then tested. Ranking and testing on separate halves is a variant.')
F=d['findings']
def fsub(start,a,b):
    f=[f for f in F if f['statement'].startswith(start)]; assert len(f)==1 and f[0]['statement'].count(a)==1,(start,a); f[0]['statement']=f[0]['statement'].replace(a,b)
fsub('The Methods define the participation','(12 of 16 within 10%)','(14 of 16 within 10%, and all 16 under some seeds)')
fsub('The scale of the habituation','Question for','Halving the difference between xY and xx blocks would give 0.0067 and 0.0032, inside the paper\'s intervals, but neither the Methods nor the code does so. Question for')
F+=[dict(kind='code_mismatch',statement='The Methods say that the deviance decoder of the control experiment was trained only on images that occur in XXXY and XXXX chunks, "resulting in 757 unique images". '
 'In the data 757 is the number of images at the last item of any chunk, and 38 images are the last item of both XXXY and XXXX chunks. The code trains on all XXXY and XXXX chunks. '
 'With training on the 38 images, the contrast of XXXY against WXYZ (Figure 6C) is not significant.'),
 dict(kind='code_mismatch',statement='The responsiveness tests of the code (Figure 2.ipynb, Figure 3_supplement.ipynb) are meant to compare the 300 ms before the sequence with the 300 ms after the last onset. '
 'Their bin indices come to -0.3 to -0.025 s and 1.75 to 2.025 s, so the second window starts 50 ms before the last onset. The choice moves the number of responsive neurons in monkey A from 70 to 68 here (the code prints 67).')]
# verification
rep=open('transcripts/bellet-2021/verifier-1-report.md').read()
rows=dict(); 
for l in rep.splitlines():
    c=[x.strip() for x in l.replace('\\|','\0').strip('|').split('|')]
    if len(c)==3 and c[0] in O: rows[c[0]]=(c[1].replace('\0','|'),c[2].replace('\0','|'))
assert len(rows)==38
P={
'fig2d-selectivity-types':' Problem 4: neuron selection differs from the code\'s. It gives 70 responsive neurons where the code prints 67. The notebook follows the criterion\'s windows, but two values miss tolerance by only 0.1 and 0.5 points, so the difference deserves a note.',
'fig3ch-global-context':' Problem 7: random folds put trials of the same four blocks in both training and test, and the shuffles ignore slow drift. Decoding before onset could partly reflect drift. The paper does the same, but the notebook does not mention it.',
'tables3-s4-context-channels':' Problem 9: Table S3\'s first row is not matched. A window of 0 to 1.5 s fits the xx mean better. This is shown but not discussed.',
'fig3ej-global-deviance':' Problem 5: the outcome changes between seeds. The notebook prints this, and it should accompany the outcome.',
'figs4cd-global-deviance-by-sequence':' Problem 5: the outcome changes between seeds. Problem 10: the legend has the rare-xx response earlier in H than in A; here it starts at 0.175 s in H and 0.10 s in A.',
'figs4ef-cross-condition':' Problem 5: the outcome changes between seeds.',
'figs4gh-local-axis-no-global':' Problem 10: the legend finds the reversed local-axis effect significant only in A; here H is also significant at 1.2-1.4 s.',
'participation-ratio':' Problem 2: reading (b) is not fully "as in the code". The code\'s item coefficients come from its own decoder, which uses all trials and 575 ms windows (V4), and its responsive sites come from all completed trials. The outcome could change, and the mismatch is not stated.',
'fig4ef-context-weakened':' Problem 5: the outcome changes between seeds. Problem 6: the isolated-deviant variant gives not_reproduced. Only H xx blocks show the drop. The variant is outside the criterion and has far fewer trials (69-119).',
'fig4ef-context-restored':' Problem 6: the isolated-deviant variant gives not_reproduced. In H xx blocks the drop persists at trial 3 (p = 0.016). The variant is outside the criterion and has far fewer trials.',
'fig4gh-habituation-slope':' Problem 3: the twofold slope is unexplained. Under V2 the Z values nearly match the paper\'s, while the slopes are 1.9 and 2.0 times too large. That points to a scale factor, not a different effect. The notebook should say so.',
'fig5-generalization-context':' Problem 1: the surrogate null may be too narrow. Labels are shuffled independently for each training session, then averaged, while the same test trials are reused, so the true averages are correlated while the surrogates are not. It matters most here in monkey H (peak 0.521), which could fall to partial.',
'fig6b-deviance-decoder':' Problem 11: the Methods say only images occurring in both XXXY and XXXX were used for training. The notebook follows the code, which does not apply that restriction, and does not state the difference.',
'fig6d-diverse-mua':' Problem 8: channels are ranked by a decoder fitted on the trials then used for the t tests. Across all 96 channels, 22 fire more and only 3 fire less, so "far more diverse" has thin support.',
}
for c in ('figs5ab-eye-velocity-local','figs5ab-eye-velocity-global','figs5ab-deviance-without-eye-movements'):
    P[c]=' The printed columns contain no eye signal, so no part of these claims that involves eye movements can be tested.'
Rz={
'fig2d-selectivity-types':'Added the corrected p of every neuron and the shares with the exact bins of the code. Its indices come to a second window that starts 50 ms before the last onset. They give 68 neurons and three of four shares within tolerance, and a full reproduction under two of five seeds. The criterion fixes the windows, so the outcome is unchanged. The conclusion, notes and a new finding say this.',
'fig2-selectivity-variables':'Added the shares with the bins of the code; the order is the same.',
'fig3ch-global-context':'Added decoding with whole blocks held out. Context is then at chance before the sequence in both monkeys, and from 0 to 1.8 s weak in monkey A and at chance in monkey H. The conclusion, summary and notes state this and why the check is hard on the claim. The outcome follows the criterion and is unchanged.',
'fig4a-d-context-after-any-trial':'No change to the analysis. The notes now point to the block check of fig3ch-global-context, whose axes this claim uses.',
'tables3-s4-context-channels':'The conclusion compared the two windows for the mean rates, but the round 1 package leaves conclusions out. It now gives T as well (-8.13 over 0 to 1.5 s, paper -7.97) and says the paper\'s window seems to end before 1.8 s.',
'fig3ej-global-deviance':'The conclusion, the notes and the summary say that the outcome depends on the seed, and the record marks it.',
'figs4cd-global-deviance-by-sequence':'The conclusion now states the difference from the legend. The dependence on the seed is stated and marked.',
'figs4ef-cross-condition':'The dependence on the seed is stated in the conclusion and marked in the record.',
'figs4gh-local-axis-no-global':'The conclusion now says that monkey H is also significantly below 0.5 late, unlike in the legend, and that its early cluster runs to 0.325 s.',
'participation-ratio':'Reading (b) now takes the item coefficients of the code\'s decoder, and every combination of item decoder and responsive trials is shown, with the remaining choices of the code. 14 of 16 values are within 10% in place of 12, so the outcome is unchanged, but one of five seeds would now give a full reproduction and the outcome is marked seed-sensitive. With all of the code\'s choices 15 are within 10% under the claim\'s seed and all 16 under each other seed with one correction. Responsive channels stay on test trials, as the criterion asks.',
'fig4ef-context-weakened':'The dependence on the seed and the result among isolated deviants are in the conclusion and the notes. No change.',
'fig4ef-context-restored':'The result among isolated deviants is in the conclusion and the notes; the conclusion now adds that only this case shows the drop there.',
'fig4gh-habituation-slope':'Added the length of the unscaled axis per session and the slopes with a halved difference and with regressors of 0 and 1. Halving the difference puts both slopes inside the paper\'s intervals. The conclusion says that the difference is a scale factor. Neither the Methods nor the code halves it, so the outcome is unchanged.',
'fig4ij-rare-xx-extra-deviation':'Added the interval over trials and the values per session. In monkey H the rise is 0.027 (-0.063 to 0.117), positive in 6 of 10 sessions, so it is not told from zero. The criterion compares means, so the outcome is unchanged; the conclusion and the notes say this.',
'fig5-generalization-context':'Added surrogates with one set of label shuffles per test session for all training axes, with p values and the correlation between projections. The correlation is 0.09 and 0.03 on average, and the outcome is reproduced with both kinds of shuffles under all five seeds. The shared shuffles now give the stated result. The conclusion adds that in monkey H the sessions as a group do not differ from 0.5 (p = 0.24).',
'fig5-generalization-local-deviance':'Shared shuffles were added here too. The projections correlate more (0.66 and 0.22) and the null is wider, but every bin after the onset stays significant.',
'fig5-generalization-global-deviance':'Shared shuffles were added here too; the outcome is the same.',
'fig6b-deviance-decoder':'The difference is now stated, and training on images in both conditions was run. Only 38 images are the last item of both, not 757, so the Methods\' number is that of the code\'s unrestricted choice. The outcome is the same with lower peaks. Added as a finding on the paper.',
'fig6c-deviance-not-adaptation':'The training restriction of the Methods (problem 11) was run as a variant. With its 80 training trials the contrast peaks at 0.585 and is not significant. The criterion uses the 757 images of the code, so the outcome is unchanged.',
'fig6a-change-response-declines':'The training restriction of the Methods (problem 11) was run as a variant, with the same outcome.',
'fig6d-diverse-mua':'Added ranking and testing on separate halves of the chunks. At least one of the lowest five fires less in 9 of 10 splits and at least one of the highest five more in all 10. The conclusion and the notes say that support for diversity is thin.',
}
norm=lambda s:' '.join(s.split())
res=[]
for o in d['outcomes']:
    c=o['claim']; v=rows[c][0].lower(); vo='blocked' if v.startswith('blocked') else re.match(r'[a-z_]+',v).group()
    q='' if '(' not in rows[c][0] else f"Outcome given as \"{rows[c][0]}\". "
    res.append(dict(claim=c,agrees=vo==o['outcome'],outcome=vo,reason=norm(q+rows[c][1]+P.get(c,'')),response=norm(Rz.get(c,'No change.'))))
print([r['claim'] for r in res if not r['agrees']])
d['verifications']=[dict(date='2026-12-22',kind='agent',by='Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebooks)',
 reviewed='The executed notebooks with the conclusion cells and the summary removed, the helper modules, the claims file and the paper. The verifier checked the file lists of EBRAINS and Figshare for the blocked claims and tested auroc, anova2, cluster_test, bin_trials, rates_gauss, rates_moving and the null of across on synthetic inputs. It did not download the data or run the notebooks again. '
 'It found no misreading of the paper in the claims file that changes an outcome, so no question was added. It could not confirm that EBRAINS has no later version; DataCite lists one DOI for the dataset, titled v1. Its report is transcripts/bellet-2021/verifier-1-report.md.',
 results=res)]
open(p,'w').write(yaml.safe_dump(d,sort_keys=False,width=100,allow_unicode=True))
E
python3 $TMPDIR/rec.py; grep -n "—\|\brather\b" attempts/bellet-2021-01.yaml; python tools/entry.py check entries/bellet-2021; python tools/entry.py all entries/bellet-2021 | tail -4
git diff --stat; git status --short | grep -v "^??"
python3 $TMPDIR/dump2.py executed/bellet-2021/reproduce_bellet_2021.ipynb 0 300 > $TMPDIR/A3.txt; python3 $TMPDIR/dump2.py executed/bellet-2021/control_experiment.ipynb 0 300 > $TMPDIR/C3.txt
diff $TMPDIR/A2.txt $TMPDIR/A3.txt | cut -c1-200; diff $TMPDIR/C2.txt $TMPDIR/C3.txt | cut -c1-200
grep -c "lowest five" $TMPDIR/C3.txt; grep -n " 0 fire" $TMPDIR/C3.txt | cut -c1-160; date -u
```

```
[]
0 error(s)
0 error(s)
pass  reproduce_bellet_2021.ipynb  (595 s, reused)
pass  control_experiment.ipynb  (1291 s, reused)
reused the executed copies of 2026-12-22 10:58 UTC: nothing the run reads has changed since (hash f5adb7dc57f1). Nothing was executed and no environment was built; --fresh runs it again.
 attempts/bellet-2021-01.yaml                    | 475 +++++++++++++++++++++---
 entries/bellet-2021/README.md                   |  10 +-
 entries/bellet-2021/claims_more.py              |  64 +++-
 entries/bellet-2021/claims_mua.py               | 122 +++++-
 entries/bellet-2021/control.py                  |  35 ++
 entries/bellet-2021/control_experiment.ipynb    |  35 +-
 entries/bellet-2021/entry.yaml                  |   4 +-
 entries/bellet-2021/localglobal.py              |  13 +-
 entries/bellet-2021/reproduce_bellet_2021.ipynb | 138 +++++--
 9 files changed, 781 insertions(+), 115 deletions(-)
 M attempts/bellet-2021-01.yaml
 M entries/bellet-2021/README.md
 M entries/bellet-2021/claims_more.py
 M entries/bellet-2021/claims_mua.py
[... 58 more lines not kept]
```

**Agent**

Round 1 is recorded for `bellet-2021-01`. The verifier agreed with all 38 outcomes, and none changed: 28 reproduced, 6 partially reproduced, 1 not reproduced, 3 blocked. The final clean run of both notebooks passed (10 and 21 minutes) and the entry's checks report no errors. I have not committed or pushed anything.

**One flag changed.** `participation-ratio` stays partially reproduced but is now marked seed-sensitive.

**The two points that could have changed an outcome**
- **Across-session null (Figure 5):** I added label shuffles shared by all training axes, which is how the Methods word it, next to the code's separate shuffles. Both give the same outcomes. Context generalization in monkey H stays significant, but it is weak and not consistent across sessions (p = 0.24).
- **Participation ratio:** the code's measure now uses the code's own item decoder. 14 of 16 values are within tolerance, up from 12, and one of the five seeds would give a full reproduction.

**Other checks added**
- **Context decoding:** with whole blocks held out, context is not decoded before the sequence in either monkey. The check is hard on the claim, and the notebook says why. The outcome follows the criterion, but the caution is now stated.
- **Rare xx trials, monkey H:** the further deviation is 0.027, with an interval of -0.063 to 0.117, so it is not told from zero.
- **Habituation slopes:** halving the difference between blocks puts both slopes inside the paper's intervals. Neither the Methods nor the code does this, so the outcome stays partial.
- **Neuron selection:** the code's exact windows give 68 responsive neurons; the code itself prints 67.
- **Control experiment:** I tested the Methods' restriction on training images, and ranked and tested channels on separate halves of the trials. Under the restriction, the Figure 6C contrast is not significant.
- **Text:** I added the differences from the Figure S4 legend and the discussion of Table S3's first row.

**New findings about the paper**
- The "757 unique images" in the Methods is the count for any chunk. Only 38 images are the last item of both XXXY and XXXX.
- The code's responsiveness window starts 50 ms before the last onset.

**Not done**
- I added no question for a reader, because the verifier found no misreading that changes an outcome.
- The EBRAINS search service timed out for me too, so I could not check its version history there. DataCite lists only v1.

## End of run

48 turns, 143 minutes, $7.22 at API prices, result: success.
