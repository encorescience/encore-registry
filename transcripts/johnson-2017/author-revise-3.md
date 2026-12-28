# johnson-2017 · author-revise-3 · run 48028301149

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/johnson-2017/verifier-3-report.md; ls entries/johnson-2017; grep -n "step 6\|^## \|^### " docs/protocol.md | head -60
```

```
Tue Dec  8 09:29:43 UTC 2026
# Verifier report, round 3: Johnson et al. 2017 on CRCNS pfc-5 (attempt johnson-2017-01)

The claims file has 22 claims and the attempt record has 22 outcomes. Only one outcome has a `proposed` entry: accuracy-no-hemifield-condition-effect. I agree with the proposed change.

| claim id | proposed outcome | agree | my outcome if different | reason |
|---|---|---|---|---|
| accuracy-no-hemifield-condition-effect | reproduced (from not_reproduced) | yes | — | See below. The deciding evidence is in cell 30; the conclusion is in cell 31. |

### Reason

**The numbers come from the data.** Cell 30 fits the third Table S3 model to all 204 subject × hemifield × condition cells (built in cells 10 and 24). The model has hemifield, condition and their interaction as numeric predictors and a random intercept per subject. The residual degrees of freedom are 200, which matches Table S3.

With the data's codes (hemifield 1/2, condition 1 to 3), cell 30 prints:
- **Linear model:** hemifield F = 0.01, p = 0.915; condition F(1,200) = 0.27, p = 0.602; interaction F = 0.13, p = 0.715.
- **Binomial logit model:** hemifield F = 0.11, p = 0.743; condition F = 2.32, p = 0.129; interaction F = 0.62, p = 0.432. The fit converged, with largest gradient 6.1e-06.

These are exactly the values in the proposal, the notes and cell 31.

