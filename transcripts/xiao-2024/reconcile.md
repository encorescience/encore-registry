# xiao-2024 · reconcile · run 52514375141

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; ls entries/xiao-2024 earlier-entry attempts tools; git status --short | head; awk '/Repeat attempts/{f=1} f' docs/protocol.md | head -150
```

```
Tue Dec 29 11:58:15 UTC 2026
LICENSE
LICENSE-data
README.md
attempts
bunfig.toml
claims
docs
earlier-entry
entries
n-desk.png
n-phone.png
n-phone2.png
node_modules
ov-papers-rows.png
package-lock.json
package.json
paper
papers
pnpm-lock.yaml
[... 1022 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/xiao-2024-01.yaml; echo =======; cat attempts/xiao-2024-02.yaml
```

```
<persisted-output>
Output too large (119.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0dfebbb6-6073-4f2b-9428-d4c1f07625b9/tool-results/bmcyon22q.txt

Preview (first 2KB):
schema_version: 3
id: xiao-2024-01
datasets:
- archive: dandi
  id: "000628"
  version: 0.240501.1912
  doi: 10.48324/dandi.000628/0.240501.1912
  relation: primary
paper: doi:10.1038/s41593-024-01631-5
date: 2026-12-10
entry: xiao-2024
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 27 more lines not kept]
```

**Agent calls Bash**

```bash
cat schemas/attempt.schema.json; tools/blind.sh audit xiao-2024
```

```
<persisted-output>
Output too large (29.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0dfebbb6-6073-4f2b-9428-d4c1f07625b9/tool-results/bb32rknzy.txt

Preview (first 2KB):
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "One attempt at reproducing the claims of a target",
  "description": "Draft. To be revised after the pilot. An attempt is recorded whether or not it produced a working notebook.",
  "type": "object",
  "additionalProperties": false,
  "required": [
    "schema_version",
    "id",
    "datasets",
    "paper",
    "date",
    "provenance",
    "outcomes"
  ],
  "properties": {
[... 42 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import yaml
a=yaml.safe_load(open('attempts/xiao-2024-01.yaml'));b=yaml.safe_load(open('attempts/xiao-2024-02.yaml'))
print(a.keys(),b.keys())
A={o['claim']:o for o in a['outcomes']};B={o['claim']:o for o in b['outcomes']}
for k in dict.fromkeys(list(A)+list(B)):
  x=A.get(k,{}).get('outcome');y=B.get(k,{}).get('outcome');print(k,x,y,'<<<<' if x!=y else '')
for n,r in(('01',a),('02',b)):
  print('\n#####',n)
  for i,f in enumerate(r.get('findings',[]),1): print(i,yaml.dump(f,width=1000,sort_keys=False,allow_unicode=True))
E
```

```
dict_keys(['schema_version', 'id', 'datasets', 'paper', 'date', 'entry', 'provenance', 'inputs', 'outcomes', 'findings', 'verifications']) dict_keys(['schema_version', 'id', 'datasets', 'paper', 'date', 'entry', 'provenance', 'inputs', 'outcomes', 'findings', 'verifications'])
code-db-link reproduced reproduced 
dataset-scale reproduced reproduced 
areas-per-monkey not_reproduced partially_reproduced <<<<
presentation-design reproduced reproduced 
fig1cde-eye-movements reproduced reproduced 
fig1g-fr-follows-presentation not_reproduced partially_reproduced <<<<
fig2b-face-neurons blocked partially_reproduced <<<<
fig2b-fsi-correlated blocked reproduced <<<<
fig2b-few-fsi-differ blocked partially_reproduced <<<<
fig2e-face-responses-follow-fixation blocked reproduced <<<<
fig2e-face-adaptation blocked reproduced <<<<
ed1-large-saccades blocked reproduced <<<<
fig3b-visually-selective reproduced reproduced 
fig3c-gaze-specific reproduced reproduced 
fig3e-example-neuron reproduced reproduced 
fig3h-gaze-specific-dynamics reproduced reproduced 
ed2a-within-between reproduced reproduced 
ed2bc-zeroth-vs-nonzeroth partially_reproduced partially_reproduced 
fig4a-spatial-precision partially_reproduced partially_reproduced 
[... 116 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '/reconciliation/,$p' schemas/attempt.schema.json | head -230; grep -n '"findings"' -A70 schemas/attempt.schema.json
```

```
"reconciliation": {
      "description": "A repeat attempt's comparison with the attempt before it, written by the reconcile step once this attempt, made blind, has been verified (docs/protocol.md, \"Repeat attempts\"). A finding of this attempt that no item of `findings` points at is new.",
      "type": "object",
      "additionalProperties": false,
      "required": [
        "earlier",
        "date",
        "blind",
        "findings"
      ],
      "properties": {
        "earlier": {
          "description": "The id of the attempt compared with.",
          "type": "string"
        },
        "date": {
          "type": "string",
          "format": "date"
        },
        "blind": {
[... 495 more lines not kept]
```

**Agent calls Bash**

```bash
cat docs/agents/reconcile.md; tools/blind.sh audit xiao-2024 > $TMPDIR/audit.txt; wc $TMPDIR/audit.txt; cut -c1-600 $TMPDIR/audit.txt | head -80; ls transcripts | grep xiao
```

```
You reconcile a repeat attempt in the reproduction registry, checked out in the current directory. Read docs/protocol.md, "Repeat attempts", first. Attempt `{attempt}` on paper `{key}` (data: {dataset}; entry `entries/{entry}`, dataset version {version}) was made blind: its author did not see `{earlier}` (made on version {earlier_version}). Its record is `attempts/{earlier}.yaml`. Its entry is `entries/{earlier_entry}` as it was when that record was last changed: `c=$(git log -1 --format=%H -- attempts/{earlier}.yaml)`, then `git show $c:entries/{earlier_entry}/<file>`. Both have been through their verification rounds. Your job is to say how the two compare, in a `reconciliation` block of `attempts/{attempt}.yaml` (its schema is in `schemas/attempt.schema.json`). Do not change the outcomes, statements or notes that the blind attempt recorded, its claims file or its notebooks.

1. Run `tools/blind.sh audit {folder}`. It prints the lines of this attempt's author transcripts that point at an earlier attempt. Read each in context. Set `blind: true` if the author never saw an earlier attempt's results, else `blind: false` with what it saw under `blind_note`.
2. For each finding of `{earlier}`, in order (`finding` is its number, from 1), decide whether one of `{attempt}`'s findings reports the same problem: the same files, fields or values, not only the same kind. If so, set `status` to `still_present` or `partly_fixed`, and `now` to that finding's number in `{attempt}`. If not, check the earlier finding directly on version {version}, in a new notebook `entries/{entry}/earlier_findings.ipynb` (add it to `entry.yaml`, one short section per finding, each opening with the earlier statement, and lock, check and run the entry). Then:
   - `fixed`, when the check shows the problem is gone;
   - `still_present`, when it is still there: add it to `{attempt}`'s findings with `found: on_prompt` and a statement in the protocol's usual style, and point `now` at it;
   - `not_checked`
[... 29 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; ls -la transcripts/xiao-2024; grep -niE "xiao-2024-01|earlier attempt|previous attempt|earlier-entry|reproduce_xiao_2024|xiao2024\.py|encorescience\.org" transcripts/xiao-2024/*.md | cut -c1-400; grep -ln "^reconciliation" attempts/*.yaml | wc -l; grep -A3 "earlier: blocked" -B2 attempts/*-0[2-9].yaml | head -60
```

```
Tue Dec 29 11:58:25 UTC 2026
total 796
drwxr-xr-x   3 runner runner   4096 Dec 29 11:50 .
drwxr-xr-x 672 runner runner  20480 Dec 29 11:50 ..
drwxr-xr-x   2 runner runner   4096 Dec 29 11:50 attempt-01
-rw-r--r--   1 runner runner   5424 Dec 29 11:50 author-report.md
-rw-r--r--   1 runner runner   2478 Dec 29 11:50 author-revise-1-report.md
-rw-r--r--   1 runner runner 190755 Dec 29 11:50 author-revise-1.md
-rw-r--r--   1 runner runner   2282 Dec 29 11:50 author-revise-2-report.md
-rw-r--r--   1 runner runner 114471 Dec 29 11:50 author-revise-2.md
-rw-r--r--   1 runner runner 348466 Dec 29 11:50 author.md
-rw-r--r--   1 runner runner  10877 Dec 29 11:50 verifier-1-report.md
-rw-r--r--   1 runner runner  45753 Dec 29 11:50 verifier-1.md
-rw-r--r--   1 runner runner   8805 Dec 29 11:50 verifier-2-report.md
-rw-r--r--   1 runner runner  36466 Dec 29 11:50 verifier-2.md
transcripts/xiao-2024/author-report.md:1:The blind attempt on `xiao-2024` is finished. Of 29 claims, 14 are reproduced, 9 partially reproduced, 1 not reproduced and 5 blocked. The entry passes `check`, both notebooks ran from a clean environment, and `handover` is written. I saw no earlier attempt's results, and nothing is committed.
transcripts/xiao-2024/author.md:159:Encore Science checks datasets against the papers they came from. This repository holds its public record, the Encore registry, served at <https://encorescience.org>. The protocol the checks follow, and the `encore` command that runs the same check on your own data, are in [encore-protocol](https://github.com/encorescience/encore-protocol). It is developed by [C
transcripts/xiao-2024/author.md:172:**Site:** <https://encorescience.org/>, with the registry's dashboard at <https://encorescience.org/registry/> and what Encore offers a journal at <https://encorescience.org/journals/>.
transcripts/xiao-2024/author.md:1418:- Verbatim user constraints: "Do not look for them anywhere else either: not on the registry's website (encorescience.org), n
[... 64 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import yaml
a=yaml.safe_load(open('attempts/xiao-2024-01.yaml'));b=yaml.safe_load(open('attempts/xiao-2024-02.yaml'))
A={o['claim']:o for o in a['outcomes']};B={o['claim']:o for o in b['outcomes']}
for k in A:
  if A[k]['outcome']!=B[k]['outcome'] and A[k]['outcome']!='blocked':
    print('=== 01');print(yaml.dump(A[k],width=300,sort_keys=False,allow_unicode=True));print('=== 02');print(yaml.dump(B[k],width=300,sort_keys=False,allow_unicode=True))
E
```

```
=== 01
claim: areas-per-monkey
outcome: not_reproduced
notebook: reproduce_xiao_2024.ipynb
output: claim:areas-per-monkey
measured:
- 9
- 8
- 3
- 2
- 1
- 1
notes: The dandiset holds no electrode, array or region metadata (finding 1), so the criterion's main reading cannot be run. With the code's db/bank_array_regions.csv (the criterion's variant), units were recorded in CIT in 9 monkeys (Bf, Fr, Lo, Ot, Pa, Re, Sw, Ve, Ye) and in AIT in 8 (Bf, Bo, Fr, Na,
  Oc, Ot, Re, Ve), against 8 and 7 in the paper; V4 (3), V1 (2), V2 (1) and PIT (1) match. The same counts hold for units after U, and the code's array table itself lists 9 and 8 monkeys. No monkey falls under the code's rule that drops monkeys with fewer than 5% of the median unit count in a region (smallest
  0.213 of the median in CIT and 0.070 in AIT).
deviations:
- Regions come from the code's table, the criterion's variant, as the dandiset has none. A unit's bank is (channel - 1) // 32 from its name, as the code's lib/summary_utils.annotate_unit_df computes it.

=== 02
claim: areas-per-monkey
[... 65 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import yaml
a=yaml.safe_load(open('attempts/xiao-2024-01.yaml'))
for o in a['outcomes']:
  if o['outcome']=='blocked': print(yaml.dump(o,width=300,sort_keys=False,allow_unicode=True))
E
```

```
claim: fig2b-face-neurons
outcome: blocked
blocked_by: other
notes: Not run within the run's five hours. The face classification of script_1a needs each unit's RF from db/per_unit_rf.csv.gz and the face ROIs of db/ROIs (masks and boxes per image, dilated by the RF size), applied per unit and fixation; it was not implemented in the time. The inputs are public at
  the pinned commit, so a later attempt can test it.

claim: fig2b-fsi-correlated
outcome: blocked
blocked_by: other
notes: Depends on fig2b-face-neurons, which was not run within the time limit.

claim: fig2b-few-fsi-differ
outcome: blocked
blocked_by: other
notes: Depends on fig2b-face-neurons, which was not run within the time limit.

claim: fig2e-face-responses-follow-fixation
outcome: blocked
blocked_by: other
notes: Depends on fig2b-face-neurons, which was not run within the time limit.
[... 57 more lines not kept]
```

**Agent calls Bash**

```bash
ls claims | grep xiao; python - <<'E'
import yaml,glob
c=yaml.safe_load(open(glob.glob('claims/xiao-2024*')[0]))
print(c.keys())
for k,v in c.items():
  if k!='claims': print(k, yaml.dump(v,width=300,allow_unicode=True)[:7000])
for x in c['claims']:
  if x['id'] in('areas-per-monkey','fig1g-fr-follows-presentation','fig4c-no-integration'): print(yaml.dump(x,width=300,sort_keys=False,allow_unicode=True))
E
```

```
xiao-2024.yaml
xiao-2026.yaml
dict_keys(['schema_version', 'dataset', 'paper', 'claims', 'checks'])
schema_version 2
...

dataset archive: dandi
id: 000628

paper doi:10.1038/s41593-024-01631-5
...

checks - changes:
  - fig3b-visually-selective, fig3c-gaze-specific, fig2b-few-fsi-differ, fig5f-no-individual-face-prediction, fig5hi-no-individual-feature-prediction. Removed the statistics entries. Each was the per-neuron significance threshold used to count neurons (the protocol's example of a method, not a result);
    every criterion still names the test, so nothing an attempt needs was lost. The population-level per-bin tests of fig2e, fig3h, fig6f and fig7d are results and stay.
  - dataset-scale. Tolerance on the 13 monkeys set to 0 (was 1.3); a subject count is a small integer, judged exactly as in areas-per-monkey.
  - fig3h-gaze-specific-dynamics. The Fig. 3h legend says one-tailed tests in each direction, while the criterion did not say which reading is the main one. Under the protocol the paper comes before its code, so the legend's tests are now the main reading and the code's two-sided test (Summary/Fig 3h,
    stat_tests 'two-sided') is a variant.
  - ed2a-within-between. The criterion said Extended Data Fig. 2a pools areas; neither the legend nor the code (no Summary notebook for that panel) says so. Pooled and per-area readings are now both named.
  - ed2bc-zeroth-vs-nonzeroth. The tolerance on the 0.03 difference went from 0.003 to 0.005 (half a unit of the printed precision), with the reason stated; 10% was finer than the rounding of a one-digit value.
[... 60 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import yaml,glob,os,re
for f in sorted(glob.glob('attempts/*-0[2-9].yaml')):
  r=yaml.safe_load(open(f)); rc=r.get('reconciliation')
  if not rc: continue
  e=yaml.safe_load(open(f"attempts/{rc['earlier']}.yaml"))
  A={o['claim']:o for o in e['outcomes']};B={o['claim']:o for o in r['outcomes']}
  L={o['claim']:o for o in rc.get('outcomes',[])}
  for k in A:
    if k in B and A[k]['outcome']!=B[k]['outcome'] and 'blocked' in (A[k]['outcome'],B[k]['outcome']):
      o=L.get(k); print(r['id'],k,A[k]['outcome'],A[k].get('blocked_by'),B[k]['outcome'],'|',o and (o.get('cause'),o.get('error_in'),o.get('supports'),o.get('confidence'),o['note'][:330]))
E
grep -n -i "blocked" tools/entry.py | head -40; grep -n -i blocked docs/replicates.md tools/replicates.py| head
```

**Agent calls Bash**

```bash
cat earlier-entry/xiao2024.py; wc entries/xiao-2024/*.py; python - <<'E'
import json
n=json.load(open('earlier-entry/reproduce_xiao_2024.ipynb'))
for i,c in enumerate(n['cells']):
  print(f"\n--- {i} {c['cell_type']} {c['metadata'].get('tags')}\n",''.join(c['source'])[:3500])
E
```

**Agent calls Bash**

```bash
cat entries/xiao-2024/freeview.py
```

**Agent calls Bash**

```bash
cat entries/xiao-2024/entry.yaml entries/xiao-2024/README.md entries/xiao-2024/requirements.in; python - <<'E'
import json
n=json.load(open('entries/xiao-2024/01_claims.ipynb'))
for i,c in enumerate(n['cells']):
  t=c['metadata'].get('tags') or []
  print(f"\n--- {i} {c['cell_type']} {t}\n",''.join(c['source'])[:3000])
  if any(k in x for x in t for k in('areas-per','fig1g','fig4c','finding','code-db','fig3b-vis')):
    for o in c.get('outputs',[]): print('OUT>',''.join(o.get('text',o.get('data',{}).get('text/plain',[])))[:3500])
E
```

```
<persisted-output>
Output too large (91.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0dfebbb6-6073-4f2b-9428-d4c1f07625b9/tool-results/bcvytc5df.txt

Preview (first 2KB):
amjad-2025-02 fig3a-redox-peaks blocked metadata_insufficient not_reproduced | ('dataset_changed', None, 'not_reproduced', 'high', 'On 0.261012.0921 the raw FSCV scan times were a 0.1 s grid from the first trial start and the raw current matched the stored iox at no offset (|r| below 0.06), so the earlier attempt blocked the claim as metadata_insufficient; 0.261120.1306 places each scan on the session clock (release notes, "Raw FSCV"), and the later attempt ')
arbabi-2023-02 fig2f-gouwens-variance-partition blocked too_large reproduced | ('error', 'earlier', 'reproduced', 'medium', 'The earlier attempt blocked the claim as too_large, estimating about 3 hours to read the seal sweep and session start of 4,193 files at 2.5 s per file with 8 threads, which is 4,193 times 2.5 s with no division by the threads. This attempt read both from every file by range requests with 40 processes in about 6 minutes (gouwens_')
arbabi-2023-02 fig4g-gouwens-mixed-models blocked too_large reproduced | ('error', 'earlier', 'reproduced', 'medium', 'The earlier attempt blocked the claim as too_large at 4.29 s per file with 4 workers, about 300 min for 4,193 files, which is 4,193 times 4.29 s with no division by the workers. This attempt measured about 76 min with 4 processes (4.35 s per file per process) and ran the extraction with 8 processes in a notebook of its own, 2603')
arbabi-2023-02 fig4g-gouwens-fi-slope-trend blocked too_large reproduced | ('error', 'earlier', 'reproduced', 'medium', "Blocked in the earlier attempt with fig4g-gouwens-mixed-models, on the same runtime estimate of about 300 min that did not divide by its 4 workers. This attempt's extraction of the same files gives an f-I slope beta of -0.103 (SE 0.055, p = 0.0595) under F-a, the paper'
[... 2 more lines not kept]
```

```
<persisted-output>
Output too large (97.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0dfebbb6-6073-4f2b-9428-d4c1f07625b9/tool-results/by1digg67.txt

Preview (first 2KB):
"""Loading and per-session measures for Xiao, Sharma, Kreiman & Livingstone (2024) on DANDI:000628.

The dandiset holds three NWB files per session: `<ses>.nwb` (spike rasters at 1 ms, one column
per unit, with unit names only), `<ses>_image.nwb` (presentations, trials, ClusterFix fixations
and saccades, image file names, image size) and `<ses>_behavior.nwb` (raw eye traces, not used).
Files are streamed from the archive with remfile and h5py at the pinned version.

Where each parameter comes from (C = the claims file, which cites the paper or its code;
P = the paper or its code, cited here; A = an assumption; S = a standard choice that cannot
change a result):

- Eye-tracker lag subtracted from fixation times, per rig and tracker (C, shared method F; the
  code's db/sess_rig_info.csv and db/rig_eye_latency.csv; script_0a).
- Fixations in presentations, zeroth fixation clipped to onset (C, F; script_0a).
- Selected fixations: duration >= 100 ms, inside the image, >= 500 ms from the recording's ends
  (C, F; script_0c).
[... 13 more lines not kept]
```

```
<persisted-output>
Output too large (34.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0dfebbb6-6073-4f2b-9428-d4c1f07625b9/tool-results/bqhb4wist.txt

Preview (first 2KB):
"""Load DANDI:000628 (Xiao et al. 2024, macaque free viewing) and measure return-fixation
self-consistency.

Where the parameters come from. "Claims F, U, L, S, V, C, T" are the shared methods in the header of
claims/xiao-2024.yaml, which cite the paper's Methods and its code
(https://github.com/willwx/free_viewing at commit CODE_COMMIT, called "the code" below).

- Fixations (claims F; Methods, Fixation detection and selection; code script_0a and script_0c):
  tracker lag subtracted, fixations overlapping a presentation kept, the zeroth fixation clipped to
  image onset, then a minimum of 100 ms, inside the image, and 500 ms away from the recording's ends.
- Units (claims U): Methods, Neuron selection (halves compared with each other); the code's rule
  (second half compared with the whole session) is `stable_code`.
- Rates: 50-ms bins centred every 25 ms from -375 to 375 ms (Methods, Return-fixation
  self-consistency; the 31 time points are those of Methods, Adjusting model fit). The code's grid is
  the same bin sampled every 10 ms from -375 to 365 ms.
- Self-consistency (claims S): Pearson r over at most 10,000 return pairs, drawn at random without
[... 24 more lines not kept]
```

```
<persisted-output>
Output too large (81.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0dfebbb6-6073-4f2b-9428-d4c1f07625b9/tool-results/b3cjnj7rd.txt

Preview (first 2KB):
schema_version: 1
name: xiao-2024
type: reproduction
title: Free viewing and gaze-specific responses in macaque visual cortex (Xiao et al. 2024)
description: Tests the claims of Xiao, Sharma, Kreiman and Livingstone (2024) on dandiset 000628,
  which holds spike rasters, eye movements and image presentations of 679 sessions in 13 macaques. It
  measures return-fixation self-consistency, response latencies, face selectivity across fixations and
  the control with matched saccades on all sessions. The claims that need features of a large vision
  transformer are blocked, as computing them is too large for the machine used; one of them is tried on one
  session per area.
license: Apache-2.0
python: "3.13"
notebooks:
- path: 01_claims.ipynb
  title: The claims of Xiao et al. (2024) on all sessions of dandiset 000628
  runtime_minutes: 50
[... 30 more lines not kept]
```

**Agent calls Bash**

```bash
P=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0dfebbb6-6073-4f2b-9428-d4c1f07625b9/tool-results; grep -E " \| " $P/bcvytc5df.txt | grep -c "| None"; grep -E " \| " $P/bcvytc5df.txt | grep -c "| ("; grep -E " \| " $P/bcvytc5df.txt | cut -c1-420 | head -60
```

```
0
231
amjad-2025-02 fig3a-redox-peaks blocked metadata_insufficient not_reproduced | ('dataset_changed', None, 'not_reproduced', 'high', 'On 0.261012.0921 the raw FSCV scan times were a 0.1 s grid from the first trial start and the raw current matched the stored iox at no offset (|r| below 0.06), so the earlier attempt blocked the claim as metadata_insufficient; 0.261120.1306 places each scan on the session clock (release 
arbabi-2023-02 fig2f-gouwens-variance-partition blocked too_large reproduced | ('error', 'earlier', 'reproduced', 'medium', 'The earlier attempt blocked the claim as too_large, estimating about 3 hours to read the seal sweep and session start of 4,193 files at 2.5 s per file with 8 threads, which is 4,193 times 2.5 s with no division by the threads. This attempt read both from every file by range requests with 40 pro
arbabi-2023-02 fig4g-gouwens-mixed-models blocked too_large reproduced | ('error', 'earlier', 'reproduced', 'medium', 'The earlier attempt blocked the claim as too_large at 4.29 s per file with 4 workers, about 300 min for 4,193 files, which is 4,193 times 4.29 s with no division by the workers. This attempt measured about 76 min with 4 processes (4.35 s per file per process) and ran the extraction with 8 processes i
arbabi-2023-02 fig4g-gouwens-fi-slope-trend blocked too_large reproduced | ('error', 'earlier', 'reproduced', 'medium', "Blocked in the earlier attempt with fig4g-gouwens-mixed-models, on the same runtime estimate of about 300 min that did not divide by its 4 workers. This attempt's extraction of the same files gives an f-I slope beta of -0.103 (SE 0.055, p = 0.0595) under F-a, the paper's p of 0.059.")
bakker-2025-02 fig8cd-detection-matches not_reproduced None blocked | ('label', None, 'blocked', 'high', "The numbers agree closely (preceded 59.81% earlier and 63.3% now against 50.5%; followed 34.42% and 31.1% against 10.8%), and both computed a chance level for followed about twice the paper's 5.1% (10.39% and 9.92%). T
[... 55 more lines not kept]
```

**Agent calls Bash**

```bash
P=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0dfebbb6-6073-4f2b-9428-d4c1f07625b9/tool-results; grep -nE "^(def|class|[A-Z_]+ ?=)" earlier-entry/xiao2024.py; grep -n -iE "^--- .*(fig4c|fig1g|areas-per|finding|setup|parameters)" $P/by1digg67.txt; echo; grep -nE "^(def|class|[A-Z_]+ ?=)" entries/xiao-2024/*.py; grep -nE "^--- " $P/b3cjnj7rd.txt
```

```
9:P = the paper or its code, cited here; A = an assumption; S = a standard choice that cannot
54:DANDISET = "000628"
55:VERSION = "0.240501.1912"
56:API = "https://api.dandiarchive.org/api"
57:CODE_REPO = "https://github.com/willwx/free_viewing"
58:CODE_COMMIT = "8b0c4af8e93d2855696dd46644ba107660038ae3"
59:RAW = f"https://raw.githubusercontent.com/willwx/free_viewing/{CODE_COMMIT}/"
61:REGIONS = ["V1", "V2", "V4", "PIT", "CIT", "AIT"]
63:REGION_DEFAULT_LATENCY = {"V1": 40, "V2": 40, "V4": 50, "PIT": 65, "CIT": 80, "AIT": 100}
64:TC_TIMES = np.arange(-375, 376, 25)  # centres of the 50-ms windows (C, T, Methods)
66:TC_HALF = 25
67:MAX_PAIRS = 10000
71:def list_assets():
83:def s3_url(asset_id):
88:def open_asset(asset_id):
92:def session_table(assets):
107:def raster_unit_names(asset_id):
112:def map_code_sessions(sessions, code_units):
145:def load_code_tables():
159:def eye_latency(code_sess, tables):
[... 246 more lines not kept]
```

**Agent calls Bash**

```bash
P=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0dfebbb6-6073-4f2b-9428-d4c1f07625b9/tool-results; grep -E " \| " $P/bcvytc5df.txt | grep -E "blocked (other|too_large|not_runnable) " | grep -v -E "^(arbabi|dard)" | cut -c1-560
```

```
kim-2022-02 fig2c-weaker-at-6-7 blocked other partially_reproduced | (None, None, None, None, "A difference in method. The earlier attempt blocked the claim because the unipolar mean at 6.75 kV/cm was -8.6 a.u., at background by its rule of twice the s.e.m.; with 0.2 mm footprint discs the unipolar mean at 2.4 mm is 19 a.u. here, and the blind attempt applies no background rule. The earlier attempt's variants with smaller")
kim-2022-02 fig7-charging-time-constant blocked other not_reproduced | (None, None, None, None, "A change in the protocol. Under pilot-12 the earlier attempt tested 000489 alone and blocked the Fig. 7 claims as resting on 000448; under pilot-14 the paper's datasets include 000448, which the blind attempt used.")
kim-2022-02 fig7-bipolar-overshoot blocked other reproduced | (None, None, None, None, 'A change in the protocol, as for fig7-charging-time-constant; the data are in 000448, which the earlier attempt did not use.')
kim-2022-02 fig7-summation-without-buildup blocked other reproduced | (None, None, None, None, 'A change in the protocol, as for fig7-charging-time-constant; the data are in 000448, which the earlier attempt did not use.')
mah-2023-02 fig3j-inferential-beats-retrospective-for-wait-times blocked too_large reproduced | ('reading', None, 'reproduced', 'medium', "The earlier attempt estimated the refit with 100 starts on all data and 5 folds at about 3.3 h (5.5 h in its verifier's run) and recorded too_large. This attempt fitted from 2 starts in a separate notebook (models_mah_2023.ipynb) and found the inferential model better by BIC, AIC and cross-validated nLL in 290 of 291 rats, with ")
mah-2023-02 suppfig8-belief-state-not-distinguished blocked too_large reproduced | ('reading', None, None, 'medium', "Blocked with fig3j in the earlier attempt on the same estimate. This attempt's 2-start fits give BIC and AIC p = 0.163 under the claim's seed, 0.0305 under seed +3000 and 0.0507 from 6 starts under that seed, so its outcome rests 
[... 29 more lines not kept]
```

**Agent calls Bash**

```bash
P=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0dfebbb6-6073-4f2b-9428-d4c1f07625b9/tool-results; sed -n '1165,1185p;1255,1330p;1615,1700p' $P/by1digg67.txt
```

```
## areas-per-monkey

> Recordings covered V1, V2, V4, PIT, CIT and AIT, most in CIT and AIT (eight and seven monkeys),
> then V4 (three), V1 (two), V2 and PIT (one each).

The dandiset has no location metadata (finding-no-regions), so the criterion's main reading cannot
be run; the code's `db/bank_array_regions.csv` (its variant) gives the regions.

--- 27 code ['claim:areas-per-monkey']
 expected = {"CIT": 8, "AIT": 7, "V4": 3, "V1": 2, "V2": 1, "PIT": 1}
rows = []
for r in X.REGIONS:
    a = sorted(U.Subject[U.Region == r].unique())
    k = sorted(U.Subject[(U.Region == r) & U.u_code].unique())
    rows.append((r, expected[r], len(a), ", ".join(a), len(k)))
print(pd.DataFrame(rows, columns=["region", "paper", "monkeys (all units)", "which", "monkeys (units after U)"]).to_string(index=False))
cts = U[U.u_code].groupby(["Region", "Subject"]).size()
print("\nunits after U per region and monkey (smallest per region):")
for r in ("CIT", "AIT"):
    c = cts.loc[r].sort_values()
[... 163 more lines not kept]
```

**Agent calls Bash**

```bash
P=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0dfebbb6-6073-4f2b-9428-d4c1f07625b9/tool-results; sed -n '385,410p;448,503p;707,752p' $P/b3cjnj7rd.txt
```

```
--- 19 markdown []
 ## areas-per-monkey

> Recordings covered V1, V2, V4, PIT, CIT and AIT, most in CIT and AIT (eight and seven monkeys), then V4 (three), V1 (two), V2 and PIT (one each).

The files hold no electrode, array or area information, so the regions come from the code's
`db/bank_array_regions.csv` (the variant the criterion names).

--- 20 code ['claim:areas-per-monkey']
 n = units.groupby(["region", "subject"]).size().unstack(fill_value=0).loc[REGIONS]
print(n.to_string())
listed_units = units[[k in vis_code for k in zip(units.session, units.unit)]]
expect = dict(V1=2, V2=1, V4=3, PIT=1, CIT=8, AIT=7)
for r in REGIONS:
    few = [k for k in n.columns if 0 < n.loc[r, k] < .05 * n.loc[r][n.loc[r] > 0].median()]
    v = pd.Series(K.subject[SEL["a"] & (K.region == r).values]).value_counts()
    print(f"{r}: {int((n.loc[r] > 0).sum())} monkeys (paper {expect[r]}); under 5% of the area's median count of units: {few}, "
          f"of visually selective units: {list(v.index[v < .05 * v.median()])}")
    v = listed_units[listed_units.region == r].subject.value_counts()
    print(f"    in the code's list of selective units: {v.to_dict()}; under 5% of the median: {list(v.index[v < .05 * v.median()])}, which leaves "
[... 107 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 469,502p earlier-entry/xiao2024.py; sed -n 503,715p earlier-entry/xiao2024.py; echo =========THIS; sed -n 108,276p entries/xiao-2024/passes.py; sed -n 452,480p entries/xiao-2024/freeview.py; sed -n 42,70p entries/xiao-2024/population.py
```

```
def exclude_rare(subjects, regions, frac=0.05):
    """Drop monkeys with fewer than `frac` of the median unit count per region
    (summary_utils.select_units)."""
    df = pd.DataFrame({"s": subjects, "r": regions})
    cts = df.groupby(["r", "s"]).size()
    med = cts.groupby("r").transform("median")
    rare = set(cts[(cts / med) < frac].index)
    return np.array([(r, s) not in rare for s, r in zip(subjects, regions)], dtype=bool)


# --------------------------------------------------------------------------- one session
def trial_level_pairs(sf, pres, tr_sel, ts, half=100):
    """script_3a: per window centre in ts, the presentation pairs (indices into tr_sel) for the
    return and distant rules, and the same-image presentation pairs. sf: selected fixations."""
    tr_index = pd.Series(np.arange(len(tr_sel)), index=pres["trial"].values[tr_sel])
    f = sf[sf["trial"].isin(tr_index.index)]
    ritr = tr_index.loc[f["trial"]].values
    t0 = f["t0"].values - f["pres_t0"].values
    t1 = t0 + f["dur"].values
    imids, pos = f["image"].values, f[["rx", "ry"]].values
[... 453 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json
n=json.load(open('earlier-entry/reproduce_xiao_2024.ipynb'))
for i,c in enumerate(n['cells']):
  t=' '.join(c['metadata'].get('tags') or [])
  if any(k in t for k in('areas-per','fig1g','fig4c','finding','fig3b-vis')):
    print(f'### {i} {t}')
    for o in c.get('outputs',[]): print(''.join(o.get('text',o.get('data',{}).get('text/plain',[])))[:5000])
E
```

```
### 13 finding-clock-unestablished
### 16 finding-no-regions
### 17 finding-raster-rate
### 18 finding-session-names
### 19 finding-fixation-positions
### 27 claim:areas-per-monkey
### 36 claim:fig1g-fr-follows-presentation
### 37 claim:fig1g-fr-follows-presentation
### 38 claim:fig1g-fr-follows-presentation
### 41 claim:fig3b-visually-selective
### 42 claim:fig3b-visually-selective
### 65 claim:fig4c-no-integration
### 66 claim:fig4c-no-integration
```

**Agent calls Bash**

```bash
date -u; P=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0dfebbb6-6073-4f2b-9428-d4c1f07625b9/tool-results; python - <<'E'
import json
for p,ks in(('earlier-entry/reproduce_xiao_2024.ipynb',('areas','fig1g','fig4c','finding','fig3b-vis','sanity')),('entries/xiao-2024/01_claims.ipynb',('areas-per','fig1g','fig4c','code-db','finding','clock','sanity'))):
  n=json.load(open(p)); print('#####',p,sum(len(c.get('outputs',[])) for c in n['cells']))
  for i,c in enumerate(n['cells']):
    t=' '.join(c['metadata'].get('tags') or [])
    if any(k in t for k in ks):
      for o in c.get('outputs',[]):
        x=o.get('text') or o.get('data',{}).get('text/plain',[]); print(f'### {i} {t}',''.join(x)[:4500])
E
c=$(git log -1 --format=%H -- attempts/xiao-2024-01.yaml); echo $c; git log --oneline -3 -- attempts/xiao-2024-01.yaml entries/xiao-2024 | cat; git ls-tree -r --name-only $c entries/xiao-2024 summaries | grep xiao-2024; ls summaries | grep xiao
```

```
Tue Dec 29 11:59:06 UTC 2026
##### earlier-entry/reproduce_xiao_2024.ipynb 0
##### entries/xiao-2024/01_claims.ipynb 0
e40b8133d97b0d737e89e18fdccfd4d2ae6482c3
e40b8133 Agent run on xiao-2024: author-revise-2 (success)
entries/xiao-2024/01_claims.ipynb
entries/xiao-2024/02_seeds.ipynb
entries/xiao-2024/03_models.ipynb
entries/xiao-2024/README.md
entries/xiao-2024/entry.yaml
entries/xiao-2024/freeview.py
entries/xiao-2024/passes.py
entries/xiao-2024/population.py
entries/xiao-2024/requirements.in
entries/xiao-2024/requirements.lock.txt
entries/xiao-2024/vit.py
summaries/xiao-2024-01.md
xiao-2024-01.md
xiao-2026-01.md
```

**Agent calls Bash**

```bash
sed -n 1,140p tools/run_entry.py; grep -n "def \|argparse\|add_parser" tools/entry.py | head -80; grep -n -iE "outputs|run_entry|lock" docs/protocol.md | head -50; cat transcripts/xiao-2024/author-report.md
```

```
"""Execute an entry's notebooks for the check (.github/workflows/check.yml), and again after a wait when they stopped
only because a data server was unavailable.

    python tools/run_entry.py entries/<name> [--max-minutes N] [--timeout N]

The options are those of `tools/entry.py run`, which does the work. On 2026-12-28 two finished attempts were stopped at
this check by a download that timed out (garavaglia-2021) and by "HTTP Error 503: Backend.max_conn reached"
(huang-2025), and passed when a person ran the check again. A run is repeated when each notebook that failed ended in
such an error (`unavailable`). Any other failure stops at once, as do a notebook over its time limit and an environment
that does not build. The whole entry is run again, so that a pass is still one clean run of all its notebooks.
"""
from __future__ import annotations

import json
import re
import subprocess
import sys
import time
from pathlib import Path

[... 224 more lines not kept]
```

**Agent calls Bash**

```bash
for f in arbabi-2023 amjad-2025 yang-2026-flexible; do ls entries/$f; done; python - <<'E'
import json
n=json.load(open('entries/arbabi-2023/earlier_findings.ipynb'))
for i,c in enumerate(n['cells']): print(f"--- {i} {c['cell_type']} {c['metadata']}\n",''.join(c['source'])[:1800])
E
grep -n "earlier_findings" -A3 entries/arbabi-2023/entry.yaml; grep -n -B3 -A8 "on_prompt" attempts/arbabi-2023-02.yaml | head -40; sed -n 151,243p entries/xiao-2024/freeview.py; sed -n 60,134p entries/xiao-2024/freeview.py; sed -n 704,760p entries/xiao-2024/freeview.py
```

```
README.md
berg_human.ipynb
earlier_findings.ipynb
entry.yaml
gouwens_models.ipynb
gouwens_mouse.ipynb
microglia.py
requirements.in
requirements.lock.txt
scores_scala.ipynb
README.md
amjad.py
earlier_findings.ipynb
entry.yaml
reproduce_amjad_2025.ipynb
requirements.in
requirements.lock.txt
README.md
earlier_findings.ipynb
entry.yaml
[... 321 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 480,640p docs/protocol.md; grep -n "cause\|reconcil" tools/entry.py docs/replicates.md | head -40
```

````
4. **Summary.** A table of all claims and outcomes, how the analysis differs
   from the paper's, and what was found about the dataset.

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
[... 148 more lines not kept]
````

**Agent calls Bash**

```bash
python - <<'E'
import yaml
b=yaml.safe_load(open('attempts/xiao-2024-02.yaml'));a=yaml.safe_load(open('attempts/xiao-2024-01.yaml'))
A={o['claim']:o for o in a['outcomes']}
for o in b['outcomes']:
  if A[o['claim']]['outcome']=='blocked' and o['outcome']!='blocked': print(yaml.dump(o,width=300,sort_keys=False,allow_unicode=True))
print(yaml.dump(b['verifications'],width=300,sort_keys=False,allow_unicode=True))
print(yaml.dump({k:b[k] for k in('datasets','provenance','inputs','date')},width=300))
print(yaml.dump(a['verifications'],width=300,sort_keys=False,allow_unicode=True))
E
```

```
<persisted-output>
Output too large (69.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0dfebbb6-6073-4f2b-9428-d4c1f07625b9/tool-results/bku5lpgw5.txt

Preview (first 2KB):
claim: fig2b-face-neurons
outcome: partially_reproduced
notebook: 01_claims.ipynb
output: claim:fig2b-face-neurons
measured:
- 7584
- 2901
- 38.25
notes: The number of face neurons and their fraction (38.25%, at the edge of the tolerance) agree; the number of neurons with a valid FSI is 20% too high. In the 127 sessions that the code's own list covers there are 6,329 neurons and 2,470 face neurons (39.0%), or 6,268 and 2,655 (42.4%) with the code's
  ROI dilation, so the excess comes from sessions the code did not analyse. With the code's dilation on all sessions the values are 7,487, 3,090 and 41.3%. With nonface fixations only from images with a face they are 7,582, 2,009 and 26.5%. RF centres, RF sizes and face ROIs are the code's. The Methods
  and the claims file differ on which nonface fixations to use, and questions/xiao-2024.yaml asks a reader. The 31 sessions the code left out hold 1,250 of the neurons. In 29 of them 1 to 42% of images have a ROI, where the median of the code's sessions is 71%. The code chooses sessions by image folder.
  Five of the 31 (Bo200330, Bo200331, Pa191028, Pa200123 and Pa200124) show only images that the code's sessions show too, so the outputs do not say why those five were left out. With latency reading a the 127 sessions give 6,334 neurons and 2,462 face neurons (38.9%), or 6,274 and 2,636 (42.0%) with
  the code's ROI dilation.
deviations:
- ROIs are dilated by the RF size r (Methods, within 1 s.d. of the neuronal RF center). The code dilates by r / 2 (script_1a), run as a variant.
- The criterion takes nonface fixations from images in folders with face ROIs. All images are in one folder in the dandiset, so this excludes nothing. The Methods' rule, nonface fixations on images containing faces, is
[... 7 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import yaml
c=yaml.safe_load(open('claims/xiao-2024.yaml'))
for x in c['claims']:
  if x['id'].startswith(('fig2','ed1','fig5')): print(x['id'],'|',x['criterion'],'\n   EXP',x.get('expected'))
E
ls transcripts/xiao-2024/attempt-01; python - <<'E'
import json
n=json.load(open('earlier-entry/reproduce_xiao_2024.ipynb'))
for i in (4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20):
  c=n['cells'][i];print('---',i,c['cell_type'],c['metadata'].get('tags'));print(''.join(c['source'])[:6000])
E
```

```
fig2b-face-neurons | Neurons are the visually selective ones (V) on the face-patch arrays (Pa 1 and 2, Bo 3, Re 6, per Summary/Fig 2b) with valid FSI in both fixation types; the code shows the 6,312 are this set, not all face-patch units. FSI = (a - b)/(a + b) of mean rates in the 150-ms window after the neuron's latency (L) for face and nonface zeroth fixations (Methods, Face-specific analysis). Face fixations are those placing the RF on a face ROI (the code's db/ROIs, an outside input), excluding face fixations followed by a face fixation; nonface fixations put the RF on no ROI and are on images from folders with face ROIs. The RF centre and size per neuron come from the code's db/per_unit_rf.csv.gz (re-estimating them needs the images and the model of fig6b). Classification, open between the Methods ("within 1 s.d. of the neuronal RF center") and the code (the RF centre falls in the ROI dilated by half the RF size column r), is run both ways. 
   EXP [{'quantity': 'neurons from face-patch arrays', 'value': 6312, 'tolerance': 631}, {'quantity': 'face neurons (zeroth-fixation FSI >= 0.2)', 'value': 2683, 'tolerance': 268}, {'quantity': 'fraction of face neurons', 'value': 42.5, 'tolerance': 4.25, 'unit': '%'}]
fig2b-fsi-correlated | FSI per neuron for zeroth and for nonzeroth fixations as in fig2b-face-neurons; Pearson r across the neurons and a one-tailed permutation P (shuffling one variable, 10,000 permutations, as lib/stats_utils.corr_perm_test). Reproduced when r is within tolerance and P < 1e-4. 
   EXP [{'quantity': 'Pearson r of zeroth- and nonzeroth-fixation FSI', 'value': 0.63, 'tolerance': 0.063}]
fig2b-few-fsi-differ | Per neuron, the difference of nonzeroth minus zeroth FSI against a null made by shuffling fixations between the zeroth and nonzeroth sets within face and within nonface responses (script_1a fsi_perm_test, 10,000 permutations, two-sided), FDR at 0.01 over the 6,312 neurons (Summary/Fig 2b). The counts must be within tolerance; the finding 
[... 240 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 507,730p tools/entry.py; ls executed 2>/dev/null; ls executed/xiao-2024 2>/dev/null; which uv; nproc; free -g | head -2; df -h . | tail -1; sed -n 365,480p docs/protocol.md
```

```
def python_of(entry_dir: Path) -> str:
    """The Python version an entry runs on: its entry.yaml's `python`, else the version its lock was compiled for
    (entries from before the field), else the registry's default for new entries, PYTHON_VERSION."""
    entry = yaml.safe_load((entry_dir / "entry.yaml").read_text()) or {}
    if entry.get("python"):
        return str(entry["python"])
    lock_file = entry_dir / "requirements.lock.txt"
    if lock_file.is_file():
        m = LOCK_VERSION.search(lock_file.read_text()[:2000])
        if m:
            return m.group(1)
    return PYTHON_VERSION


def set_python(entry_dir: Path, version: str) -> None:
    """Write `python: "<version>"` into entry.yaml, replacing the field or adding it after `license`."""
    path = entry_dir / "entry.yaml"
    text = path.read_text()
    line = f'python: "{version}"'
    if re.search(r"^python:.*$", text, re.M):
[... 325 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 715,770p earlier-entry/xiao2024.py; sed -n 280,310p entries/xiao-2024/passes.py; sed -n 536,582p entries/xiao-2024/freeview.py; P=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0dfebbb6-6073-4f2b-9428-d4c1f07625b9/tool-results; sed -n 140,330p $P/b3cjnj7rd.txt; sed -n 1165,1232p $P/b3cjnj7rd.txt; cat summaries/xiao-2024-01.md | head -60
```

```
def offset_scan(row, tables, seed, offsets=np.arange(-10000, 10001, 100), width=200):
    """Clock check of one session over a range of offsets (ms). For each offset: the self-consistency
    of the window [t + offset, t + offset + width) after the selected fixations' onsets, for return
    pairs (within 1 dva) and same-image pairs, means over units, and the population rate in the same
    window after image onsets."""
    rng = np.random.default_rng(seed)
    with open_asset(row["image"]) as f:
        img = read_image_file(f)
    fix = fixation_table(img, eye_latency(row["code"], tables))
    t_on = img["pres"]["t0"].values * 1e3
    with open_asset(row["main"]) as f:
        d = f["processing/ecephys/rasters/data"][()]
    T, nu = d.shape
    fsel = select_fixations(fix, img["size_dva"], T)
    sf = fix.iloc[fsel]
    pos = sf[["rx", "ry"]].values
    pc = subsample_pairs(return_pairs(sf["image"].values, pos, 1.0), rng)
    ps = subsample_pairs(return_pairs(sf["image"].values, np.zeros_like(pos), 1.0), rng)
    t_fix = sf["t0"].values
    rc, rs, rate = (np.full((len(offsets), nu), np.nan) for _ in range(3))
[... 374 more lines not kept]
```

**Agent calls Bash**

```bash
P=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0dfebbb6-6073-4f2b-9428-d4c1f07625b9/tool-results; sed -n 20,400p $P/bku5lpgw5.txt | cut -c1-1800
```

```
<persisted-output>
Output too large (30.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0dfebbb6-6073-4f2b-9428-d4c1f07625b9/tool-results/bzz2mqvpu.txt

Preview (first 2KB):
outcome: reproduced
notebook: 01_claims.ipynb
output: claim:fig2b-fsi-correlated
measured:
- 0.642
notes: r is 0.626 with the code's ROI dilation and 0.512 with nonface fixations only from images with a face. The permutation P is below 1e-4 under all five seeds. 0.512 is outside the tolerance, so the claim would not meet its criterion under the Methods' rule. The Methods and the claims file differ
  on which nonface fixations to use, and questions/xiao-2024.yaml asks a reader.
deviations:
- ROIs are dilated by the RF size r (Methods, within 1 s.d. of the neuronal RF center). The code dilates by r / 2 (script_1a), run as a variant.
- The criterion takes nonface fixations from images in folders with face ROIs. All images are in one folder in the dandiset, so this excludes nothing. The Methods' rule, nonface fixations on images containing faces, is run as a variant.

claim: fig2b-few-fsi-differ
outcome: partially_reproduced
notebook: 01_claims.ipynb
output: claim:fig2b-few-fsi-differ
measured:
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -iE "fig1g|fig4c|areas-per" transcripts/xiao-2024/verifier-*-report.md transcripts/xiao-2024/author-revise-*-report.md transcripts/xiao-2024/attempt-01/*report.md | cut -c1-900; grep -nE "selective units valid|units valid in every bin|return > same image > distant|share of bins with all CIs|sessions with 1.5-s" transcripts/xiao-2024/verifier-*.md transcripts/xiao-2024/author*.md | cut -c1-500 | head -40
```

```
transcripts/xiao-2024/verifier-1-report.md:9:| areas-per-monkey | partially_reproduced | V1, V2, V4 and PIT match exactly. CIT has 9 monkeys (paper 8) and AIT has 8 (paper 7), with zero tolerance. |
transcripts/xiao-2024/verifier-1-report.md:12:| fig1g-fr-follows-presentation | partially_reproduced | The mean rises in all six areas, but CIs separate only in V2 and PIT, plus CIT in 2 of 5 seeds. V1, V4 and AIT fail, and V1 does not return to baseline. |
transcripts/xiao-2024/verifier-1-report.md:26:| fig4c-no-integration | partially_reproduced | The ordering holds in 23 to 29 of 30 bins, never all, so (a) fails strictly in every area. CIs separate in 0 to 12 of 30 bins, so (b) fails. Return minus distant is positive in every monkey. |
transcripts/xiao-2024/verifier-1-report.md:55:5. **[affects a conclusion] The extra monkeys in areas-per-monkey come from the counting rule (cell 15).** The code's summaries drop AIT/Ot and CIT/Re as rare, which gives the paper's 8 and 7. The notebook's version of the rule also drops CIT/Ve, giving 7 for CIT. The criterion counts all units, so the mismatch stands, but it does not indicate different data.
transcripts/xiao-2024/verifier-1-report.md:61:8. **[does not affect a conclusion] fig1g windows are wider than stated (cell 21).** Bins are 200 ms wide and selected by centre, so "before" reaches +50 ms and "during" covers 0 to 1,600 ms. The failures in V1, V4 and AIT come mainly from spread between monkeys.
transcripts/xiao-2024/verifier-1-report.md:63:9. **[does not affect a conclusion] The fig4c drop is not the one the criterion asks for (cell 37).** The notebook prints peak to last bin; the criterion asks for first to last. The 0 ms bin precedes the response, so the figure shows a rise by that measure. The criterion's first bin is a poor choice.
transcripts/xiao-2024/verifier-2-report.md:73:| 8 | `fig1g` windows | Resolved |
transcripts/xiao-2024/verifier-2-report.md:74:| 9 | `fig4c` first-to-last change | Resolved |
transcripts/xia
[... 46 more lines not kept]
```

**Agent calls Bash**

```bash
P=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0dfebbb6-6073-4f2b-9428-d4c1f07625b9/tool-results; sed -n 38,125p $P/bzz2mqvpu.txt | cut -c1-2500; cat questions/xiao-2024.yaml | head -60; git status --short questions
```

```
claim: fig2e-face-adaptation
outcome: reproduced
notebook: 01_claims.ipynb
output: claim:fig2e-face-adaptation
notes: Medians for face-to-face and nonface-to-face are 0.524 and 0.540 in M1, 0.459 and 0.545 in M2, 0.456 and 0.542 in M3. From 100 to 200 ms they are 0.525 and 0.714, 0.472 and 0.731, 0.404 and 0.623. With nonface fixations only from images with a face, M1 has 0.543 and 0.540 over the whole window,
  so the claim would not meet its criterion under the Methods' rule. Up to 65 or 75 ms responses are higher after a face fixation, in line with the face still driving the neuron. The Methods and the claims file differ on which nonface fixations to use, and questions/xiao-2024.yaml asks a reader.
deviations:
- The median is over neurons of each neuron's mean from 0 to 200 ms.
- ROIs are dilated by the RF size r (Methods, within 1 s.d. of the neuronal RF center). The code dilates by r / 2 (script_1a), run as a variant.
- The criterion takes nonface fixations from images in folders with face ROIs. All images are in one folder in the dandiset, so this excludes nothing. The Methods' rule, nonface fixations on images containing faces, is run as a variant.

claim: ed1-large-saccades
outcome: reproduced
notebook: 01_claims.ipynb
output: claim:ed1-large-saccades
notes: Significant from -375, -375 and -65 ms in M1, M2 and M3 under all five seeds. With nonface fixations only from images with a face, the only significant bin of M3 before onset is at -5 ms. The Methods and the claims file differ on which nonface fixations to use, and questions/xiao-2024.yaml asks
  a reader.
deviations:
- ROIs are dilated by the RF size r (Methods, within 1 s.d. of the neuronal RF center). The code dilates by r / 2 (script_1a), run as a variant.
- The criterion takes nonface fixations from images in folders with face ROIs. All images are in one folder in the dandiset, so this excludes nothing. The Methods' rule, nonface fixations on images containing faces, is run as a variant.
[... 90 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json
n=json.load(open('entries/xiao-2024/03_models.ipynb'))
for c in n['cells'][:3]: print(c['cell_type'],c['metadata'],''.join(c['source'])[:1500],'\n')
print(n['metadata'],n['nbformat'],n['nbformat_minor'])
E
cat docs/style*.md 2>/dev/null | head -60; cd $TMPDIR && date -u && time uv venv -q --python 3.13 v && time uv pip install -q --python v/bin/python -r $OLDPWD/entries/xiao-2024/requirements.lock.txt nbformat; ls v/bin | head -5
```

```
markdown {} # A reduced test of the image models of Fig. 6b (DANDI:000628, Xiao et al. 2024)

`fig6b-models-predict-free-viewing` says that a pretrained vision transformer with a linear mapping per neuron
predicts single-fixation responses, about as well for zeroth as for nonzeroth fixations. Features for all sessions
take far longer than a run allows (`model-cost` in `01_claims.ipynb`), so this notebook tests it on one session per area
and at most 700 image patches per session.

The sessions were chosen before any model was fitted. In each area it is the session with the fewest distinct patches
among those with at least 10 of the code's visually selective units and at least 250 selected zeroth fixations; the
cell `model-cost` of `01_claims.ipynb` prints that list. When a session needs more than 700 patches, images are taken in a random order
(the claim's seed) until the next would pass 700. V2 and V4 share a session.

Images come from the paper's OSF deposit ([sde8m](https://osf.io/sde8m/)). `vit.py` gives the methods and where each comes from. 

code {} import time

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import torch
[... 31 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 50,64p entries/xiao-2024/freeview.py; sed -n 515,534p entries/xiao-2024/freeview.py; sed -n 658,674p entries/xiao-2024/passes.py; sed -n 260,340p entries/xiao-2024/freeview.py; mkdir -p $TMPDIR/dev && cat > $TMPDIR/dev/a.py <<'E'
import sys; sys.path.insert(0,'entries/xiao-2024')
import freeview as fv, h5py
a=fv.list_assets(); l,_,_=fv.link_sessions(a)
print(l[['rasters_size','image_size','behavior_size']].sum()/1e9)
r=l[l.subject=='Re'].sort_values('start')[['start','session','rasters_size','lag']]; print(r.to_string())
row=l[l.session=='Re200908'].iloc[0]
with fv.open_asset(row['image']) as f:
    def show(k,o): print(k, getattr(o,'shape',''), {q:v for q,v in o.attrs.items() if q in('description','unit','rate','comments','format')})
    f.visititems(show)
    for k in('identifier','session_id','general/session_id','general/experiment_description','general/notes','session_description','general/stimulus','session_start_time'):
        if k in f: print(k,f[k][()])
with fv.open_asset(row['rasters']) as f:
    f.visititems(show)
    for k in('identifier','general/session_id','session_description','session_start_time','general/notes'):
        if k in f: print(k,f[k][()])
    print(f['processing/ecephys/rasters/data'].shape, f['processing/ecephys/rasters/data'].chunks)
E
date -u; $TMPDIR/v/bin/python $TMPDIR/dev/a.py
```

```
# ---------------------------------------------------------------- access
def get(url, tries=6):
    """The bytes at a URL, kept in memory. A failed request is retried, then raised."""
    for k in range(tries):
        try:
            with urllib.request.urlopen(url, timeout=120) as r:
                return r.read()
        except Exception:
            if k == tries - 1:
                raise
            time.sleep(2 ** k)



# ---------------------------------------------------------------- running over sessions
def _init():
    from threadpoolctl import threadpool_limits
    globals()["_lim"] = threadpool_limits(1)


[... 333 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/nb.py <<'E'
import nbformat as nbf
md, code = nbf.v4.new_markdown_cell, nbf.v4.new_code_cell
C = []
C.append(md("""# Earlier findings of xiao-2024-01, checked again (DANDI:000628, Xiao et al. 2024)

Attempt xiao-2024-01 tested [Xiao et al. (2024)](https://doi.org/10.1038/s41593-024-01631-5) on
[DANDI:000628](https://dandiarchive.org/dandiset/000628/0.240501.1912) version 0.240501.1912. Attempt xiao-2024-02, made blind
to it, tested the same version. This notebook belongs to the reconciliation of the two (docs/protocol.md, "Repeat attempts").
It checks each finding of xiao-2024-01 that no finding of xiao-2024-02 reports, which are findings 2, 3, 4, 6 and 7. Findings 1
and 5 are reported again by xiao-2024-02 (its findings 1 and 11) and are not checked here.

Each section opens with the earlier finding's statement. The finding cells run on their own with the entry's helper
modules and read the files from the archive."""))
C.append(code("""import freeview as fv

linked, _, _ = fv.link_sessions(fv.list_assets())
print(f"dandi:{fv.DANDISET}/{fv.VERSION}: {len(linked)} sessions, {linked.subject.nunique()} subjects; "
      f"matched to the code's table: {(linked._merge == 'both').sum()}")
print("assets per session:", linked[["rasters", "image", "behavior"]].notna().sum().to_dict())"""))
C[-1].metadata["tags"] = ["sanity"]

C.append(md("""## Earlier finding 2

> The dandiset names sessions by date and time (ses-20211029T140948), while the paper's code and its tables name them by date with a suffix (Bf211029_2). On days with one session the match is direct, but 19 sessions on days with several share their unit list with the other sessions of the day and can be matched to the code's names only by assuming the suffixes follow time order.

The cell compares the unit names in the raster files with the code's unit table on every day with more than one session. A
session is told apart by its units when its list equals that of exactly one of the code's sessions of the day. It also prints
the identifiers the files of one such session carry."""))
C.append(code('''import time
import h5py
import remfile
import freeview as fv


def unit_names(asset):
    """Unit names and identifier of a raster file, read without downloading the file."""
    for k in range(5):
        try:
            with h5py.File(remfile.File(f"{fv.API}/assets/{asset}/download/"), "r") as f:
                return frozenset(f["processing/ecephys/unit_names/unit_name"][()].astype(str)), f["identifier"][()].decode()
        except OSError:
            if k == 4:
                raise
            time.sleep(2 ** k)


linked, _, _ = fv.link_sessions(fv.list_assets())
days = linked[linked.groupby(["subject", "date"]).session.transform("size") > 1].reset_index(drop=True)
read = fv.run_sessions(unit_names, [(a,) for a in days.rasters], workers=8, label="unit names,")
# units.csv is the code's table of units it keeps, so a session of the code matches a file that holds all its units
table = fv.code_table("db/units.csv.gz").groupby("Session")["Name"].apply(lambda v: frozenset(v.astype(str)))
fits = [[c for c in d.session if table[c] <= names] for (names, _), (_, d) in
        zip(read, ((None, days[(days.subject == s) & (days.date == t)]) for s, t in zip(days.subject, days.date)))]
same = [sum(names == other for (other, _), s, t in zip(read, days.subject, days.date) if (s, t) == (a, b)) > 1
        for (names, _), a, b in zip(read, days.subject, days.date)]
days["same_names"], days["fits"] = same, [len(v) for v in fits]
print(f"{len(linked) - len(days)} sessions are alone on their day; {len(days)} sessions fall on {days.groupby(['subject', 'date']).ngroups} days with several")
print(f"of the {len(days)}, {days.same_names.sum()} have the same unit names as another session of the day, and {(days.fits > 1).sum()} hold all the units of more than one of the code's sessions")
print(days[days.same_names][["subject", "start", "session"]].rename(columns={"session": "code's session, by time order"}).to_string(index=False))
row = days[days.same_names].iloc[0]
with fv.open_asset(row.image) as f:
    ident = f["identifier"][()].decode(), f["session_description"][()].decode()
print("identifiers of the first:", read[days.index[days.same_names][0]][1], "|", *ident)'''))
C[-1].metadata["tags"] = ["finding-earlier-session-names"]
C.append(md("R2"))

C.append(md("""## Earlier finding 3

> Some fixation positions lie thousands of dva from the screen centre. In 22 sessions 877 saccades between consecutive fixations in a presentation exceed 100 dva, up to 15,497 dva; in session Pa210217 488 of 2,008 fixations are more than 50 dva from the centre, with x up to 12,093 dva. The values are evidently not gaze positions and are easy to exclude.

The cell reads the fixations of every session."""))
C.append(code('''import numpy as np
import freeview as fv


def far_fixations(row, lag):
    """Distances of the fixations in the file from the screen centre, and sizes of the saccades between consecutive
    fixations in a presentation (dva)."""
    s = fv.Session(row, lag, rasters=False)
    f = s.fix
    b = np.flatnonzero(f.prev.values >= 0)
    a = f.prev.values[b]
    size = np.hypot(f.sx.values[b] - f.sx.values[a], f.sy.values[b] - f.sy.values[a])
    with fv.open_asset(row["image"]) as h:
        g = h["processing/behavior/fixations"]
        x, y = g["x"][()], g["y"][()]
        unit = g["x"].attrs["description"]
    d = np.hypot(x, y)
    return dict(n=len(d), over50=int((d > 50).sum()), xmax=float(np.nanmax(np.abs(x))), ymax=float(np.nanmax(np.abs(y))), n_sacc=len(size),
                sacc100=int((size > 100).sum()), sacc_max=float(size.max()) if len(size) else 0., unit=unit)


linked, _, _ = fv.link_sessions(fv.list_assets())
got = fv.run_sessions(far_fixations, [(r.to_dict(), r.lag) for _, r in linked.iterrows()], label="fixations,")
t = linked[["session"]].join(fv.pd.DataFrame(got))
print("fixations/x described as:", t.unit.unique().tolist())
print(f"saccades over 100 dva: {t.sacc100.sum()} of {t.n_sacc.sum()}, in {(t.sacc100 > 0).sum()} sessions; the largest {t.sacc_max.max():.0f} dva ({t.session[t.sacc_max.idxmax()]})")
print(f"fixations more than 50 dva from the screen centre: {t.over50.sum()} of {t.n.sum()}, in {(t.over50 > 0).sum()} sessions")
print("the sessions with the most:")
print(t.sort_values("over50", ascending=False).head(6)[["session", "n", "over50", "xmax", "ymax", "sacc100"]].round(0).to_string(index=False))
print(t[t.session == "Pa210217"][["session", "n", "over50", "xmax", "ymax"]].round(0).to_string(index=False))'''))
C[-1].metadata["tags"] = ["finding-earlier-fixation-positions"]
C.append(md("R3"))

C.append(md("""## Earlier finding 4

> The presentation positions (intervals/presentations/position) carry no unit, and the image files list the images by file name without holding them (the stimulus template data has shape 0 x 0 x 0); the images are on OSF, which the dandiset links. The positions range from -11 to 11 in x and -8.5 to 8.5 in y, and a median 92.8% of fixations measured from them land inside the image in dva, so the values are consistent with dva, the unit of the fixation positions.

The cell reads the image file of every session."""))
C.append(code('''import numpy as np
import freeview as fv


def positions(row, lag):
    """What the file says of the presentation positions and of the images, and the share of fixations in the image."""
    with fv.open_asset(row["image"]) as f:
        p, tem = f["intervals/presentations/position"], f["stimulus/templates/stimuli"]
        out = dict(says=str({k: v for k, v in p.attrs.items() if k not in ("namespace", "neurodata_type", "object_id")}),
                   shape=str(tem["data"].shape), files=tem["external_file"].shape[0], lo=p[()].min(0), hi=p[()].max(0))
    s = fv.Session(row, lag, rasters=False)
    out["inside"] = float(((s.fix.x.abs() < s.im_dva[0] / 2) & (s.fix.y.abs() < s.im_dva[1] / 2)).mean())
    return out


linked, _, _ = fv.link_sessions(fv.list_assets())
t = fv.pd.DataFrame(fv.run_sessions(positions, [(r.to_dict(), r.lag) for _, r in linked.iterrows()], label="image files,"))
print("attributes of intervals/presentations/position, sessions:", t.says.value_counts().to_dict())
print("shape of stimulus/templates/stimuli/data, sessions:", t["shape"].value_counts().to_dict(), "| files listed per session:", t.files.min(), "to", t.files.max())
lo, hi = np.min(np.stack(t.lo), 0), np.max(np.stack(t.hi), 0)
print(f"positions: x {lo[0]:.1f} to {hi[0]:.1f}, y {lo[1]:.1f} to {hi[1]:.1f}")
print(f"share of fixations inside the image when positions are read as dva: median {t.inside.median():.3f}, lowest session {t.inside.min():.3f}")'''))
C[-1].metadata["tags"] = ["finding-earlier-positions-images"]
C.append(md("R4"))

C.append(md("""## Earlier finding 6

> The spike rasters (processing/ecephys/rasters, a TimeSeries of counts in 1-ms rows) give a rate of 0.001, the row spacing in seconds, where NWB's rate is in Hz (1,000 here). Read as stored, a 0.94-h session would span 107 years. The starting time is 0 s in all 679 sessions, and the row count matches the recording length at 1 ms.

The cell reads the rate, the starting time and the number of rows of every raster file, and compares the rows with the
last presentation of the session."""))
C.append(code('''import time
import h5py
import remfile
import freeview as fv


def raster_rate(rasters, image):
    """rate, its unit, starting time and rows of a raster file, and the end of the last presentation (s)."""
    for k in range(5):
        try:
            with h5py.File(remfile.File(f"{fv.API}/assets/{rasters}/download/"), "r") as f:
                d, st = f["processing/ecephys/rasters/data"], f["processing/ecephys/rasters/starting_time"]
                out = dict(rate=float(st.attrs["rate"]), time_unit=st.attrs["unit"], start=float(st[()]), rows=d.shape[0], data_unit=d.attrs["unit"])
            with fv.open_asset(image) as f:
                return out | {"last": float(f["intervals/presentations/stop_time"][()].max())}
        except OSError:
            if k == 4:
                raise
            time.sleep(2 ** k)


linked, _, _ = fv.link_sessions(fv.list_assets())
t = linked[["session"]].join(fv.pd.DataFrame(fv.run_sessions(raster_rate, list(zip(linked.rasters, linked.image)), workers=8, label="rates,")))
print("rate, unit of the starting time, unit of the data, sessions:", t.groupby(["rate", "time_unit", "data_unit"]).size().to_dict())
print("starting time (s), sessions:", t.start.value_counts().to_dict())
end = t["rows"] / 1000 - t["last"]
print(f"with 1-ms rows the rasters last {t['rows'].min() / 3.6e6:.2f} to {t['rows'].max() / 3.6e6:.2f} h and end {end.min():.1f} to {end.max():.1f} s after the last presentation (median {end.median():.1f} s)")
r = t.iloc[0]
print(f"{r.session}: {r['rows']} rows, {r['rows'] / 3.6e6:.2f} h at 1 ms; at the stored rate in Hz {r['rows'] / r.rate / 3.15576e7:.0f} years")'''))
C[-1].metadata["tags"] = ["finding-earlier-raster-rate"]
C.append(md("R6"))

C.append(md("""## Earlier finding 7

> In three sessions of monkey Re (Re200908, Re200911 and Re200923; 373 min, 64 units each) neither image onsets nor fixations evoke a response at any offset between the rasters and the behaviour from -10 to 10 s. The population rate 100 ms after image onset is not above the rate 200 ms before it, and return-fixation self-consistency after fixation onset is 0.007 to 0.013 (in one reference session of each monkey scanned 0.018 to 0.122, and 0.033 in Re201108, which also shows a rate rise at image onset). The paper's code lists no visually selective unit in them. The files do not show whether the arrays were unresponsive in these sessions or the rasters are on another clock than the behaviour; analyses of all units, such as population rates, include them unless excluded.

For each offset from -10 to 10 s in steps of 100 ms, the cell takes spikes in the 200 ms that start at the event plus the offset.
It gives the mean over units of return-fixation self-consistency (selected fixations within 1 dva on one image, at most 10,000
pairs) and of the same measure for any two fixations on one image, and the population rate around image onset. The references are Re201108 and the session of monkey Re with the
most units in the code's list of visually selective units. The pairs are drawn with the seed of `fig3b-visually-selective`, the claim that uses this measure."""))
C.append(code('''import numpy as np
import freeview as fv

OFFSETS = np.arange(-10000, 10001, 100)      # ms


def scan(row, lag, k):
    s = fv.Session(row, lag)
    f, gen = s.fix.iloc[s.fsel], fv.rng("fig3b-visually-selective", 0, k)
    pairs = [fv.sample_pairs(gen, f.image.values, f.x.values, f.y.values, within=w)[0] for w in (1, np.inf)]
    at = [np.round(t.values).astype(np.int64)[:, None] + OFFSETS for t in (f.t0, s.pres.t0)]
    r, rate = [np.zeros((len(OFFSETS), len(s.names))) for _ in pairs], np.zeros((len(OFFSETS), len(s.names)))
    for u in range(len(s.names)):
        c = s.cumulative(u)
        W = fv.window_counts(c, at[0], 200)
        for q, p in zip(r, pairs):
            q[:, u] = fv.self_consistency(W, p)
        rate[:, u] = fv.window_counts(c, at[1], 200).mean(0) * 5
    return dict(minutes=s.duration / 6e4, units=len(s.names), fixations=len(f), pairs=len(pairs[0]),
                ret=np.nanmean(r[0], 1), same=np.nanmean(r[1], 1), rate=rate.mean(1))


linked, _, _ = fv.link_sessions(fv.list_assets())
listed = fv.code_table("db/unit_sel/visually_selective.csv.gz").groupby("Session").size()
three = ["Re200908", "Re200911", "Re200923"]
best = listed[listed.index.str.startswith("Re")].idxmax()
rows = linked.set_index("session", drop=False).loc[three + ["Re201108", best]]
got = fv.run_sessions(scan, [(r.to_dict(), r.lag, k) for k, (_, r) in enumerate(rows.iterrows())], workers=3, label="scan,")
near, far = (OFFSETS >= 0) & (OFFSETS <= 200), np.abs(OFFSETS) >= 1000
for name, o in zip(rows.index, got):
    rise, step = o["rate"][OFFSETS == 100][0] - o["rate"][OFFSETS == -200][0], np.percentile(np.abs(np.diff(o["rate"])), 99)
    jump = np.diff(o["rate"])
    m, j = np.flatnonzero(far)[np.nanargmax(o["ret"][far])], np.argmax(jump)
    print(f"{name}{' (reference)' if name not in three else ''}: {o['minutes']:.0f} min, {o['units']} units, {int(listed.get(name, 0))} in the code's list, {o['pairs']} return pairs")
    print(f"    self-consistency at 0 to 200 ms after fixation onset: return {np.nanmean(o['ret'][near]):.3f}, same image {np.nanmean(o['same'][near]):.3f}; "
          f"highest return value 1 s or more away {o['ret'][m]:.3f} at {OFFSETS[m] / 1000:+.1f} s (same image there {o['same'][m]:.3f})")
    print(f"    rate {o['rate'].mean():.1f} spikes/s; 100 ms after image onset less 200 ms before {rise:+.2f}, 99th percentile of the change over 100 ms at any offset {step:.2f}; "
          f"largest rise {jump[j]:+.2f} at {OFFSETS[j] / 1000:+.1f} s")
print("minutes of the three:", round(sum(o["minutes"] for o in got[:3])))'''))
C[-1].metadata["tags"] = ["finding-earlier-re-sessions"]
C.append(md("R7"))
nb = nbf.v4.new_notebook(cells=C)
nb.metadata = {"kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"}, "language_info": {"name": "python"}}
for i, c in enumerate(nb.cells): c["id"] = f"earlier-{i:02d}"
nbf.write(nb, "entries/xiao-2024/earlier_findings.ipynb")
# dev script: finding cells
import os
for c in nb.cells:
    t = (c.metadata.get("tags") or [""])[0]
    if t: open(f"{os.environ['TMPDIR']}/dev/{t}.py", "w").write("import sys; sys.path.insert(0,'entries/xiao-2024')\n" + c.source)
E
PY=$TMPDIR/v/bin/python; $PY $TMPDIR/dev/nb.py; $PY - <<'E'
import sys; sys.path.insert(0,'entries/xiao-2024')
import freeview as fv
print([k for k in fv.code_archive() if 'select' in k])
E
for t in sanity finding-earlier-session-names finding-earlier-fixation-positions finding-earlier-positions-images finding-earlier-raster-rate finding-earlier-re-sessions; do echo "=== $t"; ( time $PY -W ignore $TMPDIR/dev/$t.py ) 2>&1 | grep -v -E "^(user|sys)|[1-6]00/679" | tail -45; done; date -u
```

```
['Summary/unit_sel/face_selective.csv.gz', 'db/unit_sel/fixation_selective.csv.gz', 'db/unit_sel/visually_selective.csv.gz']
=== sanity
dandi:000628/0.240501.1912: 679 sessions, 13 subjects; matched to the code's table: 679
assets per session: {'rasters': 679, 'image': 679, 'behavior': 679}

real	0m5.473s
=== finding-earlier-session-names
unit names, 20/20 sessions, 0.0 min
659 sessions are alone on their day; 20 sessions fall on 9 days with several
of the 20, 2 have the same unit names as another session of the day, and 17 hold all the units of more than one of the code's sessions
subject           start code's session, by time order
     Pa 20210616T100634                      Pa210616
     Pa 20210616T105201                    Pa210616_2
identifiers of the first: Pa-210616-100634-rasters-rasters | Pa-210616-100634-main Pa-210616-100634

real	0m7.052s
=== finding-earlier-fixation-positions
fixations, 679/679 sessions, 1.3 min
fixations/x described as: ['fixation x position in dva from screen center']
saccades over 100 dva: 877 of 3644126, in 22 sessions; the largest 15497 dva (Pa210217)
[... 50 more lines not kept]
```

**Agent**

The 373 vs 374 minutes is only rounding, but earlier finding 2 only partly checks out: 2 of the 20 sessions have identical unit lists, not 19. I'll look at how the first attempt matched them.

**Agent calls Bash**

```bash
sed -n 107,143p earlier-entry/xiao2024.py; cat > $TMPDIR/dev/b.py <<'E'
import sys; sys.path.insert(0,'entries/xiao-2024')
import freeview as fv, remfile, h5py
l,_,_=fv.link_sessions(fv.list_assets())
d=l[l.groupby(['subject','date']).session.transform('size')>1]
T=fv.code_table("db/units.csv.gz").groupby("Session")["Name"].apply(lambda v:frozenset(v.astype(str)))
N={}
for _,r in d.iterrows():
    with h5py.File(remfile.File(f"{fv.API}/assets/{r.rasters}/download/"),"r") as f: N[r.session]=frozenset(f["processing/ecephys/unit_names/unit_name"][()].astype(str))
for k,g in d.groupby(['subject','date']):
    print(k)
    for a in g.session: print('  ',a,len(N[a]),'code',len(T[a]),'| own missing',len(T[a]-N[a]),'| other sessions: missing/diff', {b:(len(T[b]-N[a]),len(N[a]^N[b])) for b in g.session if b!=a})
E
$TMPDIR/v/bin/python $TMPDIR/dev/b.py
```

```
def raster_unit_names(asset_id):
    with open_asset(asset_id) as f:
        return tuple(f["processing/ecephys/unit_names/unit_name"][()].astype(str))


def map_code_sessions(sessions, code_units):
    """Match dandiset sessions to the code's session names (subject + yymmdd, with a suffix
    _1, _2 ... when a day has several). The file names carry the date and time, the code's names
    the date only. A day with one session on each side is matched directly. On a day with several,
    each dandiset session is matched to the code session whose unit list (db/units.csv.gz) equals
    the raster's unit names; when that does not decide, by time order. Returns the code names
    and how each was matched."""
    code_names = pd.Series(sorted(code_units))
    code_day = code_names.str[:8]
    out = pd.Series(index=sessions.index, dtype=object)
    how = pd.Series(index=sessions.index, dtype=object)
    sessions = sessions.assign(day=sessions.subject + sessions.ses.str[2:8])
    for day, g in sessions.groupby("day"):
        g = g.sort_values("ses")
        cands = list(code_names[code_day == day])
[... 46 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/patch.py <<'E'
import os
p=f"{os.environ['TMPDIR']}/dev/nb.py"; s=open(p).read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:60]); s=s.replace(a,b)
a=s.index("linked, _, _ = fv.link_sessions(fv.list_assets())\ndays ="); b=s.index("row = days[days.same_names].iloc[0]")
s=s[:a]+'''linked, _, _ = fv.link_sessions(fv.list_assets())
days = linked[linked.groupby(["subject", "date"]).session.transform("size") > 1].reset_index(drop=True)
read = fv.run_sessions(unit_names, [(a,) for a in days.rasters], workers=8, label="unit names,")
days["names"], days["identifier"] = [r[0] for r in read], [r[1] for r in read]
# units.csv.gz is the code's table of the units it keeps, so a file can be a session of the code when it holds all of its units
table = fv.code_table("db/units.csv.gz").groupby("Session")["Name"].apply(lambda v: frozenset(v.astype(str)))
days["exact"] = [table[c] == n for c, n in zip(days.session, days.names)]
print(f"{len(linked) - len(days)} sessions are alone on their day; {len(days)} sessions fall on {days.groupby(['subject', 'date']).ngroups} days with several")
settled = []
for (subject, date), d in days.groupby(["subject", "date"]):
    code = list(d.session)
    ok = [o for o in itertools.permutations(code) if all(table[c] <= n for c, n in zip(o, d.names))]
    settled += [len({o[i] for o in ok}) == 1 for i in range(len(d))]
    print(f"  {subject} {date}: {len(ok)} of {len(list(itertools.permutations(code)))} ways to match fit the unit names; time order fits: {tuple(code) in ok}; "
          f"files with the same unit names: {len(d) - d.names.nunique() + 1 if d.names.nunique() < len(d) else 0}")
print(f"the unit names settle {sum(settled)} of the {len(days)} sessions; the other {len(days) - sum(settled)} need another rule, such as time order")
print(f"files whose unit names equal the code's list exactly: {days.exact.sum()} of {len(days)}")
row = days[(days.subject == "Pa") & (days.date == "20210616")].iloc[-1]
'''+s[b:].split("\n",1)[1]
rep("import time\nimport h5py\nimport remfile\nimport freeview as fv\n\n\ndef unit_names","import itertools\nimport time\nimport h5py\nimport remfile\nimport freeview as fv\n\n\ndef unit_names")
rep('''print("identifiers of the first:", read[days.index[days.same_names][0]][1], "|", *ident)''','''print(f"identifiers in the files of {row.session} ({row.start}):", row.identifier, "|", *ident)
print("columns of the code's session table:", fv.code_table("db/sess_rig_info.csv").columns.tolist())''')
rep('''The cell compares the unit names in the raster files with the code's unit table on every day with more than one session. A
session is told apart by its units when its list equals that of exactly one of the code's sessions of the day. It also prints
the identifiers the files of one such session carry.''','''On every day with more than one session, the cell tries each way to match the day's files to the code's sessions, and keeps
those in which every file holds all the units that the code's table lists for its session. A session is settled by its units
when it has the same partner in every match kept. The cell also prints the identifiers that the files of one session carry.''')
rep('linked.iterrows()], label="fixations,")','linked.iterrows()], workers=8, label="fixations,")')
rep('linked.iterrows()], label="image files,")','linked.iterrows()], workers=8, label="image files,")')
rep('''    return dict(minutes=s.duration / 6e4,''','''    return dict(ret_median=np.nanmedian(r[0], 1), minutes=s.duration / 6e4,''')
rep('''(same image there {o['same'][m]:.3f})")''','''(same image there {o['same'][m]:.3f}, median over units of the return value {o['ret_median'][m]:.3f})")''')
open(p,'w').write(s)
E
PY=$TMPDIR/v/bin/python; $PY $TMPDIR/dev/patch.py && $PY $TMPDIR/dev/nb.py
cd $PWD; for t in session-names re-sessions fixation-positions positions-images; do ( $PY -W ignore $TMPDIR/dev/finding-earlier-$t.py > $TMPDIR/dev/$t.out 2>&1; date -u >> $TMPDIR/dev/$t.out ) & done; wait
cat $TMPDIR/dev/{session-names,re-sessions}.out; tail -4 $TMPDIR/dev/{fixation-positions,positions-images}.out; date -u
```

```
unit names, 20/20 sessions, 0.0 min
659 sessions are alone on their day; 20 sessions fall on 9 days with several
  Bf 20211029: 1 of 6 ways to match fit the unit names; time order fits: True; files with the same unit names: 0
  Na 20210823: 2 of 2 ways to match fit the unit names; time order fits: True; files with the same unit names: 0
  Oc 20210817: 2 of 2 ways to match fit the unit names; time order fits: True; files with the same unit names: 0
  Ot 20210824: 1 of 2 ways to match fit the unit names; time order fits: True; files with the same unit names: 0
  Pa 20191024: 2 of 2 ways to match fit the unit names; time order fits: True; files with the same unit names: 0
  Pa 20191118: 2 of 2 ways to match fit the unit names; time order fits: True; files with the same unit names: 0
  Pa 20200205: 2 of 2 ways to match fit the unit names; time order fits: True; files with the same unit names: 0
  Pa 20210616: 2 of 2 ways to match fit the unit names; time order fits: True; files with the same unit names: 2
  Ve 20211208: 2 of 6 ways to match fit the unit names; time order fits: True; files with the same unit names: 0
the unit names settle 6 of the 20 sessions; the other 14 need another rule, such as time order
files whose unit names equal the code's list exactly: 3 of 20
identifiers in the files of Pa210616_2 (20210616T105201): Pa-210616-105201-rasters-rasters | Pa-210616-105201-main Pa-210616-105201
columns of the code's session table: ['Name', 'Screen res', 'Eye tracker', 'MLVersion', 'Rig']
Tue Dec 29 12:07:47 UTC 2026
scan, 5/5 sessions, 0.2 min
Re200908: 142 min, 64 units, 0 in the code's list, 10000 return pairs
    self-consistency at 0 to 200 ms after fixation onset: return 0.003, same image 0.002; highest return value 1 s or more away 0.039 at +8.1 s (same image there 0.019, median over units of the return value 0.045)
    rate 5.6 spikes/s; 100 ms after image onset less 200 ms before -0.06, 99th percentile of the change over 100 ms at any offset 0.25; largest r
[... 22 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/patch2.py <<'E'
import os
p=f"{os.environ['TMPDIR']}/dev/nb.py"; s=open(p).read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:60]); s=s.replace(a,b)
rep('def scan(row, lag, k):','def scan(row, lag, k, extra):')
rep('fv.rng("fig3b-visually-selective", 0, k)','fv.rng("fig3b-visually-selective", extra, k)')
rep('''[(r.to_dict(), r.lag, k) for k, (_, r) in enumerate(rows.iterrows())], workers=3, label="scan,")''','''[(r.to_dict(), r.lag, k, 0) for k, (_, r) in enumerate(rows.iterrows())], workers=3, label="scan,")''')
rep('''print("minutes of the three:", round(sum(o["minutes"] for o in got[:3])))''','''# a clock that is off would give its peak at the same offset whichever return pairs are drawn
jobs = [(r.to_dict(), r.lag, k, e) for k, (_, r) in enumerate(rows.iloc[:3].iterrows()) for e in (1000, 2000, 3000, 4000)]
more = fv.run_sessions(scan, jobs, workers=3, label="other draws of the pairs,")
for k, name in enumerate(three):
    draws = [got[k]] + more[4 * k:4 * k + 4]
    at = [np.flatnonzero(far)[np.nanargmax(o["ret"][far])] for o in draws]
    print(f"{name}, five draws of the pairs: highest return value 1 s or more away", ", ".join(f"{o['ret'][i]:.3f} at {OFFSETS[i] / 1000:+.1f} s" for o, i in zip(draws, at)),
          "| at 0 to 200 ms", ", ".join(f"{np.nanmean(o['ret'][near]):.3f}" for o in draws))
print("minutes of the three:", round(sum(o["minutes"] for o in got[:3])))''')
rep("The references are Re201108","The three sessions are scanned again\nunder four more draws of the pairs. The references are Re201108")
open(p,'w').write(s)
E
PY=$TMPDIR/v/bin/python; $PY $TMPDIR/dev/patch2.py && $PY $TMPDIR/dev/nb.py; $PY -W ignore $TMPDIR/dev/finding-earlier-re-sessions.py | grep -E "five|minutes|draws"; tail -n 6 $TMPDIR/dev/positions-images.out; tail -n 3 $TMPDIR/dev/fixation-positions.out; date -u
```

```
other draws of the pairs, 12/12 sessions, 0.4 min
Re200908, five draws of the pairs: highest return value 1 s or more away 0.039 at +8.1 s, 0.051 at -9.2 s, 0.038 at +8.1 s, 0.076 at +2.6 s, 0.036 at +9.3 s | at 0 to 200 ms 0.003, 0.004, 0.003, 0.007, 0.006
Re200911, five draws of the pairs: highest return value 1 s or more away 0.145 at +5.4 s, 0.166 at +5.5 s, 0.127 at +5.5 s, 0.145 at +5.6 s, 0.064 at +3.8 s | at 0 to 200 ms 0.005, 0.007, 0.007, 0.008, 0.007
Re200923, five draws of the pairs: highest return value 1 s or more away 0.043 at -7.3 s, 0.052 at -9.8 s, 0.049 at +5.8 s, 0.049 at -9.7 s, 0.044 at -9.8 s | at 0 to 200 ms 0.014, 0.011, 0.009, 0.016, 0.012
minutes of the three: 374
image files, 679/679 sessions, 0.6 min
attributes of intervals/presentations/position, sessions: {"{'description': 'position of stimulus (center)'}": 679}
shape of stimulus/templates/stimuli/data, sessions: {'(0, 0, 0)': 679} | files listed per session: 10 to 2500
positions: x -11.0 to 11.0, y -8.5 to 8.5
share of fixations inside the image when positions are read as dva: median 0.928, lowest session 0.305
Tue Dec 29 12:08:18 UTC 2026
 session    n  over50    xmax   ymax
Pa210217 2008     488 12093.0 9689.0
Tue Dec 29 12:08:19 UTC 2026
Tue Dec 29 12:09:06 UTC 2026
```

**Agent**

In Re200911 the peak stays near +5.5 s in four of five draws, so chance pairs don't explain it. I need to separate a real clock shift from brief population bursts.

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/c.py <<'E'
import sys; sys.path.insert(0,'entries/xiao-2024')
import numpy as np, freeview as fv
O=np.arange(3000,8001,100)
l,_,_=fv.link_sessions(fv.list_assets())
r=l[l.session=='Re200911'].iloc[0]; s=fv.Session(r.to_dict(),r.lag); f=s.fix.iloc[s.fsel]
print(len(f), f.trial.nunique(), s.mode_duration(), len(s.pres))
at=np.round(f.t0.values).astype(int)[:,None]+O
W=np.stack([fv.window_counts(s.cumulative(u),at,200) for u in range(64)],-1).astype(np.float32) # fix,off,unit
pop=W.sum(-1)
print('population count per window pct 50,99,99.9,max',np.percentile(pop,[50,99,99.9,100]))
g=lambda e:fv.rng("fig3b-visually-selective",e,1)
def rr(p,X): return np.nanmean(fv.self_consistency(X.reshape(len(X),-1),p).reshape(X.shape[1:]),1)
im,x,y,t=(f[c].values for c in('image','x','y','trial'))
for w in('any','same','different'):
    p,n=fv.sample_pairs(g(0),im,x,y,within=1,trial=t,which=w); q=rr(p,W); i=q.argmax(); print(w,n,len(p),'max',q[i].round(3),O[i])
    # without the top bursts
    cap=np.percentile(pop,99.9); X=W.copy(); X[pop>cap]=np.nan
    ok=[(np.isfinite(X[p[:,0],j,0])&np.isfinite(X[p[:,1],j,0])) for j in range(len(O))]
    q2=np.array([np.nanmean(fv.self_consistency(W[:,j],p[ok[j]])) for j in range(len(O))]); print('   without windows above the 99.9th pct of population count: max',q2.max().round(3),O[q2.argmax()],'at 5400-5600',q2[(O>=5400)&(O<=5600)].round(3))
j=list(O).index(5500); top=np.argsort(-pop[:,j])[:12]
print('top fixations at +5.5 s: t(s), count, image, x,y'); print([(round(f.t0.values[k]/1e3,1),int(pop[k,j]),int(im[k]),round(x[k],1),round(y[k],1)) for k in top])
E
$TMPDIR/v/bin/python -W ignore $TMPDIR/dev/c.py
```

```
9618 1931 1500 2355
population count per window pct 50,99,99.9,max [  55.  141.  627. 3024.]
any 24815 10000 max 0.145 5400
   without windows above the 99.9th pct of population count: max 0.018 7600 at 5400-5600 [0.007 0.008 0.011]
same 1334 1334 max 0.54 5600
   without windows above the 99.9th pct of population count: max 0.229 8000 at 5400-5600 [0.155 0.139 0.16 ]
different 23481 10000 max 0.003 3400
   without windows above the 99.9th pct of population count: max 0.004 3400 at 5400-5600 [-0.001 -0.003 -0.001]
top fixations at +5.5 s: t(s), count, image, x,y
[(np.float64(4416.4), 2633, 43, np.float64(-2.6), np.float64(7.7)), (np.float64(4416.7), 2422, 43, np.float64(-1.5), np.float64(5.0)), (np.float64(4416.9), 2240, 43, np.float64(-2.5), np.float64(7.6)), (np.float64(1900.9), 1469, 28, np.float64(-3.5), np.float64(-5.0)), (np.float64(5430.1), 915, 114, np.float64(-1.3), np.float64(-3.7)), (np.float64(4418.2), 783, 51, np.float64(-6.6), np.float64(-3.6)), (np.float64(4416.2), 748, 43, np.float64(-5.3), np.float64(-1.2)), (np.float64(1055.6), 643, 14, np.float64(-1.1), np.float64(-0.8)), (np.float64(5766.0), 587, 46, np.float64(0.9), np.float64(2.9)), (np.float64(4415.6), 575, 43, np.float64(5.6), np.float64(3.2)), (np.float64(5829.7), 463, 74, np.float64(-5.2), np.float64(-4.9)), (np.float64(5829.3), 430, 74, np.float64(4.2), np.float64(4.6))]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/patch3.py <<'E'
import os
p=f"{os.environ['TMPDIR']}/dev/nb.py"; s=open(p).read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:60]); s=s.replace(a,b)
a=s.index("# a clock that is off would give"); b=s.index('print("minutes of the three:"'); s=s[:a]+s[b:]
rep('def scan(row, lag, k, extra):','def scan(row, lag, k):'); rep('"fig3b-visually-selective", extra, k)','"fig3b-visually-selective", 0, k)')
rep('r.lag, k, 0)','r.lag, k)')
rep('within=w)[0] for w in (1, np.inf)]','within=w, trial=f.trial.values, which=t)[0]\n             for w, t in ((1, "any"), (np.inf, "any"), (1, "different"))]')
rep('ret_median=np.nanmedian(r[0], 1), ','apart=np.nanmean(r[2], 1), ')
rep(''', median over units of the return value {o['ret_median'][m]:.3f})")''',''')")
    a = np.flatnonzero(far)[np.nanargmax(o["apart"][far])]
    print(f"    return pairs from different presentations: {np.nanmean(o['apart'][near]):.3f} at 0 to 200 ms, highest value 1 s or more away {o['apart'][a]:.3f} at {OFFSETS[a] / 1000:+.1f} s, "
          f"and {o['apart'][m]:.3f} at {OFFSETS[m] / 1000:+.1f} s")''')
rep("The three sessions are scanned again\nunder four more draws of the pairs. The references","Two fixations of one presentation can share a burst of\nfiring that has nothing to do with gaze, so the return measure is also given for pairs from different presentations. The references")
open(p,'w').write(s)
E
PY=$TMPDIR/v/bin/python; $PY $TMPDIR/dev/patch3.py && $PY $TMPDIR/dev/nb.py; $PY -W ignore $TMPDIR/dev/finding-earlier-re-sessions.py; grep -n "Two fixations" -B4 -A4 $TMPDIR/dev/nb.py; date -u
```

```
scan, 5/5 sessions, 0.1 min
Re200908: 142 min, 64 units, 0 in the code's list, 10000 return pairs
    self-consistency at 0 to 200 ms after fixation onset: return 0.003, same image 0.002; highest return value 1 s or more away 0.039 at +8.1 s (same image there 0.019)
    return pairs from different presentations: -0.000 at 0 to 200 ms, highest value 1 s or more away 0.037 at +9.4 s, and 0.002 at +8.1 s
    rate 5.6 spikes/s; 100 ms after image onset less 200 ms before -0.06, 99th percentile of the change over 100 ms at any offset 0.25; largest rise +0.30 at -1.8 s
Re200911: 98 min, 64 units, 0 in the code's list, 10000 return pairs
    self-consistency at 0 to 200 ms after fixation onset: return 0.005, same image 0.007; highest return value 1 s or more away 0.145 at +5.4 s (same image there 0.004)
    return pairs from different presentations: 0.001 at 0 to 200 ms, highest value 1 s or more away 0.018 at +9.7 s, and -0.003 at +5.4 s
    rate 4.8 spikes/s; 100 ms after image onset less 200 ms before -0.15, 99th percentile of the change over 100 ms at any offset 0.19; largest rise +0.18 at -0.8 s
Re200923: 133 min, 64 units, 0 in the code's list, 10000 return pairs
    self-consistency at 0 to 200 ms after fixation onset: return 0.014, same image 0.010; highest return value 1 s or more away 0.043 at -7.3 s (same image there 0.014)
    return pairs from different presentations: 0.002 at 0 to 200 ms, highest value 1 s or more away 0.011 at +5.4 s, and -0.004 at -7.3 s
    rate 20.1 spikes/s; 100 ms after image onset less 200 ms before -0.15, 99th percentile of the change over 100 ms at any offset 0.69; largest rise +0.77 at -0.7 s
Re201108 (reference): 72 min, 80 units, 6 in the code's list, 10000 return pairs
    self-consistency at 0 to 200 ms after fixation onset: return 0.033, same image 0.022; highest return value 1 s or more away 0.016 at -7.0 s (same image there 0.002)
    return pairs from different presentations: 0.028 at 0 to 200 ms, highest value 1 s or more a
[... 16 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/patch4.py <<'E'
import os
p=f"{os.environ['TMPDIR']}/dev/nb.py"; s=open(p).read()
R={
"R2":"""**Result:** still there. The files carry the date and time of a session, and no file or field gives the code's name. The unit
names settle more than the earlier statement says. Of the 20 sessions on the 9 days with several, they settle 6 (three of Bf, two of Ot
and one of Ve). The other 14 can be matched only by another rule, such as time order, which fits the unit names on every day.
The earlier count of 19 came from asking for a unit list equal to the code's, which only 3 of the 20 files have, since the code's table leaves out units.""",
"R3":"""**Result:** still there, with the same numbers. 877 saccades in 22 sessions exceed 100 dva, up to 15,497 dva, and in Pa210217
488 of 2,008 fixations are more than 50 dva from the screen centre, with x up to 12,093 dva.""",
"R4":"""**Result:** still there. In all 679 image files the only attribute of the positions is a description without a unit, and the stimulus template
holds no pixels (shape 0 x 0 x 0). Read as dva, the positions put a median 92.8% of a session's fixations inside the image, which is
consistent with dva and does not prove it.""",
"R6":"""**Result:** still there. All 679 raster files give a rate of 0.001 and a starting time of 0 s. With rows 1 ms apart every raster ends after the
last presentation of its session, so the rows are 1 ms apart and the rate in Hz would be 1,000.""",
"R7":"""**Result:** still there. In the three sessions the rate 100 ms after image onset is below the rate 200 ms before it, and return
self-consistency after fixation onset is 0.003 to 0.014, against 0.033 in Re201108, whose rate rises at image onset. The highest return value away from
onset is 0.145, in Re200911 at +5.4 s. It comes from pairs within one presentation, since with pairs from different presentations the value there is
-0.003. With those pairs no offset 1 s or more away gives more than 0.037 in the three sessions. The scan does not show a clock that is off by up to 10 s, and it cannot
tell unresponsive arrays from a larger offset.""",
}
for k,v in R.items():
    assert s.count(f'md("{k}")')==1; s=s.replace(f'md("{k}")',f'md("""{v}""")')
s=s.replace("own with the entry's helper\nmodules and read","own with the entry's helper\nmodules and read")
open(p,'w').write(s)
e='entries/xiao-2024/entry.yaml'; t=open(e).read()
a='''  runtime_minutes: 21
'''
assert t.count(a)==1
t=t.replace(a,a+'''- path: earlier_findings.ipynb
  title: Earlier findings of xiao-2024-01, checked again (Xiao et al. 2024)
  runtime_minutes: 3
'''); open(e,'w').write(t)
E
PY=$TMPDIR/v/bin/python; $PY $TMPDIR/dev/patch4.py && $PY $TMPDIR/dev/nb.py; grep -l earlier_findings entries/*/README.md | wc -l; ls entries/*/earlier_findings.ipynb | wc -l; grep -h earlier_findings entries/*/README.md | head -4; grep -n "notebook\|ipynb" entries/xiao-2024/README.md
python tools/entry.py lock entries/xiao-2024; git diff --stat -- entries; python tools/entry.py check entries/xiao-2024; python tools/entry.py run --help | tail -20; date -u
```

```
14
72
- `earlier_findings.ipynb`: the findings of the attempt before this one, `azcorra-2023-01`, checked on this version
- `earlier_findings.ipynb`: checks, on the same version, the findings of the earlier attempt
- `earlier_findings.ipynb`: written by the reconcile step after this attempt was verified. It checks
- `earlier_findings.ipynb`: the findings of the earlier attempt dard-2022-01 that this attempt did
60:`fig6b` stays blocked, but `03_models.ipynb` tries it on one session per area. Models of nonzeroth fixations predict
71:([sde8m](https://osf.io/sde8m/)). The notebooks also check that all sessions and units match the code's tables, that no session is
76:- `01_claims.ipynb`: every claim, on all sessions. It takes 30 to 50 minutes on 4 CPUs and streams 6.4 GB.
77:- `02_seeds.ipynb`: the same analysis on every fifteenth session under five seeds, and with the code's time step.
79:- `03_models.ipynb`: the reduced test of `fig6b`. It takes 10 to 25 minutes, depending on how fast the machine
82:  fixations, self-consistency, latencies, permutation tests and FDR. Other notebooks on this dandiset can import it.
wrote xiao-2024/requirements.lock.txt (Python 3.13, with hashes)
 entries/xiao-2024/entry.yaml | 3 +++
 1 file changed, 3 insertions(+)
0 error(s)
script itself. The entry's own dependencies come only from its lock file.

positional arguments:
  {lock,check,run,all,handover,upgrade-python,hash}
[... 17 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
p='entries/xiao-2024/README.md'; L=open(p).read().split('\n')
i=next(k for k,l in enumerate(L) if l.startswith('- `03_models.ipynb`'))
j=i+1
while L[j].startswith('  '): j+=1
L[j:j]=["- `earlier_findings.ipynb`: written by the reconcile step after this attempt was verified. It checks the findings of the","  earlier attempt xiao-2024-01 that this attempt did not report, on the same version. It takes about 3 minutes."]
open(p,'w').write('\n'.join(L))
E
git diff entries/xiao-2024/README.md | cat; tail -30 attempts/arbabi-2023-02.yaml; grep -n "^[a-z]" attempts/xiao-2024-02.yaml; for f in attempts/arbabi-2023-02.yaml attempts/dard-2022-02.yaml; do grep -n "^[a-z]" $f | tr '\n' ' '; done; sed -n '/^findings:/,/^- kind/p' attempts/xiao-2024-02.yaml; tail -5 attempts/xiao-2024-02.yaml
```

```
<persisted-output>
Output too large (38.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0dfebbb6-6073-4f2b-9428-d4c1f07625b9/tool-results/bmmryfg8o.txt

Preview (first 2KB):
diff --git a/entries/xiao-2024/README.md b/entries/xiao-2024/README.md
index 1aa70196..fff5d1cc 100644
--- a/entries/xiao-2024/README.md
+++ b/entries/xiao-2024/README.md
@@ -78,6 +78,8 @@ permutation. The attempt record, with the reasons and the differences from the p
   It also repeats the matched comparison of `fig5hi` on all V2 and V4 sessions.
 - `03_models.ipynb`: the reduced test of `fig6b`. It takes 10 to 25 minutes, depending on how fast the machine
   computes the image features.
+- `earlier_findings.ipynb`: written by the reconcile step after this attempt was verified. It checks the findings of the
+  earlier attempt xiao-2024-01 that this attempt did not report, on the same version. It takes about 3 minutes.
 - `freeview.py`: loading a session (presentations, corrected and selected fixations, spike counts), pairs of
   fixations, self-consistency, latencies, permutation tests and FDR. Other notebooks on this dandiset can import it.
 - `passes.py`: what is computed for each session.
    earlier: blocked
    cause: error
    error_in: earlier
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; time python tools/entry.py run entries/xiao-2024 --max-minutes 80; date -u; free -g | head -2
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/rec.py <<'E'
import yaml, textwrap
p='attempts/xiao-2024-02.yaml'; s=open(p).read()
assert 'reconciliation' not in s and 'on_prompt' not in s
nb='earlier_findings.ipynb'
def F(kind,sev,st,out,about=None):
    d=dict(kind=kind)
    if about: d['about']=about
    return d|dict(severity=sev,found='on_prompt',statement=st,notebook=nb,output=out)
new=[
F('identifier_missing','minor',"The files name a session by its date and time (Pa-210616-105201), and the paper's code and its tables name it by its date with a suffix (Pa210616_2). Nothing in the files gives the code's name. 659 sessions are alone on their day and match directly. Of the 20 sessions on 9 days with several, the unit names settle 6, and the other 14 can be matched only by assuming that the suffixes follow time order, which fits the unit names on every day.",'finding-earlier-session-names'),
F('other','minor',"Some fixation positions lie thousands of dva from the screen centre. 877 of 3,644,126 saccades between consecutive fixations in a presentation exceed 100 dva, in 22 sessions, up to 15,497 dva. In session Pa210217 488 of 2,008 fixations are more than 50 dva from the centre, with x up to 12,093 dva. They cannot be gaze positions on the screen and are easy to exclude.",'finding-earlier-fixation-positions','data'),
F('metadata_insufficient','minor',"The presentation positions (intervals/presentations/position) carry no unit in any of the 679 image files, and the files list the images by file name without holding them (the stimulus template data has shape 0 x 0 x 0). The positions range from -11 to 11 in x and -8.5 to 8.5 in y. Read as dva, they put a median 92.8% of a session's fixations inside the image, which is consistent with dva.",'finding-earlier-positions-images'),
F('metadata_error','minor',"The spike rasters (processing/ecephys/rasters, counts in 1-ms rows) give a rate of 0.001 in all 679 sessions. That is the row spacing in seconds, where NWB's rate is in Hz (1,000 here). Read as stored, the 0.94 h of session An220105 would span 107 years. The starting time is 0 s in every session.",'finding-earlier-raster-rate','data'),
F('other','minor',"In three sessions of monkey Re (Re200908, Re200911 and Re200923, 374 min, 64 units each) neither image onsets nor fixations evoke a clear response at any offset between the rasters and the behaviour from -10 to 10 s. The population rate 100 ms after image onset is 0.06 to 0.15 spikes/s below the rate 200 ms before it, and return-fixation self-consistency after fixation onset is 0.003 to 0.014, against a rise of 0.94 spikes/s and 0.033 in Re201108. The paper's code lists no visually selective unit in them. The files do not show whether the arrays were unresponsive or the rasters are on another clock than the behaviour. Analyses of all units, such as population rates, include these sessions unless they are excluded.",'finding-earlier-re-sessions','data'),
]
def f(n,now,note): return dict(finding=n,status='still_present',now=now,note=note)
fs=[
f(1,1,"Finding 1 reports the same gap, with no electrodes table and nothing named after an area or array in the files of one session per monkey, and areas only through db/bank_array_regions.csv of the paper's code."),
f(2,17,"The files still carry only date and time (earlier_findings.ipynb, finding-earlier-session-names). The unit names settle 6 of the 20 sessions on days with several, so 14 rest on time order, where the earlier attempt counted 19 because it asked for a unit list equal to the code's, which leaves units out."),
f(3,18,"The same numbers on every session, 877 saccades over 100 dva in 22 sessions and up to 15,497 dva, and 488 of 2,008 fixations of Pa210217 more than 50 dva from the centre (finding-earlier-fixation-positions). The blind attempt did not report it."),
f(4,19,"No unit on the positions and a template of shape 0 x 0 x 0 in all 679 image files, with a median 92.8% of fixations inside the image (finding-earlier-positions-images). Finding 4 of this attempt is about the folder in the image paths, a different problem."),
f(5,11,"Finding 11 reports the same counts, 9 monkeys with CIT and 8 with AIT in the code's tables against 8 and 7 in the paper. It adds that they match when monkeys with few selective units are left out."),
f(6,20,"The rate is 0.001 and the starting time 0 s in all 679 raster files (finding-earlier-raster-rate). The blind attempt read the rows as 1 ms apart and did not report the attribute."),
f(7,21,"The rate does not rise at image onset and return self-consistency after fixation onset is 0.003 to 0.014 in the three sessions (finding-earlier-re-sessions). A return value of 0.145 at +5.4 s in Re200911 comes from pairs within one presentation and is -0.003 with pairs from different presentations."),
]
T="None of the causes fits a run that stopped for time, so none is given."
def o(c,e,note,cause=None,sup=None,conf='high'):
    d=dict(claim=c,earlier=e)
    if cause: d['cause']=cause
    d['note']=note
    if sup: d['supports']=sup
    return d|dict(confidence=conf)
B="Blocked earlier with fig2b-face-neurons, which that run did not implement within its five hours. "+T+" "
N='not_reproduced'; P='partially_reproduced'; R='reproduced'
os_=[
o('areas-per-monkey',N,"Both count the same monkeys from the code's table (CIT 9, AIT 8, V4 3, V1 2, V2 1, PIT 1, against 8, 7, 3, 2, 1 and 1). The criterion asks for exact counts and has no partial case. The earlier attempt took the two mismatches as a failure of the claim, and this one took the four matches as a part that holds.",'label',P),
o('fig1g-fr-follows-presentation',N,"The numbers are the same (V1 0.793 before onset, 0.811 during the presentation and 0.871 after offset in both; paired rises of 0.136 in V4 in both), and in both the criterion holds in V2 and PIT only. It asks for every area and has no partial case, so the earlier attempt gave not reproduced, while this one counted the areas where it holds and the rise of the mean in the others.",'label',P),
o('fig4c-no-integration',N,"In both, neither reading of the criterion is met. The order return, same image, distant holds in 27, 23, 30, 30 and 29 of 30 windows in V1, V2, V4, CIT and AIT in the earlier attempt and in 28, 23, 29, 29 and 28 here, and all CIs are apart in at most 17 and 12 windows. The units differ a little (12,526 and 13,285 with valid values), which does not change this. The earlier attempt read the failure of both readings as not reproduced, and this one read the order in most windows as a part that holds.",'label',P),
o('fig2b-face-neurons','blocked',"The earlier attempt did not implement the face classification of script_1a within its five hours, and said the inputs are public. "+T+" This attempt ran it and finds 2,901 face neurons of 7,584 (38.25%). The counts depend on the sessions and the ROI dilation, and on the 127 sessions of the code with its dilation they are 2,655 of 6,268 (42.4%), all within tolerance."),
o('fig2b-fsi-correlated','blocked',B+"This attempt finds r = 0.642, and 0.512, outside the tolerance, when nonface fixations come only from images with a face, as the Methods say."),
o('fig2b-few-fsi-differ','blocked',B+"This attempt finds 4.4% of face neurons and 5.4% of all face-patch neurons different, and 3.0% and 2.3% with the code's ROI dilation, against 1.5% and 1.7% in the paper.",None,P,'high'),
o('fig2e-face-responses-follow-fixation','blocked',B+"@FOLLOW@",None,R,'high'),
o('fig2e-face-adaptation','blocked',B+"This attempt finds lower medians for face-to-face saccades in all three monkeys (M1 0.524 against 0.540). In M1 this reverses (0.543 against 0.540) when nonface fixations come only from images with a face."),
o('ed1-large-saccades','blocked',B+"This attempt finds significant bins before onset in all three monkeys, from -375, -375 and -65 ms, under all five seeds.",None,R),
o('fig5ab-latency','blocked',"The earlier attempt computed the time courses without the 200 bootstraps that the latency estimate needs, for time. "+T+" This attempt ran them and agrees with the paper in AIT (8.8%), V1 and PIT but not in V2, where the mean negative latency is -9.4 ms against -32 ms, and -11.4 ms with the Methods' rule.",None,P),
o('fig5c-fixation-faster-than-image','blocked',"Blocked earlier with fig5ab-latency, for time. "+T+" This attempt finds the direction and size of the difference (22.7 ms against 19 ms), but 1,772 neurons and r = 0.342 against 787 and 0.27, and its variants (1,720 and 1,869 neurons) are no closer.",None,P),
o('fig5f-no-individual-face-prediction','blocked',B+"This attempt finds that no monkey exceeds chance before onset with matched saccades under reading (b) for all five seeds, and that one bin of M1 does under reading (a) (-215 ms, 1.0% of 1,681 neurons).",None,R),
o('fig5hi-no-individual-feature-prediction','blocked',"The earlier attempt did not implement the matched-saccade control of script_2b within its five hours. "+T+" This attempt finds 24 of 19,158 neurons significant before onset with the FDR per time bin and area, none with the FDR per time bin over all neurons, and 385 over all neurons and bins, so the outcome rests on a family the paper does not name."),
]
r=yaml.safe_load(s); A={x['claim']:x for x in r['outcomes']}
print(yaml.dump(A['fig2e-face-responses-follow-fixation'],width=250)); print(len(r['findings']))
rec=dict(reconciliation=dict(earlier='xiao-2024-01',date='2026-12-29',blind=True,findings=fs,outcomes=os_))
import json,os; json.dump([new,rec],open(os.environ['TMPDIR']+'/dev/rec.json','w'))
E
python $TMPDIR/dev/rec.py
```

```
Tue Dec 29 12:10:26 UTC 2026
Installed kernelspec registry-xiao-2024 in executed/xiao-2024/.venv/share/jupyter/kernels/registry-xiao-2024
pass  01_claims.ipynb  (2690 s)
pass  02_seeds.ipynb  (1012 s)
pass  03_models.ipynb  (557 s)
pass  earlier_findings.ipynb  (145 s)

real	73m31.998s
user	223m18.992s
sys	13m42.842s
Tue Dec 29 13:23:58 UTC 2026
               total        used        free      shared  buff/cache   available
Mem:              15           1           4           0          10          14
```

```
claim: fig2e-face-responses-follow-fixation
deviations:
- ROIs are dilated by the RF size r (Methods, within 1 s.d. of the neuronal RF center). The code dilates by r / 2 (script_1a), run as a variant.
- The criterion takes nonface fixations from images in folders with face ROIs. All images are in one folder in the dandiset, so this excludes nothing. The Methods' rule, nonface fixations on images containing faces, is run as a variant.
notebook: 01_claims.ipynb
notes: The difference is significant at all times from -375 ms in M1 and M2 and from -95 ms in M3. 1,867, 660 and 307 face neurons have all four saccade categories. It is the same under all five seeds. With the code's ROI dilation M3 starts at -115 ms,
  and with nonface fixations only from images with a face at -75 ms. M1 and M2 start at -375 ms in both.
outcome: reproduced
output: claim:fig2e-face-responses-follow-fixation

16
```

**Agent**

The full run passed, with all four notebooks clean. I'll check the executed outputs against the record and my notes, then write the record.

**Agent calls Bash**

```bash
python - <<'E'
import json
for p,ks in(('executed/xiao-2024/earlier_findings.ipynb',('',)),('executed/xiao-2024/01_claims.ipynb',('areas-per','fig1g','fig4c','few-fsi'))):
  n=json.load(open(p))
  for c in n['cells']:
    t=' '.join(c['metadata'].get('tags') or [])
    if t and any(k in t for k in ks):
      print('###',t)
      for o in c.get('outputs',[]):
        x=''.join(o.get('text') or []); print('\n'.join(l for l in x.split('\n') if '00/679' not in l)[:4500])
E
```

```
### sanity
dandi:000628/0.240501.1912: 679 sessions, 13 subjects; matched to the code's table: 679
assets per session: {'rasters': 679, 'image': 679, 'behavior': 679}

### finding-earlier-session-names
unit names, 20/20 sessions, 0.0 min

659 sessions are alone on their day; 20 sessions fall on 9 days with several
  Bf 20211029: 1 of 6 ways to match fit the unit names; time order fits: True; files with the same unit names: 0
  Na 20210823: 2 of 2 ways to match fit the unit names; time order fits: True; files with the same unit names: 0
  Oc 20210817: 2 of 2 ways to match fit the unit names; time order fits: True; files with the same unit names: 0
  Ot 20210824: 1 of 2 ways to match fit the unit names; time order fits: True; files with the same unit names: 0
  Pa 20191024: 2 of 2 ways to match fit the unit names; time order fits: True; files with the same unit names: 0
  Pa 20191118: 2 of 2 ways to match fit the unit names; time order fits: True; files with the same unit names: 0
  Pa 20200205: 2 of 2 ways to match fit the unit names; time order fits: True; files with the same unit names: 0
  Pa 20210616: 2 of 2 ways to match fit the unit names; time order fits: True; files with the same unit names: 2
  Ve 20211208: 2 of 6 ways to match fit the unit names; time order fits: True; files with the same unit names: 0
the unit names settle 6 of the 20 sessions; the other 14 need another rule, such as time order
files whose unit names equal the code's list exactly: 3 of 20

[... 163 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/write.py <<'E'
import json,os,yaml
new,rec=json.load(open(os.environ['TMPDIR']+'/dev/rec.json'))
for x in rec['reconciliation']['outcomes']:
    n=x['note']
    n=n.replace('@FOLLOW@',"This attempt finds the difference significant before onset in all three monkeys, from -375 ms in M1 and M2 and -95 ms in M3, and also with the code's ROI dilation and with nonface fixations only from images with a face.")
    n=n.replace("4.4% of face neurons and 5.4% of all face-patch neurons different, and 3.0% and 2.3% with the code's ROI dilation, against","4.4% of face neurons and 5.4% of all face-patch neurons different, and 2.3% and 3.0% with the code's ROI dilation, against")
    n=n.replace("and its variants (1,720 and 1,869 neurons) are no closer","and its variants (1,720 to 1,869 neurons, r = 0.335 to 0.371) do not reach the paper's either")
    assert '@' not in n; x['note']=n
class D(yaml.SafeDumper):
    def increase_indent(self, flow=False, indentless=False): return super().increase_indent(flow, indentless)
d=lambda v: yaml.dump(v,Dumper=D,width=110,sort_keys=False,allow_unicode=True)
for v in [f['statement'] for f in new]+[x['note'] for q in('findings','outcomes') for x in rec['reconciliation'][q]]:
    assert ': ' not in v and '—' not in v and 'rather' not in v, v
p='attempts/xiao-2024-02.yaml'; s=open(p).read(); assert 'reconciliation' not in s
assert s.count('\nverifications:')==1
s=s.replace('\nverifications:','\n'+d(new).rstrip('\n')+'\nverifications:')
s=s.rstrip('\n')+'\n'+d(rec).replace("'2026-12-29'","'2026-12-29'")
open(p,'w').write(s)
E
python $TMPDIR/dev/write.py && git diff attempts/xiao-2024-02.yaml | cat | grep '^-' ; git diff attempts | grep '^+' | cut -c2- ; python tools/entry.py check entries/xiao-2024; grep -c "found: blind" attempts/xiao-2024-02.yaml; git status --short; date -u
```

```
--- a/attempts/xiao-2024-02.yaml
++ b/attempts/xiao-2024-02.yaml
- kind: identifier_missing
  severity: minor
  found: on_prompt
  statement: The files name a session by its date and time (Pa-210616-105201), and the paper's code and its tables
    name it by its date with a suffix (Pa210616_2). Nothing in the files gives the code's name. 659 sessions are
    alone on their day and match directly. Of the 20 sessions on 9 days with several, the unit names settle 6, and
    the other 14 can be matched only by assuming that the suffixes follow time order, which fits the unit names
    on every day.
  notebook: earlier_findings.ipynb
  output: finding-earlier-session-names
- kind: other
  about: data
  severity: minor
  found: on_prompt
  statement: Some fixation positions lie thousands of dva from the screen centre. 877 of 3,644,126 saccades between
    consecutive fixations in a presentation exceed 100 dva, in 22 sessions, up to 15,497 dva. In session Pa210217
    488 of 2,008 fixations are more than 50 dva from the centre, with x up to 12,093 dva. They cannot be gaze positions
    on the screen and are easy to exclude.
[... 223 more lines not kept]
```

**Agent**

Every number matches the executed outputs. The YAML error is around line 583, and the xiao-2024-01 errors probably only appear because the new record can't be parsed.

**Agent calls Bash**

```bash
sed -n 520,530p attempts/xiao-2024-02.yaml; echo ...; sed -n 578,586p attempts/xiao-2024-02.yaml; echo ...; git show HEAD:attempts/xiao-2024-02.yaml | tail -4 | cat -A | cut -c1-150; git ls-files scripts | head; ls -la scripts | head; git diff HEAD --stat | cat
```

```
OSF (sde8m), where 350 sessions have such trials beside trials without a dot (cell claim:fig5c-fixation-faster-than-image).
    notebook: 01_claims.ipynb
    output: finding-no-tracker-lag
  - kind: metadata_insufficient
    severity: minor
    statement: The external file paths put all 21,265 images in one folder, Stimuli. The paper's code
      chooses the sessions of the face analysis by image folder, so its choice cannot be repeated from
      the files. All sessions give 7,584 face-patch neurons where the paper has 6,312, and the 127 sessions
      the code used give 6,329.
    notebook: 01_claims.ipynb
    output: claim:fig2b-face-neurons
...
      but does not add it to the transform, so the network receives values from 0 to 1 where it was trained on
      values from -1 to 1. The Methods do not mention the scaling.
  - kind: methods_unavailable
    statement: The Methods do not say that trials with a fixation dot are left out of the image-onset latencies, which
      script_2c does unless every trial had one. Is that how the 787 neurons of Fig. 5c were obtained?
- kind: identifier_missing
  severity: minor
  found: on_prompt
[... 11 more lines not kept]
```

**Agent**

It's only indentation: the record indents its list items by two spaces. The change so far only adds lines, so I'll rebuild it from the committed version with the right indent.

**Agent calls Bash**

```bash
sed -i "s|s=open(p).read(); assert 'reconciliation' not in s|import subprocess,textwrap; s=subprocess.check_output(['git','show','HEAD:'+p],text=True); assert 'reconciliation' not in s|; s|d(new).rstrip('\\\\n')|textwrap.indent(d(new).rstrip('\\\\n'),'  ')|" $TMPDIR/dev/write.py; grep -n "indent(d\|subprocess" $TMPDIR/dev/write.py
python $TMPDIR/dev/write.py; git diff attempts | grep -c '^-[^-]'; python tools/entry.py check entries/xiao-2024; python tools/entry.py run entries/xiao-2024 --max-minutes 80
python - <<'E'
import yaml,subprocess
a=yaml.safe_load(subprocess.check_output(['git','show','HEAD:attempts/xiao-2024-02.yaml'],text=True)); b=yaml.safe_load(open('attempts/xiao-2024-02.yaml'))
print('blind part unchanged:', all(a[k]==b[k] for k in a if k!='findings') and b['findings'][:16]==a['findings'], len(b['findings']), [ (f['finding'],f['status'],f['now']) for f in b['reconciliation']['findings']], len(b['reconciliation']['outcomes']))
A={o['claim']:o['outcome'] for o in yaml.safe_load(open('attempts/xiao-2024-01.yaml'))['outcomes']}
print({o['claim'] for o in b['reconciliation']['outcomes']}=={o['claim'] for o in b['outcomes'] if A[o['claim']]!=o['outcome']}, all(A[o['claim']]==o['earlier'] for o in b['reconciliation']['outcomes']))
import json; print(sum(len(c.get('outputs',[])) for c in json.load(open('entries/xiao-2024/earlier_findings.ipynb'))['cells']))
E
git diff --stat | cat; git diff --quiet HEAD -- entries/xiao-2024/0*.ipynb claims && echo "blind notebooks and claims unchanged"; date -u
```

```
14:p='attempts/xiao-2024-02.yaml'; import subprocess,textwrap; s=subprocess.check_output(['git','show','HEAD:'+p],text=True); assert 'reconciliation' not in s
16:s=s.replace('\nverifications:','\n'+textwrap.indent(d(new).rstrip('\n'),'  ')+'\nverifications:')
0
0 error(s)
pass  01_claims.ipynb  (2690 s, reused)
pass  02_seeds.ipynb  (1012 s, reused)
pass  03_models.ipynb  (557 s, reused)
pass  earlier_findings.ipynb  (145 s, reused)
reused the executed copies of 2026-12-29 13:23 UTC: nothing the run reads has changed since (hash df4c6ef0a38c). Nothing was executed and no environment was built; --fresh runs it again.
blind part unchanged: True 21 [(1, 'still_present', 1), (2, 'still_present', 17), (3, 'still_present', 18), (4, 'still_present', 19), (5, 'still_present', 11), (6, 'still_present', 20), (7, 'still_present', 21)] 13
True True
0
 attempts/xiao-2024-02.yaml   | 197 +++++++++++++++++++++++++++++++++++++++++++
 entries/xiao-2024/README.md  |   2 +
 entries/xiao-2024/entry.yaml |   3 +
 3 files changed, 202 insertions(+)
blind notebooks and claims unchanged
Tue Dec 29 13:24:45 UTC 2026
[This command modified 1 file you've previously read: attempts/xiao-2024-02.yaml. Call Read before editing.]
```

**Agent**

The reconciliation block is written in `attempts/xiao-2024-02.yaml`, and the entry check gives 0 errors. All four notebooks passed in a clean 73-minute run. The blind attempt's outcomes, statements, notes, claims file and notebooks are unchanged, and nothing is committed.

## 1. Blindness

The author was blind (`blind: true`). All eight audit lines are harmless: protocol and README links, the author's own instructions quoted back, and the run's own address. A wider search of the author transcripts found nothing from `xiao-2024-01`.

## 2. Earlier findings

Both attempts used the same dataset version, and all seven earlier findings are still present. Five were not reported by the blind attempt. I checked those in `earlier_findings.ipynb` and added them with `found: on_prompt`, all rated minor.

| Earlier | Problem | Status | Now |
|---|---|---|---|
| 1 | No area, array or electrode for any unit | still present | 1 |
| 2 | Session names do not match the code's names | still present | 17, on prompt |
| 3 | Fixation positions up to thousands of dva | still present | 18, on prompt |
| 4 | Positions carry no unit, images are not in the files | still present | 19, on prompt |
| 5 | 9 CIT and 8 AIT monkeys in the code, 8 and 7 in the paper | still present | 11 |
| 6 | Raster rate stored as 0.001 | still present | 20, on prompt |
| 7 | No response in three sessions of monkey Re | still present | 21, on prompt |

- **Finding 2 is narrower than first stated.** Unit names settle 6 of the 20 sessions on days with several, so 14 depend on time order, not 19.
- **Finding 7 held up against a possible clock shift.** Re200911 has a return self-consistency of 0.145 at +5.4 s. It comes from pairs within one presentation, and with pairs from different presentations it is -0.003.

## 3. New findings

Findings 2 to 10 and 12 to 16 of `xiao-2024-02` are new.

## 4. Outcomes that differ

Thirteen claims differ. An earlier progress message of mine said 12, with 9 blocked; the correct counts are 13 and 10.

**Tested by both attempts (3).** The cause is `label` for each, with high confidence. The earlier attempt gave not reproduced and this one gave partially reproduced. I set `supports: partially_reproduced`, because the protocol uses that outcome when an effect holds only in part.

| Claim | What both attempts found |
|---|---|
| `areas-per-monkey` | Identical counts; four of six areas match the paper |
| `fig1g-fr-follows-presentation` | Same rates; the criterion holds only in V2 and PIT |
| `fig4c-no-integration` | The expected order holds in 23 to 30 of 30 windows earlier and 23 to 29 here; confidence intervals are all apart in at most 17 and 12 |

**Blocked earlier for time, tested now (10).** I gave no `cause` for these.

| Claim | Outcome now | `supports` |
|---|---|---|
| `fig2b-face-neurons` | partially reproduced | left out |
| `fig2b-fsi-correlated` | reproduced | left out |
| `fig2b-few-fsi-differ` | partially reproduced | partially reproduced |
| `fig2e-face-responses-follow-fixation` | reproduced | reproduced |
| `fig2e-face-adaptation` | reproduced | left out |
| `ed1-large-saccades` | reproduced | reproduced |
| `fig5ab-latency` | partially reproduced | partially reproduced |
| `fig5c-fixation-faster-than-image` | partially reproduced | partially reproduced |
| `fig5f-no-individual-face-prediction` | reproduced | reproduced |
| `fig5hi-no-individual-feature-prediction` | not reproduced | left out |

`supports` is left out where the outcome depends on a choice the paper or claims file leaves open.

## 5. Where the protocol did not fit

1. **No cause for running out of time.** None of the listed causes describes a claim blocked for time. I left `cause` out, as `millman-2020-02` did.
2. **"Tested by both attempts" is unclear for blocked claims.** Existing records list them, so I did too.
3. **Criteria without a partial case.** The three `label` differences all come from this. A rule for partial results in those criteria would remove them.
4. **The git route to the earlier entry failed.** The checkout has a single commit, so `git show` returns the new entry. I used `earlier-entry/`, whose notebook has no outputs, so the earlier numbers come from its record and reports.
5. **Adding one notebook forces a full re-run.** The new notebook takes 145 seconds, but the unchanged ones took another 71 minutes.

## End of run

49 turns, 87 minutes, $4.93 at API prices, result: success.
