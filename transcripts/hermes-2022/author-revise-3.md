# hermes-2022 · author-revise-3 · run 53164474909

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/hermes-2022/verifier-3-report.md; ls -R entries/hermes-2022 | head -80; ls transcripts/hermes-2022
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
3	Version: `pilot-21`. Record this version in the attempt's provenance.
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
[... 860 more lines not kept]
```

```
Fri Jan  1 16:30:50 UTC 2027
# Verifier report, round 3

One claim carries a `proposed` outcome in the attempt record: `fig2de-csf-maximum`. **I agree with the change to not_reproduced.**

| Claim id | Recorded now | Proposed outcome | Agree | My outcome if different | Reason |
|---|---|---|---|---|---|
| fig2de-csf-maximum | partially_reproduced (assumed) | not_reproduced | yes | – | The criterion needs both voxels to be local maxima by [SIGN] at about time zero, and it names no partial outcome. One of two voxels meets it under reading (b) and none under (a), with either filter (cell 17). |

## Checks behind the decision

**The numbers derive from the data (cells 12 and 17).**
- The two voxels come from the coordinates in the claims file. Their curves are computed from the raw scan.
- With the code's filter, the computed curves equal the authors' deposited ones (largest difference 0.000).
- Both voxels are reliable, with R2 of 73.2 and 82.7.

**The criterion is applied as written (cell 17).** The table uses the main filter, where 20% of the cycle is 0.244 s. The code's filter gives the same calls.

