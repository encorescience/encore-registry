# johnson-2017 · author-revise-2 · run 48010749397

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/johnson-2017/verifier-2-report.md; ls entries/johnson-2017 entries/johnson-2017/*
```

```
Tue Dec  8 07:33:48 UTC 2026
**Verifier report, round 2: Johnson et al. 2017 on CRCNS pfc-5 (attempt johnson-2017-01)**

The claims file has 22 claims and the attempt record has 22 outcomes. By the record's own entries: 10 reproduced, 3 partially reproduced, 8 not reproduced, 1 blocked (other). Six outcomes are marked `assumed: true`.

### 1. Outcomes and assumptions

I agree with 21 of the 22 outcomes. I disagree with one.

**accuracy-no-hemifield-condition-effect, recorded as not_reproduced. I disagree.** The criterion says the claim is "judged on the paper's test", and that test is fitglme on the raw numeric codes, with condition as one degree of freedom. That test passes in cell 30:
- The linear model gives every p > 0.05 under hemifield 0/1 (condition p = 0.094) and under 1/2 (p = 0.602).
- The binomial model with the data's 1/2 codes gives condition p = 0.129. Its F values are the closest to Table S3: condition 2.32 against 1.74, interaction 0.62 against 0.39.

The centred model gives p = 0.007 (linear) and p < 0.001 (binomial). It is the right test of the sentence "accuracy does not differ between conditions", and the subject means do differ (0.879, 0.956, 0.922). But it is not the paper's test. The assumption is stated, but it replaces the criterion's test rather than filling a gap in it. I would record this claim as reproduced, resting on raw codes, and put the centred result in a finding. I accept the author's point that this claim has no partial level, so my round-1 "partially" was wrong.

The other assumptions:
- **erp-lesioned-maintenance (reproduced).** Coding A is stated and reasonable: it matches the trial counts to the trial, while coding B is off by one in two of the four numbers. But the outcome also rests on the segment clock: the criterion requires clusters "after 400 ms". The record lists the clock only as a deviation, and the Summary table names only coding A. It should be flagged as an assumption. The data also argue against the clock. The po
[... 58 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '/^## Author/,/^## Verifier/p' docs/protocol.md | head -400; grep -n "step 6\|Hand over\|^## \|^### " docs/protocol.md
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

[... 406 more lines not kept]
```

**Agent calls Bash**

```bash
ls attempts/ | grep johnson; wc -l attempts/johnson-2017-01.yaml; grep -n "^[a-z_]*:\|^  - claim:\|  - round\|round:" attempts/johnson-2017-01.yaml | head -80; ls questions/ | grep johnson; ls executed/johnson-2017 2>/dev/null
```

```
johnson-2017-01.yaml
johnson-2018-01.yaml
johnson-2019-01.yaml
789 attempts/johnson-2017-01.yaml
1:schema_version: 3
2:id: johnson-2017-01
3:datasets:
9:paper: doi:10.1016/j.cub.2017.05.046
10:date: '2026-11-09'
11:entry: johnson-2017
12:provenance:
23:inputs:
28:outcomes:
508:findings:
585:verifications:
593:  - claim: cohort-and-trials
600:  - claim: demographics-matched
607:  - claim: patient-factors-no-effect
613:  - claim: table-s1-patient-accuracy
623:  - claim: accuracy-patients-impaired
[... 21 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,120p attempts/johnson-2017-01.yaml; sed -n 500,789p attempts/johnson-2017-01.yaml
```

```
schema_version: 3
id: johnson-2017-01
datasets:
- archive: crcns
  id: pfc-5
  version: unversioned
  doi: 10.6080/K0ZC811B
  relation: primary
paper: doi:10.1016/j.cub.2017.05.046
date: '2026-11-09'
entry: johnson-2017
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-5
    protocol: pilot-14
  runner:
[... 390 more lines not kept]
```

**Agent calls Bash**

```bash
ls transcripts/johnson-2017/; grep -n "^\*\*\|^[0-9]*\.\|Problem\|problem" transcripts/johnson-2017/verifier-1-report.md | head -60
```

```
answer-report.md
answer.md
author-answers-report.md
author-answers.md
author-report.md
author-revise-1-report.md
author-revise-1.md
author.md
claims-check-report.md
claims-check.md
claims-report.md
claims.md
verifier-1-report.md
verifier-1.md
verifier-2-report.md
verifier-2.md
1:**Verifier report, round 1: Johnson et al. 2017 on CRCNS pfc-5**
16:| erp-lesioned-maintenance | reproduced | Cell 27, coding A: a negative cluster (p = 0.006) holds F5–F7–FC5–FT7–C3–C5–T7 with opposite signs (controls −0.33, patients 0.52). A positive cluster (p = 0.014) holds P6–P8–P10–PO8 with patients lower. Both fall at 750–890 ms. Under coding B nothing passes (p = 0.070). This depends on the segment clock (problem 1). |
21:| power-anterior-theta-controls | blocked (other) | Cell 39 meets the criterion only under the "pad" reading (group-mean peak Z 3.74, in processing). Under FieldTrip's "fit" rule the maximum is 0.81–1.36. My synthetic test shows "pad" alone gives stationary noise a 2–7 Hz Z of 1–2.5, with the same edge-dip shape as the controls' curve (problem 3). The deposited segments have no buffers, so a valid test is not possible. |
23:| power-lowtheta-interaction | partially_reproduced | Cell 43: the 3–4 Hz channel-by-time reading (O2 b) gives p = 0.040 in the lesioned hemifield (AF7, F5, F7, FT7, FC5, correct sign) and p = 0.134 in the intact one. The paper code's channel-by-frequency-by-time reading (O2 a) gives p = 0.51 and 0.83. Coding B and the code's processing-trial selection were not run (problems 5 and 6). |
[... 16 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/johnson-2017; python - <<'EOF'
import json
nb=json.load(open('reproduce_johnson_2017.ipynb'))
for i,c in enumerate(nb['cells']):
    s=''.join(c['source'])
    print(i,c['cell_type'],c.get('metadata',{}).get('tags'),len(s),repr(s[:110]))
EOF
wc -l frontoparietal.py; cat entry.yaml; python - <<'EOF'
import json
r=json.load(open('../../executed/johnson-2017/result.json')); print({k:v for k,v in r.items() if k!='cells'} if isinstance(r,dict) else r)
EOF
```

```
0 markdown None 2575 '# Reproducing Johnson et al. (2017) on CRCNS pfc-5\n\n**Paper.** Johnson, Dewar, Solbakk, Endestad, Meling & Kni'
1 code None 686 'import time, resource, io, tarfile, re, warnings\nimport numpy as np\nimport pandas as pd\nfrom scipy import stat'
2 markdown None 502 "The paper's code, deposited in the data set (`analysis_scripts.tar.gz`). The lines below are\nthe ones this not"
3 code None 1989 'scripts = {}\nwith tarfile.open(fileobj=io.BytesIO(fp.fetch("analysis_scripts.tar.gz")), mode="r:gz") as tf:\n  '
4 code None 842 't_load = time.time()\nR = fp.process_all(fp.SUBJECTS, workers=4)\nfailed = {s: r["error"] for s, r in R.items() '
5 code ['sanity'] 8529 '# What was loaded, and the description checked against the data\nrows = []\nfor s in CTRL + PFC:\n    r = R[s]\n  '
6 markdown None 1353 '**Do the segments share the clock of the trial table?** The Methods put time 0 of the\nencoding-maintenance seg'
7 code None 2861 'post = [L[c] for c in ("P7", "P8", "P9", "P10", "PO7", "PO8", "O1", "O2")]\ndef signflip_t(x, seed=11):\n    tv '
8 markdown None 1341 "**Result of the clock check.** The trial tables' epoch columns are fixed offsets of each\nother, as fixed event"
9 markdown None 1085 '## Behaviour\n\nThe hemifield codes disagree (data check above): `data_derived.mat` codes visual hemifield 2\nas '
10 code None 1447 'pinfo = pfc_doc.set_index("subid")\ndef les_code(s, coding):\n    """Trial-table hemifield (1 left, 2 right) tak'
11 markdown None 259 '### cohort-and-trials\n> The study has 14 unilateral PFC patients and 20 age- and education-matched controls; a'
12 code ['claim:cohort-and-trials'] 1281 'print("patients", len(PFC), "controls", len(CTRL))\nrows = []\nfor s in CTRL + PFC:\n    ti = R[s]["encmain_trial'
13 markdown None 426 '**Result: reproduced.** 14 patients and 20 controls. Over all trials kept in `data_derived.mat` (reading a) su'
14 markdown None 101 '### demographics-matched\n> Controls do not differ from patients in age or 
[... 96 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/show.py <<'EOF'
import json,sys
nb=json.load(open(sys.argv[1]))
for i in map(int,sys.argv[2:]):
    c=nb['cells'][i]
    print(f"=== cell {i} [{c['cell_type']}]"); print(''.join(c['source']))
    for o in c.get('outputs',[]):
        if 'text' in o: print('--- out'); print(''.join(o['text']))
        elif 'data' in o and 'text/plain' in o['data']: print('--- out'); print(''.join(o['data']['text/plain']))
EOF
python $TMPDIR/show.py executed/johnson-2017/reproduce_johnson_2017.ipynb 5 6 7 8 9
```

```
<persisted-output>
Output too large (31.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6a74f3de-3dd0-471b-bc18-fdfde2d0cc26/tool-results/bf0vp7kb4.txt

Preview (first 2KB):
=== cell 5 [code]
# What was loaded, and the description checked against the data
rows = []
for s in CTRL + PFC:
    r = R[s]
    csv = r["csv"]
    ti = r["encmain_trialinfo"]
    names = [m[0].split("/")[-1] for m in r["members"] if m[1] > 0]
    # lesioned visual hemifield in the trial table's coding (1 left, 2 right)
    link = fp.link_trials(csv, ti)
    m = csv.iloc[link[link >= 0]]
    ti_l = ti[link >= 0]
    les_vhf = sorted(set(m["vhf"].values[ti_l[:, 2] == 2]))
    same_order = bool(np.array_equal(r["proc_trialinfo"][:, 0], ti[:, 0]))
    same_set = set(r["proc_trialinfo"][:, 0]) == set(ti[:, 0])
    rows.append({
[... 18 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6a74f3de-3dd0-471b-bc18-fdfde2d0cc26/tool-results/bf0vp7kb4.txt"
}
```

```
1	=== cell 5 [code]
2	# What was loaded, and the description checked against the data
3	rows = []
4	for s in CTRL + PFC:
5	    r = R[s]
6	    csv = r["csv"]
7	    ti = r["encmain_trialinfo"]
8	    names = [m[0].split("/")[-1] for m in r["members"] if m[1] > 0]
9	    # lesioned visual hemifield in the trial table's coding (1 left, 2 right)
10	    link = fp.link_trials(csv, ti)
11	    m = csv.iloc[link[link >= 0]]
12	    ti_l = ti[link >= 0]
13	    les_vhf = sorted(set(m["vhf"].values[ti_l[:, 2] == 2]))
14	    same_order = bool(np.array_equal(r["proc_trialinfo"][:, 0], ti[:, 0]))
15	    same_set = set(r["proc_trialinfo"][:, 0]) == set(ti[:, 0])
16	    rows.append({
17	        "subject": s, "csv_trials": len(csv), "derived_trials": len(ti),
18	        "csv_blocks": csv["block"].nunique(), "linked": int((link >= 0).sum()),
19	        "info_agrees": bool((m["correct"].values == ti_l[:, 1]).all() and (m["condition"].values == ti_l[:, 4]).all()
20	                            and (m["jitter"].values == ti_l[:, 5]).all() and (m["rt"].values == ti_l[:, 6]).all()),
[... 333 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python $TMPDIR/show.py executed/johnson-2017/reproduce_johnson_2017.ipynb 21 22 29 30 31 34 35 36 40 41 42
```

```
=== cell 21 [code]
TABLE_S1 = {1: (0.88, 0.85), 2: (0.65, 0.68), 3: (0.98, 0.98), 4: (0.83, 0.85), 5: (0.91, 0.88),
            6: (0.97, 0.94), 7: (0.81, 0.92), 8: (0.97, 0.92), 9: (0.86, 0.96), 10: (0.88, 0.92),
            11: (0.79, 0.70), 12: (0.92, 0.89), 13: (0.92, 0.88), 14: (0.82, 0.80)}
TABLE_S1_ROWS = {1: ("L", 27.44, 48, "F"), 2: ("L", 46.86, 54, "M"), 3: ("L", 0.57, 46, "M"), 4: ("L", 54.94, 34, "M"),
                 5: ("L", 77.61, 64, "F"), 6: ("L", 185.56, 57, "F"), 7: ("L", 11.11, 71, "F"), 8: ("R", 30.81, 22, "F"),
                 9: ("R", 4.74, 20, "F"), 10: ("R", 10.84, 41, "M"), 11: ("R", 56.83, 37, "M"), 12: ("R", 38.09, 29, "F"),
                 13: ("R", 14.87, 62, "F"), 14: ("R", 32.22, 64, "F")}
match_rows = all((pinfo.loc[f"pfc{i:02d}", "lesion_hem"], round(pinfo.loc[f"pfc{i:02d}", "lesion_size"], 2),
                  pinfo.loc[f"pfc{i:02d}", "test_age"], pinfo.loc[f"pfc{i:02d}", "gender"]) == v for i, v in TABLE_S1_ROWS.items())
print("docs rows match Table S1 rows (hemisphere, size, age, gender):", match_rows)
print("docs vhf_lesion/vhf_intact equal Table S1:",
      all((pinfo.loc[f"pfc{i:02d}", "vhf_lesion"], pinfo.loc[f"pfc{i:02d}", "vhf_intact"]) == v for i, v in TABLE_S1.items()))
res_s1 = {}
for cd in ("S1", "A", "B"):
    for src in ("table", "derived"):
        vals = []
        for i in range(1, 15):
            s = f"pfc{i:02d}"
            c = pd.DataFrame(cells(s, cd, src))
[... 282 more lines not kept]
```

**Agent calls Bash**

```bash
cd  ls claims/ | grep johnson-2017; python - <<'EOF'
import yaml
c=yaml.safe_load(open('claims/johnson-2017.yaml'))
for cl in c['claims']:
    if cl['id'] in ('accuracy-no-hemifield-condition-effect','erp-lesioned-maintenance'):
        print(yaml.safe_dump(cl, width=110, sort_keys=False))
EOF
cat questions/johnson-2017.yaml 2>/dev/null | head -50
```

```
johnson-2017.yaml
id: accuracy-no-hemifield-condition-effect
statement: Accuracy does not differ between visual hemifield presentations or between conditions.
source: Results, Behavior, paragraph 2; Figure 1D; Table S3, third model
quote: There were no differences between visual hemifield presentations or conditions (uncorrected p > 0.05).
statistics:
- about: visual hemifield, model with visual hemifield and condition only
  test: mixed-effects model (fitglme)
  statistic: F(1,200) = 0.46
  p: 0.5
- about: condition, same model
  test: mixed-effects model (fitglme)
  statistic: F(1,200) = 1.74
  p: 0.19
- about: visual hemifield by condition, same model
  test: mixed-effects model (fitglme)
  statistic: F(1,200) = 0.39
  p: 0.53
depends_on:
- accuracy-patients-impaired
[... 30 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n "fitglme\|behav" entries/johnson-2017/frontoparietal.py | head; grep -rn "proposed" schemas/*.json | head; grep -n "proposed" -A25 schemas/attempt*.json 2>/dev/null | head -60; ls schemas
```

```
796:# ----------------------------------------------------------------------------- behaviour
842:    F = (beta / se)^2 per fixed effect, p from F(1, n - p) (fitglme's residual degrees of
schemas/attempt.schema.json:303:          "proposed": {
schemas/claims.schema.json:3:  "title": "Claims proposed for one target (a dataset and one of its papers)",
303:          "proposed": {
304-            "description": "A change of outcome found after the last verification round, held until a further round agrees with it.",
305-            "type": "object",
306-            "additionalProperties": false,
307-            "required": [
308-              "outcome",
309-              "reason"
310-            ],
311-            "properties": {
312-              "outcome": {
313-                "enum": [
314-                  "reproduced",
315-                  "partially_reproduced",
316-                  "not_reproduced",
317-                  "blocked"
318-                ]
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
cd  ls paper; grep -rn -i "fitglme\|generalized linear mixed" paper/ | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  sed -n 740,762p paper/10.1016-j.cub.2017.05.046.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  grep -n "^- claim:" attempts/johnson-2017-01.yaml; sed -n '/^- claim: accuracy-no-hemifield/,/^- claim: erp-processing/p' attempts/johnson-2017-01.yaml
```

```
29:- claim: cohort-and-trials
49:- claim: demographics-matched
65:- claim: patient-factors-no-effect
82:- claim: table-s1-patient-accuracy
104:- claim: accuracy-patients-impaired
130:- claim: patients-above-chance
143:- claim: accuracy-no-hemifield-condition-effect
168:- claim: erp-lesioned-maintenance
195:- claim: erp-processing-interaction
217:- claim: erp-intact-none
234:- claim: baseline-spectral-interaction
246:- claim: baseline-no-group-effect
259:- claim: power-anterior-theta-controls
285:- claim: power-posterior-alphabeta
300:- claim: power-lowtheta-interaction
329:- claim: power-no-group-main-effect
343:- claim: psi-deltatheta-bottomup-encoding
370:- claim: psi-deltatheta-pfc-lead-controls
397:- claim: psi-deltatheta-group-clusters
429:- claim: psi-network-degree
[... 55 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/johnson-2017; grep -n "dec_\|def decode_auc" -A3 frontoparietal.py | head -60
```

```
378:        res[f"dec_{seg}_vhf"] = decode_auc(x, info[:, 2], seed=1)
379:        res[f"dec_{seg}_type"] = decode_auc(x, info[:, 3], seed=2)
380-    # ---------------- ERP
381-    base = lowpass_fir(pre[correct].mean(0)).mean(-1)
382-    res["erp_base"] = base.astype(np.float32)
--
653:def decode_auc(X: np.ndarray, y: np.ndarray, win: int = 26, folds: int = 5, seed: int = 0) -> np.ndarray:
654-    """Cross-validated decoding of a two-valued trial label from single trials, in consecutive
655-    windows of `win` samples (26 = about 100 ms). X: (trials, channels, samples). Features are the
656-    window means per channel; the classifier is the difference of the training class means scaled
```

**Agent calls Bash**

```bash
cd entries/johnson-2017; sed -n 330,380p frontoparietal.py; sed -n 653,690p frontoparietal.py; grep -n "def link_trials" -A25 frontoparietal.py
```

```
def psianalysis_literal_pp(Xa: np.ndarray, Xb: np.ndarray) -> np.ndarray:
    """The normalised cross-spectrum of psianalysis.m for one trial, as written: csd = X_a .* X_b
    (no conjugate), divided by sqrt(diag(cs) * diag(cs)') where ' is MATLAB's conjugate
    transpose."""
    return (Xa * Xb) / np.sqrt((Xa * Xa) * np.conj(Xb * Xb))


# ----------------------------------------------------------------------------- per subject

def process_subject(sid: str, n_perm_psi: int = 1000) -> dict:
    """Stream one subject and reduce it to what the claims use. Everything returned is small."""
    os.environ.setdefault("OMP_NUM_THREADS", "1")
    files = stream_subject_files(sid)
    raw = files["derived"]
    d = read_derived(raw)
    csv = None
    if files.get("csv_all"):
        import pandas as pd
        csv = pd.concat([read_trial_csv(b).assign(block=n.split("/")[-1]) for n, b in sorted(files["csv_all"])],
                        ignore_index=True)
[... 84 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/johnson-2017; date -u; grep -n "def read_trial_csv" -A30 frontoparietal.py | head -40
```

```
Tue Dec  8 07:35:11 UTC 2026
161:def read_trial_csv(raw: bytes):
162-    import pandas as pd
163-    cols = ["trial", "correct", "vhf", "type", "condition", "jitter", "rt", "t_pre", "t_enc", "t_proc"]
164-    return pd.read_csv(io.BytesIO(raw), header=None, names=cols)
165-
166-
167-def neighbours(labels: list[str]) -> np.ndarray:
168-    """FieldTrip's biosemi64 neighbour template (what ft_prepare_neighbours with
169-    layout biosemi64.lay and method 'template' loads), as a boolean adjacency over labels."""
170-    import scipy.io
171-    with urllib.request.urlopen(NEIGHBOURS_URL) as r:
172-        m = scipy.io.loadmat(io.BytesIO(r.read()), squeeze_me=True)
173-    idx = {l.lower(): i for i, l in enumerate(labels)}
174-    A = np.zeros((len(labels), len(labels)), bool)
175-    for n in m["neighbours"]:
176-        a = idx.get(str(n["label"]).lower())
177-        if a is None:
178-            continue
179-        for b in np.atleast_1d(n["neighblabel"]):
[... 12 more lines not kept]
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "entries/johnson-2017/frontoparietal.py",
 "old_string": "        res[f\"dec_{seg}_type\"] = decode_auc(x, info[:, 3], seed=2)\n    # ---------------- ERP",
 "new_string": "        res[f\"dec_{seg}_type\"] = decode_auc(x, info[:, 3], seed=2)\n    # labels shifted by one trial: the hemifield of the trial table's previous and next row in the\n    # same file, decoded from each segment of the trial (a check on the labels, as above)\n    if csv is not None:\n        lk = link_trials(csv, ti)\n        vhf_t, blk = csv[\"vhf\"].to_numpy(), csv[\"block\"].to_numpy()\n        for nm, step in ((\"prev\", -1), (\"next\", 1)):\n            j = lk + step\n            ok = (lk >= 0) & (j >= 0) & (j < len(csv))\n            ok[ok] &= blk[j[ok]] == blk[lk[ok]]\n            y = vhf_t[j[ok]]\n            res[f\"lag_{nm}_n\"] = int(ok.sum())\n            res[f\"lag_{nm}_same\"] = float((y == vhf_t[lk[ok]]).mean())\n            for seg, x in ((\"enc\", enc), (\"proc\", proc_al), (\"pre\", pre)):\n                res[f\"dec_{seg}_vhf_{nm}\"] = decode_auc(x[ok], y, seed=1)\n    # ---------------- ERP"
}
```

```
The file entries/johnson-2017/frontoparietal.py has been updated successfully.
```

**Agent calls Bash**

```bash
cd entries/johnson-2017; ls ../../.venv* 2>/dev/null | head -2; which python; time python -c "
import time,resource,numpy as np, frontoparietal as fp
t=time.time(); r=fp.process_subject('pfc10'); print('s',time.time()-t, resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6,'GB')
print(r['lag_prev_n'], r['lag_prev_same'], r['lag_next_same'], len(r['encmain_trialinfo']))
for k in r:
  if k.startswith('dec_'): print(k, np.round(r[k],3))
" 2>&1 | tail -20
```

```
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python
Traceback (most recent call last):
  File "<string>", line 2, in <module>
    import time,resource,numpy as np, frontoparietal as fp
ModuleNotFoundError: No module named 'numpy'

real	0m0.032s
user	0m0.019s
sys	0m0.007s
```

**Agent calls Bash**

```bash
cd  grep -n "venv\|def run\|def cmd_" tools/entry.py | head -30; ls -a  | head -30; ls $TMPDIR
```

```
606:        if any(part in ("__pycache__", ".ipynb_checkpoints", ".venv") or part.endswith(".pyc") for part in rel.parts):
630:def run(entry_dir: Path, output_dir: Path, timeout: int, max_minutes: float, fresh: bool = False) -> int:
642:    venv = (output_dir / ".venv").resolve()
643:    python = venv / "bin" / "python"
647:    for cmd in (["uv", "venv", "--quiet", "--clear", "--python", python_of(entry_dir), str(venv)],
650:                [str(python), "-m", "ipykernel", "install", "--prefix", str(venv), "--name", kernel]):
664:            env={**os.environ, "JUPYTER_PATH": str(venv / "share" / "jupyter")})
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
[... 21 more lines not kept]
```

**Agent calls Bash**

```bash
cd  ls executed/johnson-2017/ -a; ls -d executed/*/.venv 2>/dev/null | head
```

```
.
..
.clean-run.json
.venv
reproduce_johnson_2017.ipynb
result.json
executed/johnson-2017/.venv
```

**Agent calls Bash**

```bash
cd entries/johnson-2017; PY=../../executed/johnson-2017/.venv/bin/python; time OMP_NUM_THREADS=1 $PY -c "
import time,resource,numpy as np, frontoparietal as fp
t=time.time(); r=fp.process_subject('pfc10'); print('s',time.time()-t, resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6,'GB')
print(r['lag_prev_n'], r['lag_prev_same'], r['lag_next_same'], len(r['encmain_trialinfo']))
for k in r:
  if k.startswith('dec_'): print(k, np.round(r[k],3))
