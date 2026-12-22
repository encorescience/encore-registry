# zhong-2026 · author-revise-1 · run 48015661652

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/zhong-2026/verifier-1-report.md; ls entries/zhong-2026 entries/zhong-2026/*; ls paper questions 2>/dev/null | head
```

```
Tue Dec  8 08:04:26 UTC 2026
**Verification report, round 1: Zhong, Katkov & Tsodyks 2026 on DANDI:000207 0.220216.0323**

I counted 13 claims in `zhong-2026.yaml`: 1 link claim and 12 paper claims. No attempt record was in my materials, so the counts below come from the claims file only.

### A. Outcomes

| Claim | My outcome | Reason |
|---|---|---|
| link-zheng-table-s2 | reproduced | Cell 11 matches all 19 table subjects on CBID, age and sex. No file holds more units than the table's all-cells count. |
| methods-subjects-included | partially_reproduced | Under reading (a), cell 17 excludes exactly the four subjects TWH103, TWH109, TWH111 and TWH125, and keeps P64CS and TWH120. But cell 3 finds 19 subjects with encoding data, while the claim expects 18 with tolerance 0. "18 kept, 14 included" only holds after the notebook drops TWH138 because its spikes are on a different clock, which is the notebook's own exclusion. Under the re-selection readings (b), only 5 to 9 subjects are kept. |
| fig3a-dip-after-boundary | blocked (metadata_insufficient) | The archive gives no unit labels and [41] names no units, so reading (1a) cannot be run. Reading (1b) gives 8 to 10 boundary plus event cells, against 76 in [41]. Its shuffle chance rate is 0.02% and 0.25%, against 2.11% and 2.26% in [41] (cell 15), so it is not [41]'s selection. Its results (cell 19: 5 of 128 readings reproduced, the rest mostly partial, lags 75 to 490 ms) also rest on spike arrays that the notebook found unsorted (problem 1). |
| fig3b-individual-subjects | blocked (metadata_insufficient) | Same selection problem as fig3a. Under every (1b) reading, P64CS is excluded, so the named-exception test cannot be run (cell 26, `P64CS_ramp=None`). The rank-matched variant is the author's own and not a reading. Even there, P64CS has a ramp and TWH120 has a dip, the opposite of the paper. |
| fig3c-onset-control | blocked (metadata_insufficient) | The onset selection has the same problem, and onset counts barely 
[... 56 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "^#" docs/protocol.md | head -80; ls attempts 2>/dev/null | grep zhong; find . -path ./node_modules -prune -o -name "*zhong*" -print | grep -v "^./.git" | head -30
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
345:### 2. Check the data against its description
360:### 3. Write the entry
428:### 4. Lock, check and run
440:### 5. Record the attempt
502:### 6. Hand over for verification
540:## Repeat attempts
582:## Local and remote datasets
605:## Verifier
609:### Round 1: without the author's conclusions
634:### Round 2: with the author's conclusions
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 199,540p docs/protocol.md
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

[... 323 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/zhong-2026-01.yaml
```

```
schema_version: 3
id: zhong-2026-01
datasets:
- archive: dandi
  id: "000207"
  version: 0.220216.0323
  doi: 10.48324/dandi.000207/0.220216.0323
  relation: reuses
paper: doi:10.7554/elife.109538
date: 2026-11-10
entry: zhong-2026
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-5
    protocol: pilot-14
  runner:
[... 197 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/zhong-2026; cat entry.yaml README.md; wc -l chunking.py; python -c "
import json;nb=json.load(open('reproduce_zhong_2026.ipynb'))
for i,c in enumerate(nb['cells']):
    s=''.join(c['source']); print(i,c['cell_type'],c.get('metadata',{}).get('tags'),len(s), repr(s[:120]))
"
```

```
schema_version: 1
name: zhong-2026
type: reproduction
title: Boundary neurons and the chunking of working memory (Zhong, Katkov and Tsodyks 2026)
description: Tests the findings of Zhong, Katkov and Tsodyks (2026) that can be tested on dandiset
  000207, the human medial temporal lobe single-neuron recordings of Zheng et al. (2022) that the
  paper reanalyses for its Figure 3. It links the dandiset's subjects to the cell counts of Zheng et
  al., tests the subject exclusion, and runs the boundary-aligned dip and ramp analysis under every
  reading. The simulations, the capacity derivation and the reanalysis of published recall tables do
  not use these data.
license: Apache-2.0
python: "3.13"
notebooks:
- path: reproduce_zhong_2026.ipynb
  title: Reproducing Zhong et al. (2026) Figure 3 from dandiset 000207
  runtime_minutes: 6
helpers:
- chunking.py
related:
- id: dandi:000207/0.220216.0323
[... 76 more lines not kept]
```

**Agent calls Bash**

```bash
cat chunking.py
```

```
"""Loading and measures for testing Zhong, Katkov & Tsodyks (2026) on DANDI:000207.

The paper (eLife reviewed preprint, doi:10.7554/eLife.109538.1) reanalyses the human
medial temporal lobe single-neuron recordings of Zheng et al. 2022 (ref. [41], Nat Neurosci
25:358) for its Figure 3 and Figure S3. Files are streamed from the DANDI archive with
remfile, h5py and pynwb; nothing is written to disk.

Where each parameter comes from:

- VERSION: the version the paper cites (Methods E, "Data analyzed in Fig. 3 is downloaded
  from the DANDI Archive at https://dandiarchive.org/dandiset/000207/0.220216.0323").
- Cut times. The encoding table gives boundary1_time to boundary3_time per clip and the clip
  category stimCategory (0 NB, 1 SB, 2 HB). How they map to cuts is taken from the
  dataset's own example code (rutishauserlab/cogboundary-zheng, commit 60f7ece,
  B01_raster_psth_encoding_BAligned_BSep_NWB.m): for SB clips boundary1 to boundary3 are
  soft boundaries, for HB clips boundary1 is the hard boundary and boundary2, boundary3 are
  soft boundaries within the clip, for NB clips boundary1 is the virtual boundary in the
  middle of the clip; boundaries that do not exist are set to the clip's start time in this
  version (the code prunes them).
- Selection of boundary and onset neurons (claims fig3a-dip-after-boundary reading 1b and
[... 414 more lines not kept]
```

**Agent**

Key issue from the report is unsorted spike times. Let me see the executed outputs.

**Agent calls Bash**

```bash
cd  python -c "
import json;nb=json.load(open('executed/zhong-2026/reproduce_zhong_2026.ipynb'))
for i,c in enumerate(nb['cells']):
    if i in (1,3,5,7,14,16,18,21,22,24,26,29,32,35):
        print('=====',i); print(''.join(c['source']))
        for o in c.get('outputs',[]):
            print('--->', ''.join(o.get('text', o.get('data',{}).get('text/plain','')))[:5000])
"
```

```
<persisted-output>
Output too large (57.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f0d6982f-8c8b-4024-a1ee-43cfd97dd6b4/tool-results/b3igpc27x.txt

Preview (first 2KB):
===== 1
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
import time, resource
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import chunking as C

pd.set_option("display.width", 200)
pd.set_option("display.max_columns", 40)
pd.set_option("display.max_rows", 200)
t_start = time.time()
assets = C.list_assets()
sessions = [C.load_session(a) for a in assets]
print(f"dandiset {C.DANDISET} version {C.VERSION}: {len(assets)} assets, loaded in {time.time() - t_start:.0f} s")
[... 27 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f0d6982f-8c8b-4024-a1ee-43cfd97dd6b4/tool-results/b3igpc27x.txt"
}
```

```
1	===== 1
2	import os
3	os.environ.setdefault("OMP_NUM_THREADS", "1")
4	import time, resource
5	import numpy as np
6	import pandas as pd
7	import matplotlib.pyplot as plt
8	import chunking as C
9	
10	pd.set_option("display.width", 200)
11	pd.set_option("display.max_columns", 40)
12	pd.set_option("display.max_rows", 200)
13	t_start = time.time()
14	assets = C.list_assets()
15	sessions = [C.load_session(a) for a in assets]
16	print(f"dandiset {C.DANDISET} version {C.VERSION}: {len(assets)} assets, loaded in {time.time() - t_start:.0f} s")
17	---> dandiset 000207 version 0.220216.0323: 19 assets, loaded in 16 s
18	
19	===== 3
20	rows = []
[... 600 more lines not kept]
```

**Agent**

First, quantify the unsorted spikes, which the verifier says could undermine everything.

**Agent calls Bash**

```bash
cd entries/zhong-2026 && ls ../../executed/zhong-2026/.venv/bin/python && time ../../executed/zhong-2026/.venv/bin/python -c "
import numpy as np, chunking as C, pickle, os
assets=C.list_assets(); ss=[C.load_session(a) for a in assets]
pickle.dump(ss, open(os.environ['TMPDIR']+'/ss.pkl','wb'))
for s in ss:
    bad=[(u,int((np.diff(x)<0).sum()), float(np.diff(x).min())) for u,x in enumerate(s.spikes) if len(x)>1 and (np.diff(x)<0).any()]
    print(s.patient, len(s.spikes), 'units unsorted', len(bad), bad[:6])
"
```

```
../../executed/zhong-2026/.venv/bin/python
P60CS 43 units unsorted 0 []
P61CS 45 units unsorted 0 []
TWH101 31 units unsorted 0 []
TWH103 35 units unsorted 0 []
TWH109 30 units unsorted 0 []
TWH110 19 units unsorted 0 []
TWH111 34 units unsorted 0 []
TWH113 33 units unsorted 0 []
P62CS 31 units unsorted 0 []
TWH116 27 units unsorted 1 [(8, 3, -0.004118000000005395)]
TWH117 14 units unsorted 0 []
P64CS 28 units unsorted 0 []
P65CS 48 units unsorted 0 []
TWH120 30 units unsorted 0 []
TWH125 31 units unsorted 0 []
TWH126 14 units unsorted 0 []
TWH127 27 units unsorted 0 []
TWH129 29 units unsorted 0 []
TWH138 16 units unsorted 0 []
[... 4 more lines not kept]
```

**Agent**

Only one unit (TWH116 unit 8, 3 inversions of at most 4 ms) is unsorted, so the effect is negligible. Next: the encoding table's timing columns.

**Agent calls Bash**

```bash
cd entries/zhong-2026 && ../../executed/zhong-2026/.venv/bin/python -c "
import numpy as np, chunking as C, h5py, remfile, pynwb, warnings
warnings.simplefilter('ignore')
a=C.list_assets()
for i in (2,13):
    f=h5py.File(remfile.File(C.asset_url(a[i]['asset_id'])),'r'); nwb=pynwb.NWBHDF5IO(file=f,load_namespaces=True).read()
    enc=nwb.intervals['encoding_table']; df=enc.to_dataframe()
    print(nwb.identifier, list(df.columns)); print(df.head(4).T)
    print('units cols', nwb.units.colnames, 'intervals', list(nwb.intervals), 'acq', list(nwb.acquisition))
    for k in nwb.acquisition: 
        x=nwb.acquisition[k]; print(k, type(x).__name__, getattr(x,'description',''))
"
```

```
Exit code 1
/bin/bash: line 1: cd: entries/zhong-2026: No such file or directory
```

**Agent calls Bash**

```bash
../../executed/zhong-2026/.venv/bin/python -c "
import numpy as np, chunking as C, h5py, remfile, pynwb, warnings
warnings.simplefilter('ignore')
a=C.list_assets()
for i in (2,13):
    f=h5py.File(remfile.File(C.asset_url(a[i]['asset_id'])),'r'); nwb=pynwb.NWBHDF5IO(file=f,load_namespaces=True).read()
    enc=nwb.intervals['encoding_table']; df=enc.to_dataframe()
    print(nwb.identifier, list(df.columns)); print(df.head(4).T)
    print('units cols', nwb.units.colnames, 'intervals', list(nwb.intervals), 'acq', list(nwb.acquisition))
    for k in nwb.acquisition: 
        x=nwb.acquisition[k]; print(k, type(x).__name__, getattr(x,'description',''))
"
```

```
TWH101_CBID3 ['start_time', 'stop_time', 'fixcross_time', 'ExperimentID', 'boundary1_time', 'boundary2_time', 'boundary3_time', 'stimCategory', 'Clip_name']
id                        0             1             2            3
start_time         1.084227      9.459706     18.473895    27.663322
stop_time          8.383102     17.442978     26.739881    35.829181
fixcross_time      0.059595      8.399335     17.461662    26.758361
ExperimentID           70.0          70.0          70.0         70.0
boundary1_time     4.818635     13.459706     22.473895    33.192281
boundary2_time     1.084227      9.459706     18.473895    27.663322
boundary3_time     1.084227      9.459706     18.473895    27.663322
stimCategory              1             0             0            1
Clip_name       b'SB_8.mp4'  b'NB_11.mp4'  b'NB_21.mp4'  b'SB_2.mp4'
units cols ('spike_times', 'electrodes') intervals ['encoding_table', 'recognition_table', 'timediscrimination_table'] acq ['events', 'experiment_ids']
events TimeSeries The events coorespond to the TTL markers for each trial. For the encoding trials, the TTL markers are the following: 61 = start of the experiment, 1 = stimulus ON, 2 = stimulus OFF, 11 = Fix Cross, 3 = Probe, 4 = Response, 60 = End of Experiment
experiment_ids TimeSeries The experiment_ids correspond to the encoding, recognition or time discrimination trials. The encoding trials are demarcated by: 70. The recognition trials are demarcated by: 71. The time discrimination trials are demarcated by: 72
TWH120_CBID14 ['start_time', 'stop_time', 'fixcross_time', 'ExperimentID', 'boundary1_time', 'boundary2_time', 'boundary3_time', 'stimCategory', 'Clip_name']
id                         0            1            2             3
start_time          1.092199    10.099418    19.453107     27.689716
stop_time           9.023865    18.496693    26.751982      35.79429
fixcross_time       0.050782     9.039659    18.513169     26.768348
ExperimentID            70.0         70.0    
[... 8 more lines not kept]
```

**Agent**

The events TimeSeries holds TTL markers (1 = stimulus on). I'll compare those to `start_time` and run a wider offset scan for the 11 sessions.

**Agent calls Bash**

```bash
cat > $TMPDIR/ev.py <<'EOF'
import numpy as np, chunking as C, h5py, remfile, pynwb, warnings, pickle, os
warnings.simplefilter('ignore')
ss=pickle.load(open(os.environ['TMPDIR']+'/ss.pkl','rb'))
a=C.list_assets(); out={}
for s,asset in zip(ss,a):
    f=h5py.File(remfile.File(C.asset_url(asset['asset_id'])),'r'); nwb=pynwb.NWBHDF5IO(file=f,load_namespaces=True).read()
    ev=nwb.acquisition['events']; v=np.asarray(ev.data[:]); t=np.asarray(ev.timestamps[:])
    ex=nwb.acquisition['experiment_ids']; xv=np.asarray(ex.data[:]); xt=np.asarray(ex.timestamps[:])
    out[s.patient]=(v,t,xv,xt)
    on=t[v==1]
    # match each clip start to nearest TTL 1
    d=np.array([on[np.argmin(abs(on-c))]-c for c in s.clip_start]) if len(on) else np.array([np.nan])
    print(s.patient, 'n TTL1', len(on), 'events t range %.1f..%.1f'%(t.min(),t.max()), 'start-TTL1 diff median %.4f max abs %.4f'%(np.median(d),np.nanmax(abs(d))), 'fix-start %.3f..%.3f'%((s.clip_start-s.encoding_fix).min() if hasattr(s,'encoding_fix') else 0,0), 'codes', np.unique(v)[:20])
pickle.dump(out, open(os.environ['TMPDIR']+'/ev.pkl','wb'))
EOF
../../executed/zhong-2026/.venv/bin/python $TMPDIR/ev.py
```

```
Exit code 1
Traceback (most recent call last):
  File "/tmp/claude-1001/ev.py", line 1, in <module>
    import numpy as np, chunking as C, h5py, remfile, pynwb, warnings, pickle, os
ModuleNotFoundError: No module named 'chunking'
```

**Agent calls Bash**

```bash
PYTHONPATH=. ../../executed/zhong-2026/.venv/bin/python $TMPDIR/ev.py
```

```
P60CS n TTL1 450 events t range -1538755854.1..3088.0 start-TTL1 diff median 0.0000 max abs 0.0000 fix-start 0.000..0.000 codes [ 0  1  2  4 11 60 61]
P61CS n TTL1 450 events t range -1550830090.8..2808.3 start-TTL1 diff median 0.0000 max abs 0.0000 fix-start 0.000..0.000 codes [ 0  1  2  4 11 60 61]
TWH101 n TTL1 450 events t range -1548770180.8..2944.5 start-TTL1 diff median 0.0000 max abs 0.0000 fix-start 0.000..0.000 codes [ 0  1  2  4 11 60 61]
TWH103 n TTL1 450 events t range -1542900540.7..2821.1 start-TTL1 diff median 0.0000 max abs 0.0000 fix-start 0.000..0.000 codes [ 0  1  2  4 11 60 61]
TWH109 n TTL1 450 events t range -1548770180.8..2954.6 start-TTL1 diff median 0.0000 max abs 0.0000 fix-start 0.000..0.000 codes [ 0  1  2  4 11 60 61]
TWH110 n TTL1 450 events t range -1549277635.3..3131.4 start-TTL1 diff median 0.0000 max abs 0.0000 fix-start 0.000..0.000 codes [ 0  1  2  4 11 60 61]
TWH111 n TTL1 450 events t range 0.0..2968.5 start-TTL1 diff median 0.0000 max abs 0.0000 fix-start 0.000..0.000 codes [ 1  2  4 11 60 61]
TWH113 n TTL1 450 events t range -1552144128.7..2912.4 start-TTL1 diff median 0.0000 max abs 0.0000 fix-start 0.000..0.000 codes [ 0  1  2  4 11 60 61]
P62CS n TTL1 450 events t range -1556278055.5..2847.9 start-TTL1 diff median 0.0000 max abs 0.0000 fix-start 0.000..0.000 codes [ 0  1  2  4 11 60 61]
TWH116 n TTL1 450 events t range -1556899850.9..2884.1 start-TTL1 diff median 0.0000 max abs 0.0000 fix-start 0.000..0.000 codes [ 0  1  2  4 11 60 61]
TWH117 n TTL1 450 events t range 0.0..3012.9 start-TTL1 diff median 0.0000 max abs 0.0000 fix-start 0.000..0.000 codes [ 1  2  4 11 60 61]
P64CS n TTL1 450 events t range -1573816668.3..2844.6 start-TTL1 diff median 0.0000 max abs 0.0000 fix-start 0.000..0.000 codes [ 0  1  2  4 11 60 61]
P65CS n TTL1 450 events t range -1580574814.6..2697.2 start-TTL1 diff median 0.0000 max abs 0.0000 fix-start 0.000..0.000 codes [ 0  1  2  4 11 60 61]
TWH120 n TTL1 450 events t range -1548770180.8..2675.3 
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/lock.py <<'EOF'
import numpy as np, chunking as C, pickle, os, time
ss=pickle.load(open(os.environ['TMPDIR']+'/ss.pkl','rb'))
rng=np.random.default_rng(0)
edges=np.arange(-1.5,2.0001,0.05)
def psth(pop, t):
    return np.array([np.histogram(pop[np.searchsorted(pop,x-1.5):np.searchsorted(pop,x+2)]-x, edges)[0] for x in t])
t0=time.time()
for s in ss[:-1]:
    pop=np.sort(np.concatenate(s.spikes)); t=s.clip_start
    P=psth(pop,t); m=P.mean(0); stat=m.var()/max(m.mean(),1e-9)
    null=[]
    for _ in range(200):
        tt=t+rng.uniform(5,60,len(t))*rng.choice([-1,1],len(t))
        mm=psth(pop,tt).mean(0); null.append(mm.var()/max(mm.mean(),1e-9))
    null=np.array(null)
    c=(edges[:-1]+edges[1:])/2
    # wide offset scan of population t
    sh=np.arange(-300,300.01,0.5)
    ts=[C._t_paired(np.asarray(sum(C.window_counts(pop,t+x,0,1)-C.window_counts(pop,t+x,-1,0) for _ in [0]))[None,:])[0] for x in sh]
    ts=np.abs(ts); i=np.argmax(ts)
    print(f"{s.patient}: lock stat {stat:.2f} null 95% {np.quantile(null,.95):.2f} p={(np.sum(null>=stat)+1)/201:.3f}; peak bin {c[np.argmax(m)]:.2f}s trough {c[np.argmin(m)]:.2f}s; wide scan max|t| {ts[i]:.1f} at {sh[i]:+.1f}s, |t| at 0 {ts[600]:.1f}")
print(time.time()-t0)
EOF
PYTHONPATH=. ../../executed/zhong-2026/.venv/bin/python $TMPDIR/lock.py
```

```
P60CS: lock stat 0.01 null 95% 0.02 p=0.313; peak bin -0.12s trough 0.48s; wide scan max|t| 4.0 at -40.0s, |t| at 0 0.4
P61CS: lock stat 0.12 null 95% 0.01 p=0.005; peak bin 1.73s trough -1.22s; wide scan max|t| 18.0 at +0.5s, |t| at 0 11.4
TWH101: lock stat 0.01 null 95% 0.02 p=0.781; peak bin 0.28s trough 1.58s; wide scan max|t| 3.4 at +282.0s, |t| at 0 0.1
TWH103: lock stat 0.01 null 95% 0.02 p=0.358; peak bin 0.73s trough -0.37s; wide scan max|t| 3.5 at -65.0s, |t| at 0 0.8
TWH109: lock stat 0.01 null 95% 0.02 p=0.985; peak bin 0.83s trough 0.13s; wide scan max|t| 2.8 at -117.5s, |t| at 0 0.1
TWH110: lock stat 0.02 null 95% 0.02 p=0.045; peak bin -0.42s trough 0.08s; wide scan max|t| 3.3 at -278.0s, |t| at 0 1.6
TWH111: lock stat 0.01 null 95% 0.02 p=0.214; peak bin 1.33s trough -1.32s; wide scan max|t| 3.7 at -93.5s, |t| at 0 1.9
TWH113: lock stat 0.02 null 95% 0.02 p=0.090; peak bin 1.68s trough -1.07s; wide scan max|t| 3.2 at -278.0s, |t| at 0 0.9
P62CS: lock stat 0.01 null 95% 0.02 p=0.925; peak bin -1.48s trough -1.02s; wide scan max|t| 3.4 at +71.5s, |t| at 0 0.8
TWH116: lock stat 0.02 null 95% 0.02 p=0.114; peak bin -0.02s trough 0.33s; wide scan max|t| 3.3 at +38.5s, |t| at 0 1.2
TWH117: lock stat 0.28 null 95% 0.02 p=0.005; peak bin 1.13s trough -1.48s; wide scan max|t| 26.0 at +0.5s, |t| at 0 16.3
P64CS: lock stat 0.01 null 95% 0.02 p=0.179; peak bin -0.42s trough 0.93s; wide scan max|t| 3.4 at +64.5s, |t| at 0 0.3
P65CS: lock stat 0.01 null 95% 0.02 p=0.557; peak bin -0.72s trough 1.48s; wide scan max|t| 3.8 at +4.5s, |t| at 0 0.2
TWH120: lock stat 0.07 null 95% 0.02 p=0.005; peak bin 0.73s trough -0.97s; wide scan max|t| 13.3 at +0.0s, |t| at 0 13.3
TWH125: lock stat 0.47 null 95% 0.02 p=0.005; peak bin 1.33s trough 0.13s; wide scan max|t| 31.8 at +0.5s, |t| at 0 18.2
TWH126: lock stat 0.90 null 95% 0.02 p=0.005; peak bin 1.13s trough -0.82s; wide scan max|t| 48.2 at +0.5s, |t| at 0 23.5
TWH127: lock stat 0.45 null 95% 0.02 p=0.005; peak bin 1.03s tr
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/scan.py <<'EOF'
import numpy as np, chunking as C, pickle, os
ss=pickle.load(open(os.environ['TMPDIR']+'/ss.pkl','rb'))
for s in ss[:-1]:
    pop=np.sort(np.concatenate(s.spikes)); t=s.clip_start
    sh=np.arange(-t.min()+1, pop.max()-t.max()-2, 0.5)
    ts=np.abs([C._t_paired((C.window_counts(pop,t+x,0,1)-C.window_counts(pop,t+x,-1,0))[None,:])[0] for x in sh])
    i=np.argmax(ts); print(f"{s.patient}: shifts {sh[0]:.0f} to {sh[-1]:.0f} s, max|t| {ts[i]:.1f} at {sh[i]:+.1f}; 99th pct {np.quantile(ts,.99):.1f}")
EOF
PYTHONPATH=. ../../executed/zhong-2026/.venv/bin/python $TMPDIR/scan.py
```

```
P60CS: shifts -0 to 1974 s, max|t| 4.0 at +1654.9; 99th pct 2.7
P61CS: shifts -0 to 1925 s, max|t| 19.4 at +0.4; 99th pct 3.0
TWH101: shifts -0 to 2035 s, max|t| 3.6 at +1391.4; 99th pct 2.4
TWH103: shifts -0 to 1888 s, max|t| 3.9 at +444.4; 99th pct 2.5
TWH109: shifts -0 to 2018 s, max|t| 3.9 at +1435.9; 99th pct 2.6
TWH110: shifts -0 to 2096 s, max|t| 4.7 at +1551.9; 99th pct 2.5
TWH111: shifts -0 to 2058 s, max|t| 3.8 at +1989.5; 99th pct 2.6
TWH113: shifts 0 to 2025 s, max|t| 4.2 at +1529.0; 99th pct 2.6
P62CS: shifts -0 to 1928 s, max|t| 3.8 at +411.8; 99th pct 2.6
TWH116: shifts -0 to 1998 s, max|t| 3.9 at +566.4; 99th pct 2.7
TWH117: shifts -0 to 2055 s, max|t| 26.2 at +0.4; 99th pct 3.6
P64CS: shifts -0 to 1859 s, max|t| 4.0 at +1766.4; 99th pct 2.6
P65CS: shifts -0 to 1803 s, max|t| 3.9 at +4.4; 99th pct 2.6
TWH120: shifts -0 to 1777 s, max|t| 12.4 at -0.1; 99th pct 2.9
TWH125: shifts -0 to 2056 s, max|t| 31.8 at +0.5; 99th pct 3.6
TWH126: shifts -0 to 2113 s, max|t| 43.5 at +0.4; 99th pct 3.8
TWH127: shifts -0 to 1823 s, max|t| 32.7 at +0.4; 99th pct 4.4
TWH129: shifts -0 to 1968 s, max|t| 36.8 at +0.4; 99th pct 3.8
```

**Agent**

No offset anywhere in the session span recovers an onset response in those 11 sessions. Now the claims file and the paper's Methods E.

**Agent calls Bash**

```bash
cd ../..; cat claims/zhong-2026.yaml | head -150; grep -n -i "dandi\|eighteen\|\[41\]\|boundary neuron\|onset" paper/*.txt | head -40; cat questions/zhong-2026.yaml 2>/dev/null; sed -n 1,40p questions/README.md
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 150,400p claims/zhong-2026.yaml; ls questions | head -3; cat questions/$(ls questions | grep -v README | head -1) | head -30
```

```
and the threshold.
  source: Methods D, paragraphs 3 and 4; Figure S2
  quote: We find that Eq. (6)-(3) with Eq. (15), instead of Eq. (8), is able to approximate the
    activity traces as in Fig. 1(d) and Fig. 2(b) (see Fig. S2). However, it requires
    fine-tuning between the presentation time and the integration window τs, as well as the
    threshold θ0.
  criterion: A simulation result; DANDI:000207 cannot test it. Methods D gives the extra
    parameters (tau_J = 75 s, J_min = 0, J_max = 10, kappa_J = 1 Hz; tau_s = 1.8 s and theta_0
    = 7000 Hz for Fig. S2a, b; for Fig. S2c theta_0 = 25600 Hz, one fifth of it for level 1 to
    2, tau_s = 1.9 s for adjacent and 3.1 s for skip levels), but Eq. (15) itself and Table I
    are lost in the text read. "Approximate" has no measure in the paper.
- id: methods-subjects-included
  statement: Four of the eighteen subjects of Zheng et al. 2022 are left out of the Figure 3
    analysis, because no onset-responsive or no cut-responsive neuron was detected in them,
    leaving 14.
  source: Methods E, paragraph 1
  quote: We have excluded four subjects out of eighteen in [41] from our analysis, because in
    those subjects either no neurons responding to the onset of the movie were detected, or no
    neurons responding to the onset of the cut were detected.
  data: with_labels
[... 218 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/zhong-2026 && python - <<'EOF'
p='chunking.py'; s=open(p).read()
s=s.replace("""    recog_start: np.ndarray | None = None
    timediscrim_start: np.ndarray | None = None
""","""    recog_start: np.ndarray | None = None
    timediscrim_start: np.ndarray | None = None
    fixcross: np.ndarray | None = None  # encoding_table fixcross_time
    ttl_on: np.ndarray | None = None  # acquisition/events timestamps with code 1 (stimulus on)
    unit_columns: tuple = ()
    unsorted: list = field(default_factory=list)  # (unit, spikes out of order, most negative step) as stored
""")
s=s.replace("""        spikes = np.split(st, ends[:-1])
""","""        spikes = np.split(st, ends[:-1])
        # Some spike trains are stored out of order; record how, then sort, since every count
        # below uses np.searchsorted, which needs sorted times.
        unsorted = [(u, int((np.diff(x) < 0).sum()), float(np.diff(x).min()))
                    for u, x in enumerate(spikes) if len(x) > 1 and (np.diff(x) < 0).any()]
        ev = nwb.acquisition["events"]
        ev_v, ev_t = np.asarray(ev.data[:]), np.asarray(ev.timestamps[:])
""")
s=s.replace("""            spikes=[np.asarray(x) for x in spikes], unit_location=""","""            spikes=[np.sort(np.asarray(x)) for x in spikes], unit_location=""")
s=s.replace("""            timediscrim_start=np.asarray(nwb.intervals["timediscrimination_table"]["start_time"].data[:]),
        )""","""            timediscrim_start=np.asarray(nwb.intervals["timediscrimination_table"]["start_time"].data[:]),
            fixcross=np.asarray(enc["fixcross_time"].data[:]), ttl_on=ev_t[ev_v == 1],
            unit_columns=tuple(nwb.units.colnames), unsorted=unsorted,
        )""")
s=s.replace('''    return float(_t_paired(np.asarray(d)[None, :])[0])''','''    return float(_t_paired(np.asarray(d)[None, :])[0])


def population_psth(s: Session, times: np.ndarray, lo: float = -1.5, hi: float = 2.0,
                    bin_s: float = 0.05) -> tuple[np.ndarray, np.ndarray]:
    """Summed spike counts of all units, (n_trials, n_bins), from lo to hi s around each time.
    The 50 ms bin is a standard choice for a check, not a method of the paper."""
    pop = np.sort(np.concatenate(s.spikes))
    edges = np.arange(lo, hi + bin_s / 2, bin_s)
    out = np.array([np.histogram(pop[np.searchsorted(pop, t + lo):np.searchsorted(pop, t + hi)] - t,
                                 edges)[0] for t in times])
    return out, (edges[:-1] + edges[1:]) / 2


def time_locking(s: Session, times: np.ndarray, n_null: int = 200, seed: int = 0) -> tuple[float, float]:
    """Whether the population is time-locked to the given times in any way, not only by a rise.

    Statistic: variance across bins of the trial-averaged population PSTH (-1.5 to 2 s), over
    its mean. Null: the same with each time moved by 5 to 60 s at random, either way. Returns
    the statistic and its permutation p-value. A standard check of the protocol, not a method
    of the paper."""
    rng = np.random.default_rng(seed)

    def stat(t):
        m = population_psth(s, t)[0].mean(0)
        return m.var() / max(m.mean(), 1e-9)

    obs = stat(times)
    null = np.array([stat(times + rng.uniform(5, 60, len(times)) * rng.choice([-1, 1], len(times)))
                     for _ in range(n_null)])
    return float(obs), float((np.sum(null >= obs) + 1) / (n_null + 1))


def offset_scan(s: Session, step: float = 0.5) -> tuple[np.ndarray, np.ndarray]:
    """Population t of clip_population_t at every shift of the clip onsets that keeps all of
    them within the span of the spikes (whole session), in steps of `step` s."""
    pop = np.sort(np.concatenate(s.spikes))
    t = s.clip_start
    sh = np.arange(-(t.min() - pop.min()) + 1.0, pop.max() - t.max() - 2.0, step)
    ts = np.array([_t_paired((window_counts(pop, t + x, 0, 1) - window_counts(pop, t + x, -1, 0))[None, :])[0]
                   for x in sh])
    return sh, ts''')
open(p,'w').write(s)
EOF
grep -n "clip_population_t" chunking.py
```

```
480:    """Population t of clip_population_t at every shift of the clip onsets that keeps all of
```

**Agent calls Bash**

```bash
sed -i 's/"""Population t of clip_population_t at every shift/"""Population t of clock_population_t at every shift/' chunking.py; date -u
```

```
Tue Dec  8 08:07:05 UTC 2026
```

**Agent**

Now the notebook's markdown cells, so I can revise the text.

**Agent calls Bash**

```bash
python -c "
import json;nb=json.load(open('reproduce_zhong_2026.ipynb'))
for i,c in enumerate(nb['cells']):
    if c['cell_type']=='markdown': print('=====',i); print(''.join(c['source']))
"
```

```
===== 0
# Zhong, Katkov & Tsodyks (2026), "Synaptic Theory of Chunking in Working Memory", on DANDI:000207

- **Paper.** doi:10.7554/elife.109538. The claims file (`claims/zhong-2026.yaml`) was written from the
  text under `paper/`, the eLife Reviewed Preprint version 1 (doi:10.7554/eLife.109538.1), with its
  Methods A to E and the legends of Figures 1 to 4 and S1 to S3.
- **Dataset.** DANDI:000207, "Data for: Neurons detect cognitive boundaries to structure episodic
  memories in humans", version **0.220216.0323** (doi:10.48324/dandi.000207/0.220216.0323). This is the
  version the paper cites (Methods E, "Data analyzed in Fig. 3 is downloaded from the DANDI Archive at
  https://dandiarchive.org/dandiset/000207/0.220216.0323"), so it is pinned. Two later versions exist:
  0.220721.1915 has the same files with the same sizes, and 0.230530.1822 renames them and changes
  some (one is compared below, in the data check). The files are streamed; nothing is downloaded.
- **What the dataset can test.** The dataset is the single-neuron recordings of Zheng et al. 2022
  (ref. [41] of the paper), which the paper reanalyses for Figure 3 and Figure S3. The simulations
  (Figures 1, 2, S1, S2), the derivation of Eq. (1) and the reanalysis of published recall tables
  (Figure 4) do not use these data.
- **Outside material.** The Methods of [41] (PMC8966433), for how boundary, event and onset cells
  are selected, and its Supplementary Table 2 (per-subject counts of those cells), transcribed into the
  helper as reference values. The dataset's example code (github.com/rutishauserlab/cogboundary-zheng at
  commit 60f7ece3c51fb424aaca57b9daa41d19a9ef768c) for how the boundary columns map to cuts.
[... 151 more lines not kept]
```

**Agent**

Editing the notebook: new checks in the data-check cells, plus edge and degenerate-window counts in the fig3a and fig3c cells.

**Agent calls Bash**

```bash
python - <<'EOF'
import json
p='reproduce_zhong_2026.ipynb'; nb=json.load(open(p)); C=nb['cells']
def src(i): return ''.join(C[i]['source'])
def setsrc(i, s): C[i]['source']=s.splitlines(True)
# cell 3: unsorted report, unit columns, TTL and fixation timing
s=src(3)
old='''sorted_ok = all(np.all(np.diff(x) >= 0) for s in sessions for x in s.spikes)
print("spike times sorted within every unit:", sorted_ok)
'''
assert old in s
s=s.replace(old,'''print("units table columns per file:", {", ".join(c): sum(s.unit_columns == c for s in sessions) for c in {s.unit_columns for s in sessions}})
unsorted = [(s.patient, u, n, step) for s in sessions for u, n, step in s.unsorted]
print(f"units whose spike times are stored out of order: {len(unsorted)} of {sum(len(s.spikes) for s in sessions)}; "
      + "; ".join(f"{p} unit {u}: {n} spikes out of order, largest step back {-1000 * st:.1f} ms" for p, u, n, st in unsorted))
print("spike times sorted within every unit after loading (the helper sorts them):",
      all(np.all(np.diff(x) >= 0) for s in sessions for x in s.spikes))
ttl_d = np.concatenate([[np.min(np.abs(s.ttl_on - c)) for c in s.clip_start] for s in sessions])
print(f"clip start_time against the nearest stimulus-on marker (code 1) of acquisition/events: largest difference "
      f"{1000 * ttl_d.max():.3f} ms over {len(ttl_d)} clips; stimulus-on markers per session {sorted({len(s.ttl_on) for s in sessions})}")
fx = np.concatenate([s.clip_start - s.fixcross for s in sessions])
gap = np.concatenate([s.fixcross[1:] - s.clip_stop[:-1] for s in sessions])
print(f"start_time minus fixcross_time: {fx.min():.3f} to {fx.max():.3f} s; next fixation cross after a clip's stop_time: {gap.min():.3f} to {gap.max():.3f} s")
''')
setsrc(3,s)
# new clock cell after 7
new_md={"cell_type":"markdown","metadata":{},"source":'''**Clock, further checks.** The 1 s before clip onset holds the fixation cross (shown about 1 s before
each clip, printed above), so a flat onset contrast could hide a response. Two checks that do not rest
on that contrast, for the 18 sessions: whether the trial-averaged population PSTH from -1.5 to 2 s
around clip onset varies more across bins than with each onset moved by 5 to 60 s (200 draws), which
any time-locked response, at the fixation cross, the onset or the cut, would show; and the onset
contrast at every shift of the clip onsets over the whole session, in 0.5 s steps. Then, for the
sessions where the clock is shown, the population rate in 250 ms bins around clip onset, relative to
its mean from -1.5 to -1 s.'''.splitlines(True)}
new_code={"cell_type":"code","execution_count":None,"metadata":{"tags":["sanity"]},"outputs":[],"source":'''t0 = time.time()
rows, prof = [], {}
for s in [s for s in sessions if C.spikes_on_trial_clock(s)]:
    stat, p = C.time_locking(s, s.clip_start, seed=11)
    sh, ts = C.offset_scan(s)
    i = np.argmax(np.abs(ts))
    rows.append(dict(patient=s.patient, clock_shown=s.patient in clock_ok, lock_stat=round(stat, 3), lock_p=round(p, 3),
                     scan_from_s=round(sh[0], 1), scan_to_s=round(sh[-1], 1), max_abs_t=round(abs(ts[i]), 2), at_shift_s=sh[i],
                     abs_t_99pct=round(np.quantile(np.abs(ts), 0.99), 2)))
    if s.patient in clock_ok:
        P, cen = C.population_psth(s, s.clip_start, -1.5, 2.0, 0.25)
        m = P.mean(0)
        prof[s.patient] = np.round(m / m[cen < -1.0].mean(), 2)
locking = pd.DataFrame(rows)
print(locking.to_string())
nc = locking[~locking.clock_shown]
print(f"sessions where the clock is not shown: time-locking p below 0.05 in {(nc.lock_p < 0.05).sum()} of {len(nc)} "
      f"(p {nc.lock_p.min()} to {nc.lock_p.max()}); largest |t| over the whole-session scan {nc.max_abs_t.min()} to {nc.max_abs_t.max()}, "
      f"never at a shift within 1 s of zero: {bool((nc.at_shift_s.abs() > 1).all())}")
sc = locking[locking.clock_shown]
print(f"sessions where it is shown: time-locking p {sc.lock_p.max()} at most; largest |t| {sc.max_abs_t.min()} to {sc.max_abs_t.max()} "
      f"at shifts {sc.at_shift_s.min()} to {sc.at_shift_s.max()} s")
print()
print("population rate around clip onset relative to -1.5 to -1 s, 250 ms bins, bin centres in s:")
print(pd.DataFrame(prof, index=np.round(cen, 3)).T.to_string())
print(f"in {time.time() - t0:.0f} s")
'''.splitlines(True)}
C.insert(8,new_md); C.insert(9,new_code)
json.dump(nb,open(p,'w'),indent=1)
EOF
python -c "
import json;nb=json.load(open('reproduce_zhong_2026.ipynb'))
for i,c in enumerate(nb['cells']): print(i,c['cell_type'],c['metadata'].get('tags'),repr(''.join(c['source'])[:60]))"
```

```
0 markdown None '# Zhong, Katkov & Tsodyks (2026), "Synaptic Theory of Chunki'
1 code None 'import os\nos.environ.setdefault("OMP_NUM_THREADS", "1")\nimpo'
2 markdown None '## Data check\n\nEvery file is listed with what it holds. The '
3 code ['sanity'] 'rows = []\nfor s in sessions:\n    t, k, _ = s.cuts("all")\n   '
4 markdown None 'Recordings deposited more than once: every pair of units acr'
5 code ['sanity'] 'keys = {}\ndups = []\nfor s in sessions:\n    for u, x in enume'
6 markdown None '**Clock.** The spikes of TWH138 (sub-19) lie between about -'
7 code ['sanity'] 'clock = []\nfor s in sessions:\n    clock.append(dict(patient='
8 markdown None '**Clock, further checks.** The 1 s before clip onset holds t'
9 code ['sanity'] 't0 = time.time()\nrows, prof = [], {}\nfor s in [s for s in se'
10 markdown None '**Versions.** The latest version (0.230530.1822) renames the'
11 code ['sanity'] 'latest = [a for a in C.list_assets("0.230530.1822") if a["pa'
12 markdown None "## link-zheng-table-s2: the dataset's subjects are those of "
13 code ['claim:link-zheng-table-s2'] 'tab = C.zheng_table()\nlink = survey.set_index("patient")[["s'
14 markdown None '**Result: reproduced. All 19 subjects of Supplementary Table'
15 markdown None '## Selecting boundary, event and onset neurons (reading 1b o'
16 code None 'usable = [s for s in sessions if C.spikes_on_trial_clock(s)]'
17 markdown None '**Chance level of this selection.** [41] reports the fractio'
18 code None 't0 = time.time()\nsoft_null, hard_null, n = C.shuffled_select'
19 markdown None '## methods-subjects-included\n\n> Four of the eighteen subject'
[... 19 more lines not kept]
```

**Agent**

Now the measure diagnostics in cells 23, 26 and 34.

**Agent calls Bash**

```bash
python - <<'EOF'
import json
p='reproduce_zhong_2026.ipynb'; nb=json.load(open(p)); C=nb['cells']
def src(i): return ''.join(C[i]['source'])
def rep(i,a,b):
    s=src(i); assert a in s,(i,a); C[i]['source']=s.replace(a,b).splitlines(True)
rep(23,'''                                     lag_ok=abs(m["lag_ms"] - 130) <= tol,''','''                                     lag_ok=abs(m["lag_ms"] - 130) <= tol, dip_at_edge=m["lag_ms"] >= 500 - 1000 * b,''')
rep(23,'''          f"readings with dip and ramp {int((part.dip & part.ramp).sum())}; subjects {part.subjects.min()} to {part.subjects.max()}")''','''          f"readings with dip and ramp {int((part.dip & part.ramp).sum())}; subjects {part.subjects.min()} to {part.subjects.max()}; "
          f"dip within one bin of the end of its 500 ms search window (no local minimum inside it) in {int(part.dip_at_edge.sum())}")''')
rep(26,'''print("NB readings with dip and ramp:", int((fig3a_nb.dip & fig3a_nb.ramp).sum()), "of", len(fig3a_nb),
      "; lag range", fig3a_nb.lag_ms.min(), "to", fig3a_nb.lag_ms.max(), "ms")''','''print("NB readings with dip and ramp:", int((fig3a_nb.dip & fig3a_nb.ramp).sum()), "of", len(fig3a_nb),
      "; lag range", fig3a_nb.lag_ms.min(), "to", fig3a_nb.lag_ms.max(), "ms")
print(f"NB readings with a dip: {int(fig3a_nb.dip.sum())} of {len(fig3a_nb)}; with the boundary peak at 700 ms or later: {int((fig3a_nb.peak_ms >= 700).sum())}; "
      f"with no ramp fit because the window from the dip to 1 s holds under two bins (slope NaN): {int(fig3a_nb.slope.isna().sum())}")''')
rep(34,'''                                 depth=round(m["depth"], 3), dip=m["dip"], slope=round(m["slope"], 3), ramp=m["ramp"],''','''                                 dip_ms=round(1000 * m["dip_t"]), ramp_window_ms=max(0, 1000 - round(1000 * m["dip_t"])),
                                 depth=round(m["depth"], 3), dip=m["dip"], slope=round(m["slope"], 3), ramp=m["ramp"],''')
rep(34,'''          f"onset peak {part.onset_peak_ms.min()} to {part.onset_peak_ms.max()} ms")''','''          f"onset peak {part.onset_peak_ms.min()} to {part.onset_peak_ms.max()} ms")
print(f"all readings: onset peak at 700 ms or later in {int((fig3c.onset_peak_ms >= 700).sum())} of {len(fig3c)} (median {fig3c.onset_peak_ms.median():.0f} ms); "
      f"ramp window from the dip to 1 s shorter than 150 ms in {int((fig3c.ramp_window_ms < 150).sum())}, slope NaN in {int(fig3c.slope.isna().sum())}")''')
json.dump(nb,open(p,'w'),indent=1)
EOF
date -u
```

```
Tue Dec  8 08:07:57 UTC 2026
```

**Agent**

Running the full entry (the notebook took about 3 minutes last time).

**Agent calls Bash**

```bash
cd ../.. && time python tools/entry.py all entries/zhong-2026 2>&1 | tail -30
```

```
/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/nbformat/validator.py:434: MissingIDFieldWarning: Cell is missing an id field, this will become a hard error in future nbformat versions. You may want to use `normalize()` on your notebooks before validations (available since nbformat 5.1.4). Previous versions of nbformat are fixing this issue transparently, and will stop doing so in the future.
  _validate(nbdict, ref, version, version_minor, relax_add_props)
Installed kernelspec registry-zhong-2026 in executed/zhong-2026/.venv/share/jupyter/kernels/registry-zhong-2026
0 error(s)
pass  reproduce_zhong_2026.ipynb  (370 s)

real	6m20.808s
user	6m6.702s
sys	0m6.305s
```

**Agent**

Run passed (370 s). Reading the outputs.

**Agent calls Bash**

```bash
python -c "
import json;nb=json.load(open('executed/zhong-2026/reproduce_zhong_2026.ipynb'))
for i,c in enumerate(nb['cells']):
  if c['cell_type']=='code':
    for o in c.get('outputs',[]):
        t=''.join(o.get('text', o.get('data',{}).get('text/plain','')))
        if i in (3,): t='\n'.join(t.splitlines()[-12:])
        if i in (23,): t='\n'.join(t.splitlines()[-3:])
        if i in (26,28,31,34): t='\n'.join(t.splitlines()[-14:])
        if i in (7,9,13,16,18,20,23,24,26,28,31,34,37): print('=====',i); print(t[:6000])
"
```

```
===== 7
   patient  units   true  shifted_30s  pop_t_true  pop_t_shifted_30s  recog_t  recog_t_shifted  timediscrim_t  enc_max_abs_t_within_12s
0    P60CS     43  0.467        0.533      -0.363              1.457    1.836           -2.446          0.320                     2.613
1    P61CS     45  0.961        0.394      11.358              0.180    0.812           -1.659          0.357                    18.006
2   TWH101     31  0.528        0.506       0.098              0.060   10.652            2.557          0.483                     2.909
3   TWH103     35  0.517        0.517       0.827             -1.515    2.958           -0.394         -0.331                     3.703
4   TWH109     30  0.483        0.378       0.083             -0.072    0.657            0.480          1.057                     2.388
5   TWH110     19  0.539        0.433      -1.550              0.975    3.169            1.311          0.937                     2.562
6   TWH111     34  0.489        0.428      -1.861              0.378    0.119           -0.874          1.657                     2.737
7   TWH113     33  0.494        0.422      -0.878              1.101    5.026            0.022         -1.676                     3.059
8    P62CS     31  0.494        0.439       0.809             -0.525    0.239            0.930         -1.291                     2.774
9   TWH116     27  0.578        0.450      -1.239              0.604   -1.097           -0.476          1.369                     3.561
10  TWH117     14  0.900        0.456      16.261             -2.502   -0.384            0.349          0.578                    26.318
11   P64CS     28  0.600        0.511      -0.253             -0.062    0.501           -1.606         -0.430                     3.167
12   P65CS     48  0.472        0.506      -0.156              0.486   -1.004           -0.346          1.204                     3.820
13  TWH120     30  0.917        0.483      13.267              1.219    0.499           
[... 179 more lines not kept]
```

**Agent**

Sorting changed no printed number. The population rate rises from the 0.25 to 0.5 s bin and plateaus from about 0.875 s, which explains the onset peak at about 850 ms. Cell 3 tail:

**Agent calls Bash**

```bash
python -c "
import json;nb=json.load(open('executed/zhong-2026/reproduce_zhong_2026.ipynb'))
c=nb['cells'][3]
for o in c['outputs']: print('\n'.join(''.join(o.get('text','')).splitlines()[-11:]))
"; date -u
```

```
subjects: 19  sessions: 19  units: 565  units by area: {'units_amygdala': 233, 'units_hippocampus': 279, 'units_parahippocampus': 53}
all units are in the medial temporal lobe: True
sessions whose spike times are not on the trial clock: ['TWH138_CBID19']
NB virtual boundary relative to clip start: 4.000 to 4.000 s; half the NB clip length: 3.44 to 4.33 s
units table columns per file: {'spike_times, electrodes': 19}
units whose spike times are stored out of order: 1 of 565; TWH116 unit 8: 3 spikes out of order, largest step back 4.1 ms
spike times sorted within every unit after loading (the helper sorts them): True
clip start_time against the nearest stimulus-on marker (code 1) of acquisition/events: largest difference 0.000 ms over 1710 clips; stimulus-on markers per session [450]
start_time minus fixcross_time: 0.900 to 1.100 s; next fixation cross after a clip's stop_time: 0.002 to 217.519 s
mean firing rates: median 1.95 Hz, range 0.005 to 22.90 Hz
Tue Dec  8 08:14:30 UTC 2026
```

**Agent**

All checks are in place. Now I'll try to re-check the Table S2 transcription against the source, for problem 6.

**Agent calls Bash**

```bash
cd $TMPDIR && curl -sSL -m 60 -o s2.pdf "https://static-content.springer.com/esm/art%3A10.1038%2Fs41593-022-01020-w/MediaObjects/41593_2022_1020_MOESM1_ESM.pdf"; ls -la s2.pdf; file s2.pdf
```

Result: the fetched text is not kept.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s2.pdf",
 "pages": "16"
}
```

```
pdftoppm is not installed. Install poppler-utils (e.g. `brew install poppler` or `apt-get install poppler-utils`) to enable PDF page rendering.
```

**Agent calls Bash**

```bash
echo $TMPDIR; python -c "import fitz" 2>&1; python -c "import pypdf" 2>&1; pip list 2>/dev/null | grep -i -E "pdf|mupdf|pillow"
```

```
/tmp/claude-1001
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import fitz
ModuleNotFoundError: No module named 'fitz'
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import pypdf
ModuleNotFoundError: No module named 'pypdf'
```

**Agent calls Bash**

```bash
cd $TMPDIR && python -m venv pdfenv && pdfenv/bin/pip -q install pymupdf && pdfenv/bin/python -c "
import fitz; d=fitz.open('s2.pdf'); print(d.page_count)
for i in range(d.page_count):
    t=d[i].get_text()
    if 'Subject information' in t or 'THW103' in t or 'P64CS' in t: print('page',i+1, t[:300])
p=d[15]; pix=p.get_pixmap(dpi=150); pix.save('p16.png'); print(p.get_text()[:500])
"
```

```
[notice] A new release of pip is available: 26.2.2 -> 26.3
[notice] To update, run: /tmp/claude-1001/pdfenv/bin/python -m pip install --upgrade pip
/tmp/claude-1001/pdfenv/lib/python3.13/site-packages/fitz/__init__.py:17: FutureWarning: The `fitz` API is deprecated and will be removed in future. Use `import pymupdf` instead.
  warnings.warn(
21
page 17  
 
16 
 
 
 
Supplementary Table 2: Subject information, Related to Fig. 2 
 
 

 
 
15 
 
 
[... 43 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && pdfenv/bin/python -c "
import pymupdf as fitz; d=fitz.open('s2.pdf'); p=d[16]
for k,img in enumerate(p.get_images(full=True)):
    pix=fitz.Pixmap(d,img[0]); print(k,pix.width,pix.height); 
    if pix.n>4: pix=fitz.Pixmap(fitz.csRGB,pix)
    pix.save(f'img{k}.png')
p.get_pixmap(dpi=200).save('p17.png')
"; ls $TMPDIR/*.png
```

```
0 883 216
1 883 216
2 883 216
3 883 216
/tmp/claude-1001/img0.png
/tmp/claude-1001/img1.png
/tmp/claude-1001/img2.png
/tmp/claude-1001/img3.png
/tmp/claude-1001/p16.png
/tmp/claude-1001/p17.png
Shell cwd was reset to
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p17.png"
}
```

Result: no output.

## Prompt

[Image: original 1700x2200, displayed at 1545x2000. Multiply coordinates by 1.10 to map to original image.]

**Agent calls Bash**

```bash
python -c "
import json;nb=json.load(open('entries/zhong-2026/reproduce_zhong_2026.ipynb'));print(''.join(nb['cells'][13]['source']))"
```

```
tab = C.zheng_table()
link = survey.set_index("patient")[["subject_id", "age", "sex", "units"]].rename(
    columns={"age": "nwb_age", "sex": "nwb_sex"}).join(tab, how="outer")
link["id_ok"] = link.subject_id.astype(float) == link.cbid.astype(float)
link["age_ok"] = link.nwb_age.str.extract(r"P(\d+)Y")[0].astype(float) == link.age.astype(float)
link["sex_ok"] = link.nwb_sex.str.upper() == link.sex
link["units_le_all"] = link.units <= link.all_cells
cols = ["subject_id", "cbid", "units", "all_cells", "boundary_mtl", "event_mtl", "onset", "id_ok", "age_ok", "sex_ok", "units_le_all"]
print(link[cols].to_string())
print(f"matched {link.id_ok.sum()} of {len(tab)} table subjects; age agrees {link.age_ok.sum()}, sex agrees {link.sex_ok.sum()}, "
      f"units at most all cells {link.units_le_all.sum()}")
print(f"table sums: all cells {tab.all_cells.sum()} (header says 985), boundary MTL {tab.boundary_mtl.sum()} (42), "
      f"event MTL {tab.event_mtl.sum()} (36), onset {tab.onset.sum()} (76); dataset units {survey.units.sum()} ([41]: 580 MTL)")
```

**Agent calls Bash**

```bash
python - <<'EOF'
import json
p='entries/zhong-2026/reproduce_zhong_2026.ipynb'; nb=json.load(open(p)); c=nb['cells'][13]
s=''.join(c['source'])
a='''      f"event MTL {tab.event_mtl.sum()} (36), onset {tab.onset.sum()} (76); dataset units {survey.units.sum()} ([41]: 580 MTL)")'''
b='''      f"event MTL {tab.event_mtl.sum()} (36), boundary outside MTL {tab.boundary_out.sum()} (8), event outside MTL {tab.event_out.sum()} (9), "
      f"onset {tab.onset.sum()} (76); dataset units {survey.units.sum()} ([41]: 580 MTL)")
print(f"largest ratio of dataset units to the table's all cells: {(link.units / link.all_cells).max():.2f} ({(link.units / link.all_cells).idxmax()})")'''
assert a in s; c['source']=s.replace(a,b).splitlines(True)
json.dump(nb,open(p,'w'),indent=1)
EOF
```

```
(Bash completed with no output)
```

**Agent**

Now the prose cells. I'm updating the header, the clock statement, results and summary to match the new outputs and the outcome change.

**Agent calls Bash**

```bash
python - <<'EOF'
import json
p='entries/zhong-2026/reproduce_zhong_2026.ipynb'; nb=json.load(open(p)); C=nb['cells']
def src(i): return ''.join(C[i]['source'])
def rep(i,a,b):
    s=src(i); assert a in s,(i,a[:40]); C[i]['source']=s.replace(a,b).splitlines(True)
def setmd(i,s): C[i]['source']=s.splitlines(True)
# header table
rep(0,'| fig3a-dip-after-boundary | analysis run under every reading; blocked (selection of [41] not recovered) |',
      '| fig3a-dip-after-boundary | analysis run under every reading; blocked (the dataset does not say which units are the boundary neurons of [41], and the re-selection is not that of [41]) |')
# data check intro: units sorted
rep(2,'NB_, SB_, HB_), `boundary1_time` to `boundary3_time` and `Clip_name`.',
'''NB_, SB_, HB_), `boundary1_time` to `boundary3_time` and `Clip_name`. One unit's spike times are
stored out of order (printed below); the helper sorts every unit's spike times on loading, since all
counts use `np.searchsorted`.''')
# statement after the new clock cell
C.insert(10,{"cell_type":"markdown","metadata":{},"source":'''**What the clock checks show.** `start_time` is the stimulus-on marker of the session's event channel
in every clip, and the fixation cross precedes it by 0.9 to 1.1 s. In the 11 sessions where the onset
contrast fails, the population is not time-locked to clip onset in any way (time-locking p 0.065 to
0.975), and no shift of the onsets over the whole session gives an onset contrast above 4.61 in
absolute value, against 12.72 to 43.96 within about 0.5 s of zero shift in the 7 others. So no constant
offset relates the spikes and the encoding table in those 11 sessions; whether they share a clock and the
population simply does not respond, or do not share one, the data cannot tell. In the 7 sessions where
the clock is shown, the population rate rises in the 0.25 to 0.5 s bin and stays raised from about
0.75 s to 2 s, so a peak near 850 ms after `start_time` reflects a sustained rise, not a late one.
The Figure 3 results are given over all included sessions and over those whose clock is shown.'''.splitlines(True)})
# indices shift by 1 from here: link result 15, subjects result 22, NB md 26, fig3a result 30, fig3b 33, fig3c 36, summary 39
setmd(15,'''**Result: reproduced. All 19 subjects of Supplementary Table 2 of [41] with neurons are in the dataset under the same patient ID and CBID, with the same age and sex, and every file holds no more units than the table's count of all cells (largest ratio printed above). The table's boundary, event and onset columns, in and outside the MTL, sum to the counts in its header, but its count of all cells sums to 943, not the 985 of its header. The dataset holds 565 units, all in the MTL, where [41] reports 580 MTL neurons.**''')
setmd(22,'''**Result: partially reproduced, on reading (a). Through the counts of Supplementary Table 2 of [41], the rule of Methods E leaves out exactly four subjects (TWH103, TWH109, TWH111, TWH125, which have no clip-onset cell) and keeps 14 of the 18 subjects whose spike times are on the trial clock (15 of all 19), P64CS and TWH120 among them. The dataset holds 19 subjects with encoding sessions, where the claim expects 18; the count of 18 is matched only once TWH138, whose spike times are not on its trial clock, is set aside, which is this attempt's exclusion and which the paper does not say it made. Whether the claims file should expect 18 is asked of a reader (`questions/zhong-2026.yaml`). Under reading (b), the re-selection by the Methods of [41], 5 to 9 of the 18 subjects are kept and P64CS is never among them; that re-selection is not the selection of [41] (see its chance level above).**''')
rep(26,'test that passes there as often as at cuts does not separate a dip from noise.',
'''test that passes there as often as at cuts does not separate a dip from noise. At NB the boundary
trace peaks near 1 s, so the window from the dip to 1 s is empty and the ramp test fails mechanically;
the dip test alone is the informative part of this reference.''')
setmd(30,'''**Result: blocked, metadata_insufficient. The paper uses the boundary neurons that [41] identified; the dataset does not say which units they are, and [41] gives only counts per subject, so reading (1a) cannot be run. Reading (1b), the re-selection by the Methods of [41], finds 8 to 10 boundary and event cells in the 18 subjects, where Supplementary Table 2 of [41] counts 76, and its chance rate (0.02% for boundary and 0.25% for event cells) is about a tenth of the 2.11% and 2.26% of [41], so it is not the selection of [41]. Its results are shown for reference and are not evidence either way. Under it a dip and a ramp are present in all 64 readings over the 5 to 9 included subjects, with lags of 75 to 490 ms, within tolerance of 130 ms in 5 readings; over the 3 or 4 included subjects whose encoding clock is shown, in 50 of 64 readings, with lags of 220 to 490 ms, the dip falling within one bin of the end of its 500 ms search window in 8 of those 64. At NB virtual boundaries the dip test passes in 32 of 32 readings, while the ramp cannot be fitted in any (the boundary peak falls at 700 ms or later), so the dip test as the criterion fixes it does not separate a cut from no cut. The rank-matched variant shows dip and ramp in 16 of 16 readings at cuts (lags 190 to 430 ms) and in 4 of 8 at NB virtual boundaries.**''')
setmd(33,'''**Result: blocked with fig3a-dip-after-boundary, on which it depends (metadata_insufficient). Under the re-selection at most 9 subjects are included and up to 9 show both a dip and a ramp, but P64CS is never included and TWH120 shows a dip in every reading. Under the rank-matched variant, a choice made here and not a reading of the paper, 9 to 13 of the 14 subjects show both, and P64CS has a ramp and TWH120 a dip in every reading, so neither named exception appears.**''')
setmd(36,'''**Result: blocked with fig3a-dip-after-boundary, on which it depends (metadata_insufficient). The onset re-selection finds 100 to 101 onset cells against the 70 of [41]'s table for these subjects, with a per-subject correlation of 0.15 to 0.17. Over the included subjects the non-onset trace passes the dip-and-ramp test in 6 of 8 readings for each re-selection and in 4 of 8 for the rank-matched variant; over the subjects whose encoding clock is shown, in 0 or 6 of 8 and in 0 of 8. The onset trace peaks at 700 ms or later in 75 of 80 readings (median 845 ms), so the window from the dip to 1 s is shorter than 150 ms in 78 of 80 readings and holds too few bins for a fit in 32: as applied to these data, the criterion's ramp test is degenerate here.**''')
s=src(39)
s=s.replace('''| fig3a-dip-after-boundary | blocked, methods_underspecified |
| fig3b-individual-subjects | blocked, methods_underspecified (depends on fig3a) |
| fig3c-onset-control | blocked, methods_underspecified (depends on fig3a) |''','''| fig3a-dip-after-boundary | blocked, metadata_insufficient |
| fig3b-individual-subjects | blocked, metadata_insufficient (depends on fig3a) |
| fig3c-onset-control | blocked, metadata_insufficient (depends on fig3a) |''')
s=s.replace('''finds far fewer boundary and event cells than [41] reports, so the Figure 3 claims are run under every
reading but not decided.''','''finds far fewer boundary and event cells than [41] reports, with a chance rate about a tenth of
theirs, so the Figure 3 claims are run under every reading but not decided.''')
s=s.replace('''responds to recognition images but not to clip onsets), so for 11 sessions the check does not show
that spikes and encoding table share a clock.''','''responds to recognition images but not to clip onsets), and in those 11 the population is not
time-locked to clip onset at any shift over the whole session, so for them the check does not show
that spikes and encoding table share a clock. One unit (TWH116) has spike times stored out of order.''')
assert 'metadata_insufficient (depends' in s and 'TWH116' in s
C[39]['source']=s.splitlines(True)
import nbformat
nbf=nbformat.from_dict(nb); nbformat.validator.normalize(nbf) if hasattr(nbformat.validator,'normalize') else None
json.dump(nb,open(p,'w'),indent=1)
EOF
python -c "
import nbformat; nb=nbformat.read('entries/zhong-2026/reproduce_zhong_2026.ipynb',4)
import uuid
for c in nb.cells:
    if 'id' not in c: c['id']=uuid.uuid4().hex[:8]
nbformat.write(nb,'entries/zhong-2026/reproduce_zhong_2026.ipynb')
"; git diff --stat
```

```
<stdin>:52: MissingIDFieldWarning: Cell is missing an id field, this will become a hard error in future nbformat versions. You may want to use `normalize()` on your notebooks before validations (available since nbformat 5.1.4). Previous versions of nbformat are fixing this issue transparently, and will stop doing so in the future.
/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/nbformat/validator.py:434: MissingIDFieldWarning: Cell is missing an id field, this will become a hard error in future nbformat versions. You may want to use `normalize()` on your notebooks before validations (available since nbformat 5.1.4). Previous versions of nbformat are fixing this issue transparently, and will stop doing so in the future.
  _validate(nbdict, ref, version, version_minor, relax_add_props)
 entries/zhong-2026/chunking.py                |   55 +-
 entries/zhong-2026/reproduce_zhong_2026.ipynb |  138 +-
 tools/agent_run.py                            |   63 +-
 tools/archives/dryad.py                       |   46 +-
 tools/backfill_summaries.py                   |   15 +-
 tools/blind.sh                                |    2 +-
 tools/build_dryad_targets.py                  |  109 -
 tools/build_figshare_targets.py               |  127 -
 tools/build_openneuro_targets.py              |  208 --
 tools/build_reuse_targets.py                  |   60 +-
 tools/build_site.py                           | 4117 ++++++++++++++++++++++---
 tools/colab.py                                |    6 +-
 tools/conversion_issue.py                     |    2 +-
 tools/entry.py                                |  200 +-
 tools/flagged.py                              |   18 +-
 tools/get_papers.sh                           |    8 +-
 tools/journals.py                             |    3 +
[... 19 more lines not kept]
```

**Agent**

Prose updated. Next: README, the reader question, and the attempt record.

**Agent calls Bash**

```bash
cd entries/zhong-2026 && python - <<'EOF'
p='README.md'; s=open(p).read()
s=s.replace("| Non-boundary neurons dip about 130 ms after the boundary-neuron peak, then ramp up | Blocked: methods underspecified |","| Non-boundary neurons dip about 130 ms after the boundary-neuron peak, then ramp up | Blocked: metadata insufficient |")
s=s.replace("| The dip and ramp are seen in most individual subjects | Blocked: methods underspecified |","| The dip and ramp are seen in most individual subjects | Blocked: metadata insufficient |")
s=s.replace("| Aligned to clip onset, the other neurons show no dip and ramp | Blocked: methods underspecified |","| Aligned to clip onset, the other neurons show no dip and ramp | Blocked: metadata insufficient |")
s=s.replace("of the other 18 sessions the population shows no clear response at clip onsets.","of the other 18 sessions the population is not time-locked to clip onsets at any shift over the session.")
open(p,'w').write(s)
EOF
grep -c "metadata insufficient" README.md; grep -n "time-locked" README.md
```

```
3
27:of the other 18 sessions the population is not time-locked to clip onsets at any shift over the session. The attempt record, with the
```

**Agent calls Write**

```json
{
 "file_path": "questions/zhong-2026.yaml",
 "content": "dandiset: \"000207\"\npaper: doi:10.7554/elife.109538\nquestions:\n- claim: methods-subjects-included\n  asked: 2026-12-08\n  question: >-\n    The criterion expects 18 subjects with encoding data in DANDI:000207 0.220216.0323, taking the\n    paper's \"four subjects out of eighteen in [41]\". The dataset holds 19 such subjects, and so do\n    [41] (\"the neural results were analyzed across 19 subjects\") and its Supplementary Table 2, which\n    lists 19 subjects with neurons and a 20th (TWH100) with psychophysics only. The claims file's own\n    link claim also expects 19. Should the first expected value be 19, with the paper's 18 recorded\n    as a discrepancy in the paper, or does the paper's 18 refer to a set the claims file should\n    name?\n  passage: >-\n    \"We have excluded four subjects out of eighteen in [41] from our analysis, because in those\n    subjects either no neurons responding to the onset of the movie were detected, or no neurons\n    responding to the onset of the cut were detected.\" (Methods E, paragraph 1.)\n  why: >-\n    With 19 subjects found and 18 expected at tolerance 0, the claim is partially reproduced even\n    though the exclusion rule, applied to the counts of [41], removes exactly four subjects and keeps\n    14 of the 18 usable ones. The 18 is matched only after this attempt sets aside TWH138, whose\n    spike times are not on its trial clock, which the paper does not say it did. Raised by the\n    round-1 verifier.\n"
}
```

```
File created successfully at: questions/zhong-2026.yaml (file state is current in your context — no need to Read it back)
```

**Agent**

Now the `verifications` format, from the schema and an existing attempt.

**Agent calls Bash**

```bash
cd ../..; grep -n -A40 '"verifications"' schemas/attempt.schema.json 2>/dev/null | head -80; ls schemas; grep -l "verifications:" attempts/*.yaml | head -3
```

```
386:    "verifications": {
387-      "type": "array",
388-      "items": {
389-        "type": "object",
390-        "additionalProperties": false,
391-        "required": [
392-          "date",
393-          "kind",
394-          "by",
395-          "results"
396-        ],
397-        "properties": {
398-          "date": {
399-            "type": "string",
400-            "format": "date"
401-          },
402-          "kind": {
403-            "enum": [
404-              "agent",
405-              "person",
[... 29 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 426,480p schemas/attempt.schema.json; grep -n -A30 "^verifications:" attempts/ashworth-2025-01.yaml | head -50
```

```
"type": "boolean"
                },
                "reason": {
                  "description": "The verifier's reason, in its own words.",
                  "type": "string"
                },
                "response": {
                  "description": "What the author changed or replied, kept apart from the verifier's reason.",
                  "type": "string"
                },
                "outcome": {
                  "description": "The outcome the verifier would give.",
                  "enum": [
                    "reproduced",
                    "partially_reproduced",
                    "not_reproduced",
                    "blocked"
                  ]
                }
              }
[... 66 more lines not kept]
```

**Agent**

Now editing the attempt record: outcomes first.

**Agent calls Bash**

```bash
python - <<'EOF'
p='attempts/zhong-2026-01.yaml'; s=open(p).read()
def rep(a,b,n=1):
    global s; assert s.count(a)==n,(a[:60],s.count(a)); s=s.replace(a,b)
rep("""    its header. TWH138 (sub-19) matches the table but its spike times are not on its trial clock.
  deviations:
  - The table is an image in the supplementary PDF and is transcribed by hand into the helper; a
    transcription error would show in the column sums, which match the header except for all cells.""",
"""    its header. The out-of-MTL boundary and event columns sum to 8 and 9, as the header says. After
    round 1 the transcription was checked again, cell by cell, against page 16 of the supplementary
    PDF (outside the notebook, by eye), and every value of the 19 rows matches, so the 943 against 985
    is a discrepancy within the table of [41], not a transcription error. The largest ratio of a file's
    units to the table's all cells is 0.65. TWH138 (sub-19) matches the table but its spike times are
    not on its trial clock.
  deviations:
  - The table is an image in the supplementary PDF and is transcribed by hand into the helper; a
    transcription error would show in the column sums, which match the header except for all cells.""")
rep("""    the excluded sets differ from the paper's.
  deviations:""","""    the excluded sets differ from the paper's, but that re-selection is not the selection of [41] (its
    chance rate is about a tenth of theirs; see fig3a-dip-after-boundary). Whether the claims file
    should expect 18 subjects when the dataset, [41] and the link claim have 19 is asked of a reader
    in questions/zhong-2026.yaml.
  deviations:""")
rep("blocked_by: methods_underspecified","blocked_by: metadata_insufficient",3)
rep("""  notes: The paper takes its boundary neurons from [41] (Methods E). Reading (1a), the classification
    of [41], cannot be run on units; the dataset has no unit classification and [41] publishes only
    per-subject counts. Reading (1b)""","""  notes: The paper takes its boundary neurons from [41] (Methods E; Results, "The authors in [41]
    identified a group of neurons"). Reading (1a), the classification of [41], cannot be run on units;
    the dataset has no unit classification and [41] publishes only per-subject counts, so the claim is
    blocked for want of those labels. Reading (1b)""")
rep("""    cells, against 2.11% and 2.26% in [41]. Following the protocol on chance levels, this selection is
    not the paper's, and the claim is blocked even though the analysis ran. Under it,""","""    cells, against 2.11% and 2.26% in [41]. Following the protocol on chance levels, this selection is
    not the paper's (a second reason to block, methods_underspecified for reading 1b), and its results
    are not evidence either way. Under it,""")
rep("""    shown, dip and ramp appear in 50 of 64 readings with lags of 220 to 490 ms. A variant""","""    shown, dip and ramp appear in 50 of 64 readings with lags of 220 to 490 ms, the dip falling within
    one bin of the end of its 500 ms search window in 8 of them (1 of 64 over all included subjects).
    At NB virtual boundaries the dip test passes in 32 of 32 readings, but the boundary trace peaks at
    700 ms or later in all 32, so the window from the dip to 1 s is too short for a ramp fit in all 32:
    the NB reference tests only the dip, and the dip test as the criterion fixes it does not separate a
    cut from no cut. A variant""")
rep("""  - The encoding clock could be shown in only 7 of 18 sessions; results are also given over those
    sessions.""","""  - The encoding clock could be shown in only 7 of 18 sessions; results are also given over those
    sessions.
  - Spike times are sorted on loading; one unit (TWH116 unit 8) is stored with 3 spikes out of order,
    by at most 4.1 ms. Sorting changed no printed result.""")
rep("""    and TWH120 shows a dip in every reading. Under the rank-matched variant""","""    and TWH120 shows a dip in every reading. Under the rank-matched variant, a choice of this attempt
    and not a reading of the paper,""")
rep("""    shown, in 6 of 8 (paired) or 0 of 8 (unpaired), and 0 of 8 for the variant. The onset trace peaks
    635 to 1995 ms after clip onset, so the dip window from the peak often runs past the 1 s end of the
    ramp fit.""","""    shown, in 6 of 8 (paired) or 0 of 8 (unpaired), and 0 of 8 for the variant. The onset trace peaks
    at 700 ms or later in 75 of 80 readings (median 845 ms), so the window from the dip to 1 s is
    shorter than 150 ms in 78 of 80 readings and too short for a fit in 32; as applied to these data
    the criterion's ramp test is degenerate. The late peak reflects a sustained rise: in the 7 sessions
    whose clock is shown the population rate rises in the 0.25 to 0.5 s bin and stays raised from
    about 0.75 s to 2 s after start_time, which equals the stimulus-on marker of the event channel in
    every clip.""")
# findings
rep("""- kind: other
  statement: In only 7 of the other 18 sessions""","""- kind: format_error
  statement: One unit, unit 8 of TWH116 (sub-10), has its spike times stored out of order (3 spikes,
    the largest step back 4.1 ms); the other 564 units are sorted.
- kind: other
  statement: In only 7 of the other 18 sessions""")
rep("""    with no onset cell in their table, has one of the strongest responses. Whether the encoding table
    and the spikes share a clock in those 11 sessions could not be shown.""","""    with no onset cell in their table, has one of the strongest responses. In those 11 sessions the
    population is not time-locked to clip onset in any shape (PSTH modulation against onsets moved by 5
    to 60 s, p 0.065 to 0.975), and no shift of the onsets over the whole session gives an onset
    contrast above 4.61, against 12.72 to 43.96 near zero shift in the other 7. The encoding start_time
    equals the stimulus-on marker of the event channel in every clip, so no constant offset relates
    the spikes and the encoding table there; whether they share a clock in those 11 sessions could not
    be shown.""")
open(p,'w').write(s)
EOF
```

```
(Bash completed with no output)
```

**Agent**

Now the round-1 `verifications` block.

**Agent calls Bash**

```bash
cat >> attempts/zhong-2026-01.yaml <<'EOF'
verifications:
- date: '2026-12-08'
  kind: agent
  by: >-
    Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
  reviewed: >-
    Round 1. The handover of the executed notebook with the conclusion cells and the summary removed,
    the helper module and the claims file, with the paper; no attempt record. The verifier tested the
    effect of unsorted spike times on window_counts on synthetic data, enumerated the eq. 1 constraint
    by hand and listed the dandiset's assets through the API. Report in
    transcripts/zhong-2026/verifier-1-report.md.
  results:
  - claim: link-zheng-table-s2
    agrees: true
    outcome: reproduced
    reason: >-
      Cell 11 matches all 19 table subjects on CBID, age and sex. No file holds more units than the
      table's all-cells count. The all-cells column sums to 943 against the 985 in the table header;
      either the transcription or the header is off, but the link criterion still passes by a wide
      margin (largest units/all_cells ratio about 0.65).
    response: >-
      Checked the transcription again, cell by cell, against page 16 of the supplementary PDF: every
      value matches, so the 943 against 985 is within the table of [41]. The notebook now also prints
      the out-of-MTL column sums (8 and 9, as the header says) and the largest units to all-cells
      ratio (0.65). Outcome unchanged.
  - claim: methods-subjects-included
    agrees: true
    outcome: partially_reproduced
    reason: >-
      Under reading (a), cell 17 excludes exactly TWH103, TWH109, TWH111 and TWH125, and keeps P64CS
      and TWH120. But cell 3 finds 19 subjects with encoding data, while the claim expects 18 with
      tolerance 0. "18 kept, 14 included" only holds after the notebook drops TWH138, which is the
      notebook's own exclusion. Under the re-selection readings (b), only 5 to 9 subjects are kept.
      Claims-file issue: the claims file's own link claim, and the archive, have 19; the paper's
      eighteen fits only if one subject was already dropped, which the paper does not say.
    response: >-
      Added the question of 18 against 19 to questions/zhong-2026.yaml for a reader; the claim is
      unchanged. The conclusion now says that setting TWH138 aside is this attempt's exclusion, and
      that reading (b) rests on a selection that is not that of [41]. Outcome unchanged.
  - claim: fig3a-dip-after-boundary
    agrees: true
    outcome: blocked
    reason: >-
      Blocked, metadata_insufficient. The archive gives no unit labels and [41] names no units, so
      reading (1a) cannot be run. Reading (1b) gives 8 to 10 boundary plus event cells, against 76 in
      [41], and its shuffle chance rate is 0.02% and 0.25% against 2.11% and 2.26%, so it is not
      [41]'s selection. Its results also rested on spike arrays the notebook found unsorted (problem
      1); cell 7 shows no population response at clip onset in 11 of 18 sessions, which points to an
      encoding-clock or spike-order problem, with offsets searched only over 12 s either way (problem
      2). The NB reference is uninformative: the NB peak falls at about 1.0 s, so the ramp is set to
      False mechanically and the dip test passes in 32 of 32 NB readings, and many dips sit at the edge
      of the 500 ms search window (problem 4).
    response: >-
      Changed blocked_by from methods_underspecified to metadata_insufficient, as the verifier gives:
      the paper uses the classification of [41], which the dataset lacks; the failed chance-level
      comparison of reading (1b) is kept in the notes as a second reason. Spike times are now sorted on
      loading, and the data check lists the unsorted units: one, TWH116 unit 8, with 3 spikes out of
      order by at most 4.1 ms; no printed result changed. Added clock checks: start_time equals the
      stimulus-on marker of the event channel in every clip; in the 11 sessions the population is not
      time-locked to clip onset in any shape (p 0.065 to 0.975) and no shift over the whole session
      gives an onset contrast above 4.61. The notebook now counts dips at the edge of the search window
      (8 of 64 over the clock-shown subjects, 1 of 64 over all) and NB readings with no ramp fit (32 of
      32), and the conclusion says the NB reference tests only the dip. Outcome unchanged.
  - claim: fig3b-individual-subjects
    agrees: true
    outcome: blocked
    reason: >-
      Blocked, metadata_insufficient. Same selection problem as fig3a. Under every (1b) reading P64CS
      is excluded, so the named-exception test cannot be run. The rank-matched variant is the author's
      own and not a reading; even there P64CS has a ramp and TWH120 has a dip, the opposite of the
      paper.
    response: >-
      Changed blocked_by to metadata_insufficient with fig3a, on which it depends. The notes now say the
      rank-matched variant is this attempt's choice and not a reading. Outcome unchanged.
  - claim: fig3c-onset-control
    agrees: true
    outcome: blocked
    reason: >-
      Blocked, metadata_insufficient. The onset selection has the same problem, and onset counts barely
      track [41] (per-subject r = 0.15 to 0.17). Across readings the non-onset trace passes in 0 to 6 of
      8 readings. The test is also degenerate here: onset peaks fall at 635 to 1995 ms, mostly about
      850 ms, so the ramp window from the dip to 1 s is often under 150 ms or empty; a peak at about
      850 ms after start_time is also unexpectedly late for onset cells, and was not examined.
    response: >-
      Changed blocked_by to metadata_insufficient with fig3a. The notebook now counts the degenerate
      ramp windows (under 150 ms in 78 of 80 readings, no fit in 32) and prints the population rate
      around clip onset in the 7 clock-shown sessions: it rises in the 0.25 to 0.5 s bin and stays raised
      from about 0.75 s, so the late peak is the top of a sustained rise; start_time is the stimulus-on
      marker, 0.9 to 1.1 s after the fixation cross. Outcome unchanged.
  - claim: fig1d-basic-capacity-four
    agrees: true
    outcome: blocked
    reason: Simulation, with no recorded data. Table I and the model equations are lost and no code is
      published.
    response: No change.
  - claim: fig1d-chunking-retrieves-six
    agrees: true
    outcome: blocked
    reason: Same as fig1d-basic-capacity-four.
    response: No change.
  - claim: eq1-new-magic-number
    agrees: true
    outcome: blocked
    reason: >-
      A derivation, which the claims file puts outside the dataset. Enumerating the claims-file
      constraint by hand for C = 4, K=1 gives 4, K=2 gives 6, K=3 with c=(2,2,2) gives 8, and K=4 is
      infeasible, so M*=8 holds arithmetically, but nothing is tested on data.
    response: No change.
  - claim: fig2b-hierarchical-retrieval
    agrees: true
    outcome: blocked
    reason: Simulation, same gaps as fig1d.
    response: No change.
  - claim: figs2-delayed-hebbian-binding
    agrees: true
    outcome: blocked
    reason: Simulation. Eq. (15) and Table I are lost.
    response: No change.
  - claim: fig4a-universal-slope
    agrees: true
    outcome: blocked
    reason: Blocked, data_missing. Published recall tables, not in any archive.
    response: >-
      Kept blocked_by other. The claims file marks these claims data elsewhere, and the protocol
      (Author, step 1.4) blocks an elsewhere claim that cannot be tested here for the reason that
      applies, never data_missing; the table is printed in a paywalled article that could not be read
      here. The disagreement on the reason is recorded here.
  - claim: fig4b-plateau-near-eight
    agrees: true
    outcome: blocked
    reason: Blocked, data_missing. Same as fig4a-universal-slope.
    response: Kept blocked_by other, as for fig4a-universal-slope.
  - claim: fig4b-three-languages
    agrees: true
    outcome: blocked
    reason: Blocked, data_missing. Same; the Hindi source also has no DOI.
    response: Kept blocked_by other, as for fig4a-universal-slope.
EOF
python -c "import yaml;d=yaml.safe_load(open('attempts/zhong-2026-01.yaml'));print(len(d['verifications'][0]['results']))"; date -u
```

```
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import yaml;d=yaml.safe_load(open('attempts/zhong-2026-01.yaml'));print(len(d['verifications'][0]['results']))
                  ~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/yaml/__init__.py", line 125, in safe_load
    return load(stream, SafeLoader)
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/yaml/__init__.py", line 81, in load
    return loader.get_single_data()
           ~~~~~~~~~~~~~~~~~~~~~~^^
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/yaml/constructor.py", line 49, in get_single_data
    node = self.get_single_node()
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/yaml/composer.py", line 36, in get_single_node
    document = self.compose_document()
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/yaml/composer.py", line 55, in compose_document
    node = self.compose_node(None, None)
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/yaml/composer.py", line 84, in compose_node
    node = self.compose_mapping_node(anchor)
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/yaml/composer.py", line 133, in compose_mapping_node
    item_value = self.compose_node(node, item_key)
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/yaml/composer.py", line 82, in compose_node
[... 28 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/zhong-2026-01.yaml",
 "offset": 100,
 "limit": 12
}
```

```
100	    included subjects, a dip and a ramp are present in all 64 readings (selection 4, cuts 2, bins 2,
101	    smoothing 2, z-score reference 2), with the boundary peak at 155 to 338 ms and lags of 75 to 490 ms,
102	    within 130 plus or minus 13 ms (or one bin) in 5 readings; at NB virtual boundaries, with the same
103	    groups, none of 32 readings shows both. Over the 3 or 4 included subjects whose encoding clock is
104	    shown, dip and ramp appear in 50 of 64 readings with lags of 220 to 490 ms, the dip falling within
105	    one bin of the end of its 500 ms search window in 8 of them (1 of 64 over all included subjects).
106	    At NB virtual boundaries the dip test passes in 32 of 32 readings, but the boundary trace peaks at
107	    700 ms or later in all 32, so the window from the dip to 1 s is too short for a ramp fit in all 32:
108	    the NB reference tests only the dip, and the dip test as the criterion fixes it does not separate a
109	    cut from no cut. A variant that is not a
110	    reading of the paper, giving each of the 14 subjects of reading (a) as many boundary neurons as
111	    [41]'s table counts, ranked by their response to cuts, shows dip and ramp in 16 of 16 readings with
```

**Agent calls Bash**

```bash
sed -i '107s/ramp fit in all 32:/ramp fit in all 32;/' attempts/zhong-2026-01.yaml && python -c "import yaml;d=yaml.safe_load(open('attempts/zhong-2026-01.yaml'));print(len(d['verifications'][0]['results']), [ (o['claim'],o.get('blocked_by')) for o in d['outcomes'][:5]])" && grep -n "—\|rather" attempts/zhong-2026-01.yaml questions/zhong-2026.yaml entries/zhong-2026/README.md | head
```

```
Exit code 1
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import yaml;d=yaml.safe_load(open('attempts/zhong-2026-01.yaml'));print(len(d['verifications'][0]['results']), [ (o['claim'],o.get('blocked_by')) for o in d['outcomes'][:5]])
                  ~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/yaml/__init__.py", line 125, in safe_load
    return load(stream, SafeLoader)
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/yaml/__init__.py", line 81, in load
    return loader.get_single_data()
           ~~~~~~~~~~~~~~~~~~~~~~^^
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/yaml/constructor.py", line 49, in get_single_data
    node = self.get_single_node()
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/yaml/composer.py", line 36, in get_single_node
    document = self.compose_document()
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/yaml/composer.py", line 55, in compose_document
    node = self.compose_node(None, None)
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/yaml/composer.py", line 84, in compose_node
    node = self.compose_mapping_node(anchor)
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/yaml/composer.py", line 133, in compose_mapping_node
    item_value = self.compose_node(node, item_key)
[... 28 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 148,152p attempts/zhong-2026-01.yaml; grep -n -E "^\s{4}.*\w: " attempts/zhong-2026-01.yaml | grep -v -E "^\s*[0-9]+:\s+-?\s*[a-z_]+: " | head
```

```
at 700 ms or later in 75 of 80 readings (median 845 ms), so the window from the dip to 1 s is
    shorter than 150 ms in 78 of 80 readings and too short for a fit in 32; as applied to these data
    the criterion's ramp test is degenerate. The late peak reflects a sustained rise: in the 7 sessions
    whose clock is shown the population rate rises in the 0.25 to 0.5 s bin and stays raised from
    about 0.75 s to 2 s after start_time, which equals the stimulus-on marker of the event channel in
150:    the criterion's ramp test is degenerate. The late peak reflects a sustained rise: in the 7 sessions
269:      Checked the transcription again, cell by cell, against page 16 of the supplementary PDF: every
281:      Claims-file issue: the claims file's own link claim, and the archive, have 19; the paper's
297:      2). The NB reference is uninformative: the NB peak falls at about 1.0 s, so the ramp is set to
304:      loading, and the data check lists the unsorted units: one, TWH116 unit 8, with 3 spikes out of
305:      order by at most 4.1 ms; no printed result changed. Added clock checks: start_time equals the
328:      8 readings. The test is also degenerate here: onset peaks fall at 635 to 1995 ms, mostly about
334:      around clip onset in the 7 clock-shown sessions: it rises in the 0.25 to 0.5 s bin and stays raised
```

**Agent calls Bash**

```bash
sed -i '150s/sustained rise: in the 7/sustained rise; in the 7/' attempts/zhong-2026-01.yaml && python -c "import yaml;d=yaml.safe_load(open('attempts/zhong-2026-01.yaml'));print(len(d['verifications'][0]['results']), [ (o['claim'],o.get('blocked_by')) for o in d['outcomes'][:5]])" && grep -n "—\|rather" attempts/zhong-2026-01.yaml questions/zhong-2026.yaml entries/zhong-2026/README.md entries/zhong-2026/chunking.py | head
```

```
13 [('link-zheng-table-s2', None), ('methods-subjects-included', None), ('fig3a-dip-after-boundary', 'metadata_insufficient'), ('fig3b-individual-subjects', 'metadata_insufficient'), ('fig3c-onset-control', 'metadata_insufficient')]
```

**Agent**

Record parses. Final clean run of the entry:

**Agent calls Bash**

```bash
grep -c "—\|rather" entries/zhong-2026/reproduce_zhong_2026.ipynb; python tools/entry.py all entries/zhong-2026 2>&1 | grep -v Warning | tail -5
```

```
0
Installed kernelspec registry-zhong-2026 in executed/zhong-2026/.venv/share/jupyter/kernels/registry-zhong-2026
0 error(s)
pass  reproduce_zhong_2026.ipynb  (366 s)
```

**Agent**

Checking the new link-cell output and that key numbers held:

**Agent calls Bash**

```bash
python -c "
import json;nb=json.load(open('executed/zhong-2026/reproduce_zhong_2026.ipynb'))
for i,c in enumerate(nb['cells']):
  if c['cell_type']=='code':
    t=''.join(''.join(o.get('text','')) for o in c.get('outputs',[]))
    for l in t.splitlines():
      if any(k in l for k in ['table sums','largest ratio','not shown: time','it is shown','chance rate','verdicts over','NB readings','all readings:','out of order','start_time','run time']): print(i,l)
"; python tools/entry.py check entries/zhong-2026 2>&1 | grep -v Warning | tail -3; date -u
```

```
3 units whose spike times are stored out of order: 1 of 565; TWH116 unit 8: 3 spikes out of order, largest step back 4.1 ms
3 clip start_time against the nearest stimulus-on marker (code 1) of acquisition/events: largest difference 0.000 ms over 1710 clips; stimulus-on markers per session [450]
3 start_time minus fixcross_time: 0.900 to 1.100 s; next fixation cross after a clip's stop_time: 0.002 to 217.519 s
9 sessions where the clock is not shown: time-locking p below 0.05 in 0 of 11 (p 0.065 to 0.975); largest |t| over the whole-session scan 3.5 to 4.61, never at a shift within 1 s of zero: True
9 sessions where it is shown: time-locking p 0.005 at most; largest |t| 12.72 to 43.96 at shifts -0.07877025000000004 to 0.509091 s
14 table sums: all cells 943 (header says 985), boundary MTL 42 (42), event MTL 36 (36), boundary outside MTL 8 (8), event outside MTL 9 (9), onset 76 (76); dataset units 565 ([41]: 580 MTL)
14 largest ratio of dataset units to the table's all cells: 0.67 (TWH117)
19 chance rate of boundary (soft) cells: mean 0.02% (range 0.00 to 0.18%), [41]: 2.11%
19 chance rate of event (hard) cells: mean 0.25% (range 0.00 to 1.09%), [41]: 2.26%
24 clock shown: verdicts over 64 readings {'partial': 50, 'not': 14}; lag 220 to 490 ms; readings with dip and ramp 50; subjects 3 to 4; dip within one bin of the end of its 500 ms search window (no local minimum inside it) in 8
24 included: verdicts over 64 readings {'partial': 59, 'reproduced': 5}; lag 75 to 490 ms; readings with dip and ramp 64; subjects 5 to 9; dip within one bin of the end of its 500 ms search window (no local minimum inside it) in 1
27 NB readings with dip and ramp: 0 of 32 ; lag range 300 to 490 ms
27 NB readings with a dip: 32 of 32; with the boundary peak at 700 ms or later: 32; with no ramp fit because the window from the dip to 1 s holds under two bins (slope NaN): 32
35 all readings: onset peak at 700 ms or later in 75 of 80 (median 845 ms); ramp window from the dip to 1 s shorter than 
[... 3 more lines not kept]
```

**Agent**

The largest units ratio prints as 0.67 (TWH117), not 0.65. Correcting my text:

**Agent calls Bash**

```bash
grep -n "0\.65" attempts/zhong-2026-01.yaml; sed -i 's/units to the table.s all cells is 0.65\./units to the table'"'"'s all cells is 0.67 (TWH117)./; s/ratio (0.65)\. Outcome unchanged\./ratio (0.67, TWH117). Outcome unchanged./' attempts/zhong-2026-01.yaml; grep -n "0\.6[57]" attempts/zhong-2026-01.yaml; python -c "import yaml;yaml.safe_load(open('attempts/zhong-2026-01.yaml'))" && python tools/entry.py check entries/zhong-2026 2>&1 | tail -1
```

```
53:    units to the table's all cells is 0.65. TWH138 (sub-19) matches the table but its spike times are
267:      margin (largest units/all_cells ratio about 0.65).
272:      ratio (0.65). Outcome unchanged.
53:    units to the table's all cells is 0.67 (TWH117). TWH138 (sub-19) matches the table but its spike times are
267:      margin (largest units/all_cells ratio about 0.65).
272:      ratio (0.67, TWH117). Outcome unchanged.
0 error(s)
```

**Agent**

I've revised zhong-2026-01 for round 1. The entry re-ran cleanly with `python tools/entry.py all entries/zhong-2026` (notebook passes in about 6 minutes) and `check` reports 0 errors. Nothing is committed.

**Outcome changes**
- **fig3a, fig3b, fig3c**: still blocked, but the reason is now `metadata_insufficient` instead of `methods_underspecified`, as the verifier gave it. The paper uses the boundary and onset neurons that Zheng et al. classified, and the dataset doesn't say which units those are. My own re-selection's chance rate is about a tenth of theirs, so it isn't their selection; the notes keep that as a second reason.
- **All other outcomes are unchanged.** The verifier agreed with the outcome of all 13 claims.

**Added or corrected, by verifier point**
1. **Unsorted spike times:** only one unit of 565 is affected (TWH116 unit 8: 3 spikes out of order, by at most 4.1 ms). The helper now sorts spike times on loading, and the data check prints this. No printed result changed. I added it as a `format_error` finding.
2. **No onset response in 11 sessions:**
   - The data check now shows that `start_time` equals the stimulus-on marker in the session's event channel for every clip, and that the fixation cross comes 0.9 to 1.1 s before it.
   - In those 11 sessions the population is not time-locked to clip onset in any way (p 0.065 to 0.975).
   - Shifting the onsets across the whole session never gives an onset contrast above 4.61. The other 7 sessions reach 12.72 to 43.96 near zero shift.
   - So no constant offset explains it, and I still can't tell whether those sessions share the trial clock. The finding is updated.
3. **Re-selection results:** the conclusions now say they are not evidence either way.
4. **NB reference:** the notebook now counts dips at the edge of the search window (8 of 64 over the subjects whose clock is shown, 1 of 64 over all included) and the NB readings where no ramp can be fitted (32 of 32). The text says this reference tests only the dip.
5. **Late onset peak:** in the 7 sessions whose clock is shown, the population rate rises 0.25 to 0.5 s after onset and stays raised from about 0.75 s. The peak near 850 ms is the top of that sustained rise. The ramp window is under 150 ms in 78 of 80 readings, so the criterion's ramp test doesn't work on these data, and the notes say so.
6. **Table S2 sums:** I checked my transcription cell by cell against page 16 of Zheng et al.'s supplementary PDF, outside the notebook. Every value matches, so the 943 against 985 is a mismatch inside their table. The out-of-brain-region column sums (8 and 9) now print and match their headers.
9. **18 vs 19 subjects:** this is now a reader question in `questions/zhong-2026.yaml`. The claim itself is unchanged.

**Not done, and why**
- **Figure 4 claims:** I kept `blocked_by: other`. The verifier would give `data_missing`, but the claims file marks these claims `data: elsewhere`, and the protocol forbids `data_missing` for those. The disagreement is recorded in the verifications.
- **Verifier points 7 and 8** needed no change.
- I also wrote README and notebook text to match, and recorded round 1 under `verifications` for all 13 claims.

## End of run

49 turns, 19 minutes, $2.90 at API prices, result: success.
