# zhong-2026 · author-revise-2 · run 48022088095

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/zhong-2026/verifier-2-report.md; ls entries/zhong-2026 entries/zhong-2026/*
```

```
Tue Dec  8 08:45:26 UTC 2026
**Verification report, round 2: Zhong, Katkov & Tsodyks 2026 on DANDI:000207 0.220216.0323**

The claims file has 13 claims: 1 link claim and 12 paper claims. The attempt record has 13 outcomes, one per claim. No outcome carries `assumed: true`.

### 1. Outcomes

| Claim | Record | Agree? | Note |
|---|---|---|---|
| link-zheng-table-s2 | reproduced | yes | Cell 14: 19 of 19 subjects match on CBID, age and sex, and every file has units ≤ all cells. |
| methods-subjects-included | partially_reproduced | yes | Cells 21 and 22. The criterion gives no rule for a partial outcome, but "14 kept, the reason for the 4 exclusions matches, and the 18 does not" is a fair reading. See point A below on `measured`. |
| fig3a-dip-after-boundary | blocked, metadata_insufficient | yes | Reading (1a) cannot be run. Reading (1b) fails the chance-level comparison (cell 19). |
| fig3b-individual-subjects | blocked, metadata_insufficient | yes | Depends on fig3a. |
| fig3c-onset-control | blocked, metadata_insufficient | yes | Depends on fig3a. The ramp test is degenerate here (cell 35). |
| fig1d-basic-capacity-four, fig1d-chunking-retrieves-six, eq1-new-magic-number, fig2b-hierarchical-retrieval, figs2-delayed-hebbian-binding | blocked, other | yes | These are simulations and a derivation. |
| fig4a-universal-slope, fig4b-plateau-near-eight, fig4b-three-languages | blocked, other | yes on blocked | I gave data_missing in round 1. The record keeps "other" because the claims file marks these claims `data: elsewhere`, and it records that we disagree. I accept that; I did not have docs/protocol.md to check the rule it cites. |

**Assumptions.** None are flagged. The one outcome that is not blocked and rests on a choice is methods-subjects-included. It rests on reading (a), using [41]'s counts as labels, and on setting TWH138 aside. Both are stated in the notes and deviations, and both are reasonable.

### 2. Sentences the printed numbers do not support
[... 72 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "^#" docs/protocol.md | head -80; ls attempts 2>/dev/null | head; find . -path ./node_modules -prune -o -name "*zhong-2026*" -print | grep -v transcripts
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
[... 22 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 440,540p docs/protocol.md; cat attempts/zhong-2026-01.yaml
```

```
<persisted-output>
Output too large (29.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6f85416e-9352-460b-8ef3-9fd553c09d62/tool-results/bteg9p90a.txt

Preview (first 2KB):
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
[... 21 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6f85416e-9352-460b-8ef3-9fd553c09d62/tool-results/bteg9p90a.txt"
}
```

```
1	### 5. Record the attempt
2	
3	Write `attempts/<paper>-<nn>.yaml`, numbered after the paper's earlier attempts.
4	
5	- **`datasets`**: every dataset the attempt used, each with `archive`, `id`,
6	  the pinned `version`, its `doi` where the archive gives one, and
7	  `relation` as `papers/datasets/<paper>.yaml` gives it (`primary` or
8	  `reuses`). Use as many of the paper's datasets as can be loaded.
9	- **`missing_datasets`**: each dataset the paper's claims rest on that this
10	  attempt could not use, with `archive` and `id` where it has them, and
11	  `why` (not in any open archive, not yet converted, unreadable). A missing
12	  dataset does not stop the attempt: test what the others allow, and block
13	  each claim that needs a missing one with `dataset_missing`. The site flags
14	  the attempt, so that a later one can add the dataset.
15	
16	- **One outcome per claim**, including blocked ones. The outcome describes the
17	  result, not the method:
18	  - `reproduced`: the result matches the claim.
19	  - `partially_reproduced`: the effect is present but weaker, or holds only in
20	    part.
[... 466 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -A30 "id: methods-subjects-included" claims/zhong-2026.yaml; cat questions/zhong-2026.yaml
```

```
161:- id: methods-subjects-included
162-  statement: Four of the eighteen subjects of Zheng et al. 2022 are left out of the Figure 3
163-    analysis, because no onset-responsive or no cut-responsive neuron was detected in them,
164-    leaving 14.
165-  source: Methods E, paragraph 1
166-  quote: We have excluded four subjects out of eighteen in [41] from our analysis, because in
167-    those subjects either no neurons responding to the onset of the movie were detected, or no
168-    neurons responding to the onset of the cut were detected.
169-  data: with_labels
170-  depends_on:
171-  - link-zheng-table-s2
172-  expected:
173-  - quantity: subjects in the dataset's encoding sessions
174-    value: 18
175-    tolerance: 0
176-    unit: subjects
177-  - quantity: subjects included after the exclusion
178-    value: 14
179-    tolerance: 0
180-    unit: subjects
[... 34 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/zhong-2026; python - <<'E'
import json
nb=json.load(open('reproduce_zhong_2026.ipynb'))
for i,c in enumerate(nb['cells']):
    s=''.join(c['source'])
    if c['cell_type']=='markdown' and any(k in s for k in ['tenth','1 s','Sorting','chance','offset']):
        print('=== cell',i); print(s)
E
grep -n "tenth\|paired\|offset" README.md
```

```
=== cell 6
**Clock.** The spikes of TWH138 (sub-19) lie between about -7.0e12 and -7.0e12 + 2967 s, while its
trial table runs from 1 to 2892 s; the two do not share a clock, and no offset in the file relates
them. For the other 18 sessions, the protocol's check: decode, from the population's spike counts,
the 1 s after clip onset from the 1 s before it (cross-validated logistic regression), with the true
onset times and with every onset shifted by 30 s, which breaks the tie between windows and onsets;
and the paired t statistic over clips of the population's summed count after minus before onset, also
at recognition and time-discrimination image onsets, and its largest value over shifts of -12 to 12 s.
=== cell 8
**Clock, further checks.** The 1 s before clip onset holds the fixation cross (shown about 1 s before
each clip, printed above), so a flat onset contrast could hide a response. Two checks that do not rest
on that contrast, for the 18 sessions: whether the trial-averaged population PSTH from -1.5 to 2 s
around clip onset varies more across bins than with each onset moved by 5 to 60 s (200 draws), which
any time-locked response, at the fixation cross, the onset or the cut, would show; and the onset
contrast at every shift of the clip onsets over the whole session, in 0.5 s steps. Then, for the
sessions where the clock is shown, the population rate in 250 ms bins around clip onset, relative to
its mean from -1.5 to -1 s.
=== cell 10
**What the clock checks show.** `start_time` is the stimulus-on marker of the session's event channel
in every clip, and the fixation cross precedes it by 0.9 to 1.1 s. In the 11 sessions where the onset
[... 62 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/zhong-2026; python tools/entry.py 2>&1 | head; python ../../tools/entry.py --help 2>&1 | head -30; sed -n 130,160p chunking.py; grep -n "def window_counts" -A25 chunking.py; ls -la ../../executed/zhong-2026/
```

```
python: can't open file 'entries/zhong-2026/tools/entry.py': [Errno 2] No such file or directory
usage: entry.py [-h] [--output-dir OUTPUT_DIR] [--timeout TIMEOUT]
                [--max-minutes MAX_MINUTES] [--fresh] [--python PYTHON]
                [--before BEFORE]
                {lock,check,run,all,handover,upgrade-python,hash}
                entry [entry ...]

Lock, check and run one entry. This is the whole local workflow for a deposit.

    python tools/entry.py lock  entries/<name>   # pin the environment
    python tools/entry.py check entries/<name>   # validate metadata and conventions
    python tools/entry.py check entries/*/       # the same for every entry, in one process
    python tools/entry.py run   entries/<name>   # execute every notebook from a clean environment
    python tools/entry.py all   entries/<name>   # check, then run
    python tools/entry.py handover entries/<name> # the verifier's package, from the executed copies