" 2>&1 | tail -20
```

```
s 260.96977710723877 1.505128 GB
219 0.547945205479452 0.5458715596330275 220
dec_enc_vhf [0.454 0.592 0.42  0.484 0.43  0.49  0.414 0.46  0.453 0.456 0.561 0.392
 0.444 0.521]
dec_enc_type [0.44  0.54  0.443 0.456 0.477 0.478 0.557 0.459 0.481 0.405 0.525 0.465
 0.516 0.626]
dec_proc_vhf [0.409 0.55  0.538 0.421 0.567 0.445 0.504 0.498]
dec_proc_type [0.554 0.519 0.512 0.548 0.537 0.502 0.469 0.43 ]
dec_pre_vhf [0.534 0.522 0.526 0.619]
dec_pre_type [0.556 0.494 0.541 0.405]
dec_enc_vhf_prev [0.387 0.409 0.401 0.465 0.547 0.54  0.558 0.553 0.525 0.478 0.548 0.466
 0.499 0.506]
dec_proc_vhf_prev [0.609 0.509 0.642 0.54  0.542 0.537 0.515 0.614]
dec_pre_vhf_prev [0.44  0.534 0.478 0.555]
dec_enc_vhf_next [0.468 0.548 0.433 0.569 0.444 0.483 0.492 0.495 0.498 0.451 0.445 0.489
 0.603 0.481]
