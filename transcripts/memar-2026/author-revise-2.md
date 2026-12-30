# memar-2026 · author-revise-2 · run 52466839327

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/memar-2026/verifier-2-report.md; ls -la entries/memar-2026 entries/memar-2026/* transcripts/memar-2026 questions paper | head -120
```

**Agent calls Bash**

```bash
wc docs/protocol.md; grep -n '^#' docs/protocol.md; grep -n -i 'round' docs/protocol.md | cut -c1-400
```

```
Tue Dec 29 07:02:20 UTC 2026
**Round 2 verification: memar-2026-01**

There are 20 claims and 20 outcomes: 11 iEEG claims tested and 9 EEG claims blocked. I agree with every outcome. Many quoted figures come from an earlier execution and do not match the current outputs, but none of the mismatches flips an outcome. The only `critical` finding should be `major`.

Cell indices count all cells from 0. "Main", "mask" and "surr" are the three notebooks.

## 1. Outcomes and assumptions

| Claim | Agree | Outcome and basis | Assumption |
|---|---|---|---|
| intra-ieeg-mean | yes | reproduced: 0.602 (a), 0.571 (b); five seeds 0.598 to 0.602 (main 16, 18) | Flagged. Reasonable, but neither the notes nor main 19 says what the outcome rests on (event reading a, m = 1.0). |
| table2-ieeg-intra-subjects | yes | partially reproduced: 8 of 12 (b), 4 of 12 (a) (main 21) | Stated. Reading (b) is allowed by the claims file but is the weaker one: the Methods say the data "were preprocessed (…) and were segmented", and `smr.py` calls (a) "the paper's order". Under (a) the outcome would be not reproduced. |
| cross-ieeg-mean | yes | reproduced: 0.350 to 0.358 (a); 0.315 to 0.319 (b) is outside (main 24) | Stated, reasonable |
| table2-ieeg-cross-subjects | yes | not reproduced: 0 or 1 of 12 under all eight readings (main 27) | Stated, reasonable |
| cross-below-intra-ieeg | yes | reproduced under (a); partial under (b) (main 30) | Stated, reasonable |
| fig4a-mask-sweep-ieeg | yes | reproduced: falls at every step under (a), 12 of 12 subjects (mask 6) | **Not flagged.** The full sweep was run only under (a), so it should be `assumed: true`. |
| full-mask-above-zero-ieeg | yes | reproduced, 12 of 12 (surr 14) | Stated, reasonable |
| fig5a-coverage-ieeg | yes | not reproduced: Local is below Non-local under both readings (mask 11) | Stated for events. The seed fragility is not stated (section 3). |
| surrogate-ieeg | yes | reproduced under (a), (a) end-matched and (b) (surr 8) | Not flag
[... 201 more lines not kept]
```

```
Exit code 1
bwrap: Can't get type of source .git/config.worktree.lock: No such file or directory
```

**Agent calls Bash**

```bash
wc docs/protocol.md; grep -n '^#' docs/protocol.md; ls transcripts/memar-2026 questions/memar* claims/memar* attempts/memar* records/memar* 2>/dev/null; git ls-files | grep -i memar
```

```
779  7875 47547 docs/protocol.md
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
370:### 2. Check the data against its description
385:### 3. Write the entry
470:### 4. Lock, check and run
490:### 5. Record the attempt
599:### 6. Hand over for verification
637:## Repeat attempts
703:## Local and remote datasets
726:## Verifier
730:### Round 1: without the author's conclusions
[... 41 more lines not kept]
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
3	Version: `pilot-18`. Record this version in the attempt's provenance.
4	
5	This is what agents, or people, do to attempt a target and deposit the
6	result. A target is a dataset in a public archive and a paper it names. How
7	each archive's datasets are named, versioned and read is in
8	[archives.md](archives.md); the examples here are from DANDI, the first. It is written from the pilot attempts
9	([pilot notes](pilot-notes.md)); the reasons for the rules are there.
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
[... 760 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/memar-2026-01.yaml",
 "allow_large": true
}
```

```
1	schema_version: 3
2	id: memar-2026-01
3	datasets:
4	- archive: dandi
5	  id: '000055'
6	  version: 0.220127.0436
7	  doi: 10.48324/dandi.000055/0.220127.0436
8	  relation: reuses
9	paper: doi:10.48550/arxiv.2606.11415
10	date: 2026-11-21
11	entry: memar-2026
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-5
19	    protocol: pilot-18
20	  runner:
[... 518 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/memar-2026; cat README.md entry.yaml; python3 - <<'E'
import json
for f in ['reproduce_memar_2026','masking_coverage','surrogates_lagged']:
    nb=json.load(open(f+'.ipynb'))
    for i,c in enumerate(nb['cells']):
        print(f'\n#### {f} [{i}] {c["cell_type"]} {c["metadata"].get("tags","")}'); print(''.join(c['source']))
E
ls -la ../../executed/memar-2026 ../../executed 2>&1 | head -30; nproc; free -g
```

```
<persisted-output>
Output too large (55.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/613297f8-3130-4f50-aea2-4fb04c39e8ba/tool-results/b4ufan524.txt

Preview (first 2KB):
# Ostadsharif Memar & Dehghani (2026) on AJILE12, dandiset 000055

Tests the iEEG findings of [Ostadsharif Memar & Dehghani (2026)](https://doi.org/10.48550/arxiv.2606.11415),
"Spatially Masked Regression Reveals Local and Distributed Predictability in Electrophysiological
Recordings", on [DANDI:000055](https://dandiarchive.org/dandiset/000055/0.220127.0436) (AJILE12), which
holds the intracranial recordings and wrist movement events of the paper's 12 subjects. The paper's
scalp EEG dataset is not in the dandiset. The trials are built from the `ReachEvents` times: in three
files the `reaches` table is offset from the recording's clock by the session's start time.

| Claim | Outcome |
|---|---|
| Intra-subject iEEG DistCorr 0.553 ± 0.068 | Reproduced |
| Intra-subject values per subject (Table II) | Partially reproduced |
| Cross-subject iEEG DistCorr 0.389 ± 0.064 | Reproduced (on preprocessing before segmentation) |
| Cross-subject values per subject (Table II) | Not reproduced |
| Cross-subject below intra-subject | Reproduced (on preprocessing before segmentation) |
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/memar-2026/smr.py
```

```
Exit code 1
cat: entries/memar-2026/smr.py: No such file or directory
```

**Agent calls Bash**

```bash
cd  F=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/613297f8-3130-4f50-aea2-4fb04c39e8ba/tool-results/b4ufan524.txt; head -c 28000 $F | tail -c 26200
```

```
ipynb` (data check,
intra-subject and cross-subject), `masking_coverage.ipynb` and `surrogates_lagged.ipynb`. The
helper `smr.py` holds the loading, preprocessing, model and measures, with the source of every
parameter. The attempt record is [`attempts/memar-2026-01.yaml`](../../attempts/memar-2026-01.yaml).
schema_version: 1
name: memar-2026
type: reproduction
title: Spatially masked regression on AJILE12 iEEG (Ostadsharif Memar and Dehghani 2026)
description: Tests the iEEG findings of Ostadsharif Memar and Dehghani (2026) on AJILE12, dandiset
  000055, which holds the intracranial recordings and wrist movement events of the paper's 12
  subjects. It fits the spatially masked linear reconstruction model to 2 s trials around movement
  events and tests intra-subject and cross-subject reconstruction, the effect of masking the local
  neighbourhood, electrode coverage, surrogate data and lagged predictors. The paper's scalp EEG
  data are not in the dandiset.
license: Apache-2.0
python: "3.13"
notebooks:
- path: reproduce_memar_2026.ipynb
  title: Intra-subject and cross-subject reconstruction of AJILE12 iEEG
  runtime_minutes: 45
[... 412 more lines not kept]
```

**Agent calls Bash**

```bash
cd  F=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/613297f8-3130-4f50-aea2-4fb04c39e8ba/tool-results/b4ufan524.txt; tail -c +28001 $F
```

```
aper's own values are 0.70 and 0.164 for iEEG, 0.86 and
0.125 for EEG).

#### reproduce_memar_2026 [33] code 
for prep in ("a", "b"):
    intra = INTRA[prep].mean()
    for key in [k for k in CROSS if k[0] == prep]:
        cr = CROSS[key].mean()
        print(f"{key}: intra {intra:.3f}, cross {cr:.3f}, ratio {cr / intra:.2f}, difference {intra - cr:.3f}")

#### reproduce_memar_2026 [34] markdown 
## Summary

| Claim | Outcome |
|---|---|
| intra-ieeg-mean | reproduced (0.602 ± 0.057, preprocessing a; 0.571 ± 0.065, b) |
| table2-ieeg-intra-subjects | partially reproduced (8 of 12 within tolerance, preprocessing b; 4 of 12, a) |
| cross-ieeg-mean | reproduced on preprocessing a (0.352 ± 0.105); 0.315 under b |
| table2-ieeg-cross-subjects | not reproduced (0 or 1 of 12 under every reading) |
| cross-below-intra-ieeg | reproduced on preprocessing a |
[... 468 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "entries/memar-2026/smr.py"
}
```

```
1	"""Loading and measures for testing Ostadsharif Memar & Dehghani (2026), "Spatially Masked
2	Regression", on AJILE12 (DANDI:000055).
3	
4	Where each parameter comes from:
5	
6	- Trials. 2 s windows centred on each wrist movement event of processing/behavior/ReachEvents,
7	  every session of a subject pooled. Claims file, opening comment, "Which movement events",
8	  reading (a), and "Which recording days". The `reaches` table holds the same times within 1 ms
9	  except in three files, where every one of its times is later by the time from 19:00 of the
10	  previous day to the session start (8.1 to 8.5 h) and events fall after the recording's end; the
11	  clock check in the main notebook shows that ReachEvents is on the recording's clock there.
12	- Preprocessing. The steps and their order are the paper's (Methods II A a): DC removal and linear
13	  detrending, 0.5 to 150 Hz Butterworth band-pass, 60 Hz notch, 120 Hz low-pass, |z| > 5 replaced
14	  by the channel median, common average reference, per-channel z-scoring across time. Filter
15	  orders (4th-order Butterworth, zero phase with filtfilt; notch Q = 30) are the paper's code
16	  (utils.preprocess_iEEG), which the claims file read. The code's median filter and Hilbert
17	  envelope are left out, as the claims file says.
18	  Where preprocessing is applied is open (claims file, readings a and b):
19	  (a) `continuous`: the paper's order (preprocess, then segment). The whole recording is 16 GB a
20	      file, so each event is read with 5 s of padding on each side, filtered, and cut to its
[... 739 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; lscpu | grep -E 'Model name|Flags' | cut -c1-60; lscpu | grep -o avx512f | head -1; cd executed/memar-2026; cat .clean-run.json result.json; python3 - <<'E'
import json
for f in ['reproduce_memar_2026','masking_coverage','surrogates_lagged']:
    nb=json.load(open(f+'.ipynb'))
    for i,c in enumerate(nb['cells']):
        if c['cell_type']!='code': continue
        s=''
        for o in c['outputs']:
            s+=''.join(o.get('text',o.get('data',{}).get('text/plain','')))
        if f.startswith('repro') and i==3: s=s[:15000].split('Everything the first')[0]
        print(f'\n#### {f} [{i}]\n{s}')
E
```

```
<persisted-output>
Output too large (48KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/613297f8-3130-4f50-aea2-4fb04c39e8ba/tool-results/bzga1hjqh.txt

Preview (first 2KB):
Tue Dec 29 07:02:47 UTC 2026
Model name:                              AMD EPYC 9V45 96-Co
Flags:                                   fpu vme de pse tsc 
avx512f
{
 "entry": "memar-2026",
 "hash": "a88c37645d78c923383438ed833997e398be16b716f251bc9eefe4721507e04f",
 "finished": 1798525947,
 "results": [
  {
   "notebook": "reproduce_memar_2026.ipynb",
   "ok": true,
   "seconds": 3941,
   "sha256": "7428ba28ae3505d4df8c20c1f00b97f4edaaca956bd10007f6938e012c56353d"
  },
  {
[... 47 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "def \|add_parser\|add_argument\|fresh\|timeout\|clean-run\|stamp" tools/entry.py | head -150; git diff --stat | tail -3; ls claims/memar-2026.yaml; sed -n 1,140p claims/memar-2026.yaml
```

```
Exit code 2
grep: tools/entry.py: No such file or directory
 tools/social_card.html              |   34 +-
 tools/stage_files.py                |   28 +
 46 files changed, 3907 insertions(+), 742 deletions(-)
ls: cannot access 'claims/memar-2026.yaml': No such file or directory
sed: can't read claims/memar-2026.yaml: No such file or directory
```

**Agent calls Bash**

```bash
cd  F=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/613297f8-3130-4f50-aea2-4fb04c39e8ba/tool-results/bzga1hjqh.txt; tail -c +1500 $F | head -c 27000 | cut -c1-900
```

```
n_differ  epochs  sleep_rest_n  inactive_n  sleep_rest_h  inactive_h
sub-01/sub-01_ses-3_behavior+ecephys.nwb 43200000        94 500.0    0.000001 volts 24.000000            0.0      156           156    85          0      0     94                  0                 0                       0.001         0    1427           293          15      9.784074    0.498417
sub-01/sub-01_ses-4_behavior+ecephys.nwb 43200000        94 500.0    0.000001 volts 24.000000            0.0      196           196    91          0      0     94                  0                 0                       0.001         0    1431           253          20      8.347898    0.665454
sub-01/sub-01_ses-5_behavior+ecephys.nwb 43200000        94 500.0    0.000001 volts 24.000000            0.0      199           199    91          0      0     94                  0                 0                       0.001         0    1431           331          20     11.053176    0.666731
sub-01/sub-01_ses-7_behavior+ecephys.nwb 27858793        94 500.0    0.000001 volts 15.477107            0.0      190           190    91          0      0     94                132                 0                   30682.415       190     920             0           2      0.000000    0.067963
sub-02/sub-02_ses-3_behavior+ecephys.nwb 43200000        86 500.0    0.000001 volts 24.000000            0.0       51            51    85          0     86      0                  0                 0                       0.001         0    1435           526          11     17.457306    0.367630
sub-02/sub-02_ses-4_behavior+ecephys.nwb 43200000        86 500.0    0.000001 volts 24.000000            0.0       94            94    85          0     86      0                  0                 0                       0.001         0    1431           433          29     14.411296    0.965787
sub-02/sub-02_ses-5_behavior+ecephys.nwb 43200000        86 500.0    0.000001 volts 24.000000            0.0       82            82    81      
[... 183 more lines not kept]
```

**Agent calls Bash**

```bash
cd  F=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/613297f8-3130-4f50-aea2-4fb04c39e8ba/tool-results/bzga1hjqh.txt; tail -c +28400 $F | cut -c1-900
```

```
0.368         0.362         0.362  0.483
 sub-03         0.350         0.359         0.329         0.311         0.338         0.338         0.323         0.323  0.440
 sub-04         0.254         0.247         0.260         0.272         0.222         0.222         0.221         0.221  0.325
 sub-05         0.272         0.261         0.273         0.277         0.239         0.239         0.243         0.243  0.509
 sub-06         0.298         0.315         0.297         0.312         0.266         0.266         0.299         0.299  0.285
 sub-07         0.469         0.477         0.460         0.472         0.415         0.415         0.433         0.433  0.415
 sub-08         0.271         0.292         0.272         0.295         0.261         0.261         0.248         0.248  0.377
 sub-09         0.325         0.262         0.303         0.285         0.275         0.275         0.274         0.274  0.409
 sub-10         0.333         0.348         0.337         0.350         0.291         0.291         0.311         0.311  0.363
 sub-11         0.352         0.365         0.353         0.351         0.340         0.340         0.333         0.333  0.395
 sub-12         0.645         0.638         0.632         0.625         0.481         0.481         0.474         0.474  0.340
SD across electrodes per subject (preprocessing a, all, paired): [0.169, 0.173, 0.166, 0.127, 0.13, 0.147, 0.199, 0.156, 0.148, 0.186, 0.176, 0.156]
SD across electrodes per subject (preprocessing b, all, paired): [0.132, 0.159, 0.162, 0.107, 0.095, 0.15, 0.186, 0.136, 0.143, 0.157, 0.162, 0.178]
Table II SD across electrodes: [0.007, 0.013, 0.012, 0.006, 0.016, 0.004, 0.01, 0.013, 0.01, 0.007, 0.014, 0.006]


#### reproduce_memar_2026 [27]
('a', 'all', 'paired'): 0 of 12 within tolerance []; Spearman rho 0.31 (p = 0.319); range 0.254 to 0.645
('a', 'all', 'concat'): 1 of 12 within tolerance ['sub-01']; Spearman rho 0.17 (p = 0.587); range 0.247 to 0.638
('a', 'val', 'paired'): 0 
[... 272 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n "def \|add_parser\|add_argument\|fresh\|timeout\|clean-run" tools/entry.py | head -120; grep -n "fig5a" -A45 claims/memar-2026.yaml | head -120; tail -60 claims/memar-2026.yaml; cat transcripts/memar-2026/author-revise-1-report.md
```

```
25:`run` builds a fresh virtual environment from the lock file and executes each
30:A run that passes leaves a stamp beside the executed copies (.clean-run.json):
33:so, without executing anything; --fresh executes all the same.
68:STAMP = ".clean-run.json"                 # beside the executed copies: what they were made from (entry_hash)
80:    def __init__(self):
83:    def error(self, where, message: str) -> None:
88:def dataset_id(record: dict) -> str | None:
97:def dataset_ids(record: dict) -> list[str]:
102:def claims_paths() -> list[Path]:
108:def claims_target(data: dict) -> tuple:
113:def lookup(index: dict, attempt: dict):
122:def schema(name: str) -> Draft202012Validator:
133:def _parsed(text: str):
141:def _schema_errors(text: str, schema_name: str) -> tuple[str, ...]:
147:def load(report: Report, path: Path):
155:def validate(report: Report, path: Path, schema_name: str) -> dict | None:
164:def _plain(value):
175:def code_of(notebook_path: Path) -> str:
182:def check(entry_dir: Path) -> Report:
475:def _local_data(code: str, start: int) -> bool:
[... 202 more lines not kept]
```

**Agent calls Bash**

```bash
cd  date -u; sed -n 590,730p tools/entry.py; ls executed/memar-2026/.venv/bin | head -30; ls executed/memar-2026/.venv; git status --short | head -5; echo $TMPDIR; df -h $TMPDIR | tail -1
```

```
Tue Dec 29 07:03:23 UTC 2026
            print(f"  {d}", file=sys.stderr)
        return 1
    print(f"{entry_dir.name}: every claim prints the same on Python {version}; entry.yaml and the lock now use it")
    return 0


def file_hash(path: Path) -> str:
    import hashlib
    return hashlib.sha256(path.read_bytes()).hexdigest()


def entry_hash(entry_dir: Path) -> str:
    """A hash of everything a run of the entry's notebooks reads from the repository: every file of the entry (its
    notebooks, helpers, lock and entry.yaml, which names the Python and the dataset versions), the packages `run`
    adds, and RUN_VERSION. Two runs from the same hash execute the same code on the same data versions."""
    import hashlib
    h = hashlib.sha256(f"run {RUN_VERSION}; harness {' '.join(HARNESS)}; python {python_of(entry_dir)}\n".encode())
    for path in sorted(p for p in entry_dir.rglob("*") if p.is_file()):
        rel = path.relative_to(entry_dir)
[... 165 more lines not kept]
```

**Agent calls Bash**

```bash
cd  P=executed/memar-2026/.venv/bin/python; ls -la $P; cat > $TMPDIR/prof.py <<'E'
import sys,time; sys.path.insert(0,'entries/memar-2026')
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
import smr,numpy as np
a=[x for x in smr.assets() if x['path'].startswith('sub-07/')]
f=smr.open_nwb(a[0]['asset_id']); d=f['acquisition/ElectricalSeries/data']; print(d.shape,d.chunks,d.compression,d.dtype)
r=np.random.randn(6000,94)
t=time.time(); smr.filter_steps(r); print('filter 1 event',time.time()-t)
t=time.time(); i=5000000; x=d[i:i+6000]; print('read 1',time.time()-t)
for w in (32,48):
    c0=os.times(); t=time.time(); s=smr.load_session(a[1 if w==32 else 2]['asset_id'],w); c=os.times()
    print(w,s['a'].shape,round(time.time()-t,1),'cpu',round(c.children_user+c.children_system-c0.children_user-c0.children_system,1),flush=True)
E
$P $TMPDIR/prof.py; date -u
```

```
lrwxrwxrwx 1 runner runner 54 Dec 29 03:50 executed/memar-2026/.venv/bin/python -> /opt/hostedtoolcache/Python/3.13.18/x64/bin/python3.13
(43200000, 64) (84375, 1) gzip float32
filter 1 event 0.03142285346984863
read 1 1.374478816986084
32 (112, 64, 1000) 10.4 cpu 24.0
48 (199, 64, 1000) 16.0 cpu 46.9
Tue Dec 29 07:03:57 UTC 2026
```

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/edit1.py <<'E'
p='entries/memar-2026/smr.py'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r('''    a = xs.transpose(1, 0, 2).reshape(xs.shape[1], -1)
    c = xd.transpose(1, 0, 2).reshape(xd.shape[1], -1)
    L = min(a.shape[1], c.shape[1])
    a, c = a[:, :L].astype(np.float32), c[:, :L].astype(np.float32)
    a = a - a.mean(1, keepdims=True)
    c = c - c.mean(1, keepdims=True)
    return (a @ c.T) / np.outer(np.linalg.norm(a, axis=1), np.linalg.norm(c, axis=1))
''','''    # Every trial has the same length, so the common length is the first min(R_s, R_s') trials. The
    # sums are accumulated trial by trial, which needs no copy of the concatenated series.
    r = min(len(xs), len(xd))
    L = r * xs.shape[2]
    sa, sc = np.zeros(xs.shape[1]), np.zeros(xd.shape[1])
    qa, qc = np.zeros_like(sa), np.zeros_like(sc)
    acc = np.zeros((len(sa), len(sc)))
    for t in range(r):
        a, c = xs[t].astype(np.float64), xd[t].astype(np.float64)
        sa += a.sum(1)
        sc += c.sum(1)
        qa += (a * a).sum(1)
        qc += (c * c).sum(1)
        acc += a @ c.T
    cov = acc - np.outer(sa, sc) / L
    return cov / np.sqrt(np.outer(qa - sa ** 2 / L, qc - sc ** 2 / L))
''')
r('''    dur = f["intervals/epochs/stop_time"][:] - f["intervals/epochs/start_time"][:]
''','''    dur = f["intervals/epochs/stop_time"][:] - f["intervals/epochs/start_time"][:]
    agree = np.abs(diff)[np.abs(diff) <= 0.01]
''')
r('''                label_set=sorted(set(labels)))
''','''                max_diff_agreeing_s=float(agree.max()) if len(agree) else np.nan,
                gigabytes=es["data"].shape[0] * es["data"].shape[1] * es["data"].dtype.itemsize / 1e9,
                label_set=sorted(set(labels)), labels=labels, durations=dur)
''')
open(p,'w').write(s)
E
python3 $TMPDIR/edit1.py
cat > $TMPDIR/t1.py <<'E'
import sys,time; sys.path.insert(0,'entries/memar-2026')
import smr,numpy as np
rng=np.random.default_rng(0)
a=rng.normal(size=(12,5,1000)).astype('f4')+.3; b=rng.normal(size=(9,7,1000)).astype('f4'); b[:, :5]+=a[:9]
A=a[:9].transpose(1,0,2).reshape(5,-1);B=b.transpose(1,0,2).reshape(7,-1)
print('concat max err',abs(np.corrcoef(A,B)[:5,5:]-smr.corr_matrix_concat(a,b)).max())
t=time.time(); sv=smr.survey(); print('survey s',time.time()-t)
d=np.concatenate(sv.durations.values); l=np.array(sum(sv.labels,[]))
print('GB',sv.gigabytes.sum()); print('all q',np.quantile(d,[0,.05,.5,.95,1]),len(d))
for k in ('Sleep/rest','Inactive'): x=d[l==k]; print(k,len(x),np.quantile(x,[0,.05,.5,.95,1]),x.mean())
u,c=np.unique(l,return_counts=True)
for k in u[np.argsort(-c)][:30]: print(repr(k),(l==k).sum(),np.median(d[l==k]),d[l==k].max())
print('longest',[(l[i],round(d[i])) for i in np.argsort(-d)[:8]]); print('hist',np.unique(d.round(-1),return_counts=True)[0][:20])
print(sv[sv.n_differ>0][['path','n_differ','max_diff_agreeing_s']]); print('max agree',sv.max_diff_agreeing_s.max())
E
P=executed/memar-2026/.venv/bin/python; $P $TMPDIR/t1.py; date -u
grep -n "0.007\|segmented\|preprocessed (" paper/*.txt | cut -c1-600 | head -20
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/dev.py <<'E'
import os,sys,time,zlib,pickle
for v in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS"): os.environ[v]="1"
sys.path.insert(0,'entries/memar-2026')
import smr,numpy as np
SUB=[f"sub-{i:02d}" for i in range(1,13)]
seed=lambda c: zlib.crc32(f"memar-2026/{c}".encode())
t=time.time(); D={}
for s in SUB:
    D[s]=smr.drop_uncoordinated(smr.load_subject(s,readings=("b",)))
print('load',time.time()-t,flush=True)
def run_all(m,rng,workers,**kw):
    ks=rng.integers(2**63,size=12)
    jobs=[(smr.run_smr,(D[s]["b"],smr.neighbours(D[s]["xyz"]),m,np.random.default_rng(k)),dict(decim=10,max_epoch=200,**kw)) for s,k in zip(SUB,ks)]
    return np.array([r["dc"].mean() for r in smr.parallel(jobs,workers)])
out={}
for i,add in enumerate((1000,2000,3000,4000)):
    g=seed("fig5a-coverage-ieeg")+1+add; rng=np.random.default_rng(g)
    t=time.time(); l=run_all(0.0,rng,4 if i%2==0 else 3,mode="local",split_seed=g%2**32); t1=time.time()-t
    n=run_all(1.0,rng,4 if i%2==0 else 3,split_seed=g%2**32)
    out[add]=(l,n); print(add,'local %.4f nonlocal %.4f diff %+.4f n_above %d'%(l.mean(),n.mean(),l.mean()-n.mean(),(l>n).sum()),round(t1),round(time.time()-t),flush=True)
pickle.dump(out,open(os.environ['TMPDIR']+'/dev.pkl','wb'))
E
executed/memar-2026/.venv/bin/python $TMPDIR/dev.py 2>&1 | grep -v Warn; date -u
```

**Agent calls Bash**

```bash
cd  grep -a -n "segmented\|Movement-related\|movement event\|TABLE II\|0\.340" paper/*.txt | cut -c1-500 | head -20; ls questions/memar* 2>&1; sed -n 1,95p claims/memar-2026.yaml
```

```
z = np.abs((x - mean) / std)
load 906.3285884857178
LLVM ERROR: Symbol not found: __gufunc__._ZN4dcor14_fast_dcov_avl26_generate_rowwise_internal12_3clocals_3e53_rowwise_distance_covariance_sqr_avl_generic_internalB4v102B52c8tJTIeFImbKsAWlBR0FJMfbgsMFGDwYEQhVCwwAMEsTAA_3d_3dE5ArrayIdLi1E1A8readonly7alignedE5ArrayIdLi1E1A8readonly7alignedEb5ArrayIdLi1E1A7mutable7alignedE
a process was killed; 8 jobs run again, 3 at a time
1000 local 0.5662 nonlocal 0.5683 diff -0.0021 n_above 4 108 182
2000 local 0.5670 nonlocal 0.5684 diff -0.0014 n_above 4 78 156
3000 local 0.5639 nonlocal 0.5662 diff -0.0023 n_above 4 67 138
4000 local 0.5638 nonlocal 0.5669 diff -0.0031 n_above 4 79 157
Tue Dec 29 07:31:27 UTC 2026
```

Result: not kept, because it reads the paper's text.

**Agent**

Under preprocessing (b), Local stays below Non-local for all four extra seeds, by 0.0014 to 0.0031. So "not reproduced" holds, though the gap is very small. Now I'm revising the notebooks and helper.

**Agent calls Bash**

```bash
cd  sed -n 178,216p paper/*.txt; cat > $TMPDIR/edit2.py <<'E'
import json
D='entries/memar-2026/'
s=open(D+'smr.py').read()
def rs(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
rs('''    if "p" in _POOL:
        _POOL.pop("p").shutdown()
    gc.collect()
''','''    if "p" in _POOL:
        _POOL.pop("p").shutdown()
    # compile (or load) dcor's row-wise kernel once here, so that forked processes do not race on it
    _dcor_chunk((np.arange(8.0).reshape(2, 4), np.arange(8.0).reshape(2, 4)))
    gc.collect()
''')
open(D+'smr.py','w').write(s)

nbs={}
def load(n): nbs[n]=json.load(open(D+n+'.ipynb'))
for n in ('reproduce_memar_2026','masking_coverage','surrogates_lagged'): load(n)
def sub(n,i,a,b):
    c=nbs[n]['cells'][i]; t=''.join(c['source']); assert t.count(a)==1,(n,i,t.count(a),a)
    c['source']=t.replace(a,b).splitlines(keepends=True)
def put(n,i,t): nbs[n]['cells'][i]['source']=t.splitlines(keepends=True)
M,K,S='reproduce_memar_2026','masking_coverage','surrogates_lagged'

# ---- main
sub(M,0,'''segmentation (approximated) and (b) per epoch, are run for every tested claim except the lagged
model and the end-matched phase surrogate (reading a only, for time).''','''segmentation (approximated) and (b) per epoch, are run for every tested claim except the lagged
model, the end-matched phase surrogate and the middle steps of the mask sweep (reading a only, for
time). The paper does not say outright which it used; its order of words ("were preprocessed (...)
and were segmented into 2-second trials", Methods II A a) favours (a).''')
sub(M,0,'''files is not on the recording's clock; the events now come from `ReachEvents` (data check).''','''files is not on the recording's clock; the events now come from `ReachEvents` (data check).

Precision. Fits repeated in another execution can differ in the last digit printed: verification
round 2 compared two executions and found averages that differ by up to 0.001 and single subjects'
cross-subject values by up to 0.009. The conclusions therefore give the cross-subject figures to two
decimals; the cells print three.''')
sub(M,2,'''differ by more than 10 ms and by how much, and the epochs table's `Sleep/rest` and `Inactive`
labels (count and hours).''','''differ by more than 10 ms and by how much, the largest difference among the others, the size of the
signal, and the epochs table's `Sleep/rest` and `Inactive` labels (count and hours) and how long its
intervals last.''')
sub(M,3,'"locations", "session_start"]','"locations", "session_start",\n                       "labels", "durations", "max_diff_agreeing_s", "gigabytes"]')
sub(M,3,'''"; largest difference elsewhere (s):", sv.reach_vs_events_max_diff_s[sv.reach_vs_events_max_diff_s <= 0.01].max())''','''"; largest difference among all other events of every file (s):", round(sv.max_diff_agreeing_s.max(), 6))
print("ElectricalSeries data, uncompressed, all files:", round(sv.gigabytes.sum()), "GB")''')
sub(M,3,'''print()
print("Everything the first file holds:")''','''dur, lab = np.concatenate(sv.durations.values), np.array(sum(sv.labels, []))
blk = np.array(["Blocklist" in l for l in lab])
for name, k in (("Sleep/rest", lab == "Sleep/rest"), ("Inactive", lab == "Inactive"),
                ("every behaviour label (named, not Blocklist)", ~blk & (lab != "")), ("Blocklist", blk)):
    q = np.percentile(dur[k], [5, 50, 95])
    print(f"duration of epochs, {name}: n {k.sum()}, median {q[1]:.0f} s, 5th to 95th percentile {q[0]:.0f} to {q[2]:.0f} s, "
          f"longest {dur[k].max():.0f} s")
print()
print("Everything the first file holds:")''')
sub(M,4,'''of the recording; in sub-08 ses-4 one event differs by exactly 24 h.''','''of the recording; in sub-08 ses-4 one event differs by exactly 24 h and the others agree within 1 ms.''')
sub(M,4,'''`Inactive`, `TV`, `Talk`, data breaks and so on) over intervals of seconds to hours. Neither the''','''`Inactive`, `TV`, `Talk`, data breaks and so on) in intervals that mostly last about 2 minutes. Neither the''')
sub(M,4,'''interval, how far from a movement, or how many. Any rule built from these labels would be this
attempt's invention, so reading (b) is not run, and outcomes that need it to fail are marked as
resting on reading (a).''','''interval, how far from a movement, or how many. Trials could be drawn from the `Sleep/rest` or
`Inactive` intervals, but every one of those choices would be this attempt's own, so reading (b)
is not run. That leaves it untested, not impossible: every outcome rests on reading (a), and the
three that are not reproduced and the one that is partially reproduced might differ under (b).''')
sub(M,4,'''the clock check below shows which table is on the recording's clock.''','''the clock check below compares the two tables.''')
c=nbs[M]['cells'][13]; put(M,13,''.join(c['source']).rstrip('\n')+'''

Which table is on the recording's clock, in the three files where they differ throughout. In sub-06
ses-3 the change at the `ReachEvents` times is clear and absent at the `reaches` times. In sub-01
ses-7 it is weak (just above the null's 95th percentile, no electrode above |t| = 4). In sub-04 ses-3
neither set of times shows a change. For these two the case for `ReachEvents` rests mainly on the
same offset rule as in sub-06 and on its times staying inside the recording, which the `reaches`
times do not.
''')
sub(M,17,'''order, and its seed also sets the 64/16/20 split (in place of 42).''','''order, and its seed also sets the 64/16/20 split. The claim's own seed, the run above, keeps the
paper's code's split seed of 42.''')
put(M,19,'''**Result: reproduced.** The mean over the 12 subjects is 0.602 ± 0.057 under preprocessing reading (a) and 0.571 ± 0.065 under reading (b), both within 0.553 ± 0.068; over five seeds the reading (a) mean ranges from 0.598 to 0.602. The outcome rests on movement-event reading (a), the only one run, and on m = 1.0 being the mask intensity of the paper's intra-subject value: the m = 0 variant is 0.71 (a) and 0.66 (b), outside the tolerance (`masking_coverage.ipynb`). The SD across electrodes (0.108 and 0.111 on average) is about three times Table II's (0.034), a sign that the pipelines differ.''')
put(M,22,'''**Result: partially reproduced (on preprocessing reading b).** Under reading (b) 8 of 12 subject values are within the table's SD (Spearman rho 0.78 with Table II), under reading (a) 4 of 12 (rho 0.71); the values range from 0.439 to 0.669 (b) and 0.504 to 0.718 (a), against 0.428 to 0.647 in the paper. The outcome rests on reading (b), which the claims file allows but the wording of the Methods supports less than (a); under (a) alone, with a third of the subjects matching, it would be not reproduced.''')
put(M,24,''.join(nbs[M]['cells'][24]['source']).replace('0.007, 0.014, 0.006])[IDX]','0.007, 0.014, 0.007])[IDX]').replace('''CROSS, CROSS_SD = {}, {}
for prep, R in (("a", R1a), ("b", R1b)):
    for which_c in ("all", "val"):
        for corr in ("paired", "concat"):
            res = [smr.cross_subject(DATA[s][prep], [(DATA[d][prep], R[d]["W"]) for d in SUBJECTS if d != s],
                                     which_c=which_c, corr=corr) for s in SUBJECTS]
''','''CROSS, CROSS_SD = {}, {}
for prep, R in (("a", R1a), ("b", R1b)):
    for which_c in ("all", "val"):
        for corr in ("paired", "concat"):
            res = smr.parallel([(smr.cross_subject, (DATA[s][prep], [(DATA[d][prep], R[d]["W"]) for d in SUBJECTS if d != s]),
                                 dict(which_c=which_c, corr=corr)) for s in SUBJECTS], 3)
'''))
assert '0.014, 0.007])[IDX]' in ''.join(nbs[M]['cells'][24]['source']) and 'smr.parallel' in ''.join(nbs[M]['cells'][24]['source'])
put(M,25,'''**Result: reproduced (on preprocessing reading a).** With preprocessing reading (a) the cross-subject mean is 0.35 ± 0.10 with C from all trials and Eq. 3, and 0.35 to 0.36 under the other three readings, all within 0.389 ± 0.064 (0.325 to 0.453). With reading (b) it is about 0.32 under all four, below that range. Every electrode got a donor. The SD across electrodes per subject is 0.13 to 0.20 (a), against 0.004 to 0.016 in Table II.''')
put(M,28,'''**Result: not reproduced.** At most 1 of 12 subject values is within the table's SD under any of the eight readings (0 or 1), and no Spearman rho with Table II exceeds 0.35 (every p above 0.3). The largest differences are sub-12, about 0.64 (a) or 0.48 (b) against 0.340 in the table, and sub-05, about 0.27 (a) against 0.509.''')
put(M,31,'''**Result: reproduced (on preprocessing reading a).** The cross-subject average (0.35) is below the intra-subject average (0.602) and cross-ieeg-mean is reproduced under reading (a); 11 or 12 of 12 subjects have cross below intra. Under reading (b) cross (about 0.32) is also below intra (0.571), in 12 of 12 subjects, but cross-ieeg-mean is not met there, which would make this claim partially reproduced.''')
sub(M,34,'''| cross-ieeg-mean | reproduced on preprocessing a (0.352 ± 0.105); 0.315 under b |''','''| cross-ieeg-mean | reproduced on preprocessing a (0.35 ± 0.10); not met under b (about 0.32) |''')
sub(M,34,'''| cross-below-intra-ieeg | reproduced on preprocessing a |''','''| cross-below-intra-ieeg | reproduced on preprocessing a; partially under b |''')
sub(M,34,'''| table2-ieeg-intra-subjects | partially reproduced (8 of 12 within tolerance, preprocessing b; 4 of 12, a) |''','''| table2-ieeg-intra-subjects | partially reproduced on preprocessing b (8 of 12 within tolerance); 4 of 12 under a |''')
sub(M,34,'''A failure to reproduce here may be''','''No single preprocessing reading gives this whole set of outcomes. The partial match with Table II's
intra-subject values needs reading (b), and the two cross-subject successes (cross-ieeg-mean,
cross-below-intra-ieeg) need reading (a). Under (a) alone table2-ieeg-intra-subjects would be not
reproduced; under (b) alone cross-ieeg-mean would be not reproduced and cross-below-intra-ieeg
partially reproduced. Every outcome also rests on movement-event reading (a), as movement and rest
trials were not run.

A failure to reproduce here may be''')
sub(M,34,'''the gradient steps use every 10th sample and training stops at 200 epochs (on sub-07 this changes
the mean score by at most 0.0002 for the instantaneous, lagged, Local and surrogate fits,
`surrogates_lagged.ipynb`)''','''the gradient steps use every 10th sample and training stops at 200 epochs (on sub-07 this changes
the mean score by less than 0.001 for the instantaneous, lagged, Local and surrogate fits,
`surrogates_lagged.ipynb`)''')
sub(M,34,'''of the recording; at the `ReachEvents` times sub-06 ses-3 shows an event-locked high-gamma change
(|t| 9.28 against a null of 3.42) and sub-01 ses-7 a weaker one (3.83 against 3.39), at the
`reaches` times neither does, so `ReachEvents` is on the recording's clock. In sub-08 ses-4 one
event differs by 24 h.''','''of the recording, which a user who compares the two tables or the recording's length can see. At
the `ReachEvents` times sub-06 ses-3 shows an event-locked high-gamma change (|t| 9.28 against a null
of 3.42) and none at the `reaches` times, so `ReachEvents` is on the recording's clock there. In
sub-01 ses-7 the change is weak (3.83 against 3.39) and in sub-04 ses-3 absent at both sets of times;
for these two the conclusion rests mainly on the same offset rule and on `ReachEvents` staying inside
the recording. In sub-08 ses-4 one event differs by 24 h.''')

# ---- masking
sub(K,0,'''preprocessing is applied, (a) before segmentation and (b) per epoch.''','''preprocessing is applied, (a) before segmentation and (b) per epoch, except the middle steps of the
sweep (reading a only, for time).''')
put(K,7,'''Variant: the code's round(m × 9), which differs from ceil at m = 0.25 and 0.5, is not run in this notebook, for time. An earlier version of the notebook ran it (verification round 1); nothing here rests on it.''')
sub(K,8,'print("round variant not run in this revision")','''# the two rules mask different numbers of neighbours only at m = 0.25 and 0.5
print("neighbours masked, ceil:", {m: int(np.ceil(m * 9 - 1e-9)) for m in ms}, "; round:", {m: int(round(m * 9)) for m in ms})
print("round variant not run")''')
put(K,9,'''**Result: reproduced (on preprocessing reading a).** Under reading (a) the subject average falls at every step, from 0.71 at m = 0 through 0.673, 0.651 and 0.628 to 0.602 at m = 1.0, and in each of the 12 subjects. Under reading (b), run at the two ends only, it falls from 0.659 to 0.571, in 12 of 12 subjects; whether it falls at every step there was not tested, so the outcome rests on reading (a).''')
put(K,12,'''**Result: not reproduced.** All is highest under both readings (0.71 and 0.659, 12 of 12 subjects), but Local alone is below Non-local on average: 0.567 against 0.602 under reading (a), Local above in 2 of 12 subjects, and 0.569 against 0.571 under reading (b), Local above in 4 of 12. Under (a) the gap (0.035) is well beyond the spread of the intra-subject mean over seeds (0.004, `reproduce_memar_2026.ipynb`). Under (b) it is nearly a tie, and one seed with Local above Non-local would have met the criterion there: over the claim's seed and four more, each also setting the split, Local minus Non-local ranges from about -0.003 to -0.001, below zero each time, with Local above in 4 of 12 subjects. The order All > Local > Non-local does not hold under either reading or any seed run, but under (b) this is a difference of 0.003 or less, not evidence that Non-local is better. Movement-event reading (b) was not run, so the outcome rests on reading (a) of the events.''')
sub(K,13,'''| fig4a-mask-sweep-ieeg | reproduced (0.714 to 0.602 under preprocessing a, falling at every step in 12 of 12 subjects; 0.659 to 0.571 under b) |''','''| fig4a-mask-sweep-ieeg | reproduced on preprocessing a (0.71 to 0.602, falling at every step in 12 of 12 subjects); under b only the two ends were run (0.659 to 0.571) |''')
sub(K,13,'''0.569 against 0.571 under b) |''','''nearly a tie at 0.569 against 0.571 under b, below under all five seeds) |''')
sub(K,13,'was run at m = 0 and m = 1.0 only, and the round variant was not run in this revision.','was run at m = 0 and m = 1.0 only, and the round variant was not run.')
def cell(kind,src,tags=None,cid=None):
    c=dict(cell_type=kind,metadata=dict(tags=tags) if tags else {},source=src.splitlines(keepends=True))
    if kind=='code': c.update(execution_count=None,outputs=[])
    c['id']=cid; return c
nbs[K]['cells'][12:12]=[cell('markdown','''Seed sensitivity under preprocessing reading (b), where Local and Non-local nearly tie (verification
round 2): both conditions again under the seed of the claim's reading (b) run plus 1000, 2000, 3000
and 4000. One generator per seed draws the Local and then the Non-local fits (initial weights, batch
order), and its seed sets the 64/16/20 split of both, in place of 42.
''',cid='fig5a-seeds-md'),cell('code','''t = time.time()
LN = {0: (subj(LOCAL["b"]), subj(SW["b"][1.0]))}
for add in (1000, 2000, 3000, 4000):
    s0 = seed("fig5a-coverage-ieeg") + 1 + add
    rng = np.random.default_rng(s0)
    LN[add] = tuple(subj(run_all(m, rng, "b", split_seed=s0 % 2**32, **kw)) for m, kw in ((0.0, dict(mode="local")), (1.0, {})))
gaps = []
for add, (l, n) in LN.items():
    gaps.append(l.mean() - n.mean())
    print(f"seed + {add}: local {l.mean():.4f}, non-local {n.mean():.4f}, local minus non-local {gaps[-1]:+.4f}; "
          f"subjects with local above {int((l > n).sum())} of {len(SUBJECTS)}")
print(f"local minus non-local over the five seeds: {min(gaps):+.4f} to {max(gaps):+.4f}; local above non-local in "
      f"{sum(g > 0 for g in gaps)} of 5 ({time.time() - t:.0f} s)")
''',['claim:fig5a-coverage-ieeg'],'fig5a-seeds')]
if nbs[K].get('nbformat_minor',0)<5:
    for c in nbs[K]['cells']: c.pop('id',None) if c.get('id','').startswith('fig5a') else None

# ---- surrogates
put(S,15,''.join(nbs[S]['cells'][15]['source']))
put(S,18,'''**Result: reproduced (on preprocessing reading a).** The lagged average is 0.60 ± 0.06 and the instantaneous one 0.602 ± 0.057 (preprocessing reading a); the lagged average is within 0.554 ± 0.067, and the difference is +0.3% of the instantaneous average. 7 of 12 subjects gain, Wilcoxon p = 0.79. Reading (b) was not run, for time, so the outcome rests on reading (a).''')
sub(S,21,'| lagged-ieeg-no-gain | reproduced (0.604 against 0.602, preprocessing a) |','| lagged-ieeg-no-gain | reproduced on preprocessing a, the only reading run (+0.3% against the instantaneous 0.602) |')
sub(S,21,'''score by at most 0.0002 for every model checked.''','''score by less than 0.001 for every model checked (at most 0.0004, the lagged model, in the table above).''')
sub(S,21,'''surrogate under preprocessing reading (b) and the lagged model under reading (b). The other''','''surrogate under preprocessing reading (b) and the lagged model under reading (b). Every outcome
rests on movement-event reading (a); movement and rest trials were not run. The other''')
for n,nb in nbs.items():
    json.dump(nb,open(D+n+'.ipynb','w'),indent=1,ensure_ascii=False); open(D+n+'.ipynb','a').write('\n')
E
python3 $TMPDIR/edit2.py && git diff --stat entries/ && date -u
```

Result: not kept, because it reads the paper's text.

**Agent**

Edits are in. I'm updating the README and `entry.yaml`, then smoke-testing all three notebooks at once on two subjects before the full run.

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/edit3.py <<'E'
D='entries/memar-2026/'
s=open(D+'README.md').read()
def rs(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
rs('''files the `reaches` table is offset from the recording's clock by the session's start time.''','''files every time of the `reaches` table is later by the time from 19:00 of the previous day to the
session start (8.1 to 8.5 h).''')
rs('| Intra-subject values per subject (Table II) | Partially reproduced |','| Intra-subject values per subject (Table II) | Partially reproduced (on preprocessing each epoch) |')
rs('| DistCorr falls as more of the neighbourhood is masked | Reproduced |','| DistCorr falls as more of the neighbourhood is masked | Reproduced (on preprocessing before segmentation) |')
rs('| Lagged predictors barely change DistCorr | Reproduced |','| Lagged predictors barely change DistCorr | Reproduced (on preprocessing before segmentation) |')
rs('''A failure to reproduce here may be''','''The paper does not say outright whether it preprocessed the recordings before cutting them into
trials or each trial on its own, and no single choice gives all of these outcomes: the partial match
of the intra-subject values needs the second, the two cross-subject successes need the first. All
outcomes also rest on trials around movement events only; movement and rest trials were not run. For
Local against Non-local, preprocessing each epoch gives nearly a tie, with Local below by 0.003 or
less under each of five seeds.

A failure to reproduce here may be''')
open(D+'README.md','w').write(s)
s=open(D+'entry.yaml').read()
rs('runtime_minutes: 45','runtime_minutes: 35'); rs('runtime_minutes: 37','runtime_minutes: 40'); rs('runtime_minutes: 50','runtime_minutes: 40')
open(D+'entry.yaml','w').write(s)
E
python3 $TMPDIR/edit3.py
V=$PWD/executed/memar-2026/.venv; export JUPYTER_PATH=$V/share/jupyter SMR_TEST=1; mkdir -p $TMPDIR/smoke
$V/bin/python -m jupyter kernelspec list 2>/dev/null | tail -3
cd entries/memar-2026
for n in reproduce_memar_2026 masking_coverage surrogates_lagged; do ( /usr/bin/time -f "$n %es" $V/bin/python -m jupyter nbconvert --to notebook --execute --ExecutePreprocessor.timeout=1500 --ExecutePreprocessor.kernel_name=registry-memar-2026 --output-dir $TMPDIR/smoke --output $n.ipynb $n.ipynb > $TMPDIR/smoke/$n.log 2>&1; tail -4 $TMPDIR/smoke/$n.log ) & done; wait; date -u; ls
```

**Agent calls Bash**

```bash
cd  python3 tools/entry.py check entries/memar-2026 2>&1 | tail -20; grep -n '"verifications"' -A60 schemas/attempt.schema.json | grep -n "findings\|agrees\|response\|severity\|finding" ; ls schemas
```

```
Available kernels:
  python3                executed/memar-2026/.venv/share/jupyter/kernels/python3
  registry-memar-2026    executed/memar-2026/.venv/share/jupyter/kernels/registry-memar-2026
[NbConvertApp] Converting notebook reproduce_memar_2026.ipynb to notebook
[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.
[NbConvertApp] Writing 86317 bytes to /tmp/claude-1001/smoke/reproduce_memar_2026.ipynb
reproduce_memar_2026 641.25s
[NbConvertApp] Converting notebook masking_coverage.ipynb to notebook
[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.
[NbConvertApp] Writing 22160 bytes to /tmp/claude-1001/smoke/masking_coverage.ipynb
masking_coverage 674.82s
[NbConvertApp] Converting notebook surrogates_lagged.ipynb to notebook
[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.
[NbConvertApp] Writing 30802 bytes to /tmp/claude-1001/smoke/surrogates_lagged.ipynb
surrogates_lagged 711.21s
Tue Dec 29 07:44:41 UTC 2026
README.md
__pycache__
entry.yaml
masking_coverage.ipynb
[... 5 more lines not kept]
```

```
0 error(s)
34:433-                "agrees"
40:439-                "agrees": {
47:446-                "response": {
attempt.schema.json
claims.schema.json
entry.schema.json
paper-match.schema.json
record.schema.json
```

**Agent calls Bash**

```bash
cd $TMPDIR/smoke; python3 - <<'E'
import json,re
for f in ['reproduce_memar_2026','masking_coverage','surrogates_lagged']:
    nb=json.load(open(f+'.ipynb'))
    for i,c in enumerate(nb['cells']):
        if c['cell_type']!='code': continue
        s=''.join(''.join(o.get('text',o.get('data',{}).get('text/plain',''))) for o in c['outputs'])
        for l in s.splitlines():
            if re.search(r'\d s\)|killed|duration|agree|GB|among|round|seed \+|five seeds|min;|LLVM|done',l): print(f[:4],i,l[:230])
E
sed -n 415,475p schemas/attempt.schema.json
```

```
repr 3 files whose reaches table and ReachEvents timestamps differ by more than 10 ms: {'sub-01/sub-01_ses-7_behavior+ecephys.nwb': 30682.415000000015, 'sub-04/sub-04_ses-3_behavior+ecephys.nwb': 30048.323000000008, 'sub-06/sub-06_ses-3_
repr 3 ElectricalSeries data, uncompressed, all files: 923 GB
repr 3 duration of epochs, Sleep/rest: n 15608, median 120 s, 5th to 95th percentile 116 to 124 s, longest 683 s
repr 3 duration of epochs, Inactive: n 716, median 120 s, 5th to 95th percentile 114 to 123 s, longest 240 s
repr 3 duration of epochs, every behaviour label (named, not Blocklist): n 23238, median 120 s, 5th to 95th percentile 116 to 123 s, longest 683 s
repr 3 duration of epochs, Blocklist: n 41172, median 0 s, 5th to 95th percentile 0 to 120 s, longest 57079 s
repr 5 sub-07 trials 794 electrodes 64 dropped without coordinates 0 events dropped at file edges 0 dropped for NaN in the padded window 6 of which NaN in the 2 s epoch 4 (90 s)
repr 5 sub-04 trials 412 electrodes 84 dropped without coordinates 0 events dropped at file edges 0 dropped for NaN in the padded window 5 of which NaN in the 2 s epoch 3 (160 s)
repr 15 reading a done (26 s)
repr 15 reading b done (46 s)
repr 18 seed + 1000: mean over subjects 0.588 ± 0.060 (20 s)
repr 18 seed + 2000: mean over subjects 0.584 ± 0.061 (51 s)
repr 18 seed + 3000: mean over subjects 0.586 ± 0.059 (82 s)
repr 18 seed + 4000: mean over subjects 0.590 ± 0.060 (114 s)
repr 18 range of the mean over the five seeds: 0.584 to 0.590; all within 0.553 ± 0.068: True
repr 24 preprocessing a, C from all trials, paired: mean 0.265 ± 0.057; within 0.389 ± 0.064: False; electrodes without a donor per subject [0, 20] (2 s)
repr 24 preprocessing a, C from all trials, concat: mean 0.296 ± 0.088; within 0.389 ± 0.064: False; electrodes without a donor per subject [0, 20] (3 s)
repr 24 preprocessing a, C from val trials, paired: mean 0.305 ± 0.105; within 0.389 ± 0.064: False; electrodes without a donor per subject [0, 20] (5 s)
rep
[... 101 more lines not kept]
```

**Agent**

The smoke test passes, with no killed workers. Now the full run of all three notebooks. It has to go one at a time because each needs about 6 GB of memory, so I expect about 1 h 45 min.

**Agent calls Bash**

```bash
cd  unset SMR_TEST; cp -r executed/memar-2026/*.ipynb $TMPDIR/ ; date -u; python3 tools/entry.py all entries/memar-2026 2>&1 | tail -30; date -u; cat executed/memar-2026/.clean-run.json
```

```
Tue Dec 29 07:44:55 UTC 2026
Installed kernelspec registry-memar-2026 in executed/memar-2026/.venv/share/jupyter/kernels/registry-memar-2026
0 error(s)
pass  reproduce_memar_2026.ipynb  (1900 s)
pass  masking_coverage.ipynb  (2164 s)
pass  surrogates_lagged.ipynb  (2103 s)
Tue Dec 29 09:27:54 UTC 2026
{
 "entry": "memar-2026",
 "hash": "87bf6bc91b0efe897fad06e7e06bd405d14becbd46cbb3ddc153adc2922ce1a3",
 "finished": 1798536474,
 "results": [
  {
   "notebook": "reproduce_memar_2026.ipynb",
   "ok": true,
   "seconds": 1900,
   "sha256": "38232cfd27943c0f354ab38ea14bf1b366681fade26cda4a8a8586a90a3a20b9"
  },
  {
   "notebook": "masking_coverage.ipynb",
[... 12 more lines not kept]
```

**Agent**

All three notebooks ran in one clean, stamped run, each under 37 minutes. Next I'm comparing the new outputs with the previous execution.

**Agent calls Bash**

```bash
cd  date -u; cat > $TMPDIR/cmp.py <<'E'
import json,os,re,difflib
T=os.environ['TMPDIR']
def outs(p):
    nb=json.load(open(p)); r=[]
    for c in nb['cells']:
        if c['cell_type']=='code': r+=''.join(''.join(o.get('text',o.get('data',{}).get('text/plain',''))) for o in c['outputs']).splitlines()
    return [re.sub(r'\(\d+ s\)|; median.*?\(\d+ s\)','',l).rstrip() for l in r]
for f in ['reproduce_memar_2026','masking_coverage','surrogates_lagged']:
    print('=====',f)
    for l in difflib.unified_diff(outs(f'{T}/{f}.ipynb'),outs(f'executed/memar-2026/{f}.ipynb'),n=0,lineterm=''):
        if not l.startswith('@@'): print(l[:420])
E
python3 $TMPDIR/cmp.py
```

```
Tue Dec 29 09:27:59 UTC 2026
===== reproduce_memar_2026
--- 
+++ 
-files whose reaches table and ReachEvents timestamps differ by more than 10 ms: {'sub-01/sub-01_ses-7_behavior+ecephys.nwb': 30682.415000000015, 'sub-04/sub-04_ses-3_behavior+ecephys.nwb': 30048.323000000008, 'sub-06/sub-06_ses-3_behavior+ecephys.nwb': 29240.56700000001, 'sub-08/sub-08_ses-4_behavior+ecephys.nwb': 86400.0} ; largest difference elsewhere (s): 0.0010000000183936208
+files whose reaches table and ReachEvents timestamps differ by more than 10 ms: {'sub-01/sub-01_ses-7_behavior+ecephys.nwb': 30682.415000000015, 'sub-04/sub-04_ses-3_behavior+ecephys.nwb': 30048.323000000008, 'sub-06/sub-06_ses-3_behavior+ecephys.nwb': 29240.56700000001, 'sub-08/sub-08_ses-4_behavior+ecephys.nwb': 86400.0} ; largest difference among all other events of every file (s): 0.001
+ElectricalSeries data, uncompressed, all files: 923 GB
+duration of epochs, Sleep/rest: n 15608, median 120 s, 5th to 95th percentile 116 to 124 s, longest 683 s
+duration of epochs, Inactive: n 716, median 120 s, 5th to 95th percentile 114 to 123 s, longest 240 s
+duration of epochs, every behaviour label (named, not Blocklist): n 23238, median 120 s, 5th to 95th percentile 116 to 123 s, longest 683 s
+duration of epochs, Blocklist: n 41172, median 0 s, 5th to 95th percentile 0 to 120 s, longest 57079 s
-peak memory MB 6566.4
+peak memory MB 6567.432
-LLVM ERROR: Symbol not found: __gufunc__._ZN4dcor14_fast_dcov_avl26_generate_rowwise_internal12_3clocals_3e53_rowwise_distance_covariance_sqr_avl_generic_internalB3v83B52c8tJTIeFImbKsAWlBR0FJMfbgsMFGDwYEQhVCwwAMEsTAA_3d_3dE5ArrayIdLi1E1A8readonly7alignedE5ArrayIdLi1E1A8readonly7alignedEb5ArrayIdLi1E1A7mutable7alignedE
-a process was killed; 6 jobs run again, 2 at a time
- sub-01          94      0.579    0.107      0.562    0.117  0.585     0.041     0.354     0.802
+ sub-01          94      0.579    0.106      0.562    0.117  0.585     0.041     0.355     0.801
- sub-03          80      
[... 222 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/edit4.py <<'E'
import json
M,K,S='reproduce_memar_2026','masking_coverage','surrogates_lagged'
E=[
(M,'''Precision. Fits repeated in another execution can differ in the last digit printed: verification
round 2 compared two executions and found averages that differ by up to 0.001 and single subjects'
cross-subject values by up to 0.009. The conclusions therefore give the cross-subject figures to two
decimals; the cells print three.''','''Precision. Executions on different machines differ in the last digits, with the same seeds. Between
the execution verification round 2 read and the next one, the averages moved by up to 0.002 and
single subjects' cross-subject values by up to about 0.01, and no outcome changed. The conclusions
therefore give the cross-subject figures to two decimals; the cells print three.'''),
(M,'0.439 to 0.669 (b) and 0.504 to 0.718 (a)','0.44 to 0.67 (b) and 0.50 to 0.72 (a)'),
(M,'With reading (b) it is about 0.32 under all four, below that range.','With reading (b) it is 0.31 to 0.32 under all four, below that range.'),
(M,'no Spearman rho with Table II exceeds 0.35 (every p above 0.3)','the Spearman rho with Table II is between 0.09 and 0.34 (every p above 0.25)'),
(M,'Under reading (b) cross (about 0.32) is also','Under reading (b) cross (0.31 to 0.32) is also'),
(M,'not met under b (about 0.32) |','not met under b (0.31 to 0.32) |'),
(S,'7 of 12 subjects gain, Wilcoxon p = 0.79.','7 of 12 subjects gain, Wilcoxon p = 0.68 (context only).'),
(S,'(at most 0.0004, the lagged model, in the table above)','(at most 0.0003 in the table above)'),
]
for base in ('entries/memar-2026/','executed/memar-2026/'):
    for n in (M,K,S):
        p=base+n+'.ipynb'; raw=open(p).read(); nb=json.loads(raw)
        for f,a,b in E:
            if f!=n: continue
            hit=0
            for c in nb['cells']:
                t=''.join(c['source'])
                if c['cell_type']=='markdown' and a in t:
                    hit+=t.count(a); c['source']=t.replace(a,b).splitlines(keepends=True)
            assert hit==1,(p,hit,a)
        json.dump(nb,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write('\n')
p='entries/memar-2026/smr.py'; s=open(p).read()
a='''previous day to the session start (8.1 to 8.5 h) and events fall after the recording's end; the
  clock check in the main notebook shows that ReachEvents is on the recording's clock there.'''
assert a in s
s=s.replace(a,'''previous day to the session start (8.1 to 8.5 h) and events fall after the recording's end. The
  clock check in the main notebook shows that ReachEvents is on the recording's clock in sub-06
  ses-3; for the other two files this rests on the same offset rule.''')
open(p,'w').write(s)
# same cells, same code
for n in (M,K,S):
    A,B=[json.load(open(b+n+'.ipynb'))['cells'] for b in ('entries/memar-2026/','executed/memar-2026/')]
    print(n,len(A)==len(B),all(''.join(x['source'])==''.join(y['source']) for x,y in zip(A,B)))
E
python3 $TMPDIR/edit4.py; rm -rf entries/memar-2026/__pycache__; date -u; sed -n 475,520p schemas/attempt.schema.json
```

```
reproduce_memar_2026 True True
masking_coverage True True
surrogates_lagged True True
Tue Dec 29 09:28:20 UTC 2026
              ],
              "properties": {
                "finding": {
                  "description": "The finding's number in this record's `findings`, from 1.",
                  "type": "integer",
                  "minimum": 1
                },
                "agrees": {
                  "description": "Whether the verifier agreed that the outputs show the finding and that it is critical.",
                  "type": "boolean"
                },
                "severity": {
                  "description": "The severity the verifier would give, where it differs.",
                  "enum": [
                    "critical",
                    "major",
[... 30 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/rec.py <<'E'
import yaml
P='attempts/memar-2026-01.yaml'; raw=open(P).read(); R=yaml.safe_load(raw)
dump=lambda d: yaml.dump(d,sort_keys=False,allow_unicode=True,width=115)
print('roundtrip identical',dump(R)==raw)
O={o['claim']:o for o in R['outcomes']}
def rep(d,k,a,b):
    assert d[k].count(a)==1,(k,d[k].count(a),a); d[k]=d[k].replace(a,b)
def repdev(c,a,b):
    hit=0
    for i,x in enumerate(O[c]['deviations']):
        if a in x: hit+=1; O[c]['deviations'][i]=x.replace(a,b)
    assert hit==1,(c,hit,a)
REST_OLD=("the dataset's epochs table labels only coarse behaviour (Sleep/rest, Inactive, TV and so on) over intervals of seconds to hours, so any rule for drawing rest trials from it would be this attempt's invention.")
REST_NEW=("the dataset's epochs table labels only coarse behaviour (Sleep/rest, Inactive, TV and so on), in intervals that mostly last about 2 minutes. Rest trials could be drawn from them, but every rule for doing so would be this attempt's own, so the reading is untested and the outcome rests on reading (a).")
for c in ('intra-ieeg-mean','cross-ieeg-mean','table2-ieeg-cross-subjects','fig5a-coverage-ieeg','surrogate-ieeg'): repdev(c,REST_OLD,REST_NEW)

o=O['intra-ieeg-mean']
rep(o,'notes',"Under the claim's seed plus 0, 1000, 2000, 3000 and 4000 (each also setting the split) the reading (a) mean ranges from 0.598 to 0.602","Under the claim's seed (with the code's split seed of 42) and the seed plus 1000, 2000, 3000 and 4000 (each also setting the split) the reading (a) mean ranges from 0.598 to 0.602")
rep(o,'notes','a sign that the pipelines differ.','a sign that the pipelines differ. The outcome rests on movement-event reading (a), the only one run, and on m = 1.0 being the mask intensity of the paper\'s value.')
repdev('intra-ieeg-mean','would mean reading 845 GB;','would mean reading about 923 GB (uncompressed);')
repdev('intra-ieeg-mean','the mean score changes by at most 0.0002 for the instantaneous model (up to 3000 epochs, or every sample for 100 epochs) and for the lagged, Local and phase-surrogate fits (up to 1000 epochs)','the mean score changes by at most 0.0003, for the instantaneous model (up to 3000 epochs, or every sample for 100 epochs, 0.0003) and for the lagged (0.0002), Local (0.0001) and phase-surrogate fits (0.0003; up to 1000 epochs)')
repdev('intra-ieeg-mean','is 80 to 117 per subject.','is 79 to 119 per subject under reading (a) and 60 to 130 under (b).')

o=O['table2-ieeg-intra-subjects']
rep(o,'notes','range 0.504 to 0.718.','range 0.505 to 0.718.')
rep(o,'notes','The outcome rests on reading (b) of where preprocessing is applied,','Under (a) alone the outcome would be not reproduced. The outcome rests on reading (b) of where preprocessing is applied, which the claims file allows but which is the weaker reading (the Methods say the data "were preprocessed (...) and were segmented into 2-second trials"),')

o=O['cross-ieeg-mean']; o['measured']=[0.353]
rep(o,'notes','0.352 ± 0.105; with the validation trials only 0.352, and with the code\'s concatenated correlation 0.357 (all) and 0.356 (validation).','0.353 ± 0.104; with the validation trials only 0.351, and with the code\'s concatenated correlation 0.358 (all) and 0.356 (validation).')
rep(o,'notes','the mean is 0.315 to 0.318, outside','the mean is 0.313 to 0.318, outside')
rep(o,'notes','The outcome rests on preprocessing reading (a).','The outcome rests on preprocessing reading (a), while table2-ieeg-intra-subjects rests on (b); no single preprocessing reading gives both. Executions on different machines give averages that differ by up to 0.002.')

o=O['table2-ieeg-cross-subjects']; o['measured']=[.307,.372,.351,.251,.268,.299,.471,.267,.327,.333,.350,.645]
rep(o,'notes','is 0.27 (p = 0.39) for the first reading and 0.08 to 0.27 for the others.','is 0.34 (p = 0.29) for the first reading and 0.09 to 0.27 for the others.')
rep(o,'notes','sub-12 (0.646 under a, 0.480 under b, against 0.340) and sub-05 (0.267 against 0.509)','sub-12 (0.645 under a, 0.480 under b, against 0.340) and sub-05 (0.268 against 0.509)')

o=O['cross-below-intra-ieeg']
rep(o,'notes','(0.352) is below','(0.353) is below'); rep(o,'notes','0.646 against 0.639','0.645 against 0.639'); rep(o,'notes','(0.315 to 0.318)','(0.313 to 0.318)')

o=O['fig4a-mask-sweep-ieeg']; o['assumed']=True
rep(o,'notes','The code\'s round rule was run in round 1 (averages 0.685 and 0.660 at m = 0.25 and 0.5, falling at every step in all 12 subjects) and not in this revision.','Whether the average falls at every step under (b) was not tested, so the outcome rests on reading (a). The code\'s round rule, which masks 2 and 4 neighbours at m = 0.25 and 0.5 in place of 3 and 5, is not run in the notebook.')
o['deviations'].insert(1,'Assumed, that the preprocessing was applied before segmentation (reading a), as the order of the Methods\' wording favours ("were preprocessed (...) and were segmented into 2-second trials", Methods II A a). The full sweep was run under it only, for time.')

o=O['full-mask-above-zero-ieeg']
o=O['fig5a-coverage-ieeg']; o['seed_sensitive']=False
rep(o,'notes','Movement-event reading (b) was not run','Under (b) the two nearly tie, and one reading with Local above Non-local would meet the criterion, so both were run under five seeds, each of the four added ones also setting the split. Local minus Non-local is -0.0015 under the claim\'s seed and -0.0021, -0.0014, -0.0023 and -0.0031 under the seed plus 1000, 2000, 3000 and 4000, with Local above in 4 of 12 subjects each time. The outcome is the same under all five, by a margin of 0.003 or less. Under (a), where the gap is 0.035, one seed was run. Movement-event reading (b) was not run')
del o['seed_sensitive']

o=O['surrogate-ieeg']; o['assumed']=True
rep(o,'notes','is not seen (sub-03 0.226 against 0.627).','is not seen (sub-03 0.226 against 0.627). The outcome is the same under both preprocessing readings and rests on movement-event reading (a), the only one run.')

o=O['lagged-ieeg-no-gain']; o['assumed']=True; o['measured']=[0.604]
rep(o,'notes','the difference is +0.0015,','the difference is +0.0016,')
rep(o,'notes','-0.0092 to +0.0195; 7 of 12 gain; Wilcoxon signed-rank p = 0.79','-0.0096 to +0.0192; 7 of 12 gain; Wilcoxon signed-rank p = 0.68')
rep(o,'notes','a median epoch of 86 to 115 per subject','a median epoch of 85 to 113 per subject')
rep(o,'notes','changes the lagged score by 0.0002.','changes the lagged score by 0.0002. The lagged model was run under preprocessing reading (a) only, so the outcome rests on it.')
o['deviations'].append('Assumed, that the preprocessing was applied before segmentation (reading a), as the order of the Methods\' wording favours ("were preprocessed (...) and were segmented into 2-second trials", Methods II A a).')

rep(O['intra-eeg-mean'],'notes','The iEEG analyses filled the run\'s five hours (the three notebooks take 45, 37 and 50 minutes in this revision), and the EEG data were not fetched or tested.','The time was given to the iEEG claims, the ones the dataset can test (the three notebooks take 32, 36 and 35 minutes in the last execution), and the EEG data were not fetched or tested.')
rep(O['transfer-penalty-larger-ieeg'],'notes','0.245 to 0.250 under','0.245 to 0.251 under'); rep(O['transfer-penalty-larger-ieeg'],'notes','0.253 to 0.256 under','0.253 to 0.257 under')

f=R['findings'][0]; f['severity']='major'
f['statement']=("In three files (sub-01 ses-7, sub-04 ses-3, sub-06 ses-3) every start time of the reaches table is later than the matching ReachEvents timestamp by 30682.4, 30048.3 and 29240.6 s, which is the time from 19:00 of the previous day to the session start (03:07 to 03:31; the other files start at 19:00). The reaches table therefore puts 132, 22 and 83 events after the end of the recording, and its remaining times are 8.1 to 8.5 h from the movements. The files show the disagreement (the two tables differ, and many events fall past the end of the recording) but do not say which table is right. In sub-06 ses-3 ReachEvents is on the recording's clock. At its times there is a clear event-locked high-gamma change (|t| 9.28 against a null 95th percentile of 3.42, 17 electrodes above |t| = 4), and at the reaches times none (2.90 against 3.27). In sub-01 ses-7 the change at the ReachEvents times is weak (3.83 against 3.39, no electrode above 4; 2.74 against 3.33 at the reaches times), and in sub-04 ses-3 (35 events) there is none at either set of times. For these two the case for ReachEvents rests mainly on the same offset rule and on its times staying inside the recording. In sub-08 ses-4 one event of the reaches table is 24 h later than its ReachEvents time. All other events of every file agree within 1 ms. This attempt's first run used the reaches table; the trials now come from ReachEvents.")

# ---- round 2
STALE='The figures quoted in the notes were regenerated from the new execution'
r=[]
def add(c,reason,resp): r.append(dict(claim=c,agrees=True,outcome=O[c]['outcome'],reason=reason,response=resp))
add('intra-ieeg-mean','Reproduced, 0.602 (a), 0.571 (b); five seeds 0.598 to 0.602. The assumption is flagged and reasonable, but neither the notes nor the conclusion says what the outcome rests on (event reading a, m = 1.0).',
 'Outcome kept. The notes and the conclusion now say that it rests on movement-event reading (a) and m = 1.0. Corrected, the bound of the speed check (0.0003 in the new execution), the range of the best epochs, the size of the recordings (923 GB, now printed), the split seed of the claim\'s own run (42) and the length of the epoch labels (about 2 minutes, now printed).')
add('table2-ieeg-intra-subjects','Partially reproduced, 8 of 12 (b), 4 of 12 (a). Reading (b) is allowed by the claims file but is the weaker one. The Methods say the data "were preprocessed (…) and were segmented", and smr.py calls (a) "the paper\'s order". Under (a) the outcome would be not reproduced.',
 'Outcome kept on reading (b). The notes, the conclusion, the summary and the README now name the reading, say that it is the weaker one and what (a) alone would give, and say that no single preprocessing reading gives the whole stated set of outcomes.')
add('cross-ieeg-mean','Reproduced, 0.350 to 0.358 (a); 0.315 to 0.319 (b) is outside. The assumption is stated and reasonable.',
 'Outcome kept. '+STALE+', 0.351 to 0.358 (a) and 0.313 to 0.318 (b).')
add('table2-ieeg-cross-subjects','Not reproduced, 0 or 1 of 12 under all eight readings. The assumption is stated and reasonable. TAB_CROSS_SD has 0.006 for sub-12, but the paper and the claims file have 0.007; this has no effect, as sub-12 misses by more than 0.13.',
 'Outcome kept. The table SD of sub-12 is corrected to 0.007, and the subject values and Spearman rho (0.34 for the first reading, 0.09 to 0.27 for the others) are those of the new execution.')
add('cross-below-intra-ieeg','Reproduced under (a); partial under (b). The assumption is stated and reasonable.','Outcome kept. '+STALE+'.')
add('fig4a-mask-sweep-ieeg','Reproduced, falls at every step under (a), 12 of 12 subjects. Not flagged. The full sweep was run only under (a), so it should be assumed. The values 0.685 and 0.660 of the round variant are attributed to round 1, so this notebook cannot confirm them.',
 'Outcome kept, now marked assumed, with the assumption stated as a deviation. The two values of the round variant are removed. The middle steps under reading (b) were not run, for time.')
add('full-mask-above-zero-ieeg','Reproduced, 12 of 12. The assumption is stated and reasonable.','Outcome kept.')
add('fig5a-coverage-ieeg','Not reproduced, Local is below Non-local under both readings. Under preprocessing (b) it is nearly a tie, Local 0.569 and Non-local 0.571, and the intra-subject mean moved by 0.004 over seeds and splits. One reading with Local above Non-local would meet the criterion, and no seed check was run or its absence disclosed. Repeat Local and Non-local over the five seeds under (b), or state the fragility. Under (a) the gap is 0.035 and secure.',
 'Outcome kept. Local and Non-local were run under (b) with the claim\'s seed plus 1000, 2000, 3000 and 4000. Local minus Non-local is -0.0014 to -0.0031 over the five seeds, below zero in each. The conclusion and the notes say that this is nearly a tie.')
add('surrogate-ieeg','Reproduced under (a), (a) end-matched and (b). Not flagged, though it rests on event reading (a), as intra-ieeg-mean does. The flags are inconsistent.','Outcome kept, now marked assumed; the notes say that it rests on movement-event reading (a).')
add('surrogate-order-ieeg','Not reproduced, phase lowest in 0 of 12 under every reading run. The assumption is stated and reasonable. End matching was not run under (b), as disclosed.','Outcome kept. End matching under preprocessing (b) was not run, for time.')
add('lagged-ieeg-no-gain','Reproduced, +0.3%. Not flagged. Run only under (a), so it should be assumed.','Outcome kept, now marked assumed, with the assumption stated as a deviation. '+STALE+'. The lagged model under reading (b) was not run, for time.')
for c in [x['claim'] for x in R['outcomes'] if x['outcome']=='blocked']:
    add(c,'Blocked. The data are not in 000055. The verifier gave data_missing and accepts not_runnable, because the claims file marks these claims data elsewhere.',
     {'intra-eeg-mean':'Kept blocked. The sentence that the iEEG analyses filled the run\'s five hours, which nothing printed shows, is removed, and the run times are those of the new execution.',
      'transfer-penalty-larger-ieeg':'Kept blocked. The iEEG difference in the notes is that of the new execution, 0.245 to 0.251 (a) and 0.253 to 0.257 (b).'}.get(c,'Kept blocked.'))
order=[x['claim'] for x in R['outcomes']]; r.sort(key=lambda x: order.index(x['claim']))
R['verifications'].append(dict(date='2026-12-29',kind='agent',by=R['verifications'][0]['by'],
 reviewed=("Round 2. The full executed notebooks with their conclusions and summaries, the helper module, the attempt record, the README and the claims file, with the paper. The verifier found no misreading in the claims file that changes a test, so no question was added for a reader. It listed figures in the conclusions and the record that came from an earlier execution. They were replaced with those of a new execution of all three notebooks, whose last digits again differ slightly from the execution the verifier read (averages by up to 0.002, single cross-subject values by up to about 0.01), with no change of outcome. The responses under round 1 are left as they were written and quote the earlier execution. After the new execution some sentences of the notebooks' text were corrected to its numbers, with no change to code or outputs. What remains, movement-event reading (b) was not run, so the three outcomes not reproduced and the one partially reproduced stay conditional on reading (a). Report in transcripts/memar-2026/verifier-2-report.md."),
 results=r,
 findings=[dict(finding=1,agrees=False,severity='major',
  reason=("The error is real, and event-locked analyses using reaches in these files would be wrong. But the files do show it. ReachEvents in the same file disagrees by more than 8 hours, and many events fall past the end of the recording. A user who checks either would notice, so \"nothing in the files shows it\" is not met. That ReachEvents is on the recording's clock is well supported for sub-06; for the other two it rests mainly on the same offset rule and on ReachEvents staying inside the recording, and the finding should say so for sub-04. \"Nothing in the table says so\" is contradicted by the finding itself. For the other 196 events of sub-08 ses-4, only agreement within 10 ms is shown."),
  response=("Severity changed to major. The statement now says that the files show the disagreement, and how far the clock check supports ReachEvents in each of the three files. The largest difference among all other events, those of sub-08 ses-4 included, is now printed, 1 ms."))]))
open(P,'w').write(dump(R))
E
python3 $TMPDIR/rec.py && python3 tools/entry.py check entries/memar-2026 | tail; git diff attempts | grep '^[-+]' | cut -c1-130 | head -40; grep -n '—\|–\|rather' entries/memar-2026/*.md entries/memar-2026/*.ipynb entries/memar-2026/smr.py attempts/memar-2026-01.yaml | cut -c1-160; date -u; git status --short | grep memar
```

**Agent calls Bash**

```bash
cd  grep -n -i "stale\|0\.352\|0\.646\|0\.0195\|845\|seconds to hours\|five hours" attempts/memar-2026-01.yaml entries/memar-2026/*.{md,ipynb,py} | cut -c1-200; python3 - <<'E'
import json
for n in ('reproduce_memar_2026','masking_coverage','surrogates_lagged'):
    nb=json.load(open(f'executed/memar-2026/{n}.ipynb'))
    for c in nb['cells']:
        s=''.join(c['source'])
        if c['cell_type']=='markdown' and (s.startswith('**Result') or 'Summary' in s[:12]): print(s,'\n')
        for o in c.get('outputs',[]):
            if o['output_type']=='error': print('ERROR',n)
            t=''.join(o.get('text',''))
            if 'smallest electrode' in t or 'max_abs_t' in t: print(t)
E
```

```
roundtrip identical False
0 error(s)
--- a/attempts/memar-2026-01.yaml
+++ b/attempts/memar-2026-01.yaml
-    (4th-order Butterworth, zero phase, notch Q of 30; utils.preprocess_iEEG), PyTorch's default Adam and nn.Linear
-    settings that train.py uses, and the cross-subject evaluation on stored trials that are not z-scored across
-    trials (Test_new_subject_iEEG.py, lines 101 to 161). No data come from the code.
+    (4th-order Butterworth, zero phase, notch Q of 30; utils.preprocess_iEEG), PyTorch's default Adam and nn.Linear settings
+    that train.py uses, and the cross-subject evaluation on stored trials that are not z-scored across trials (Test_new_subject_i
+    lines 101 to 161). No data come from the code.
-  notes: 'Mean over the 12 subjects of the per-electrode mean of per-trial test DistCorr at m = 1.0, 0.602 ± 0.057
-    under preprocessing reading (a) (before segmentation, approximated with padded windows) and 0.571 ± 0.065 under
-    reading (b) (per epoch); both are within 0.553 ± 0.068. Under the claim''s seed plus 0, 1000, 2000, 3000 and
-    4000 (each also setting the split) the reading (a) mean ranges from 0.598 to 0.602, and per subject by at most
-    0.033. 7957 trials over 55 sessions. Variants: the atlas neighbourhood could not be run, as no electrode has
-    an anatomical label; m = 0 gives 0.714 (a) and 0.659 (b), outside the tolerance (masking_coverage.ipynb); the
-    round rule masks the same 9 neighbours at m = 1.0. The SD across electrodes (0.108 and 0.111 on average) is
-    about three times Table II''s (0.034), a sign that the pipelines differ.'
+  notes: 'Mean over the 12 subjects of the per-electrode mean of per-trial test DistCorr at m = 1.0, 0.602 ± 0.057 under
+    preprocessing reading (a) (before segmentation, approximated with padded windows) and 0.571 ± 0.065 under reading
[... 30 more lines not kept]
```

```
attempts/memar-2026-01.yaml:403:      target both per-epoch: 0.315 to 0.318, outside the tolerance; under (a) 0.352 to 0.357. The outcome rests on reading
attempts/memar-2026-01.yaml:418:    response: Outcome kept, marked assumed. Under preprocessing (a) 0.352 against 0.602, 11 or 12 of 12 subjects. Under
attempts/memar-2026-01.yaml:652:    response: Kept blocked. The sentence that the iEEG analyses filled the run's five hours, which nothing printed shows,
subject  max_abs_t  null_95  electrodes_abs_t_over_4
 sub-01       7.35     3.53                        4
 sub-02       2.66     3.30                        0
 sub-03      25.16     3.43                       23
 sub-04      14.36     3.70                        9
 sub-05       5.20     3.62                        1
 sub-06      20.42     3.34                       35
 sub-07      30.27     3.34                       17
 sub-08      12.04     3.40                       15
 sub-09       3.08     3.41                        0
 sub-10      10.13     3.40                       23
 sub-11      14.45     3.35                       16
 sub-12      10.25     3.46                       55

                                    path       table  trials  max_abs_t  null_95  electrodes_abs_t_over_4
sub-01/sub-01_ses-7_behavior+ecephys.nwb ReachEvents     190       3.83     3.39                        0
sub-01/sub-01_ses-7_behavior+ecephys.nwb     reaches      58       2.74     3.33                        0
[... 109 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import json,yaml,subprocess
for b in ('entries/memar-2026/','executed/memar-2026/'):
    p=b+'masking_coverage.ipynb'; nb=json.load(open(p)); h=0
    for c in nb['cells']:
        t=''.join(c['source']); a="over the claim's seed and four more, each also setting the split,"
        if a in t: h+=1; c['source']=t.replace(a,"over the claim's seed (split seed 42) and four more, which also set the split,").splitlines(keepends=True)
    assert h==1; json.dump(nb,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write('\n')
P='attempts/memar-2026-01.yaml'
old=subprocess.run(['git','show','HEAD:'+P],capture_output=True,text=True).stdout; O=yaml.safe_load(old); R=yaml.safe_load(open(P))
best=min(range(90,125),key=lambda w:sum(a!=b for a,b in zip(yaml.dump(O,sort_keys=False,allow_unicode=True,width=w).splitlines(),old.splitlines())))
print('width',best,yaml.dump(O,sort_keys=False,allow_unicode=True,width=best)==old)
open(P,'w').write(yaml.dump(R,sort_keys=False,allow_unicode=True,width=best))
assert yaml.safe_load(open(P))==R
print('round 1 unchanged',R['verifications'][0]==O['verifications'][0],'; outcomes unchanged',[x['outcome'] for x in R['outcomes']]==[x['outcome'] for x in O['outcomes']])
print({x['claim']:(x['outcome'],x.get('assumed')) for x in R['outcomes'][:11]}); print(len(R['verifications'][1]['results']))
E
python3 tools/entry.py check entries/memar-2026; git diff --stat attempts entries; rm -rf entries/memar-2026/__pycache__; date -u
```

```
width 110 True
round 1 unchanged True ; outcomes unchanged True
{'intra-ieeg-mean': ('reproduced', True), 'table2-ieeg-intra-subjects': ('partially_reproduced', True), 'cross-ieeg-mean': ('reproduced', True), 'table2-ieeg-cross-subjects': ('not_reproduced', True), 'cross-below-intra-ieeg': ('reproduced', True), 'fig4a-mask-sweep-ieeg': ('reproduced', True), 'full-mask-above-zero-ieeg': ('reproduced', True), 'fig5a-coverage-ieeg': ('not_reproduced', True), 'surrogate-ieeg': ('reproduced', True), 'surrogate-order-ieeg': ('not_reproduced', True), 'lagged-ieeg-no-gain': ('reproduced', True)}
20
0 error(s)
 attempts/memar-2026-01.yaml                   | 328 ++++++++++++++++++++------
 entries/memar-2026/README.md                  |  16 +-
 entries/memar-2026/entry.yaml                 |   6 +-
 entries/memar-2026/masking_coverage.ipynb     |  56 ++++-
 entries/memar-2026/reproduce_memar_2026.ipynb |  95 +++++---
 entries/memar-2026/smr.py                     |  35 ++-
 entries/memar-2026/surrogates_lagged.ipynb    |   9 +-
 7 files changed, 419 insertions(+), 126 deletions(-)
Tue Dec 29 09:29:32 UTC 2026
```

**Agent**

## Round 2 revision of memar-2026-01

**No outcome changed, and none is proposed.** The verifier agreed with all 20: 7 reproduced, 1 partially reproduced, 3 not reproduced and 9 EEG claims blocked. `entry.py all` passed on all three notebooks (32, 36 and 35 minutes), and `entry.py check` gives 0 errors.

**What I added**
- **Seed check for Local against Non-local (`fig5a-coverage-ieeg`, preprocessing b).** Local is below Non-local under all five seeds, by 0.0014 to 0.0031. The claim stays not reproduced, and the text now calls this nearly a tie.
- **Outputs the verifier found missing:**
  - Total signal size is 923 GB, not 845.
  - Behaviour labels last about 2 minutes, not "seconds to hours".
  - Apart from the mismatches already reported, all events in the two event tables agree within 1 ms.

**What I corrected**
- **Finding 1 (the `reaches` table)** is now `major` instead of `critical`, as the verifier rated it. It says the files do show the disagreement, and that the clock evidence is clear only for sub-06.
- **Assumptions:** `fig4a-mask-sweep-ieeg`, `lagged-ieeg-no-gain` and `surrogate-ieeg` are now marked `assumed`.
- **Preprocessing:** the summary, README and record now say that no single preprocessing reading gives the whole set of outcomes.
- **Stale figures:** these were replaced throughout, and sub-12's Table II SD is now 0.007. My round 1 responses are left as written, so they still quote the earlier run.
- **Speed:** cross-subject fits now run in parallel with a lower-memory correlation, and a worker crash at start-up is fixed.

**Things to know**
- **The run stamp no longer matches.** Last digits shift between executions (averages by up to 0.002, single cross-subject values by about 0.01). After the full run I corrected a few sentences in the notebooks and their executed copies, plus a docstring in `smr.py`. No code or outputs changed, but the next `entry.py run` will execute everything again.
- **The record still names `claude-opus-5-5` as the model.** This revision was made with `claude-opus-5-6`.

**What I did not do**
- **Movement plus rest trials:** not run, because the paper never defines a rest trial. The three not-reproduced outcomes and the partial one could differ under that reading.
- **Skipped for time, as disclosed in the record:** under preprocessing (b), the middle mask steps, the lagged model and end-matched surrogates; also the code's round-rule variant.
- **EEG claims:** still blocked as `not_runnable`, which the verifier accepted.
- **Question for a reader:** none added, since the verifier found no misreading that changes a test.

## End of run

31 turns, 147 minutes, $4.06 at API prices, result: success.