**The criterion is applied as written.** The claim is reproduced when all three effects have p > 0.05 in "the paper's test", using the model readings of accuracy-patients-impaired. That passes under both reading (a) linear and reading (b) binomial. Condition enters as one number, as the criterion's reading of the degrees of freedom requires. The recorded outcome rested on centred predictors, which replace that test rather than fill a gap in it. Changing to the paper's test therefore corrects how the criterion was applied.
[... 47 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 433,535p docs/protocol.md; sed -n 627,700p docs/protocol.md
```

```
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
  result, not the method:
  - `reproduced`: the result matches the claim.
  - `partially_reproduced`: the effect is present but weaker, or holds only in
    part.
[... 104 more lines not kept]
```

**Agent calls Bash**

```bash
ls attempts | grep johnson; grep -n "accuracy-no-hemifield-condition-effect" -A40 attempts/johnson-2017-01.yaml | head -80; grep -n "^verifications" -A5 attempts/johnson-2017-01.yaml; grep -n "round: 2" -B2 -A30 attempts/johnson-2017-01.yaml | head -60
```

```
johnson-2017-01.yaml
johnson-2018-01.yaml
johnson-2019-01.yaml
143:- claim: accuracy-no-hemifield-condition-effect
144-  outcome: not_reproduced
145-  notebook: reproduce_johnson_2017.ipynb
146:  output: claim:accuracy-no-hemifield-condition-effect
147-  notes: 'With the hemifield and condition main effects (predictors centred), condition differs: linear
148-    F(1,200) = 7.55, p = 0.007; binomial logit F = 50.46, p < 0.001; with condition as a factor the spatial
149-    condition differs from identity (F = 12.64, p < 0.001). Subject mean accuracy is 0.879, 0.956 and
150-    0.922 in the identity, spatial and temporal conditions. Hemifield (p = 0.540 linear, 0.252 binomial)
151-    and the interaction (p = 0.715, 0.427) do not differ. With raw codes, which test each effect where
152-    the other code is 0, the linear model gives every p > 0.05 (hemifield 0/1: hemifield 0.915, condition
153-    0.094, interaction 0.715; hemifield 1/2: condition 0.602), as does the binomial model with hemifield
154-    1/2 (condition 0.129), as Table S3 does; the binomial model with hemifield 0/1 gives condition p <
155-    0.001. Coding B: condition p = 0.022 (0/1) and 0.007 (centred); coding S1: 0.004 and 0.006. Full model,
156-    linear, 0/1: condition p = 0.038. On the paper''s test with the data''s codes (hemifield 1/2, condition
157-    1 to 3), as the criterion names it, every p > 0.05 under both model readings: linear hemifield p =
158-    0.915, condition F(1,200) = 0.27, p = 0.602, interaction p = 0.715; binomial logit hemifield F = 0.11,
159-    p = 0.743, condition F = 2.32, p = 0.129, interaction F = 0.62, p = 0.432 (Table S3 0.46, 1.74, 0.39).
[... 69 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 625,2000p attempts/johnson-2017-01.yaml | grep -n "^- date\|round\|reviewed:\|^  results\|^  - claim" | head -80; wc -l attempts/johnson-2017-01.yaml
```

```
2:- date: '2026-11-09'
5:  reviewed: 'Round 1: the first executed notebook with the conclusion cells and the summary removed, the
8:  results:
9:  - claim: cohort-and-trials
16:  - claim: demographics-matched
23:  - claim: patient-factors-no-effect
29:  - claim: table-s1-patient-accuracy
40:  - claim: accuracy-patients-impaired
50:  - claim: patients-above-chance
56:  - claim: accuracy-no-hemifield-condition-effect
73:  - claim: erp-lesioned-maintenance
89:  - claim: erp-processing-interaction
95:  - claim: erp-intact-none
101:  - claim: baseline-spectral-interaction
107:  - claim: baseline-no-group-effect
113:  - claim: power-anterior-theta-controls
130:  - claim: power-posterior-alphabeta
138:  - claim: power-lowtheta-interaction
153:  - claim: power-no-group-main-effect
160:  - claim: psi-deltatheta-bottomup-encoding
[... 35 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 854,925p attempts/johnson-2017-01.yaml; sed -n 1060,1076p attempts/johnson-2017-01.yaml
```

```
- date: '2026-12-08'
  kind: agent
  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
  reviewed: 'Round 2: the full executed notebook of the first revision with its conclusions and summary,
    the helper module, the claims file and the attempt record, with the paper''s full text and its round-1
    report.'
  results:
  - claim: cohort-and-trials
    agrees: true
    outcome: reproduced
    reason: Agrees with the outcome; the conclusion matches its cell (cell 13).
    response: No change.
  - claim: demographics-matched
    agrees: true
    outcome: reproduced
    reason: Agrees with the outcome; the conclusion matches its cell (cell 16).
    response: No change.
  - claim: patient-factors-no-effect
    agrees: true
    outcome: reproduced
[... 69 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "^[a-z_]*:" attempts/johnson-2017-01.yaml; grep -n -i "proposed\|not_reproduced\|not reproduced\|hemifield-condition\|failure to reproduce\|rests on none" entries/johnson-2017/README.md attempts/johnson-2017-01.yaml | grep -v "^attempts.*outcome:"
```

```
1:schema_version: 3
2:id: johnson-2017-01
3:datasets:
9:paper: doi:10.1016/j.cub.2017.05.046
10:date: '2026-11-09'
11:entry: johnson-2017
12:provenance:
23:inputs:
28:outcomes:
538:findings:
625:verifications:
entries/johnson-2017/README.md:7:A failure to reproduce here may be a failure of this attempt, not of the paper: see the
attempts/johnson-2017-01.yaml:143:- claim: accuracy-no-hemifield-condition-effect
attempts/johnson-2017-01.yaml:146:  output: claim:accuracy-no-hemifield-condition-effect
attempts/johnson-2017-01.yaml:160:    The outcome stays as verified in round 2; a change to reproduced is proposed.'
attempts/johnson-2017-01.yaml:172:  proposed:
attempts/johnson-2017-01.yaml:181:      claim accuracy-no-hemifield-condition-effect.
attempts/johnson-2017-01.yaml:680:  - claim: accuracy-no-hemifield-condition-effect
attempts/johnson-2017-01.yaml:693:      not_reproduced, resting on the assumption of main effects with the binomial reading adopted for
attempts/johnson-2017-01.yaml:850:    response: Outcome changed from not_reproduced to reproduced, on readings a and b (32 tests, none significant),
[... 4 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/johnson-2017/README.md; grep -n "centred\|kind: other" -B2 -A8 attempts/johnson-2017-01.yaml | sed -n 1,200p | grep -n "findings\|kind\|centred" | head; sed -n 538,560p attempts/johnson-2017-01.yaml
```

```
# Johnson et al. (2017) on CRCNS pfc-5

Tests the claims in `claims/johnson-2017.yaml` on CRCNS data set pfc-5 (doi:10.6080/K0ZC811B),
streamed from the public bucket `crcnsarchive`. The notebook `reproduce_johnson_2017.ipynb`
streams each subject's archive once, reduces it with `frontoparietal.py` and runs every test.

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.
3:119:    0.03) and F = 11.68, p = 0.001 with centred predictors.
15:147:  notes: 'With the hemifield and condition main effects (predictors centred), condition differs: linear
23:155:    0.001. Coding B: condition p = 0.022 (0/1) and 0.007 (centred); coding S1: 0.004 and 0.006. Full model,
33:165:    centred predictors are adopted, with the binomial logit model that reproduced claim accuracy-patients-impaired;
45:178:      F values closest to Table S3 (1.74 and 0.39). The recorded outcome rested on centred predictors, which
46:179:      replace the criterion's test instead of filling a gap in it, as the round-2 verifier found. The centred
58:594:- kind: other
64:600:- kind: other
76:618:- kind: other
79:621:    factor. With centred predictors condition differs (linear F(1,200) = 7.55, p = 0.007; binomial logit
findings:
- kind: format_error
[... 21 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 612,624p attempts/johnson-2017-01.yaml; cd entries/johnson-2017; python - <<'E'
import json
nb=json.load(open('reproduce_johnson_2017.ipynb'))
for i,c in enumerate(nb['cells']):
    s=''.join(c['source'])
    if c['cell_type']=='markdown' and ('hemifield-condition' in s or 'Summary' in s[:200] or 'proposed' in s or 'rests on none' in s):
        print('=====',i); print(s)
E
```

```
- kind: code_mismatch
  statement: 'psianalysis_ver_0_60.m, the PSI code deposited at publication, has no loop over time: cs
    = squeeze(csd(r,:,:,:)) indexes a five-dimensional array with four subscripts, so cs(:,:,fi) for fi
    = 1:nfidx takes every frequency at the first time point only, and psi_compute_ver_0_60.m calls it
    as psianalysis(pretrial,1) though it takes one argument. It cannot produce the PSI time courses of
    Figures 3 and 4; the 0.61 update (May 2018) adds the loop.'
- kind: other
  statement: The paper's accuracy model (fitglme with numeric hemifield and condition codes and their interaction,
    Table S3) tests each main effect where the other code is 0, not as a difference averaged over the other
    factor. With centred predictors condition differs (linear F(1,200) = 7.55, p = 0.007; binomial logit
    F = 50.46, p < 0.001); subject mean accuracy is 0.879, 0.956 and 0.922 in the identity, spatial and
    temporal conditions, where the paper reports no difference between conditions.

===== 0
# Reproducing Johnson et al. (2017) on CRCNS pfc-5

**Paper.** Johnson, Dewar, Solbakk, Endestad, Meling & Knight (2017), "Bidirectional
Frontoparietal Oscillatory Systems Support Working Memory", Current Biology 27, 1829-1835,
doi:10.1016/j.cub.2017.05.046. The claims file (`claims/johnson-2017.yaml`) was written from the
version of record with its supplemental information; it decides what is tested.
[... 128 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json
p='reproduce_johnson_2017.ipynb'
nb=json.load(open(p))
c=nb['cells']
s31=''.join(c[31]['source'])
old_head=s31.split('\n\n')[0]
new_head=("**Result: reproduced (changed from not reproduced after the third verification round).** The criterion judges the claim on the paper's test, the fitglme model of Table S3 (third model), in which hemifield and condition enter as numbers (condition has one degree of freedom). The test is run on the data's raw codes: hemifield 1/2 (`data_derived.mat`'s 1 intact, 2 lesioned) and condition 1 to 3. On those codes every effect has p > 0.05 under both model readings of claim accuracy-patients-impaired: linear hemifield p = 0.915, condition F(1,200) = 0.27, p = 0.602, interaction p = 0.715; binomial logit hemifield F = 0.11, p = 0.743, condition F = 2.32, p = 0.129, interaction F = 0.62, p = 0.432 (Table S3: 0.46, 1.74 and 0.39). "
"The outcome rests on an assumption: the paper does not say which codes it gave fitglme, and a test on raw codes depends on them. The data's own codes are adopted, as they are the data's and their binomial F values are the closest to Table S3. With hemifield coded 0/1 the linear model also passes (condition p = 0.094) and the binomial model does not (condition F = 20.71, p < 0.001). "
"With condition as a three-level factor (reading c of claim accuracy-patients-impaired, run only with hemifield 0/1) the spatial condition differs from identity (F(1,198) = 12.64, p < 0.001); the claims file's degrees of freedom (200) rule that reading out as the paper's test, but the criterion does not say whether a claim of absence must pass under every reading. The outcome recorded in round 1 tested main effects with centred predictors, which replaces the criterion's test; the third verification round agreed with the change to reproduced.")
assert s31.startswith(old_head)
s31=new_head+s31[len(old_head):]
c[31]['source']=s31.splitlines(True)
s86=''.join(c[86]['source'])
o1="| accuracy-no-hemifield-condition-effect | not reproduced (proposed: reproduced, on the paper's test with the data's codes) | yes (main effects, centred predictors; the proposed outcome rests on none) |"
n1="| accuracy-no-hemifield-condition-effect | reproduced | yes (fitglme given the data's raw codes, hemifield 1/2) |"
o2="main effects with centred predictors for the accuracy\nmodel in the verified outcome (this revision proposes the paper's raw-coded test instead, as the\ncriterion names it);"
n2="the data's raw codes (hemifield 1/2, condition 1 to 3) for the paper's\naccuracy model, which the paper does not state and on which its result depends;"
for o,n in [(o1,n1),(o2,n2)]:
    assert o in s86,o; s86=s86.replace(o,n)
c[86]['source']=s86.splitlines(True)
json.dump(nb,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write('\n')
E
git diff --stat .
```

```
entries/johnson-2017/reproduce_johnson_2017.ipynb | 9 ++++-----
 1 file changed, 4 insertions(+), 5 deletions(-)
```

**Agent**

Now the attempt record.

**Agent calls Bash**

```bash
cd ../.. && python - <<'E'
p='attempts/johnson-2017-01.yaml'
t=open(p).read()
a=t.index('- claim: accuracy-no-hemifield-condition-effect\n  outcome: not_reproduced')
b=t.index('- claim: erp-lesioned-maintenance\n  outcome')
new='''- claim: accuracy-no-hemifield-condition-effect
  outcome: reproduced
  notebook: reproduce_johnson_2017.ipynb
  output: claim:accuracy-no-hemifield-condition-effect
  notes: 'On the paper''s test with the data''s codes (hemifield 1/2, condition 1 to 3), as the criterion
    names it, every p > 0.05 under both model readings: linear hemifield p = 0.915, condition F(1,200)
    = 0.27, p = 0.602, interaction p = 0.715; binomial logit hemifield F = 0.11, p = 0.743, condition F
    = 2.32, p = 0.129, interaction F = 0.62, p = 0.432 (Table S3 0.46, 1.74, 0.39). With hemifield 0/1
    the linear model passes (condition p = 0.094) and the binomial model does not (condition F = 20.71,
    p < 0.001). With condition as a factor (hemifield 0/1) the spatial condition differs from identity
    (F(1,198) = 12.64, p < 0.001). With centred predictors, which test main effects, condition differs:
    linear F(1,200) = 7.55, p = 0.007; binomial logit F = 50.46, p < 0.001; hemifield (p = 0.540 linear,
    0.252 binomial) and the interaction (p = 0.715, 0.427) do not. Subject mean accuracy is 0.879, 0.956
    and 0.922 in the identity, spatial and temporal conditions. Coding B: condition p = 0.022 (0/1) and
    0.007 (centred); coding S1: 0.004 and 0.006. Full model, linear: condition p = 0.038 (0/1) and 0.183
    (1/2). Changed from not_reproduced after the third verification round.'
  deviations:
  - Assumption, codes. fitglme is given the data's raw codes (hemifield 1/2 as data_derived.mat stores
    it, condition 1 to 3), as the criterion's test has numeric predictors and condition with one degree
    of freedom, but the paper does not say which codes it passed. A test on raw codes depends on them;
    these are adopted because they are the data's own and their binomial F values are the closest to
    Table S3. With hemifield 0/1 the binomial reading fails (condition p < 0.001); centred predictors,
    condition as a factor and codings B and S1 are shown and also find a condition effect.
  - The analysis runs in Python, not MATLAB and FieldTrip (release 20151205); mtmconvol, mtmfft, the FIR
    low-pass, the cluster test (maxsum, minnbchan 2, correcttail prob) and the models are reimplemented
    from FieldTrip's code at commit b3909bfecc5273652756ed2e41f84e9195f96186 and the paper's scripts.
  assumed: true
'''
t=t[:a]+new+t[b:]
open(p,'w').write(t)
E
grep -n "measured" attempts/johnson-2017-01.yaml | head -3; grep -n "^- date: '2026-12-08'" -A4 attempts/johnson-2017-01.yaml | head; date -u
```

```
33:  measured:
53:  measured:
86:  measured: 20
842:- date: '2026-12-08'
843-  kind: agent
844-  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
845-  reviewed: 'Round 2: the full executed notebook of the first revision with its conclusions and summary,
846-    the helper module, the claims file and the attempt record, with the paper''s full text and its round-1
Tue Dec  8 09:30:20 UTC 2026
```

**Agent calls Bash**

```bash
cat >> attempts/johnson-2017-01.yaml <<'E'
- date: '2026-12-08'
  kind: agent
  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
  reviewed: 'Round 3: the proposed change of outcome on claim accuracy-no-hemifield-condition-effect and
    the analysis behind it (notebook cells 10, 24, 30 and 31, the Summary), with the attempt record and
    the claims file.'
  results:
  - claim: accuracy-no-hemifield-condition-effect
    agrees: true
    outcome: reproduced
    reason: 'Cell 30 fits the third Table S3 model to all 204 subject by hemifield by condition cells, with
      200 residual degrees of freedom as in Table S3, and with the data''s codes (hemifield 1/2, condition
      1 to 3) prints linear hemifield p = 0.915, condition F(1,200) = 0.27, p = 0.602, interaction p = 0.715,
      and binomial logit hemifield F = 0.11, p = 0.743, condition F = 2.32, p = 0.129, interaction F = 0.62,
      p = 0.432, converged. The criterion is applied as written; the recorded outcome rested on centred
      predictors, which replace that test instead of filling a gap in it. The coding was not chosen to
      reach the result: under coding A vhf12 reproduces the raw hemifield column for every subject, and
      its binomial F values are the closest to Table S3 (the 0/1 binomial model gives condition F = 20.71).
      Caveats that do not change the outcome: the verdict depends on the coding, so the outcome should be
      marked assumed, with the assumption stated as fitglme given the data''s raw codes (hemifield 1/2),
      where the Summary said the proposed outcome rests on none; reading c of accuracy-patients-impaired
      (condition as a factor) gives spatial against identity F(1,198) = 12.64, p < 0.001, run only with
      hemifield 0/1, and the criterion does not say whether a claim of absence must pass under one reading
      or all, though the claims file''s degrees of freedom rule reading c out as the paper''s test; the
      finding on the centred models stands, the subject means differing by condition (0.879, 0.956, 0.922).'
    response: Outcome changed from not_reproduced to reproduced and proposed removed. The outcome stays
      assumed, and its deviation now states the assumption as fitglme given the data's raw codes (hemifield
      1/2, condition 1 to 3), with why they were adopted and that the 0/1 binomial reading fails. The conclusion
      (cell 31), the Summary and the notes now say the outcome rests on that assumption and give the
      condition-as-factor result with the open question of whether every reading must pass. The finding
      on the centred models is kept.
E
python tools/entry.py 2>&1 | head -20
```

```
usage: entry.py [-h] [--output-dir OUTPUT_DIR] [--timeout TIMEOUT]
                [--max-minutes MAX_MINUTES] [--fresh] [--python PYTHON]
                [--before BEFORE]
                {lock,check,run,all,handover,upgrade-python,hash}
                entry [entry ...]
entry.py: error: the following arguments are required: command, entry
```

**Agent**

Record updated. Before running `all` (which re-executes the notebook), let me check how long it took last time.

**Agent calls Bash**

```bash
grep -n "def cmd_all\|def run\b\|cache\|elapsed\|max.minutes" tools/entry.py | head -20; ls executed/johnson-2017/ 2>/dev/null; grep -rhoi "entry.py all[^\n]\{0,200\}" transcripts/johnson-2017/*.md 2>/dev/null | head -5; grep -rhoi "[0-9]\+ min[^\n]\{0,80\}" transcripts/johnson-2017/author-revise*.md 2>/dev/null | head
```

```
29:that takes longer than --max-minutes fails, even if it ran without error.
118:@functools.cache
129:@functools.cache
137:@functools.cache
559:                   max_minutes: float) -> int:
565:    if lock(entry_dir, version) or run(entry_dir, output_dir, timeout, max_minutes, fresh=True):
606:        if any(part in ("__pycache__", ".ipynb_checkpoints", ".venv") or part.endswith(".pyc") for part in rel.parts):
612:def reusable(entry_dir: Path, output_dir: Path, max_minutes: float) -> dict | None:
623:            if not r["ok"] or r["seconds"] > max_minutes * 60 or file_hash(output_dir / r["notebook"]) != r["sha256"]:
630:def run(entry_dir: Path, output_dir: Path, timeout: int, max_minutes: float, fresh: bool = False) -> int:
632:    stamp = None if fresh else reusable(entry_dir, output_dir, max_minutes)
668:        if ok and seconds > max_minutes * 60:
670:            error = f"took {seconds / 60:.0f} minutes; the limit is {max_minutes:.0f}"
737:    parser.add_argument("--max-minutes", type=float, default=60,
778:                              args.timeout, args.max_minutes)
788:    return run(entry_dir, output_dir, args.timeout, args.max_minutes, args.fresh)
reproduce_johnson_2017.ipynb
result.json
entry.py all` passes (0 errors, 
entry.py all e
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
cat executed/johnson-2017/result.json | head -30
```

```
{
 "entry": "johnson-2017",
 "python": "3.13",
 "results": [
  {
   "notebook": "reproduce_johnson_2017.ipynb",
   "ok": true,
   "seconds": 1619,
   "error": null
  }
 ]
}
```

**Agent**

The last full run took 27 minutes (limit 60), so running `all` now fits comfortably.

**Agent calls Bash**

```bash
date -u; python tools/entry.py all entries/johnson-2017 2>&1 | tail -30; date -u
```

```
Tue Dec  8 09:30:36 UTC 2026
Installed kernelspec registry-johnson-2017 in executed/johnson-2017/.venv/share/jupyter/kernels/registry-johnson-2017
0 error(s)
pass  reproduce_johnson_2017.ipynb  (2173 s)
Tue Dec  8 10:06:55 UTC 2026
```

**Agent calls Bash**

```bash
python tools/entry.py check entries/johnson-2017 2>&1 | tail -5; python - <<'E'
import json
nb=json.load(open('executed/johnson-2017/reproduce_johnson_2017.ipynb'))
c=nb['cells'][30]
print(''.join(o.get('text','') if isinstance(o.get('text',''),str) else ''.join(o['text']) for o in c.get('outputs',[]))[-1500:])
E
git status --short entries attempts
```

```
0 error(s)
 the boundary of the parameter space.
  m = smf.mixedlm(formula, df, groups=df[group]).fit(reml=True)
entries/johnson-2017/frontoparietal.py:861: ConvergenceWarning: The MLE may be on the boundary of the parameter space.
  m = smf.mixedlm(formula, df, groups=df[group]).fit(reml=True)
entries/johnson-2017/frontoparietal.py:861: ConvergenceWarning: The MLE may be on the boundary of the parameter space.
  m = smf.mixedlm(formula, df, groups=df[group]).fit(reml=True)
entries/johnson-2017/frontoparietal.py:861: ConvergenceWarning: The MLE may be on the boundary of the parameter space.
  m = smf.mixedlm(formula, df, groups=df[group]).fit(reml=True)
entries/johnson-2017/frontoparietal.py:861: ConvergenceWarning: The MLE may be on the boundary of the parameter space.
  m = smf.mixedlm(formula, df, groups=df[group]).fit(reml=True)
entries/johnson-2017/frontoparietal.py:861: ConvergenceWarning: The MLE may be on the boundary of the parameter space.
  m = smf.mixedlm(formula, df, groups=df[group]).fit(reml=True)
entries/johnson-2017/frontoparietal.py:861: ConvergenceWarning: The MLE may be on the boundary of the parameter space.
  m = smf.mixedlm(formula, df, groups=df[group]).fit(reml=True)

 M attempts/johnson-2017-01.yaml
 M entries/johnson-2017/reproduce_johnson_2017.ipynb
```

**Agent calls Bash**

```bash
python - <<'E'
import json
nb=json.load(open('executed/johnson-2017/reproduce_johnson_2017.ipynb'))
for o in nb['cells'][30].get('outputs',[]):
    t=o.get('text') or ''.join(o.get('data',{}).get('text/plain',''))
    t=''.join(t) if isinstance(t,list) else t
    if o.get('name')!='stderr': print(t[:3000])
E
```

```
linear, hemifield 0/1                        lesion_vhf                   beta -0.0035  F(1,200) = 0.01  p = 0.915
linear, hemifield 0/1                        condition                    beta +0.0183  F(1,200) = 2.84  p = 0.094
linear, hemifield 0/1                        lesion_vhf:condition         beta +0.0056  F(1,200) = 0.13  p = 0.715
linear, hemifield 1/2                        vhf12                        beta -0.0035  F(1,200) = 0.01  p = 0.915
linear, hemifield 1/2                        condition                    beta +0.0127  F(1,200) = 0.27  p = 0.602
linear, hemifield 1/2                        vhf12:condition              beta +0.0056  F(1,200) = 0.13  p = 0.715
linear, centred                              vhf_c                        beta +0.0077  F(1,200) = 0.38  p = 0.540
linear, centred                              cond_c                       beta +0.0211  F(1,200) = 7.55  p = 0.007
linear, centred                              vhf_c:cond_c                 beta +0.0056  F(1,200) = 0.13  p = 0.715
binomial logit, hemifield 0/1                lesion_vhf                   beta -0.0740  F(1,200) = 0.11  p = 0.742
binomial logit, hemifield 0/1                condition                    beta +0.3617  F(1,200) = 20.71  p = 0.000
binomial logit, hemifield 0/1                lesion_vhf:condition         beta +0.0910  F(1,200) = 0.63  p = 0.427
binomial logit, hemifield 0/1                converged: True, largest |gradient| 4.6e-06
binomial logit, hemifield 1/2                vhf12                        beta -0.0740  F(1,200) = 0.11  p = 0.743
binomial logit, hemifield 1/2                condition                    beta +0.2727  F(1,200) = 2.32  p = 0.129
binomial logit, hemifield 1/2                vhf12:condition              beta +0.0901  F(1,200) = 0.62  p = 0.432
binomial logit, hemifield 1/2                converged: True, largest |gradient| 6.1e-06
binomial logit, centred                      vhf_c                        beta +0.1080  F(1,200)
[... 11 more lines not kept]
```

**Agent**

I've applied round 3. The verifier agreed with the one proposed change, so it now stands as the recorded outcome. The full re-run with `python tools/entry.py all entries/johnson-2017` passes with 0 errors (36 minutes). `check` also passes, and cell 30 prints the same numbers as before. Nothing is committed.

**Outcome changed**
- **accuracy-no-hemifield-condition-effect** went from `not_reproduced` to `reproduced`, and `proposed` is removed. The basis is the paper's own test (the third Table S3 model) on the data's codes: hemifield 1/2 and condition 1 to 3. Every effect has p > 0.05 in both the linear and the binomial model. For condition, linear p = 0.602 and binomial p = 0.129.
- I took up the verifier's first caveat. The Summary had said this outcome rests on no assumption; it now says it does. The outcome stays `assumed: true`, and its deviation states the assumption as "fitglme given the data's raw codes (hemifield 1/2, condition 1 to 3)". It says why those codes were chosen and that the binomial model fails with hemifield coded 0/1 (condition p < 0.001).
- The conclusion (cell 31), the Summary and the notes now also report the verifier's second caveat. With condition as a three-level factor, the spatial condition differs from identity (F(1,198) = 12.64, p < 0.001). The criterion does not say whether a claim of absence must pass under every reading of the model.
- The finding on the centred models is kept. Under them condition differs: p = 0.007 linear and p < 0.001 binomial.

**Proposals still standing:** none. It was the only proposal, and no other outcome changed.

Round 3 is recorded under `verifications`, with one result for this claim: agreed, reproduced, the verifier's reasons and caveats, and my response. The entry README needed no change: it lists no outcomes, and its "failure to reproduce" sentence still applies because other claims are not reproduced or partially reproduced.

## End of run

17 turns, 37 minutes, $0.51 at API prices, result: success.