dec_proc_vhf_next [0.571 0.573 0.485 0.565 0.474 0.555 0.45  0.464]
dec_pre_vhf_next [0.538 0.5   0.614 0.552]

real	4m21.341s
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n -o ".\{120\}\(33 to 104\|sd near 1\|near 1\b\|single-block\|one trial table\|recorded in two blocks\|117 are empty\|no lateralised\|lateralised posterior\).\{80\}" entries/johnson-2017/reproduce_johnson_2017.ipynb entries/johnson-2017/README.md attempts/johnson-2017-01.yaml entries/johnson-2017/frontoparietal.py
```

```
entries/johnson-2017/reproduce_johnson_2017.ipynb:656:oding S1), with every trial of the trial tables or with the trials kept after cleaning; the 8 misses are the 4 patients recorded in two blocks (pfc10 to pfc13, differences 0.028 to 0.098). Their two trial tables hold 120 r
```

**Agent calls Bash**

```bash
cd  grep -n -E "33 to 104|sd near 1|near 1|single-block|one trial table|two blocks|117|lateralised|sd of" entries/johnson-2017/reproduce_johnson_2017.ipynb entries/johnson-2017/README.md attempts/johnson-2017-01.yaml entries/johnson-2017/frontoparietal.py | cut -c1-260
```

```
entries/johnson-2017/reproduce_johnson_2017.ipynb:280:    "# rows per trial table, for the subjects recorded in two blocks (Table S1 misses)\n",
entries/johnson-2017/reproduce_johnson_2017.ipynb:301:    "the stimuli, (a) as the lateralised posterior ERP (left minus right posterior channels, left\n",
entries/johnson-2017/reproduce_johnson_2017.ipynb:341:    "# (3a) lateralised posterior ERP by hemifield, patients\n",
entries/johnson-2017/reproduce_johnson_2017.ipynb:350:    "print(f\"(3a) lateralised posterior ERP, 14 patients: threshold |t| > {thr_l:.2f}; points above it: {int((np.abs(tl) > thr_l).sum())}; \"\n",
entries/johnson-2017/reproduce_johnson_2017.ipynb:373:    "656 ms (peak at 684 ms; |t| at most 2.1 before 400 ms). The patients' lateralised posterior ERP\n",
entries/johnson-2017/reproduce_johnson_2017.ipynb:396:    "patients (all those with one trial table). Two codings are therefore run where the lesioned\n",
entries/johnson-2017/reproduce_johnson_2017.ipynb:656:    "**Result: partially reproduced.** 20 of the 28 values are within 0.02 of Table S1 when trial-table hemifield 1 is taken as the lesioned one in every patient (coding S1), with every trial of the trial t
entries/johnson-2017/reproduce_johnson_2017.ipynb:1588:    "channels; encoding-maintenance, hemifield 2, every subject). A Z that is a Z has sd near 1\n",
entries/johnson-2017/reproduce_johnson_2017.ipynb:1611:    "    print(f\"white noise, {band}: sd of Z\", {k: round(float(np.nanstd(v)), 2) for k, v in zn.items()},\n",
entries/johnson-2017/reproduce_johnson_2017.ipynb:1642:    "trialwise and literal readings, the structure of `psianalysis.m`, give sd 33 to 104 under every\n",
entries/johnson-2017/reproduce_johnson_2017.ipynb:2118:    "  hemifield 1 in the 9 patients with one trial table, which contradicts the paper's own note that\n",
entries/johnson-2017/reproduce_johnson_2017.ipynb:2122:    "  and gives no lateralised posterior ERP, and the posterior ERP shows no response before 656 ms,\n"
[... 25 more lines not kept]
```

**Agent**

Let me see the PSI calibration cells (64, 65) and the Summary (86).

**Agent calls Bash**

```bash
cd  python $TMPDIR/show.py executed/johnson-2017/reproduce_johnson_2017.ipynb 63 64 65 86 87
```

```
=== cell 63 [markdown]
## Directional connectivity (PSI)

PSI Z per subject is computed in the helper under three readings (see its docstring):
**nolte** (PSI of the trial-averaged coherency, Nolte et al. 2008, the method the Methods cite,
Z on a null from one shuffle of the frequency bins), **trialwise** (the structure of
`psianalysis.m`: per-trial phase slopes averaged over trials, Z scored on the
frequency-shuffled trial-mean coherency, with the complex conjugate a cross-spectral density
has) and **literal** (`psianalysis.m` exactly as written, without the conjugate). The 0.60
version of the script (`psianalysis_ver_0_60.m`, printed above as a diff) does the same
arithmetic at each time point, but has no loop over time: `cs = squeeze(csd(r,:,:,:))` indexes
a five-dimensional array with four subscripts, which folds frequency and time into one
dimension, so `cs(:,:,fi)` for `fi = 1:nfidx` takes every frequency at the first time point only,
and `psi_compute_ver_0_60.m` calls it with two arguments (`psianalysis(pretrial,1)`) though it
takes one, which MATLAB rejects. The 0.60 code therefore cannot give the time courses of
Figures 3 and 4; the 0.61 code is followed, and its per-time-point arithmetic is that of 0.60.

The window reading is pad: under fit no delta-theta value exists at all (data check), and
alpha-beta exists only at the points listed there. Z is baseline corrected by the temporal mean
of the pretrial Z (`psi_compute.m`). Positive Z(A, B): A leads B. `psi_compute.m` selects the
[... 157 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python $TMPDIR/show.py executed/johnson-2017/reproduce_johnson_2017.ipynb 59 0 | head -80; cat entries/johnson-2017/README.md
```

```
=== cell 59 [markdown]
**Result: partially reproduced (assumptions: padded windows, and the test on the 3-4 Hz mean).** On the 3 to 4 Hz mean (reading b) the lesioned hemifield gives a group by hemisphere cluster over AF7, F5, F7, FT7 and FC5 at 12 to 352 ms, p = 0.040, with the patients' index below the controls' (-1.79 against 0.27 over the segment); the intact hemifield's cluster in F5-F7-FT7-FC5 has p = 0.134, though its index differs as much (-1.91 against 0.29). On channels by frequency by time (reading a, as `tfr_stat_group_hem.m` runs it) neither hemifield has a significant cluster (p = 0.508 and 0.834; 0.502 and 0.826 on 2 to 40 Hz), though the leading cluster lies at 3 to 5 Hz in the same five channels. The variants agree that at most one hemifield passes: coding B gives p = 0.040 and 0.114, coding S1 (which swaps the patients' hemifields) 0.174 and 0.022, the matched reading 0.044 (first piece, lesioned hemifield) and at least 0.212 elsewhere, and the trial selection of `tfr_compute.m` 0.056 and 1.000 (reading b).
=== cell 0 [markdown]
# Reproducing Johnson et al. (2017) on CRCNS pfc-5

**Paper.** Johnson, Dewar, Solbakk, Endestad, Meling & Knight (2017), "Bidirectional
Frontoparietal Oscillatory Systems Support Working Memory", Current Biology 27, 1829-1835,
doi:10.1016/j.cub.2017.05.046. The claims file (`claims/johnson-2017.yaml`) was written from the
version of record with its supplemental information; it decides what is tested.