| Voxel | Type by [SIGN] | Time | (a) within 0.1 s | (b) within 20% of the cycle |
|---|---|---|---|---|
[... 54 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/hermes-2022-01.yaml; ls executed/hermes-2022 2>/dev/null; cat transcripts/hermes-2022/author-revise-2-report.md
```

```
<persisted-output>
Output too large (82.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/3011353b-2b86-492f-8211-4b5711eae4f8/tool-results/bbwzpc1xb.txt

Preview (first 2KB):
schema_version: 3
id: hermes-2022-01
datasets:
- archive: openneuro
  id: ds004213
  version: 1.0.1
  doi: 10.18112/openneuro.ds004213.v1.0.1
  relation: primary
paper: doi:10.1002/hbm.26128
date: 2027-01-01
entry: hermes-2022
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 32 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/hermes-2022/README.md entries/hermes-2022/entry.yaml; python - <<'E'
import json
nb=json.load(open('entries/hermes-2022/reproduce_hermes_2022.ipynb'))
import re
for i,c in enumerate(nb['cells']):
    s=''.join(c['source'])
    if re.search(r'fig2de|propos|assum|not reproduced|Result:',s,re.I) : print('=====',i,c['cell_type'],c['metadata'].get('tags'),c.get('id'));print(s if re.search('fig2de|propos',s,re.I) or i==len(nb['cells'])-1 else '\n'.join(l for l in s.split('\n') if re.search('assum',l,re.I)))
E
```

```
# Hermes, Wu, Kerr & Wandell (2022) from OpenNeuro ds004213

Tests the findings of [Hermes et al. (2022)](https://doi.org/10.1002/hbm.26128), "Measuring brain beats", on
[OpenNeuro ds004213](https://openneuro.org/datasets/ds004213/versions/1.0.1), snapshot 1.0.1. The dataset holds ten fast
fMRI scans of five people with pulse, breathing and ECG recordings, and averages of five resting-state scans. The average
response to a heartbeat is computed here from the raw scans.

| Claim | Outcome |
|---|---|
| Reliable voxels near vessels, CSF and some gray matter in every scan (`fig2a-reliable-voxels`) | Reproduced |
| Sinus voxels have a minimum near the PPG peak (`fig2bc-sinus-minimum`) | Reproduced |
| CSF voxels have a maximum near the PPG peak (`fig2de-csf-maximum`) | Partially reproduced, on an assumption; a change to not reproduced is proposed |
| Artery voxels have a minimum 0.1 to 0.2 s before that of the sinus; before the PPG peak, as the paper words it, 0.05 to 0.15 s (`fig2fgh-arteries-early-minimum`) | Reproduced, on an assumption (the sinus minimum as the reference) |
| Distant posterior gray matter has little pulsation (`fig2i-distant-gray-matter-small`) | Reproduced |
| Group map: sinus, ventricles, ACA, MCA above R2 30 (`fig2j-group-reliability-map`) | Reproduced |
| Anterior cingulate: minimum before the peak (`fig3d-anterior-cingulate-minimum`) | Reproduced |
| Sagittal sinus: minimum near the peak (`fig3d-sagittal-sinus-minimum`) | Reproduced |
| Lateral ventricles: maximum at the peak (`fig3d-ventricle-maximum`) | Partially reproduced, on an assumption |
| Region shapes alike in all subjects (`fig3d-shapes-consistent`) | Partially reproduced |
| Cingulate drop aligns with carotid flow rise (`fig3d-opposite-carotid-flow`) | Blocked: data missing |
[... 344 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -A45 'fig2de-csf-maximum' claims/hermes-2022.yaml | head -120; grep -rl "round: 3" attempts | head; grep -n "verifications\|round" -r docs/*.json schema* tools/*.py 2>/dev/null | head -30
```

```
122:- id: fig2de-csf-maximum
123-  statement: In subject 1, voxels in the subarachnoid space and the lateral ventricle have reliable responses
124-    with a local maximum at about the time of the PPG peak.
125-  source: Results, Regions with reliable cardiac aligned responses, paragraph 1; Figure 2d and 2e
126-  quote: voxels near CSF regions such as subarachnoid spaces and the lateral ventricle show reliable responses
127-    with a local maximum around the same time as the PPG peak
128-  depends_on:
129-  - fig2a-reliable-voxels
130-  criterion: 'As fig2bc-sinus-minimum, for the voxels subarachnoid (-1, -8, 21) and lateral ventricle
131-    (-1, 43, -22) of bb_subs_rois.m. Reproduced when both have R2 above 50 and are local maxima by
132-    [SIGN] at about time zero, under the same readings (a) within 0.1 s and (b) within 20% of the cycle.'
133-- id: fig2fgh-arteries-early-minimum
134-  statement: In subject 1, voxels close to the posterior cerebral, basilar and anterior cerebral arteries
135-    have reliable responses with a local minimum 0.1 to 0.2 s before the PPG peak.
136-  source: Results, Regions with reliable cardiac aligned responses, paragraph 1; Figure 2f to 2h
137-  quote: voxels close to the PCA, basilar artery, and ACA similarly show reliable responses with a local
138-    minimum 0.1–0.2 s earlier compared to the PPG peak
139-  depends_on:
140-  - fig2a-reliable-voxels
141-  expected:
[... 56 more lines not kept]
```

**Agent calls Bash**

```bash
cd attempts; sed -n 50,125p hermes-2022-01.yaml; echo -----; grep -n "proposed\|propos\|fig2de\|third round\|next round\|not reproduced" hermes-2022-01.yaml; echo; grep -n "^verifications" -A25 hermes-2022-01.yaml; grep -n "^- round\|^  round\|^- date\|verifier:\|^[a-z_]*:" hermes-2022-01.yaml; cd ..; sed -n 395,500p schemas/attempt.schema.json; git status --short
```

```
- The PPG filter is third-order (Methods, Cardiac cycle measurements using PPG). The order 10 that the
    code's buttord picks is a variant, with the same times.
- claim: fig2de-csf-maximum
  outcome: partially_reproduced
  notebook: reproduce_hermes_2022.ipynb
  output: claim:fig2de-csf-maximum
  notes: Subarachnoid voxel R2 73.2, local maximum at 0.20 s, inside reading (b) (0.244 s) and outside
    (a) (0.1 s). Lateral ventricle voxel R2 82.7; its highest point is at 0 s, but [SIGN] classes it a
    local minimum at 0.20 s, as its steepest fall (3.31% per 50 ms) is slightly larger than its steepest
    rise (3.21). One of two voxels meets the criterion, under reading (b). The paper names no rule for
    the measured curves of Figure 2; by the highest point alone the ventricle voxel would agree with it.
    With the heartbeats drawn again (1000 draws) the rule calls the ventricle voxel a maximum in 43% of
    draws under the claim's seed (426, 388, 418, 416 and 433 draws of 1000 over the five), while its highest
    point is at 0 s in at least 95% of them. The rule does not decide this voxel, and the failure depends
    on the rule. The deposited response at both voxels equals the one computed here. Taken strictly, one
    voxel of two meets the criterion under (b) and none under (a), which would be not reproduced. Both
    voxels meet it together in 36.7% of the draws under (b) and 18.5% under (a). A change to not reproduced
    is proposed.
  deviations:
  - The PPG filter is third-order (Methods, Cardiac cycle measurements using PPG). The order 10 that the
[... 227 more lines not kept]
```

**Agent calls Bash**

```bash
ls questions/hermes-2022.yaml && grep -n "fig2de\|propos" -B2 -A12 questions/hermes-2022.yaml; grep -n "fig2de\|partial" -i entries/hermes-2022/brainbeat.py; python - <<'E'
import json
nb=json.load(open('entries/hermes-2022/reproduce_hermes_2022.ipynb'))
for i in (5,11,15,24,39):
    print('==',i,''.join(nb['cells'][i]['source']))
for i,c in enumerate(nb['cells']):
    s=''.join(c['source'])
    if 'undecided' in s or 'Figure 2' in s and i>18 : print('##',i,s[:1500])
E
```

```
questions/hermes-2022.yaml
== 5 The TR (0.25 s), the 50 ms slice times, the matrix and the 40 slices are as the Methods say. Two scans
(subjects 1 and 2, session 1) have 879 volumes and the others the stated 878. The PPG `StartTime` of each
JSON equals the time recorded before the scan when the recording is taken to end with the scan, as the
code assumes. Ages (24 to 63) and sexes (two male) match the paper, and so do those of the five resting-state
subjects (30 to 60, three male). No recording is stored twice.
== 11 **Result: reproduced.** Each of the six scans has voxels with R2 above 50 in the veins, in the ventricles and other CSF, and
in gray matter of zone 1: 30 to 79%, 14 to 51% and 17 to 34% of each region. In all gray matter it is 8 to 19% and in
white matter 3 to 8%. With each beat moved at random, 0 to 55 voxels of the whole volume pass, against 4213 to 9389 as
recorded, under all five seeds. The code's filter gives the same outcome.
== 15 **Result: reproduced.** Both voxels have R2 above 50 (98.8 and 94.8) and are local minima 0.05 s after the PPG peak, inside
both readings of "around the same time".
== 24 **Result: reproduced.** The posterior gray matter voxel has R2 0 and an amplitude of 0.55%, a quarter of the smallest of the
other seven voxels (2.21%).
== 39 **Result: partially reproduced, resting on an assumption.** In the main analysis the mean curve is a local maximum at -0.106 cycles. That passes reading (b), 20% of
the cycle, and misses reading (a), 0.1 cycle, by less than one sample. The highest point is before the peak in every version
(-0.106 to -0.059), in contrast with the blood vessels, which are lowest near there. But the type of extremum hangs on a near tie of the steepest rise (0.037) and
fall (0.036): with the code's filter or on the true axis the rule calls the same curve a local minimum. Heartbeats drawn again give a maximum in 60% of draws with the
main filter and 49% with the code's, so the rule does not decide this curve, while th
[... 34 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 752,777p attempts/hermes-2022-01.yaml; sed -n 1096,1135p attempts/hermes-2022-01.yaml; tail -25 attempts/hermes-2022-01.yaml; grep -c . attempts/hermes-2022-01.yaml; ls -la scripts | head; python - <<'E'
import json
raw=open('entries/hermes-2022/reproduce_hermes_2022.ipynb').read()
nb=json.loads(raw)
for ind in (1,2):
  for ea in (True,False):
    for nl in ('','\n'):
      if json.dumps(nb,indent=ind,ensure_ascii=ea)+nl==raw: print('roundtrip',ind,ea,repr(nl))
for i,c in enumerate(nb['cells']):
    if c['cell_type']=='code':
        s=''.join(c['source'])
        if 'def boot_line' in s: print(i,s)
E
```

```
statement: Question for the authors. What are the values of the carotid flow curve in Figure 3d, and
    how was it placed in time against the PPG peak? Blocks fig3d-opposite-carotid-flow.
- kind: methods_unavailable
  about: paper
  statement: Question for the authors. Which voxels or regions give the separations of about 20% of the
    cardiac cycle in Figure 6 and about 200 ms in Figure 7c, and how were arteries, veins and cisterns
    identified? Region medians give 3 to 12% here. Affects fig6a-artery-vein-separation, fig6b-csf-separation
    and fig7c-arteries-200ms-earlier.
- kind: methods_unavailable
  about: paper
  statement: Question for the authors. Is time zero in Figure 6 meant to be the PPG peak exactly, given
    the axis of the code, and was a rule used to call the measured curves of Figures 2, 3 and 9 local
    minima or maxima? The Discussion describes a minimum as a rapid decline followed by a slow increase
    and a maximum as the opposite, which does not settle a near tie of the two slopes. Affects fig2de-csf-maximum,
    fig3d-ventricle-maximum, fig9a-resting-insula-minimum, fig6a-arterial-minima-earlier and fig6b-ventricle-maxima-earlier.
- kind: methods_unavailable
  about: paper
  statement: Question for the authors. Which T1 and T2* values were used in the signal equation, and was
    sensitivity taken relative to the signal or as an absolute change? The two give different answers
    for blood and CSF. Affects signal-equation-t1-sensitivity.
[... 141 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/edit.py <<'E'
import json,re
def sub(s,a,b):
    assert s.count(a)==1,(s.count(a),a[:80]); return s.replace(a,b)
p='entries/hermes-2022/reproduce_hermes_2022.ipynb'
nb=json.load(open(p))
def setc(i,s): nb['cells'][i]['source']=s.splitlines(True)
s=''.join(nb['cells'][18]['source'])
s=sub(s,'**Result: partially reproduced, resting on an assumption. A change to not reproduced is proposed.** Both','**Result: not reproduced.** The criterion asks for both voxels to be local maxima at about time zero and names no partial outcome. It is met by one voxel of two under reading (b) and by none\nunder (a), with either filter. Both')
s=sub(s,'The paper names no rule for Figure 2. Its Discussion','The paper names no computable rule for Figure 2. Its Discussion')
i=s.index('**Proposed change.**')
s=s[:i]+'''**How firm this is.** When the heartbeats are drawn again under the claim's own seed, both voxels meet the criterion together in 37% of the draws under (b) and 18 to 19% under (a). These two shares were not computed
for the other seeds and may move by a few points. The failure is the more common result of the criterion, and not a certain one. Under (b) it rests on the near tie in the ventricle voxel. Under (a) it does not depend on
that voxel, as the subarachnoid maximum at 0.20 s is outside 0.1 s. The ventricle voxel does peak where the paper says, so the outcome means that the criterion is not met, and does not show that the paper's description of this voxel is wrong.'''
setc(18,s)
s=''.join(nb['cells'][153]['source'])
s=sub(s,'30 are reproduced, 8 partially reproduced, 1 not reproduced and 2 blocked','30 are reproduced, 7 partially reproduced, 2 not reproduced and 2 blocked')
s=sub(s,'Partially reproduced (rests on an assumption; a change to not reproduced is proposed)','Not reproduced')
setc(153,s)
raw=open(p).read()
ea=json.dumps(json.loads(raw),indent=1,ensure_ascii=True)+'\n'==raw
open(p,'w').write(json.dumps(nb,indent=1,ensure_ascii=ea)+'\n')
p='entries/hermes-2022/README.md'; s=open(p).read()
s=sub(s,'Partially reproduced, on an assumption; a change to not reproduced is proposed','Not reproduced'); open(p,'w').write(s)

p='attempts/hermes-2022-01.yaml'; s=open(p).read()
a=s.index('- claim: fig2de-csf-maximum\n  outcome:'); b=s.index('- claim: fig2fgh-arteries-early-minimum\n  outcome:')
c=s[a:b]
c=sub(c,'outcome: partially_reproduced\n  notebook','outcome: not_reproduced\n  notebook')
c=c[:c.index('  - Assumed, that a voxel')]
i=c.index('The deposited response at both'); j=c.index('  deviations:')
c=c[:i]+'''The deposited response at both voxels equals the one computed here.
    The criterion asks for both voxels and names no partial outcome. One of two meets it under (b) and
    none under (a), with either filter. Both voxels meet it together in 36.7% of the draws under (b) and
    18.5% under (a), under the claim's own seed only; these joint shares were not computed for the other
    seeds. The failure under (a) does not depend on the type of the ventricle voxel, as the subarachnoid
    maximum at 0.20 s is outside 0.1 s. The outcome means that the criterion is not met; it does not show
    that the paper's description of the ventricle voxel is wrong.
'''+c[j:]
c=sub(c,'The paper names no rule for\n    the measured','The paper names no computable\n    rule for the measured')
s=s[:a]+c+s[b:]
s=s.rstrip('\n')+'''
- date: '2027-01-01'
  kind: agent
  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
  reviewed: The one change of outcome proposed after round 2, for fig2de-csf-maximum, and the analysis
    behind it. Nothing else was reviewed. Its report is transcripts/hermes-2022/verifier-3-report.md.
    The cell numbers in its reason are those of the executed notebook of the second revision.
  results:
  - claim: fig2de-csf-maximum
    agrees: true
    outcome: not_reproduced
    reason: The criterion needs both voxels to be local maxima by [SIGN] at about time zero, and it names
      no partial outcome. One of two voxels meets it under reading (b) and none under (a), with either
      filter (cell 17). The failure under (b) rests on a near tie. The ventricle voxel does peak where
      the paper says. The outcome means that the criterion is not met. It does not show that the paper's
      description of this voxel is wrong. The failure under (a) does not depend on the ventricle voxel's
      type.
    response: The outcome is changed from partially_reproduced to not_reproduced, and the assumption behind
      the partial outcome is removed. The notes and the conclusion keep the points on how firm the outcome
      is. They now say that the joint shares (36.7% and 18.5%) come from the claim's own seed only, and
      that the paper names no computable rule for Figure 2. The joint shares were not computed for the
      other four seeds.
'''
open(p,'w').write(s)
E
python $TMPDIR/edit.py && git diff; date -u; python tools/entry.py all entries/hermes-2022 2>&1 | tail -30; date -u
```

```
diff --git a/attempts/hermes-2022-01.yaml b/attempts/hermes-2022-01.yaml
index 6869d3e9..4ca630e4 100644
--- a/attempts/hermes-2022-01.yaml
+++ b/attempts/hermes-2022-01.yaml
@@ -50,39 +50,27 @@ outcomes:
   - The PPG filter is third-order (Methods, Cardiac cycle measurements using PPG). The order 10 that the
     code's buttord picks is a variant, with the same times.
 - claim: fig2de-csf-maximum
-  outcome: partially_reproduced
+  outcome: not_reproduced
   notebook: reproduce_hermes_2022.ipynb
   output: claim:fig2de-csf-maximum
   notes: Subarachnoid voxel R2 73.2, local maximum at 0.20 s, inside reading (b) (0.244 s) and outside
     (a) (0.1 s). Lateral ventricle voxel R2 82.7; its highest point is at 0 s, but [SIGN] classes it a
     local minimum at 0.20 s, as its steepest fall (3.31% per 50 ms) is slightly larger than its steepest
-    rise (3.21). One of two voxels meets the criterion, under reading (b). The paper names no rule for
-    the measured curves of Figure 2; by the highest point alone the ventricle voxel would agree with it.
+    rise (3.21). One of two voxels meets the criterion, under reading (b). The paper names no computable
+    rule for the measured curves of Figure 2; by the highest point alone the ventricle voxel would agree with it.
     With the heartbeats drawn again (1000 draws) the rule calls the ventricle voxel a maximum in 43% of
[... 120 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json
nb=json.load(open('executed/hermes-2022/reproduce_hermes_2022.ipynb'))
print('errors',sum(o['output_type']=='error' for c in nb['cells'] if c['cell_type']=='code' for o in c['outputs']))
for o in nb['cells'][17]['outputs']: print(''.join(o.get('text',[])))
E
```

```
errors 0
main:
                       R2     type  time (s)  steepest fall  steepest rise  lowest at  highest at  amplitude (%)
voxel                                                                                                           
Subarachnoid       73.183  maximum       0.2         -0.629          1.406      -0.15         0.2          2.806
Lateral ventricle  82.690  minimum       0.2         -3.307          3.207       0.20         0.0          6.805
  local maximum by the rule: [True, False] ; (a) time within 0.1 s: [False, False] ; (b) within 20% of the cycle: [True, True] 

code's filter:
                       R2     type  time (s)  steepest fall  steepest rise  lowest at  highest at  amplitude (%)
voxel                                                                                                           
Subarachnoid       73.114  maximum       0.2         -0.613          1.406      -0.15         0.2          2.818
Lateral ventricle  82.220  minimum       0.2         -3.288          3.207       0.20         0.0          6.746
  local maximum by the rule: [True, False] ; (a) time within 0.1 s: [False, False] ; (b) within 20% of the cycle: [True, True] 

Does the type depend on which heartbeats were averaged? Heartbeats drawn again with replacement:

  Subarachnoid       main         called a maximum in 88.5% of 1000 draws (draws under each of five seeds: 885, 896, 892, 890, 908); highest point, 95% of draws, 0.10 to 0.30 s; lowest -0.35 to -0.15

  Lateral ventricle  main         called a maximum in 42.6% of 1000 draws (draws under each of five seeds: 426, 388, 418, 416, 433); highest point, 95% of draws, 0.00 to 0.00 s; lowest 0.20 to 0.20
[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
ls tools | grep -i "valid\|check\|entry\|lint"; python tools/entry.py --help | head -30; grep -n "run:.*tools\|python tools" .github/workflows/*.yml | grep -i "valid\|check" | head; git status --short entries attempts transcripts questions claims
```

**Agent calls Bash**

```bash
python - <<'E'
import yaml,collections
a=yaml.safe_load(open('attempts/hermes-2022-01.yaml'))
print(collections.Counter(o['outcome'] for o in a['outcomes']), [o['claim'] for o in a['outcomes'] if 'proposed' in o])
print([len(v['results']) for v in a['verifications']])
E
git diff | grep '^+' | grep -n -i "—\|–\|rather"
```

```
claims_check.py
entry.py
run_entry.py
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
[... 23 more lines not kept]
```

```
Counter({'reproduced': 30, 'partially_reproduced': 7, 'not_reproduced': 2, 'blocked': 2}) []
[41, 41, 1]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/e2.py <<'E'
def sub(p,prs):
    s=open(p).read()
    for a,b in prs:
        assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
    open(p,'w').write(s)
sub('entries/hermes-2022/reproduce_hermes_2022.ipynb',[
 ('which does not settle a near tie, so the failure depends on the rule.\\n','which does not settle a near tie, so the failure under (b) depends on the rule.\\n'),
 ('in 37% of the draws under (b) and 18 to 19% under (a). These two shares','in 37 to 38% of the draws under (b) and 18 to 19% under (a), over the two filters. These shares')])
sub('attempts/hermes-2022-01.yaml',[
 ('and the failure depends\n    on the rule. The deposited response at both voxels equals the one computed here.\n','and the failure\n    under (b) depends on the rule. The deposited response at both voxels equals the one computed here.\n')])
E
python $TMPDIR/e2.py && python tools/entry.py all entries/hermes-2022 2>&1 | tail -5
python - <<'E'
import json
nb=json.load(open('executed/hermes-2022/reproduce_hermes_2022.ipynb'))
print('errors',sum(o['output_type']=='error' for c in nb['cells'] if c['cell_type']=='code' for o in c['outputs']))
print(''.join(nb['cells'][18]['source']))
print([l for o in nb['cells'][17]['outputs'] for l in ''.join(o.get('text',[])).split('\n') if 'both meet' in l])
E
git status --short entries attempts transcripts questions claims; date -u
```

```
Installed kernelspec registry-hermes-2022 in executed/hermes-2022/.venv/share/jupyter/kernels/registry-hermes-2022
0 error(s)
pass  reproduce_hermes_2022.ipynb  (379 s)
errors 0
**Result: not reproduced.** The criterion asks for both voxels to be local maxima at about time zero and names no partial outcome. It is met by one voxel of two under reading (b) and by none
under (a), with either filter. Both voxels are reliable (R2 73.2 and 82.7). The subarachnoid voxel is a local maximum at
0.20 s, which passes reading (b), 20% of the cycle (0.244 s), and not reading (a), 0.1 s. The lateral ventricle voxel has its highest point
at the PPG peak (0 s), as the paper says, and the response the authors deposited is the same. The rule of the criterion calls it a local minimum, because its steepest fall
(3.31) is slightly larger than its steepest rise (3.21). That call is not stable: when the heartbeats are drawn again, the rule says maximum in 43% of draws (39 to 43% over five
seeds), while the highest point is at 0 s in at least 95% of them. The rule therefore cannot tell the type of this voxel. The paper names no computable rule for Figure 2. Its Discussion describes a minimum as "a rapid decline when the cardiac pulse arrives, followed by a slow increase"
and a maximum as the opposite, which does not settle a near tie, so the failure under (b) depends on the rule.

**How firm this is.** When the heartbeats are drawn again under the claim's own seed, both voxels meet the criterion together in 37 to 38% of the draws under (b) and 18 to 19% under (a), over the two filters. These shares were not computed
for the other seeds and may move by a few points. The failure is the more common result of the criterion, and not a certain one. Under (b) it rests on the near tie in the ventricle voxel. Under (a) it does not depend on
that voxel, as the subarachnoid maximum at 0.20 s is outside 0.1 s. The ventricle voxel does peak where the paper says, so the outcome means that the criterion i
[... 5 more lines not kept]
```

**Agent**

Round 3 is applied. The one proposed change was accepted, and no proposals are left standing.

**Outcome changed**
- `fig2de-csf-maximum` goes from partially reproduced to **not reproduced**; the verifier agreed.
  - **Why:** the criterion needs both CSF voxels of subject 1 to be local maxima at about the time of the PPG peak. One of the two meets it within 20% of the heartbeat cycle, and neither does within 0.1 s. This holds with either pulse filter.
  - **Removed:** the `proposed` block, the `assumed` mark and the assumption behind the partial outcome.

**How firm it is** (kept in the record notes and the notebook conclusion)
- Under the 20% reading, the failure rests on a near tie in the ventricle voxel, which does peak where the paper says. The outcome means the criterion is not met, not that the paper's description of that voxel is wrong.
- Under the 0.1 s reading, the failure does not depend on that voxel.

**Totals for the 41 claims:** 30 reproduced, 7 partially reproduced, 2 not reproduced and 2 blocked. No other outcome changed.

**Text updated**
- The notebook conclusion and summary, the README row and the attempt notes now match the new outcome.
- Both of the verifier's small wording points are in: the joint shares come from the claim's own seed only, and the paper names no *computable* rule for Figure 2.
- Round 3 is recorded under `verifications` with its one result.

`python tools/entry.py all entries/hermes-2022` passed with 0 errors on the final version (379 s), and the executed numbers match the revised conclusion. Nothing was committed or pushed.

## End of run

14 turns, 14 minutes, $0.78 at API prices, result: success.
