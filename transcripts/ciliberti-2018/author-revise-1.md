# ciliberti-2018 · author-revise-1 · run 49386792810

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/ciliberti-2018/verifier-1-report.md; ls entries/ciliberti-2018 entries/ciliberti-2018/*
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
Mon Dec 14 20:49:41 UTC 2026
**A. Outcomes** (37 claims in the claims file. My outcomes: 16 reproduced, 5 partially reproduced, 9 not reproduced, 7 blocked.)

| claim | outcome | reason |
|---|---|---|
| fig1c-compression-run-decoding | blocked (other) | The compressed KDE was not implemented. The data needed (RUN1 spikes and position) are in PreprocessedDatasets, so the claim is testable. |
| fig1d-compression-map-changes | blocked (other) | Same as fig1c. The stored posteriors and bursts are present. |
| fig1e-added-latency | partially_reproduced | Cell 66: median 1.125 ms and 95th percentile 2.156 ms are within tolerance, but only for session 1 (511 detections). The criterion pools all three sessions; Events.nev for sessions 2 and 3 is said to be only in the 13–15 GB raw tars. |
| figs1-2-stress-test-scaling | blocked (data_missing) | The archive listing (filelist.txt, S3) has only 3 raw tars, 3 video tars, 3 falcon_files tars, PreprocessedDatasets and docs. There are no stress-test files at the top level (see C for the falcon tars). |
| figs1-3-run1-decoding | reproduced | Decoding cell 6: median error 6.2–7.7 cm in RUN1 under both splits and both error readings, and 6.4–7.9 cm in RUN2, all below 10 cm. |
| figs1-4-few-laps | not_reproduced | Decoding cell 8: with at most 5 laps per arm, the best RUN2 in-arm error is 12.08, 15.05 and 12.59 cm, all above 10 cm. |
| reference-burst-counts | reproduced | Cell 18, span of 750 bins: 3463 / 1319 / 2144, all within tolerance. |
| reference-burst-durations | reproduced | Cell 21, span of 750 bins: 9 of 9 within tolerance. |
| table1-bursts-per-epoch | reproduced | Cell 23: 18 of 18, and the RUN2 rate is above the REST rate in every session. |
| run2-bursts-at-reward | partially_reproduced | Cell 26: 0.676 of bursts with known position, but only 0.374 of all bursts. Position is unknown for 975 of 2185 bursts, so the denominator decides the outcome. |
| online-hits-in-bursts | reproduced | Cell 29: 2123 hits, 0.874 inside
[... 69 more lines not kept]
```

```
Exit code 1
bwrap: Can't get type of source .git/config.worktree.lock: No such file or directory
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

**Agent calls Bash**

```bash
ls attempts | grep cilib; ls transcripts/ciliberti-2018; ls executed/ciliberti-2018 2>/dev/null; wc -l attempts/ciliberti-2018-01.yaml entries/ciliberti-2018/*; cat entries/ciliberti-2018/entry.yaml; ls questions | grep cilib
```

```
ciliberti-2018-01.yaml
author-report.md
author.md
claims-check-report.md
claims-check.md
claims-report.md
claims.md
verifier-1-report.md
verifier-1.md
decoding_ciliberti_2018.ipynb
reproduce_ciliberti_2018.ipynb
result.json
   727 attempts/ciliberti-2018-01.yaml
    61 entries/ciliberti-2018/README.md
   388 entries/ciliberti-2018/decoding_ciliberti_2018.ipynb
    26 entries/ciliberti-2018/entry.yaml
   689 entries/ciliberti-2018/hc19.py
  2078 entries/ciliberti-2018/reproduce_ciliberti_2018.ipynb
     9 entries/ciliberti-2018/requirements.in
  1712 entries/ciliberti-2018/requirements.lock.txt
[... 27 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/ciliberti-2018-01.yaml
```

```
<persisted-output>
Output too large (31.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/763cc405-2116-43c8-80ba-c16310cf8088/tool-results/bypmrc95t.txt

Preview (first 2KB):
schema_version: 3
id: ciliberti-2018-01
datasets:
- archive: crcns
  id: hc-19
  version: unversioned
  doi: 10.6080/K0PN93T4
  relation: primary
paper: doi:10.7554/elife.36275
date: 2026-12-14
entry: ciliberti-2018
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 36 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/763cc405-2116-43c8-80ba-c16310cf8088/tool-results/bypmrc95t.txt"
}
```

```
1	schema_version: 3
2	id: ciliberti-2018-01
3	datasets:
4	- archive: crcns
5	  id: hc-19
6	  version: unversioned
7	  doi: 10.6080/K0PN93T4
8	  relation: primary
9	paper: doi:10.7554/elife.36275
10	date: 2026-12-14
11	entry: ciliberti-2018
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-5
19	    protocol: pilot-20
20	  runner:
[... 708 more lines not kept]
```

**Agent calls Bash**

```bash
cat transcripts/ciliberti-2018/author-report.md; ls -la executed/ciliberti-2018; cat executed/ciliberti-2018/result.json | head -50; ls paper
```

```
The entry is written, locked and checked (0 errors), and both notebooks run clean from a fresh environment. The handover files are in `executed/ciliberti-2018/handover/`. Of the 37 claims, 18 are reproduced, 8 partially reproduced, 4 not reproduced and 7 blocked.

**1. Outcomes**

| Claim | Outcome |
|---|---|
| reference-burst-counts, reference-burst-durations, table1-bursts-per-epoch | reproduced |
| run2-bursts-at-reward | reproduced (only bursts whose start has a tracked position) |
| online-hits-in-bursts, fig2a-detections-after-onset, table2-out-of-burst-rate, run2-false-positives-moving | reproduced |
| content-accuracy, table2-content-accuracy-per-epoch | reproduced |
| fig4cd-detection-latency, latency-replay-bursts, latency-long-bursts, table2-latency-per-epoch | reproduced |
| fig1e-added-latency | reproduced (session 1 only, assumed) |
| fig4b-sensitivity-specificity | reproduced (assumed) |
| figs5-3-window-tradeoff, figs1-3-run1-decoding, figs6-2-mua-sharpness-separation | reproduced |
| replay-fraction, fig2bd-detected-bursts-higher-scores, fig4b-for-fdr, fig4b-unbiased-measures-above-chance, figs5-thresholds-tradeoff, table4-run2-lower-mua | partially reproduced |
| table1-replay-per-epoch, table3-performance-per-epoch, table4-rest-suboptimal, figs5-accuracy-latency-unaffected, figs1-4-few-laps | not reproduced |
| figs1-2-stress-test-scaling | blocked: data_missing |
| fig6a-tetrodes-improve-detection, fig6a-latency-and-nonburst, figs6-1-sensitivity-drives-mcc, fig6bc-run-decoding-weak-predictor | blocked: too_large (about 68 min estimated) |
| fig1c-compression-run-decoding, fig1d-compression-map-changes | blocked: other (compressed decoder not reimplemented) |

[... 60 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "add_argument\|def cmd_\|fresh\|--only\|notebook" tools/entry.py | head -60
```

```
6:    python tools/entry.py run   entries/<name>   # execute every notebook from a clean environment
17:- every notebook in the directory is listed in entry.yaml, and exists;
18:- notebooks are committed without outputs;
20:- each notebook, or a helper it imports, names the dataset the entry uses (its identifier and version);
21:- each notebook has a cell tagged `sanity` that prints what was loaded;
22:- no notebook or helper embeds a large literal array or an encoded image, or
25:`run` builds a fresh virtual environment from the lock file and executes each
26:notebook through a Jupyter kernel installed in that environment, in the entry
28:go to --output-dir (default: executed/<name>/, which git ignores). A notebook
33:so, without executing anything; --fresh executes all the same.
36:(docs/protocol.md): the executed notebooks with the conclusions removed (every
175:def code_of(notebook_path: Path) -> str:
176:    nb = nbformat.read(notebook_path, as_version=4)
191:    listed = [n["path"] for n in entry.get("notebooks", [])]
194:        report.error(rel / name, "notebook is not listed in entry.yaml")
196:        report.error(rel / "entry.yaml", f"listed notebook {name!r} does not exist")
238:            report.error(rel / name, "commit notebooks without outputs (clear them before committing)")
244:                report.error(rel / name, f"neither the notebook nor a helper names dataset {dandiset}")
247:                report.error(rel / name, f"neither the notebook nor a helper names version {version} "
371:            # From pilot-20 a finding is a problem: a check that passed is shown in the notebook, not recorded as a
[... 40 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/ciliberti-2018; python3 - <<'EOF'
import json
nb=json.load(open('reproduce_ciliberti_2018.ipynb'))
for i,c in enumerate(nb['cells']):
    src=''.join(c['source'])
    tags=c.get('metadata',{}).get('tags',[])
    print(i,c['cell_type'],tags,len(src.splitlines()),repr(src[:90]))
EOF
```

```
0 markdown [] 35 '# Reproducing Ciliberti, Michon & Kloosterman (2018) from CRCNS hc-19\n\nPaper. Ciliberti D,'
1 code [] 28 'import time\nimport zlib\nfrom concurrent.futures import ThreadPoolExecutor\n\nimport matplotl'
2 markdown [] 1 '## Data check'
3 code ['sanity'] 20 'rows = []\nfor (s, ep), e in pre.items():\n    pos = e["pos"][np.isfinite(e["pos"])]\n    row'
4 markdown [] 8 'Three sessions of one rat, each with RUN1, REST and RUN2, as the paper and the data descri'
5 code ['sanity'] 18 'rows = []\nfor s in (1, 2, 3):\n    f = fal[s]\n    for run, feat in f["synch"].items():\n    '
6 markdown [] 8 'The Falcon output holds, per 10 ms bin, the spike count and the log likelihood over the on'
7 code ['sanity'] 19 "# Detection times: Events.nev (TTL, session 1 only) against Falcon's records of the same d"
8 markdown [] 6 'Every Falcon detection inside the session 1 epochs has a TTL in Events.nev 10.4 to 16.3 ms'
9 code ['sanity'] 14 '# Clock of spikes, bursts and position: the bursts recomputed from the spikes against the '
10 markdown [] 3 'The stored reference bursts are recovered from the spikes on the same time axis (most onse'
11 markdown [] 3 '### Problems found in the data\n\nEach cell below shows one problem, from the files already '
12 code ['finding-session1-two-rest-runs'] 10 '# Session 1: two Falcon REST runs; only the second lies in the REST epoch of the preproces'
13 code ['finding-rest-no-position'] 4 '# The preprocessed REST epochs hold no position or speed: one video sample, with both miss'
14 code ['finding-missing-linear-position'] 9 '# Linear position is missing for about a third of the RUN video samples, without a descrip'
15 markdown [] 12 '## Detection times and replay labels used by the claims below\n\nOnline hits are the TTL det'
16 code [] 35 'def hits(s, ep, source="main"):\n    e = pre[(s, ep)]\n    ft, fa, fser, _ = hc19.falcon_det'
17 markdown [] 4 '## reference-burst-counts\n\n> The offline reference set contains 3506 population bu
[... 92 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "entries/ciliberti-2018/hc19.py"
}
```

```
1	"""Loading and measures for CRCNS hc-19 (Ciliberti, Michon & Kloosterman 2018, eLife 7:e36275).
2	
3	The data set is read from the public CRCNS bucket, streaming each tar.gz archive once
4	(fsspec + tarfile in stream mode); nothing is written to disk.
5	
6	Where each parameter comes from is said next to it:
7	  [claims]  the claim's criterion in claims/ciliberti-2018.yaml (which cites the paper or code);
8	  [paper]   a passage of the paper (Materials and methods, section named), taken under
9	            protocol step 1.6;
10	  [data]    a configuration file deposited in hc-19 with the data;
11	  [assumed] a choice the paper leaves open, stated as an assumption in the attempt record;
12	  [standard] a detail that cannot change a result (plotting, seeds).
13	"""
14	import io
15	import pickle
16	import re
17	import sys
18	import tarfile
19	import types
20	
[... 670 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'EOF'
import json
nb=json.load(open('reproduce_ciliberti_2018.ipynb'))
for i in [1,15,16,29,30,43,46,52,91,92,93,107]:
    print(f"=== {i}"); print(''.join(nb['cells'][i]['source']))
EOF
```

```
=== 1
import time
import zlib
from concurrent.futures import ThreadPoolExecutor

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

import hc19

pd.set_option("display.width", 220)
pd.set_option("display.max_columns", 50)
pd.set_option("display.max_rows", 300)
started = time.time()


def seed(claim, k=0):
    return zlib.crc32(f"ciliberti-2018/{claim}".encode()) + k
[... 290 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/ciliberti-2018; echo $TMPDIR; ls ../../executed/ciliberti-2018/.venv/bin | head; cat > $TMPDIR/cache.py <<'EOF'
import pickle, time, sys
sys.path.insert(0, '.')
from concurrent.futures import ThreadPoolExecutor
import hc19
t=time.time()
with ThreadPoolExecutor(4) as ex:
    fp = ex.submit(hc19.load_preprocessed)
    ff = {s: ex.submit(hc19.load_falcon, s) for s in (1,2,3)}
    pre = fp.result(); fal = {s: f.result() for s,f in ff.items()}
import os
pickle.dump((pre, fal), open(os.environ['TMPDIR']+'/data.pkl','wb'), protocol=4)
print(time.time()-t)
import resource; print(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6, 'GB')
EOF
time ../../executed/ciliberti-2018/.venv/bin/python $TMPDIR/cache.py
```

```
/tmp/claude-1001
activate
activate.bat
activate.csh
activate.fish
activate.nu
activate.ps1
activate.xsh
activate_this.py
deactivate.bat
debugpy
80.02131772041321
6.073796 GB

real	1m21.747s
user	0m30.343s
sys	0m12.729s
```

**Agent calls Bash**

```bash
cd  python3 - <<'EOF'
import yaml
c=yaml.safe_load(open('claims/ciliberti-2018.yaml'))
cl=c['claims'] if isinstance(c,dict) else c
for x in cl:
    if x['id'] in ('fig2bd-detected-bursts-higher-scores','replay-fraction','run2-bursts-at-reward','fig1e-added-latency','figs5-3-window-tradeoff','fig6a-tetrodes-improve-detection','fig6a-latency-and-nonburst','figs6-1-sensitivity-drives-mcc','fig6bc-run-decoding-weak-predictor','fig1c-compression-run-decoding','fig1d-compression-map-changes'):
        print('=====',x['id']); print(yaml.safe_dump({k:v for k,v in x.items() if k not in ('quote',)}, width=150, sort_keys=False))
EOF
```

```
===== fig1c-compression-run-decoding
id: fig1c-compression-run-decoding
statement: Compression thresholds from 1 to 2.5 do not affect the accuracy of decoding the animal's position in 200 ms bins during exploration of the 3-arm
  maze, assessed by 2-fold cross-validation, while they cut decode time below 1 ms per spike.
source: Figure 1c legend; Results, first section, paragraph 4
criterion: The decode time is a property of the paper's workstation and is not judged; only the accuracy part is. RUN1 run periods (speed > 8.5 cm/s) split
  in two halves, train on one and test on the other in 200 ms bins, and the reverse (Methods, Construction of encoding model; Figure 1c legend, 2-fold cross-validation);
  error is the distance between the MAP and the true linear position. The paper does not name the test dataset; the readings are each of the three sessions'
  RUN1, the claim judged on any. It gives no test and no margin for "without affecting"; the margin taken is the protocol's 10%. The levels plotted are
  not listed in the text; they are read as 1, 1.5, 2 and 2.5. Reproduced when, at each of them, the median decoding error is within 10% of the median error
  without compression (threshold 0). The whole error distributions (Figure 1c inset) are shown.

===== fig1d-compression-map-changes
id: fig1d-compression-map-changes
statement: Modest compression (2 or less) changes the arm of the MAP estimate for only a small fraction of 10 ms posteriors in candidate replay bursts,
  and less so for posteriors with a MAP probability above 0.05.
source: Figure 1d legend; Results, first section, paragraph 4
criterion: For each compression level, the fraction of 10 ms posteriors inside reference bursts whose MAP arm differs from the uncompressed reference, for
  all posteriors and for those with MAP probability > 0.05 (Figure 1d legend; code compression_on_replay_decoding.py, map_thr 0.05, whose config names dataset
  1 REST). Which session and epoch the figure used is open beyond 
[... 132 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/ciliberti-2018; python3 - <<'EOF'
import json
nb=json.load(open('../../executed/ciliberti-2018/decoding_ciliberti_2018.ipynb'))
for i,c in enumerate(nb['cells']):
    src=''.join(c['source'])
    tags=c.get('metadata',{}).get('tags',[])
    print(f"=== {i} {c['cell_type']} {tags}"); print(src[:3000])
    if c['cell_type']=='code':
        for o in c.get('outputs',[]):
            t=o.get('text') or o.get('data',{}).get('text/plain','')
            print('OUT>', ''.join(t)[:1500])
EOF
```

```
=== 0 markdown []
# Run decoding in Ciliberti, Michon & Kloosterman (2018), CRCNS hc-19

Paper. Ciliberti D, Michon F, Kloosterman F (2018), *eLife* 7:e36275,
[doi:10.7554/eLife.36275](https://doi.org/10.7554/eLife.36275); claims in
`claims/ciliberti-2018.yaml`, written from the version of record.

Data set. CRCNS [hc-19](https://doi.org/10.6080/K0PN93T4), `unversioned` (CRCNS does not
version data sets; the bucket holds the one copy, data description version 0.6 of 22 October
2018, which the paper cites by DOI). Only `data/PreprocessedDatasets.tar.gz` is read (md5
c2781b7efa07afa2722bf19a5d7ec593 in the data set's `checksums.md5`).

Claims tested here. figs1-3-run1-decoding, figs1-4-few-laps and
figs6-2-mua-sharpness-separation, which decode the rat's position from the spike amplitudes of
the 14 tetrodes (helper `hc19.Decoder`). The decoder has
the paper's kernels (8 cm, 30 uV) and grid (2.15 cm) but no compression of the kernel density
estimates: every training spike is a kernel, the limit of compression threshold 0. The other
claims are in `reproduce_ciliberti_2018.ipynb` or blocked (see the attempt record).
=== 1 code []
import time
[... 310 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/ciliberti-2018; cat > $TMPDIR/list_raw.py <<'EOF'
import fsspec, tarfile, time, sys
B="https://crcnsarchive.s3-us-west-2.amazonaws.com/hc-19/live/data/"
fs=fsspec.filesystem('https')
day=sys.argv[1]
for n in ("falcon_files.tar.gz",):
    pass
# list raw tar names in dataset dir
import json
t=time.time()
with fsspec.open(B+f"dataset_{day}/"+sys.argv[2], block_size=2**22) as f:
    tf=tarfile.open(fileobj=f, mode="r|gz")
    for m in tf:
        print(round(time.time()-t), f.tell()//2**20, 'MB', m.name, m.size, flush=True)
        if m.name.endswith("Events.nev") or time.time()-t>float(sys.argv[3]):
            break
EOF
curl -s https://crcnsarchive.s3-us-west-2.amazonaws.com/hc-19/live/filelist.txt | head -40
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; timeout 400 executed/ciliberti-2018/.venv/bin/python list_raw.py 2017_08_24 2017-08-24_09-36-44.tar.gz 360 2>&1 | tail -40
```

```
17 248 MB 2017-08-24_09-36-44/CSC_TT14_2.ncs 256314208
29 437 MB 2017-08-24_09-36-44/CSC_TT24_3.ncs 256314208
42 630 MB 2017-08-24_09-36-44/CSC_TT20_3.ncs 256314208
55 820 MB 2017-08-24_09-36-44/CSC_TT3_3.ncs 256314208
66 996 MB 2017-08-24_09-36-44/info.yaml 12081
66 996 MB 2017-08-24_09-36-44/CSC_TT17_4.ncs 16384
66 996 MB 2017-08-24_09-36-44/CSC_TT10_3.ncs 256314208
78 1175 MB 2017-08-24_09-36-44/CSC_TT19_4.ncs 256314208
90 1360 MB 2017-08-24_09-36-44/CSC_TT3_2.ncs 256314208
102 1543 MB 2017-08-24_09-36-44/CSC_TT11_2.ncs 256314208
114 1725 MB 2017-08-24_09-36-44/TT18.ntt 145781344
122 1839 MB 2017-08-24_09-36-44/CSC_TT1_2.ncs 256314208
134 2023 MB 2017-08-24_09-36-44/CSC_TT15_3.ncs 16384
134 2023 MB 2017-08-24_09-36-44/CSC_TT13_4.ncs 16384
134 2023 MB 2017-08-24_09-36-44/CSC_TT23_2.ncs 256314208
146 2205 MB 2017-08-24_09-36-44/CSC_TT1_4.ncs 256314208
157 2389 MB 2017-08-24_09-36-44/CSC_TT5_1.ncs 256314208
168 2564 MB 2017-08-24_09-36-44/CSC_TT8_4.ncs 256314208
179 2746 MB 2017-08-24_09-36-44/CSC_TT21_2.ncs 256314208
192 2943 MB 2017-08-24_09-36-44/VT1.nvt 179518672
[... 21 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cd  python3 - <<'EOF'
import json
nb=json.load(open('executed/ciliberti-2018/reproduce_ciliberti_2018.ipynb'))
for i in [5,7,9,16,18,46,49,52,58,61,64,67,87,91,95,98,101,104,107]:
    c=nb['cells'][i]
    print(f"=== {i} {c.get('metadata',{}).get('tags')}")
    for o in c.get('outputs',[]):
        t=o.get('text') or o.get('data',{}).get('text/plain','')
        print(''.join(t)[:2500])
EOF
```

```
Mon Dec 14 20:58:47 UTC 2026
=== 5 ['sanity']
 session falcon_run  bins_10ms  first_s  last_s  step_us_unique  median_step_us  grid_bins  stim_detections  events_logged
       1     sleep1      87253   6074.4  6947.0               1           10000        253              116           1373
       1     sleep2      74617   7035.4  7781.6               1           10000        253              119            759
       1    postrun     118241   7960.4  9142.8               1           10000        253              392           2231
       2      sleep     125688   3878.4  5135.3               5           10000        251              199           1684
       2    postrun     129996   5185.9  6485.8               1           10000        251              369           3519
       3    postrun     126963   4748.0  6017.6               1           10000        252              627           4243
       3      sleep     128952   3333.0  4622.5               4           10000        252              438           2663
session 1: content nodes (grid index ranges of arms 1-3) [[0, 59], [93, 153], [193, 252]]; RUN1 MUA mean 1025.1 Hz, SD 671.0 Hz
    replaydetection_FM009_23_08_2017_run.yaml {'time_bin_ms': '200', 'min_MUA_std': '3', 'half_integration_window': '6', 'min_peakiness': '0.65', 'min_peakiness_history_avg': '0.65', 'lockout_period': '75'}
    replaydetection_FM009_23_08_2017_sleep.yaml {'time_bin_ms': '200', 'min_MUA_std': '2.5', 'half_integration_window': '6', 'min_peakiness': '0.5', 'min_peakiness_history_avg': '0.5', 'lockout_period': '75'}
    replaydetection_FM009_23_08_2017_sleep2.yaml {'time_bin_ms': '200', 'min_MUA_std': '2.5', 'half_integration_window': '6', 'min_peakiness': '0.5', 'min_peakiness_history_avg': '0.5', 'lockout_period': '75'}
session 2: content nodes (grid index ranges of arms 1-3) [[0, 60], [90, 157], [190, 250]]; RUN1 MUA mean 1010.6 Hz, SD 535.2 Hz
    replaydetection_FM009_24_08_2017_run.yaml {'time_bin_ms': '250', 'min_MUA_std': '3',
[... 302 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n -i "partial event\|joint\|split" paper/10.7554-elife.36275.txt | head -30; grep -n -i "randomi[sz]ed detection\|matched to the average" paper/10.7554-elife.36275.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  grep -n -i "split\|bias max score\|is_joint" claims/ciliberti-2018.yaml | head -30
```

```
81:#   as (b - 1/3)/(2/3); bias max score is its z-score against 2000 shuffles that circularly shift
84:#   A burst has replay when bias max score > 3 and line fit score > 0.1. A long burst is split
86:#   compares the bias max scores and also requires a sequence score above -33, which never
92:#   are FP_non_burst. Split joint events follow the Methods' rules (code cases 1 to 6, the half
119:    part is. RUN1 run periods (speed > 8.5 cm/s) split in two halves, train on one and test on the
211:    RUN1 run periods (speed > 8.5 cm/s) split equally into training and test sets, decoded in
216:    fraction of estimates on the correct arm is reported (Figure 1, supplement 3a). "Equally split" is open between two halves in time
532:    replay measures: bias max, bias max score, line fit score, Pearson correlation and sequence
537:    posterior bias (bias max and bias max score) for one of the maze arms than did reference
584:    Replay label as in the opening comment: bias max score > 3 and line fit score > 0.1 on the
586:    a half has replay (detection_performance.py, is_joint). Reproduced when all values are within
661:    burst, joint events split by its rules). The medians are over the six epochs; Table 3's values
865:    matrix cells, in which the code counts a split joint burst twice in some cases, or (b) the
890:    Content accuracy is TPacc/TP, the online arm matching the arm of bias max (for split joint
```

**Agent calls Bash**

```bash
cd  sed -n 60,100p claims/ciliberti-2018.yaml
```

```
# - Online classifier (Methods, Online replay detection; code simulator.py). In each 10 ms bin, a
#   detection fires when (1) the mean MUA over the last N bins exceeds theta_mua, which the code
#   expresses in standard deviations above the mean of the RUN1 MUA; (2) the sharpness (posterior
#   mass within about 14 cm of the MAP; the code sums 6 grid bins, about 12.9 cm, on each side)
#   exceeds theta_sharp both in the latest bin and on average over the last N bins; (3) the MAP of
#   each of the last N bins is on the same arm. Live values were theta_mua 2.5 and theta_sharp 0.5
#   in REST, 3 and 0.65 in RUN2, with N = 3 and a 75 ms lock-out.
# - Reference bursts (Methods, Offline detection of reference replay events). MUA histogram of
#   all spikes in 1 ms bins smoothed with a 15 ms Gaussian kernel, detrended by an exponentially
#   weighted moving average forward and backward (span 750 samples) averaged, z-scored; bursts are
#   periods above 0.5 with a peak of at least 2.5, merged when less than 20 ms apart. The Methods
#   give the span as "7.5 s (750 samples)" with a half-life of 2.6 s, which fits 10 ms samples,
#   while the histogram has 1 ms bins; the span is open between 750 bins of 1 ms (0.75 s) and
#   7.5 s (7500 bins of 1 ms). The code's
#   config (detect_candidate.py) holds other values from its last run (5 ms bins, no smoothing, no
#   detrending, events shorter than 10 ms dropped, mean and SD from stop periods); the Methods
#   govern and the code's values are a variant. The hc-19 candidate_events.p files hold the
#   paper's reference bursts.
# - Replay label (Methods, same section; code detection_performance.py). Per burst and per half
#   (bursts > 100 ms only; with an odd number of 10 ms bins the middle bin is in both halves):
[... 21 more lines not kept]
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "entries/ciliberti-2018/hc19.py",
 "old_string": "def classify_burst(P, duration, arms, rng, renorm=False, split_rule=\"both\", with_corr=False,\n                   nshuffle=2000, bms_thr=3.0, lf_thr=0.1):\n    \"\"\"Replay label of one burst [paper, Offline detection, last two paragraphs]:\n    full and half events (central bin in both halves when odd) have replay when bias max score > 3\n    and line fit score > 0.1; bursts > 100 ms are split when a half has replay and the full\n    event's bias max is lower than that of the halves. split_rule: 'both' (lower than both halves,\n    the text's 'the partial events') or 'replay_half' (lower than the half with replay) [assumed,\n    both run]. The bias max scores are compared, as the claims file says the code does.\"\"\"",
 "new_string": "def classify_burst(P, duration, arms, rng, renorm=False, split_rule=\"both\", with_corr=False,\n                   nshuffle=2000, bms_thr=3.0, lf_thr=0.1, compare=\"bias_max\"):\n    \"\"\"Replay label of one burst [paper, Offline detection, last two paragraphs]:\n    full and half events (central bin in both halves when odd) have replay when bias max score > 3\n    and line fit score > 0.1; bursts > 100 ms are split when a half has replay and the full\n    event's bias max is lower than that of the halves. split_rule: 'both' (lower than both halves,\n    the text's 'the partial events') or 'replay_half' (lower than the half with replay) [assumed,\n    both run]. compare: 'bias_max' compares the bias max itself, as the Methods say (the main\n    reading, Methods first, reader step 2); 'bias_max_score' compares the bias max scores, as the\n    claims file says the code does (a variant).\"\"\""
}
```

```
The file entries/ciliberti-2018/hc19.py has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "entries/ciliberti-2018/hc19.py",
 "old_string": "            if split_rule == \"both\":\n                lower = all(full[\"bias_max_score\"] < s[\"bias_max_score\"] for s in hs)\n            else:\n                lower = all(full[\"bias_max_score\"] < s[\"bias_max_score\"] for s in hs if s[\"replay\"])",
 "new_string": "            if split_rule == \"both\":\n                lower = all(full[compare] < s[compare] for s in hs)\n            else:\n                lower = all(full[compare] < s[compare] for s in hs if s[\"replay\"])"
}
```

```
The file entries/ciliberti-2018/hc19.py has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd entries/ciliberti-2018; python3 - <<'EOF'
import json
nb=json.load(open('reproduce_ciliberti_2018.ipynb'))
for i in [3,7,9,33,36,40,56,58,61,64,67,76,78,81,87,95,98,101,104]:
    print(f"=== {i}"); print(''.join(nb['cells'][i]['source']))
EOF
```

```
=== 3
rows = []
for (s, ep), e in pre.items():
    pos = e["pos"][np.isfinite(e["pos"])]
    rows.append({"session": s, "epoch": ep, "start_s": round(e["start"], 1), "stop_s": round(e["stop"], 1),
                 "minutes": round((e["stop"] - e["start"]) / 60, 2), "tetrodes": len(e["spikes"]),
                 "spikes": sum(len(v[0]) for v in e["spikes"].values()),
                 "amp_median_uV": round(float(np.median(np.concatenate([v[1].max(1) for v in e["spikes"].values()]))), 1),
                 "pos_min_cm": round(pos.min(), 1) if len(pos) else np.nan,
                 "pos_max_cm": round(pos.max(), 1) if len(pos) else np.nan,
                 "pos_finite": round(np.isfinite(e["pos"]).mean(), 2),
                 "speed_median": round(float(np.nanmedian(e["speed"])), 1),
                 "video_hz": round(1 / np.median(np.diff(e["t"])), 1),
                 "stored_bursts": len(e.get("bursts", [])),
                 "spikes_in_epoch": all(((v[0] >= e["start"]) & (v[0] <= e["stop"])).all() for v in e["spikes"].values())})
sanity = pd.DataFrame(rows)
print(sanity.to_string(index=False))
print("\nTetrodes (all epochs):", sorted(pre[(1, "RUN1")]["spikes"]))
print("Tetrodes excluded in preprocessing_info.yaml:", {k: pre[k]["info"]["excluded tetrodes"] for k in [(1, "RUN1"), (2, "RUN1")]})
print("Arm length in preprocessing_info.yaml (cm):", {s: pre[(s, "RUN1")]["info"]["ArmLength_cm"] for s in (1, 2, 3)})
[... 356 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/ciliberti-2018; cat > $TMPDIR/dev.py <<'EOF'
import json, sys, os, pickle, time
import matplotlib; matplotlib.use("Agg")
sys.path.insert(0, os.getcwd())
nb = json.load(open(sys.argv[1]))
cells = [''.join(c['source']) for c in nb['cells']]
G = {}
src1 = cells[1].split("with ThreadPoolExecutor")[0]
exec(src1, G)
G['pre'], G['fal'] = pickle.load(open(os.environ['TMPDIR'] + '/data.pkl', 'rb'))
exec('EPOCHS = [(s, ep) for s in (1, 2, 3) for ep in ("REST", "RUN2")]', G)
upto = int(sys.argv[2])
for i in range(2, upto):
    if nb['cells'][i]['cell_type'] == 'code' and i not in eval(sys.argv[3] if len(sys.argv) > 3 else '()'):
        t = time.time()
        exec(cells[i], G)
        print(f"[cell {i} {time.time()-t:.0f}s]", flush=True)
pickle.dump({k: G[k] for k in ('LABELS',) if k in G}, open(os.environ['TMPDIR'] + '/labels.pkl', 'wb'))
extra = open(sys.argv[4]).read() if len(sys.argv) > 4 else ''
exec(extra, G)
EOF
echo ok
```

```
ok
```

**Agent**

Now update the labels cell (16) to the new readings.

**Agent calls Bash**

```bash
cd entries/ciliberti-2018; python3 - <<'EOF'
import json
p='reproduce_ciliberti_2018.ipynb'
nb=json.load(open(p))
c=nb['cells'][16]
s=''.join(c['source'])
old_r='READINGS = [(False, "both"), (False, "replay_half"), (True, "both"), (True, "replay_half")]\n'
new_r='''# split rule: the full burst's bias max (Methods) or its bias max score (code) lower than that of
# both halves or of the half with replay; the line fit as is (renormalised: variant, below)
READINGS = [("bias_max", "both"), ("bias_max", "replay_half"), ("bias_max_score", "both"), ("bias_max_score", "replay_half")]
'''
assert old_r in s
s=s.replace(old_r,new_r)
old='''def label_all(renorm, split, sd):
    out = {}
    for (s, ep) in EPOCHS:
        e = pre[(s, ep)]
        rng = np.random.default_rng(sd)
        out[(s, ep)] = [hc19.classify_burst(P, b[1] - b[0], ARMS[s], rng, renorm=renorm, split_rule=split)
                        for P, b in zip(e["posteriors"], e["bursts"])]
    return out


t0 = time.time()
LABELS = {r: label_all(*r, seed("replay-fraction")) for r in READINGS}
MAIN = (False, "both")
LAB = LABELS[MAIN]'''
new='''def label_all(compare, split, sd, renorm=False):
    out = {}
    for (s, ep) in EPOCHS:
        e = pre[(s, ep)]
        rng = np.random.default_rng(sd)
        out[(s, ep)] = [hc19.classify_burst(P, b[1] - b[0], ARMS[s], rng, renorm=renorm, split_rule=split, compare=compare)
                        for P, b in zip(e["posteriors"], e["bursts"])]
    return out


t0 = time.time()
LABELS = {r: label_all(*r, seed("replay-fraction")) for r in READINGS}
MAIN = ("bias_max", "both")
LAB = LABELS[MAIN]
LAB_RENORM = label_all(*MAIN, seed("replay-fraction"), renorm=True)
print("line fit renormalised per time bin: labels identical to the main reading in",
      sum(all(a["replay"] == b["replay"] and a["joint"] == b["joint"] for a, b in zip(LAB[k], LAB_RENORM[k])) for k in EPOCHS), "of 6 epochs;",
      "bursts whose label differs:", sum(a["replay"] != b["replay"] or a["joint"] != b["joint"] for k in EPOCHS for a, b in zip(LAB[k], LAB_RENORM[k])))'''
assert old in s
s=s.replace(old,new)
c['source']=s.splitlines(True)
json.dump(nb,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write('\n')
EOF
git diff --stat
```

```
entries/ciliberti-2018/hc19.py                        | 10 ++++++----
 entries/ciliberti-2018/reproduce_ciliberti_2018.ipynb | 14 ++++++++++----
 2 files changed, 16 insertions(+), 8 deletions(-)
```

**Agent calls Bash**

```bash
cd entries/ciliberti-2018; time ../../executed/ciliberti-2018/.venv/bin/python $TMPDIR/dev.py reproduce_ciliberti_2018.ipynb 82 "(52,)" 2>&1 | grep -v "^\[cell" | head -300
```

```
<string>:11: RuntimeWarning: All-NaN slice encountered
executed/ciliberti-2018/.venv/lib/python3.13/site-packages/numpy/_core/fromnumeric.py:3862: RuntimeWarning: Mean of empty slice
  return _methods._mean(a, axis=axis, dtype=dtype,
executed/ciliberti-2018/.venv/lib/python3.13/site-packages/numpy/_core/_methods.py:142: RuntimeWarning: invalid value encountered in scalar divide
  ret = ret.dtype.type(ret / rcount)
 session epoch  start_s  stop_s  minutes  tetrodes  spikes  amp_median_uV  pos_min_cm  pos_max_cm  pos_finite  speed_median  video_hz  stored_bursts  spikes_in_epoch
       1  RUN1   4723.1  5950.4    20.45        14  729649           88.7         0.0       546.4        0.68           7.1      25.0              0             True
       1  REST   7035.4  7781.2    12.43        14  333334           89.3         NaN         NaN        0.00           NaN       NaN            297             True
       1  RUN2   7960.4  9142.6    19.70        14  714465           88.2         0.0       546.4        0.72           5.0      25.0            663             True
       2  RUN1   2597.0  3451.5    14.24        14  512191           89.2         0.0       551.8        0.63          17.2      25.0              0             True
       2  REST   3878.4  5134.9    20.94        14  514054           90.9         NaN         NaN        0.00           NaN       NaN            537             True
       2  RUN2   5223.2  6485.4    21.04        14  687000           89.8         0.0       551.8        0.61           3.3      25.0            808             True
       3  RUN1   2321.9  3217.0    14.92        14  459542           89.2         0.0       552.6        0.69          13.3      25.0              0             True
       3  REST   3333.0  4622.3    21.49        14  470371           91.0         NaN         NaN        0.00           NaN       NaN            487             True
       3  RUN2   4810.3  6017.3    20.12        14  608858           90.3         0.0   
[... 289 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/ciliberti-2018; python3 - <<'EOF'
import json
p='reproduce_ciliberti_2018.ipynb'
nb=json.load(open(p))
def sub(i, old, new, count=1):
    s=''.join(nb['cells'][i]['source'])
    assert s.count(old)>=1, (i, old)
    s=s.replace(old,new)
    nb['cells'][i]['source']=s.splitlines(True)
sub(46, '"line fit renormalised": r[0], "split when full bias max is lower than": r[1]', '"split compares": r[0], "full lower than": r[1]')
sub(49, 'reading renorm={r[0]}, split={r[1]}', 'reading: split compares {r[0]}, full lower than {r[1]}')
sub(64, 'reading renorm={r[0]}, split={r[1]}', 'reading: split compares {r[0]}, full lower than {r[1]}')
sub(56, 'print("main reading (line fit as is, split when lower than both halves):")', 'print("main reading (split when the full burst\'s bias max is lower than that of both halves):")')
# fig2bd random model
old=''''# random detections at the same rate: per epoch, as many uniform random times as hits
n_draw = 1000
med_det = meas[meas.detected][cols].median()


def random_band(rng):
    rand_cdf = {c: [] for c in cols}
    for k in range(n_draw):
        sel = []
        for (s, ep) in EPOCHS:
            e = pre[(s, ep)]
            tr = np.sort(rng.uniform(e["start"], e["stop"], len(HITS[(s, ep)][0])))
            i = np.searchsorted(tr, e["bursts"][:, 0])
            sel.append((i < len(tr)) & (tr[np.clip(i, 0, len(tr) - 1)] <= e["bursts"][:, 1]))
        sel = np.concatenate(sel)
        for c in cols:
            rand_cdf[c].append((meas[c].values[sel] <= med_det[c]).mean())
    return rand_cdf


rand_cdf = random_band(rng)
rows = []
for c in cols:
    x, y = meas[meas.detected][c], meas[~meas.detected][c]
    rc = np.array(rand_cdf[c])
    lo90, lo99 = np.percentile(rc, 5), np.percentile(rc, 0.5)
    rows.append({"measure": c, "median detected": round(x.median(), 3), "median ignored": round(y.median(), 3),
                 "CDF of detected at its median": 0.5, "random CDF there, 5th pct": round(lo90, 3), "0.5th pct": round(lo99, 3),
                 "detected below band (5-95)": 0.5 < lo90, "below band (99%)": 0.5 < lo99,
                 "Mann-Whitney p (one-sided)": stats.mannwhitneyu(x, y, alternative="greater").pvalue})
print(f"bursts: {len(meas)}, detected {int(meas.detected.sum())}, ignored {int((~meas.detected).sum())}; random draws {n_draw}")
print(pd.DataFrame(rows).to_string(index=False))
print("lower edge (5th percentile) of the random CDF at the detected median under the claim's seed + 1000..4000:")
for k in (1000, 2000, 3000, 4000):
    rc = random_band(np.random.default_rng(seed("fig2bd-detected-bursts-higher-scores") + k))
    print(f"  +{k}:", {c: round(np.percentile(rc[c], 5), 3) for c in cols})'''
new='''# Randomized detections of reference bursts, matched to the average online detection rate (Figure 2
# legend): (i) as many bursts drawn at random, without replacement, as were detected, over all bursts
# pooled (the average rate, the main reading); (ii) as many as were detected in each epoch, drawn
# within that epoch. (iii), the earlier model, draws as many uniform random times as hits in each
# epoch and selects the bursts they fall in; it selects far fewer bursts and is shown as a variant.
n_draw = 1000
med_det = meas[meas.detected][cols].median()
ep_idx = {k: np.where((meas.session == k[0]) & (meas.epoch == k[1]))[0] for k in EPOCHS}
n_det_ep = {k: int(meas.detected.values[ix].sum()) for k, ix in ep_idx.items()}


def random_band(rng, model):
    rand_cdf = {c: [] for c in cols}
    n_sel = []
    for k in range(n_draw):
        if model == "(i) pooled":
            sel = np.zeros(len(meas), bool)
            sel[rng.choice(len(meas), int(meas.detected.sum()), replace=False)] = True
        elif model == "(ii) per epoch":
            sel = np.zeros(len(meas), bool)
            for key, ix in ep_idx.items():
                sel[rng.choice(ix, n_det_ep[key], replace=False)] = True
        else:
            sel = []
            for (s, ep) in EPOCHS:
                e = pre[(s, ep)]
                tr = np.sort(rng.uniform(e["start"], e["stop"], len(HITS[(s, ep)][0])))
                i = np.searchsorted(tr, e["bursts"][:, 0])
                sel.append((i < len(tr)) & (tr[np.clip(i, 0, len(tr) - 1)] <= e["bursts"][:, 1]))
            sel = np.concatenate(sel)
        n_sel.append(sel.sum())
        for c in cols:
            rand_cdf[c].append((meas[c].values[sel] <= med_det[c]).mean())
    return rand_cdf, np.array(n_sel)


MODELS = ["(i) pooled", "(ii) per epoch", "(iii) uniform times (variant)"]
print(f"bursts: {len(meas)}, detected {int(meas.detected.sum())}, ignored {int((~meas.detected).sum())}; random draws {n_draw}")
rows = []
for model in MODELS:
    rand_cdf, n_sel = random_band(np.random.default_rng(seed("fig2bd-detected-bursts-higher-scores") + 1), model)
    print(f"{model}: bursts selected per draw {n_sel.min()} to {n_sel.max()} (median {np.median(n_sel):.0f})")
    for c in cols:
        x, y = meas[meas.detected][c], meas[~meas.detected][c]
        rc = np.array(rand_cdf[c])
        lo90, lo99 = np.percentile(rc, 5), np.percentile(rc, 0.5)
        rows.append({"random model": model, "measure": c, "median detected": round(x.median(), 3), "median ignored": round(y.median(), 3),
                     "random CDF at detected median: median": round(np.median(rc), 3), "5th pct": round(lo90, 3), "0.5th pct": round(lo99, 3),
                     "detected below band (5-95)": 0.5 < lo90, "below band (99%)": 0.5 < lo99,
                     "Mann-Whitney p (one-sided)": stats.mannwhitneyu(x, y, alternative="greater").pvalue})
F2 = pd.DataFrame(rows)
print(F2.to_string(index=False))
print(F2.groupby("random model")[["detected below band (5-95)", "below band (99%)"]].sum().to_string())
print("lower edge (5th percentile) of the random CDF at the detected median, (i) pooled, under the claim's seed + 1000..4000:")
for k in (1000, 2000, 3000, 4000):
    rc, _ = random_band(np.random.default_rng(seed("fig2bd-detected-bursts-higher-scores") + 1 + k), "(i) pooled")
    print(f"  +{k}:", {c: round(np.percentile(rc[c], 5), 3) for c in cols})'''
sub(52, old, new)
json.dump(nb,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write('\n')
EOF
```

```
Exit code 1
Traceback (most recent call last):
  File "<stdin>", line 107, in <module>
  File "<stdin>", line 6, in sub
AssertionError: (52, '\'# random detections at the same rate: per epoch, as many uniform random times as hits\nn_draw = 1000\nmed_det = meas[meas.detected][cols].median()\n\n\ndef random_band(rng):\n    rand_cdf = {c: [] for c in cols}\n    for k in range(n_draw):\n        sel = []\n        for (s, ep) in EPOCHS:\n            e = pre[(s, ep)]\n            tr = np.sort(rng.uniform(e["start"], e["stop"], len(HITS[(s, ep)][0])))\n            i = np.searchsorted(tr, e["bursts"][:, 0])\n            sel.append((i < len(tr)) & (tr[np.clip(i, 0, len(tr) - 1)] <= e["bursts"][:, 1]))\n        sel = np.concatenate(sel)\n        for c in cols:\n            rand_cdf[c].append((meas[c].values[sel] <= med_det[c]).mean())\n    return rand_cdf\n\n\nrand_cdf = random_band(rng)\nrows = []\nfor c in cols:\n    x, y = meas[meas.detected][c], meas[~meas.detected][c]\n    rc = np.array(rand_cdf[c])\n    lo90, lo99 = np.percentile(rc, 5), np.percentile(rc, 0.5)\n    rows.append({"measure": c, "median detected": round(x.median(), 3), "median ignored": round(y.median(), 3),\n                 "CDF of detected at its median": 0.5, "random CDF there, 5th pct": round(lo90, 3), "0.5th pct": round(lo99, 3),\n                 "detected below band (5-95)": 0.5 < lo90, "below band (99%)": 0.5 < lo99,\n                 "Mann-Whitney p (one-sided)": stats.mannwhitneyu(x, y, alternative="greater").pvalue})\nprint(f"bursts: {len(meas)}, detected {int(meas.detected.sum())}, ignored {int((~meas.detected).sum())}; random draws {n_draw}")\nprint(pd.DataFrame(rows).to_string(index=False))\nprint("lower edge (5th percentile) of the random CDF at the detected median under the claim\'s seed + 1000..4000:")\nfor k in (1000, 2000, 3000, 4000):\n    rc = random_band(np.random.default_rng(seed("fig2bd-detected-bursts-higher-scores") + k))\n    print(f"  +{k}:", {c: round(np.percentile(rc[c], 5), 3)
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/ciliberti-2018; git diff --stat; python3 - <<'EOF'
import json
nb=json.load(open('reproduce_ciliberti_2018.ipynb'))
print(''.join(nb['cells'][46]['source'])[:600])
EOF
```

```
entries/ciliberti-2018/hc19.py                        | 10 ++++++----
 entries/ciliberti-2018/reproduce_ciliberti_2018.ipynb | 14 ++++++++++----
 2 files changed, 16 insertions(+), 8 deletions(-)
def replay_summary(L):
    n = {ep: sum(len(L[(s, ep)]) for s in (1, 2, 3)) for ep in ("REST", "RUN2")}
    r = {ep: sum(l["replay"] for s in (1, 2, 3) for l in L[(s, ep)]) for ep in ("REST", "RUN2")}
    j = sum(l["joint"] for v in L.values() for l in v)
    tot = r["REST"] + r["RUN2"]
    vals = [tot, tot / (n["REST"] + n["RUN2"]), r["REST"] / n["REST"], r["RUN2"] / n["RUN2"], j / tot]
    return vals


EXP_RF = [(1238, 123.8), (0.353, 0.0353), (0.185, 0.0185), (0.455, 0.0455), (0.258, 0.0258)]
rows = []
for r in READINGS:
    v = replay_summary(LABELS[r])
    ok = [abs(x - e) <= t for x, (e
```

**Agent calls Bash**

```bash
cd entries/ciliberti-2018; cat > $TMPDIR/nbp.py <<'EOF'
import json
P='entries/ciliberti-2018/'
class NB:
    def __init__(self, name):
        self.p=P+name; self.nb=json.load(open(self.p))
    def src(self,i): return ''.join(self.nb['cells'][i]['source'])
    def sub(self,i,old,new):
        s=self.src(i); assert old in s, (i, old[:80]); self.nb['cells'][i]['source']=s.replace(old,new).splitlines(True)
    def set(self,i,new): self.nb['cells'][i]['source']=new.splitlines(True)
    def insert(self,i,ctype,src,tags=None):
        c={"cell_type":ctype,"metadata":{},"source":src.splitlines(True)}
        if tags: c["metadata"]["tags"]=tags
        if ctype=="code": c["outputs"]=[]; c["execution_count"]=None
        self.nb['cells'].insert(i,c)
    def save(self):
        json.dump(self.nb,open(self.p,'w'),indent=1,ensure_ascii=False); open(self.p,'a').write('\n')
EOF
cat > $TMPDIR/p1.py <<'PYEOF'
import sys, os; sys.path.insert(0, os.environ['TMPDIR']); from nbp import NB
n=NB('reproduce_ciliberti_2018.ipynb')
n.sub(46, '"line fit renormalised": r[0], "split when full bias max is lower than": r[1]', '"split compares": r[0], "full lower than": r[1]')
n.sub(49, 'reading renorm={r[0]}, split={r[1]}', 'reading: split compares {r[0]}, full lower than {r[1]}')
n.sub(64, 'reading renorm={r[0]}, split={r[1]}', 'reading: split compares {r[0]}, full lower than {r[1]}')
n.sub(56, 'print("main reading (line fit as is, split when lower than both halves):")', 'print("main reading (split when the full burst\'s bias max is lower than that of both halves):")')
s=n.src(52)
cut=s.index('# random detections at the same rate')
new='''# Randomized detections of reference bursts, matched to the average online detection rate (Figure 2
# legend): (i) as many bursts drawn at random, without replacement, as were detected, over all bursts
# pooled (the average rate, the main reading); (ii) as many as were detected in each epoch, drawn
# within that epoch. (iii), the earlier model, draws as many uniform random times as hits in each
# epoch and selects the bursts they fall in; it selects far fewer bursts and is shown as a variant.
n_draw = 1000
med_det = meas[meas.detected][cols].median()
ep_idx = {k: np.where((meas.session == k[0]) & (meas.epoch == k[1]))[0] for k in EPOCHS}
n_det_ep = {k: int(meas.detected.values[ix].sum()) for k, ix in ep_idx.items()}


def random_band(rng, model):
    rand_cdf = {c: [] for c in cols}
    n_sel = []
    for k in range(n_draw):
        if model == "(i) pooled":
            sel = np.zeros(len(meas), bool)
            sel[rng.choice(len(meas), int(meas.detected.sum()), replace=False)] = True
        elif model == "(ii) per epoch":
            sel = np.zeros(len(meas), bool)
            for key, ix in ep_idx.items():
                sel[rng.choice(ix, n_det_ep[key], replace=False)] = True
        else:
            sel = []
            for (s, ep) in EPOCHS:
                e = pre[(s, ep)]
                tr = np.sort(rng.uniform(e["start"], e["stop"], len(HITS[(s, ep)][0])))
                i = np.searchsorted(tr, e["bursts"][:, 0])
                sel.append((i < len(tr)) & (tr[np.clip(i, 0, len(tr) - 1)] <= e["bursts"][:, 1]))
            sel = np.concatenate(sel)
        n_sel.append(sel.sum())
        for c in cols:
            rand_cdf[c].append((meas[c].values[sel] <= med_det[c]).mean())
    return rand_cdf, np.array(n_sel)


MODELS = ["(i) pooled", "(ii) per epoch", "(iii) uniform times (variant)"]
print(f"bursts: {len(meas)}, detected {int(meas.detected.sum())}, ignored {int((~meas.detected).sum())}; random draws {n_draw}")
rows = []
for model in MODELS:
    rand_cdf, n_sel = random_band(np.random.default_rng(seed("fig2bd-detected-bursts-higher-scores") + 1), model)
    print(f"{model}: bursts selected per draw {n_sel.min()} to {n_sel.max()} (median {np.median(n_sel):.0f})")
    for c in cols:
        x, y = meas[meas.detected][c], meas[~meas.detected][c]
        rc = np.array(rand_cdf[c])
        lo90, lo99 = np.percentile(rc, 5), np.percentile(rc, 0.5)
        rows.append({"random model": model, "measure": c, "median detected": round(x.median(), 3), "median ignored": round(y.median(), 3),
                     "random CDF at detected median: median": round(np.median(rc), 3), "5th pct": round(lo90, 3), "0.5th pct": round(lo99, 3),
                     "below band (5-95)": 0.5 < lo90, "below band (99%)": 0.5 < lo99,
                     "Mann-Whitney p (one-sided)": stats.mannwhitneyu(x, y, alternative="greater").pvalue})
F2 = pd.DataFrame(rows)
print(F2.to_string(index=False))
print("measures (of 5) whose detected CDF at its median is below the band's lower edge:")
print(F2.groupby("random model", sort=False)[["below band (5-95)", "below band (99%)"]].sum().to_string())
print("lower edge of the random CDF at the detected median, models (i) and (ii), under the claim's seed + 1000..4000 (5-95% band / 99% band):")
for model in MODELS[:2]:
    for k in (1000, 2000, 3000, 4000):
        rc, _ = random_band(np.random.default_rng(seed("fig2bd-detected-bursts-higher-scores") + 1 + k), model)
        print(f"  {model} +{k}:", {c: (round(np.percentile(rc[c], 5), 3), round(np.percentile(rc[c], 0.5), 3)) for c in cols})
'''
n.set(52, s[:cut]+new)
n.save()
PYEOF
python3 $TMPDIR/p1.py && git diff --stat
```

```
entries/ciliberti-2018/hc19.py                     | 10 ++-
 .../ciliberti-2018/reproduce_ciliberti_2018.ipynb  | 95 ++++++++++++++--------
 2 files changed, 68 insertions(+), 37 deletions(-)
```

**Agent calls Bash**

```bash
cd entries/ciliberti-2018; cat > $TMPDIR/x4.py <<'EOF'
import pickle, os, numpy as np, pandas as pd
pre, fal = pickle.load(open(os.environ['TMPDIR']+'/data.pkl','rb'))
pd.set_option("display.width", 250)
rows=[]
for s in (1,2,3):
    e = pre[(s, "RUN2")]
    p = np.concatenate([pre[(s, "RUN1")]["pos"], e["pos"]]); p = np.sort(p[np.isfinite(p)])
    gaps = np.where(np.diff(p) > 20)[0]
    bounds = [(p[0], p[gaps[0]]), (p[gaps[0] + 1], p[gaps[1]]), (p[gaps[1] + 1], p[-1])]
    t0s = e["bursts"][:,0]
    ok = np.isfinite(e["pos"]); tk, pk = e["t"][ok], e["pos"][ok]
    pos = np.interp(t0s, e["t"], np.where(ok, e["pos"], np.nan))
    unk = ~np.isfinite(pos)
    i = np.searchsorted(tk, t0s) # next known index
    prevp = pk[np.clip(i-1,0,None)]; nextp = pk[np.clip(i,None,len(pk)-1)]
    prevt = t0s - tk[np.clip(i-1,0,None)]; nextt = tk[np.clip(i,None,len(pk)-1)] - t0s
    okS = np.isfinite(e["speed"])
    spd = np.interp(t0s, e["t"], e["speed"])
    def where(x):
        arm = np.full(len(x), -1); w = np.full(len(x), np.nan)
        for k,(lo,hi) in enumerate(bounds):
            m=(x>=lo)&(x<=hi); arm[m]=k; w[m]=x[m]-lo
        return arm, w
    ap, wp = where(prevp); an, wn = where(nextp)
    u = unk
    plat_prev = wp > 90; plat_next = wn > 90
    both = plat_prev & plat_next & (ap == an)
    rows.append(dict(session=s, unknown=u.sum(), gap_s_median=np.median((prevt+nextt)[u]).round(2),
        prev_beyond90=(plat_prev[u]).mean().round(3), next_beyond90=plat_next[u].mean().round(3), both_same_arm=both[u].mean().round(3),
        speed_finite=np.isfinite(spd[u]).mean().round(3), speed_lt5_of_finite=(spd[u][np.isfinite(spd[u])]<5).mean().round(3),
        both_and_slow=(both&(spd<5))[u].mean().round(3), both_slow_or_nanspeed=(both&~(spd>=5))[u].mean().round(3)))
    # gap-filled interpolation over all
print(pd.DataFrame(rows).to_string())
EOF
../../executed/ciliberti-2018/.venv/bin/python $TMPDIR/x4.py
```

```
session  unknown  gap_s_median  prev_beyond90  next_beyond90  both_same_arm  speed_finite  speed_lt5_of_finite  both_and_slow  both_slow_or_nanspeed
0        1      230          2.72          0.265          0.243          0.243         0.757                0.563          0.057                  0.187
1        2      393          4.24          0.397          0.372          0.369         0.588                0.654          0.015                  0.351
2        3      352          5.32          0.241          0.241          0.239         0.690                0.667          0.003                  0.233
```

**Agent calls Bash**

```bash
cd entries/ciliberti-2018; cat >> $TMPDIR/x4.py <<'EOF'
rows=[]
tot=dict(n=0,a=0,a_slowgap=0)
for s in (1,2,3):
    e = pre[(s, "RUN2")]
    p = np.concatenate([pre[(s, "RUN1")]["pos"], e["pos"]]); p = np.sort(p[np.isfinite(p)])
    gaps = np.where(np.diff(p) > 20)[0]
    bounds = [(p[0], p[gaps[0]]), (p[gaps[0] + 1], p[gaps[1]]), (p[gaps[1] + 1], p[-1])]
    t0s = e["bursts"][:,0]
    ok = np.isfinite(e["pos"]); tk, pk = e["t"][ok], e["pos"][ok]
    pos = np.interp(t0s, e["t"], np.where(ok, e["pos"], np.nan)); u=~np.isfinite(pos)
    i = np.searchsorted(tk, t0s)
    prevp = pk[np.clip(i-1,0,None)]; nextp = pk[np.clip(i,None,len(pk)-1)]
    gap = tk[np.clip(i,None,len(pk)-1)] - tk[np.clip(i-1,0,None)]
    def where(x):
        arm = np.full(len(x), -1); w = np.full(len(x), np.nan)
        for k,(lo,hi) in enumerate(bounds):
            m=(x>=lo)&(x<=hi); arm[m]=k; w[m]=x[m]-lo
        return arm, w
    ap, wp = where(prevp); an, wn = where(nextp)
    distal = (wp>90)&(wn>90)&(ap==an); central=(wp<20)&(wn<20); 
    gspeed = np.abs(nextp-prevp)/gap
    spd = np.interp(t0s, e["t"], e["speed"])
    rows.append(dict(session=s, unknown=u.sum(), distal=distal[u].mean().round(3), central=central[u].mean().round(3),
       other=(~distal&~central)[u].mean().round(3), distal_gapspeed_lt5=(distal&(gspeed<5))[u].mean().round(3),
       spd_nan_when_distal=np.isnan(spd[u&distal]).mean().round(3), spd_lt5_when_distal_finite=(spd[u&distal&np.isfinite(spd)]<5).mean().round(3),
       spd_lt5_central=(spd[u&central&np.isfinite(spd)]<5).mean().round(3)))
print(pd.DataFrame(rows).to_string())
EOF
../../executed/ciliberti-2018/.venv/bin/python $TMPDIR/x4.py 2>&1 | tail -4
```

```
session  unknown  distal  central  other  distal_gapspeed_lt5  spd_nan_when_distal  spd_lt5_when_distal_finite  spd_lt5_central
0        1      230   0.243    0.717  0.039                0.217                0.536                       0.500            0.582
1        2      393   0.369    0.593  0.038                0.341                0.910                       0.462            0.704
2        3      352   0.239    0.747  0.014                0.236                0.964                       0.333            0.671
```

**Agent calls Bash**

```bash
cd entries/ciliberti-2018; cat > $TMPDIR/p2.py <<'PYEOF'
import sys, os; sys.path.insert(0, os.environ['TMPDIR']); from nbp import NB
n=NB('reproduce_ciliberti_2018.ipynb')
add='''
# Bursts whose start has no linear position: where was the rat? The last tracked position before
# the start and the first after it, and the speed over that gap (distance between the two over its
# duration); the speed column is mostly missing there too.
rows, tot = [], {"n": 0, "known": 0, "unk_distal_slow": 0}
for s in (1, 2, 3):
    e = pre[(s, "RUN2")]
    p = np.concatenate([pre[(s, "RUN1")]["pos"], e["pos"]])
    p = np.sort(p[np.isfinite(p)])
    gaps = np.where(np.diff(p) > 20)[0]
    bounds = [(p[0], p[gaps[0]]), (p[gaps[0] + 1], p[gaps[1]]), (p[gaps[1] + 1], p[-1])]
    t0s = e["bursts"][:, 0]
    ok = np.isfinite(e["pos"])
    tk, pk = e["t"][ok], e["pos"][ok]
    pos = np.interp(t0s, e["t"], np.where(ok, e["pos"], np.nan))
    spd = np.interp(t0s, e["t"], e["speed"])
    unk = ~np.isfinite(pos)
    i = np.searchsorted(tk, t0s)
    prev_p, next_p = pk[np.clip(i - 1, 0, None)], pk[np.clip(i, None, len(pk) - 1)]
    gap = tk[np.clip(i, None, len(pk) - 1)] - tk[np.clip(i - 1, 0, None)]

    def on_arm(x):
        arm, w = np.full(len(x), -1), np.full(len(x), np.nan)
        for k, (lo, hi) in enumerate(bounds):
            m = (x >= lo) & (x <= hi)
            arm[m], w[m] = k, x[m] - lo
        return arm, w

    ap, wp = on_arm(prev_p)
    an, wn = on_arm(next_p)
    distal = (wp > 90) & (wn > 90) & (ap == an)
    central = (wp < 20) & (wn < 20)
    gap_speed = np.abs(next_p - prev_p) / np.maximum(gap, 1e-9)
    w_known = np.full(len(pos), np.nan)
    for lo, hi in bounds:
        m = (pos >= lo) & (pos <= hi)
        w_known[m] = pos[m] - lo
    known_a = (w_known > 90) & (spd < 5)
    u = unk
    rows.append({"session": s, "position unknown": int(u.sum()), "median gap (s)": round(float(np.median(gap[u])), 2),
                 "before and after beyond 90 cm, same arm": round(float(distal[u].mean()), 3),
                 "  and gap speed < 5": round(float((distal & (gap_speed < 5))[u].mean()), 3),
                 "before and after within 20 cm of the centre": round(float(central[u].mean()), 3),
                 "elsewhere": round(float((~distal & ~central)[u].mean()), 3),
                 "speed column missing": round(float(np.isnan(spd[u]).mean()), 3)})
    tot["n"] += len(pos); tot["known"] += int(known_a.sum()); tot["unk_distal_slow"] += int((u & distal & (gap_speed < 5)).sum())
print(pd.DataFrame(rows).to_string(index=False))
print(f"pooled RUN2 bursts at a distal platform with speed < 5, counting the unknown ones by the tracked positions around them: "
      f"({tot['known']} + {tot['unk_distal_slow']}) of {tot['n']} = {(tot['known'] + tot['unk_distal_slow']) / tot['n']:.3f}")'''
n.set(29, n.src(29)+add)
n.save()
PYEOF
python3 $TMPDIR/p2.py; date -u
```

```
Mon Dec 14 21:03:03 UTC 2026
```

**Agent calls Bash**

```bash
cd entries/ciliberti-2018; ../../executed/ciliberti-2018/.venv/bin/python -c "
import pickle,os,numpy as np
pre,fal=pickle.load(open(os.environ['TMPDIR']+'/data.pkl','rb'))
for s in (1,2,3):
    m=fal[s]['run1_mua']; print(s, m.shape, m.dtype, m[:10], m.mean(), m.std(), np.unique(np.round(m[:2000]%100,3))[:10])
    k=len(m)//2*2; m2=m[:k].reshape(-1,2).mean(1); print(' 20ms', m2.mean(), m2.std())
    print([k for k in fal[s]['config']][:20])
"
```

```
1 (656996,) float64 [595.0403681  603.65524508 610.35963993 615.12622683 617.9837941
 618.9548048  618.11627044 615.53633993 611.33428571 605.61631289] 1025.0984691620579 671.0192126159617 [0.02  0.047 0.252 0.322 0.389 0.401 0.426 0.454 0.489 0.49 ]
 20ms 1025.0984691620577 670.9383287456147
['spikedetection_behavior_23_08_2017.yaml', 'replaydetection_FM009_23_08_2017_run.yaml', 'replaydetection_FM009_23_08_2017_sleep.yaml', 'replaydetection_FM009_23_08_2017_sleep2.yaml']
2 (311019,) float64 [1011.4992071  1041.58301987 1069.74145478 1095.90689734 1120.04260725
 1142.11649541 1162.14660703 1180.17090568 1196.24329373 1210.45530185] 1010.5901463623511 535.1925191763806 [0.062 0.097 0.102 0.12  0.131 0.159 0.182 0.262 0.288 0.308]
 20ms 1010.5924401594425 535.11866526625
['spikedetection_behavior_24_08_2017.yaml', 'replaydetection_FM009_24_08_2017_run.yaml', 'replaydetection_FM009_24_08_2017_sleep.yaml']
3 (466605,) float64 [661.23328802 672.67268558 682.29345572 690.11011796 696.1121036
 700.35486536 702.90032956 703.82837071 703.23429607 701.2260632 ] 820.7303838631653 424.09465192265594 [0.163 0.181 0.263 0.264 0.297 0.329 0.355 0.367 0.415 0.426]
 20ms 820.7320858047985 424.03847395110967
['spikedetection_behavior_25_08_2017.yaml', 'replaydetection_FM009_25_08_2017_sleep.yaml', 'replaydetection_FM009_25_08_2017_run.yaml']
```

**Agent calls Bash**

```bash
cd entries/ciliberti-2018; ../../executed/ciliberti-2018/.venv/bin/python -c "
import pickle,os,numpy as np, sys; sys.path.insert(0,'.'); import hc19
pre,fal=pickle.load(open(os.environ['TMPDIR']+'/data.pkl','rb'))
for s in (1,2,3):
    print(s, list(fal[s]['synch']))
    f=fal[s]['synch'].get('prerun')
    if f is None: continue
    r1=f['n']/0.01; f2=hc19.rebin(f,2); r2=f2['n']/0.02
    print(' 10ms', r1.mean(), r1.std(), ' 20ms', r2.mean(), r2.std(), 'ratio', r2.std()/r1.std())
"
```

```
1 ['sleep1', 'sleep2', 'postrun']
2 ['sleep', 'postrun']
3 ['postrun', 'sleep']
```

**Agent calls Bash**

```bash
cd entries/ciliberti-2018; cat > $TMPDIR/p3.py <<'PYEOF'
import sys, os; sys.path.insert(0, os.environ['TMPDIR']); from nbp import NB
n=NB('reproduce_ciliberti_2018.ipynb')
n.sub(91, 'def simulate(s, ep, th_m, th_s, k=1, nb=hc19.N_BINS, labels=None):', 'def simulate(s, ep, th_m, th_s, k=1, nb=hc19.N_BINS, labels=None, mu=None):')
n.sub(91, 'idx, arm = hc19.playback(feat, th_m, th_s, *MU[s], nbins=nb, binsize=hc19.BIN * k)', 'idx, arm = hc19.playback(feat, th_m, th_s, *(mu or MU[s]), nbins=nb, binsize=hc19.BIN * k)')
s=n.src(107)
old_head='''rows = []
t0 = time.time()
for ep in ("REST", "RUN2"):
    for k in (1, 2):
        for nb in range(1, 7):
            live = simulate(2, ep, *hc19.LIVE[ep], k=k, nb=nb)
            best = None
            for tm in MUA_GRID:
                for tsh in SHARP_GRID:
                    m = simulate(2, ep, tm, tsh, k=k, nb=nb)
                    if np.isfinite(m["MCC"]) and (best is None or m["MCC"] > best["MCC"]):
                        best = m
            rows.append({"epoch": ep, "bin_ms": 10 * k, "N": nb, "window_ms": 10 * k * nb,
                         "MCC live thr": live["MCC"], "rel_lat live thr": live["rel_lat"],
                         "MCC best": best["MCC"], "rel_lat best": best["rel_lat"]})
W = pd.DataFrame(rows)
print(f"{time.time() - t0:.0f} s")
print(W.round(3).to_string(index=False))
for ep in ("REST", "RUN2"):
    w = W[W.epoch == ep]
    for rd in ("live thr", "best"):
        r1 = stats.spearmanr(w.window_ms, w[f"MCC {rd}"], nan_policy="omit").statistic
        r2 = stats.spearmanr(w.window_ms, w[f"rel_lat {rd}"], nan_policy="omit").statistic
        print(f"{ep}, thresholds {rd}: Spearman window vs MCC {r1:.3f}, vs median relative latency {r2:.3f}")'''
assert old_head in s
new='''# The MUA threshold is in SDs of the RUN1 MUA (mua.npy, 10 ms bins). For 20 ms bins the rate varies
# less, so the same theta_mua is a different effective threshold. Two scalings for 20 ms bins:
# (1) the mua.npy SD as for 10 ms bins (as the live system); (2) that SD times the ratio of the SD
# of the RUN1 MUA rate in 20 ms bins to that in 10 ms bins, from all RUN1 spikes of the
# preprocessed data (session 2).
e1 = pre[(2, "RUN1")]
st1 = np.sort(np.concatenate([v[0] for v in e1["spikes"].values()]))
sd_k = {}
for k in (1, 2):
    edges = np.arange(e1["start"], e1["stop"], hc19.BIN * k)
    sd_k[k] = (np.histogram(st1, edges)[0] / (hc19.BIN * k)).std()
SD_RATIO = sd_k[2] / sd_k[1]
print(f"RUN1 MUA rate SD, all preprocessed spikes of session 2: 10 ms {sd_k[1]:.0f} Hz, 20 ms {sd_k[2]:.0f} Hz; ratio {SD_RATIO:.3f}")
MU20 = (MU[2][0], MU[2][1] * SD_RATIO)
rows = []
t0 = time.time()
for ep in ("REST", "RUN2"):
    for k, scale in ((1, "(1) mua.npy SD"), (2, "(1) mua.npy SD"), (2, "(2) SD scaled to 20 ms")):
        mu = MU20 if scale.startswith("(2)") else None
        for nb in range(1, 7):
            live = simulate(2, ep, *hc19.LIVE[ep], k=k, nb=nb, mu=mu)
            best = None
            for tm in MUA_GRID:
                for tsh in SHARP_GRID:
                    m = simulate(2, ep, tm, tsh, k=k, nb=nb, mu=mu)
                    if np.isfinite(m["MCC"]) and (best is None or m["MCC"] > best["MCC"]):
                        best = m
            rows.append({"epoch": ep, "bin_ms": 10 * k, "SD for 20 ms": scale if k == 2 else "", "N": nb, "window_ms": 10 * k * nb,
                         "MCC live thr": live["MCC"], "rel_lat live thr": live["rel_lat"],
                         "MCC best": best["MCC"], "rel_lat best": best["rel_lat"]})
W = pd.DataFrame(rows)
print(f"{time.time() - t0:.0f} s")
print(W.round(3).to_string(index=False))
for scale in ("(1) mua.npy SD", "(2) SD scaled to 20 ms"):
    for ep in ("REST", "RUN2"):
        w = W[(W.epoch == ep) & ((W.bin_ms == 10) | (W["SD for 20 ms"] == scale))]
        for rd in ("live thr", "best"):
            r1 = stats.spearmanr(w.window_ms, w[f"MCC {rd}"], nan_policy="omit").statistic
            r2 = stats.spearmanr(w.window_ms, w[f"rel_lat {rd}"], nan_policy="omit").statistic
            print(f"20 ms bins with {scale}; {ep}, thresholds {rd}: Spearman window vs MCC {r1:.3f}, vs median relative latency {r2:.3f}")'''
n.set(107, s.replace(old_head,new))
n.save()
PYEOF
python3 $TMPDIR/p3.py && echo done
```

```
done
```

**Agent calls Bash**

```bash
cd entries/ciliberti-2018; python3 - <<'EOF'
p='hc19.py'
s=open(p).read()
old='''def _stream_tar(path, want):
    """Yield (name, bytes) for members of a remote tar.gz whose name satisfies want(name)."""
    with fsspec.open(BUCKET + path, block_size=2**22) as f:
        tf = tarfile.open(fileobj=f, mode="r|gz")
        for m in tf:
            if m.isfile() and want(m.name):
                yield m.name, tf.extractfile(m).read()
'''
new='''MEMBERS = {}   # archive path -> [(member name, size)] of every member read, for the listings asked for


def _stream_tar(path, want, stop=None):
    """Yield (name, bytes) for members of a remote tar.gz whose name satisfies want(name); every
    member name read is kept in MEMBERS[path]. stop(names_found) ends the stream early."""
    names = MEMBERS.setdefault(path, [])
    found = []
    with fsspec.open(BUCKET + path, block_size=2**22) as f:
        tf = tarfile.open(fileobj=f, mode="r|gz")
        for m in tf:
            names.append((m.name, m.size))
            if m.isfile() and want(m.name):
                found.append(m.name)
                yield m.name, tf.extractfile(m).read()
                if stop is not None and stop(found):
                    return
'''
assert old in s; s=s.replace(old,new)
old2='''def load_falcon(session, synch=True):'''
new2='''RAW = {1: "2017-08-23_09-42-01", 2: "2017-08-24_09-36-44", 3: "2017-08-25_09-50-43"}


def load_raw_events(session):
    """Events.nev and info.yaml of a session from its raw Neuralynx archive (12 to 16 GB), read as a
    stream until both are found (the members are in no fixed order); the preprocessed archive holds
    Events.nev for session 1 only."""
    path = f"data/dataset_{SESSIONS[session]}/{RAW[session]}.tar.gz"
    want = lambda n: n.endswith("/Events.nev") or n.endswith("/info.yaml")
    out = {}
    for name, b in _stream_tar(path, want, stop=lambda found: len(found) >= 2):
        out[name.split("/")[-1]] = b
    return {"nev": read_nev(out["Events.nev"]) if "Events.nev" in out else None,
            "info": yaml.safe_load(out["info.yaml"]) if "info.yaml" in out else None,
            "members_read": len(MEMBERS[path]), "archive": path}


def load_falcon(session, synch=True):'''
assert old2 in s; s=s.replace(old2,new2)
open(p,'w').write(s)
EOF
grep -n "info.yaml\|epochs" hc19.py | head
```

```
108:                 "info": yaml.safe_load(files["preprocessing_info.yaml"]) if "preprocessing_info.yaml" in files else None}
211:    """Events.nev and info.yaml of a session from its raw Neuralynx archive (12 to 16 GB), read as a
215:    want = lambda n: n.endswith("/Events.nev") or n.endswith("/info.yaml")
220:            "info": yaml.safe_load(out["info.yaml"]) if "info.yaml" in out else None,
590:def arm_bounds(*epochs):
593:    p = np.concatenate([e["pos"] for e in epochs])
```

**Agent calls Bash**

```bash
cd entries/ciliberti-2018; python3 - <<'EOF'
p='hc19.py'
s=open(p).read()
old='''def load_raw_events(session):
    """Events.nev and info.yaml of a session from its raw Neuralynx archive (12 to 16 GB), read as a
    stream until both are found (the members are in no fixed order); the preprocessed archive holds
    Events.nev for session 1 only."""
    path = f"data/dataset_{SESSIONS[session]}/{RAW[session]}.tar.gz"
    want = lambda n: n.endswith("/Events.nev") or n.endswith("/info.yaml")
    out = {}
    for name, b in _stream_tar(path, want, stop=lambda found: len(found) >= 2):'''
new='''def load_raw_events(session, events=True):
    """Events.nev (when events) and info.yaml of a session from its raw Neuralynx archive (12 to
    16 GB), read as a stream until they are found (the members are in no fixed order); the
    preprocessed archive holds Events.nev for session 1 only."""
    path = f"data/dataset_{SESSIONS[session]}/{RAW[session]}.tar.gz"
    ends = ("/Events.nev", "/info.yaml") if events else ("/info.yaml",)
    want = lambda n: n.endswith(ends)
    out = {}
    for name, b in _stream_tar(path, want, stop=lambda found: len(found) >= len(ends)):'''
assert old in s; s=s.replace(old,new); open(p,'w').write(s)
EOF
cat > $TMPDIR/raw.py <<'EOF'
import sys, os, pickle, time; sys.path.insert(0, '.')
import hc19
from concurrent.futures import ThreadPoolExecutor
t=time.time()
with ThreadPoolExecutor(3) as ex:
    f={2: ex.submit(hc19.load_raw_events, 2), 3: ex.submit(hc19.load_raw_events, 3), 1: ex.submit(hc19.load_raw_events, 1, False)}
    r={s: x.result() for s,x in f.items()}
print(time.time()-t)
for s,v in r.items(): print(s, v['members_read'], None if v['nev'] is None else len(v['nev']), v['info'] and list(v['info'])[:20])
pickle.dump(r, open(os.environ['TMPDIR']+'/raw.pkl','wb'))
pickle.dump(hc19.MEMBERS, open(os.environ['TMPDIR']+'/members_raw.pkl','wb'))
EOF
date -u; time timeout 1700 ../../executed/ciliberti-2018/.venv/bin/python $TMPDIR/raw.py
```

```
Mon Dec 14 21:04:08 UTC 2026
1009.9523429870605
2 118 1292 ['subject', 'procedures', 'implants', 'experiment', 'epochs', 'electrical-stimulation', 'environments', 'recording']
3 118 2132 ['subject', 'procedures', 'implants', 'experiment', 'epochs', 'electrical-stimulation', 'environments', 'recording']
1 8 None ['subject', 'procedures', 'implants', 'experiment', 'epochs', 'electrical-stimulation', 'environments', 'recording']

real	16m50.903s
user	4m33.686s
sys	0m57.203s
```

**Agent calls Bash**

```bash
cd entries/ciliberti-2018; cat > $TMPDIR/x5.py <<'EOF'
import sys, os, pickle, numpy as np, pandas as pd; sys.path.insert(0, '.')
import hc19
pre, fal = pickle.load(open(os.environ['TMPDIR']+'/data.pkl','rb'))
r = pickle.load(open(os.environ['TMPDIR']+'/raw.pkl','rb'))
for s in (1,2,3):
    print(s, r[s]['info']['epochs'])
for s in (2,3):
    nev=r[s]['nev']; print(s, pd.Series([x.decode() for x in nev['s']]).value_counts().to_dict())
    nt=hc19.nev_detections(nev)
    for ep in ("REST","RUN2"):
        e=pre[(s,ep)]
        tn=nt[(nt>=e['start'])&(nt<=e['stop'])]
        ft,fa,_,_=hc19.falcon_detections(fal[s],ep); ft=ft[(ft>=e['start'])&(ft<=e['stop'])]
        j=np.clip(np.searchsorted(ft,tn)-1,0,None)
        d=(tn-ft[j])*1000
        print(s,ep,len(tn),len(ft),np.percentile(d,[0,5,50,95,100]).round(3), 'added', np.median(d-10).round(3), np.percentile(d-10,95).round(3))
EOF
../../executed/ciliberti-2018/.venv/bin/python $TMPDIR/x5.py
```

```
1 [{'id': 'prerun', 'time': [4723.112059, 5950.380008]}, {'id': 'sleep', 'time': [5987.585834, 7891.012035]}, {'id': 'postrun', 'time': [7916.0, 9165.190027]}]
2 [{'id': 'prerun', 'time': [2597.01981, 3451.451954]}, {'id': 'sleep', 'time': [3486.698235, 5170.0]}, {'id': 'postrun', 'time': [5223.195786, 6502.024803]}]
3 [{'id': 'prerun', 'time': [2321.901286, 3217.013833], 'comments': None, 'environment': None, 'behavior': {'task': None, 'performance': None, 'comments': None}, 'manipulation': {'ripple-detection': False, 'stimulation': False}}, {'id': 'sleep', 'time': [3302.945785, 4752.2558], 'comments': None, 'environment': None, 'behavior': {'task': None, 'performance': None, 'comments': None}, 'manipulation': {'replay-detection': True, 'ripple-detection': False, 'stimulation': False}}, {'id': 'postrun', 'time': [4810.320432, 6020.708418], 'comments': None, 'environment': None, 'behavior': {'task': None, 'performance': None, 'comments': None}, 'manipulation': {'replay-detection': True, 'ripple-detection': False, 'stimulation': False}}]
2 {'detection': 609, 'TTL Input on AcqSystem1_0 board 0 port 3 value (0x0000).': 609, 'Starting Recording': 1, 'AD Record Loss Detected(AcqSystem1): Start Lost Data Section 174. ': 1, 'AD Record Loss Detected(AcqSystem1): End Lost Data Section 174. Packets Lost: 1/356, Timeframe: 62': 1, 'AD Record Loss Detected(AcqSystem1): Start Lost Data Section 175. ': 1, 'AD Record Loss Detected(AcqSystem1): End Lost Data Section 175. Packets Lost: 1/357, Timeframe: 63': 1, 'AD Record Loss Detected(AcqSystem1): Start Lost Data Section 176. ': 1, 'AD Record Loss Detected(AcqSystem1): End Lost Data Section 176. Packets Lost: 1/358, Timeframe: 62': 1, 'AD Record Loss Detected(AcqSystem1): Start Lost Data Section 177. ': 1, 'AD Record Loss Detected(AcqSystem1): End Lost Data Section 177. Packets Lost: 1/359, Timeframe: 63': 1, 'AD Record Loss Detected(AcqSystem1): Start Lost Data Section 178. ': 1, 'AD Record Loss Detected(AcqSystem1): End Lost Data
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 - <<'EOF'
import yaml
c=yaml.safe_load(open('claims/ciliberti-2018.yaml'))
for x in c['claims']:
    if x['id'] in ('table1-bursts-per-epoch',):
        print(yaml.safe_dump(x, width=150, sort_keys=False))
EOF
```

```
id: table1-bursts-per-epoch
statement: Per session and epoch, the number of reference bursts, their rate and mean duration are as in Table 1, with higher burst rates in RUN2 (0.56
  to 0.64 Hz) than in REST (0.38 to 0.43 Hz).
source: Table 1
inferred: Numbers from Table 1 (Overview of datasets); no sentence of the text states them.
depends_on:
- reference-burst-counts
expected:
- quantity: dataset 1 REST, number of reference bursts
  value: 297
  tolerance: 29.7
- quantity: dataset 1 REST, burst rate
  value: 0.4
  tolerance: 0.04
  unit: Hz
- quantity: dataset 1 REST, mean burst duration
  value: 107.2
  tolerance: 10.72
  unit: ms
- quantity: dataset 1 RUN2, number of reference bursts
[... 57 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/ciliberti-2018; python3 - <<'EOF'
import json
nb=json.load(open('reproduce_ciliberti_2018.ipynb'))
for i in [0,4,5,6,8,10,25,26,88,90]:
    print(f"=== {i}"); print(''.join(nb['cells'][i]['source']))
EOF
```

```
=== 0
# Reproducing Ciliberti, Michon & Kloosterman (2018) from CRCNS hc-19

Paper. Ciliberti D, Michon F, Kloosterman F (2018). Real-time classification of
experience-related ensemble spiking patterns for closed-loop applications. *eLife* 7:e36275,
[doi:10.7554/eLife.36275](https://doi.org/10.7554/eLife.36275). The claims file
(`claims/ciliberti-2018.yaml`) was written from the version of record (PMC6207426).

Data set. CRCNS [hc-19](https://doi.org/10.6080/K0PN93T4), read anonymously from the public
bucket `crcnsarchive` (`hc-19/live/`). CRCNS data sets are not versioned, so the version is
`unversioned`; the bucket holds one copy (data description version 0.6, 22 October 2018, the only
version listed in its change history), which is the copy the paper cites by its DOI, so it is the
one pinned. MD5 sums of the files read, from the data set's `checksums.md5`:

| file | md5 |
|---|---|
| data/PreprocessedDatasets.tar.gz | c2781b7efa07afa2722bf19a5d7ec593 |
| data/dataset_2017_08_23/falcon_files.tar.gz | 01a3efbba43c8646b7ccdeb36e752b59 |
| data/dataset_2017_08_24/falcon_files.tar.gz | a26ca5923e39091a629cddfa47521bc1 |
| data/dataset_2017_08_25/falcon_files.tar.gz | 34025f6824e751a42149fd6fcf1e01cf |
[... 102 more lines not kept]
```

**Agent calls Bash**

```bash
curl -s https://crcnsarchive.s3-us-west-2.amazonaws.com/hc-19/live/checksums.md5
```

Result: the fetched text is not kept.

**Agent**

Now the patches for loading, listings, TTL hits, table1, fig1e.

**Agent calls Bash**

```bash
cd entries/ciliberti-2018; cat > $TMPDIR/p4.py <<'PYEOF'
import sys, os; sys.path.insert(0, os.environ['TMPDIR']); from nbp import NB
n=NB('reproduce_ciliberti_2018.ipynb')
# header
n.sub(0, '''| data/dataset_2017_08_25/falcon_files.tar.gz | 34025f6824e751a42149fd6fcf1e01cf |

The raw Neuralynx archives (12.5 to 16.2 GB each) and the videos are not read: the analysis needs
only the preprocessed spikes and position, the reference bursts and their posteriors, and the
Falcon output (online posteriors, detections, configuration).''', '''| data/dataset_2017_08_25/falcon_files.tar.gz | 34025f6824e751a42149fd6fcf1e01cf |
| data/dataset_2017_08_23/2017-08-23_09-42-01.tar.gz (info.yaml only) | 812181435487de3cd2b649a23f07389d |
| data/dataset_2017_08_24/2017-08-24_09-36-44.tar.gz (Events.nev and info.yaml) | a658b863ae63eaa474e911f5f4955923 |
| data/dataset_2017_08_25/2017-08-25_09-50-43.tar.gz (Events.nev and info.yaml) | 7d189261aefa54d5eb01bf0aaea0d309 |

The raw Neuralynx archives (12.5 to 16.2 GB each) are read as a stream only up to the members
needed: Events.nev of sessions 2 and 3 (the detection TTLs; the preprocessed archive holds it for
session 1 only) and info.yaml of each session (the epochs). This takes about 17 min, in parallel
with the rest of the loading. The videos are not read.''')
n.sub(0, "| fig6a-tetrodes-improve-detection, fig6a-latency-and-nonburst, figs6-1-sensitivity-drives-mcc, fig6bc-run-decoding-weak-predictor | no | the threshold optimisation over the full grid for each of 579 tetrode subsets in two epochs is estimated at 68 min, over the notebook limit |\n", "FIG6ROW\n")
# loading
n.sub(1, '''with ThreadPoolExecutor(4) as ex:
    fut_pre = ex.submit(hc19.load_preprocessed)
    fut_fal = {s: ex.submit(hc19.load_falcon, s) for s in (1, 2, 3)}
    pre = fut_pre.result()
    fal = {s: f.result() for s, f in fut_fal.items()}''', '''with ThreadPoolExecutor(7) as ex:
    fut_raw = {s: ex.submit(hc19.load_raw_events, s, s != 1) for s in (1, 2, 3)}
    fut_pre = ex.submit(hc19.load_preprocessed)
    fut_fal = {s: ex.submit(hc19.load_falcon, s) for s in (1, 2, 3)}
    pre = fut_pre.result()
    fal = {s: f.result() for s, f in fut_fal.items()}
    raw = {s: f.result() for s, f in fut_raw.items()}''')
PYEOF
python3 $TMPDIR/p4.py; grep -n "FIG6ROW" reproduce_ciliberti_2018.ipynb
```

```
(Bash completed with no output)
```

**Agent calls Bash**

```bash
cd entries/ciliberti-2018; python3 - <<'EOF'
import os
p=os.environ['TMPDIR']+'/p4.py'
s=open(p).read()
s=s.replace('''n.sub(0, "| fig6a-tetrodes-improve-detection, fig6a-latency-and-nonburst, figs6-1-sensitivity-drives-mcc, fig6bc-run-decoding-weak-predictor | no | the threshold optimisation over the full grid for each of 579 tetrode subsets in two epochs is estimated at 68 min, over the notebook limit |\\n", "FIG6ROW\\n")\n''','')
open(p,'w').write(s)
EOF
grep -c FIG6 $TMPDIR/p4.py; cat >> $TMPDIR/p4.py <<'PYEOF'
# TTL check, all sessions
n.set(7, '''# Detection times: the "detection" TTLs of Events.nev (session 1 from the preprocessed archive,
# sessions 2 and 3 from the raw archives) against Falcon's records of the same detections.
NEV = {1: pre[(1, "REST")]["nev"], 2: raw[2]["nev"], 3: raw[3]["nev"]}
nev_t = {s: hc19.nev_detections(NEV[s]) for s in (1, 2, 3)}
print("Events.nev is deposited twice for session 1 (sleep and postrun folders); identical:",
      pre[(1, "REST")]["nev_bytes"] == pre[(1, "RUN2")]["nev_bytes"])
for s in (1, 2, 3):
    ev = pd.Series([x.decode() for x in NEV[s]["s"]])
    print(f"session {s} event strings:", ev[~ev.str.startswith("AD Record Loss")].value_counts().to_dict(),
          f"(and {int(ev.str.startswith('AD Record Loss').sum())} 'AD Record Loss' events)")
rows = []
for (s, ep) in EPOCHS:
    e = pre[(s, ep)]
    tn = nev_t[s][(nev_t[s] >= e["start"]) & (nev_t[s] <= e["stop"])]
    ft, fa, _, _ = hc19.falcon_detections(fal[s], ep)
    ft = ft[(ft >= e["start"]) & (ft <= e["stop"])]
    j = np.clip(np.searchsorted(tn, ft), 1, len(tn) - 1)
    d = np.where(np.abs(tn[j] - ft) < np.abs(tn[j - 1] - ft), tn[j] - ft, tn[j - 1] - ft) * 1000
    rows.append({"session": s, "epoch": ep, "TTL detections": len(tn), "Falcon detections": len(ft),
                 "TTL minus Falcon time, ms (min, 5%, median, 95%, max)": np.round(np.percentile(d, [0, 5, 50, 95, 100]), 3)})
print(pd.DataFrame(rows).to_string(index=False))
for s in (1, 2, 3):
    inside_ep = np.zeros(len(nev_t[s]), bool)
    for ep in ("REST", "RUN2"):
        inside_ep |= (nev_t[s] >= pre[(s, ep)]["start"]) & (nev_t[s] <= pre[(s, ep)]["stop"])
    print(f"session {s}: TTL detections outside the REST and RUN2 epochs: {int((~inside_ep).sum())}")
print("session 1, TTLs of the sleep1 run, before the REST epoch:", int(((nev_t[1] > 6000) & (nev_t[1] < pre[(1, "REST")]["start"])).sum()))''')
n.set(8, '''Every Falcon detection inside the REST and RUN2 epochs of all three sessions has a TTL in
Events.nev 10.4 to 16.3 ms later (the table above). The Falcon hardware time is taken as that of
the first sample of the last 10 ms bin, so the TTL follows the end of the bin by 0.4 to 6.3 ms and
the two share the Neuralynx clock. This rests on the data (no TTL comes less than 10 ms after its
Falcon time in any session); the Falcon documentation was not checked. The detection time used
below is the TTL time in all sessions; the end of the triggering bin (Falcon time + 10 ms) is shown
as a variant ("Falcon times").''')
n.sub(15, '''Online hits are the TTL detections in the REST and RUN2 epochs: from Events.nev in session 1 and
from the Falcon output (end of the triggering bin) in sessions 2 and 3. The arm of a session 1 TTL
is that of the Falcon detection it follows.''', '''Online hits are the TTL detections of Events.nev in the REST and RUN2 epochs of each session. The
arm of a TTL is that of the Falcon detection it follows.''')
n.sub(15, '''Two
details are open and both readings are run: whether the line fit uses the arm's posterior as it is
or renormalised in each time bin, and whether the full burst's bias max must be lower than that of
both halves or of the half with replay for a long burst to be split.''', '''Two
details of the split of a long burst are open and each is run both ways: whether the full burst's
bias max (as the Methods say) or its bias max score (as the claims file says the code compares) is
compared, and whether it must be lower than that of both halves (the Methods' "the partial
events") or only of the half with replay. The main reading compares the bias max with both halves.
Whether the line fit uses the arm's posterior as it is or renormalised in each time bin is also
run; it changes no label.''')
n.sub(16, '''    if s == 1 and source == "main":
        tn = nev_t[(nev_t >= e["start"]) & (nev_t <= e["stop"])]''', '''    if source == "main":
        tn = nev_t[s][(nev_t[s] >= e["start"]) & (nev_t[s] <= e["stop"])]''')
# table1 info.yaml reading
n.sub(25, '''for name, get in [("recomputed, span 750", lambda s, ep: REF[(750, 0.0, s, ep)]),
                  ("stored", lambda s, ep: pre[(s, ep)]["bursts"])]:
    rows, n_ok = [], 0
    for (s, ep), (n_ex, r_ex, d_ex) in T1.items():
        b = get(s, ep)
        e = pre[(s, ep)]
        dur = e["stop"] - e["start"]''', '''INFO_EP = {(s, ep): next(x["time"] for x in raw[s]["info"]["epochs"] if x["id"] == hc19.EPOCH_DIR[ep]) for (s, ep) in EPOCHS}
print("epochs of info.yaml (s):", {f"{s} {ep}": [round(x, 1) for x in v] for (s, ep), v in INFO_EP.items()})
print("recorded time of the preprocessed files (s):", {f"{s} {ep}": [round(pre[(s, ep)]["start"], 1), round(pre[(s, ep)]["stop"], 1)] for (s, ep) in EPOCHS})
for name, get, dur_of in [("recomputed, span 750; rate over the recorded time", lambda s, ep: REF[(750, 0.0, s, ep)], lambda s, ep: pre[(s, ep)]["stop"] - pre[(s, ep)]["start"]),
                          ("stored; rate over the recorded time", lambda s, ep: pre[(s, ep)]["bursts"], lambda s, ep: pre[(s, ep)]["stop"] - pre[(s, ep)]["start"]),
                          ("recomputed, span 750; rate over the info.yaml epoch", lambda s, ep: REF[(750, 0.0, s, ep)], lambda s, ep: np.diff(INFO_EP[(s, ep)])[0]),
                          ("stored; rate over the info.yaml epoch", lambda s, ep: pre[(s, ep)]["bursts"], lambda s, ep: np.diff(INFO_EP[(s, ep)])[0])]:
    rows, n_ok = [], 0
    for (s, ep), (n_ex, r_ex, d_ex) in T1.items():
        b = get(s, ep)
        dur = dur_of(s, ep)''')
n.set(26, '''The criterion's two readings of the duration are both run: the epoch of `info.yaml` (from the raw
archives) and the recorded time, the span of the preprocessed files (HDF5 `general/start_time` and
`general/stop_time`), over which the reference bursts were detected. The `info.yaml` epochs are
longer than the preprocessed ones (the sleep epoch of session 1 starts at 5988 s, before the
`sleep1` Falcon run, while the preprocessed REST epoch starts at 7035 s).
''')
# fig1e pooled
n.set(87, '''added, rows = [], []
for (s, ep) in EPOCHS:
    e = pre[(s, ep)]
    tn = nev_t[s][(nev_t[s] >= e["start"]) & (nev_t[s] <= e["stop"])]
    ft, _, _, _ = hc19.falcon_detections(fal[s], ep)
    ft = ft[(ft >= e["start"]) & (ft <= e["stop"])]
    j = np.searchsorted(ft, tn) - 1
    a = (tn - (ft[j] + hc19.BIN)) * 1000
    added.append(a)
    rows.append({"session": s, "epoch": ep, "detections": len(a), "median ms": round(float(np.median(a)), 3),
                 "95th pct ms": round(float(np.percentile(a, 95)), 3), "within 2.2 ms": round(float(np.mean(a <= 2.2)), 3)})
print(pd.DataFrame(rows).to_string(index=False))
added = np.concatenate(added)
print(f"all sessions pooled, {len(added)} detections: added latency median {np.median(added):.3f} ms, 95th percentile {np.percentile(added, 95):.3f} ms, "
      f"fraction within 2.2 ms {np.mean(added <= 2.2):.3f}, range {added.min():.2f} to {added.max():.2f} ms")
s1 = np.concatenate(added_s1 := [r for r in []]) if False else None
a1 = added[: sum(r["detections"] for r in rows if r["session"] == 1)]
print(f"session 1 alone, {len(a1)} detections: median {np.median(a1):.3f} ms, 95th percentile {np.percentile(a1, 95):.3f} ms")
print("expected: median 1.1 (tolerance 0.11), 95th percentile 2.2 (0.22)")''')
n.set(88, '''The time stamp of the first sample after the N bins is taken as the Falcon hardware time of the
last bin plus 10 ms (the hardware time is that of the bin's first sample; data check above). The
TTLs of sessions 2 and 3 come from Events.nev in the raw archives. The figure legend's variant (up
to the posterior) cannot be computed, as the Falcon logs hold no per-detection time stamps on the
Neuralynx clock.''')
# cell 43 label
n.sub(43, 'print(f"reading (b), in-burst immobile over REST and RUN2: {pooled_in:.3f}")', 'print(f"reading (b), in-burst immobile over REST and RUN2: {pooled_in:.3f}; REST has no speed (0 of {res[\'REST\'][3]} in-burst hits with a speed), "\n      f"so this is the RUN2 value and reading (b) cannot be computed")')
n.save()
PYEOF
python3 $TMPDIR/p4.py && git diff --stat
```

```
0
 entries/ciliberti-2018/hc19.py                     |  42 ++-
 .../ciliberti-2018/reproduce_ciliberti_2018.ipynb  | 314 ++++++++++++++-------
 2 files changed, 255 insertions(+), 101 deletions(-)
```

**Agent calls Bash**

```bash
cd entries/ciliberti-2018; cat > $TMPDIR/p5.py <<'PYEOF'
import sys, os; sys.path.insert(0, os.environ['TMPDIR']); from nbp import NB
n=NB('reproduce_ciliberti_2018.ipynb')
n.sub(87, 's1 = np.concatenate(added_s1 := [r for r in []]) if False else None\n', '')
n.save()
PYEOF
python3 $TMPDIR/p5.py; date -u
```

```
Mon Dec 14 21:22:16 UTC 2026
```

**Agent calls Bash**

```bash
cd entries/ciliberti-2018; ../../executed/ciliberti-2018/.venv/bin/python - <<'EOF'
import sys; sys.path.insert(0,'.'); import hc19, collections
names=[]
for name,b in hc19._stream_tar("data/dataset_2017_08_24/falcon_files.tar.gz", lambda n: False): pass
m=hc19.MEMBERS["data/dataset_2017_08_24/falcon_files.tar.gz"]
print(len(m))
d=collections.Counter('/'.join(n.split('/')[:4]) for n,_ in m)
for k,v in sorted(d.items()): print(k,v)
EOF
```

```
361
falcon 1
falcon/config_files 1
falcon/config_files/replaydetection_FM009_24_08_2017_run.yaml 1
falcon/config_files/replaydetection_FM009_24_08_2017_sleep.yaml 1
falcon/config_files/spikedetection_behavior_24_08_2017.yaml 1
falcon/encodingmodel_precomputations 1
falcon/encodingmodel_precomputations/24_08_2017 1
falcon/encodingmodel_precomputations/24_08_2017/T.npy 1
falcon/encodingmodel_precomputations/24_08_2017/TT1 6
falcon/encodingmodel_precomputations/24_08_2017/TT10 6
falcon/encodingmodel_precomputations/24_08_2017/TT11 6
falcon/encodingmodel_precomputations/24_08_2017/TT12 6
falcon/encodingmodel_precomputations/24_08_2017/TT14 6
falcon/encodingmodel_precomputations/24_08_2017/TT18 6
falcon/encodingmodel_precomputations/24_08_2017/TT19 6
falcon/encodingmodel_precomputations/24_08_2017/TT2 6
falcon/encodingmodel_precomputations/24_08_2017/TT20 6
falcon/encodingmodel_precomputations/24_08_2017/TT22 6
falcon/encodingmodel_precomputations/24_08_2017/TT24 6
[... 23 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/ciliberti-2018; cat > $TMPDIR/p6.py <<'PYEOF'
import sys, os; sys.path.insert(0, os.environ['TMPDIR']); from nbp import NB
n=NB('reproduce_ciliberti_2018.ipynb')
code='''# Archive listings: every member of PreprocessedDatasets.tar.gz and of the three Falcon archives
# (read whole), and the members of the raw archives read before Events.nev and info.yaml were found.
from collections import Counter
pp = hc19.MEMBERS["data/PreprocessedDatasets.tar.gz"]
print(f"PreprocessedDatasets.tar.gz: {len(pp)} members")
for folder in sorted({n.split("/")[1] for n, _ in pp if n.count("/") >= 2}):
    files = sorted(n.split("/")[-1] for n, _ in pp if n.split("/")[1:2] == [folder] and n.count("/") >= 2)
    print(f"  {folder}: {files}")
print("Events.nev members:", [n for n, _ in pp if n.endswith("Events.nev")])
for s in (1, 2, 3):
    path = f"data/dataset_{hc19.SESSIONS[s]}/falcon_files.tar.gz"
    m = hc19.MEMBERS[path]
    print(f"\\n{path}: {len(m)} members, total {sum(sz for _, sz in m) / 1e6:.0f} MB; folders (members):")
    for k, v in sorted(Counter("/".join(n.split("/")[:3]) for n, _ in m if n.count("/") >= 2).items()):
        print(f"  {k} ({v})")
    print("  members whose name holds 'stress', 'test' or 'board':", [n for n, _ in m if any(w in n.lower() for w in ("stress", "test", "board"))])
for s in (1, 2, 3):
    print(f"\\n{raw[s]['archive']}: {raw[s]['members_read']} members read until {'Events.nev and ' if s != 1 else ''}info.yaml were found; "
          f"Events.nev found: {raw[s]['nev'] is not None}")'''
n.insert(6, "code", code, ["sanity"])
n.save()
PYEOF
python3 $TMPDIR/p6.py; python3 - <<'EOF'
import json
nb=json.load(open('reproduce_ciliberti_2018.ipynb'))
for i,c in enumerate(nb['cells'][:12]): print(i, c['cell_type'], c['metadata'].get('tags'), ''.join(c['source'])[:60].replace('\n',' '))
EOF
```

```
0 markdown None # Reproducing Ciliberti, Michon & Kloosterman (2018) from CR
1 code None import time import zlib from concurrent.futures import Threa
2 markdown None ## Data check
3 code ['sanity'] rows = [] for (s, ep), e in pre.items():     pos = e["pos"][
4 markdown None Three sessions of one rat, each with RUN1, REST and RUN2, as
5 code ['sanity'] rows = [] for s in (1, 2, 3):     f = fal[s]     for run, fe
6 code ['sanity'] # Archive listings: every member of PreprocessedDatasets.tar
7 markdown None The Falcon output holds, per 10 ms bin, the spike count and 
8 code ['sanity'] # Detection times: the "detection" TTLs of Events.nev (sessi
9 markdown None Every Falcon detection inside the REST and RUN2 epochs of al
10 code ['sanity'] # Clock of spikes, bursts and position: the bursts recompute
11 markdown None The stored reference bursts are recovered from the spikes on
```

**Agent calls Bash**

```bash
cd entries/ciliberti-2018; cat > $TMPDIR/x7.py <<'EOF'
import sys, os, pickle, numpy as np, time; sys.path.insert(0,'.'); import hc19
pre, fal = pickle.load(open(os.environ['TMPDIR']+'/data.pkl','rb'))
for s in (1,2,3):
    P=pre[(s,'REST')]['posteriors']; print(s, 'offline bins', {p.shape[1] for p in P}, 'online grid', len(fal[s]['grid']), fal[s]['content_nodes'].tolist())
    m=np.concatenate(P+pre[(s,'RUN2')]['posteriors']).mean(0)
    print('  mass<1e-4 idx', np.where(m<1e-4)[0][:5], '...', [ (i) for i in np.where(np.diff((m<1e-4).astype(int))!=0)[0]])
T1R = {(1, "REST"): (42, 15), (1, "RUN2"): (345, 85), (2, "REST"): (68, 34), (2, "RUN2"): (315, 77), (3, "REST"): (134, 46), (3, "RUN2"): (334, 62)}
for name in ('gaps','content'):
  t=time.time(); out={}
  for s in (1,2,3):
    arms = hc19.arm_slices_offline(pre[(s,'REST')]['posteriors']+pre[(s,'RUN2')]['posteriors']) if name=='gaps' else [slice(a,b+1) for a,b in fal[s]['content_nodes']]
    for ep in ('REST','RUN2'):
        rng=np.random.default_rng(1)
        L=[hc19.classify_burst(P,b[1]-b[0],arms,rng) for P,b in zip(pre[(s,ep)]['posteriors'],pre[(s,ep)]['bursts'])]
        out[(s,ep)]=(sum(l['replay'] for l in L), sum(l['joint'] for l in L))
  print(name, out, 'expected', T1R, time.time()-t)
EOF
../../executed/ciliberti-2018/.venv/bin/python $TMPDIR/x7.py
```

```
1 offline bins {253} online grid 253 [[0, 59], [93, 153], [193, 252]]
  mass<1e-4 idx [65 66 67 68 69] ... [np.int64(64), np.int64(87), np.int64(158), np.int64(186)]
2 offline bins {253} online grid 251 [[0, 60], [90, 157], [190, 250]]
  mass<1e-4 idx [63 64 65 66 67] ... [np.int64(62), np.int64(75), np.int64(78), np.int64(86), np.int64(159), np.int64(186)]
3 offline bins {252} online grid 252 [[0, 56], [90, 160], [190, 251]]
  mass<1e-4 idx [59 60 61 62 63] ... [np.int64(58), np.int64(86), np.int64(162), np.int64(186)]
gaps {(1, 'REST'): (53, 14), (1, 'RUN2'): (353, 51), (2, 'REST'): (96, 36), (2, 'RUN2'): (346, 37), (3, 'REST'): (140, 29), (3, 'RUN2'): (352, 22)} expected {(1, 'REST'): (42, 15), (1, 'RUN2'): (345, 85), (2, 'REST'): (68, 34), (2, 'RUN2'): (315, 77), (3, 'REST'): (134, 46), (3, 'RUN2'): (334, 62)} 10.428003311157227
content {(1, 'REST'): (52, 14), (1, 'RUN2'): (351, 51), (2, 'REST'): (96, 36), (2, 'RUN2'): (345, 38), (3, 'REST'): (139, 27), (3, 'RUN2'): (352, 23)} expected {(1, 'REST'): (42, 15), (1, 'RUN2'): (345, 85), (2, 'REST'): (68, 34), (2, 'RUN2'): (315, 77), (3, 'REST'): (134, 46), (3, 'RUN2'): (334, 62)} 9.822871685028076
```

**Agent calls Bash**

```bash
cd entries/ciliberti-2018; cat > $TMPDIR/p7.py <<'PYEOF'
import sys, os; sys.path.insert(0, os.environ['TMPDIR']); from nbp import NB
n=NB('reproduce_ciliberti_2018.ipynb')
assert n.src(47).startswith('def replay_summary')
add='''
# Variant: the arms taken from the content nodes of the deposited Falcon environment
# (content_nodes.npy) in place of the gaps of the offline posterior mass. The offline grids have
# 253, 253 and 252 bins and the online grids 253, 251 and 252, so in session 2 the content nodes
# may be off by up to 2 bins.
ARMS_CN = {s: [slice(int(a), int(b) + 1) for a, b in fal[s]["content_nodes"]] for s in (1, 2, 3)}
LAB_CN = {}
for (s, ep) in EPOCHS:
    rng_cn = np.random.default_rng(seed("replay-fraction"))
    LAB_CN[(s, ep)] = [hc19.classify_burst(P, b[1] - b[0], ARMS_CN[s], rng_cn, split_rule=MAIN[1], compare=MAIN[0])
                       for P, b in zip(pre[(s, ep)]["posteriors"], pre[(s, ep)]["bursts"])]
v = replay_summary(LAB_CN)
print("arms from content_nodes.npy (main split reading):", v[0], "replay bursts;", [round(x, 3) for x in v[1:]],
      f"(all, REST, RUN2, joint); within tolerance {sum(abs(x - e) <= t for x, (e, t) in zip(v, EXP_RF))} of 5")
print("  per epoch (replay, joint), gaps of mass:", {f"{s} {ep}": (sum(l['replay'] for l in LAB[(s, ep)]), sum(l['joint'] for l in LAB[(s, ep)])) for (s, ep) in EPOCHS})
print("  per epoch (replay, joint), content nodes:", {f"{s} {ep}": (sum(l['replay'] for l in LAB_CN[(s, ep)]), sum(l['joint'] for l in LAB_CN[(s, ep)])) for (s, ep) in EPOCHS})
print("  bursts whose replay label differs between the two arm definitions:",
      sum(a["replay"] != b["replay"] for k in EPOCHS for a, b in zip(LAB[k], LAB_CN[k])), "of", sum(len(LAB[k]) for k in EPOCHS))'''
n.set(47, n.src(47)+add)
n.save()
PYEOF
python3 $TMPDIR/p7.py && echo ok
```

```
ok
```

**Agent calls Bash**

```bash
cd entries/ciliberti-2018; cat > $TMPDIR/dev2.py <<'EOF'
import json, sys, os, pickle, time
import matplotlib; matplotlib.use("Agg")
sys.path.insert(0, os.getcwd())
import hc19
nb = json.load(open(sys.argv[1]))
cells = [''.join(c['source']) for c in nb['cells']]
G = {}
src1 = cells[1].split("with ThreadPoolExecutor")[0]
exec(src1, G)
from concurrent.futures import ThreadPoolExecutor
with ThreadPoolExecutor(4) as ex:
    fp = ex.submit(hc19.load_preprocessed); ff = {s: ex.submit(hc19.load_falcon, s) for s in (1,2,3)}
    G['pre'] = fp.result(); G['fal'] = {s: f.result() for s, f in ff.items()}
G['raw'] = pickle.load(open(os.environ['TMPDIR'] + '/raw.pkl', 'rb'))
hc19.MEMBERS.update(pickle.load(open(os.environ['TMPDIR'] + '/members_raw.pkl', 'rb')))
exec('EPOCHS = [(s, ep) for s in (1, 2, 3) for ep in ("REST", "RUN2")]', G)
upto = int(sys.argv[2]); skip = eval(sys.argv[3]) if len(sys.argv) > 3 else ()
for i in range(2, upto):
    c = nb['cells'][i]
    if c['cell_type'] == 'code' and i not in skip:
        t = time.time()
        print(f"----- [cell {i} {c['metadata'].get('tags')}]", flush=True)
        exec(cells[i], G)
        print(f"[{time.time()-t:.0f}s]", flush=True)
EOF
date -u; time ../../executed/ciliberti-2018/.venv/bin/python $TMPDIR/dev2.py reproduce_ciliberti_2018.ipynb 200 > $TMPDIR/dev_out.txt 2>&1; tail -5 $TMPDIR/dev_out.txt; date -u
```

```
Mon Dec 14 21:24:38 UTC 2026

real	1m23.410s
user	0m32.406s
sys	0m12.236s
  File "/tmp/claude-1001/dev2.py", line 23, in <module>
    exec(cells[i], G)
    ~~~~^^^^^^^^^^^^^
  File "<string>", line 10, in <module>
TypeError: '>=' not supported between instances of 'dict' and 'int'
Mon Dec 14 21:26:01 UTC 2026
```

**Agent calls Bash**

```bash
grep -n "^-----" $TMPDIR/dev_out.txt | tail -2; cd entries/ciliberti-2018; grep -n "nev_t" reproduce_ciliberti_2018.ipynb | head -20
```

```
121:----- [cell 10 ['sanity']]
132:----- [cell 13 ['finding-session1-two-rest-runs']]
235:    "nev_t = {s: hc19.nev_detections(NEV[s]) for s in (1, 2, 3)}\n",
245:    "    tn = nev_t[s][(nev_t[s] >= e[\"start\"]) & (nev_t[s] <= e[\"stop\"])]\n",
254:    "    inside_ep = np.zeros(len(nev_t[s]), bool)\n",
256:    "        inside_ep |= (nev_t[s] >= pre[(s, ep)][\"start\"]) & (nev_t[s] <= pre[(s, ep)][\"stop\"])\n",
258:    "print(\"session 1, TTLs of the sleep1 run, before the REST epoch:\", int(((nev_t[1] > 6000) & (nev_t[1] < pre[(1, \"REST\")][\"start\"])).sum()))"
342:    "print(\"TTL detections in Events.nev during sleep1:\", int(((nev_t >= 6074) & (nev_t < e[\"start\"])).sum()))"
418:    "        tn = nev_t[s][(nev_t[s] >= e[\"start\"]) & (nev_t[s] <= e[\"stop\"])]\n",
1753:    "    tn = nev_t[s][(nev_t[s] >= e[\"start\"]) & (nev_t[s] <= e[\"stop\"])]\n",
```

**Agent calls Bash**

```bash
cd entries/ciliberti-2018; sed -i 's/((nev_t >= 6074) \& (nev_t < e\[\\"start\\"\])).sum()/((nev_t[1] >= 6074) \& (nev_t[1] < e[\\"start\\"])).sum()/' reproduce_ciliberti_2018.ipynb; grep -n "6074) &" reproduce_ciliberti_2018.ipynb; time ../../executed/ciliberti-2018/.venv/bin/python $TMPDIR/dev2.py reproduce_ciliberti_2018.ipynb 200 > $TMPDIR/dev_out.txt 2>&1; tail -5 $TMPDIR/dev_out.txt; date -u
```

```
342:    "print(\"TTL detections in Events.nev during sleep1:\", int(((nev_t[1] >= 6074) & (nev_t[1] < e[\"start\"])).sum()))"

real	6m48.983s
user	5m48.064s
sys	0m14.656s
Traceback (most recent call last):
  File "/tmp/claude-1001/dev2.py", line 19, in <module>
    c = nb['cells'][i]
        ~~~~~~~~~~~^^^
IndexError: list index out of range
Mon Dec 14 21:32:56 UTC 2026
```

**Agent calls Bash**

```bash
sed -n 1,400p $TMPDIR/dev_out.txt | grep -v "Warning\|warn\|^  ret\|^  return" | sed -n 1,400p | cut -c1-260 | awk 'NR>=60'
```

```
falcon/log/falcon.g2log.20170823-111249.log (1)
  falcon/output/postrun (94)
  falcon/output/prerun (67)
  falcon/output/sleep1 (90)
  falcon/output/sleep2 (91)
  members whose name holds 'stress', 'test' or 'board': []

data/dataset_2017_08_24/falcon_files.tar.gz: 361 members, total 1166 MB; folders (members):
  falcon/config_files/replaydetection_FM009_24_08_2017_run.yaml (1)
  falcon/config_files/replaydetection_FM009_24_08_2017_sleep.yaml (1)
  falcon/config_files/spikedetection_behavior_24_08_2017.yaml (1)
  falcon/encodingmodel_precomputations/24_08_2017 (101)
  falcon/log/falcon.g2log.20170824-101702.log (1)
  falcon/log/falcon.g2log.20170824-103902.log (1)
  falcon/log/falcon.g2log.20170824-110058.log (1)
  falcon/output/postrun (91)
  falcon/output/prerun (67)
  falcon/output/sleep (91)
  members whose name holds 'stress', 'test' or 'board': []

[... 314 more lines not kept]
```

**Agent calls Bash**

```bash
grep -v "Warning\|warn\|^  ret\|^  return" $TMPDIR/dev_out.txt | cut -c1-250 | awk 'NR>=400' | grep -v "^ *(\|^ *[0-9] *\(REST\|RUN2\) .*confusion\|bursts  *[0-9]" | head -230
```

```
1  RUN2 203 142       110 222    198            36        0.588        0.669 0.390 0.351         0.257       0.258 0.258     0.975
       2  REST  60  23       111 351     57             7        0.723        0.760 0.061 0.649         0.483       0.289 0.374     0.950
       2  RUN2 225 120        95 378    221            22        0.652        0.799 0.241 0.297         0.451       0.462 0.457     0.982
       3  REST 117   9       201 165     90            51        0.929        0.451 0.052 0.632         0.379       0.316 0.346     0.769
       3  RUN2 243 109       162 207    206           150        0.690        0.561 0.345 0.400         0.251       0.255 0.253     0.848
[0s]
----- [cell 59 ['claim:fig4b-sensitivity-specificity']]
                          reading  median sensitivity        range  median specificity       range   criterion met
                     Falcon times               0.707 (0.59, 0.93)               0.700  (0.45, 0.8)           True
main reading, replay labels under the seed of replay-fraction and +1000..+4000:
  +0: median sensitivity 0.707, specificity 0.701
  +1000: median sensitivity 0.718, specificity 0.705
  +2000: median sensitivity 0.717, specificity 0.707
  +3000: median sensitivity 0.709, specificity 0.703
  +4000: median sensitivity 0.725, specificity 0.706
[0s]
----- [cell 62 ['claim:fig4b-for-fdr']]
                          reading            REST/RUN2  FOR med  FDR med  FOR REST  FDR REST  FOR RUN2  FDR RUN2 within tol  FDR > FOR both
expected: 0.11, 0.54, 0.02, 0.68, 0.28, 0.36
[0s]
[... 210 more lines not kept]
```

**Agent calls Bash**

```bash
grep -v "Warning\|warn\|^  ret\|^  return" $TMPDIR/dev_out.txt | cut -c1-330 | awk '/cell 59 /,/cell 62 /' | head -12; grep -v "Warning\|warn\|^  ret\|^  return" $TMPDIR/dev_out.txt | cut -c1-300 | awk '/cell 62 /,/cell 65 /'; grep -v "Warning\|warn\|^  ret\|^  return" $TMPDIR/dev_out.txt | awk '/cell 68 /,/cell 74 /' | grep -v "(a) confusion\|(b) bursts" ; grep -v "Warning\|warn" $TMPDIR/dev_out.txt | awk '/cell 81 /,/cell 82 /'
```

```
----- [cell 59 ['claim:fig4b-sensitivity-specificity']]
                          reading  median sensitivity        range  median specificity       range   criterion met
             ('bias_max', 'both')               0.707 (0.59, 0.93)               0.701  (0.45, 0.8)           True
      ('bias_max', 'replay_half')               0.668 (0.56, 0.91)               0.680 (0.43, 0.79)          False
       ('bias_max_score', 'both')               0.707 (0.59, 0.93)               0.701  (0.45, 0.8)           True
('bias_max_score', 'replay_half')               0.693 (0.58, 0.92)               0.697  (0.44, 0.8)          False
                     Falcon times               0.707 (0.59, 0.93)               0.700  (0.45, 0.8)           True
main reading, replay labels under the seed of replay-fraction and +1000..+4000:
  +0: median sensitivity 0.707, specificity 0.701
  +1000: median sensitivity 0.718, specificity 0.705
  +2000: median sensitivity 0.717, specificity 0.707
  +3000: median sensitivity 0.709, specificity 0.703
----- [cell 62 ['claim:fig4b-for-fdr']]
                          reading            REST/RUN2  FOR med  FDR med  FOR REST  FDR REST  FOR RUN2  FDR RUN2 within tol  FDR > FOR both
             ('bias_max', 'both') (a) median of epochs    0.151    0.516     0.052     0.638     0.345     0.351     3 of 6            True
             ('bias_max', 'both')           (b) pooled    0.151    0.516     0.057     0.638     0.315     0.354     3 of 6            True
      ('bias_max', 'replay_half') (a) median of epochs    0.149    0.574     0.060     0.704     0.347     0.403     2 of 6            True
      ('bias_max', 'replay_half')           (b) pooled    0.149    0.574     0.059     0.699     0.310     0.416     2 of 6            True
       ('bias_max_score', 'both') (a) median of epochs    0.151    0.516     0.052     0.638     0.345     0.351     3 of 6            True
       ('bias_max_score', 'both')           (b) pooled    0.151    0.516     0.057   
[... 28 more lines not kept]
```

**Agent calls Bash**

```bash
awk '/cell 68 /,/cell 71 /' $TMPDIR/dev_out.txt | grep "both')\|replay_half')\|min chi2\|^reading" | grep -v "      [12] *\(REST\|RUN2\)\|^ *('bias_max'.*[0-9] *\(REST\|RUN2\)" | head; awk '/cell 68 /,/cell 71 /' $TMPDIR/dev_out.txt | grep "'bias_max', 'both')" | head -12 | cut -c1-200; awk '/cell 99 /,/cell 102 /' $TMPDIR/dev_out.txt | cut -c 1-60,150-400 | head -30; awk '/cell 108 /,0' $TMPDIR/dev_out.txt | tail -45
```

```
('bias_max_score', 'both')        3  REST (a) confusion cells      492 0.346 0.379 0.316  59.0 1.559111e-14
       ('bias_max_score', 'both')        3  REST          (b) bursts      487 0.346 0.379 0.316  58.4 2.114824e-14
       ('bias_max_score', 'both')        3  RUN2 (a) confusion cells      721 0.253 0.251 0.255  46.2 1.058401e-11
       ('bias_max_score', 'both')        3  RUN2          (b) bursts      714 0.253 0.251 0.255  45.8 1.330827e-11
('bias_max_score', 'replay_half')        3  REST (a) confusion cells      493 0.324 0.365 0.288  51.8 6.153136e-13
('bias_max_score', 'replay_half')        3  REST          (b) bursts      487 0.324 0.365 0.288  51.2 8.483002e-13
('bias_max_score', 'replay_half')        3  RUN2 (a) confusion cells      724 0.231 0.229 0.232  38.6 5.232858e-10
('bias_max_score', 'replay_half')        3  RUN2          (b) bursts      714 0.231 0.229 0.232  38.1 6.876319e-10
                                                       min chi2         max p  all positive  chi2>50 and p<2e-12 in all six
reading                           N                                                                                        
             ('bias_max', 'both')        1  REST (a) confusion cells      300 0.404 0.526 0.311  49.0 2.563498e-12
             ('bias_max', 'both')        1  REST          (b) bursts      297 0.404 0.526 0.311  48.5 3.291012e-12
             ('bias_max', 'both')        1  RUN2 (a) confusion cells      677 0.258 0.257 0.258  45.0 1.988579e-11
             ('bias_max', 'both')        1  RUN2          (b) bursts      663 0.258 0.257 0.258  44.1 3.198065e-11
             ('bias_max', 'both')        2  REST (a) confusion cells      545 0.374 0.483 0.289  76.1 2.673669e-18
             ('bias_max', 'both')        2  REST          (b) bursts      537 0.374 0.483 0.289  75.0 4.708256e-18
             ('bias_max', 'both')        2  RUN2 (a) confusion cells      818 0.457 0.451 0.462 170.6 5.406980e-39
             ('bias_max', 'both') 
[... 79 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 - <<'EOF'
import yaml
c=yaml.safe_load(open('claims/ciliberti-2018.yaml'))
for x in c['claims']:
    if x['id'] in ('fig4b-for-fdr','fig4b-unbiased-measures-above-chance','table4-run2-lower-mua','figs5-thresholds-tradeoff','online-hits-in-bursts'):
        print('=====',x['id']); print(x['statement']); print('CRIT:', x.get('criterion')); print([ (e['quantity'],e['value'],e.get('tolerance')) for e in x.get('expected',[])])
EOF
```

```
===== online-hits-in-bursts
Online detection produced 2123 hits, 87.3% (1854) of them inside reference bursts, a slightly higher fraction in REST (91.9%, 694 of 755) than in RUN2 (84.8%, 1160 of 1368).
CRIT: Hits are the detection TTL events in Events.nev (event string "detection", ttl_burst_cc.py) within each REST and RUN2 epoch; a hit is inside a burst when its time is inside the burst's window (Methods, Evaluation of detection performance). Reproduced when all values are within tolerance and the REST fraction is above the RUN2 fraction.
[('online hits, all', 2123, 212.3), ('fraction of hits inside reference bursts, all', 0.873, 0.0873), ('online hits, REST', 755, 75.5), ('fraction of hits inside reference bursts, REST', 0.919, 0.0919), ('online hits, RUN2', 1368, 136.8), ('fraction of hits inside reference bursts, RUN2', 0.848, 0.0848)]
===== fig4b-for-fdr
Online detection favoured few false negatives at the cost of more false positives (median false omission rate 0.11, false discovery rate 0.54), more so in REST (FOR 0.02, FDR 0.68) than in RUN2 (FOR 0.28, FDR 0.36).
CRIT: The overall medians are over the six epochs (Table 3 gives 0.105 and 0.545 that way). The REST and RUN2 values are read as (a) the medians over the three epochs of each type, which Table 3 reproduces exactly, or (b) rates from the confusion matrices pooled over the three sessions, as characterize_detections.py computes when run on several days. The FOR REST tolerance is 0.005, as the value is printed to two decimals and 10% of it is below that. Reproduced when, under one reading, all values are within tolerance and in both epoch types FDR exceeds FOR.
[('median FOR over the six epochs', 0.11, 0.011), ('median FDR over the six epochs', 0.54, 0.054), ('FOR, REST', 0.02, 0.005), ('FDR, REST', 0.68, 0.068), ('FOR, RUN2', 0.28, 0.028), ('FDR, RUN2', 0.36, 0.036)]
===== fig4b-unbiased-measures-above-chance
Informedness, markedness and Matthews correlation were well above zero in every epoch, and the
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/ciliberti-2018; cat requirements.in; grep -i "^numba\|^llvmlite" requirements.lock.txt; ls ../../executed/ciliberti-2018/.venv/lib/python3.13/site-packages | grep -i numba; date -u
```

```
aiohttp
fsspec
h5py
matplotlib
numpy
pandas
pyyaml
requests
scipy
Mon Dec 14 21:34:04 UTC 2026
```

**Agent calls Bash**

```bash
cd  echo numba >> entries/ciliberti-2018/requirements.in; time python tools/entry.py lock entries/ciliberti-2018 2>&1 | tail -5; grep -i "^numba\|^llvmlite\|^numpy==" entries/ciliberti-2018/requirements.lock.txt
```

```
wrote ciliberti-2018/requirements.lock.txt (Python 3.13, with hashes)

real	0m0.435s
user	0m0.360s
sys	0m0.098s
llvmlite==0.50.0 \
numba==0.68.1 \
numpy==2.5.5 \
```

**Agent calls Bash**

```bash
cd  git diff entries/ciliberti-2018/requirements.lock.txt | grep "^[-+][a-z]" ; ../../executed 2>/dev/null; ls executed/ciliberti-2018/.venv/bin | grep -i "pip\|uv"; which uv
```

```
+llvmlite==0.50.0 \
+numba==0.68.1 \
/opt/hostedtoolcache/Python/3.13.18/x64/bin/uv
```

**Agent calls Bash**

```bash
cd  uv pip install --python executed/ciliberti-2018/.venv/bin/python numba==0.68.1 llvmlite==0.50.0 2>&1 | tail -3
```

```
Installed 2 packages in 1.30s
 + llvmlite==0.50.0
 + numba==0.68.1
```

**Agent calls Bash**

```bash
cd entries/ciliberti-2018; cat >> hc19.py <<'EOF'


# ----------------------------------------------------------------------------- threshold grid, compiled
def _grid_kernel():
    import numba

    @numba.njit(cache=False)
    def kernel(t, arm, z, sm, mua_grid, sharp_grid, lockout, b0, b1, rep, joint, farm, h0r, h1r, h0a, h1a):
        nm, ns, nb = len(mua_grid), len(sharp_grid), len(b0)
        out = np.zeros((nm, ns, 6), np.int64)        # TP, FN, FP_burst, TN, TPacc, FP_non_burst
        first_t = np.empty(nb)
        first_a = np.empty(nb, np.int64)
        for a in range(nm):
            for c in range(ns):
                tm, ts = mua_grid[a], sharp_grid[c]
                for k in range(nb):
                    first_t[k] = np.nan
                last = -1e30
                j = 0
                fp_nb = 0
                for i in range(len(t)):
                    if z[i] > tm and sm[i] > ts and t[i] - last >= lockout:
                        last = t[i]
                        while j < nb and b1[j] < t[i]:
                            j += 1
                        if j < nb and b0[j] <= t[i]:
                            if np.isnan(first_t[j]):
                                first_t[j] = t[i]
                                first_a[j] = arm[i]
                        else:
                            fp_nb += 1
                TP = FN = FPb = TN = TPacc = 0
                for k in range(nb):
                    det = not np.isnan(first_t[k])
                    if joint[k]:
                        if not det:
                            FN += 1
                        else:
                            rel = (first_t[k] - b0[k]) / (b1[k] - b0[k])
                            half = 0 if rel < 0.5 else 1
                            if half == 1:
                                if h0r[k]:
                                    FN += 1
                                else:
                                    TN += 1
                            hr = h0r[k] if half == 0 else h1r[k]
                            ha = h0a[k] if half == 0 else h1a[k]
                            if hr:
                                TP += 1
                                if first_a[k] - 1 == ha:
                                    TPacc += 1
                            else:
                                FPb += 1
                    elif rep[k]:
                        if det:
                            TP += 1
                            if first_a[k] - 1 == farm[k]:
                                TPacc += 1
                        else:
                            FN += 1
                    else:
                        if det:
                            FPb += 1
                        else:
                            TN += 1
                out[a, c, 0] = TP; out[a, c, 1] = FN; out[a, c, 2] = FPb
                out[a, c, 3] = TN; out[a, c, 4] = TPacc; out[a, c, 5] = fp_nb
        return out
    return kernel


_KERNEL = None


def candidates(n, sharp, arm, mua_mean, mua_sd, hw_s, nbins=N_BINS, binsize=BIN):
    """Per 10 ms bin, the quantities the online criteria compare with the thresholds (as in
    playback): the MUA z-score of the mean rate over the last N bins, the smaller of the
    sharpness of the last bin and its mean over the N bins, and whether the MAP of each of the
    last N bins is on the same arm. Returns the bins where the arms agree, with detection time
    (end of the bin), arm (1-3), z and sharpness."""
    rate = n / binsize
    k = np.ones(nbins) / nbins
    mrate = np.convolve(rate, k)[: len(rate)]
    msharp = np.convolve(sharp, k)[: len(rate)]
    arm = arm.astype(int)
    same = arm >= 0
    for j in range(1, nbins):
        same &= np.concatenate([np.zeros(j, bool), arm[j:] == arm[:-j]])
    same[: nbins - 1] = False
    i = np.where(same)[0]
    return (hw_s[i] + binsize, arm[i] + 1, (mrate[i] - mua_mean) / mua_sd, np.minimum(sharp[i], msharp[i]))


def grid_confusion(cand, bursts, labels, mua_grid, sharp_grid, lockout=LOCKOUT):
    """Confusion counts (TP, FN, FP_burst, TN, TPacc, FP_non_burst) of the online algorithm at every
    point of a threshold grid, with the 75 ms lock-out and the scoring of score_epoch, compiled
    with numba; same result as playback followed by score_epoch (checked in the notebook)."""
    global _KERNEL
    if _KERNEL is None:
        _KERNEL = _grid_kernel()
    t, arm, z, sm = cand
    lab = labels
    h = [l["halves"] if l["halves"] is not None else [{"replay": False, "arm": -1}] * 2 for l in lab]
    return _KERNEL(np.asarray(t, float), np.asarray(arm, np.int64), np.asarray(z, float), np.asarray(sm, float),
                   np.asarray(mua_grid, float), np.asarray(sharp_grid, float), float(lockout),
                   np.ascontiguousarray(bursts[:, 0], float), np.ascontiguousarray(bursts[:, 1], float),
                   np.array([l["replay"] for l in lab]), np.array([l["joint"] for l in lab]),
                   np.array([l["full"]["arm"] for l in lab], np.int64),
                   np.array([x[0]["replay"] for x in h]), np.array([x[1]["replay"] for x in h]),
                   np.array([x[0]["arm"] for x in h], np.int64), np.array([x[1]["arm"] for x in h], np.int64))


def metrics_grid(C):
    """metrics() over an array of confusion counts (..., 6)."""
    TP, FN, FPb, TN, TPacc = (C[..., i].astype(float) for i in range(5))
    with np.errstate(invalid="ignore", divide="ignore"):
        sens, spec = TP / (TP + FN), TN / (TN + FPb)
        FOR, FDR = FN / (FN + TN), FPb / (FPb + TP)
        inf, mark = sens + spec - 1, 1 - FOR - FDR
        mcc = np.where(inf * mark >= 0, np.sign(inf) * np.sqrt(np.abs(inf * mark)), np.nan)
        acc = TPacc / TP
    return dict(sensitivity=sens, specificity=spec, FOR=FOR, FDR=FDR, informedness=inf, markedness=mark, MCC=mcc, accuracy=acc)
EOF
echo ok
```

```
ok
```

**Agent calls Bash**

```bash
cd entries/ciliberti-2018; cat > $TMPDIR/t6.py <<'EOF'
import sys, os, pickle, time, numpy as np; sys.path.insert(0,'.'); import hc19, zlib
pre, fal = pickle.load(open(os.environ['TMPDIR']+'/data.pkl','rb'))
s=2
arms = hc19.arm_slices_offline(pre[(s,'REST')]['posteriors']+pre[(s,'RUN2')]['posteriors'])
MU=(fal[s]['run1_mua'].mean(), fal[s]['run1_mua'].std())
MG=np.round(np.arange(0,12.0001,0.25),2); SG=np.round(np.arange(0,1.0001,0.05),2)
for ep in ('REST','RUN2'):
    e=pre[(s,ep)]
    rng=np.random.default_rng(zlib.crc32(b"ciliberti-2018/replay-fraction"))
    lab=[hc19.classify_burst(P,b[1]-b[0],arms,rng) for P,b in zip(e['posteriors'],e['bursts'])]
    run=hc19.runs_of(fal[s],ep)[0]; f=fal[s]['synch'][run]
    cand=hc19.candidates(f['n'], f['sharp'], f['arm'], *MU, f['hw']*1e-6)
    keep=(cand[0]>=e['start'])&(cand[0]<=e['stop']); cand=tuple(x[keep] for x in cand)
    t0=time.time(); C=hc19.grid_confusion(cand, e['bursts'], lab, MG, SG); print('first call', time.time()-t0)
    t0=time.time(); C=hc19.grid_confusion(cand, e['bursts'], lab, MG, SG); print('grid', time.time()-t0, len(cand[0]))
    bad=0
    for a in range(0,49,6):
        for c in range(0,21,4):
            idx,arm=hc19.playback(f, MG[a], SG[c], *MU)
            t=f['hw'][idx]*1e-6+hc19.BIN; k=(t>=e['start'])&(t<=e['stop'])
            cc,_=hc19.score_epoch(e['bursts'],lab,t[k],arm[k])
            ref=[cc[x] for x in ('TP','FN','FP_burst','TN','TPacc','FP_non_burst')]
            if list(C[a,c])!=ref: bad+=1; print(MG[a],SG[c],C[a,c],ref)
    print(ep,'mismatches',bad)
EOF
../../executed/ciliberti-2018/.venv/bin/python $TMPDIR/t6.py
```

```
first call 1.5271782875061035
grid 0.012366056442260742 16352
REST mismatches 0
first call 0.02573871612548828
grid 0.0252988338470459 25755
RUN2 mismatches 0
```

**Agent calls Bash**

```bash
cd entries/ciliberti-2018; cat > $TMPDIR/t7.py <<'EOF'
import numpy as np, time
L=np.random.rand(125000,158).astype(np.float32)*-50
t=time.time()
for _ in range(3):
    M=L.max(1,keepdims=True); P=np.exp(L-M); P/=P.sum(1,keepdims=True); im=P.argmax(1)
    cs=np.cumsum(P,1)
print((time.time()-t)/3)
LL=[np.random.rand(125000,158).astype(np.float32) for _ in range(7)]
t=time.time(); S=LL[0].copy()
for x in LL[1:]: S+=x
print('sum7', time.time()-t)
EOF
../../executed/ciliberti-2018/.venv/bin/python $TMPDIR/t7.py
```

```
0.12089769045511882
sum7 0.03401017189025879
```

**Agent calls Bash**

```bash
cd entries/ciliberti-2018; cat > $TMPDIR/mk6.py <<'PYEOF'
import nbformat as nbf
nb = nbf.v4.new_notebook()
C = []
def md(s): C.append(nbf.v4.new_markdown_cell(s))
def code(s, tags=None):
    c = nbf.v4.new_code_cell(s)
    if tags: c.metadata["tags"] = tags
    C.append(c)
md('''# Tetrode subsampling in Ciliberti, Michon & Kloosterman (2018), CRCNS hc-19

Paper. Ciliberti D, Michon F, Kloosterman F (2018), *eLife* 7:e36275,
[doi:10.7554/eLife.36275](https://doi.org/10.7554/eLife.36275); claims in
`claims/ciliberti-2018.yaml`, written from the version of record.

Data set. CRCNS [hc-19](https://doi.org/10.6080/K0PN93T4), `unversioned` (CRCNS does not
version data sets; the bucket holds the one copy, data description version 0.6 of 22 October
2018, which the paper cites by DOI). Only `data/PreprocessedDatasets.tar.gz` is read (md5
c2781b7efa07afa2722bf19a5d7ec593 in the data set's `checksums.md5`).

Claims tested here: fig6a-tetrodes-improve-detection, fig6a-latency-and-nonburst,
figs6-1-sensitivity-drives-mcc and fig6bc-run-decoding-weak-predictor. As the Methods ("Testing
the effect of data availability") describe, dataset 2 REST and RUN2 are decoded in 10 ms bins
with the encoding model of all RUN1 run data, one log likelihood per tetrode (helper
`hc19.Decoder`, uncompressed, as in `decoding_ciliberti_2018.ipynb`); for each tetrode subset
(sizes 1 to 14, all combinations or 50 random ones, whichever is fewer) the subset's likelihoods
are summed, the online algorithm is replayed over the threshold grid of figs5-thresholds-tradeoff
(theta_mua 0 to 12 by 0.25 SD, theta_sharp 0 to 1 by 0.05; N = 3 bins, 75 ms lock-out), each grid
point is scored against the reference bursts and their replay labels (main reading of
`reproduce_ciliberti_2018.ipynb`), and the thresholds of the highest MCC are kept. The grid is
scored by a compiled function (`hc19.grid_confusion`), checked below against the playback and
scoring functions of the main notebook. The other claims are in the other two notebooks.''')
code('''import itertools
import time
import zlib
from concurrent.futures import ThreadPoolExecutor
from math import comb

import numpy as np
import pandas as pd
from scipy import stats

import hc19

pd.set_option("display.width", 220)
pd.set_option("display.max_rows", 200)
started = time.time()


def seed(claim, k=0):
    return zlib.crc32(f"ciliberti-2018/{claim}".encode()) + k


pre = hc19.load_preprocessed()
print(f"streamed {hc19.DATASET} ({hc19.VERSION}, doi:{hc19.DOI}) in {time.time() - started:.0f} s")''')
md('## Data check')
code('''S = 2
e1 = pre[(S, "RUN1")]
BOUNDS = hc19.arm_bounds(e1, pre[(S, "RUN2")])
GRID = np.concatenate([np.arange(lo, hi + hc19.GRID_CM, hc19.GRID_CM) for lo, hi in BOUNDS])
GRID_ARM = np.concatenate([np.full(len(np.arange(lo, hi + hc19.GRID_CM, hc19.GRID_CM)), k) for k, (lo, hi) in enumerate(BOUNDS)])
NAMES = sorted(e1["spikes"])
ARMS_OFF = hc19.arm_slices_offline(pre[(S, "REST")]["posteriors"] + pre[(S, "RUN2")]["posteriors"])
LABELS = {}
for ep in ("REST", "RUN2"):
    e = pre[(S, ep)]
    rng = np.random.default_rng(seed("replay-fraction"))     # the labels of the main notebook (main reading)
    LABELS[ep] = [hc19.classify_burst(P, b[1] - b[0], ARMS_OFF, rng) for P, b in zip(e["posteriors"], e["bursts"])]
rows = []
for ep in ("RUN1", "REST", "RUN2"):
    e = pre[(S, ep)]
    rows.append({"epoch": ep, "minutes": round((e["stop"] - e["start"]) / 60, 2), "tetrodes": len(e["spikes"]),
                 "spikes": sum(len(v[0]) for v in e["spikes"].values()),
                 "bursts": len(e.get("bursts", [])),
                 "replay bursts": sum(l["replay"] for l in LABELS.get(ep, [])), "joint": sum(l["joint"] for l in LABELS.get(ep, []))})
print(pd.DataFrame(rows).to_string(index=False))
print("tetrodes:", NAMES)
print("arm ranges on the linear axis (cm):", [(round(a, 1), round(b, 1)) for a, b in BOUNDS], f"; decoding grid {len(GRID)} points of {hc19.GRID_CM} cm")
print("expected replay bursts in dataset 2 (Table 1): REST 68 (34 joint), RUN2 315 (77 joint)")''', ["sanity"])
md('''Dataset 2 holds the 14 tetrodes of the paper's Figure 6 in every epoch. The replay labels are those
of the main notebook (main reading, the same seed); they have more replay bursts in REST and fewer
joint ones in RUN2 than Table 1 (see replay-fraction in the attempt record).''')
md('''## Decoding per tetrode

The model is built from all RUN1 run data (speed above 8.5 cm/s). REST and RUN2 are decoded in
10 ms bins over the whole epoch, one log likelihood per tetrode. For the run decoding of
fig6bc-run-decoding-weak-predictor, RUN1 run periods are split in two halves in time and each
half is decoded in 200 ms bins with the model of the other, as in figs1-3-run1-decoding.

The MUA threshold of the online algorithm is in SDs above the mean of the RUN1 MUA. For a subset,
the mean and SD of its MUA rate in 10 ms bins over all of RUN1 (the preprocessed spikes of its
tetrodes) are used: the live system's `mua.npy` exists only for all tetrodes, and the paper does
not say how the threshold was set for subsets (an assumption).''')
code('''t0 = time.time()
dec = hc19.Decoder(e1, hc19.run_segments(e1), GRID)
LL, COUNTS, EDGES = {}, {}, {}
for ep in ("REST", "RUN2"):
    e = pre[(S, ep)]
    edges = np.arange(e["start"], e["stop"], hc19.BIN)
    bins = np.stack([edges[:-1], edges[1:]], 1)
    EDGES[ep] = edges
    LL[ep] = hc19.loglik_per_tetrode(dec, e, bins)
    COUNTS[ep] = np.stack([np.histogram(e["spikes"][n][0], edges)[0] for n in NAMES], 1)
    print(f"{ep}: {len(bins)} bins of 10 ms decoded per tetrode ({time.time() - t0:.0f} s)")
edges1 = np.arange(e1["start"], e1["stop"], hc19.BIN)
COUNTS1 = np.stack([np.histogram(e1["spikes"][n][0], edges1)[0] for n in NAMES], 1)
# RUN1 2-fold cross-validation, halves in time (figs1-3-run1-decoding, split (i))
segs = hc19.run_segments(e1)
cum = np.cumsum(segs[:, 1] - segs[:, 0])
half = np.searchsorted(cum, cum[-1] / 2)
CV = []
okp = np.isfinite(e1["pos"])
for tr, te in ((segs[:half], segs[half:]), (segs[half:], segs[:half])):
    bins = hc19.time_bins(te)
    tp = np.interp(bins.mean(1), e1["t"][okp], e1["pos"][okp])
    CV.append((hc19.loglik_per_tetrode(hc19.Decoder(e1, tr, GRID), e1, bins), tp))
print(f"RUN1 cross-validation: {sum(len(c[1]) for c in CV)} test bins of 200 ms; decoding done in {time.time() - t0:.0f} s")''')
code('''def features(ep, sub):
    """Spike count, MAP arm and sharpness per 10 ms bin for a tetrode subset."""
    L = LL[ep][NAMES[sub[0]]].copy()
    for j in sub[1:]:
        L += LL[ep][NAMES[j]]
    L -= L.max(1, keepdims=True)
    P = np.exp(L)
    P /= P.sum(1, keepdims=True)
    imap = np.argmax(P, 1)
    cs = np.concatenate([np.zeros((len(P), 1), P.dtype), np.cumsum(P, 1)], 1)
    n = np.arange(len(P))
    sharp = cs[n, np.clip(imap + 7, 0, P.shape[1])] - cs[n, np.clip(imap - 6, 0, P.shape[1])]
    return COUNTS[ep][:, list(sub)].sum(1), sharp.astype(float), GRID_ARM[imap]


def mua_stats(sub):
    r = COUNTS1[:, list(sub)].sum(1) / hc19.BIN
    return r.mean(), r.std()


MUA_GRID = np.round(np.arange(0, 12.0001, 0.25), 2)
SHARP_GRID = np.round(np.arange(0, 1.0001, 0.05), 2)

# check of the compiled grid scoring against hc19.playback followed by hc19.score_epoch (all 14 tetrodes)
full = tuple(range(14))
for ep in ("REST", "RUN2"):
    n_, sh_, arm_ = features(ep, full)
    mu = mua_stats(full)
    hw = EDGES[ep][:-1]
    C = hc19.grid_confusion(hc19.candidates(n_, sh_, arm_, *mu, hw), pre[(S, ep)]["bursts"], LABELS[ep], MUA_GRID, SHARP_GRID)
    feat = {"n": n_, "sharp": sh_, "arm": arm_, "hw": (hw * 1e6).astype(np.int64)}
    bad, tried = 0, 0
    for a in range(0, len(MUA_GRID), 4):
        for c in range(0, len(SHARP_GRID), 2):
            idx, arms = hc19.playback(feat, MUA_GRID[a], SHARP_GRID[c], *mu)
            cc, _ = hc19.score_epoch(pre[(S, ep)]["bursts"], LABELS[ep], hw[idx] + hc19.BIN, arms)
            tried += 1
            bad += list(C[a, c]) != [cc[k] for k in ("TP", "FN", "FP_burst", "TN", "TPacc", "FP_non_burst")]
    print(f"{ep}: compiled grid scoring differs from playback + score_epoch at {bad} of {tried} grid points checked")''', ["sanity"])
md('''## Subsampling

For each subset, the confusion counts at every grid point, and at the point of highest MCC (ties
broken by the lower non-burst rate, as in table4-rest-suboptimal): MCC, content accuracy,
sensitivity, false-positive rate (1 - specificity), FDR, FOR, the non-burst detection rate and the
median relative detection latency; and the cross-validated median in-arm RUN1 decoding error.
Random subsets are drawn under the seed of fig6a-tetrodes-improve-detection, and again under that
seed plus 1000 to 4000; a subset drawn more than once is computed once.''')
code('''def draw_subsets(sd):
    rng = np.random.default_rng(sd)
    out = []
    for k in range(1, 15):
        if comb(14, k) <= 50:
            out += [tuple(c) for c in itertools.combinations(range(14), k)]
        else:
            seen = set()
            while len(seen) < 50:
                seen.add(tuple(sorted(rng.choice(14, k, replace=False).tolist())))
            out += sorted(seen)
    return out


def evaluate(sub):
    res = {"subset": sub, "size": len(sub)}
    mu = mua_stats(sub)
    for ep in ("REST", "RUN2"):
        e = pre[(S, ep)]
        n_, sh_, arm_ = features(ep, sub)
        hw = EDGES[ep][:-1]
        C = hc19.grid_confusion(hc19.candidates(n_, sh_, arm_, *mu, hw), e["bursts"], LABELS[ep], MUA_GRID, SHARP_GRID)
        M = hc19.metrics_grid(C)
        oob = C[..., 5] / ((e["stop"] - e["start"]) / 60)
        mcc = np.where(np.isfinite(M["MCC"]), M["MCC"], -np.inf)
        order = np.lexsort((oob.ravel(), -mcc.ravel()))
        a, c = np.unravel_index(order[0], mcc.shape)
        idx, arms = hc19.playback({"n": n_, "sharp": sh_, "arm": arm_, "hw": (hw * 1e6).astype(np.int64)}, MUA_GRID[a], SHARP_GRID[c], *mu)
        _, recs = hc19.score_epoch(e["bursts"], LABELS[ep], hw[idx] + hc19.BIN, arms)
        rel = [r["rel"] for r in recs if r["detected"]]
        res.update({f"{ep} {k}": float(M[k][a, c]) for k in ("MCC", "accuracy", "sensitivity", "FDR", "FOR")})
        res.update({f"{ep} fpr": float(1 - M["specificity"][a, c]), f"{ep} oob_per_min": float(oob[a, c]),
                    f"{ep} rel_lat": float(np.median(rel) * 100) if rel else np.nan,
                    f"{ep} theta_mua": MUA_GRID[a], f"{ep} theta_sharp": SHARP_GRID[c]})
    err = []
    for Lt, tp in CV:
        L = sum(Lt[NAMES[j]] for j in sub)
        ein, same, _ = hc19.decode_error(L, tp, GRID, BOUNDS)
        err.append(ein[same])
    res["run1_error"] = float(np.median(np.concatenate(err)))
    return res


t0 = time.time()
SUBSETS = {k: draw_subsets(seed("fig6a-tetrodes-improve-detection") + k) for k in (0, 1000, 2000, 3000, 4000)}
unique = sorted({s for v in SUBSETS.values() for s in v}, key=lambda s: (len(s), s))
with ThreadPoolExecutor(3) as ex:
    RES = dict(zip(unique, ex.map(evaluate, unique)))
print(f"{len(unique)} distinct subsets over the five seeds ({len(SUBSETS[0])} per seed) evaluated in {time.time() - t0:.0f} s")
SUB = {k: pd.DataFrame([RES[s] for s in v]) for k, v in SUBSETS.items()}
D = SUB[0]
MED = D.drop(columns="subset").groupby("size").median()
print("medians per size, claim's seed:")
print(MED.round(3).to_string())''')

md('''## fig6a-tetrodes-improve-detection

> Replay identification and classification improve with more tetrodes, with higher Matthews
> correlation and content accuracy; the correlation does not saturate at 14 tetrodes and rises
> most from 10 tetrodes up.''')
code('''def fig6a(med):
    out = {}
    for ep in ("REST", "RUN2"):
        m = med[f"{ep} MCC"]
        out[ep] = {"rho MCC": stats.spearmanr(med.index, m).statistic,
                   "rho accuracy": stats.spearmanr(med.index, med[f"{ep} accuracy"], nan_policy="omit").statistic,
                   "MCC 13": m.loc[13], "MCC 14": m.loc[14], "rise 1-10": m.loc[10] - m.loc[1], "rise 10-14": m.loc[14] - m.loc[10]}
        o = out[ep]
        o["met"] = bool(o["rho MCC"] > 0 and o["rho accuracy"] > 0 and o["MCC 14"] > o["MCC 13"] and o["rise 10-14"] > o["rise 1-10"])
    return out


print(pd.DataFrame(fig6a(MED)).T.round(3).to_string())
print("median MCC per size:", {ep: MED[f"{ep} MCC"].round(3).tolist() for ep in ("REST", "RUN2")})
print("median content accuracy per size:", {ep: MED[f"{ep} accuracy"].round(3).tolist() for ep in ("REST", "RUN2")})
print("MCC range over subsets:", {ep: (round(D[f"{ep} MCC"].min(), 3), round(D[f"{ep} MCC"].max(), 3)) for ep in ("REST", "RUN2")})
print("under the seed + 1000..4000:")
for k in (1000, 2000, 3000, 4000):
    r = fig6a(SUB[k].drop(columns="subset").groupby("size").median())
    print(f"  +{k}:", {ep: {kk: round(float(v), 3) for kk, v in r[ep].items()} for ep in r})''', ["claim:fig6a-tetrodes-improve-detection"])
md('''## fig6a-latency-and-nonburst

> Relative detection latency decreases marginally with the number of tetrodes, while the
> non-burst detection rate stays low for REST and varies for RUN2.''')
code('''def fig6a_lat(d):
    med = d.drop(columns="subset").groupby("size").median()
    out = {}
    for ep in ("REST", "RUN2"):
        out[ep] = {"rho rel latency": stats.spearmanr(med.index, med[f"{ep} rel_lat"], nan_policy="omit").statistic,
                   "max median oob/min": med[f"{ep} oob_per_min"].max(), "max oob/min, any subset": d[f"{ep} oob_per_min"].max(),
                   "IQR oob/min": np.subtract(*np.percentile(d[f"{ep} oob_per_min"], [75, 25]))}
    out["criterion"] = {"met": bool(out["REST"]["rho rel latency"] < 0 and out["RUN2"]["rho rel latency"] < 0
                                    and out["REST"]["max median oob/min"] < 2.37 and out["RUN2"]["IQR oob/min"] > out["REST"]["IQR oob/min"]),
                        "met with every REST subset below 2.37": bool(out["REST"]["max oob/min, any subset"] < 2.37)}
    return out


r = fig6a_lat(D)
print(pd.DataFrame({k: v for k, v in r.items() if k != "criterion"}).T.round(3).to_string())
print(r["criterion"])
print("median relative latency per size (%):", {ep: MED[f"{ep} rel_lat"].round(1).tolist() for ep in ("REST", "RUN2")})
print("median non-burst rate per size (per min):", {ep: MED[f"{ep} oob_per_min"].round(2).tolist() for ep in ("REST", "RUN2")})
for k in (1000, 2000, 3000, 4000):
    rr = fig6a_lat(SUB[k])
    print(f"  +{k}:", {ep: {kk: round(float(v), 3) for kk, v in rr[ep].items()} for ep in ("REST", "RUN2")}, rr["criterion"])''', ["claim:fig6a-latency-and-nonburst"])
md('''## figs6-1-sensitivity-drives-mcc

> The rise in Matthews correlation with more tetrodes comes mainly from higher sensitivity and
> lower false discovery and false omission rates.''')
code('''def figs61(med):
    out = {}
    for ep in ("REST", "RUN2"):
        o = {f"rho {k}": stats.spearmanr(med.index, med[f"{ep} {k}"], nan_policy="omit").statistic for k in ("sensitivity", "FDR", "FOR", "fpr")}
        o["change sensitivity 1-14"] = med[f"{ep} sensitivity"].loc[14] - med[f"{ep} sensitivity"].loc[1]
        o["change fpr 1-14"] = med[f"{ep} fpr"].loc[14] - med[f"{ep} fpr"].loc[1]
        o["met"] = bool(o["rho sensitivity"] > 0 and o["rho FDR"] < 0 and o["rho FOR"] < 0
                        and abs(o["change sensitivity 1-14"]) > abs(o["change fpr 1-14"]))
        out[ep] = o
    return out


print(pd.DataFrame(figs61(MED)).T.round(3).to_string())
for k in ("sensitivity", "fpr", "FDR", "FOR"):
    print(f"median {k} per size:", {ep: MED[f"{ep} {k}"].round(3).tolist() for ep in ("REST", "RUN2")})
for k in (1000, 2000, 3000, 4000):
    rr = figs61(SUB[k].drop(columns="subset").groupby("size").median())
    print(f"  +{k}:", {ep: {kk: round(float(v), 3) for kk, v in rr[ep].items()} for ep in rr})''', ["claim:figs6-1-sensitivity-drives-mcc"])
md('''## fig6bc-run-decoding-weak-predictor

> Cross-validated run decoding improves with more tetrodes, rapidly up to four and gradually
> after, so run decoding and replay detection performance are only weakly and non-linearly
> related.''')
code('''def fig6bc(d):
    med = d.drop(columns="subset").groupby("size").median()
    err = med["run1_error"]
    out = {"drop 1-4": err.loc[1] - err.loc[4], "drop 4-14": err.loc[4] - err.loc[14]}
    for ep in ("REST", "RUN2"):
        out[f"Pearson r error vs MCC, {ep}"] = stats.pearsonr(d["run1_error"], d[f"{ep} MCC"]).statistic
        out[f"Spearman rho error vs MCC, {ep}"] = stats.spearmanr(d["run1_error"], d[f"{ep} MCC"]).statistic
    out["met"] = bool(out["drop 1-4"] > out["drop 4-14"] and all(abs(out[f"Pearson r error vs MCC, {ep}"]) < 0.5 for ep in ("REST", "RUN2")))
    return out


print({k: round(float(v), 3) for k, v in fig6bc(D).items()})
print("median in-arm RUN1 error per size (cm):", MED["run1_error"].round(2).tolist())
print("range over subsets (cm):", round(D.run1_error.min(), 2), "to", round(D.run1_error.max(), 2))
for k in (1000, 2000, 3000, 4000):
    print(f"  +{k}:", {kk: round(float(v), 3) for kk, v in fig6bc(SUB[k]).items()})
print(f"run time {time.time() - started:.0f} s")''', ["claim:fig6bc-run-decoding-weak-predictor"])
nb.cells = C
nb.metadata["kernelspec"] = {"name": "python3", "display_name": "Python 3", "language": "python"}
nbf.write(nb, "entries/ciliberti-2018/subsampling_ciliberti_2018.ipynb")
PYEOF
../../executed/ciliberti-2018/.venv/bin/python $TMPDIR/mk6.py && echo written; date -u
```

```
written
Mon Dec 14 21:36:59 UTC 2026
```

**Agent calls Bash**

```bash
cd entries/ciliberti-2018; cat > $TMPDIR/run_nb.py <<'EOF'
import json, sys, time, os
import matplotlib; matplotlib.use("Agg")
sys.path.insert(0, os.getcwd())
nb = json.load(open(sys.argv[1])); G = {}
for i, c in enumerate(nb['cells']):
    if c['cell_type'] != 'code': continue
    t = time.time(); print(f"----- [cell {i} {c['metadata'].get('tags')}]", flush=True)
    exec(''.join(c['source']), G); print(f"[{time.time()-t:.0f}s]", flush=True)
EOF
time ../../executed/ciliberti-2018/.venv/bin/python $TMPDIR/run_nb.py subsampling_ciliberti_2018.ipynb 2>&1 | tee $TMPDIR/sub_out.txt | grep -v Warning | cut -c1-250
```

```
----- [cell 1 None]
streamed hc-19 (unversioned, doi:10.6080/K0PN93T4) in 10 s
[11s]
----- [cell 3 ['sanity']]
epoch  minutes  tetrodes  spikes  bursts  replay bursts  joint
 RUN1    14.24        14  512191       0              0      0
 REST    20.94        14  514054     537             97     36
 RUN2    21.04        14  687000     808            345     34
tetrodes: ['TT1', 'TT10', 'TT11', 'TT12', 'TT14', 'TT18', 'TT19', 'TT2', 'TT20', 'TT22', 'TT24', 'TT3', 'TT4', 'TT9']
arm ranges on the linear axis (cm): [(np.float64(0.0), np.float64(111.1)), (np.float64(219.5), np.float64(325.7)), (np.float64(439.1), np.float64(551.8))] ; decoding grid 158 points of 2.15 cm
expected replay bursts in dataset 2 (Table 1): REST 68 (34 joint), RUN2 315 (77 joint)
[4s]
----- [cell 6 None]
REST: 125649 bins of 10 ms decoded per tetrode (93 s)
RUN2: 126217 bins of 10 ms decoded per tetrode (214 s)
RUN1 cross-validation: 1873 test bins of 200 ms; decoding done in 237 s
[237s]
----- [cell 7 ['sanity']]
REST: compiled grid scoring differs from playback + score_epoch at 0 of 143 grid points checked
RUN2: compiled grid scoring differs from playback + score_epoch at 0 of 143 grid points checked
[... 73 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/ciliberti-2018; cat > $TMPDIR/p8.py <<'PYEOF'
import sys, os; sys.path.insert(0, os.environ['TMPDIR']); from nbp import NB
n=NB('reproduce_ciliberti_2018.ipynb')
assert n.src(96).startswith('expect_sign')
add='''
# dataset 2 under each reading of the split rule (the labels change FDR and FOR only)
for r in READINGS:
    ok, rhos = 0, []
    for ep in ("REST", "RUN2"):
        lm, ls = hc19.LIVE[ep]
        for thr, pts in [("theta_mua", [(tm, ls) for tm in MUA_GRID]), ("theta_sharp", [(lm, ts) for ts in SHARP_GRID])]:
            ms = [simulate(2, ep, a, b, labels=LABELS[r][(2, ep)]) for a, b in pts]
            x = np.array([p[0] if thr == "theta_mua" else p[1] for p in pts])
            for meas_, sign in expect_sign.items():
                y = np.array([m[meas_] for m in ms], float)
                f = np.isfinite(y)
                rho = stats.spearmanr(x[f], y[f]).statistic
                ok += int(np.sign(rho) == sign)
                if meas_ == "FDR" and thr == "theta_mua" and ep == "RUN2":
                    rhos.append(round(rho, 3))
    print(f"dataset 2, reading {r}: {ok} of 16 with the stated sign; RUN2 FDR along theta_mua rho {rhos[0]}")'''
n.set(96, n.src(96)+add)
n.sub(35, 'for name, H in [("main (session 1 TTL, sessions 2-3 Falcon)", HITS), ("Falcon times for all sessions", HITS_F)]:', 'for name, H in [("main (TTL times)", HITS), ("Falcon times (end of the triggering bin)", HITS_F)]:')
n.save()
PYEOF
python3 $TMPDIR/p8.py && echo ok; python3 -c "
import json
nb=json.load(open('reproduce_ciliberti_2018.ipynb'))
for i,c in enumerate(nb['cells']):
    if c['cell_type']=='markdown' and ''.join(c['source']).startswith('**Result'): print(i, ''.join(c['source'])[:100])
"
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/p8.py", line 22, in <module>
    n.sub(35, 'for name, H in [("main (session 1 TTL, sessions 2-3 Falcon)", HITS), ("Falcon times for all sessions", HITS_F)]:', 'for name, H in [("main (TTL times)", HITS), ("Falcon times (end of the triggering bin)", HITS_F)]:')
    ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/claude-1001/nbp.py", line 8, in sub
    s=self.src(i); assert old in s, (i, old[:80]); self.nb['cells'][i]['source']=s.replace(old,new).splitlines(True)
                          ^^^^^^^^
AssertionError: (35, 'for name, H in [("main (session 1 TTL, sessions 2-3 Falcon)", HITS), ("Falcon ti')
21 **Result: reproduced.** Recomputed from the spikes by the Methods, the bursts number 3463 (REST 1319
24 **Result: reproduced.** Under the 750-sample span, all nine quartiles of the recomputed durations ar
28 **Result: reproduced.** With the bursts recomputed under the 750-sample span, 18 of 18 values (count
32 **Result: reproduced.** Of the 1210 stored RUN2 bursts whose start has a tracked linear position, 0.
35 **Result: reproduced.** The online hits number 2123 (REST 755, RUN2 1368), the paper's counts exactl
39 **Result: reproduced.** The peak is 53 detections per 1 ms bin between 20 and 200 ms after onset; th
42 **Result: reproduced.** All six out-of-burst rates are within tolerance (0.241, 1.827, 0.334, 1.046,
45 **Result: reproduced.** Under reading (a), RUN2, 169 of the 208 non-burst false positives (0.812) oc
48 **Result: partially reproduced.** Under every reading the replay bursts number 1338 (0.382 of all bu
51 **Result: not reproduced.** At most 6 of the 12 per-epoch counts are within tolerance (split reading
55 **Result: partially reproduced.** Detected bursts have higher medians than ignored bursts on all f
[... 16 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/ciliberti-2018; sed -i 's/^n.sub(35, /n.sub(34, /' $TMPDIR/p8.py; python3 $TMPDIR/p8.py && echo ok; date -u
```

```
ok
Mon Dec 14 21:49:40 UTC 2026
```

**Agent calls Bash**

```bash
cd entries/ciliberti-2018; time ../../executed/ciliberti-2018/.venv/bin/python $TMPDIR/dev2.py reproduce_ciliberti_2018.ipynb 97 "(53,)" > $TMPDIR/dev_out2.txt 2>&1; grep -A3 "dataset 2, reading" $TMPDIR/dev_out2.txt; grep -A12 "cell 35 " $TMPDIR/dev_out2.txt | head -3
```

```
real	3m38.662s
user	2m47.892s
sys	0m12.207s
dataset 2, reading ('bias_max', 'both'): 16 of 16 with the stated sign; RUN2 FDR along theta_mua rho -0.021
dataset 2, reading ('bias_max', 'replay_half'): 15 of 16 with the stated sign; RUN2 FDR along theta_mua rho 0.009
dataset 2, reading ('bias_max_score', 'both'): 15 of 16 with the stated sign; RUN2 FDR along theta_mua rho 0.003
dataset 2, reading ('bias_max_score', 'replay_half'): 15 of 16 with the stated sign; RUN2 FDR along theta_mua rho 0.199
[2s]
```

**Agent calls Bash**

```bash
cd $TMPDIR; awk '/cell 78 /,/cell 80 /' dev_out.txt | head -12; awk '/cell 68 /,/cell 71 /' dev_out.txt | tail -12 | cut -c1-200; awk '/cell 53 /,/cell 57 /' dev_out.txt | tail -6 | cut -c1-400
```

```
min chi2         max p  all positive  chi2>50 and p<2e-12 in all six
reading                           N                                                                                        
('bias_max', 'both')              (a) confusion cells      45.0  1.988579e-11          True                           False
                                  (b) bursts               44.1  3.198065e-11          True                           False
('bias_max', 'replay_half')       (a) confusion cells      22.3  2.294977e-06          True                           False
                                  (b) bursts               21.2  4.072108e-06          True                           False
('bias_max_score', 'both')        (a) confusion cells      45.0  1.988579e-11          True                           False
                                  (b) bursts               44.1  3.198065e-11          True                           False
('bias_max_score', 'replay_half') (a) confusion cells      38.6  5.232858e-10          True                           False
                                  (b) bursts               37.6  8.577588e-10          True                           False
[0s]
----- [cell 71 ['claim:content-accuracy']]
  (ii) per epoch +1000: {'bias_max': (np.float64(0.616), np.float64(0.608)), 'bias_max_score': (np.float64(0.654), np.float64(0.646)), 'line_fit': (np.float64(0.619), np.float64(0.614)), 'abs_r': (np.float64(0.626), np.float64(0.618)), 'seq_score': (np.float64(0.597), np.float64(0.589))}
  (ii) per epoch +2000: {'bias_max': (np.float64(0.617), np.float64(0.607)), 'bias_max_score': (np.float64(0.655), np.float64(0.648)), 'line_fit': (np.float64(0.621), np.float64(0.614)), 'abs_r': (np.float64(0.626), np.float64(0.618)), 'seq_score': (np.float64(0.597), np.float64(0.586))}
  (ii) per epoch +3000: {'bias_max': (np.float64(0.617), np.float64(0.606)), 'bias_max_score': (np.float64(0.654), np.float64(0.647)), 'line_fit': (np.float64(0.619), np.float64(0.611)), 'a
[... 4 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/ciliberti-2018; python3 - <<'EOF'
import json
nb=json.load(open('reproduce_ciliberti_2018.ipynb'))
for i in [31,38,54,76,110]:
    print(f"=== {i}"); print(''.join(nb['cells'][i]['source']))
EOF
```

```
=== 31
The criterion judges the bursts of reference-burst-counts; the stored set (the paper's) is pooled
and the recomputed set is shown per session. The arm ranges on the linear axis are those of the
tracked positions; each spans about 110 to 125 cm, which fits the 90 cm arm and 20 cm platform
(ArmLength_cm 110).

=== 38
Detections around onsets and offsets are counted over all bursts (a detection near several bursts
counts for each), as a peri-event histogram does.

=== 54
Sequence score and |r| use the posterior-weighted correlation in place of 2000 sampled
trajectories (helper `correlation_measures`), and each measure takes the full burst and its
halves as the claims file says the code does.
=== 76
## Seed dependence of the claims that use the replay labels

The labels rest on the bias max shuffles, drawn from the seed of replay-fraction. The values the
label-based claims are judged on, under that seed and the seed plus 1000 to 4000 (main reading):
=== 110
[... 55 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/ciliberti-2018; cat > $TMPDIR/p9.py <<'PYEOF'
import sys, os; sys.path.insert(0, os.environ['TMPDIR']); from nbp import NB
n=NB('reproduce_ciliberti_2018.ipynb')
def res(i, text):
    assert n.src(i).startswith('**Result'), i
    n.set(i, text)
n.sub(0, '''Claims. This notebook tests 27 claims, on the reference bursts, the online detections and the
offline playback of the online algorithm. The run decoding claims are in
`decoding_ciliberti_2018.ipynb`. Blocked (see the attempt record):''', '''Claims. This notebook tests 27 claims, on the reference bursts, the online detections and the
offline playback of the online algorithm. The run decoding claims are in
`decoding_ciliberti_2018.ipynb` and the tetrode subsampling claims of Figure 6 in
`subsampling_ciliberti_2018.ipynb`. Blocked (see the attempt record):''')
n.sub(0, "| fig6a-tetrodes-improve-detection, fig6a-latency-and-nonburst, figs6-1-sensitivity-drives-mcc, fig6bc-run-decoding-weak-predictor | no | the threshold optimisation over the full grid for each of 579 tetrode subsets in two epochs is estimated at 68 min, over the notebook limit |\n", "")
n.sub(54, "trajectories (helper `correlation_measures`), and each measure takes the full burst and its\nhalves as the claims file says the code does.", "trajectories (helper `correlation_measures`), and each measure takes the full burst and its\nhalves as the claims file says the code does. The random model of the main reading, (i), draws\nas many bursts as were detected (1632 of 3506), the average online detection rate of the legend;\nthe uniform random times of (iii) select only about 100 bursts per draw.")
n.sub(53, '''        print(f"  {model} +{k}:", {c: (round(np.percentile(rc[c], 5), 3), round(np.percentile(rc[c], 0.5), 3)) for c in cols})''', '''        print(f"  {model} +{k}:", {c: (round(float(np.percentile(rc[c], 5)), 3), round(float(np.percentile(rc[c], 0.5)), 3)) for c in cols})''')
n.set(31, '''The criterion judges the bursts of reference-burst-counts; the stored set (the paper's) is pooled
and the recomputed set is shown per session. The arm ranges on the linear axis are those of the
tracked positions; each spans about 110 to 125 cm, which fits the 90 cm arm and 20 cm platform
(ArmLength_cm 110). The linear position is missing at the start of 975 of the 2185 stored RUN2
bursts; the second table places those bursts by the last tracked position before the start and
the first after it.
''')
res(21, "**Result: reproduced.** Recomputed from the spikes by the Methods, the bursts number 3463 (REST 1319, RUN2 2144) with a detrending span of 750 bins of 1 ms and 3285 (1255, 2030) with 7.5 s, all within tolerance; the stored set holds the paper's 3506 (1321, 2185).")
res(24, n.src(24))
res(28, "**Result: reproduced.** With the rate over the recorded time (the span of the preprocessed files), 18 of 18 values are within tolerance for the recomputed bursts and for the stored ones, and the RUN2 rate exceeds the REST rate in every session (0.562 against 0.394, 0.616 against 0.427, 0.582 against 0.379 Hz, recomputed). With the rate over the `info.yaml` epoch, 15 of 18 are, as the three REST rates are lower (0.154, 0.319, 0.337 Hz recomputed), the `info.yaml` sleep epochs being longer than the preprocessed REST epochs.")
res(32, "**Result: partially reproduced.** Of the 1210 stored RUN2 bursts whose start has a tracked linear position, 0.676 start beyond 90 cm along an arm with speed below 5 cm/s (reading a; 0.674 under b), but the position is missing at the start of 975 of the 2185 bursts. Placed by the tracked positions just before and after, 59 to 75% of those bursts (per session) are at the central platform and 24 to 37% at a distal one; counting the 267 at a distal platform with a gap speed below 5 cm/s gives 0.497 of all RUN2 bursts at a reward platform, and counting none of them 0.374. So most bursts with a known position, but about half of all RUN2 bursts, are at the distal platforms.")
res(35, "**Result: reproduced.** The online TTL hits number 2123 (REST 755, RUN2 1368); 1854 are inside the stored reference bursts (0.873; REST 694, 0.919; RUN2 1160, 0.848), the paper's counts exactly, and the REST fraction is above the RUN2 fraction. Timed by the Falcon bins, 1855 are inside.")
res(39, "**Result: reproduced.** The peak is 56 detections per 1 ms bin between 20 and 200 ms after onset; the mean count per ms is 0.00 in the 20 ms before onset and in the first 20 ms after it, and 0.20 in the 20 ms after offset, all below a quarter of the peak (14.00) and below a tenth.")
res(42, "**Result: reproduced.** All six out-of-burst rates are within tolerance (0.241, 1.827, 0.334, 1.046, 2.373, 7.457 per min against 0.24, 1.83, 0.33, 1.05, 2.37, 7.46); session 3 has the highest rate in both epoch types and RUN2 exceeds REST in every session.")
res(45, "**Result: reproduced.** Under reading (a), RUN2, 169 of the 208 non-burst false positives (0.812) occurred at speed above 5 cm/s and 855 of 1160 in-burst detections (0.737) below 5 cm/s, both within tolerance. Reading (b), REST and RUN2 pooled, cannot be computed, as no REST hit has a speed; the value printed under (b) is the RUN2 value.")
res(48, "**Result: partially reproduced.** Under every reading 1338 bursts have replay (0.382 of all; REST 0.216, RUN2 0.482): the count, the overall fraction and the RUN2 fraction are within tolerance, the REST fraction is not (0.216 against 0.185 +- 0.0185). The joint fraction is 0.140 under the main reading (bias max compared with both halves), 0.381 when compared with the half with replay only, and 0.135 and 0.194 when the bias max scores are compared; none is within 0.258 +- 0.0258. Over the five seeds the count is 1333 to 1344 and the joint fraction 0.136 to 0.141. With the arms taken from the deposited content nodes, 5 of 3506 labels change (1339 replay bursts).")
res(51, "**Result: not reproduced.** At most 6 of the 12 per-epoch counts are within tolerance under any split reading (main reading 6, others 4, 5 and 6), below the 9 needed. Replay counts are within tolerance in RUN2 of every session and REST of session 3; REST of sessions 1 and 2 has more (50 against 42, 97 against 68), and RUN2 has fewer joint events (main reading 49, 34, 24 against 85, 77, 62).")
res(55, "**Result: reproduced.** Detected bursts have higher medians than ignored bursts on all five measures (bias max 0.513 against 0.284, bias max score 3.31 against 1.50, line fit 0.419 against 0.298, |r| 0.451 against 0.271, sequence score 0.682 against 0.052; one-sided Mann-Whitney p from 1e-40 to 1e-137). With random sets of as many bursts as were detected, pooled (i) or per epoch (ii), the random CDF at the detected median has a lower edge of 0.605 to 0.665 (5-95% band) and 0.591 to 0.656 (99% band), so the detected CDF (0.5) lies below both bands for all five measures, under the claim's seed and the four others. The earlier model of uniform random times (iii), which selects about 100 bursts per draw, gives 2 of 5 and 1 of 5.")
res(60, "**Result: reproduced, resting on an assumption.** Under the main reading (split when the full burst's bias max is lower than that of both halves) the median sensitivity over the six epochs is 0.707 (range 0.59 to 0.93) and the median specificity 0.701 (0.45 to 0.80), both within tolerance and every epoch inside the widened ranges; comparing the bias max scores gives the same. When the full burst is compared with the half with replay only, the median sensitivity is 0.668 (bias max) or 0.693 (scores), below 0.702. Over the five seeds the median sensitivity is 0.707 to 0.725.")
res(63, "**Result: partially reproduced.** FDR exceeds FOR in REST and in RUN2 under every reading, and the FDR values are within tolerance under the main reading (median 0.516; REST 0.638, RUN2 0.351, medians over epochs), but the FOR values are higher than the paper's (median 0.151 against 0.11, REST 0.052 against 0.02, RUN2 0.345 against 0.28): 3 of 6 values within tolerance under the main reading, 2 or 3 under the others. Over the five seeds the median FOR is 0.148 to 0.152.")
res(66, "**Result: not reproduced.** 25 of 42 values are within tolerance under the main reading (15, 25 and 23 under the other split readings, 25 to 28 over the five seeds), below the 34 needed. Specificity and FDR mostly agree with Table 3; REST sensitivity of sessions 1 and 2 is lower (0.79 and 0.72 against 0.95 and 0.86) and FOR is higher in every epoch.")
res(69, "**Result: partially reproduced.** Informedness, markedness and MCC are positive in all six epochs under every reading. Under the main reading chi2 = N x MCC^2 is 49.0, 45.0, 76.1, 170.6, 59.0 and 46.2 (N the confusion cells), so chi2 > 50 holds in 3 of 6 epochs; the lowest, session 1 RUN2, has p = 2.0e-11, highly significant but above 2e-12. N as the number of bursts gives a minimum of 44.1, the other split readings 21.2 to 38.6, and the five seeds 44.0 to 48.4.")
res(72, "**Result: reproduced.** Under reading (a), medians over epochs, the median content accuracy is 0.922 (REST 0.895, RUN2 0.975), every epoch between 0.769 and 0.982, within the criterion under every split reading. Under reading (b), pooled, REST is 0.842 under the main reading, outside tolerance. Over the five seeds the median is 0.922 to 0.926 and the lowest epoch 0.756 to 0.771.")
res(75, "**Result: reproduced.** All six per-epoch content accuracies are within tolerance under every reading (main reading 0.895, 0.975, 0.950, 0.982, 0.769, 0.848 against 0.95, 0.99, 0.96, 1.0, 0.83, 0.87); the lowest, session 3 REST, is 0.756 at worst over the five seeds, still within.")
res(83, "**Result: reproduced.** Over the 1632 detected bursts, timed by their TTLs, the median latency is 50.7 ms (5th to 95th percentile 31.4 to 116.2) and the median relative latency 59.5% (21.9 to 89.0), the paper's values. Timed by the Falcon bins, 49.6 ms and 58.3%.")
res(84, "**Result: reproduced.** Over the 945 detected replay bursts the median latency is 52.7 ms (30.4 to 123.8) and the median relative latency 53.2% (19.4 to 87.6), under every reading; over the five seeds 52.3 to 52.8 ms and 52.9 to 53.3%.")
res(85, "**Result: reproduced.** Reading (a), detected bursts longer than 100 ms (853): 62.0 ms and 43.7%; reading (b), detected replay bursts longer than 100 ms (625): 59.2 ms and 42.0%. Both are within tolerance, with the absolute median above and the relative median below those of all detected bursts (50.7 ms, 59.5%).")
res(86, "**Result: reproduced.** Over all detected bursts, timed by their TTLs, 12 of 12 per-epoch medians equal Table 2's to the hundredth. Over true positives only, 8 of 12 are within tolerance.")
res(90, "**Result: partially reproduced, resting on an assumption.** Over all 2123 live detections of the three sessions, the added latency has a median of 1.000 ms, within 1.1 +- 0.11, and a 95th percentile of 1.750 ms, below 2.2 - 0.22; 0.985 of detections are within 2.2 ms (range 0.44 to 6.28 ms), so the statement holds and the second value is not within tolerance. Session 1 alone gives 1.125 and 2.156 ms; sessions 2 and 3 have medians of 0.906 to 1.000 ms and 95th percentiles of 1.437 to 1.725 ms. The values rest on taking the Falcon hardware time as that of the first sample of a bin.")
res(97, "**Result: reproduced, resting on an assumption.** In dataset 2 under the main split reading, 16 of the 16 correlations have the stated sign, but the FDR along the MUA sweep in RUN2 is flat (rho -0.021); under the other three split readings it is 0.009, 0.003 and 0.199, giving 15 of 16. Datasets 1 and 3 give 16 and 15 of 16 (dataset 3 RUN2 FDR along the MUA sweep, rho 0.880). The playback reproduces the live detections nearly one for one (for example 198 of 199 and 365 of 366 in dataset 2).")
res(100, "**Result: not reproduced.** The optimal MCC exceeds the live MCC in every epoch, but only 7 of 30 values are within tolerance under every reading, and the significance pattern of Table 4 fails under every reading of the live MCC and of N: dataset 1 REST (gain 0.234, two-sided p below 1e-4) and dataset 3 REST (0.155, p 0.003) match their stars, dataset 2 REST does not (gain 0.041, p 0.42), and the dataset 2 RUN2 gain (0.064) is significant one-sided (p 0.045).")
res(103, n.src(103))
res(106, n.src(106))
res(109, "**Result: reproduced.** In dataset 2 under reading (a), live thresholds, the Spearman correlation of window length with MCC is 0.334 in REST and 0.035 in RUN2, and with median relative latency 0.963 and 0.974, all positive; scaling the SD of the MUA threshold to 20 ms bins (ratio 0.912) gives the same MCC correlations and 0.974 for latency. The MCC correlation is weak: MCC rises up to windows of 40 to 60 ms and falls after (REST 0.145 at 10 ms, 0.533 at 50 ms, 0.209 at 120 ms). Under reading (b), thresholds optimised per point, it is -0.025 in REST and 0.032 in RUN2.")
n.save()
PYEOF
python3 $TMPDIR/p9.py && echo ok; python3 -c "
import json
nb=json.load(open('reproduce_ciliberti_2018.ipynb'))
for i in [24,103,106]: print(i, ''.join(nb['cells'][i]['source']))"
```

```
ok
24 **Result: reproduced.** Under the 750-sample span, all nine quartiles of the recomputed durations are within 10% of the paper's (median 84.0 ms overall, IQR 67.0 to 121.0; REST 90.0, RUN2 80.0); under the 7.5 s span only 2 of 9 are. The stored bursts give the paper's nine values exactly.
103 **Result: partially reproduced.** In all three RUN2 epochs the optimal MUA threshold is below 3 (0.5, 1.75 and 0.25 SD) and the out-of-burst rate at the optimum is 51, 12.6 and 3.7 times the live rate, but the optimal sharpness threshold equals the live 0.65 within one grid step only in session 3 (0.4, 0.5 and 0.7). The MCC surface is flat near its maximum (session 2: eight grid points within 0.01 of the best, sharpness 0.5 to 0.6).
106 **Result: not reproduced.** In dataset 2, content accuracy stays within 10% of its live value in RUN2 under both readings and in REST under reading (b), but the median relative latency does not under either reading: along the sweeps it ranges from 44.2 to 57.6% in REST (live 52.6%) and 59.0 to 78.3% in RUN2 (live 63.0%), deviations of 16% and 24%.
```

**Agent calls Bash**

```bash
cd entries/ciliberti-2018; cat > $TMPDIR/p10.py <<'PYEOF'
import sys, os; sys.path.insert(0, os.environ['TMPDIR']); from nbp import NB
n=NB('reproduce_ciliberti_2018.ipynb')
n.sub(103, "(session 2: eight grid points within 0.01 of the best, sharpness 0.5 to 0.6)", "(session 2: seven grid points within 0.01 of the best, sharpness 0.5 to 0.55)")
assert n.src(110).startswith('## Summary')
n.set(110, '''## Summary

| Claim | Outcome |
|---|---|
| reference-burst-counts | reproduced |
| reference-burst-durations | reproduced |
| table1-bursts-per-epoch | reproduced |
| run2-bursts-at-reward | partially reproduced |
| online-hits-in-bursts | reproduced |
| fig2a-detections-after-onset | reproduced |
| table2-out-of-burst-rate | reproduced |
| run2-false-positives-moving | reproduced |
| replay-fraction | partially reproduced |
| table1-replay-per-epoch | not reproduced |
| fig2bd-detected-bursts-higher-scores | reproduced |
| fig4b-sensitivity-specificity | reproduced (resting on an assumption) |
| fig4b-for-fdr | partially reproduced |
| table3-performance-per-epoch | not reproduced |
| fig4b-unbiased-measures-above-chance | partially reproduced |
| content-accuracy | reproduced |
| table2-content-accuracy-per-epoch | reproduced |
| fig4cd-detection-latency | reproduced |
| latency-replay-bursts | reproduced |
| latency-long-bursts | reproduced |
| table2-latency-per-epoch | reproduced |
| fig1e-added-latency | partially reproduced (resting on an assumption) |
| figs5-thresholds-tradeoff | reproduced (resting on an assumption) |
| table4-rest-suboptimal | not reproduced |
| table4-run2-lower-mua | partially reproduced |
| figs5-accuracy-latency-unaffected | not reproduced |
| figs5-3-window-tradeoff | reproduced |
| figs1-3-run1-decoding, figs1-4-few-laps, figs6-2-mua-sharpness-separation | in `decoding_ciliberti_2018.ipynb` |
| fig6a-tetrodes-improve-detection, fig6a-latency-and-nonburst, figs6-1-sensitivity-drives-mcc, fig6bc-run-decoding-weak-predictor | in `subsampling_ciliberti_2018.ipynb` |
| fig1c, fig1d, figs1-2 | blocked (attempt record) |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

How the analysis differs from the paper's. The replay labels come from the stored posteriors
with this attempt's implementation of the Methods' measures; where the claims about replay
content differ from the paper (more replay bursts in REST, fewer joint events, higher false
omission rates), the labels are the likely source, as the burst set, the hits and the latencies
match the paper exactly or closely. Two details of the split of a long burst are open (bias max
or bias max score compared, with both halves or with the half with replay); the main reading
compares the bias max with both halves, as the Methods say, and the others are shown. The line
fit on the arm posterior as it is or renormalised changes no label, and arms taken from the
deposited content nodes change 5 of 3506 labels. The correlation and sequence score use the
posterior-weighted correlation in place of 2000 sampled trajectories. Hits are the TTLs of
Events.nev in all sessions (sessions 2 and 3 from the raw archives, read up to that file); the
Falcon bin times are a variant.

What was found about the data set. Session 1 has two Falcon REST runs, of which only the
second lies in the REST epoch of the preprocessed data and the first has no output pulse for arm
3; this is not documented. The preprocessed REST epochs hold no position or speed. About a third
of the RUN video samples have no linear position, undocumented, and 35 to 49% of RUN2 burst
starts are next to a missing sample. Events.nev is in the preprocessed archive for session 1 only;
for sessions 2 and 3 it is inside the 14 and 12.5 GB raw archives. The `info.yaml` epochs are longer
than the preprocessed epochs (session 1 sleep from 5988 s, preprocessed REST from 7035 s). The
burst parameters deposited with the data (`span_ewma_detrend: 750` with 1 ms bins) and the
recomputation match the paper's bursts, where the Methods' "7.5 s" would not.''')
n.save()
PYEOF
python3 $TMPDIR/p10.py && echo ok; date -u
```

```
ok
Mon Dec 14 21:54:54 UTC 2026
```

**Agent calls Bash**

```bash
cd entries/ciliberti-2018; cat > $TMPDIR/p11.py <<'PYEOF'
import sys, os; sys.path.insert(0, os.environ['TMPDIR']); from nbp import NB
n=NB('subsampling_ciliberti_2018.ipynb')
for i in (11, 13, 15, 17):
    assert n.nb['cells'][i]['cell_type'] == 'code' and n.nb['cells'][i]['metadata']['tags'][0].startswith('claim:'), i
n.nb['cells'].append(None)  # placeholder for appended summary
n.nb['cells'].pop()
n.insert(18, "markdown", "**Result: partially reproduced.** Run decoding improves with more tetrodes, steeply at first: the median in-arm RUN1 error falls by 11.35 cm from 1 to 4 tetrodes (20.54 to 9.19 cm) and by 2.51 cm from 4 to 14 (to 6.68 cm). But across the 579 subsets the run decoding error and the MCC are not weakly related: Pearson r is -0.670 in REST and -0.625 in RUN2, beyond the |r| < 0.5 of the criterion, under the claim's seed and the four others (-0.643 to -0.673 and -0.620 to -0.630).")
n.insert(16, "markdown", "**Result: reproduced.** The median sensitivity per size rises with size (Spearman 0.881 in REST, 0.560 in RUN2) and the median FDR and FOR fall (REST -0.947 and -0.908; RUN2 -0.903 and -0.679). From 1 to 14 tetrodes the median sensitivity changes by 0.168 in REST and 0.108 in RUN2 and the false-positive rate by -0.035 and -0.106, so the change in sensitivity is the larger, in RUN2 by a small margin. The criterion holds under all five seeds.")
n.insert(14, "markdown", "**Result: reproduced, resting on an assumption.** The median relative latency per size falls with size (Spearman -0.977 in REST, from 62.6 to 55.3%, and -0.701 in RUN2, 61.7 to 60.4%; over the five seeds -0.925 to -0.977 and -0.644 to -0.745). The median REST non-burst rate per size stays below 2.37 per min at every size (at most 1.62), and the RUN2 rate varies far more across subsets (interquartile range 17.5 per min against 0.19 in REST). Single REST subsets exceed 2.37 per min (up to 18.2), so the outcome rests on reading the bound on the median per size, as Figure 6a plots medians.")
n.insert(12, "markdown", "**Result: partially reproduced.** In both epochs the median MCC and the median content accuracy rise with the number of tetrodes (Spearman 1.0 and 0.977 in REST, 0.982 and 0.991 in RUN2; median MCC 0.261 to 0.529 in REST, 0.244 to 0.475 in RUN2), and the median MCC at 14 tetrodes is above that at 13 (0.529 against 0.516; 0.475 against 0.472). But the rise is largest at small subsets, not from 10 tetrodes up: 0.216 from 1 to 10 against 0.052 from 10 to 14 in REST, 0.211 against 0.020 in RUN2, under all five seeds.")
n.insert(len(n.nb['cells']), "markdown", '''## Summary

| Claim | Outcome |
|---|---|
| fig6a-tetrodes-improve-detection | partially reproduced |
| fig6a-latency-and-nonburst | reproduced (resting on an assumption) |
| figs6-1-sensitivity-drives-mcc | reproduced |
| fig6bc-run-decoding-weak-predictor | partially reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

Differences from the paper's method: the encoding model is this attempt's uncompressed decoder
(the paper's online models were compressed), so the posteriors of the subsets are not those of
Falcon; the MUA threshold of a subset is in SDs of that subset's RUN1 MUA rate in 10 ms bins, an
assumption; the replay labels are those of the main notebook, which have more replay bursts in
REST and fewer joint events than Table 1. Nothing in this notebook was found wrong in the data.''')
n.save()
PYEOF
python3 $TMPDIR/p11.py && echo ok
```

```
ok
```

**Agent calls Bash**

```bash
cd entries/ciliberti-2018; cat README.md; python3 - <<'EOF'
import sys, os; sys.path.insert(0, os.environ['TMPDIR']); from nbp import NB
n=NB('decoding_ciliberti_2018.ipynb')
n.sub(0, "The other\nclaims are in `reproduce_ciliberti_2018.ipynb` or blocked (see the attempt record).", "The other\nclaims are in `reproduce_ciliberti_2018.ipynb` and `subsampling_ciliberti_2018.ipynb` or blocked\n(see the attempt record).")
n.save()
EOF
```

```
# Ciliberti, Michon & Kloosterman (2018) from CRCNS hc-19

Tests the findings of [Ciliberti et al. (2018)](https://doi.org/10.7554/eLife.36275) on
[CRCNS hc-19](https://doi.org/10.6080/K0PN93T4): three sessions of tetrode recordings from CA1 of
one rat (RUN1, REST, RUN2), the output of the Falcon closed-loop system that detected replay
content live, and the offline reference bursts with their decoded posteriors.

| Claim | Outcome |
|---|---|
| Reference bursts: counts, durations, rates per epoch (3 claims) | Reproduced |
| Most RUN2 bursts occur at the reward platforms | Reproduced |
| Online hits, fraction inside bursts, out-of-burst rates, detections after onset, false positives while moving (5 claims) | Reproduced |
| Fraction of bursts with replay | Partially reproduced |
| Replay and joint counts per epoch (Table 1) | Not reproduced |
| Detected bursts score higher on replay measures | Partially reproduced |
| Median sensitivity and specificity | Reproduced (resting on an assumption) |
| FOR and FDR | Partially reproduced |
| Performance per epoch (Table 3) | Not reproduced |
| Unbiased measures above chance, chi-squared bound | Partially reproduced |
| Content accuracy (2 claims) | Reproduced |
[... 41 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/ciliberti-2018; python3 - <<'EOF'
s=open('README.md').read()
rep=[("| Most RUN2 bursts occur at the reward platforms | Reproduced |","| Most RUN2 bursts occur at the reward platforms | Partially reproduced |"),
("| Detected bursts score higher on replay measures | Partially reproduced |","| Detected bursts score higher on replay measures | Reproduced |"),
("| Added latency of the closed loop (session 1) | Reproduced |","| Added latency of the closed loop | Partially reproduced (resting on an assumption) |"),
("| Threshold trade-off in playback | Partially reproduced |","| Threshold trade-off in playback | Reproduced (resting on an assumption) |"),
("| Tetrode subsampling with optimised thresholds (Figure 6, four claims) | Blocked: too large |","""| MCC and content accuracy rise with tetrodes, most from 10 up | Partially reproduced |
| Latency falls with tetrodes, REST non-burst rate stays low | Reproduced (resting on an assumption) |
| Sensitivity, FDR and FOR drive the rise in MCC | Reproduced |
| Run decoding only weakly related to detection | Partially reproduced |"""),
("""- `reproduce_ciliberti_2018.ipynb`: reference bursts, online detection performance, and the online
  algorithm replayed on the saved Falcon posteriors over the paper's threshold grid. About 8
  minutes, two of them streaming 3.2 GB from the bucket.
- `decoding_ciliberti_2018.ipynb`: run decoding with an uncompressed clusterless decoder, and the
  tetrode subsampling of Figure 6, supplement 2. About 17 minutes.
- `hc19.py`: streaming the archives, parsing the Falcon files, burst detection, replay measures,
  scoring, the playback of the online algorithm, and the decoder.""","""- `reproduce_ciliberti_2018.ipynb`: reference bursts, online detection performance, and the online
  algorithm replayed on the saved Falcon posteriors over the paper's threshold grid. About 25
  minutes, 17 of them streaming the raw archives of sessions 2 and 3 up to their Events.nev.
- `decoding_ciliberti_2018.ipynb`: run decoding with an uncompressed clusterless decoder, and the
  MUA and sharpness of tetrode subsets (Figure 6, supplement 2). About 17 to 45 minutes.
- `subsampling_ciliberti_2018.ipynb`: the online algorithm replayed on the posteriors of tetrode
  subsets over the threshold grid, and the run decoding of each subset (Figure 6). About 13 minutes.
- `hc19.py`: streaming the archives, parsing the Falcon files, burst detection, replay measures,
  scoring, the playback of the online algorithm (also compiled over a threshold grid), and the
  decoder."""),
("""Events.nev TTLs against
Falcon's detection records (one clock, 10.4 to 16.3 ms apart);""","""Events.nev TTLs of all three sessions
against Falcon's detection records (one clock, 10.4 to 16.3 ms apart); the archive listings (no
stress-test files, Events.nev in the preprocessed archive for session 1 only); the `info.yaml`
epochs against the preprocessed epochs;"""),
("The burst set, the online hits, the out-of-burst rates and the latencies match the paper closely;","The burst set, the online hits, the out-of-burst rates and the latencies match the paper closely\n(the hits inside bursts and the latencies exactly);")]
for a,b in rep:
    assert a in s, a[:50]; s=s.replace(a,b)
open('README.md','w').write(s)
import re
y=open('entry.yaml').read()
y=y.replace("""  title: Reference bursts, online detection performance and offline playback
  runtime_minutes: 8""","""  title: Reference bursts, online detection performance and offline playback
  runtime_minutes: 25""")
y=y.replace("""  title: Run decoding and tetrode subsampling
  runtime_minutes: 17""","""  title: Run decoding and the MUA and sharpness of tetrode subsets
  runtime_minutes: 46
- path: subsampling_ciliberti_2018.ipynb
  title: Online detection with tetrode subsets over the threshold grid
  runtime_minutes: 13""")
open('entry.yaml','w').write(y)
EOF
grep -n "runtime\|path\|title" entry.yaml; cd ../..; python tools/entry.py check entries/ciliberti-2018 2>&1 | tail -15; date -u
```

```
4:title: Real-time detection of replay content in CA1 (Ciliberti, Michon and Kloosterman 2018)
14:- path: reproduce_ciliberti_2018.ipynb
15:  title: Reference bursts, online detection performance and offline playback
16:  runtime_minutes: 25
17:- path: decoding_ciliberti_2018.ipynb
18:  title: Run decoding and the MUA and sharpness of tetrode subsets
19:  runtime_minutes: 46
20:- path: subsampling_ciliberti_2018.ipynb
21:  title: Online detection with tetrode subsets over the threshold grid
22:  runtime_minutes: 13
/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/nbformat/validator.py:434: MissingIDFieldWarning: Cell is missing an id field, this will become a hard error in future nbformat versions. You may want to use `normalize()` on your notebooks before validations (available since nbformat 5.1.4). Previous versions of nbformat are fixing this issue transparently, and will stop doing so in the future.
  _validate(nbdict, ref, version, version_minor, relax_add_props)
0 error(s)
Mon Dec 14 21:55:42 UTC 2026
```

**Agent calls Bash**

```bash
cd entries/ciliberti-2018; python3 - <<'EOF'
import json, uuid
for p in ['reproduce_ciliberti_2018.ipynb','subsampling_ciliberti_2018.ipynb','decoding_ciliberti_2018.ipynb']:
    nb=json.load(open(p)); ch=0
    for c in nb['cells']:
        if 'id' not in c: c['id']=uuid.uuid4().hex[:8]; ch+=1
    if nb.get('nbformat_minor',0)<5: nb['nbformat_minor']=5
    json.dump(nb,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write('\n'); print(p,ch)
EOF
cd ../..; python tools/entry.py check entries/ciliberti-2018 2>&1 | tail -3; date -u; time python tools/entry.py all entries/ciliberti-2018 2>&1 | tail -15; date -u
```

```
reproduce_ciliberti_2018.ipynb 1
subsampling_ciliberti_2018.ipynb 5
decoding_ciliberti_2018.ipynb 0
0 error(s)
Mon Dec 14 21:55:59 UTC 2026
Installed kernelspec registry-ciliberti-2018 in executed/ciliberti-2018/.venv/share/jupyter/kernels/registry-ciliberti-2018
0 error(s)
pass  reproduce_ciliberti_2018.ipynb  (1448 s)
pass  decoding_ciliberti_2018.ipynb  (983 s)
pass  subsampling_ciliberti_2018.ipynb  (727 s)

real	52m52.076s
user	79m40.758s
sys	8m27.026s
Mon Dec 14 22:48:51 UTC 2026
```

**Agent calls Bash**

```bash
cd  python3 - <<'EOF' > $TMPDIR/exec_out.txt
import json
for p in ['reproduce_ciliberti_2018.ipynb','subsampling_ciliberti_2018.ipynb','decoding_ciliberti_2018.ipynb']:
    nb=json.load(open('executed/ciliberti-2018/'+p))
    for i,c in enumerate(nb['cells']):
        if c['cell_type']!='code': continue
        print(f"===== {p} {i} {c['metadata'].get('tags')}")
        for o in c.get('outputs',[]):
            t=o.get('text') or o.get('data',{}).get('text/plain','')
            print(''.join(t) if isinstance(t,list) else t)
EOF
diff <(grep -v "^\[\|^-----\|Warning\|warn\|^  ret" $TMPDIR/dev_out.txt | grep -v "^ *$" | head -0) /dev/null; grep -n "1854 inside\|pooled, 2123\|= 0.497\|dataset 2, reading\|^(i) pooled\|measures (of 5)" -A0 $TMPDIR/exec_out.txt; grep -n "Spearman window" $TMPDIR/exec_out.txt; grep -n "detected bursts: 1632\|detected replay bursts: 945\|of 12 within\|of 42 within\|distinct subsets\|'met'\|drop 1-4" $TMPDIR/exec_out.txt | cut -c1-200
```

```
259:pooled RUN2 bursts at a distal platform with speed < 5, counting the unknown ones by the tracked positions around them: (818 + 267) of 2185 = 0.497
--
270:  all 2123 hits, 1854 inside (0.873); REST 755, 694 inside (0.919); RUN2 1368, 1160 inside (0.848)
--
385:(i) pooled: bursts selected per draw 1632 to 1632 (median 1632)
--
406:measures (of 5) whose detected CDF at its median is below the band's lower edge:
--
409:(i) pooled                                     5                 5
--
630:all sessions pooled, 2123 detections: added latency median 1.000 ms, 95th percentile 1.750 ms, fraction within 2.2 ms 0.985, range 0.44 to 6.28 ms
--
703:dataset 2, reading ('bias_max', 'both'): 16 of 16 with the stated sign; RUN2 FDR along theta_mua rho -0.021
--
705:dataset 2, reading ('bias_max', 'replay_half'): 15 of 16 with the stated sign; RUN2 FDR along theta_mua rho 0.009
--
707:dataset 2, reading ('bias_max_score', 'both'): 15 of 16 with the stated sign; RUN2 FDR along theta_mua rho 0.003
--
709:dataset 2, reading ('bias_max_score', 'replay_half'): 15 of 16 with the stated sign; RUN2 FDR along theta_mua rho 0.199
807:20 ms bins with (1) mua.npy SD; REST, thresholds live thr: Spearman window vs MCC 0.334, vs median relative latency 0.963
[... 38 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 385,420p $TMPDIR/exec_out.txt | cut -c1-330
```

```
(i) pooled: bursts selected per draw 1632 to 1632 (median 1632)

(ii) per epoch: bursts selected per draw 1632 to 1632 (median 1632)

(iii) uniform times (variant): bursts selected per draw 77 to 141 (median 105)
                 random model        measure  median detected  median ignored  random CDF at detected median: median  5th pct  0.5th pct  below band (5-95)  below band (99%)  Mann-Whitney p (one-sided)
                   (i) pooled       bias_max            0.513           0.284                                  0.646    0.631      0.624               True              True                5.263300e-86
                   (i) pooled bias_max_score            3.309           1.503                                  0.680    0.665      0.656               True              True               1.423571e-137
                   (i) pooled       line_fit            0.419           0.298                                  0.651    0.637      0.629               True              True               3.289846e-111
                   (i) pooled          abs_r            0.451           0.271                                  0.651    0.636      0.628               True              True                5.937573e-75
                   (i) pooled      seq_score            0.682           0.052                                  0.620    0.605      0.596               True              True                1.018112e-40
               (ii) per epoch       bias_max            0.513           0.284                                  0.629    0.616      0.610               True              True                5.263300e-86
               (ii) per epoch bias_max_score            3.309           1.503                                  0.667    0.654      0.648               True              True               1.423571e-137
               (ii) per epoch       line_fit            0.419           0.298                                  0.634    0.620      0.613               True              Tr
[... 22 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 420,430p $TMPDIR/exec_out.txt | cut -c1-300; grep -n "chi2>50" -A10 $TMPDIR/exec_out.txt | cut -c1-150
```

```
(i) pooled +4000: {'bias_max': (0.631, 0.624), 'bias_max_score': (0.665, 0.66), 'line_fit': (0.637, 0.631), 'abs_r': (0.638, 0.632), 'seq_score': (0.606, 0.6)}

  (ii) per epoch +1000: {'bias_max': (0.616, 0.608), 'bias_max_score': (0.654, 0.646), 'line_fit': (0.619, 0.614), 'abs_r': (0.626, 0.618), 'seq_score': (0.597, 0.589)}

  (ii) per epoch +2000: {'bias_max': (0.617, 0.607), 'bias_max_score': (0.655, 0.648), 'line_fit': (0.621, 0.614), 'abs_r': (0.626, 0.618), 'seq_score': (0.597, 0.586)}

  (ii) per epoch +3000: {'bias_max': (0.617, 0.606), 'bias_max_score': (0.654, 0.647), 'line_fit': (0.619, 0.611), 'abs_r': (0.625, 0.618), 'seq_score': (0.598, 0.588)}

  (ii) per epoch +4000: {'bias_max': (0.616, 0.608), 'bias_max_score': (0.653, 0.646), 'line_fit': (0.621, 0.611), 'abs_r': (0.626, 0.616), 'seq_score': (0.597, 0.589)}

===== reproduce_ciliberti_2018.ipynb 57 None
550:                                                       min chi2         max p  all positive  chi2>50 and p<2e-12 in all six
551-reading                           N                                                                                        
552-('bias_max', 'both')              (a) confusion cells      45.0  1.988579e-11          True                           False
553-                                  (b) bursts               44.1  3.198065e-11          True                           False
554-('bias_max', 'replay_half')       (a) confusion cells      22.3  2.294977e-06          True                           False
555-                                  (b) bursts               21.2  4.072108e-06          True                           False
556-('bias_max_score', 'both')        (a) confusion cells      45.0  1.988579e-11          True                           False
557-                                  (b) bursts               44.1  3.198065e-11          True                           False
558-('bias_max_score', 'replay_half') (a) confusion cells      38.6  5.232858e-10         
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/ciliberti-2018; cat > $TMPDIR/p12.py <<'PYEOF'
import sys, os; sys.path.insert(0, os.environ['TMPDIR']); from nbp import NB
n=NB('reproduce_ciliberti_2018.ipynb')
n.sub(55, "the random CDF at the detected median has a lower edge of 0.605 to 0.665 (5-95% band) and 0.591 to 0.656 (99% band), so the detected CDF (0.5) lies below both bands for all five measures, under the claim's seed and the four others.", "the random CDF at the detected median has a lower edge of 0.598 to 0.665 (5-95% band) and 0.591 to 0.656 (99% band) under the claim's seed, and of at least 0.597 and 0.586 under the four others, so the detected CDF (0.5) lies below both bands for all five measures.")
n.sub(69, "N as the number of bursts gives a minimum of 44.1, the other split readings 21.2 to 38.6, and the five seeds 44.0 to 48.4.", "N as the number of bursts gives a minimum of 44.1, the other split readings minima of 21.2 to 45.0, and the five seeds 44.0 to 48.4.")
n.save()
PYEOF
python3 $TMPDIR/p12.py && echo ok; date -u
```

```
ok
Mon Dec 14 22:49:29 UTC 2026
```

**Agent calls Bash**

```bash
grep -n "main reading (split" -A8 $TMPDIR/exec_out.txt; grep -n "Spearman with size" $TMPDIR/exec_out.txt | cut -c1-250; grep -n "REST: .* bins; outside\|RUN2: .* bins; outside" $TMPDIR/exec_out.txt; grep -n "content_nodes.npy (main\|bursts whose replay label differs" $TMPDIR/exec_out.txt
```

```
431:main reading (split when the full burst's bias max is lower than that of both halves):
432- session epoch  TP  FN  FP_burst  TN  TPacc  FP_non_burst  sensitivity  specificity   FOR   FDR  informedness  markedness   MCC  accuracy
433-       1  REST  38  10        67 185     34             3        0.792        0.734 0.051 0.638         0.526       0.311 0.404     0.895
434-       1  RUN2 203 142       110 222    198            36        0.588        0.669 0.390 0.351         0.257       0.258 0.258     0.975
435-       2  REST  60  23       111 351     57             7        0.723        0.760 0.061 0.649         0.483       0.289 0.374     0.950
436-       2  RUN2 225 120        95 378    221            22        0.652        0.799 0.241 0.297         0.451       0.462 0.457     0.982
437-       3  REST 117   9       201 165     90            51        0.929        0.451 0.052 0.632         0.379       0.316 0.346     0.769
438-       3  RUN2 243 109       162 207    206           150        0.690        0.561 0.345 0.400         0.251       0.255 0.253     0.848
439-
1011:REST Spearman with size of the median per size: {'sd_rate': np.float64(-0.956), 'mean_sharp': np.float64(0.996), 'H_out_nonrep': np.float64(1.0), 'H_out_rep': np.float64(1.0), 'H_nonrep_rep': np.float64(0.996)}
1012:RUN2 Spearman with size of the median per size: {'sd_rate': np.float64(-0.952), 'mean_sharp': np.float64(1.0), 'H_out_nonrep': np.float64(1.0), 'H_out_rep': np.float64(1.0), 'H_nonrep_rep': np.float64(0.991)}
976:REST: 125649 bins; outside bursts 120205, non-replay bursts 4128, replay bursts 1316
978:RUN2: 126217 bins; outside bursts 118663, non-replay bursts 3493, replay bursts 4061
343:arms from content_nodes.npy (main split reading): 1339 replay bursts; [0.382, 0.215, 0.483, 0.143] (all, REST, RUN2, joint); within tolerance 3 of 5
346:  bursts whose replay label differs between the two arm definitions: 5 of 3506
```

**Agent calls Bash**

```bash
cd  grep -l "^verifications:" attempts/*.yaml | head -3; f=$(grep -l "^verifications:" attempts/*.yaml | head -1); awk '/^verifications:/,0' $f | head -60; grep -n "verifications\|proposed\|response\|agrees" tools/entry.py | head -30
```

```
attempts/adams-2017-01.yaml
attempts/alasfour-2024-01.yaml
attempts/allen-2026-01.yaml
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
    response: No change.
  - claim: table3-analysis-subset
[... 47 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/rec.py <<'PYEOF'
import yaml
P='attempts/ciliberti-2018-01.yaml'
A=yaml.safe_load(open(P))
O={o['claim']:o for o in A['outcomes']}
def setout(c, **kw):
    o=O[c]
    for k,v in kw.items():
        if v is None: o.pop(k, None)
        else: o[k]=v
NB='reproduce_ciliberti_2018.ipynb'
setout('fig1c-compression-run-decoding', notes="Not attempted. The test needs the compressed kernel density estimator of the paper (compression thresholds 1 to 2.5) applied to RUN1 at several levels; the data set holds the inputs (RUN1 spikes and position) and, in each Falcon archive, the compressed encoding model of a single level (encodingmodel_precomputations), but no implementation of the compression, and a reimplementation was not started in the two runs' time. The uncompressed decoder of the decoding notebook gives the reference level (median in-arm error 6.2 to 7.3 cm in RUN1, figs1-3-run1-decoding), against which compressed models would be compared.")
setout('fig1d-compression-map-changes', notes="Not attempted, for the same reason as fig1c-compression-run-decoding (no compressed kernel density estimator here). The stored burst posteriors are those of a single compression level, so the changes of MAP arm between levels cannot be read from the files.")
setout('fig1e-added-latency', outcome='partially_reproduced', measured=[1.0, 1.75],
  notes="Over all 2123 live detections of the three sessions in REST and RUN2, the TTL time in Events.nev minus the time stamp of the first sample after the triggering bin (the Falcon hardware time of that bin plus 10 ms) has a median of 1.000 ms, within 1.1 +- 0.11, and a 95th percentile of 1.750 ms, below 2.2 - 0.22; 0.985 of detections are within 2.2 ms (range 0.44 to 6.28 ms). So the statement (within 2.2 ms in over 95% of cases, median 1.1 ms) holds, but the 95th percentile is lower than the paper's and outside tolerance. Session 1 alone gives 1.125 and 2.156 ms (both within tolerance); sessions 2 and 3 have medians of 0.906 to 1.000 ms and 95th percentiles of 1.437 to 1.725 ms. The legend's variant (up to the posterior) cannot be computed: the Falcon logs hold no per-detection time on the Neuralynx clock. No random draws.",
  deviations=["Events.nev of sessions 2 and 3 is read from the raw archives (14.2 and 12.5 GB), streamed until it is found (118 members, about 17 min); the preprocessed archive holds it for session 1 only.",
   "The Falcon hardware time of a 10 ms bin is taken as that of its first sample, so the first sample after the N bins is that time plus 10 ms. This is assumed from the data (TTLs follow the Falcon time by 10.4 to 16.3 ms in all three sessions); the Methods (Implementation of online replay detection, last paragraph) say only that Falcon logged the time stamp of the first sample after the N bins, and the Falcon documentation was not checked."])
setout('figs1-2-stress-test-scaling', notes="The stress-test recordings (artificial square-wave spikes from test boards, Methods, Stress tests of closed-loop system) are not in hc-19. The bucket's file list (checksums.md5, filelist.txt) holds three sessions, each with a raw Neuralynx archive, a video archive and falcon_files.tar.gz, plus PreprocessedDatasets.tar.gz and the documentation. The notebook lists every member of the three Falcon archives (348 to 361 members each): config_files, encodingmodel_precomputations, log, and output runs prerun, sleep (sleep1 and sleep2 in session 1) and postrun of the rat's sessions; no member name holds 'stress', 'test' or 'board'. The paper names no other archive for them.", output='sanity', notebook=NB)
setout('run2-bursts-at-reward', outcome='partially_reproduced',
  notes="Of the 1210 stored RUN2 bursts whose start has a tracked linear position, 0.676 start beyond 90 cm along an arm with speed below 5 cm/s (reading a) and 0.674 in the last 20 cm of an arm (reading b); per session 0.637, 0.641, 0.762 under (a). The linear position is missing at the start of 975 of the 2185 RUN2 bursts. Placed by the last tracked position before the start and the first after it, 59 to 75% of those (per session) are at the central platform (both within 20 cm of the centre) and 24 to 37% at a distal platform (both beyond 90 cm on the same arm); counting the 267 at a distal platform with a speed over the gap below 5 cm/s gives (818 + 267) / 2185 = 0.497 of all RUN2 bursts, and counting none of them 0.374. Most bursts with a known position, but about half of all RUN2 bursts, are at the distal platforms, so the claim holds in part. The recomputed bursts give the same fractions of known positions (0.637, 0.653, 0.766).",
  deviations=["Bursts whose start has no linear position are counted under three readings: left out (0.676), placed by the tracked positions around the gap (0.497), counted as not at the platform (0.374). The arm ranges on the linear axis are the three ranges of tracked position in RUN1 and RUN2 (each about 105 to 115 cm, ArmLength_cm 110 in preprocessing_info.yaml)."])
setout('online-hits-in-bursts', measured=[2123, 0.873, 755, 0.919, 1368, 0.848],
  notes="The live TTL hits number 2123 (REST 755, RUN2 1368), the paper's counts; 1854 are inside the stored reference bursts (0.873; REST 694 of 755, 0.919; RUN2 1160 of 1368, 0.848), the paper's counts exactly, and the REST fraction is above the RUN2 fraction. Timing every session by the end of the Falcon bin gives 1855 inside.",
  deviations=["The hits of sessions 2 and 3 are the detection TTLs of Events.nev read from the raw archives (the preprocessed archive holds Events.nev for session 1 only). In every session the TTLs match the Falcon detections that drove an output pulse one for one (119, 392, 199, 366, 437, 610)."])
setout('fig2a-detections-after-onset', notes="The peak count in 1 ms bins between 20 and 200 ms after onset is 56; the mean count per ms is 0.00 in the 20 ms before onset, 0.00 in the first 20 ms after onset and 0.20 in the 20 ms after offset, below a quarter of the peak (14.00), and below a tenth.")
setout('table2-out-of-burst-rate', measured=[0.241, 1.827, 0.334, 1.046, 2.373, 7.457], notes="TTL hits outside all stored reference bursts number 3, 36, 7, 22, 51 and 150; per minute of epoch all six are within tolerance (0.241, 1.827, 0.334, 1.046, 2.373, 7.457). Session 3 has the highest rate in REST and RUN2, and each RUN2 rate exceeds the REST rate of its session.")
setout('run2-false-positives-moving', notes="Under reading (a), RUN2: 169 of the 208 non-burst false positives (0.812) occurred at speed above 5 cm/s and 855 of 1160 in-burst detections (0.737) below 5 cm/s, both within tolerance. Reading (b), REST and RUN2 pooled, cannot be computed: the preprocessed REST epochs hold one video sample with no position or speed, so no REST hit has a speed, and the value printed under (b) is the RUN2 value.")
setout('fig2bd-detected-bursts-higher-scores', outcome='reproduced',
  notes="Of 3506 bursts, 1632 were detected. Detected bursts have higher medians than ignored ones on all five measures (bias max 0.513 against 0.284, bias max score 3.31 against 1.50, line fit 0.419 against 0.298, |r| 0.451 against 0.271, sequence score 0.682 against 0.052; one-sided Mann-Whitney p 1e-40 to 1e-137). Against 1000 random sets of as many bursts as were detected, drawn from all bursts (i) or within each epoch (ii), the random CDF at the detected median has a lower edge of 0.598 to 0.665 (5-95% band) and 0.591 to 0.656 (99% band), so the detected CDF (0.5) is below both bands for all five measures; under the four other seeds the edges are at least 0.597 and 0.586. The earlier random model, uniform random times as many as hits (iii), selects only 77 to 141 bursts per draw and gives 2 and 1 of 5.",
  deviations=["|r| is the posterior-weighted Pearson correlation between time and position on the bias max arm, the value the Methods' 2000 sampled trajectories estimate; the sequence score shuffles shift whole arms after aligning them at the central end and cutting to the shortest arm. Both are assumptions on details the Methods (Correlation coefficient, Sequence score) do not fix.",
   "Random detections of reference bursts matched to the average online detection rate (Figure 2 legend) are random sets of 1632 bursts drawn without replacement from all 3506 (the main reading) or as many as were detected in each epoch; both give the same outcome."])
setout('replay-fraction', measured=[1338, 0.382, 0.216, 0.482, 0.14],
  notes="Under every reading 1338 bursts have replay (0.382; REST 0.216, RUN2 0.482). The count, the overall and the RUN2 fractions are within tolerance; the REST fraction (0.216 against 0.185 +- 0.0185) and the joint fraction are not. The joint fraction is 0.140 under the main reading (the full burst's bias max lower than that of both halves), 0.381 when lower than that of the half with replay, and 0.135 and 0.194 when the bias max scores are compared (expected 0.258 +- 0.0258). The line fit score never decides the label, so its two readings give identical labels, and arms taken from the deposited content nodes change 5 of 3506 labels (1339 replay bursts, joint 0.143). Over the five seeds the count is 1333 to 1344, REST 0.214 to 0.218, joint 0.136 to 0.141 (same outcome). The paper's labels cannot be compared burst by burst, as the data set holds no labels (the archive listing shows no label file).",
  deviations=["The grid bins of each arm in the stored posteriors are not documented; they are taken as the three blocks between the two runs of near-zero posterior mass (the gaps between arms on the linearised grid). The content nodes of the deposited Falcon environment, run as a variant, give nearly the same labels.",
   "Two details of the split of a long burst are open and each was run both ways: whether the bias max (as the Methods say) or the bias max score (as the claims file says the code compares) of the full burst is compared with that of the halves, and whether it must be lower than that of both halves (the Methods' \"the partial events\") or of the half with replay. The main reading compares the bias max with both halves. Whether the line fit uses the arm's posterior as it is or renormalised per time bin changes no label.",
   "The line fit searches every straight line between two grid points at the first and last time bin (a discrete Radon transform), with a band of 7 grid bins (15 cm) either side."])
setout('table1-replay-per-epoch', measured=[50,14,353,49,97,36,345,34,138,30,355,24],
  notes="6 of 12 values are within tolerance under the main reading and 4, 5 and 6 of 12 under the other split readings, below the 9 for a partial outcome. Replay counts are within tolerance in RUN2 of all sessions and REST of session 3; REST of sessions 1 and 2 has more (50 against 42, 97 against 68). Joint counts in RUN2 are lower (main reading 49, 34, 24 against 85, 77, 62). Over the five seeds 5 or 6 of 12 values are within tolerance (main reading).")
setout('fig4b-sensitivity-specificity', notes="Under the main reading the median sensitivity over the six epochs is 0.707 (range 0.59 to 0.93) and the median specificity 0.701 (0.45 to 0.80); both medians within tolerance and every epoch inside the widened ranges. Comparing the bias max scores with both halves gives the same; comparing with the half with replay only gives a median sensitivity of 0.668 (bias max) or 0.693 (scores), below 0.702, so the outcome depends on that reading. With the labels of the five seeds the median sensitivity is 0.707 to 0.725 and specificity 0.701 to 0.707, all within tolerance.",
  deviations=["The outcome rests on the split rule of the main reading (the full burst's bias max lower than that of both halves), assumed as the one the Methods' wording (\"had a bias max that was lower than that of the partial events\") supports best.",
   "Detection times are the TTLs of all sessions; with the Falcon bin times the medians are 0.707 and 0.700."])
setout('fig4b-for-fdr', notes="FDR exceeds FOR in REST and RUN2 under every reading, and the FDR values are within tolerance under the main reading (median 0.516; REST 0.638, RUN2 0.351, medians over epochs), but the FOR values are higher than the paper's (median 0.151 against 0.11, REST 0.052 against 0.02, RUN2 0.345 against 0.28): 3 of 6 values within tolerance under the main reading, 2 or 3 under the other readings. Over the five seeds the median FOR is 0.148 to 0.152. The direction of the claim (few false negatives at the cost of more false positives, more so in REST) holds; the FOR values do not.")
T3=[0.792,0.734,0.051,0.638,0.526,0.311,0.404, 0.588,0.669,0.390,0.351,0.257,0.258,0.258, 0.723,0.760,0.061,0.649,0.483,0.289,0.374, 0.652,0.799,0.241,0.297,0.451,0.462,0.457, 0.929,0.451,0.052,0.632,0.379,0.316,0.346, 0.690,0.561,0.345,0.400,0.251,0.255,0.253]
setout('table3-performance-per-epoch', measured=T3, notes="25 of 42 values within tolerance under the main reading, 15, 25 and 23 under the other split readings, and 25 to 28 over the five seeds; the criterion needs 34 for a partial outcome. Specificity and FDR mostly agree with Table 3; REST sensitivity of sessions 1 and 2 is lower (0.79 and 0.72 against 0.95 and 0.86) and FOR is higher in every epoch, so informedness and MCC are lower in four epochs.")
setout('fig4b-unbiased-measures-above-chance', notes="Informedness, markedness and MCC are positive in all six epochs under every reading. chi2 = N x MCC^2 exceeds 50 in 3 of 6 epochs (main reading, N the confusion cells; 49.0, 45.0, 76.1, 170.6, 59.0, 46.2) with p from 2.0e-11 to 5.4e-39; the lowest (session 1 RUN2) gives p = 2.0e-11. N as the number of bursts gives a minimum of 44.1, the other split readings minima of 21.2 to 45.0, and the five seeds 44.0 to 48.4. Every epoch is highly significant, but the stated bound chi2 > 50 and p < 2e-12 holds in 3 epochs only.")
setout('fig4cd-detection-latency', measured=[50.7, 59.5], notes="Over the 1632 detected bursts, timed by their TTLs, the median latency is 50.7 ms (5th to 95th percentile 31.4 to 116.2) and the median relative latency 59.5% (21.9 to 89.0), the paper's values. With the Falcon bin times, 49.6 ms and 58.3%. No dependence on the replay labels.")
setout('latency-replay-bursts', measured=[52.7, 53.2], notes="Over the 945 detected replay bursts the median latency is 52.7 ms (30.4 to 123.8) and the median relative latency 53.2% (19.4 to 87.6), under every reading; over the five seeds 52.3 to 52.8 ms and 52.9 to 53.3%.")
setout('latency-long-bursts', measured=[62.0, 43.7], notes="Reading (a), detected bursts longer than 100 ms (853), 62.0 ms (31.4 to 132.5) and 43.7% (18.5 to 85.8); reading (b), detected replay bursts longer than 100 ms (625), 59.2 ms (30.2 to 130.6) and 42.0% (18.2 to 86.3). Both within tolerance, with the absolute median above and the relative median below those of all detected bursts (50.7 ms, 59.5%).")
setout('table2-latency-per-epoch', measured=[51.77,50.85,53.77,67.54,49.77,54.1,57.39,63.81,44.62,50.49,49.95,62.53], notes="Over all detected bursts, timed by their TTLs, the 12 per-epoch medians equal Table 2's to the hundredth. Over true positives only 8 of 12 are within tolerance.")
setout('figs5-thresholds-tradeoff', outcome='reproduced', assumed=True,
  notes="In dataset 2, under the main split reading, 16 of 16 Spearman correlations have the stated sign, but the FDR along the MUA sweep in RUN2 is flat (rho -0.021); under the other three split readings it is 0.009, 0.003 and 0.199, which gives 15 of 16, a partial outcome. Datasets 1 and 3 give 16 and 15 of 16 (dataset 3 RUN2 FDR along the MUA sweep, rho 0.880). The playback reproduces the live detections at the live thresholds nearly one for one (for example 198 of 199 and 365 of 366 in dataset 2), which shows it is the online algorithm. No random draws.",
  deviations=["The playback runs on the Falcon output of the live runs (sink_synch log likelihoods per 10 ms bin), with the RUN1 MUA statistics of the deposited encoding model (mua.npy) and the sharpness window of the configuration (half_integration_window 6). A simulated detection is timed at the end of its N-bin window (Methods, Parameter characterization).",
   "The outcome rests on the replay labels of the main split reading (the full burst's bias max lower than that of both halves), assumed as the one the Methods support best; the FDR correlation that decides it is near zero under every reading."])
setout('table4-rest-suboptimal', measured=[4.75,0.8,0.635,0.234,0.0, 0.5,0.4,0.318,0.067,93.69, 1.5,0.55,0.415,0.041,0.86, 1.75,0.5,0.521,0.064,13.22, 3.75,0.8,0.501,0.155,0.05, 0.25,0.7,0.292,0.039,27.69],
  notes="The optimum MCC exceeds the live MCC in every epoch, but only 7 of 30 values are within tolerance, and the significance pattern of Table 4 fails under every reading of the live MCC and of N. Dataset 1 REST (gain 0.234, two-sided p below 1e-4) and dataset 3 REST (0.155, p 0.003) match their stars; dataset 2 REST does not (gain 0.041, p 0.42), and the dataset 2 RUN2 gain (0.064) is significant one-sided (p 0.045). The measured values are under reading (a) of the live MCC (simulated). The MCC surfaces are flat near their maxima, so the optimal thresholds are poorly determined. No random draws.")
O['table4-rest-suboptimal']['deviations']=["The replay labels differ from the paper's (replay-fraction), which shifts the MCC surface; the live MCC here (0.404, 0.258, 0.374, 0.457, 0.346, 0.253) is lower than Table 3's in five epochs."]
setout('table4-run2-lower-mua', notes="In all three RUN2 epochs the optimal MUA threshold is below 3 (0.5, 1.75, 0.25 SD) and the out-of-burst rate at the optimum is 51.3, 12.6 and 3.7 times the live rate (both readings of the live rate give the same, 1.83, 1.05, 7.46 per min), but the optimal sharpness threshold is within one grid step of 0.65 only in session 3 (0.4, 0.5, 0.7). In session 2, seven grid points are within 0.01 of the best MCC, with sharpness 0.5 to 0.55.")
setout('figs5-3-window-tradeoff', notes="Dataset 2, bins of 10 and 20 ms, N 1 to 6. Under reading (a), live thresholds, the Spearman correlation of window length with MCC is 0.334 in REST and 0.035 in RUN2, and with median relative latency 0.963 and 0.974, all positive. With the SD of the MUA threshold scaled to 20 ms bins (the RUN1 rate SD in 20 ms bins over that in 10 ms bins, 0.912), the MCC correlations are the same and the latency ones 0.974 and 0.974. The MCC correlation is weak: MCC rises up to windows of 40 to 60 ms and falls after (REST 0.145 at 10 ms, 0.533 at 50 ms, 0.209 at 120 ms). Under reading (b), thresholds optimised per point, it is -0.025 in REST and 0.032 in RUN2.",
  deviations=["20 ms bins are made by summing the log likelihoods of two consecutive 10 ms Falcon bins (the clusterless likelihood of a bin is the product over its parts), as the saved posteriors are of 10 ms bins.",
   "For 20 ms bins the MUA threshold is in SDs of the RUN1 MUA of mua.npy as for 10 ms bins, and, as a variant, that SD scaled by the ratio of the RUN1 rate SD in 20 ms to 10 ms bins (from all preprocessed RUN1 spikes); both give the same outcome."])
SUBNB='subsampling_ciliberti_2018.ipynb'
common_dev=["The encoding model is this attempt's uncompressed decoder built from all RUN1 run data of dataset 2, decoding REST and RUN2 in 10 ms bins, one log likelihood per tetrode summed over each subset; the paper's online models were compressed and decoded by Falcon, whose saved output holds only the sum over all tetrodes.",
 "The MUA threshold of a subset is in SDs of that subset's RUN1 MUA rate in 10 ms bins (all of RUN1, preprocessed spikes); the paper does not say how the threshold was scaled for subsets. The replay labels are those of the main reading of replay-fraction.",
 "The grid is scored by a compiled function (hc19.grid_confusion), which gives the same counts as hc19.playback followed by hc19.score_epoch at all 286 grid points checked."]
setout('fig6a-tetrodes-improve-detection', outcome='partially_reproduced', blocked_by=None, notebook=SUBNB, output='claim:fig6a-tetrodes-improve-detection', assumed=True,
  notes="Dataset 2, 579 subsets per seed, thresholds optimised for MCC over the full 49 x 21 grid of figs5-thresholds-tradeoff. In both epochs the median MCC and the median content accuracy per size rise with size (Spearman 1.0 and 0.977 in REST, 0.982 and 0.991 in RUN2; median MCC 0.261 to 0.529 in REST, 0.244 to 0.475 in RUN2), and the median MCC at 14 tetrodes is above that at 13 (0.529 against 0.516; 0.475 against 0.472). But the rise from 10 to 14 tetrodes is smaller than from 1 to 10 (REST 0.052 against 0.216, RUN2 0.020 against 0.211), so the last condition fails; the same under the seed plus 1000 to 4000 (REST 0.041 to 0.047 against 0.222 to 0.228).",
  deviations=common_dev, seed_sensitive=None)
setout('fig6a-latency-and-nonburst', outcome='reproduced', blocked_by=None, notebook=SUBNB, output='claim:fig6a-latency-and-nonburst', assumed=True,
  notes="The median relative latency per size falls with size (Spearman -0.977 in REST, 62.6 to 55.3%; -0.701 in RUN2, 61.7 to 60.4%; over the five seeds -0.925 to -0.977 and -0.644 to -0.745). The median REST non-burst rate per size is at most 1.62 per min, below 2.37, and the RUN2 rate has a far larger spread across subsets (interquartile range 17.5 per min against 0.19 in REST), under all five seeds. Single REST subsets exceed 2.37 per min (up to 18.2), so the outcome rests on reading the bound on the median per size.",
  deviations=common_dev+["\"Stays below 2.37 per min at every size\" is read as the median rate per size, as Figure 6a plots medians per size; with every single subset it fails."])
setout('figs6-1-sensitivity-drives-mcc', outcome='reproduced', blocked_by=None, notebook=SUBNB, output='claim:figs6-1-sensitivity-drives-mcc', assumed=True,
  notes="The median sensitivity per size rises with size (Spearman 0.881 in REST, 0.560 in RUN2) and the median FDR and FOR fall (REST -0.947 and -0.908, RUN2 -0.903 and -0.679). From 1 to 14 tetrodes the median sensitivity changes by 0.168 in REST and 0.108 in RUN2 and the false-positive rate by -0.035 and -0.106, so the change in sensitivity is the larger, in RUN2 by a small margin. The criterion holds under all five seeds.",
  deviations=common_dev)
setout('fig6bc-run-decoding-weak-predictor', outcome='partially_reproduced', blocked_by=None, notebook=SUBNB, output='claim:fig6bc-run-decoding-weak-predictor', assumed=True,
  notes="RUN1 2-fold cross-validated decoding (halves in time) per subset: the median in-arm error falls by 11.35 cm from 1 to 4 tetrodes (20.54 to 9.19 cm) and by 2.51 cm from 4 to 14 (to 6.68 cm), as the claim says. But the Pearson correlation between the run decoding error and the MCC across the 579 subsets is -0.670 in REST and -0.625 in RUN2, beyond |r| < 0.5, under the claim's seed and the four others (-0.643 to -0.673 and -0.620 to -0.630); run decoding and detection are related more strongly than the claim says.",
  deviations=common_dev)
yaml.safe_dump  # noqa
import pickle, os
pickle.dump(A, open(os.environ['TMPDIR']+'/A.pkl','wb'))
print('ok')
PYEOF
python3 $TMPDIR/rec.py
```

```
ok
```

**Agent calls Bash**

```bash
cd  ls schemas 2>/dev/null | head; grep -rn "verifications" schemas/*.json 2>/dev/null | head -3; python3 - <<'EOF'
import json,glob
for f in glob.glob('schemas/*attempt*'):
    s=json.load(open(f))
    def find(d,path=''):
        if isinstance(d,dict):
            for k,v in d.items():
                if k=='verifications': print(f, json.dumps(v)[:2500])
                find(v,path+'/'+k)
    find(s)
EOF
```

```
attempt.schema.json
claims.schema.json
entry.schema.json
paper-match.schema.json
record.schema.json
schemas/attempt.schema.json:400:    "verifications": {
schemas/attempt.schema.json {"type": "array", "items": {"type": "object", "additionalProperties": false, "required": ["date", "kind", "by", "results"], "properties": {"date": {"type": "string", "format": "date"}, "kind": {"enum": ["agent", "person", "paper_author"]}, "by": {"type": "string"}, "results": {"type": "array", "items": {"type": "object", "additionalProperties": false, "required": ["claim", "agrees"], "properties": {"claim": {"type": "string"}, "agrees": {"type": "boolean"}, "reason": {"description": "The verifier's reason, in its own words.", "type": "string"}, "response": {"description": "What the author changed or replied, kept apart from the verifier's reason.", "type": "string"}, "outcome": {"description": "The outcome the verifier would give.", "enum": ["reproduced", "partially_reproduced", "not_reproduced", "blocked"]}}}}, "reviewed": {"description": "What was reviewed, e.g. a commit, when the attempt changed afterwards.", "type": "string"}, "findings": {"description": "From protocol pilot-18, in round 2: what the verifier said of each finding the record rates `critical` (docs/protocol.md, the attempt record).", "type": "array", "items": {"type": "object", "additionalProperties": false, "required": ["finding", "agrees"], "properties": {"finding": {"description": "The finding's number in this record's `findings`, from 1.", "type": "integer", "minimum": 1}, "agrees": {"description": "Whether the verifier agreed that the outputs show the finding and that it is critical.", "type": "boolean"}, "severity": {"description": "The severity the verifier would give, where it differs.", "enum": ["critical", "major", "minor", "none"]}, "reason": {"description": "The verifier's reason, in its own words.", "type": "string"}, "response": {"description": "What the author changed or replied.", "type": "string"}}}}}}
```

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/rec2.py <<'PYEOF'
import yaml, pickle, os
A=pickle.load(open(os.environ['TMPDIR']+'/A.pkl','rb'))
O={o['claim']:o for o in A['outcomes']}
O['table1-bursts-per-epoch']['notes']="With the rate over the recorded time (the span of the preprocessed files, over which the bursts were detected), 18 of 18 values are within tolerance for the recomputed bursts (750-sample span) and for the stored ones, and the RUN2 rate exceeds the REST rate in every session (0.562 against 0.394, 0.616 against 0.427, 0.582 against 0.379 Hz). With the rate over the epochs of info.yaml, read from the raw archives, 15 of 18 are, as the REST rates are lower (0.154, 0.319, 0.337 Hz): the info.yaml sleep epochs are longer than the preprocessed REST epochs (session 1 from 5988 s against 7035 s)."
O['table1-bursts-per-epoch']['deviations']=["The criterion's two readings of the epoch duration are both run: the epochs field of info.yaml (from the raw archives, read up to that file) and the recorded time of the preprocessed files (HDF5 general/start_time and stop_time). The outcome rests on the second."]
O['figs6-2-mua-sharpness-separation']['notes']=O['figs6-2-mua-sharpness-separation']['notes'].replace("(other seeds not run)", "(other seeds not run here; the subsampling notebook draws the subsets of the Figure 6 claims under five seeds)")
F=A['findings']
F[4]['statement']="Question for the authors. For long bursts, is the event split when the full event's bias max is lower than that of both partial events, or than that of the partial event with replay content, and is the bias max itself compared (as the Methods say) or its score (as the code does, per the claims file)? The Methods (Offline detection, last paragraph) say \"had a bias max that was lower than that of the partial events\". The four readings give 0.140, 0.381, 0.135 and 0.194 of replay bursts as joint (paper 0.258) and median sensitivities of 0.707, 0.668, 0.707 and 0.693 (fig4b-sensitivity-specificity and figs5-thresholds-tradeoff rest on the first). Is the line fit score computed on the arm's posterior as it is or renormalised per time bin (no label changes here)?"
F[5]['statement']=F[5]['statement'].replace("With the arms\ntaken","With the arms taken")
F.append({"kind":"data_missing","severity":"minor","statement":"Events.nev, which holds the detection TTLs of the closed loop, is in PreprocessedDatasets.tar.gz for session 1 only. For sessions 2 and 3 it is only inside the raw Neuralynx archives (14.2 and 12.5 GB), as member 118 of each, so a user needs about 17 min of streaming to read the hits of those sessions. The info.yaml files with the epochs are likewise only in the raw archives."})
V={"date":"2026-12-14","kind":"agent","by":"Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebooks)",
 "reviewed":"Round 1. The executed notebooks reproduce_ciliberti_2018.ipynb and decoding_ciliberti_2018.ipynb with the conclusion cells and the summary removed, the helper module hc19.py and the claims file, with the paper's full text. The verifier ran synthetic checks of detect_bursts, line_fit, bias_measures, classify_burst, metrics and playback, and read the archive's file list. It had no attempt record. Its report is transcripts/ciliberti-2018/verifier-1-report.md.",
 "results":[]}
R=V["results"]
def r(claim, agrees, outcome, reason, response): R.append({"claim":claim,"agrees":agrees,"outcome":outcome,"reason":reason,"response":response})
r('fig1c-compression-run-decoding', True, 'blocked', "The compressed KDE was not implemented. The data needed (RUN1 spikes and position) are in PreprocessedDatasets, so the claim is testable. (Problem 6) Blocked for run time or unimplemented code, not for missing data.",
  "Kept blocked as other. A reimplementation of the compressed kernel density estimator was not started in this revision either; the time went to the Figure 6 claims, which the verifier showed could be run. The notes now say the inputs are in the data set, with a compressed model of one level in each Falcon archive.")
r('fig1d-compression-map-changes', True, 'blocked', "Same as fig1c. The stored posteriors and bursts are present.", "Kept blocked as other, for the same reason as fig1c-compression-run-decoding.")
r('fig1e-added-latency', False, 'partially_reproduced', "Cell 66: median 1.125 ms and 95th percentile 2.156 ms are within tolerance, but only for session 1 (511 detections). The criterion pools all three sessions; Events.nev for sessions 2 and 3 is said to be only in the 13-15 GB raw tars. (Problem 3; C) A printed member list of that tar per session and epoch would settle it.",
  "Events.nev of sessions 2 and 3 is now read from the raw archives (streamed up to it, member 118 of each), and a new sanity cell lists every member of PreprocessedDatasets.tar.gz (Events.nev only for session 1). Pooled over the 2123 detections of the three sessions the median is 1.000 ms (within tolerance) and the 95th percentile 1.750 ms (below 2.2 - 0.22), with 0.985 within 2.2 ms. Outcome changed to partially_reproduced, still resting on the assumption about the Falcon time stamp.")
r('figs1-2-stress-test-scaling', True, 'blocked', "The archive listing (filelist.txt, S3) has only 3 raw tars, 3 video tars, 3 falcon_files tars, PreprocessedDatasets and docs. There are no stress-test files at the top level. (C) Whether any falcon_files tar holds stress-test output; a printed member list of the three falcon tars would settle it.",
  "The new sanity cell prints the folders of every member of the three Falcon archives (config_files, encodingmodel_precomputations, log, output runs of the rat's sessions) and finds no member whose name holds 'stress', 'test' or 'board'. Outcome unchanged.")
r('figs1-3-run1-decoding', True, 'reproduced', "Decoding cell 6: median error 6.2-7.7 cm in RUN1 under both splits and both error readings, and 6.4-7.9 cm in RUN2, all below 10 cm.", "No change.")
r('figs1-4-few-laps', True, 'not_reproduced', "Decoding cell 8: with at most 5 laps per arm, the best RUN2 in-arm error is 12.08, 15.05 and 12.59 cm, all above 10 cm.", "No change.")
r('reference-burst-counts', True, 'reproduced', "Cell 18, span of 750 bins: 3463 / 1319 / 2144, all within tolerance.", "No change.")
r('reference-burst-durations', True, 'reproduced', "Cell 21, span of 750 bins: 9 of 9 within tolerance.", "No change.")
r('table1-bursts-per-epoch', True, 'reproduced', "Cell 23: 18 of 18, and the RUN2 rate is above the REST rate in every session. (Problem 10, does not affect a conclusion) Burst rates use HDF5 start and stop times, not the info.yaml epochs the criterion names. Stored and recomputed counts agree anyway.",
  "info.yaml of each session is now read from the raw archives and the rates are computed over its epochs as well: 15 of 18 within tolerance, as the info.yaml sleep epochs are longer than the preprocessed REST epochs. The outcome rests on the criterion's other reading, the recorded time (18 of 18); the deviation says so.")
r('run2-bursts-at-reward', False, 'partially_reproduced', "Cell 26: 0.676 of bursts with known position, but only 0.374 of all bursts. Position is unknown for 975 of 2185 bursts, so the denominator decides the outcome. (Problem 4) Whether those bursts happen at the reward platforms (last known arm position, speed) was not examined.",
  "Added the analysis asked for: the tracked positions just before and after each gap place 59 to 75% of the unknown bursts at the central platform and 24 to 37% at a distal one; counting the 267 at a distal platform with a gap speed below 5 cm/s gives 0.497 of all RUN2 bursts. Outcome changed to partially_reproduced.")
r('online-hits-in-bursts', True, 'reproduced', "Cell 29: 2123 hits, 0.874 inside; REST 755 / 0.921; RUN2 1368 / 0.848. (Problem 8, does not affect a conclusion) Sessions 2 and 3 use the Falcon bin end, not the TTL (about 1.1 ms earlier).",
  "Hits are now the TTLs of Events.nev in all sessions (sessions 2 and 3 from the raw archives); 1854 of 2123 are inside bursts (0.873; REST 694, 0.919; RUN2 1160, 0.848), the paper's counts exactly. The Falcon times are a variant. Outcome unchanged.")
r('fig2a-detections-after-onset', True, 'reproduced', "Cell 31: 0.00, 0.00 and 0.15 per ms, against a quarter of the peak of 13.25.", "No change of outcome; with TTL times in all sessions the values are 0.00, 0.00 and 0.20 against 14.00.")
r('table2-out-of-burst-rate', True, 'reproduced', "Cell 34: 6 of 6 within tolerance, session 3 highest, RUN2 above REST in each session.", "No change of outcome; with TTL times the session 3 REST rate is 2.373 per min.")
r('run2-false-positives-moving', True, 'reproduced', "Cell 36: 0.812 and 0.737 (reading a). (Problem 9, does not affect a conclusion) The reading (b) value printed (0.737) is RUN2 alone, because REST has no speed (cell 13). The label is misleading.",
  "The printed line now says that REST has no speed, so the value under (b) is the RUN2 value and reading (b) cannot be computed. Outcome unchanged.")
r('fig2bd-detected-bursts-higher-scores', True, 'partially_reproduced', "Cell 42: the detected median is above the ignored median for all 5 measures. The random-band test fails for 3 of 5 (5-95% band) and 5 of 5 (99% band), but the random model misreads the paper. (Problem 1) The legend says \"randomized detections of reference bursts (matched to the average online detection rate)\". The notebook draws as many uniform random times as there are hits across the whole epoch; only about 100 bursts are selected per draw, weighted by duration, instead of about 47% of bursts (1632 of 3506). The band is too wide and its centre is shifted, so the failed band test does not stand.",
  "The random model now draws random sets of as many bursts as were detected (1632), from all bursts (main reading) or within each epoch; the uniform-time model is kept as a variant (77 to 141 bursts per draw). Under both new models the detected CDF lies below the 5-95% and 99% bands for all five measures under all five seeds. Outcome changed to reproduced.")
r('replay-fraction', False, 'not_reproduced', "Cell 38: 3 of 5 in every reading. REST is 0.216 against 0.185 +- 0.0185, and the joint fraction is 0.135-0.194 against 0.258. (Problem 2) The paper's split reading (raw bias max) was never run; it bears directly on the failing joint fraction. (Problem 7) The replay labels differ from Table 1 in REST; possible contributors are arm_slices_offline taking kernel-tail bins into the arms, and the line fit being inert.",
  "The split rule is now run four ways, comparing the bias max (the Methods, now the main reading) or its score (the code), with both halves or the half with replay: joint fractions 0.140, 0.381, 0.135 and 0.194, none within tolerance. Arms taken from the deposited content nodes change 5 of 3506 labels, so the arm bins do not explain the REST excess. The outcome is kept as partially_reproduced: the count and the overall and RUN2 fractions are within tolerance, and the criterion gives no rule for a partial outcome, so the protocol's general one (holds only in part) is applied. The disagreement is recorded.")
r('table1-replay-per-epoch', True, 'not_reproduced', "Cell 40: 5-6 of 12 (9 needed).", "No change of outcome; 6 of 12 under the new main reading, 4 to 6 under the others.")
r('fig4b-sensitivity-specificity', True, 'reproduced', "Cell 47, main reading: median sensitivity 0.707 against a lower bound of 0.702; specificity 0.701; ranges inside. It fails under the replay_half reading (0.693). The five seeds give 0.707-0.725. (Problem 2) The paper's reading of the split rule was never run.",
  "The bias max comparison is now run: with both halves it gives the same 0.707 and 0.701, with the half with replay 0.668. The outcome is unchanged and still rests on the split rule of the main reading, which the Methods' wording supports best.")
r('fig4b-for-fdr', False, 'not_reproduced', "Cell 49: 3 of 6 under every reading. Median FOR is 0.151 against 0.11, and REST FOR is about 0.05 against 0.02.",
  "Kept as partially_reproduced: FDR exceeds FOR in both epoch types and the three FDR values are within tolerance, while the FOR values are not; the criterion gives no rule for a partial outcome, so the protocol's general one is applied. The new split readings give 2 or 3 of 6. The disagreement is recorded.")
r('table3-performance-per-epoch', True, 'not_reproduced', "Cell 51: 23-25 of 42 (seeds give up to 28); 34 needed.", "No change of outcome; 25 of 42 under the new main reading, 15 to 25 under the others.")
r('fig4b-unbiased-measures-above-chance', False, 'not_reproduced', "Cell 53: all measures are positive (the paper's chance level is 0, a random classifier), but the minimum chi2 is 45.0 (seeds 44-48), below 50, in 3 epochs under every reading.",
  "Kept as partially_reproduced: the measures are positive and every epoch is significant (p at most 2.0e-11), but the stated bound chi2 > 50 and p < 2e-12 holds in 3 of 6 epochs; the criterion gives no rule for a partial outcome, so the protocol's general one is applied. The disagreement is recorded.")
r('content-accuracy', True, 'reproduced', "Cell 55, reading (a): median 0.922, REST 0.895, RUN2 0.975, all epochs >= 0.769.", "No change.")
r('table2-content-accuracy-per-epoch', True, 'reproduced', "Cell 57: 6 of 6.", "No change.")
r('fig4cd-detection-latency', True, 'reproduced', "Cell 61: 49.9 ms and 58.5%.", "No change of outcome; with TTL times in all sessions the values are 50.7 ms and 59.5%, the paper's.")
r('latency-replay-bursts', True, 'reproduced', "Cell 62: 51.8 ms and 52.0%.", "No change of outcome; with TTL times 52.7 ms and 53.2%.")
r('latency-long-bursts', True, 'reproduced', "Cell 63: 60.9 ms / 43.2% for reading (a) and 58.3 ms / 41.4% for reading (b); the ordering condition is met.", "No change of outcome; with TTL times 62.0 ms / 43.7% and 59.2 ms / 42.0%.")
r('table2-latency-per-epoch', True, 'reproduced', "Cell 64, all detected bursts: 12 of 12. Session 1 matches the table to 0.01 ms. (Problem 8) Latencies for sessions 2 and 3 sit about 1 ms low, which stays within tolerance.",
  "With TTL times in all sessions the 12 medians equal Table 2's to the hundredth. Outcome unchanged.")
r('figs5-thresholds-tradeoff', True, 'partially_reproduced', "Cell 73: dataset 2 gives 15 of 16. The RUN2 FDR against theta_mua has rho = 0.003.",
  "Changed to reproduced, resting on an assumption. Under the new main split reading (bias max compared with both halves) the RUN2 FDR correlation along the MUA sweep is -0.021, so 16 of 16 have the stated sign; under the other three split readings it is 0.009, 0.003 and 0.199 (15 of 16). The notebook prints all four, and the notes say the deciding correlation is near zero.")
r('table4-rest-suboptimal', True, 'not_reproduced', "Cell 75: 7 of 30 within tolerance. The significance pattern fails under all four readings (dataset 2 REST gain 0.041, p = 0.21).", "No change.")
r('table4-run2-lower-mua', False, 'not_reproduced', "Cell 77: the optimal theta_sharp is 0.40 / 0.50 / 0.70, so only session 3 is within 0.05 of 0.65.",
  "Kept as partially_reproduced: the optimal MUA threshold is below 3 and the out-of-burst rate at least three times the live one in all three epochs, while the sharpness condition holds in one; the criterion gives no rule for a partial outcome, so the protocol's general one is applied. The disagreement is recorded.")
r('figs5-accuracy-latency-unaffected', True, 'not_reproduced', "Cell 79: relative latency deviates by more than 10% in both dataset 2 epochs under both readings.", "No change.")
r('figs5-3-window-tradeoff', False, 'partially_reproduced', "Cell 81: the latency part is robust (rho 0.95-0.97). The MCC part passes only at live thresholds (REST rho 0.334, RUN2 0.035) and fails at best thresholds (REST -0.025). (Problem 5) theta_mua is scaled by the mean and SD of the 10 ms RUN1 MUA even for 20 ms bins, where the rate SD is smaller. The live-threshold reading therefore uses a different effective threshold. The weak RUN2 rho of 0.035 could change sign.",
  "Added the variant with the SD scaled to 20 ms bins (ratio 0.912 of the RUN1 rate SDs): the MCC correlations stay 0.334 and 0.035 and the latency ones are 0.974 and 0.974. The outcome is kept as reproduced, as the criterion requires positive correlations under one reading and reading (a) gives them under both scalings; the notes say the MCC correlation is weak. The disagreement is recorded.")
for c in ('fig6a-tetrodes-improve-detection','fig6a-latency-and-nonburst','figs6-1-sensitivity-drives-mcc','fig6bc-run-decoding-weak-predictor'):
    reason = "Blocked by run time only. The data are present: decoding cell 10 already builds per-tetrode likelihoods for dataset 2 REST and RUN2 over the 579 subsets. (Problem 6) The playback grid takes about 4.7 s per epoch (cell 71), so a coarser grid or fewer subsets would have fit the time limit." if c=='fig6a-tetrodes-improve-detection' else ("Same as fig6a-tetrodes-improve-detection; the RUN1 decoder per subset is also available." if c=='fig6bc-run-decoding-weak-predictor' else "Same as fig6a-tetrodes-improve-detection.")
    newo = {'fig6a-tetrodes-improve-detection':'partially_reproduced','fig6a-latency-and-nonburst':'reproduced (resting on an assumption)','figs6-1-sensitivity-drives-mcc':'reproduced','fig6bc-run-decoding-weak-predictor':'partially_reproduced'}[c]
    r(c, True, 'blocked', reason, f"Now tested in a new notebook, subsampling_ciliberti_2018.ipynb, on the full threshold grid of the criterion: the grid is scored by a compiled function (numba), checked against the playback and scoring functions, which takes about 20 ms per subset and epoch. All 579 subsets per seed, under five seeds. Outcome {newo}.")
r('figs6-2-mua-sharpness-separation', True, 'reproduced', "Decoding cell 10, both epochs: SD rho about -0.95; all Hellinger distances and sharpness rise with size (rho >= 0.99).", "No change.")
A['verifications']=[V]
# dump with folded long strings
class D(yaml.SafeDumper): pass
def str_rep(dumper, data):
    if len(data) > 90 or '\n' in data:
        return dumper.represent_scalar('tag:yaml.org,2002:str', data, style='>')
    return dumper.represent_scalar('tag:yaml.org,2002:str', data)
D.add_representer(str, str_rep)
out = yaml.dump(A, Dumper=D, sort_keys=False, width=100, allow_unicode=True)
open('attempts/ciliberti-2018-01.yaml','w').write(out)
print('written')
PYEOF
python3 $TMPDIR/rec2.py && python3 -c "
import yaml; A=yaml.safe_load(open('attempts/ciliberti-2018-01.yaml')); print(len(A['outcomes']), len(A['verifications'][0]['results']))
from collections import Counter; print(Counter(o['outcome'] for o in A['outcomes']))" && python tools/entry.py check entries/ciliberti-2018 2>&1 | grep -v Warning | tail -8; date -u
```

```
written
37 37
Counter({'reproduced': 21, 'partially_reproduced': 8, 'not_reproduced': 5, 'blocked': 3})
0 error(s)
Mon Dec 14 22:52:26 UTC 2026
```

**Agent calls Bash**

```bash
cd  grep -n "—\|rather" attempts/ciliberti-2018-01.yaml entries/ciliberti-2018/README.md | head; grep -c "–" attempts/ciliberti-2018-01.yaml; sed -n 1,40p attempts/ciliberti-2018-01.yaml; grep -n "notebook: subsampling" attempts/ciliberti-2018-01.yaml | head -2
```

```
0
schema_version: 3
id: ciliberti-2018-01
datasets:
- archive: crcns
  id: hc-19
  version: unversioned
  doi: 10.6080/K0PN93T4
  relation: primary
paper: doi:10.7554/elife.36275
date: 2026-12-14
entry: ciliberti-2018
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-5
    protocol: pilot-20
[... 23 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/ciliberti-2018; grep -c "—" *.ipynb hc19.py README.md; grep -n "rather" *.ipynb hc19.py README.md | head; date -u
```

```
decoding_ciliberti_2018.ipynb:0
reproduce_ciliberti_2018.ipynb:0
subsampling_ciliberti_2018.ipynb:0
hc19.py:0
README.md:0
Mon Dec 14 22:52:34 UTC 2026
```

**Agent calls Bash**

```bash
cd  date -u; python tools/entry.py all entries/ciliberti-2018 2>&1 | grep -v Warning | tail -6; date -u
```

```
Mon Dec 14 22:52:39 UTC 2026
Installed kernelspec registry-ciliberti-2018 in executed/ciliberti-2018/.venv/share/jupyter/kernels/registry-ciliberti-2018
0 error(s)
pass  reproduce_ciliberti_2018.ipynb  (1356 s)
pass  decoding_ciliberti_2018.ipynb  (982 s)
pass  subsampling_ciliberti_2018.ipynb  (718 s)
Mon Dec 14 23:43:48 UTC 2026
```

**Agent**

Verify the outputs are unchanged and build the handover.

**Agent calls Bash**

```bash
cd  python3 - <<'EOF' > $TMPDIR/exec_out2.txt
import json
for p in ['reproduce_ciliberti_2018.ipynb','subsampling_ciliberti_2018.ipynb','decoding_ciliberti_2018.ipynb']:
    nb=json.load(open('executed/ciliberti-2018/'+p))
    for i,c in enumerate(nb['cells']):
        if c['cell_type']!='code': continue
        print(f"===== {p} {i} {c['metadata'].get('tags')}")
        for o in c.get('outputs',[]):
            t=o.get('text') or o.get('data',{}).get('text/plain','')
            print(''.join(t) if isinstance(t,list) else t)
EOF
diff <(grep -v "streamed\|evaluated in\|run time\|^[0-9]* s$\|decoded per tetrode\|decoding done\|labelled\|in [0-9]* s\|thresholds in 6 epochs" $TMPDIR/exec_out.txt) <(grep -v "streamed\|evaluated in\|run time\|^[0-9]* s$\|decoded per tetrode\|decoding done\|labelled\|in [0-9]* s\|thresholds in 6 epochs" $TMPDIR/exec_out2.txt) | head -20; grep -c "Error\|Traceback" $TMPDIR/exec_out2.txt; python tools/entry.py handover entries/ciliberti-2018 2>&1 | tail -3; python tools/entry.py check entries/ciliberti-2018 2>&1 | grep -v Warn | tail -2; git status --short; date -u
```

```
4c4
< /tmp/claude-1001/ipykernel_82/2381248682.py:11: RuntimeWarning: All-NaN slice encountered
---
> /tmp/claude-1001/ipykernel_52/2381248682.py:11: RuntimeWarning: All-NaN slice encountered
126c126
< /tmp/claude-1001/ipykernel_82/4252315142.py:12: RuntimeWarning: All-NaN slice encountered
---
> /tmp/claude-1001/ipykernel_52/4252315142.py:12: RuntimeWarning: All-NaN slice encountered
128c128
< /tmp/claude-1001/ipykernel_82/4252315142.py:13: RuntimeWarning: All-NaN slice encountered
---
> /tmp/claude-1001/ipykernel_52/4252315142.py:13: RuntimeWarning: All-NaN slice encountered
322c322
< /tmp/claude-1001/ipykernel_82/475561155.py:15: RuntimeWarning: invalid value encountered in scalar divide
---
> /tmp/claude-1001/ipykernel_52/475561155.py:15: RuntimeWarning: invalid value encountered in scalar divide
880d879
< 
0
wrote executed/ciliberti-2018/handover
[... 22 more lines not kept]
```

**Agent calls Bash**

```bash
cd  ls -la .bashrc .profile .gitconfig .mcp.json .ripgreprc .zshrc .zprofile .bash_profile; ls -la .idea .vscode scripts | head
```

```
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 14 20:34 .bash_profile
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 14 20:34 .bashrc
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 14 20:34 .gitconfig
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 14 20:34 .mcp.json
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 14 20:34 .profile
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 14 20:34 .ripgreprc
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 14 20:34 .zprofile
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 14 20:34 .zshrc
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 14 20:34 .idea
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 14 20:34 .vscode
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 14 20:34 scripts
```

**Agent**

I've revised the attempt for every point in the round-1 report, re-ran the entry and recorded round 1 under `verifications`. `python tools/entry.py all` passes all three notebooks: about 23, 16 and 12 minutes. `check` reports 0 errors and the handover is built. Nothing is committed.

The record now has 21 reproduced, 8 partially reproduced, 5 not reproduced and 3 blocked, out of 37 claims.

**Outcomes that changed**
- **fig1e-added-latency**: reproduced → partially reproduced. I now read Events.nev for sessions 2 and 3 from the raw archives, streaming each up to that file (about 17 min). Pooled over all 2123 detections, the median is 1.000 ms, which is within tolerance. The 95th percentile is 1.750 ms, below the tolerance. 98.5% of detections are within 2.2 ms.
- **run2-bursts-at-reward**: reproduced → partially reproduced. I placed the 975 bursts with no position using the tracked positions just before and after them. Most are at the central platform, and only 0.497 of all RUN2 bursts are at a reward platform.
- **fig2bd-detected-bursts-higher-scores**: partially reproduced → reproduced. The random model now draws as many bursts as were detected (1632), pooled or per epoch. Under both, all five measures fall below both bands under all five seeds.
- **figs5-thresholds-tradeoff**: partially reproduced → reproduced, resting on an assumption. Under the new main split reading, 16 of 16 correlations have the stated sign. The deciding one, FDR along the MUA sweep in RUN2, is essentially flat (rho -0.021), and the other three readings give 15 of 16.
- **Four Figure 6 claims**: blocked → tested in a new notebook, `subsampling_ciliberti_2018.ipynb`. It covers 579 subsets under five seeds on the full threshold grid. I added numba to the requirements to score the grid fast, and checked it against the existing playback at 286 grid points with no differences.
  - fig6a-tetrodes-improve-detection: partially reproduced. The rise from 10 to 14 tetrodes is smaller than from 1 to 10.
  - fig6a-latency-and-nonburst: reproduced, resting on reading the REST bound as the median per size.
  - figs6-1-sensitivity-drives-mcc: reproduced.
  - fig6bc-run-decoding-weak-predictor: partially reproduced. The correlation between run decoding error and MCC is about -0.65, not below 0.5 as the criterion requires.

**Other fixes and additions**
- **Detection times**: hits are now the TTLs in all sessions. This gives exactly 1854 hits inside bursts and Table 2's latencies to the hundredth.
- **Split rule**: it now compares the bias max itself, as the Methods say. Comparing the score, as the code does, is a variant. Joint fractions under the four readings are 0.140, 0.381, 0.135 and 0.194, none near 0.258.
- **Arm bins**: arms taken from the deposited content nodes change only 5 of 3506 labels, so they don't explain the label mismatch.
- **Archive listings asked for**: no stress-test files in the Falcon archives, and Events.nev is in the preprocessed archive for session 1 only.
- **Burst rates**: also computed over the `info.yaml` epochs (15 of 18 within tolerance). The outcome rests on the recorded-time reading (18 of 18).
- **figs5-3**: added a variant with the MUA SD scaled for 20 ms bins. The results are unchanged.
- **Corrections**: I fixed the misleading reading (b) label for run2-false-positives-moving and updated the split-rule question to the authors. I added one minor finding: sessions 2 and 3's Events.nev is only in the raw archives.

**Disagreements I kept**
- replay-fraction, fig4b-for-fdr, fig4b-unbiased-measures-above-chance and table4-run2-lower-mua stay partially reproduced; the verifier would give not reproduced. Their criteria have no rule for a partial outcome, so I applied the protocol's general "holds only in part".
- figs5-3-window-tradeoff stays reproduced; the verifier would give partially reproduced. The criterion only asks for positive correlations under one reading, and that holds under both SD scalings, though the MCC correlation is weak.

**Not done**
- **fig1c and fig1d**: still blocked. I didn't reimplement the compressed decoder because the time went to the Figure 6 claims.
- **Questions file**: nothing added, since the verifier reported no place where the claims file misreads the paper.
- **`entry.yaml` runtimes**: they read 25, 46 and 13 minutes against about 23, 16 and 12 in the final run. I left them because editing the file after the run would have made the executed copies stale.

## End of run

91 turns, 175 minutes, $8.90 at API prices, result: success.