**Dataset.** CRCNS pfc-5 (doi:10.6080/K0ZC811B), read anonymously from the public bucket
`crcnsarchive` under `pfc-5/live/` (`crcns:pfc-5/unversioned`). CRCNS data sets have no versions;
the files under `live/` are the only published state of the data (the descriptor is at its
version 0.8, April 2021), so they are what is pinned. `analysis_scripts.tar.gz` holds both the
0.60 PSI scripts (July 2017) and the 0.61 update (May 2018); the 0.61 ones are followed, as the
0.60 ones cannot produce time courses (shown under "Directiona
[... 41 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 300,370p attempts/johnson-2017-01.yaml
```

```
- claim: power-lowtheta-interaction
  outcome: partially_reproduced
  notebook: reproduce_johnson_2017.ipynb
  output: claim:power-lowtheta-interaction
  notes: 'On the 3 to 4 Hz mean (O2 reading b), the lesioned hemifield gives a group by hemisphere cluster
    over AF7, F5, F7, FT7 and FC5 at 12 to 352 ms of processing, p = 0.040 (the paper''s 0.04), with the
    patients'' index below the controls'' (-1.79 against 0.27 over the segment); the intact hemifield''s
    cluster over F5-F7-FT7-FC5 at 461 to 578 ms has p = 0.134 (paper 0.036), though its index differs
    as much (-1.91 against 0.29). On channels by frequency by time (reading a, as tfr_stat_group_hem.m
    runs it) neither hemifield is significant (p = 0.508 and 0.834; 0.502 and 0.826 on 2 to 40 Hz, the
    code''s frequencies), though the leading cluster lies at 3 to 5 Hz in the same five channels. Variants,
    reading b: coding B p = 0.040 and 0.114; coding S1 (patients'' hemifields swapped) 0.174 and 0.022;
    the matched window reading 0.044 (first processing piece, lesioned hemifield) and at least 0.212 otherwise;
    the processing-trial selection of tfr_compute.m 0.056 and 1.000. Under FieldTrip''s window rule there
    is no value at 3 to 4 Hz.'
  deviations:
  - Assumption, window edges. The padded windows are adopted; the padding bias is the same in both homologs,
    so it largely cancels in the hemisphere index, and the matched reading, which removes it, gives the
    same pattern (one hemifield).
  - Assumption, O2. The readings differ (reading a not significant in either hemifield). Reading b is
[... 51 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/johnson-2017; cat > $TMPDIR/nbedit.py <<'EOF'
import json,sys
P='entries/johnson-2017/reproduce_johnson_2017.ipynb'
def load(): return json.load(open(P))
def save(nb):
    with open(P,'w') as f: json.dump(nb,f,indent=1,ensure_ascii=False); f.write('\n')
def src(nb,i): return ''.join(nb['cells'][i]['source'])
def setsrc(nb,i,s):
    lines=s.split('\n'); nb['cells'][i]['source']=[l+'\n' for l in lines[:-1]]+([lines[-1]] if lines[-1] else [])
def rep(nb,i,old,new):
    s=src(nb,i); assert s.count(old)==1,(i,old[:60],s.count(old)); setsrc(nb,i,s.replace(old,new))
EOF
head -c 300 reproduce_johnson_2017.ipynb; python - <<'EOF'
import sys; sys.path.insert(0,'/tmp'); 
EOF
```

```
{
 "cells": [
  {
   "cell_type": "markdown",
   "id": "c569babc",
   "metadata": {},
   "source": [
    "# Reproducing Johnson et al. (2017) on CRCNS pfc-5\n",
    "\n",
    "**Paper.** Johnson, Dewar, Solbakk, Endestad, Meling & Knight (2017), \"Bidirectional\n",
    "Frontoparietal Oscillatory Sy
```

**Agent calls Bash**

```bash
cd entries/johnson-2017; tail -c 50 reproduce_johnson_2017.ipynb | od -c | tail -3; PYTHONPATH=$TMPDIR python - <<'EOF'
from nbedit import *
nb=load()
rep(nb,6,"""trial type (identity or relation) as a second label.""","""trial type (identity or relation) as a second label; and (c) the hemifield of the trial
table's previous and next trial (the neighbouring rows of the same file), decoded in the same
way, which would be decodable if the labels were shifted by one trial against the data.""")
rep(nb,7,"""              f"subjects' AUC range {A_.min():.2f} to {A_.max():.2f}")""","""              f"subjects' AUC range {A_.min():.2f} to {A_.max():.2f}")
# (3c) the hemifield of the previous and the next trial of the trial table, decoded the same way
for nm in ("prev", "next"):
    print(f"(3c) {nm} trial: trials with one {int(sum(R[s][f'lag_{nm}_n'] for s in CTRL + PFC))} of "
          f"{sum(len(R[s]['encmain_trialinfo']) for s in CTRL + PFC)}; it has the trial's own hemifield in a fraction "
          f"{np.mean([R[s][f'lag_{nm}_same'] for s in CTRL + PFC]):.3f} (subject mean)")
    for seg, n_w in (("enc", 14), ("proc", 8), ("pre", 4)):
        A_ = np.stack([R[s][f"dec_{seg}_vhf_{nm}"][:n_w] for s in CTRL + PFC])
        t_, p_ = stats.ttest_1samp(A_, 0.5)
        print(f"     {seg:4s} vhf of {nm} trial: mean AUC per 100 ms window {np.round(A_.mean(0), 3)}")
        print(f"     {'':4s} {'':16s} t(33) against 0.5 {np.round(t_, 1)}; windows with p < 0.05/{n_w}: {int((p_ < 0.05 / n_w).sum())}")""")
save(nb)
EOF
git diff --stat reproduce_johnson_2017.ipynb
```

```
0000040   o   r   m   a   t   _   m   i   n   o   r   "   :       5  \n
0000060   }  \n
0000062
 entries/johnson-2017/reproduce_johnson_2017.ipynb | 16 ++++++++++++++--
 1 file changed, 14 insertions(+), 2 deletions(-)
```

**Agent calls Bash**

```bash
cd  date -u; python tools/entry.py all entries/johnson-2017 2>&1 | tail -15; date -u
```

```
Tue Dec  8 07:40:46 UTC 2026
Installed kernelspec registry-johnson-2017 in executed/johnson-2017/.venv/share/jupyter/kernels/registry-johnson-2017
0 error(s)
pass  reproduce_johnson_2017.ipynb  (1756 s)
Tue Dec  8 08:10:12 UTC 2026
```

**Agent calls Bash**

```bash
cd  python $TMPDIR/show.py executed/johnson-2017/reproduce_johnson_2017.ipynb 7 | sed -n '/--- out/,$p'
```

```
--- out
(2) encoding-maintenance: threshold |t| > 3.64; first time above it 656 ms; peak |t| 5.9 at 684 ms
     0-  60 ms: max |t| = 1.1
    60- 120 ms: max |t| = 1.9
   120- 200 ms: max |t| = 2.0
   200- 280 ms: max |t| = 1.9
   280- 400 ms: max |t| = 2.1
   400- 800 ms: max |t| = 5.9
   800-1500 ms: max |t| = 5.7

--- out
    processing: threshold 2.94; first time above it 20 ms; peak |t| 8.2 at 836 ms

--- out
(3a) lateralised posterior ERP, 14 patients: threshold |t| > 4.14; points above it: 0; max |t| 2.60 at 1035 ms
     max |t| per 100 ms: [1.4 1.6 2.  1.6 1.9 1.1 2.2 1.9 1.9 1.8 2.6 2.  2.3 0.9 2.2]
(3b) enc  vhf : mean AUC per 100 ms window [0.533 0.515 0.515 0.534 0.513 0.521 0.517 0.489 0.504 0.495 0.52  0.509
 0.5   0.506]
                t(33) against 0.5 [ 2.7  1.1  1.4  2.9  1.3  2.5  1.2 -1.   0.4 -0.5  2.   0.9 -0.   0.4]; windows with p < 0.05/14: 0; subjects' AUC range 0.31 to 0.74
(3b) enc  type: mean AUC per 100 ms window [0.5   0.496 0.497 0.505 0.507 0.506 0.497 0.49  0.492 0.517 0.495 0.516
[... 26 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/johnson-2017; PYTHONPATH=$TMPDIR python - <<'EOF'
from nbedit import *
nb=load()
rep(nb,8,"""though hemifields are not blocked across trials. Whether""","""though hemifields are not blocked across trials. The labels are not shifted by one trial: the
hemifield of the previous or the next trial (the same as the trial's own in a fraction 0.499 and
0.498, so independent of it) is not decoded from any segment (mean AUC 0.485 to 0.520, no window
passes). Whether""")
rep(nb,8,"""ERP, power and PSI time windows below rest on the Methods' definition of the segments. This
is recorded as a finding.""","""ERP, power and PSI time windows below rest on the Methods' definition of the segments, an
assumption. If the segment started about 550 ms before the first stimulus, the first posterior
response (656 ms) would fall about 100 ms after it, and the windows called maintenance below
(after 400 ms) would partly lie in encoding. The hemifield labels are also open: the tests split
by hemifield rest on the labels lining up with the stimuli, which the decoding could not show.
This is recorded as a finding.""")
rep(nb,9,"""patients (all those with one trial table).""","""patients, pfc01 to pfc09 (pfc03, recorded in two blocks, has nearly the same accuracy in both
hemifields and matches either; pfc10 to pfc14, four of them recorded in two blocks, match
neither within 0.006).""")
rep(nb,22,"""the 8 misses are the 4 patients recorded in two blocks (pfc10 to pfc13, differences 0.028 to 0.098).""","""the 8 misses are the values of pfc10 to pfc13 (differences 0.028 to 0.098), four of the five patients recorded in two blocks; the fifth, pfc03, matches.""")
rep(nb,22,"""pfc14 has one table of 183 rows.""","""pfc14 has one table of 183 rows and matches within 0.02 (differences 0.018 and -0.004).""")
setsrc(nb,31,"""**Result: not reproduced (the outcome verified in round 2), with a proposed change to reproduced.** The criterion judges the claim on the paper's test, the fitglme model of Table S3 (third model), in which hemifield and condition enter as numbers (condition has one degree of freedom) and so as the data code them: hemifield 1/2 (`data_derived.mat`'s 1 intact, 2 lesioned) and condition 1 to 3. On those codes every effect has p > 0.05 under both model readings of claim accuracy-patients-impaired: linear hemifield p = 0.915, condition F(1,200) = 0.27, p = 0.602, interaction p = 0.715; binomial logit hemifield F = 0.11, p = 0.743, condition F = 2.32, p = 0.129, interaction F = 0.62, p = 0.432 (Table S3: 0.46, 1.74 and 0.39). With hemifield coded 0/1 the linear model also passes (condition p = 0.094) and the binomial model does not (condition F = 20.71, p < 0.001). The outcome recorded in round 1 instead tested main effects with centred predictors, which replaces the criterion's test, so this revision proposes reproduced, on the paper's test with the data's codes; round 2 fixed the outcome, so the change waits for a third verification round.

The centred models, which test the sentence "accuracy does not differ between conditions" as main effects, do find a condition effect: p = 0.007 linear (F = 7.55) and p < 0.001 binomial (F = 50.46), and with condition as a factor the spatial condition differs from identity (p < 0.001); subject mean accuracy is 0.879, 0.956 and 0.922 in the identity, spatial and temporal conditions. Hemifield (p = 0.540 linear, 0.252 binomial) and the interaction (p = 0.715, 0.427) do not differ under them. This is recorded as a finding. Coding B gives condition p = 0.022 (0/1) and 0.007 (centred), coding S1 0.004 and 0.006. In the full model condition has p = 0.038 (linear, 0/1) and 0.183 (linear, 1/2).""")
rep(nb,36,"""**Result: reproduced under coding A (assumption: the descriptor's hemifield coding).**""","""**Result: reproduced under coding A (assumptions: the descriptor's hemifield coding, and the Methods' segment clock).**""")
rep(nb,36,"""The clock check above could not confirm that clock.""","""The clock check above could not confirm that clock, and the "after 400 ms" condition rests on it: the posterior cluster (754 to 863 ms) begins about 100 ms after the first posterior response the data show (656 ms, peak 684 ms), so if the segment started about 550 ms before the stimulus, both clusters would lie in encoding.""")
rep(nb,42,"""so the claim fails under that coding.""","""so the claim fails under that coding. The hemifield split also rests on the labels lining up with the stimuli, which the clock check could not show.""")
rep(nb,59,"""and the trial selection of `tfr_compute.m` 0.056 and 1.000 (reading b).""","""and the trial selection of `tfr_compute.m` 0.056 and 1.000 (reading b). The hemifield split and the processing window rest on the labels and the segment clock, which the clock check could not confirm.""")
rep(nb,65,"""**Calibration of the PSI readings.** Only Nolte's PSI gives a Z close to a Z: on white noise
its sd is 1.22 and 1.35 (9 and 11% of pairs beyond 1.96), and on the shuffled-trial surrogate of
these recordings 1.32 and 1.39 (13 and 14%), against 1.26 and 1.46 on the data themselves. The
trialwise and literal readings, the structure of `psianalysis.m`, give sd 33 to 104 under every
null, with 79 to 94% of pairs beyond 1.96,""","""**Calibration of the PSI readings.** Only Nolte's PSI gives a Z close to a Z, though not
exactly one: on white noise its sd is 1.22 and 1.35 (9 and 11% of pairs beyond 1.96, against 5%
for a Z), and on the shuffled-trial surrogate of these recordings 1.32 and 1.39 (13 and 14%),
against 1.26 and 1.46 (9 and 19%) on the data themselves, so its 1.96 threshold is liberal. The
trialwise and literal readings, the structure of `psianalysis.m`, give sd 33 to 104 under the
nulls (white noise and the surrogate) and 36 to 106 on the data, with 79 to 94% of pairs beyond
1.96,""")
save(nb)
EOF
```

```
(Bash completed with no output)
```

**Agent calls Bash**

```bash
cd entries/johnson-2017; PYTHONPATH=$TMPDIR python - <<'EOF'
from nbedit import *
nb=load()
rep(nb,86,"| accuracy-no-hemifield-condition-effect | not reproduced | yes (main effects, centred predictors) |",
 "| accuracy-no-hemifield-condition-effect | not reproduced (proposed: reproduced, on the paper's test with the data's codes) | yes (main effects, centred predictors; the proposed outcome rests on none) |")
rep(nb,86,"| erp-lesioned-maintenance | reproduced | yes (hemifield coding A) |","| erp-lesioned-maintenance | reproduced | yes (hemifield coding A; the Methods' segment clock) |")
rep(nb,86,"""main effects with centred predictors for the accuracy
model;""","""main effects with centred predictors for the accuracy
model in the verified outcome (this revision proposes the paper's raw-coded test instead, as the
criterion names it); the Methods' segment clock, which the data could not confirm;""")
rep(nb,86,"""hemifield 1 in the 9 patients with one trial table, which""","""hemifield 1 in 9 of the 14 patients (pfc01 to pfc09), which""")
rep(nb,86,"""- The stimulus hemifield cannot be decoded from the encoding-maintenance or processing segments
  and gives no lateralised posterior ERP, and the posterior ERP shows no response before 656 ms,""","""- The stimulus hemifield cannot be decoded from the encoding-maintenance or processing segments
  (nor can the previous or next trial's), gives no lateralised posterior ERP in the 14 patients
  (the controls' swaps are not recorded, so theirs was not tested), and the posterior ERP shows
  no response before 656 ms, while the pretrial segment decodes the hemifield slightly above
  chance,""")
rep(nb,86,"""  mean of per-trial phase slopes on a null from the trial-averaged coherency; its Z has an sd of
  33 to 104 on white noise and on shuffled-trial surrogates of these data, and""","""  mean of per-trial phase slopes on a null from the trial-averaged coherency; its Z has an sd of
  33 to 104 on white noise and on shuffled-trial surrogates of these data (36 to 106 on the data),
  and""")
rep(nb,86,"""For 4 of these
  patients the docs summary and Table S1 accuracies do not match the two tables.""","""For 4 of these
  patients (pfc10 to pfc13) the docs summary and Table S1 accuracies do not match the two tables.
- The paper's accuracy model (fitglme on numeric codes) tests each effect where the other codes
  are 0; with centred predictors condition differs (p = 0.007 linear, p < 0.001 binomial).""")
save(nb)
EOF
cd ..; python tools/entry.py check entries/johnson-2017 2>&1 | tail -3
```

```
python: can't open file 'entries/tools/entry.py': [Errno 2] No such file or directory
```

**Agent calls Bash**

```bash
cd  sed -n 40,52p entries/johnson-2017/frontoparietal.py
```

```
(reading "nolte": coherency of the trial-averaged cross-spectrum). psianalysis.m (0.61; the
    0.60 version computes the first time point only) instead averages per-trial phase slopes
    and multiplies the Fourier coefficients without a complex conjugate; reading "trialwise"
    follows its structure with the conjugate, reading "literal" follows it as written. The null
    shuffles the frequency bins and recomputes PSI (Methods); psianalysis.m draws two
    independent permutations, which "trialwise" and "literal" follow. Only "nolte" gives a Z
    with an sd near 1 under nulls (white noise; trials shuffled per channel, the psisurr_ keys),
    so it is the reading adopted for the claims' Z thresholds.
  * The code's selection of processing trials (tfr_compute.m, erp_compute.m: encmain indices
    applied to proc as stored) is kept as a variant (erp_proc_codeidx_*, tfr_proc_codeidx_*).
    psi_compute.m selects with proc's own trialinfo (subtracterp.m), which matches its data.
- Clock check (decode_auc): cross-validated decoding of the hemifield and trial type from single
  trials in 100 ms windows; a standard choice of classifier, not a measure of the paper.
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
p='entries/johnson-2017/frontoparietal.py'
s=open(p).read()
a='''Only "nolte" gives a Z
    with an sd near 1 under nulls (white noise; trials shuffled per channel, the psisurr_ keys),
    so it is the reading adopted for the claims' Z thresholds.'''
b='''Only "nolte" gives a Z
    close to calibrated under nulls (white noise; trials shuffled per channel, the psisurr_ keys):
    sd 1.2 to 1.4, with 9 to 14% of |Z| above 1.96 against 5%, so its threshold is liberal; the
    others have sd 33 to 104. It is the reading adopted for the claims' Z thresholds.'''
c='''- Clock check (decode_auc): cross-validated decoding of the hemifield and trial type from single
  trials in 100 ms windows;'''
d='''- Clock check (decode_auc): cross-validated decoding of the hemifield and trial type from single
  trials in 100 ms windows, and of the previous and next trial's hemifield (labels shifted by one);'''
assert s.count(a)==1 and s.count(c)==1
open(p,'w').write(s.replace(a,b).replace(c,d))
EOF
python tools/entry.py check entries/johnson-2017 2>&1 | tail -3; date -u
```

```
0 error(s)
Tue Dec  8 08:10:55 UTC 2026
```

**Agent calls Bash**

```bash
cd  sed -n 217,234p attempts/johnson-2017-01.yaml; sed -n 454,500p attempts/johnson-2017-01.yaml
```

```
- claim: erp-intact-none
  outcome: reproduced
  notebook: reproduce_johnson_2017.ipynb
  output: claim:erp-intact-none
  notes: 'For the intact hemifield no cluster has p < 0.05 under coding A: encoding-maintenance main effect
    smallest p = 0.554, processing main effect 0.126, processing group by hemisphere 0.188; 0.518, 0.180
    and 0.706 under coding B. The paper gives pcluster > 0.33; two tests here fall below 0.33. Under coding
    S1, which swaps the patients'' hemifields, the processing group by hemisphere test has a cluster over
    Fp1-AF7-AF3-F3-F5-F7-FT7-FC5 at 105 to 160 ms, p = 0.022.'
  deviations:
  - Assumption, hemifield coding. The descriptor's coding (derived hemifield 2 lesioned in every subject,
    coding A) is adopted, as it reproduces the paper's trial counts to the trial (claim cohort-and-trials);
    codings B (left/right) and S1 (the docs summary file's) are shown and give different outcomes.
  - The analysis runs in Python, not MATLAB and FieldTrip (release 20151205); mtmconvol, mtmfft, the FIR
    low-pass, the cluster test (maxsum, minnbchan 2, correcttail prob) and the models are reimplemented
    from FieldTrip's code at commit b3909bfecc5273652756ed2e41f84e9195f96186 and the paper's scripts.
  assumed: true
- claim: baseline-spectral-interaction
- claim: psi-alphabeta-bottomup
  outcome: not_reproduced
[... 45 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n "Segment clock" attempts/johnson-2017-01.yaml | head -20; sed -n 143,147p attempts/johnson-2017-01.yaml
```

```
186:  - 'Segment clock. Time 0 of the encoding-maintenance segment is taken as the first stimulus onset and
209:  - 'Segment clock. Time 0 of the encoding-maintenance segment is taken as the first stimulus onset and
362:  - 'Segment clock. Time 0 of the encoding-maintenance segment is taken as the first stimulus onset and
389:  - 'Segment clock. Time 0 of the encoding-maintenance segment is taken as the first stimulus onset and
421:  - 'Segment clock. Time 0 of the encoding-maintenance segment is taken as the first stimulus onset and
473:  - 'Segment clock. Time 0 of the encoding-maintenance segment is taken as the first stimulus onset and
- claim: accuracy-no-hemifield-condition-effect
  outcome: not_reproduced
  notebook: reproduce_johnson_2017.ipynb
  output: claim:accuracy-no-hemifield-condition-effect
  notes: 'With the hemifield and condition main effects (predictors centred), condition differs: linear
```

**Agent calls Bash**

```bash
cd  head -c 1500 transcripts/johnson-2017/verifier-2.md; echo; sed -n '/### Round 2/,/### Round 3/p' docs/protocol.md
```

````
# johnson-2017 · verifier-2 · run 48004160045

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  ls -la; ls paper; cat round-1-report.md
```

```
total 536
drwxr-xr-x 6 runner runner    4096 Dec  8 07:22 .
drwxr-xr-x 8 runner runner    4096 Dec  8 07:22 ..
crw-rw-rw- 1 nobody nogroup   1, 3 Dec  8 06:39 .bash_profile
crw-rw-rw- 1 nobody nogroup   1, 3 Dec  8 06:39 .bashrc
drwxr-xr-x 5 runner runner    4096 Dec  8 07:22 .claude
-rw-r--r-- 1 runner runner       0 Dec  8 07:22 .env
-rw-r--r-- 1 runner runner       0 Dec  8 07:22 .env.development
-rw-r--r-- 1 runner runner       0 Dec  8 07:22 .env.development.local
[... 22 more lines not kept]
````

**Agent**

Now the record edits.

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/rec.py <<'PYEOF'
import re, yaml
P='attempts/johnson-2017-01.yaml'
s=open(P).read()
head, rest = s.split('\noutcomes:\n',1)
outs, tail = rest.split('\nfindings:\n',1)
blocks = outs.split('\n- claim: ')
B = {b.split('\n',1)[0].replace('- claim: ',''): i for i,b in enumerate(blocks)}
def rep_in(cid, old, new, count=1):
    i=B[cid]; assert blocks[i].count(old)==count,(cid,old[:60],blocks[i].count(old)); blocks[i]=blocks[i].replace(old,new)
# table-s1
rep_in('table-s1-patient-accuracy', """The 8 misses are
    the 4 patients recorded in two blocks, pfc10 to pfc13 (|differences| 0.028 to 0.098); their two trial
    tables hold""", """The 8 misses are
    the values of pfc10 to pfc13 (|differences| 0.028 to 0.098), four of the five patients recorded in
    two blocks (the fifth, pfc03, matches); their two trial tables hold""")
rep_in('table-s1-patient-accuracy', """so the misses do not come from missing rows.""", """so the misses do not come from missing rows. pfc14, with one table, matches within 0.02.""")
# accuracy-no-hemifield
rep_in('accuracy-no-hemifield-condition-effect', """    linear, 0/1: condition p = 0.038.'
""", """    linear, 0/1: condition p = 0.038. On the paper''s test with the data''s codes (hemifield 1/2, condition
    1 to 3), as the criterion names it, every p > 0.05 under both model readings: linear hemifield p =
    0.915, condition F(1,200) = 0.27, p = 0.602, interaction p = 0.715; binomial logit hemifield F = 0.11,
    p = 0.743, condition F = 2.32, p = 0.129, interaction F = 0.62, p = 0.432 (Table S3 0.46, 1.74, 0.39).
    The outcome stays as verified in round 2; a change to reproduced is proposed.'
""")
rep_in('accuracy-no-hemifield-condition-effect', """  assumed: true
""", """  assumed: true
  proposed:
    outcome: reproduced
    reason: The criterion judges the claim on the paper's test, the fitglme model of Table S3 (third model)
      with numeric predictors, condition with one degree of freedom, and so with the data's own codes (hemifield
      1/2, condition 1 to 3). On those codes every effect has p > 0.05 in the linear model (condition p
      = 0.602) and in the binomial logit model (condition F = 2.32, p = 0.129; interaction F = 0.62), the
      F values closest to Table S3 (1.74 and 0.39). The recorded outcome rested on centred predictors, which
      replace the criterion's test rather than fill a gap in it, as the round-2 verifier found. The centred
      result (condition p = 0.007 linear, p < 0.001 binomial) is kept as a finding. Shown in the notebook,
      claim accuracy-no-hemifield-condition-effect.
""")
# erp-lesioned clock assumption
rep_in('erp-lesioned-maintenance', """  - 'Segment clock. Time 0 of the encoding-maintenance segment is taken as the first stimulus onset and
    of the processing segment as the test prompt offset, as the Methods define them (STAR Methods, Spatial
    Transformation, "1,500-ms encoding-maintenance interval extending from the onset of the first stimulus").
    The data could not confirm it: the stimulus hemifield is not decodable from either segment and the
    posterior ERP departs from zero only at 656 ms.'""", """  - 'Assumption, segment clock. Time 0 of the encoding-maintenance segment is taken as the first stimulus
    onset, as the Methods define it (STAR Methods, Spatial Transformation, "1,500-ms encoding-maintenance
    interval extending from the onset of the first stimulus"), and the criterion''s "after 400 ms" is read
    on that clock. The data could not confirm it and argue against it: the stimulus hemifield is not decodable
    from either segment (nor the previous or next trial''s), and the posterior ERP departs from zero only
    at 656 ms (peak 684 ms), so the posterior cluster (754 to 863 ms) begins about 100 ms after the first
    posterior response the data show. If the segment started about 550 ms before the stimulus, both clusters
    would lie in encoding and the claim would not hold as the criterion states it. The Methods'' clock
    is adopted as the only documented one.'""")
rep_in('erp-lesioned-maintenance', """    match the paper's channels; on the Methods' clock they lie about 350 to 490 ms into maintenance, but
    that clock could not be confirmed from the data (clock check).""", """    match the paper's channels; on the Methods' clock they lie about 350 to 490 ms into maintenance, but
    that clock could not be confirmed from the data (clock check), and the outcome rests on it as an assumption.""")
rep_in('erp-intact-none', """    Fp1-AF7-AF3-F3-F5-F7-FT7-FC5 at 105 to 160 ms, p = 0.022.'""", """    Fp1-AF7-AF3-F3-F5-F7-FT7-FC5 at 105 to 160 ms, p = 0.022. The hemifield split rests on the trial labels
    lining up with the stimuli, which the clock check could not show (the hemifield is not decodable from
    the task segments).'""")
rep_in('power-lowtheta-interaction', """    is no value at 3 to 4 Hz.'""", """    is no value at 3 to 4 Hz. The hemifield split and the processing window rest on the trial labels and
    the segment clock, which the clock check could not confirm.'""")
rep_in('power-lowtheta-interaction', """  - The analysis runs in Python""", """  - 'Segment clock. Time 0 of the processing segment is taken as the test prompt offset, as the Methods
    define it; the data could not confirm it (clock check), nor that the hemifield labels line up with
    the stimuli. Every coding gives the same outcome.'
  - The analysis runs in Python""")
# PSI deviations, all blocks
for cid in list(B):
    i=B[cid]
    blocks[i]=blocks[i].replace("""is the only reading whose Z has an sd near 1 under
    nulls (1.22 to 1.46 on white noise, on shuffled-trial surrogates and on the data).""", """is the only reading whose Z is close to calibrated
    (sd 1.22 to 1.39 on white noise and on shuffled-trial surrogates, 1.26 and 1.46 on the data), though
    9 to 19% of pairs pass |Z| > 1.96 against 5%, so its threshold is liberal.""").replace("""their Z has an sd of 33 to 104 under
    the same nulls,""", """their Z has an sd of 33 to 104 under
    those nulls and 36 to 106 on the data,""")
outs='\n- claim: '.join(blocks)
# findings
rep=[("""S1's) gives the patients' lesioned-hemifield accuracy as that of trial-table hemifield 1 in all 9
    single-block patients, left- and right-lesioned,""", """S1's) gives the patients' lesioned-hemifield accuracy as that of trial-table hemifield 1 in 9 of 14
    patients (pfc01 to pfc09, left- and right-lesioned; pfc03's two hemifields have nearly equal accuracy),"""),
("""ctrl08's first table has 240 rows of which 117 are empty)""", """ctrl08's first table has 123 rows numbered 1 to 240)"""),
("""For 4 of these
    patients the docs summary""", """For 4 of these
    patients (pfc10 to pfc13) the docs summary"""),
("""In the pretrial segment, before the
    start screen, the hemifield is decoded slightly above chance (mean AUC 0.534 to 0.554), though hemifields
    are not blocked across trials.""", """The hemifield of the previous or next trial
    is not decoded either (mean AUC 0.485 to 0.520), so the labels are not shifted by one trial. In the
    pretrial segment, before the start screen, the hemifield is decoded slightly above chance (mean AUC
    0.534 to 0.554), though hemifields are not blocked across trials. Either the time axis or the labels
    may not line up with the stimuli."""),
("""    its Z has an sd of 33 to 104 on white noise and on trial-shuffled surrogates of these data, with 79""", """    its Z has an sd of 33 to 104 on white noise and on trial-shuffled surrogates of these data (36 to 106
    on the data), with 79"""),
]
for a,b in rep:
    assert tail.count(a)==1,a[:50]; tail=tail.replace(a,b)
fv, ver = tail.split('\nverifications:\n',1)
fv += """
- kind: other
  statement: The paper's accuracy model (fitglme with numeric hemifield and condition codes and their interaction,
    Table S3) tests each main effect where the other code is 0, not as a difference averaged over the other
    factor. With centred predictors condition differs (linear F(1,200) = 7.55, p = 0.007; binomial logit
    F = 50.46, p < 0.001); subject mean accuracy is 0.879, 0.956 and 0.922 in the identity, spatial and
    temporal conditions, where the paper reports no difference between conditions.
"""
s2 = head+'\noutcomes:\n'+outs+'\nfindings:\n'+fv+'\nverifications:\n'+ver
open(P,'w').write(s2)
yaml.safe_load(open(P))
print('ok')
PYEOF
python $TMPDIR/rec.py
```

```
Exit code 1
Traceback (most recent call last):
  File "/tmp/claude-1001/rec.py", line 25, in <module>
    rep_in('accuracy-no-hemifield-condition-effect', """  assumed: true
    ~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    """, """  assumed: true
    ^^^^^^^^^^^^^^^^^^^^^^^
    ...<9 lines>...
          claim accuracy-no-hemifield-condition-effect.
          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    """)
    ^^^^
  File "/tmp/claude-1001/rec.py", line 9, in rep_in
    i=B[cid]; assert blocks[i].count(old)==count,(cid,old[:60],blocks[i].count(old)); blocks[i]=blocks[i].replace(old,new)
                     ^^^^^^^^^^^^^^^^^^^^^^^^^^^
AssertionError: ('accuracy-no-hemifield-condition-effect', '  assumed: true\n', 0)
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import os
p=os.environ['TMPDIR']+'/rec.py'
s=open(p).read()
s=s.replace('''rep_in('accuracy-no-hemifield-condition-effect', """  assumed: true
""", """  assumed: true
  proposed:''','''rep_in('accuracy-no-hemifield-condition-effect', """  assumed: true""", """  assumed: true
  proposed:''')
s=s.replace('''      claim accuracy-no-hemifield-condition-effect.
""")''','''      claim accuracy-no-hemifield-condition-effect.""")''')
open(p,'w').write(s)
EOF
git diff --stat attempts/; python $TMPDIR/rec.py && git diff --stat attempts/
```

```
ok
 attempts/johnson-2017-01.yaml | 116 ++++++++++++++++++++++++++++--------------
 1 file changed, 78 insertions(+), 38 deletions(-)
```

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/ver.py <<'PYEOF'
import yaml
P='attempts/johnson-2017-01.yaml'
s=open(P).read()
def r(a,b):
    global s
    assert s.count(a)==1,(a[:70],s.count(a)); s=s.replace(a,b)
r("""      show it (problem 12: the paper''s labels are inconsistent with each other).'""",
  """      show it. Problem 12: Table S1 matches only under coding S1, the opposite of coding A used for the
      trial counts and the EEG; the paper''s labels are inconsistent with each other.'""")
P8 = " Problem 8: the archive has psi_compute_ver_0_60.m and psianalysis_ver_0_60.m, the version in use at publication (the 0.61 update is dated May 2018); the notebook follows 0.61 and never reads 0.60."
P1 = " Problem 1: the notebook's own check finds no posterior evoked response between 0 and 400 ms and a first significant point at 656 ms, which contradicts t = 0 being the first stimulus onset, yet the analysis uses that clock for the \"after 400 ms\" ERP criterion, the PSI window at 400 ms and the power encoding window of 0-400 ms."
P6 = " Problem 6: coding A is well supported, as it reproduces the trial counts exactly, but the N1 check suggests the derived code is raw left/right on swapped channels (positive in 11 of 20 controls, 6 of 7 left-lesioned and 2 of 7 right-lesioned patients); the coding could change power-lowtheta, whose two hemifields disagree."
d = yaml.safe_load(s)
rs = {x['claim']: x for x in d['verifications'][0]['results']}
# add to reasons by editing the parsed text: find each reason string in file is hard; rebuild via yaml dump of the verifications section
add = {
 'psi-deltatheta-bottomup-encoding': P1 + P8,
 'psi-deltatheta-pfc-lead-controls': P8,
 'psi-deltatheta-group-clusters': P8,
 'psi-network-degree': P8,
 'psi-alphabeta-bottomup': P8,
 'psi-alphabeta-no-group-effect': P8,
 'power-anterior-theta-controls': P1,
 'power-lowtheta-interaction': P6,
}
for k,v in add.items():
    rs[k]['reason'] = rs[k]['reason'].rstrip() + v
head = s.split('\nverifications:\n')[0]
open(P,'w').write(head + '\n' + yaml.safe_dump({'verifications': d['verifications']}, sort_keys=False, width=105, allow_unicode=True))
print('ok')
PYEOF
python $TMPDIR/ver.py; git diff attempts/ | sed -n '/^@@.*verifications\|verifications:/,$p' | head -80
```

```
ok
 verifications:
 - date: '2026-11-09'
   kind: agent
   by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
-  reviewed: 'Round 1: the first executed notebook with the conclusion cells and the summary removed, the
-    helper module and the claims file, with the paper''s full text. The verifier read the archive listing
-    (S3 pfc-5/live/) and tested the helpers on synthetic data; it had no attempt record.'
+  reviewed: 'Round 1: the first executed notebook with the conclusion cells and the summary removed, the helper
+    module and the claims file, with the paper''s full text. The verifier read the archive listing (S3 pfc-5/live/)
+    and tested the helpers on synthetic data; it had no attempt record.'
   results:
   - claim: cohort-and-trials
     agrees: true
     outcome: reproduced
-    reason: 'Cell 11: 14 patients and 20 controls; under coding A with all kept trials, 187.3 trials per
-      subject, lesioned hemifield 94.4 +- 21.1 [55-119], intact 93.0 +- 22.1 [51-120]. This matches the
-      paper exactly.'
+    reason: 'Cell 11: 14 patients and 20 controls; under coding A with all kept trials, 187.3 trials per subject,
+      lesioned hemifield 94.4 +- 21.1 [55-119], intact 93.0 +- 22.1 [51-120]. This matches the paper exactly.'
[... 61 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import yaml
P='attempts/johnson-2017-01.yaml'
s=open(P).read(); d=yaml.safe_load(s)
head=s.split('\nverifications:\n')[0]
open(P,'w').write(head + '\n' + yaml.safe_dump({'verifications': d['verifications']}, sort_keys=False, width=100, allow_unicode=True))
EOF
git diff --stat attempts/
```

```
attempts/johnson-2017-01.yaml | 164 +++++++++++++++++++++++++++++-------------
 1 file changed, 114 insertions(+), 50 deletions(-)
```

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/r2.py <<'PYEOF'
import yaml
P='attempts/johnson-2017-01.yaml'
s=open(P).read(); d=yaml.safe_load(s)
NC='No change.'
PSI_TXT = ("The PSI deviation says the code's PSI readings give \"sd of 33 to 104 under the same nulls\", where those "
           "nulls include the data; on the data the literal delta-theta Z has sd 106.11 (cell 64). Nolte's Z called "
           "\"sd near 1\" is generous: 9-19% of pairs have |Z| > 1.96, and 12% of baseline connections count as true. "
           "No outcome changes.")
PSI_RESP = ("The deviation now gives sd 33 to 104 under the nulls (white noise and the surrogate) and 36 to 106 on the "
            "data, and calls Nolte's Z close to calibrated, with 9 to 19% of pairs beyond 1.96 against 5%, so its "
            "threshold is liberal; the same correction is made in the calibration conclusion (cell 65), the helper's "
            "docstring, the Summary and the code_mismatch finding. Outcome unchanged.")
DT = ("Under Nolte's PSI, Z cannot reach +-9 (largest |Z| 2.87 on the surrogate). These outcomes therefore rest on "
      "direction alone. That is still a fair verdict, because the group means are about 0 (-0.21 to 0.12). ")
CLOCK = ("Remaining point 1: the stimulus hemifield cannot be decoded at any point of either task segment and no "
         "lateralised posterior ERP appears, yet the pretrial segment, recorded before the stimuli, decodes the "
         "hemifield above chance in all 4 windows (cell 7). So either the time axis or the trial labels may not "
         "line up with the stimuli. This bears on every hemifield-split outcome.")
res = [
 ('cohort-and-trials', True, 'reproduced', 'Agrees with the outcome; the conclusion matches its cell (cell 13).', NC),
 ('demographics-matched', True, 'reproduced', 'Agrees with the outcome; the conclusion matches its cell (cell 16).', NC),
 ('patient-factors-no-effect', True, 'reproduced', 'Agrees with the outcome; the conclusion matches its cell (cell 19).', NC),
 ('table-s1-patient-accuracy', True, 'partially_reproduced',
  "Cell 22 and the record's notes call the misses \"the 4 patients recorded in two blocks (pfc10 to pfc13)\". Five "
  "patients were recorded in two blocks, and pfc03 matches. Cell 9 and the Summary say the docs file matches "
  "hemifield 1 in the 9 patients with one trial table, and the metadata_error finding \"in all 9 single-block "
  "patients\"; cell 5 shows the 9 matches are pfc01-pfc09, pfc03 has two trial tables, and pfc14 has one table and "
  "does not match (0.838 against 0.82). The finding's \"ctrl08's first table has 240 rows of which 117 are empty\" "
  "is not printed; cell 5 prints 123 rows numbered 1 to 240. In the round-1 reason, the added \"(problem 12: the "
  "paper's labels are inconsistent with each other)\" presents problem 12 as the explanation for the pfc10-14 "
  "misses; problem 12 was that Table S1 matches only under coding S1, the opposite of coding A.",
  "Corrected in cell 22 and the notes (pfc10 to pfc13, four of the five patients recorded in two blocks; pfc03 "
  "matches; pfc14 matches within 0.02), in cell 9, the Summary and the metadata_error finding (9 of 14 patients, "
  "pfc01 to pfc09; pfc03 matches either hemifield, its accuracies being nearly equal; pfc10 to pfc14 match "
  "neither), and in the metadata_insufficient finding (ctrl08's first table has 123 rows numbered 1 to 240). The "
  "round-1 reason now states problem 12 as the verifier gave it. Outcome unchanged."),
 ('accuracy-patients-impaired', True, 'reproduced', 'Agrees with the outcome; the conclusion matches its cell (cell 25).', NC),
 ('patients-above-chance', True, 'reproduced', 'Agrees with the outcome; the conclusion matches its cell (cell 28).', NC),
 ('accuracy-no-hemifield-condition-effect', False, 'reproduced',
  "The criterion says the claim is \"judged on the paper's test\", and that test is fitglme on the raw numeric "
  "codes, with condition as one degree of freedom. That test passes in cell 30: the linear model gives every "
  "p > 0.05 under hemifield 0/1 (condition p = 0.094) and under 1/2 (p = 0.602); the binomial model with the "
  "data's 1/2 codes gives condition p = 0.129, and its F values are the closest to Table S3 (condition 2.32 "
  "against 1.74, interaction 0.62 against 0.39). The centred model gives p = 0.007 (linear) and p < 0.001 "
  "(binomial); it is the right test of the sentence \"accuracy does not differ between conditions\", and the "
  "subject means do differ (0.879, 0.956, 0.922), but it is not the paper's test. The assumption is stated, but "
  "it replaces the criterion's test rather than filling a gap in it. It would record the claim as reproduced, "
  "resting on raw codes, with the centred result in a finding, and accepts that this claim has no partial level.",
  "Agreed. Round 2 fixes the outcome, so it stays not_reproduced and a change to reproduced is written under "
  "proposed, on the paper's test with the data's codes (hemifield 1/2, condition 1 to 3), where both model "
  "readings give every p > 0.05. The notebook's conclusion now says so, with the numbers; the centred result is "
  "recorded as a finding (kind other) and stays in the notes. A third round reviews the proposed change."),
 ('erp-lesioned-maintenance', True, 'reproduced',
  "Coding A is stated and reasonable: it matches the trial counts to the trial, while coding B is off by one in "
  "two of the four numbers. But the outcome also rests on the segment clock: the criterion requires clusters "
  "\"after 400 ms\". The record lists the clock only as a deviation, and the Summary table names only coding A. It "
  "should be flagged as an assumption. The data also argue against the clock: the posterior cluster (754-863 ms) "
  "falls right after the first posterior response the data show (onset 656 ms, peak 684 ms, cell 7). " + CLOCK +
  " The Summary's \"gives no lateralised posterior ERP\" was tested in the 14 patients only. Problem 11 (the ERP "
  "baseline pooled across hemifields) is not addressed; it does not affect a conclusion.",
  "The clock is now an assumption: the deviation is marked so and says what the data show against it and that, "
  "if the segment started about 550 ms before the stimulus, both clusters would lie in encoding; the Summary "
  "table and the notebook's conclusion name it. Added a check on the labels: the hemifield of the previous and "
  "the next trial is not decoded from any segment either (mean AUC 0.485 to 0.520, no window passes; neighbouring "
  "hemifields agree in 0.499 and 0.498 of trials), so the labels are not shifted by one trial; the question stays "
  "open and the finding says either the time axis or the labels may not line up. The Summary now says the "
  "lateralised ERP was tested in the 14 patients only, as the controls' swaps are not recorded. Problem 11 is not "
  "changed: the pooled baseline is what erp_compute.m computes (lines 57 to 92), as the first deviation says. "
  "Outcome unchanged."),
 ('erp-processing-interaction', True, 'not_reproduced', 'Agrees with the outcome; the conclusion matches its cell (cell 39).', NC),
 ('erp-intact-none', True, 'reproduced',
  "Coding A is stated and reasonable. Coding S1 fails (p = 0.022). " + CLOCK,
  "The notes and the notebook's conclusion now say that the hemifield split rests on the labels lining up with "
  "the stimuli, which the clock check could not show; the shifted-label check above was added. Outcome unchanged."),
 ('baseline-spectral-interaction', True, 'reproduced', 'Agrees with the outcome; the conclusion matches its cell (cell 45).', NC),
 ('baseline-no-group-effect', True, 'partially_reproduced', 'Agrees with the outcome; the conclusion matches its cell (cell 48).', NC),
 ('power-anterior-theta-controls', True, 'blocked',
  "Agrees. The padded maximum of 3.74 sits on a noise bias of 2.55. The matched reading has its own bias of 0.50 "
  "and lands within 0.15 Z of the threshold.", NC),
 ('power-posterior-alphabeta', True, 'not_reproduced', 'Agrees with the outcome; the conclusion matches its cell (cell 56).', NC),
 ('power-lowtheta-interaction', True, 'partially_reproduced',
  "Padded windows and the 3-4 Hz band mean are stated and reasonable. Reading b is one of the claims file's "
  "readings. The matched reading and codings A, B and S1 all give the same level: one hemifield passes. " + CLOCK,
  "The notes and the conclusion now say that the hemifield split and the processing window rest on the labels "
  "and the segment clock, and a deviation states the clock; every coding gives the same outcome. Outcome unchanged."),
 ('power-no-group-main-effect', True, 'reproduced', 'Agrees with the outcome; the conclusion matches its cell (cell 62).', NC),
 ('psi-deltatheta-bottomup-encoding', True, 'not_reproduced', DT + PSI_TXT, PSI_RESP),
 ('psi-deltatheta-pfc-lead-controls', True, 'not_reproduced', DT + PSI_TXT, PSI_RESP),
 ('psi-deltatheta-group-clusters', True, 'not_reproduced', DT + PSI_TXT, PSI_RESP),
 ('psi-network-degree', True, 'not_reproduced', DT + PSI_TXT, PSI_RESP),
 ('psi-alphabeta-bottomup', True, 'not_reproduced',
  "Nolte's PSI is stated and reasonable, since it is the only calibrated reading (cell 64). " + PSI_TXT, PSI_RESP),
 ('psi-alphabeta-no-group-effect', True, 'reproduced',
  "Clustering readings a and b are stated and reasonable, and their low sensitivity is reported. " + PSI_TXT, PSI_RESP),
]
claims = [o['claim'] for o in d['outcomes']]
assert [r[0] for r in res] == claims, set(claims) ^ {r[0] for r in res}
d['verifications'] = [v for v in d['verifications'] if not v.get('reviewed','').startswith('Round 2')]
d['verifications'].append({
 'date': '2026-12-08', 'kind': 'agent',
 'by': 'Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)',
 'reviewed': ("Round 2: the full executed notebook of the first revision with its conclusions and summary, the helper "
              "module, the claims file and the attempt record, with the paper's full text and its round-1 report."),
 'results': [{'claim': c, 'agrees': a, 'outcome': o, 'reason': r, 'response': p} for c, a, o, r, p in res]})
head=s.split('\nverifications:\n')[0]
open(P,'w').write(head + '\n' + yaml.safe_dump({'verifications': d['verifications']}, sort_keys=False, width=100, allow_unicode=True))
print('ok')
PYEOF
python $TMPDIR/r2.py && python tools/entry.py check entries/johnson-2017 2>&1 | tail -5
```

```
ok
0 error(s)
```

**Agent calls Bash**

```bash
cd  grep -ln "attempt.schema" tools/*.py | head; grep -n "verifications\|latest verification\|proposed" tools/entry.py | head
```

```
tools/build_site.py
414:        for r, rnd in enumerate(attempt.get("verifications") or [], 1):
422:        for rnd in (attempt.get("verifications") or [])[1:]:
444:                                    f"verification agreed with {verified!r}; record the change under `proposed`, "
```

**Agent calls Bash**

```bash
cd  sed -n 395,470p tools/entry.py; python - <<'EOF'
import yaml, json, jsonschema
d=yaml.safe_load(open('attempts/johnson-2017-01.yaml'))
jsonschema.validate(d, json.load(open('schemas/attempt.schema.json'))); print('schema ok')
EOF
```

```
if shown and path == mine[-1]:
                if shown not in listed:
                    report.error(where, f"finding {n}: notebook {shown!r} is not in the entry")
                elif shown in present and tag:
                    cells = nbformat.read(entry_dir / shown, as_version=4).cells
                    if not any(tag in c.metadata.get("tags", []) for c in cells):
                        report.error(where, f"finding {n}: no cell tagged {tag!r} in {shown}")
        # A later review of an earlier attempt's findings (`findings_review`) rates those about the data, each once,
        # by its number in the record; an attempt that rates its own findings (pilot-18 on) has no such review.
        seen = set()
        for item in (attempt.get("findings_review") or {}).get("findings") or []:
            number, its = item["finding"], attempt.get("findings") or []
            if number > len(its) or number in seen:
                report.error(where, f"`findings_review` names finding {number} " + ("twice" if number in seen else
                                    f"and the record has {len(its)} findings"))
            elif its[number - 1].get("severity"):
                report.error(where, f"`findings_review` rates finding {number}, which the attempt rated itself")
            seen.add(number)
        # A verification round's review of a finding points at the finding by its number in the record.
        for r, rnd in enumerate(attempt.get("verifications") or [], 1):
[... 57 more lines not kept]
```

**Agent calls Bash**

```bash
cd  git diff -U0 attempts/ entries/ | grep -n "^+.*\(rather\|—\)" | cut -c1-200
```

```
27:+      replace the criterion's test rather than fill a gap in it, as the round-2 verifier found. The centred
265:+      it is not the paper''s test. The assumption is stated, but it replaces the criterion''s test rather
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import yaml
P='attempts/johnson-2017-01.yaml'
d=yaml.safe_load(open(P)); s=open(P).read()
for o in d['outcomes']:
    if 'proposed' in o:
        o['proposed']['reason']=o['proposed']['reason'].replace("rather than fill a gap in it","instead of filling a gap in it")
for r in d['verifications'][-1]['results']:
    r['reason']=r['reason'].replace("rather than filling a gap in it","instead of filling a gap in it")
EOF
grep -n "rather" attempts/johnson-2017-01.yaml
```

```
179:      replace the criterion's test rather than fill a gap in it, as the round-2 verifier found. The centred
914:      it is not the paper''s test. The assumption is stated, but it replaces the criterion''s test rather
```

**Agent calls Bash**

```bash
cd  sed -n 178,180p attempts/johnson-2017-01.yaml; sed -n 913,916p attempts/johnson-2017-01.yaml
```

```
F values closest to Table S3 (1.74 and 0.39). The recorded outcome rested on centred predictors, which
      replace the criterion's test rather than fill a gap in it, as the round-2 verifier found. The centred
      result (condition p = 0.007 linear, p < 0.001 binomial) is kept as a finding. Shown in the notebook,
      does not differ between conditions", and the subject means do differ (0.879, 0.956, 0.922), but
      it is not the paper''s test. The assumption is stated, but it replaces the criterion''s test rather
      than filling a gap in it. It would record the claim as reproduced, resting on raw codes, with the
      centred result in a finding, and accepts that this claim has no partial level.'
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
P='attempts/johnson-2017-01.yaml'
s=open(P).read()
s=s.replace("""      replace the criterion's test rather than fill a gap in it, as the round-2 verifier found.""","""      replace the criterion's test instead of filling a gap in it, as the round-2 verifier found.""")
s=s.replace("""it replaces the criterion''s test rather
      than filling a gap in it.""","""it replaces the criterion''s test instead
      of filling a gap in it.""")
open(P,'w').write(s)
import yaml; yaml.safe_load(open(P))
EOF
grep -c "rather" attempts/johnson-2017-01.yaml; python tools/entry.py check entries/johnson-2017 | tail -1; date -u
```

```
0
0 error(s)
Tue Dec  8 08:13:19 UTC 2026
```

**Agent**

The record and notebook text are updated. Now the final clean run of the entry.

**Agent calls Bash**

```bash
cd  date -u; python tools/entry.py all entries/johnson-2017 2>&1 | tail -4; date -u
```

```
Tue Dec  8 08:13:23 UTC 2026
Installed kernelspec registry-johnson-2017 in executed/johnson-2017/.venv/share/jupyter/kernels/registry-johnson-2017
0 error(s)
pass  reproduce_johnson_2017.ipynb  (1767 s)
Tue Dec  8 08:42:59 UTC 2026
```

**Agent**

Now confirming the numbers the text cites are unchanged in the new executed copy.

**Agent calls Bash**

```bash
cd  python $TMPDIR/show.py executed/johnson-2017/reproduce_johnson_2017.ipynb 7 30 35 41 64 87 | grep -E "^\(3c\)|vhf of|binomial logit, hemifield 1/2|linear, hemifield 1/2|centred   |p = 0.0(06|14)  sum|coding S1, intact hemifield, processing group|sd of Z|  dt |  ab |notebook ran" | cut -c1-170
```

```
print(f"     {seg:4s} vhf of {nm} trial: mean AUC per 100 ms window {np.round(A_.mean(0), 3)}")
(3c) prev trial: trials with one 6336 of 6369; it has the trial's own hemifield in a fraction 0.499 (subject mean)
     enc  vhf of prev trial: mean AUC per 100 ms window [0.491 0.495 0.509 0.495 0.5   0.511 0.497 0.507 0.508 0.517 0.499 0.512
     proc vhf of prev trial: mean AUC per 100 ms window [0.505 0.507 0.501 0.5   0.512 0.513 0.495 0.52 ]
     pre  vhf of prev trial: mean AUC per 100 ms window [0.503 0.485 0.497 0.49 ]
(3c) next trial: trials with one 6352 of 6369; it has the trial's own hemifield in a fraction 0.498 (subject mean)
     enc  vhf of next trial: mean AUC per 100 ms window [0.505 0.503 0.49  0.503 0.495 0.505 0.509 0.52  0.493 0.497 0.511 0.49
     proc vhf of next trial: mean AUC per 100 ms window [0.506 0.505 0.51  0.507 0.503 0.495 0.496 0.512]
     pre  vhf of next trial: mean AUC per 100 ms window [0.493 0.517 0.509 0.496]
      "linear, hemifield 1/2": fp.lmm_wald(b, "acc ~ vhf12 * condition"),
for nm, (hv, cv) in (("binomial logit, hemifield 0/1", ("lesion_vhf", "condition")), ("binomial logit, hemifield 1/2", ("vhf12", "condition")),
for nm, f_ in (("full, linear, hemifield 1/2", "acc ~ group * vhf12 * condition"), ("full, linear, centred", "acc ~ grp_c * vhf_c * cond_c")):
linear, hemifield 1/2                        vhf12                        beta -0.0035  F(1,200) = 0.01  p = 0.915
linear, hemifield 1/2                        condition                    beta +0.0127  F(1,200) = 0.27  p = 0.602
linear, hemifield 1/2                        vhf12:condition              beta +0.0056  F(1,200) = 0.13  p = 0.715
linear, centred                              vhf_c                        beta +0.0077  F(1,200) = 0.38  p = 0.540
linear, centred                              cond_c                       beta +0.0211  F(1,200) = 7.55  p = 0.007
linear, centred                              vhf_c:cond_c                 beta +0.0056  F(1,200) = 0.13  
[... 24 more lines not kept]
```

**Agent**

I've answered every point in the round-2 report. The entry re-ran cleanly with `python tools/entry.py all entries/johnson-2017` (0 errors; the notebook passes in 29 min with 5.5 GB peak memory). Every number the new text cites matches the final executed copy. Nothing is committed.

**Outcomes**
- No recorded outcome changed, since round 2 does not allow it.
- **accuracy-no-hemifield-condition-effect:** I agree with the verifier. The criterion names the paper's test, which uses the data's own numeric codes (hemifield 1/2, condition 1 to 3). On that test every p is above 0.05 in both model readings: linear condition p = 0.602; binomial condition F = 2.32, p = 0.129, the closest to Table S3. The outcome stays `not_reproduced`, with a change to `reproduced` written under `proposed` for a third round to review. The notebook's conclusion now gives this analysis. The centred-model result (condition p = 0.007 linear, p < 0.001 binomial) is now a finding.

**Added or corrected**
- **New check on the trial labels:** the previous and next trial's hemifield cannot be decoded from any segment either (mean AUC 0.485 to 0.520, no window passes). So the labels are not shifted by one trial. Whether the time axis or the labels line up with the stimuli is still open, and the finding now says so.
- **erp-lesioned-maintenance:** the segment clock is now marked as an assumption, in the deviation, the conclusion and the Summary table. The text now says that if the segment started about 550 ms before the stimulus, both clusters would fall in encoding, not maintenance.
- **erp-intact-none and power-lowtheta-interaction:** the notes now say their hemifield split rests on the labels and the clock. power-lowtheta-interaction also gets a clock deviation.
- **Text corrections:**
  - The 9 matching patients are pfc01 to pfc09, which includes pfc03 (two blocks). pfc14 does not match.
  - The misses are four of the five patients recorded in two blocks.
  - ctrl08's first table has 123 rows numbered 1 to 240.
  - The PSI Z spread is now 33 to 104 under the nulls and 36 to 106 on the data. Nolte's Z is described as "close to calibrated, threshold liberal (9 to 19% beyond 1.96)", not "sd near 1".
  - The lateralised-ERP sentence now says it was tested in the 14 patients only.

  These are fixed in the notebook, the helper's docstring, the Summary, the notes and the findings.
- **Round-1 reasons:** problem 12 is restated as the verifier gave it. Problem 8 is added to the PSI claims, the N1 evidence (problem 6) to power-lowtheta-interaction, and problem 1 to the anterior-theta power and PSI encoding claims.
- **Round-2 record:** added under `verifications` for all 22 claims: 21 agree, and accuracy-no-hemifield-condition-effect does not, with the verifier giving `reproduced`.

**Not done**
- **Problem 11 (ERP baseline pooled across hemifields):** left as it is. The pooled baseline is what the paper's `erp_compute.m` computes, and the verifier says it affects no conclusion.
- **Lateralised ERP in controls:** not run, because which controls were swapped is not recorded.
- **Questions file:** no question was added, since the report found no place where the claims file misreads the paper.

## End of run

52 turns, 69 minutes, $3.00 at API prices, result: success.