`lock` compiles the entry's requirements.in (direct dependencies only) into
requirements.lock.txt with every version pinned.

`check` validates entry.yaml, and the claims and attempt files that mention
[... 75 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat executed/zhong-2026/.clean-run.json executed/zhong-2026/result.json; python - <<'E'
import json
nb=json.load(open('executed/zhong-2026/reproduce_zhong_2026.ipynb'))
for i in [3,4,5,17,19,27]:
    c=nb['cells'][i]
    print('=== cell',i,c['cell_type']); print(''.join(c['source']))
    for o in c.get('outputs',[]):
        print('--out--'); print(''.join(o.get('text',''))[:3000])
E
```

```
{
 "entry": "zhong-2026",
 "hash": "b62d4fd8ee9fe0e696c77cd0cc99c14d0a8bf8213ebaa1fb54932cba3dacdf34",
 "finished": 1796718697,
 "results": [
  {
   "notebook": "reproduce_zhong_2026.ipynb",
   "ok": true,
   "seconds": 371,
   "sha256": "a65e6b51875855cd4e7aff82293c168998a95d688723985da4b99aaf44adf4a4"
  }
 ]
}
{
 "entry": "zhong-2026",
 "python": "3.13",
 "results": [
  {
   "notebook": "reproduce_zhong_2026.ipynb",
   "ok": true,
[... 196 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/zhong-2026; grep -n "class Session" -A40 chunking.py | head -70; grep -n "def cuts" -A20 chunking.py
```

```
75:class Session:
76-    path: str
77-    identifier: str  # e.g. P64CS_CBID12; the part before "_CBID" is the ID of [41]
78-    subject_id: str
79-    age: str
80-    sex: str
81-    clip_start: np.ndarray
82-    clip_stop: np.ndarray
83-    category: np.ndarray  # 0 NB, 1 SB, 2 HB
84-    b: np.ndarray  # (n_clips, 3) boundary1..3 times
85-    spikes: list = field(default_factory=list)  # one array per unit, s
86-    unit_location: list = field(default_factory=list)
87-    n_recog: int = 0
88-    n_timediscrim: int = 0
89-    recog_start: np.ndarray | None = None
90-    timediscrim_start: np.ndarray | None = None
91-    fixcross: np.ndarray | None = None  # encoding_table fixcross_time
92-    ttl_on: np.ndarray | None = None  # acquisition/events timestamps with code 1 (stimulus on)
93-    unit_columns: tuple = ()
94-    unsorted: list = field(default_factory=list)  # (unit, spikes out of order, most negative step) as stored
[... 42 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/zhong-2026; python - <<'E'
import re
p='chunking.py'; s=open(p).read()
s=s.replace("""    unsorted: list = field(default_factory=list)  # (unit, spikes out of order, most negative step) as stored
""","""    unsorted: list = field(default_factory=list)  # (unit, spikes out of order, most negative step) as stored
    unsorted_raw: dict = field(default_factory=dict)  # unit -> spike times as stored, for units out of order
""")
s=s.replace("""            unit_columns=tuple(nwb.units.colnames), unsorted=unsorted,
""","""            unit_columns=tuple(nwb.units.colnames), unsorted=unsorted,
            unsorted_raw={u: np.asarray(spikes[u]) for u, _, _ in unsorted},
""")
open(p,'w').write(s)
E
git diff --stat chunking.py
```

```
entries/zhong-2026/chunking.py | 2 ++
 1 file changed, 2 insertions(+)
```

**Agent**

I've added a field to the helper so the stored (unsorted) spike array of the one affected unit is kept. Next: a notebook check comparing its window counts unsorted vs sorted, and the text fixes.

**Agent calls Bash**

```bash
cd entries/zhong-2026; python - <<'E'
import json
p='reproduce_zhong_2026.ipynb'; nb=json.load(open(p))
c=nb['cells'][3]; s=''.join(c['source'])
old='''      all(np.all(np.diff(x) >= 0) for s in sessions for x in s.spikes))
'''
new='''      all(np.all(np.diff(x) >= 0) for s in sessions for x in s.spikes))
# Whether sorting can change a result: the counts of each such unit, as stored and sorted, in 1 s windows and
# in 5 ms bins from -2 to 2 s around every clip onset, cut, NB virtual boundary and recognition image onset.
edges = np.round(np.arange(-2, 2.0001, 0.005), 3)
for s in sessions:
    for u, raw in s.unsorted_raw.items():
        ev_ = np.concatenate([s.clip_start, s.cuts("all")[0], s.recog_start])
        diff = sum(int((C.window_counts(raw, ev_, lo, hi) != C.window_counts(s.spikes[u], ev_, lo, hi)).sum())
                   for lo, hi in [(-1, 0), (0, 1)] + list(zip(edges[:-1], edges[1:])))
        print(f"{s.patient} unit {u}: windows whose spike count differs between the stored and the sorted times: {diff}")
'''
assert old in s
s=s.replace(old,new)
c['source']=s.splitlines(keepends=True)
json.dump(nb,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write('\n')
E
git diff --stat .; head -c 300 reproduce_zhong_2026.ipynb; git show HEAD:entries/zhong-2026/reproduce_zhong_2026.ipynb | head -c 300
```

```
entries/zhong-2026/chunking.py                | 2 ++
 entries/zhong-2026/reproduce_zhong_2026.ipynb | 9 +++++++++
 2 files changed, 11 insertions(+)
{
 "cells": [
  {
   "cell_type": "markdown",
   "id": "5d9871c2",
   "metadata": {},
   "source": [
    "# Zhong, Katkov & Tsodyks (2026), \"Synaptic Theory of Chunking in Working Memory\", on DANDI:000207\n",
    "\n",
    "- **Paper.** doi:10.7554/elife.109538. The claims file (`claims/zhong-2026{
 "cells": [
  {
   "cell_type": "markdown",
   "id": "5d9871c2",
   "metadata": {},
   "source": [
    "# Zhong, Katkov & Tsodyks (2026), \"Synaptic Theory of Chunking in Working Memory\", on DANDI:000207\n",
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/zhong-2026; python - <<'E'
import json
p='reproduce_zhong_2026.ipynb'; nb=json.load(open(p))
def rep(i, old, new):
    c=nb['cells'][i]; s=''.join(c['source']); assert old in s, (i, old); c['source']=s.replace(old,new).splitlines(keepends=True)
rep(18, "The same is computed here with 20 shuffles,", "The same is computed here, for the paired reading only, with 20 shuffles,")
rep(26, "At NB the boundary\ntrace peaks near 1 s, so the window from the dip to 1 s is empty and the ramp test fails mechanically;",
        "At NB the boundary\ntrace peaks at 700 ms or later, so the window from the dip to 1 s is too short and the ramp test fails mechanically;")
rep(30, "and its chance rate (0.02% for boundary and 0.25% for event cells) is about a tenth of the 2.11% and 2.26% of [41], so it is not the selection of [41].",
        "and its chance rate under the paired reading (0.02% for boundary and 0.25% for event cells) is about a hundredth and a ninth of the 2.11% and 2.26% of [41], so it is not the selection of [41]; the unpaired readings, whose chance rate was not computed, find as few cells (8 to 9).")
rep(39, "finds far fewer boundary and event cells than [41] reports, with a chance rate about a tenth of\ntheirs,",
        "finds far fewer boundary and event cells than [41] reports, with a chance rate (paired reading) about a\nhundredth of theirs for boundary cells and a ninth for event cells,")
json.dump(nb,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write('\n')
E
grep -n "tenth\|chance\|sort" README.md
```

```
(Bash completed with no output)
```

**Agent**

Text fixes made in the notebook. Running the entry now (about 6 minutes last time).

**Agent calls Bash**

```bash
cd  date -u; python tools/entry.py all entries/zhong-2026 2>&1 | tail -15; date -u
```

```
Tue Dec  8 08:46:20 UTC 2026
Installed kernelspec registry-zhong-2026 in executed/zhong-2026/.venv/share/jupyter/kernels/registry-zhong-2026
0 error(s)
pass  reproduce_zhong_2026.ipynb  (239 s)
Tue Dec  8 08:50:25 UTC 2026
```

**Agent calls Bash**

```bash
cd  python - <<'E'
import json
nb=json.load(open('executed/zhong-2026/reproduce_zhong_2026.ipynb'))
import re
for i,c in enumerate(nb['cells']):
    if c['cell_type']!='code': continue
    out=''.join(''.join(o.get('text','')) for o in c.get('outputs',[]))
    for l in out.splitlines():
        if any(k in l for k in ['differs between','out of order','chance rate','totals','boundary plus event','with dip and ramp','peak at 700','NB readings','edge','subjects']):
            print(i,'|',l[:300])
E
```

```
3 | subjects: 19  sessions: 19  units: 565  units by area: {'units_amygdala': 233, 'units_hippocampus': 279, 'units_parahippocampus': 53}
3 | units whose spike times are stored out of order: 1 of 565; TWH116 unit 8: 3 spikes out of order, largest step back 4.1 ms
3 | TWH116 unit 8: windows whose spike count differs between the stored and the sorted times: 4
14 | matched 19 of 19 table subjects; age agrees 19, sex agrees 19, units at most all cells 19
17 | totals: {'paired_literal_soft': 1, 'paired_literal_hard': 7, 'paired_literal_onset': 101, 'paired_pooled_soft': 3, 'paired_pooled_hard': 7, 'paired_pooled_onset': 101, 'unpaired_literal_soft': 1, 'unpaired_literal_hard': 7, 'unpaired_literal_onset': 100, 'unpaired_pooled_soft': 2, 'unpaired_pooled_h
17 | paired_literal: boundary plus event cells 8 (table 76), per-subject r = 0.33
17 | paired_pooled: boundary plus event cells 10 (table 76), per-subject r = 0.27
17 | unpaired_literal: boundary plus event cells 8 (table 76), per-subject r = 0.57
17 | unpaired_pooled: boundary plus event cells 9 (table 76), per-subject r = 0.48
19 | chance rate of boundary (soft) cells: mean 0.02% (range 0.00 to 0.18%), [41]: 2.11%
19 | chance rate of event (hard) cells: mean 0.25% (range 0.00 to 1.09%), [41]: 2.26%
21 | subjects with encoding sessions in the dataset: 19; with spike times on the trial clock: 18
21 |                                           reading  subjects  kept                                                                                            excluded  P64CS_kept  TWH120_kept
21 | 0                 (a) [41] table, all 19 subjects        19    15                                                                      TWH103, TWH109, TWH111, TWH125        True         True
21 | 1  (a) [41] table, 18 subjects on the trial clock        18    14                                                                      TWH103, TWH109, TWH111, TWH125        True         True
24 |             selection       subset   cuts  
[... 13 more lines not kept]
```

**Agent**

The new check shows sorting does change 4 window counts for TWH116 unit 8, so "sorting changed no printed result" needs to be stated more carefully. Let me size this.

**Agent calls Bash**

```bash
cd  grep -n "def load\|^def " entries/zhong-2026/chunking.py | head -30; python - <<'E'
import json
nb=json.load(open('executed/zhong-2026/reproduce_zhong_2026.ipynb'))
print(''.join(nb['cells'][1]['source'])[:1500])
E
```

```
62:def list_assets(version: str = VERSION) -> list[dict]:
68:def asset_url(asset_id: str, version: str = VERSION) -> str:
123:def load_session(asset: dict, version: str = VERSION) -> Session:
168:def window_counts(spikes: np.ndarray, times: np.ndarray, lo: float, hi: float) -> np.ndarray:
173:def _t_paired(d: np.ndarray) -> np.ndarray:
182:def _t_two(x: np.ndarray, mask: np.ndarray) -> np.ndarray:
197:def perm_paired(post: np.ndarray, pre: np.ndarray, rng, alternative="two-sided") -> float:
208:def perm_two(a: np.ndarray, b: np.ndarray, rng, alternative="two-sided") -> float:
220:def _pval(t0, tp, alternative):
228:def post_pre_test(post, pre, rng, paired, alternative="two-sided"):
234:def classify_unit(spk: np.ndarray, cut_t: np.ndarray, cut_k: np.ndarray, onsets: np.ndarray,
262:def classify_session(s: Session, rng, paired: bool, which: str = "all") -> list[dict]:
269:def unit_rates(spk: np.ndarray, times: np.ndarray, bin_s: float, smooth_sd: float | None):
284:def pooled_trace(spikes: list, times: np.ndarray, bin_s: float, smooth_sd):
293:def zscore(trace: np.ndarray, centers: np.ndarray, ref: str) -> np.ndarray:
299:def dip_ramp(bound: np.ndarray | None, rest: np.ndarray, centers: np.ndarray,
356:def zheng_table():
363:def spikes_on_trial_clock(s: Session) -> bool:
370:def select_units(sessions: list, paired: bool, which: str, seed: int):
381:def shuffled_selection_rate(sessions: list, n_shuffle: int, seed: int, paired: bool = True):
[... 22 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python - <<'E'
import json
nb=json.load(open('executed/zhong-2026/reproduce_zhong_2026.ipynb'))
print(''.join(nb['cells'][2]['source'])[:1500])
E
```

```
## Data check

Every file is listed with what it holds. The units table has only `spike_times` and `electrodes`: no
column classifies a unit as a boundary, event or onset cell. The encoding table has, per clip,
`start_time`, `stop_time`, `fixcross_time`, `stimCategory` (0 NB, 1 SB, 2 HB, from the clip names
NB_, SB_, HB_), `boundary1_time` to `boundary3_time` and `Clip_name`. One unit's spike times are
stored out of order (printed below); the helper sorts every unit's spike times on loading, since all
counts use `np.searchsorted`.
```

**Agent calls Bash**

```bash
cd entries/zhong-2026; time ../../executed/zhong-2026/.venv/bin/python - <<'E'
import numpy as np, chunking as C
a=[x for x in C.list_assets() if x['path'].startswith('sub-10/')]
s=C.load_session(a[0]); print(s.identifier, s.unsorted)
raw=s.unsorted_raw[8]; srt=s.spikes[8]
i=np.where(np.diff(raw)<0)[0]; print("out of order at", raw[i[0]-2:i[-1]+3])
ev=np.concatenate([s.clip_start, s.cuts("all")[0], s.recog_start])
edges=np.round(np.arange(-2,2.0001,0.005),3)
tot=0
for lo,hi in [(-1,0),(0,1)]+list(zip(edges[:-1],edges[1:])):
    a_=C.window_counts(raw,ev,lo,hi); b_=C.window_counts(srt,ev,lo,hi); tot+=len(a_)
    d=np.where(a_!=b_)[0]
    for j in d: print(lo,hi,ev[j],a_[j],b_[j])
print("windows",tot, "spikes", len(srt))
E
```

```
TWH116_CBID10 [(8, 3, -0.004118000000005395)]
out of order at [350.96912475 351.01106775 351.04880775 351.04473275 351.81638775
 351.85661575 351.92568475 351.98799375 352.06137575 353.2191135
 353.80596675 354.24311825 355.66675575 355.67137575 356.0753835
 356.346827   356.35115675 357.54851675 358.09284175 358.11952925
 358.52899975 359.06219925 359.85216925 359.89319425 359.95911725
 360.01972625 360.09488225 360.54035825 360.6261195  361.37348725
 361.867816   362.334214   362.425546   362.489297   363.34939925
 363.36930375 363.585587   364.2273935  364.47620375 364.95457675
 365.31304975 365.445159   365.564947   366.205833   366.923415
 366.919297   367.4841305  367.972562   367.98663025 368.0346665
 368.383195   368.63727975 369.1423615  369.9006555  370.3702225
 370.4593145  370.5234035  371.6418285  371.7498815  371.9156565
 372.176952   372.3955835  372.4295355  375.8456565  376.09213
 376.09778125 376.79324425 376.82977475 377.796255   377.8543045
 378.5472815  379.6078085  379.7194775  379.8820055  380.10450075
 380.48357475 380.54549675 380.61795275 381.06636225 381.1607765
 381.58075775 382.3184685  382.8328455  383.3971995  383.85249375
 383.94486575 384.00609675 384.12302675 384.14231775 384.25233875
 384.29118275 384.32615975 384.39522875 384.40659475 384.41309175
[... 183 more lines not kept]
```

**Agent**

Sorting changes only 4 of 324,810 window counts for that unit (one spike moves to the next 5 ms bin at two events), and none of the 1 s windows. I'll make the notebook print this split.

**Agent calls Bash**

```bash
cd entries/zhong-2026; python - <<'E'
import json
p='reproduce_zhong_2026.ipynb'; nb=json.load(open(p))
c=nb['cells'][3]; s=''.join(c['source'])
old=s[s.index("        diff = sum("):s.index("rates = np.array")]
new='''        for name, wins in [("1 s windows", [(-1, 0), (0, 1)]), ("5 ms bins", list(zip(edges[:-1], edges[1:])))]:
            d = [C.window_counts(raw, ev_, lo, hi) - C.window_counts(s.spikes[u], ev_, lo, hi) for lo, hi in wins]
            print(f"{s.patient} unit {u}, {name}: counts that differ between the stored and the sorted times "
                  f"{sum(int((x != 0).sum()) for x in d)} of {sum(x.size for x in d)}, net change {int(sum(x.sum() for x in d))}")
'''
s=s.replace(old,new)
c['source']=s.splitlines(keepends=True)
json.dump(nb,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write('\n')
E
git diff reproduce_zhong_2026.ipynb | head -80
```

```
diff --git a/entries/zhong-2026/reproduce_zhong_2026.ipynb b/entries/zhong-2026/reproduce_zhong_2026.ipynb
index 4b85883..f91a452 100644
--- a/entries/zhong-2026/reproduce_zhong_2026.ipynb
+++ b/entries/zhong-2026/reproduce_zhong_2026.ipynb
@@ -121,12 +121,16 @@
     "      + \"; \".join(f\"{p} unit {u}: {n} spikes out of order, largest step back {-1000 * st:.1f} ms\" for p, u, n, st in unsorted))\n",
     "print(\"spike times sorted within every unit after loading (the helper sorts them):\",\n",
     "      all(np.all(np.diff(x) >= 0) for s in sessions for x in s.spikes))\n",
-    "ttl_d = np.concatenate([[np.min(np.abs(s.ttl_on - c)) for c in s.clip_start] for s in sessions])\n",
-    "print(f\"clip start_time against the nearest stimulus-on marker (code 1) of acquisition/events: largest difference \"\n",
-    "      f\"{1000 * ttl_d.max():.3f} ms over {len(ttl_d)} clips; stimulus-on markers per session {sorted({len(s.ttl_on) for s in sessions})}\")\n",
-    "fx = np.concatenate([s.clip_start - s.fixcross for s in sessions])\n",
-    "gap = np.concatenate([s.fixcross[1:] - s.clip_stop[:-1] for s in sessions])\n",
-    "print(f\"start_time minus fixcross_time: {fx.min():.3f} to {fx.max():.3f} s; next fixation cross after a clip's stop_time: {gap.min():.3f} to {gap.max():.3f} s\")\n",
+    "# Whether sorting can change a result: the counts of each such unit, as stored and sorted, in 1 s windows and\n",
+    "# in 5 ms bins from -2 to 2 s around every clip onset, cut, NB virtual boundary and recognition image onset.\n",
+    "edges = np.round(np.arange(-2, 2.0001, 0.005), 3)\n",
+    "for s in sessions:\n",
+    "    for u, raw in s.unsorted_raw.items():\n",
+    "        ev_ = np.concatenate([s.clip_start, s.cuts(\"all\")[0], s.recog_start])\n",
[... 45 more lines not kept]
```

**Agent**

My edit accidentally dropped the marker and fixation-cross lines; restoring them.

**Agent calls Bash**

```bash
cd entries/zhong-2026; python - <<'E'
import json
p='reproduce_zhong_2026.ipynb'; nb=json.load(open(p))
c=nb['cells'][3]; s=''.join(c['source'])
lost='''ttl_d = np.concatenate([[np.min(np.abs(s.ttl_on - c)) for c in s.clip_start] for s in sessions])
print(f"clip start_time against the nearest stimulus-on marker (code 1) of acquisition/events: largest difference "
      f"{1000 * ttl_d.max():.3f} ms over {len(ttl_d)} clips; stimulus-on markers per session {sorted({len(s.ttl_on) for s in sessions})}")
fx = np.concatenate([s.clip_start - s.fixcross for s in sessions])
gap = np.concatenate([s.fixcross[1:] - s.clip_stop[:-1] for s in sessions])
print(f"start_time minus fixcross_time: {fx.min():.3f} to {fx.max():.3f} s; next fixation cross after a clip's stop_time: {gap.min():.3f} to {gap.max():.3f} s")
'''
s=s.replace("rates = np.array", lost+"rates = np.array")
c['source']=s.splitlines(keepends=True)
json.dump(nb,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write('\n')
E
git diff reproduce_zhong_2026.ipynb | head -30
```

```
diff --git a/entries/zhong-2026/reproduce_zhong_2026.ipynb b/entries/zhong-2026/reproduce_zhong_2026.ipynb
index 4b85883..d0ba9dc 100644
--- a/entries/zhong-2026/reproduce_zhong_2026.ipynb
+++ b/entries/zhong-2026/reproduce_zhong_2026.ipynb
@@ -121,6 +121,16 @@
     "      + \"; \".join(f\"{p} unit {u}: {n} spikes out of order, largest step back {-1000 * st:.1f} ms\" for p, u, n, st in unsorted))\n",
     "print(\"spike times sorted within every unit after loading (the helper sorts them):\",\n",
     "      all(np.all(np.diff(x) >= 0) for s in sessions for x in s.spikes))\n",
+    "# Whether sorting can change a result: the counts of each such unit, as stored and sorted, in 1 s windows and\n",
+    "# in 5 ms bins from -2 to 2 s around every clip onset, cut, NB virtual boundary and recognition image onset.\n",
+    "edges = np.round(np.arange(-2, 2.0001, 0.005), 3)\n",
+    "for s in sessions:\n",
+    "    for u, raw in s.unsorted_raw.items():\n",
+    "        ev_ = np.concatenate([s.clip_start, s.cuts(\"all\")[0], s.recog_start])\n",
+    "        for name, wins in [(\"1 s windows\", [(-1, 0), (0, 1)]), (\"5 ms bins\", list(zip(edges[:-1], edges[1:])))]:\n",
+    "            d = [C.window_counts(raw, ev_, lo, hi) - C.window_counts(s.spikes[u], ev_, lo, hi) for lo, hi in wins]\n",
+    "            print(f\"{s.patient} unit {u}, {name}: counts that differ between the stored and the sorted times \"\n",
+    "                  f\"{sum(int((x != 0).sum()) for x in d)} of {sum(x.size for x in d)}, net change {int(sum(x.sum() for x in d))}\")\n",
     "ttl_d = np.concatenate([[np.min(np.abs(s.ttl_on - c)) for c in s.clip_start] for s in sessions])\n",
     "print(f\"clip start_time against the nearest stimulus-on marker (code 1) of acquisition/events: largest difference \"\n",
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/zhong-2026; python - <<'E'
import json
p='reproduce_zhong_2026.ipynb'; nb=json.load(open(p))
c=nb['cells'][2]; s=''.join(c['source'])
old="counts use `np.searchsorted`."
assert old in s
s=s.replace(old,"counts use `np.searchsorted`. How many of that unit's window counts sorting changes is printed too.")
c['source']=s.splitlines(keepends=True)
json.dump(nb,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write('\n')
E
cd ../..; python tools/entry.py all entries/zhong-2026 2>&1 | tail -3; python - <<'E'
import json
nb=json.load(open('executed/zhong-2026/reproduce_zhong_2026.ipynb'))
out=''.join(''.join(o.get('text','')) for o in nb['cells'][3].get('outputs',[]))
print('\n'.join(out.splitlines()[-9:]))
E
date -u
```

```
Installed kernelspec registry-zhong-2026 in executed/zhong-2026/.venv/share/jupyter/kernels/registry-zhong-2026
0 error(s)
pass  reproduce_zhong_2026.ipynb  (237 s)
NB virtual boundary relative to clip start: 4.000 to 4.000 s; half the NB clip length: 3.44 to 4.33 s
units table columns per file: {'spike_times, electrodes': 19}
units whose spike times are stored out of order: 1 of 565; TWH116 unit 8: 3 spikes out of order, largest step back 4.1 ms
spike times sorted within every unit after loading (the helper sorts them): True
TWH116 unit 8, 1 s windows: counts that differ between the stored and the sorted times 0 of 810, net change 0
TWH116 unit 8, 5 ms bins: counts that differ between the stored and the sorted times 4 of 324000, net change 0
clip start_time against the nearest stimulus-on marker (code 1) of acquisition/events: largest difference 0.000 ms over 1710 clips; stimulus-on markers per session [450]
start_time minus fixcross_time: 0.900 to 1.100 s; next fixation cross after a clip's stop_time: 0.002 to 217.519 s
mean firing rates: median 1.95 Hz, range 0.005 to 22.90 Hz
Tue Dec  8 08:54:59 UTC 2026
```

**Agent**

Now the attempt record. Checking the README for affected phrasing first.

**Agent calls Bash**

```bash
cd  grep -n -i "chance\|offset\|1 s\|sort\|19\b" entries/zhong-2026/README.md | head
```

```
(Bash completed with no output)
```

**Agent**

Now the record edits (points A to F, and the round-2 verification entry).

**Agent calls Bash**

```bash
cd  python - <<'E'
p='attempts/zhong-2026-01.yaml'; s=open(p).read()
def rep(old,new):
    global s
    assert s.count(old)==1, old
    s=s.replace(old,new)
# A
rep("""  measured:
  - 19
  - 14
""","""  measured:
  - 19
  - 15
""")
rep("""    This keeps 14 of the 18 subjects whose spike times are on the trial clock, and 15 of all 19. P64CS""",
"""    This keeps 15 of all 19 subjects (the values under measured), and 14 of the 18 whose spike times
    are on the trial clock. P64CS""")
rep("""    the excluded sets differ from the paper's, but that re-selection is not the selection of [41] (its
    chance rate is about a tenth of theirs; see fig3a-dip-after-boundary).""",
"""    the excluded sets differ from the paper's, but that re-selection is not the selection of [41] (its
    chance rate under the paired reading is about a hundredth of theirs for boundary cells and a ninth
    for event cells; see fig3a-dip-after-boundary).""")
# B, C
rep("""    counts 42 and 34 for them (76), with a per-subject correlation of 0.27 to 0.57. With the boundary
    labels shuffled (20 shuffles) the selection's chance rate is 0.02% for boundary and 0.25% for event
    cells, against 2.11% and 2.26% in [41]. Following""",
"""    counts 42 and 34 for them (76), with a per-subject correlation of 0.27 to 0.57. With the boundary
    labels shuffled (20 shuffles) the chance rate of the paired reading is 0.02% for boundary and 0.25%
    for event cells, against 2.11% and 2.26% in [41], about a hundredth and a ninth of them; it was not
    computed for the unpaired readings, which find as few cells (8 to 9). Following""")
# F
rep("""  - Spike times are sorted on loading; one unit (TWH116 unit 8) is stored with 3 spikes out of order,
    by at most 4.1 ms. Sorting changed no printed result.""",
"""  - Spike times are sorted on loading; one unit (TWH116 unit 8) is stored with 3 spikes out of order,
    by at most 4.1 ms. Sorting changes none of that unit's 810 counts in 1 s windows around clip onsets,
    cuts, NB virtual boundaries and recognition onsets, and 4 of its 324000 counts in 5 ms bins from -2
    to 2 s around them, with no net change. The unsorted data are not run in the notebook; the numbers
    of round 1, computed before sorting, are the same as after it.""")
# D
rep("""    contrast above 4.61, against 12.72 to 43.96 near zero shift in the other 7. The encoding start_time
    equals the stimulus-on marker of the event channel in every clip, so no constant offset relates
    the spikes and the encoding table there; whether they share a clock in those 11 sessions could not
    be shown.""",
"""    contrast above 4.61, against 12.72 to 43.96 near zero shift in the other 7, so no constant offset
    relates the spikes and the encoding table there. The encoding start_time equals the stimulus-on
    marker of the event channel in every clip (450 markers per session), which ties the table to the
    event channel, and TWH101, TWH110 and TWH113 respond at recognition image onsets; this suggests
    that in those 3 sessions the spikes share the event clock and the population does not respond at
    clip onset. Whether spikes and table share a clock in the 11 sessions could not be shown.""")
rep("""    event cells where they count 76, so the selection could not be repeated.""","""    event cells where they count 76, so the selection could not be repeated.""")
rep("""  statement: The cell selection of Zheng et al. 2022, applied as its Methods describe to these files,
    gives 1 to 3 boundary and 7 event cells and a chance rate near 0.02% and 0.25% where they report
    42 and 36 cells and 2.11% and 2.26%;""",
"""  statement: The cell selection of Zheng et al. 2022, applied as its Methods describe to these files,
    gives 1 to 3 boundary and 7 event cells, and under the paired reading a chance rate near 0.02% and
    0.25%, where they report 42 and 36 cells and 2.11% and 2.26%;""")
open(p,'w').write(s)
E
grep -n "tenth\|near 1 s" attempts/zhong-2026-01.yaml
```

```
(Bash completed with no output)
```

**Agent calls Bash**

```bash
cd  grep -n -i "included\|problem 3\|^3\.\|evidence" transcripts/zhong-2026/verifier-1-report.md | head -30
```

```
10:| methods-subjects-included | partially_reproduced | Under reading (a), cell 17 excludes exactly the four subjects TWH103, TWH109, TWH111 and TWH125, and keeps P64CS and TWH120. But cell 3 finds 19 subjects with encoding data, while the claim expects 18 with tolerance 0. "18 kept, 14 included" only holds after the notebook drops TWH138 because its spikes are on a different clock, which is the notebook's own exclusion. Under the re-selection readings (b), only 5 to 9 subjects are kept. |
30:2. **[affects a conclusion]** Cell 7 shows no population response at clip onset in 11 of 18 sessions. Several of these have 5 to 7 onset cells in [41]'s table (TWH101, TWH110, TWH116, P64CS, TWH113), and TWH101, TWH110 and TWH113 do respond at recognition onsets. This points to an encoding-clock or spike-order problem (see 1) in those sessions. The notebook reports a "clock shown" subset but still uses all sessions as "included", and searched offsets of only ±12 s.
31:3. **[affects a conclusion]** Reading (1b) fails the chance-level comparison with [41] (cell 15), so it does not reproduce [41]'s selection. The notebook rightly declines to base fig3a/b/c outcomes on it. Its own summary still shows partial verdicts under (1b), which should not be read as evidence either way.
37:9. **Claims-file issue (report only).** methods-subjects-included expects 18 subjects in the dataset's encoding sessions. The claims file's own link claim, and the archive, have 19. The paper's "eighteen in [41]" fits only if one subject (probably TWH138, whose clock is broken) was already dropped, which the paper does not say.
```

**Agent**

Adding the two omitted round-1 points to the fig3a reason and writing the round-2 verification entry.

**Agent calls Bash**

```bash
cd  python - <<'E'
p='attempts/zhong-2026-01.yaml'; s=open(p).read()
old="""      encoding-clock or spike-order problem, with offsets searched only over 12 s either way (problem
      2). The NB reference"""
new="""      encoding-clock or spike-order problem, with offsets searched only over 12 s either way, and the
      notebook reports a "clock shown" subset but still uses all sessions as "included" (problem 2). The
      partial verdicts the notebook still shows under (1b) should not be read as evidence either way
      (problem 3). The NB reference"""
assert s.count(old)==1; s=s.replace(old,new)
s=s.rstrip('\n')+'\n'+'''- date: '2026-12-08'
  kind: agent
  by: >-
    Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
  reviewed: >-
    Round 2. The full executed notebook with its conclusions and summary, the helper module, the claims
    file, the attempt record, the README and the round-1 report, with the paper. Report in
    transcripts/zhong-2026/verifier-2-report.md.
  results:
  - claim: link-zheng-table-s2
    agrees: true
    outcome: reproduced
    reason: >-
      Cell 14: 19 of 19 subjects match on CBID, age and sex, and every file has units at most all
      cells. The by-eye recheck of the Table S2 transcription cannot be checked from the notebook.
    response: >-
      No change; the recheck against page 16 of the supplementary PDF was made outside the notebook,
      as the notes say. Outcome unchanged.
  - claim: methods-subjects-included
    agrees: true
    outcome: partially_reproduced
    reason: >-
      Cells 21 and 22. The criterion gives no rule for a partial outcome, but "14 kept, the reason for
      the 4 exclusions matches, and the 18 does not" is a fair reading. measured [19, 14] mixes two
      subject sets: cell 21 gives 19 subjects with 15 kept, or 18 subjects with 14 kept; it should be
      [19, 15], or [18, 14] with the TWH138 exclusion stated. The quote from [41], "analyzed across 19
      subjects", cannot be checked from the notebook. The 18 against 19 question is still open on the
      claims-file side.
    response: >-
      measured is now [19, 15], the analysis over all 19 subjects, which cell 21 lists first; the notes
      say which set each count belongs to. The chance-rate wording in the notes now says a hundredth
      for boundary cells and a ninth for event cells, under the paired reading. The 18 against 19
      question stays with the reader in questions/zhong-2026.yaml. Outcome unchanged.
  - claim: fig3a-dip-after-boundary
    agrees: true
    outcome: blocked
    reason: >-
      Blocked, metadata_insufficient. Reading (1a) cannot be run; reading (1b) fails the chance-level
      comparison (cell 19). The chance rate, 0.02% against 2.11% for boundary cells and 0.25% against
      2.26% for event cells, is about 1/100 and 1/9, so "about a tenth" holds only for event cells. It
      was computed for the paired reading only, which the text should say; the conclusion is not at
      risk, as the unpaired variants also find only 8 to 9 cells. Cell 26 says the NB boundary trace
      peaks near 1 s, but in 12 of 32 readings it peaks at 713 to 725 ms. "Sorting changed no printed
      result" cannot be checked from the notebook's outputs; it is consistent with the round-1 numbers,
      and with only 3 spikes in 1 unit out of order it is accepted. Round-1 reasons omitted problem
      2's point that all sessions are still counted as included, and the note that the (1b) partial
      verdicts are not evidence either way.
    response: >-
      The notebook's conclusion and summary, the notes and the methods_unavailable finding now give the
      chance rate as about a hundredth (boundary) and a ninth (event) of [41]'s, under the paired
      reading, and say that the unpaired readings find as few cells. Cell 26 now says the NB boundary
      trace peaks at 700 ms or later. The data check now prints, for TWH116 unit 8, the counts that
      sorting changes, and the deviation says what it prints: none of 810 counts in 1 s windows and 4
      of 324000 in 5 ms bins, with no net change. The two omitted round-1 points are added to the
      round-1 reason. Outcome unchanged.
  - claim: fig3b-individual-subjects
    agrees: true
    outcome: blocked
    reason: Blocked, metadata_insufficient. Depends on fig3a.
    response: No change. Outcome unchanged.
  - claim: fig3c-onset-control
    agrees: true
    outcome: blocked
    reason: >-
      Blocked, metadata_insufficient. Depends on fig3a. The ramp test is degenerate here (cell 35).
    response: No change. Outcome unchanged.
  - claim: fig1d-basic-capacity-four
    agrees: true
    outcome: blocked
    reason: These are simulations and a derivation.
    response: No change.
  - claim: fig1d-chunking-retrieves-six
    agrees: true
    outcome: blocked
    reason: These are simulations and a derivation.
    response: No change.
  - claim: eq1-new-magic-number
    agrees: true
    outcome: blocked
    reason: These are simulations and a derivation.
    response: No change.
  - claim: fig2b-hierarchical-retrieval
    agrees: true
    outcome: blocked
    reason: These are simulations and a derivation.
    response: No change.
  - claim: figs2-delayed-hebbian-binding
    agrees: true
    outcome: blocked
    reason: These are simulations and a derivation.
    response: No change.
  - claim: fig4a-universal-slope
    agrees: true
    outcome: blocked
    reason: >-
      Agrees on blocked. It gave data_missing in round 1; the record keeps other because the claims
      file marks these claims data elsewhere, and records that they disagree. It accepts that, without
      having docs/protocol.md to check the rule cited.
    response: No change; blocked_by stays other.
  - claim: fig4b-plateau-near-eight
    agrees: true
    outcome: blocked
    reason: Agrees on blocked, and accepts blocked_by other, as for fig4a-universal-slope.
    response: No change; blocked_by stays other.
  - claim: fig4b-three-languages
    agrees: true
    outcome: blocked
    reason: Agrees on blocked, and accepts blocked_by other, as for fig4a-universal-slope.
    response: No change; blocked_by stays other.
'''
open(p,'w').write(s)
E
python tools/entry.py check entries/zhong-2026 2>&1 | tail -5
```

```
0 error(s)
```

**Agent calls Bash**

```bash
cd  git status --short | grep -v "^ M tools\|^?? \|^ D tools"; python -c "import yaml;d=yaml.safe_load(open('attempts/zhong-2026-01.yaml'));print(len(d['verifications']), d['outcomes'][1]['measured'])"
```

```
M attempts/zhong-2026-01.yaml
 M entries/zhong-2026/chunking.py
 M entries/zhong-2026/reproduce_zhong_2026.ipynb
2 [19, 15]
```

**Agent**

No outcome changed, and nothing is proposed for a third round. The round-2 verifier agreed with all 13 outcomes and said nothing it raised would change one. The entry re-ran cleanly with `python tools/entry.py all entries/zhong-2026` (0 check errors, notebook passes in 237 s), and the conclusions match the new outputs.

**What I corrected, by report point:**
- **A. methods-subjects-included:** `measured` is now [19, 15]. Both numbers now come from the analysis over all 19 subjects, which cell 21 lists first. The notes now say which subject set each count belongs to.
- **B and C. Chance rate behind the fig3a block:** "about a tenth" is replaced everywhere it appeared: notebook cell 30, the summary in cell 39, the notes on methods-subjects-included and fig3a, and the methods_unavailable finding. The rate is about a hundredth of [41]'s for boundary cells and a ninth for event cells, and the text now says it was computed for the paired reading only. The unpaired readings, whose rate was not computed, find as few cells (8 to 9). Cell 18 also says "paired reading only".
- **D. Finding of kind other:** I reordered it. "No constant offset" now rests on the offset scan. The marker match is described as tying the table to the event channel. I added the verifier's evidence: 450 markers per session, and TWH101, TWH110 and TWH113 respond at recognition onsets, which suggests those 3 sessions share the event clock.
- **E. Cell 26:** "peaks near 1 s" now reads "peaks at 700 ms or later".
- **F. "Sorting changed no printed result":** this needed a new output, not just a wording change.
  - The helper now keeps the stored, unsorted spike times of the one affected unit (TWH116 unit 8), and the data check prints how many of its window counts sorting changes.
  - The result: 0 of 810 counts in 1 s windows change, and 4 of 324000 counts in 5 ms bins, with no net change. The 4 come from one spike moving to the next bin at two events.
  - So the old sentence was slightly too strong. The deviation now states these numbers. It also says the unsorted data are not run in the notebook, and that the round-1 numbers, computed before sorting, are unchanged.
- **Round-1 reasons:** I added the two points the record had left out (problem 2, all sessions still counted as included; problem 3, the (1b) partial verdicts are not evidence either way).

The round-2 entry is recorded under `verifications`, in the verifier's wording, with a response for each claim.

**Not done:**
- **G. Not checkable from the notebook:** the by-eye recheck of the Table S2 transcription and the quote from [41] ("analyzed across 19 subjects") are still outside the notebook. The record says so; I added nothing for them.
- **18 against 19 subjects:** the question already in `questions/zhong-2026.yaml` stays open for a reader. The claims file is unchanged.

Nothing was committed or pushed.

## End of run

26 turns, 11 minutes, $1.12 at API prices, result: success.
