# adams-2017 · author-revise-2 · run 47037135143

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/adams-2017/verifier-2-report.md; ls entries/adams-2017 transcripts/adams-2017 questions 2>/dev/null | head -50
```

**Agent calls Bash**

```bash
grep -n "" docs/protocol.md | sed -n '1,400p' | grep -n -i -E "^[0-9]+:[0-9]+:#|step 6|round 2|proposed|verifications" | head -60
```

```
Thu Dec  3 04:49:02 UTC 2026
**Verifier report, round 2: Adams (2017) on PhysioNet tappy 1.0.0**

The claims file has 15 claims, and the attempt record has 15 outcomes: 4 reproduced (table3-all-participants, table3-analysis-subset, fig7, fig9), 10 not reproduced and 1 blocked (group-b-subset). My round-1 header said "3 reproduced, 11 not reproduced". That was a counting slip on my part: my own round-1 table lists the same 4 / 10 / 1.

### 1. Outcomes and assumptions

I agree with all 15 stated outcomes.

- **table3-all-participants, reproduced.** Cell 16: 217 / 162 / 55, Mild 64, Medium 70, Severe 24, all within tolerance.
- **table3-analysis-subset, reproduced, `assumed: true`.** Cell 19: 53 / 20 / 33, 26 M / 27 F, 10 with tremors, sidedness 7 / 8 / 5. Without the assumption the count is 52 and sidedness "None" is 4, outside tolerance. The assumption (an empty Impact field counts as Mild) is stated in the deviations and is reasonable, since Table 3's 68 = 64 + 4.
- **table7, not reproduced.** Cells 25 and 26: 0 of 192 combinations under all 5 claim seeds and seeds 0–9.
- **fig7, reproduced, `seed_sensitive: true`.** Cell 32: 4 of 384 readings match, and the count is 4 / 2 / 4 / 0 / 20 over the five seeds. I agree only as the letter of the criterion. Every match is grouped by predicted class, which is circular: cell 29 shows 118 of 120 readings on noise features reach p < 0.01 this way. The record, the result text and the README all say the match is not evidence.
- **fig9, reproduced, `seed_sensitive: false`.** Cell 62: 9 matches, and 4–9 under every seed. The same caveat applies (cell 63: 20 of 20 noise draws reach p < 0.01 grouped by predicted class). The matches also use 54 or 61 subjects, not 50.
- **latency (cell 35), ensemble (cell 38), LDA (cell 41), weight (cell 44): not reproduced.** The record's counts match the outputs.
- **individual-features-unreliable, not reproduced, `assumed: true`.** Cell 47. The assumption is stated: O1 a with O3 a, O4 a, O5 a and 
[... 101 more lines not kept]
```

```
Exit code 1
bwrap: Can't get type of source .git/config.worktree.lock: No such file or directory
```

**Agent calls Grep**

```json
{
 "pattern": "^#|step 6|Hand over|proposed",
 "path": "docs/protocol.md",
 "output_mode": "content"
}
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
190:not say what the paper says (author, step 1.6, and "Hand over for
199:## Author
205:(step 6).
215:### 1. Establish what can be tested
304:     (step 6; see also chance levels, under "Record the attempt").
354:     claims file (reader, step 6), and a later run, `author-answers`,
374:### 2. Check the data against its description
398:### 3. Write the entry
483:### 4. Lock, check and run
503:### 5. Record the attempt
549:- **`proposed`**: on an outcome, a change of outcome found after the last
550:  verification round, with its `reason` (see "Hand over for verification").
[... 11 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 483,
 "limit": 200
}
```

````
483	### 4. Lock, check and run
484	
485	```bash
486	python tools/entry.py lock entries/<name>
487	python tools/entry.py all  entries/<name>    # check, then run from a clean environment
488	```
489	
490	`lock` pins every package, with its hashes, for the entry's Python version, and records that version as
491	`python` in entry.yaml (the registry's current one for a new entry). Commit notebooks without outputs. Read the executed copy in
492	`executed/<name>/` and confirm the conclusions still match the numbers: counts
493	near a threshold can move when a random split changes.
494	
495	`run` keeps a stamp of what it ran from beside the executed copies in
496	`executed/<name>/`. When nothing it reads has changed since (the entry's files,
497	which name its Python and its datasets' versions), `run` and `all` reuse those
498	copies, say so, and execute nothing; `--fresh` executes all the same. A run of
499	yours starts with the executed copies of the entry as it is, when a run of it
500	was kept, so a session that changes nothing in the entry need not run it
501	again. Any edit to the entry makes the next `run` a real one.
502	
[... 180 more lines not kept]
````

**Agent calls Bash**

```bash
ls attempts | grep adams; wc -l attempts/adams-2017-01.yaml; ls executed/adams-2017 2>&1
```

```
adams-2017-01.yaml
558 attempts/adams-2017-01.yaml
reproduce_adams_2017.ipynb
result.json
```

**Agent calls Read**

```json
{
 "file_path": "attempts/adams-2017-01.yaml"
}
```

```
1	schema_version: 3
2	id: adams-2017-01
3	datasets:
4	- archive: physionet
5	  id: tappy
6	  version: 1.0.0
7	  doi: 10.13026/c2k08d
8	  relation: primary
9	paper: doi:10.1371/journal.pone.0188226
10	date: 2026-12-03
11	entry: adams-2017
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-5
19	    protocol: pilot-20
20	  runner:
[... 539 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/adams-2017 && python - <<'EOF'
import json
nb=json.load(open('reproduce_adams_2017.ipynb'))
for i,c in enumerate(nb['cells']):
    tags=c.get('metadata',{}).get('tags',[])
    src=''.join(c['source'])
    if i in (7,8,9,11,12,26,29,30,54,72) or tags:
        print('=====',i,c['cell_type'],tags)
        if i in (8,9,12,30,72) : print(src)
        else: print(src[:300])
EOF
```

```
===== 3 code ['sanity']
print("Columns of the keystroke table:", list(keys.columns))
print("Columns of the user table:", list(users.columns))
print("\nHand:", keys.hand.value_counts().to_dict())
print("Direction:", keys["dir"].value_counts().to_dict())
for c in ("hold", "lat", "flight"):
    q = keys[c].quantile([0, 0.001,
===== 5 code ['finding-unlinked-users']
counts_parsed = keys.groupby("user", observed=True).size()
with_data = set(counts_parsed.index)
with_meta = set(users.index)
print("Users with a user file:", len(with_meta), "; users with keystroke files:", len(with_data))
print("User files without keystroke files:", len(with_meta - with_data), sort
===== 7 code ['finding-blank-impact']
u = users.copy()
u["n_keys"] = counts_parsed.reindex(u.index)
uw = u[u.n_keys.notna()]
print("PD users by Impact (217 users with keystrokes):")
print(pd.crosstab(uw.Parkinsons, uw.Impact.replace({"": "(empty)"})).to_string())
print("\nPD users with an empty Impact field:")
[... 239 more lines not kept]
```

**Agent calls Bash**

```bash
cd  && python - <<'EOF'
import json
nb=json.load(open('executed/adams-2017/reproduce_adams_2017.ipynb'))
for i in (7,9,10,11,54):
    c=nb['cells'][i]
    print('=====',i)
    if c['cell_type']=='markdown': print(''.join(c['source'])); continue
    print(''.join(c['source']))
    for o in c.get('outputs',[]):
        print('--OUT--'); print(''.join(o.get('text', o.get('data',{}).get('text/plain',''))))
EOF
grep -rn "VCFUOTMSKT\|14 minutes\|1.4e9\|1.4e12\|half the rows\|52% to 53%\|211\b" entries/adams-2017/*.md entries/adams-2017/*.py attempts/adams-2017-01.yaml questions/adams-2017.yaml; python - <<'EOF'
import json,re
nb=json.load(open('entries/adams-2017/reproduce_adams_2017.ipynb'))
for i,c in enumerate(nb['cells']):
    s=''.join(c['source'])
    for pat in ['VCFUOTMSKT','14 min','1.4e9','1.4e12','half the rows','52% to 53%','211','at most 75%','160 ms','minus one day']:
        if pat in s: print(i,pat)
EOF
```

```
===== 7
u = users.copy()
u["n_keys"] = counts_parsed.reindex(u.index)
uw = u[u.n_keys.notna()]
print("PD users by Impact (217 users with keystrokes):")
print(pd.crosstab(uw.Parkinsons, uw.Impact.replace({"": "(empty)"})).to_string())
print("\nPD users with an empty Impact field:")
print(uw[(uw.Parkinsons == "True") & (uw.Impact == "")][["Gender", "Tremors", "Sided", "Levadopa", "n_keys"]].to_string())
print("\nControls whose Impact is 'Mild':", uw[(uw.Parkinsons == "False") & (uw.Impact == "Mild")].index.tolist())
print("UPDRS field:", uw.UPDRS.value_counts().to_dict())
--OUT--
PD users by Impact (217 users with keystrokes):
Impact      (empty)  ------  Medium  Mild  Severe
Parkinsons                                       
False             0      52       0     3       0
True              4       0      70    64      24

PD users with an empty Impact field:
            Gender Tremors Sided Levadopa    n_keys
id                                                 
[... 131 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'EOF'
import json
nb=json.load(open('executed/adams-2017/reproduce_adams_2017.ipynb'))
for i in (0,19,26,71):
    c=nb['cells'][i]
    print('=====',i, c['cell_type'])
    print(''.join(c['source']))
    if i==26:
        for o in c.get('outputs',[]):
            print('--OUT--'); print(''.join(o.get('text', o.get('data',{}).get('text/plain','')))[:3000])
EOF
```

```
===== 0 markdown
# Reproducing Adams (2017) on PhysioNet tappy

Paper. Adams WR (2017). High-accuracy detection of early Parkinson's Disease using multiple
characteristics of finger movement while typing. *PLoS ONE* 12(11): e0188226.
[doi:10.1371/journal.pone.0188226](https://doi.org/10.1371/journal.pone.0188226). The claims file
(`claims/adams-2017.yaml`) was written from the version of record in Europe PMC (PMC5708704); the
paper has no supplement and links no code.

Dataset. [PhysioNet tappy 1.0.0](https://physionet.org/content/tappy/1.0.0/)
(doi:10.13026/c2k08d), Tappy Keystroke Data. It is the only published version, and the one the
paper's data statement points to; it is pinned for that reason. Files read whole and checked
against `SHA256SUMS.txt` of the version:

| File | SHA-256 |
|---|---|
| Archived-Data.zip | d5fb550625211deed5a712705316bb4c79593d752f8403d9dc25e58c8230e580 |
| Archived-users.zip | a15f5eeac9004aaba0aa3c31b81d791256b6012bc8ae64f6fc556cd607df77fd |

Outside input. Group B, the neuroQWERTY MIT-CSXPD dataset that the paper names as its
[... 132 more lines not kept]
```

**Agent**

Now the notebook edits: add the missing outputs (repeats among the 53, the Group B bad time values) and correct the cell 12, cell 30 and summary text.

**Agent calls Bash**

```bash
cd entries/adams-2017 && python - <<'EOF'
import json
p='reproduce_adams_2017.ipynb'
nb=json.load(open(p))
C=nb['cells']
def src(i): return ''.join(C[i]['source'])
def setsrc(i,s):
    lines=s.split('\n'); C[i]['source']=[l+'\n' for l in lines[:-1]]+[lines[-1]]
def rep(i,a,b):
    s=src(i); assert a in s,(i,a); setsrc(i,s.replace(a,b))

# cell 8
rep(8,'The UPDRS field is "Don\'t know" for 211 of 217 users.','The UPDRS field is "Don\'t know" for 209 of the 217 users.')
# cell 12
rep(12,"""latency and the timestamp step differ by a median of near 0 but by 30 ms or more in half the rows,
and by up to 160 ms at the 5th and 95th percentiles; the timestamps""","""latency and the timestamp step differ by a median of near 0, but only 38% of the differences are
within 20 ms; the quartiles are -32 and +27 ms and the 5th and 95th percentiles -165 and +86 ms. The timestamps""")
rep(12,"6 are negative, four of them about minus one day","6 are negative, 5 of them near minus one day")
# cell 30
rep(30,"as random features do (52% to 53%, AUC 0.50\nto 0.52)","as random features do (51% to 53%, AUC 0.50\nto 0.52)")
rep(30,"Sensitivity is at most 75% in any combination under the claim seed.","Sensitivity is at most 75% in any combination under the claim seed, and at most 95% under seeds\n0 to 9 (seed 4).")
# cell 71
rep(71,"""latency differs from the timestamp
step by 30 ms or more in half the rows, and flight time exceeds latency in 16%. Hold times include
14,145 values of 0 or less, some near minus one day.""","""only 38% of latencies are within 20 ms
of the timestamp step, and flight time exceeds latency in 16%. Hold times include 14,145 values of
0 or less, 5 of them near minus one day.""")
# cell 54: print the time values of the dropped rows
rep(54,'''keysB = pd.concat([pd.read_csv(io.BytesIO(b), header=None, names=["key", "hold", "release", "press"]) for b in rawB.values()]).key.astype(str)''',
'''rawdfB = pd.concat([pd.read_csv(io.BytesIO(b), header=None, names=["key", "hold", "release", "press"]) for b in rawB.values()])
keysB = rawdfB.key.astype(str)''')
rep(54,'''      sum(c.attrs["n_bad_time"] for c in convB.values()), "in", sum(c.attrs["n_bad_time"] > 0 for c in convB.values()), "files")''',
'''      sum(c.attrs["n_bad_time"] for c in convB.values()), "in", sum(c.attrs["n_bad_time"] > 0 for c in convB.values()), "files")
badB = rawdfB[(rawdfB.press <= 0) | (rawdfB.release <= 0)]
print("  their press and release times (s), min / median / max:", badB.press.agg(["min", "median", "max"]).tolist(),
      badB.release.agg(["min", "median", "max"]).tolist(), "; median press time of the kept rows:", float(rawdfB.press[rawdfB.press > 0].median()))''')
# new cell after 19
new={"cell_type":"code","execution_count":None,"id":"repeats-in-subset","metadata":{"tags":["finding-repeated-rows"]},"outputs":[],"source":[]}
nb['cells'].insert(20,new)
setsrc(20,'''# Repeated rows (finding-repeated-rows) among the 53 participants of the analysis subset.
rep53 = per_user.reindex(SUB.index).assign(frac=lambda d: (d.repeated / d.rows).round(3))
print("Participants of the 53 with repeated rows:", int((rep53.repeated > 0).sum()))
print(rep53.sort_values("repeated").tail(3).to_string())''')
json.dump(nb,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write('\n')
EOF
git diff --stat; python -c "import json;print(json.load(open('entries/adams-2017/reproduce_adams_2017.ipynb'))['cells'][19].get('id'))"
```

```
Exit code 1
 entries/adams-2017/reproduce_adams_2017.ipynb | 42 ++++++++++++++++++++-------
 1 file changed, 32 insertions(+), 10 deletions(-)
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import json;print(json.load(open('entries/adams-2017/reproduce_adams_2017.ipynb'))['cells'][19].get('id'))
                                ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
FileNotFoundError: [Errno 2] No such file or directory: 'entries/adams-2017/reproduce_adams_2017.ipynb'
```

**Agent calls Bash**

```bash
git diff entries/adams-2017/reproduce_adams_2017.ipynb | head -80; python -c "
import json;nb=json.load(open('entries/adams-2017/reproduce_adams_2017.ipynb'));print(nb['nbformat'],nb['nbformat_minor'],[c.get('id') for c in nb['cells'][18:22]])"
```

```
diff --git a/entries/adams-2017/reproduce_adams_2017.ipynb b/entries/adams-2017/reproduce_adams_2017.ipynb
index 697eccd..a5b39ba 100644
--- a/entries/adams-2017/reproduce_adams_2017.ipynb
+++ b/entries/adams-2017/reproduce_adams_2017.ipynb
@@ -215,7 +215,7 @@
    "source": [
     "Four PD users have an empty Impact field, and three users without PD have Impact 'Mild'. The\n",
     "paper's Table 3 counts 68 Mild PD participants among the 217; the files give 64, and 68 only when\n",
-    "the four empty fields are counted as Mild. The UPDRS field is \"Don't know\" for 211 of 217 users."
+    "the four empty fields are counted as Mild. The UPDRS field is \"Don't know\" for 209 of the 217 users."
    ]
   },
   {
@@ -290,12 +290,12 @@
    "source": [
     "The timing columns do not agree with each other as the project page defines them. Where the\n",
     "previous row is the previous key named in Direction and the timestamps are less than 790 ms apart,\n",
-    "latency and the timestamp step differ by a median of near 0 but by 30 ms or more in half the rows,\n",
-    "and by up to 160 ms at the 5th and 95th percentiles; the timestamps cannot be used to recompute the\n",
+    "latency and the timestamp step differ by a median of near 0, but only 38% of the differences are\n",
[... 61 more lines not kept]
```

**Agent**

Edits done. Starting the full re-run (last run took 24 min).

**Agent calls Bash**

```bash
date -u; python tools/entry.py all entries/adams-2017 2>&1 | tail -30; date -u
```

```
Thu Dec  3 04:50:09 UTC 2026
Installed kernelspec registry-adams-2017 in executed/adams-2017/.venv/share/jupyter/kernels/registry-adams-2017
0 error(s)
pass  reproduce_adams_2017.ipynb  (1446 s)
Thu Dec  3 05:14:27 UTC 2026
```

**Agent calls Bash**

```bash
git status --short; git ls-files executed | head
```

```
M entries/adams-2017/reproduce_adams_2017.ipynb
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

**Agent calls Bash**

```bash
python - <<'EOF' > $TMPDIR/out.txt
import json
nb=json.load(open('executed/adams-2017/reproduce_adams_2017.ipynb'))
for i,c in enumerate(nb['cells']):
    if c['cell_type']!='code': continue
    print('=====',i,c['metadata'].get('tags'))
    for o in c.get('outputs',[]):
        t=''.join(o.get('text', o.get('data',{}).get('text/plain','')))
        print(t[:2500])
EOF
wc -l $TMPDIR/out.txt; grep -n -A8 "===== 9 \|===== 20 \|===== 55 " $TMPDIR/out.txt | head -60; tail -3 $TMPDIR/out.txt
```

```
600 /tmp/claude-1001/out.txt
56:===== 9 ['finding-repeated-rows']
57-Rows identical in every field to an earlier row of the same user: 178486 of 9316024 (1.92%), in 93 users
58-              rows  repeated   frac
59-user                               
60-OMCPRWYBSQ  144371      4601  0.032
61-XWAX2IHF3O  619118      5434  0.009
62-QCFNDCZPQH  115310      7239  0.063
63-COK8G1W7JY  416916      7552  0.018
64-JMIVIRFQRR   50873     11076  0.218
--
112:===== 20 ['finding-repeated-rows']
113-Participants of the 53 with repeated rows: 32
114-              rows  repeated   frac
115-id                                 
116-OMCPRWYBSQ  144371      4601  0.032
117-QCFNDCZPQH  115310      7239  0.063
118-COK8G1W7JY  416916      7552  0.018
119-
120-===== 23 ['sanity']
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 120,480p $TMPDIR/out.txt | cut -c1-220
```

```
===== 23 ['sanity']
pause dropped=True  absdiff=False clean=True : missing values 0; hold_R_mean range 56.6 to 156.1; hold_R_sd max 64
pause dropped=True  absdiff=False clean=False: missing values 0; hold_R_mean range -5141.9 to 157.9; hold_R_sd max 676383
pause dropped=True  absdiff=True  clean=True : missing values 0; hold_R_mean range 56.6 to 156.1; hold_R_sd max 64
pause dropped=True  absdiff=True  clean=False: missing values 0; hold_R_mean range -5141.9 to 157.9; hold_R_sd max 676383
pause dropped=False absdiff=False clean=True : missing values 0; hold_R_mean range 56.6 to 156.1; hold_R_sd max 64
pause dropped=False absdiff=False clean=False: missing values 0; hold_R_mean range -5141.9 to 157.9; hold_R_sd max 676383
pause dropped=False absdiff=True  clean=True : missing values 0; hold_R_mean range 56.6 to 156.1; hold_R_sd max 64
pause dropped=False absdiff=True  clean=False: missing values 0; hold_R_mean range -5141.9 to 157.9; hold_R_sd max 676383

Features (O4 a, O5 a, clean), by group, mean (SD):
                           PD           non-PD
hold_L_mean    123.19 (35.22)    110.87 (26.3)
hold_L_sd       45.79 (20.58)    41.22 (27.17)
hold_L_skew       0.57 (1.18)       1.3 (2.68)
hold_L_kurt     21.03 (69.33)   37.64 (127.68)
hold_R_mean    110.56 (24.89)   105.32 (23.71)
hold_R_sd       35.23 (14.49)    33.73 (13.85)
hold_R_skew       0.54 (0.89)      1.86 (4.27)
hold_R_kurt      11.82 (36.8)   53.26 (203.32)
[... 341 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 495,600p $TMPDIR/out.txt | cut -c1-250
```

```
keys_all_first                 keys_kept_first                 keys_kept_pooled                
                        min     50%     max             min     50%     max              min     50%     max
set       pd                                                                                                
MIT-CS1PD 0           902.0  1225.0  3311.0           799.0  1186.0  2882.0           1648.0  2341.0  6045.0
          1           469.0  1210.0  2529.0           436.0  1107.0  2348.0            997.0  2361.0  4721.0
MIT-CS2PD 0           306.0  1684.0  3652.0           295.0  1528.0  3116.0            295.0  1528.0  3116.0
          1           510.0  1476.0  2298.0           486.0  1368.0  2125.0            486.0  1368.0  2125.0

===== 56 ['claim:group-b-subset']
readme.ipynb: The Early Parkinson's Disease dataset is referred as MIT-CS1PD; the De-Novo Parkinson's Disease dataset is  referred as MIT-CS2PD. It also shows how to load timepress data from the datasets.
Mentions of dopa, medicat, drug or treat in the readme: 0
Ground-truth columns: ['pID', 'gt', 'updrs108', 'afTap', 'sTap', 'nqScore', 'typingSpeed', 'file_1', 'file_2', 'set'] 

         levodopa O6 O7  subjects  PD  controls  all within tolerance
             none  a  a        61  21        40                 False
             none  a  b        61  21        40                 False
             none  b  a        61  21        40                 False
             none  b  b        61  21        40                 False
CS1PD PD excluded  a  a        54  14        40                 False
CS1PD PD excluded  a  b        54  14        40                 False
[... 85 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 44,54p entries/adams-2017/tappy.py; sed -n 255,266p entries/adams-2017/tappy.py; sed -n 44,52p entries/adams-2017/README.md; grep -n "half\|minus one day\|211\|VCFUOTMSKT\|52%" entries/adams-2017/README.md
```

```
fold; 'b' pre-processing fitted once on all participants, then 10-fold CV of the classifiers;
  'c' one random 65:35 split (train_test_split, not stratified), fitted on 65%, probabilities for
  all; 'd' as 'c', metrics on the 35% only; 'e' metrics per fold averaged over the ten folds of 'a'
  or 'b'.
- Group B key mapping (O8): the touch-typing split of the letter keys, letters only, space as S;
  other keys dropped. Latency is the press-to-press time between consecutive kept keys. Rows with a
  press or release time that is not positive (one or more in every file, press near -1.4e9 s) are
  dropped before this, as the dataset's loader nqDataLoader.py (sanityCheck) drops them.
- Random states: every split and every model takes its seed from the claim's seed (notebook).
"""



def group_b_keystrokes(data: bytes) -> pd.DataFrame:
    """One MIT-CSXPD file converted to Tappy's elements (O8): hand, hold (ms), direction, latency (ms).

    Columns of the file (dataset page): key, hold time (s), release time (s), press time (s).
    Rows whose press or release time is not positive are dropped first, as the dataset's loader
    (nqDataLoader.py, sanityCheck) drops them: their press time is near minus 1.4e9 s, so their hold
    time and the next key's latency would be about 1.4e12 ms. Keys other than letters and space are
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'EOF'
import json,re
p='entries/adams-2017/tappy.py'; s=open(p).read()
a="(one or more in every file, press near -1.4e9 s)"; assert a in s
s=s.replace(a,"(819 rows in 78 of the 116 files, press near -1.4e9 s)"); open(p,'w').write(s)
p='entries/adams-2017/README.md'; s=open(p).read()
a="It takes about 14 minutes on 4 CPUs"; assert a in s
s=s.replace(a,"It takes about 24 minutes on 4 CPUs"); open(p,'w').write(s)
p='entries/adams-2017/reproduce_adams_2017.ipynb'
nb=json.load(open(p)); C=nb['cells']
def setsrc(i,s):
    lines=s.split('\n'); C[i]['source']=[l+'\n' for l in lines[:-1]]+[lines[-1]]
import textwrap
def rewrap(i):
    s=''.join(C[i]['source'])
    paras=s.split('\n\n')
    setsrc(i,'\n\n'.join(textwrap.fill(' '.join(pp.split('\n')),width=100,break_on_hyphens=False,break_long_words=False) for pp in paras))
rewrap(12)
# cell 30 index unchanged (new cell inserted at 20, so cell 30 is now 31)
for i,c in enumerate(C):
    if c['cell_type']=='markdown' and ''.join(c['source']).startswith('**Result: not reproduced.** None of the 192'):
        rewrap(i); print('rewrapped',i)
json.dump(nb,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write('\n')
EOF
git diff entries/adams-2017/reproduce_adams_2017.ipynb | grep '^[-+] ' | head -60
```

```
rewrapped 31
-    "the four empty fields are counted as Mild. The UPDRS field is \"Don't know\" for 211 of 217 users."
+    "the four empty fields are counted as Mild. The UPDRS field is \"Don't know\" for 209 of the 217 users."
-    "The timing columns do not agree with each other as the project page defines them. Where the\n",
-    "previous row is the previous key named in Direction and the timestamps are less than 790 ms apart,\n",
-    "latency and the timestamp step differ by a median of near 0 but by 30 ms or more in half the rows,\n",
-    "and by up to 160 ms at the 5th and 95th percentiles; the timestamps cannot be used to recompute the\n",
-    "latency. Direction names a previous hand other than that of the previous row in 13% of rows, so\n",
-    "latency often refers to a key that is not in the file (keys outside the captured area are not\n",
-    "recorded). Flight time, documented as latency minus the previous key's hold, exceeds latency in 16%\n",
-    "of rows. 14,139 hold times are 0 and 6 are negative, four of them about minus one day (a key held\n",
-    "over midnight); 643 exceed 5 s. The analysis uses the hold and latency columns, as the paper does;\n",
-    "whether the latency column is right could not be established from the timestamps."
+    "The timing columns do not agree with each other as the project page defines them. Where the previous\n",
+    "row is the previous key named in Direction and the timestamps are less than 790 ms apart, latency\n",
+    "and the timestamp step differ by a median of near 0, but only 38% of the differences are within 20\n",
+    "ms; the quartiles are -32 and +27 ms and the 5th and 95th percentiles -165 and +86 ms. The\n",
+    "timestamps cannot be used to recompute the latency. Direction names a previous hand other than that\n",
+    "of the previous row in 13% of rows, so latency often refers to a key that is not in the file (keys\n",
+    "outside the captured area are not recorded). Flight time, doc
[... 41 more lines not kept]
```

**Agent**

Now the attempt record. First I'm checking the expected format for a round-2 `findings` entry.

**Agent calls Bash**

```bash
grep -rln "^  findings:" attempts | head -3; f=$(grep -rln "^  findings:" attempts | head -1); grep -n -A12 "^  findings:" $f | head -30; grep -n "proposed\|'findings'\|\"findings\"\|agrees" tools/*.py | head -30
```

```
attempts/jacobsen-2022-01.yaml
attempts/ashworth-2025-01.yaml
attempts/schiavo-2020-01.yaml
803:  findings:
804-  - finding: 1
805-    severity: major
806-  - finding: 2
807-    severity: minor
808-  - finding: 3
809-    severity: minor
810-  - finding: 4
811-    severity: minor
812-  - finding: 5
813-    severity: minor
814-  - finding: 6
815-    severity: critical
tools/agent_run.py:6:    python tools/agent_run.py proposals ROLE PAPER        # "true" if the attempt has proposed changes
tools/agent_run.py:16:author-revise-3, the third round that settles changes proposed after the second. A repeat attempt
tools/agent_run.py:365:    """The claims of the paper's latest attempt that carry a proposed change of outcome."""
tools/agent_run.py:367:    return [o["claim"] for o in (found[0]["outcomes"] if found else []) if o.get("proposed")]
[... 26 more lines not kept]
```

**Agent calls Bash**

```bash
ls schemas 2>/dev/null; grep -rn -l "agrees" schemas tools 2>/dev/null | head;
```

```
attempt.schema.json
claims.schema.json
entry.schema.json
paper-match.schema.json
record.schema.json
schemas/attempt.schema.json
tools/entry.py
tools/build_site.py
```

**Agent calls Bash**

```bash
python - <<'EOF'
import json
s=json.load(open('schemas/attempt.schema.json'))
def find(o,path=''):
    if isinstance(o,dict):
        for k,v in o.items():
            if k=='verifications' or (k=='findings' and 'verif' in path): print(path+'/'+k, json.dumps(v)[:1500])
            find(v,path+'/'+k)
    elif isinstance(o,list):
        for i,v in enumerate(o): find(v,path+f'[{i}]')
find(s)
EOF
```

```
/properties/verifications {"type": "array", "items": {"type": "object", "additionalProperties": false, "required": ["date", "kind", "by", "results"], "properties": {"date": {"type": "string", "format": "date"}, "kind": {"enum": ["agent", "person", "paper_author"]}, "by": {"type": "string"}, "results": {"type": "array", "items": {"type": "object", "additionalProperties": false, "required": ["claim", "agrees"], "properties": {"claim": {"type": "string"}, "agrees": {"type": "boolean"}, "reason": {"description": "The verifier's reason, in its own words.", "type": "string"}, "response": {"description": "What the author changed or replied, kept apart from the verifier's reason.", "type": "string"}, "outcome": {"description": "The outcome the verifier would give.", "enum": ["reproduced", "partially_reproduced", "not_reproduced", "blocked"]}}}}, "reviewed": {"description": "What was reviewed, e.g. a commit, when the attempt changed afterwards.", "type": "string"}, "findings": {"description": "From protocol pilot-18, in round 2: what the verifier said of each finding the record rates `critical` (docs/protocol.md, the attempt record).", "type": "array", "items": {"type": "object", "additionalProperties": false, "required": ["finding", "agrees"], "properties": {"finding": {"description": "The finding's number in this record's `findings`, from 1.", "type": "integer", "minimum": 1}, "agrees": {"description": "Whether the verifier agreed that the outputs show the finding and that it is critical.", "type": "boolean"
/properties/verifications/items/properties/findings {"description": "From protocol pilot-18, in round 2: what the verifier said of each finding the record rates `critical` (docs/protocol.md, the attempt record).", "type": "array", "items": {"type": "object", "additionalProperties": false, "required": ["finding", "agrees"], "properties": {"finding": {"description": "The finding's number in this record's `findings`, from 1.", "type": "integer", "minimum": 1}, "agrees": {
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'EOF'
p='attempts/adams-2017-01.yaml'; s=open(p).read()
R=[
("""accuracy 83.0%, AUC 0.90. Over all combinations sensitivity is at most 75%; the best accuracy over""",
 """accuracy 83.0%, AUC 0.90. Over all combinations sensitivity is at most 75% under the claim seed
    and at most 95% under seeds 0 to 9 (seed 4); the best accuracy over"""),
("under O1 b and e-b; under O1 a, e-a and d they give 52% to 53% (AUC 0.50 to 0.52).",
 "under O1 b and e-b; under O1 a, e-a and d they give 51% to 53% (AUC 0.50 to 0.52)."),
("""  - Rows whose press or release time is not positive (819 rows in 78 of the 116 files, press time
    near -1.4e9 s) are dropped before latencies are computed, as the dataset's loader nqDataLoader.py
    (sanityCheck) drops them. The first round kept them, which gave one latency of about 1.4e12 ms
    in most files under O4 b.""",
 """  - Rows whose press or release time is not positive (819 rows in 78 of the 116 files, press time
    -1.46e9 to -1.40e9 s, against a median of 396 s for the other rows) are dropped before latencies
    are computed, as the dataset's loader nqDataLoader.py (sanityCheck) drops them. The first round
    kept them, so that the key after each such row had a latency of about 1.4e12 ms (1.4e9 s) in
    these 78 files under O4 b."""),
("""- kind: other
  about: data
  severity: major
  statement: 1.9% of the keystroke rows (178,486 of 9,316,024, in 93 users) repeat an earlier row of
    the same user in every field, the timestamp included to the millisecond. In user 0EA27ICBLF 80%
    of rows are repeats, and among the 53 participants of the analysis subset one user (VCFUOTMSKT)
    has 3,233 repeats in 6,864 rows. Nothing marks them;""",
 """- kind: other
  about: data
  severity: minor
  statement: 1.9% of the keystroke rows (178,486 of 9,316,024, in 93 users) repeat an earlier row of
    the same user in every field, the timestamp included to the millisecond. In user 0EA27ICBLF 80%
    of rows are repeats; 32 of the 53 participants of the analysis subset have repeats, at most
    7,552 rows (COK8G1W7JY, 1.8% of its rows) and at most 6.3% of a participant's rows among the
    three with the most (QCFNDCZPQH). Nothing marks them;"""),
("""differs from the timestamp step by 30 ms or more in half the rows (5th to 95th percentile -165 to
    +86 ms).""",
 """is within 20 ms of the timestamp step in only 38% of the rows (quartiles -32 and +27 ms, 5th to
    95th percentile -165 to +86 ms)."""),
("""UPDRS is "Don't know" for 211 of the 217 users.""",
 """UPDRS is "Don't know" for 209 of the 217 users with keystrokes (219 of all 227 user files)."""),
]
for a,b in R:
    assert s.count(a)==1,a[:60]; s=s.replace(a,b)
open(p,'w').write(s)
EOF
```

```
(Bash completed with no output)
```

**Agent calls Bash**

```bash
python - <<'EOF'
p='attempts/adams-2017-01.yaml'; s=open(p).read()
R=[(" (219 of all 227 user files).", "."),
("""have repeats, at most
    7,552 rows (COK8G1W7JY, 1.8% of its rows) and at most 6.3% of a participant's rows among the
    three with the most (QCFNDCZPQH). Nothing""","""have repeats, the most
    COK8G1W7JY with 7,552 of 416,916 rows. Nothing""")]
for a,b in R:
    assert s.count(a)==1,a[:60]; s=s.replace(a,b)
open(p,'w').write(s)
EOF
grep -n -B2 -A8 "severity: minor\n  statement: 1.9" attempts/adams-2017-01.yaml; sed -n 312,345p attempts/adams-2017-01.yaml
```

```
- No reading reproduces table7-fig6-group-a or table8-fig8-group-b; the default readings are used,
    with the best values over all readings as a bound.
findings:
- kind: other
  about: data
  severity: minor
  statement: 1.9% of the keystroke rows (178,486 of 9,316,024, in 93 users) repeat an earlier row of
    the same user in every field, the timestamp included to the millisecond. In user 0EA27ICBLF 80%
    of rows are repeats; 32 of the 53 participants of the analysis subset have repeats, the most
    COK8G1W7JY with 7,552 of 416,916 rows. Nothing marks them; they look like keystrokes logged or uploaded
    twice, and they inflate keystroke counts and weight the per-user statistics.
  notebook: reproduce_adams_2017.ipynb
  output: finding-repeated-rows
- kind: other
  about: data
  severity: major
  statement: The timing columns do not agree with each other as the project page defines them. Where
    the previous row is the previous key named in Direction and less than 790 ms earlier, latency
    is within 20 ms of the timestamp step in only 38% of the rows (quartiles -32 and +27 ms, 5th to
    95th percentile -165 to +86 ms). Flight time, defined as the time from the previous key's release to this key's press,
[... 14 more lines not kept]
```

**Agent**

Now appending the round-2 verification record.

**Agent calls Bash**

```bash
cat >> attempts/adams-2017-01.yaml <<'EOF'
- date: '2026-12-03'
  kind: agent
  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
  reviewed: Round 2. The full executed notebook after the round-1 revision, with its conclusion cells
    and summary, the helper module tappy.py, the claims file, the attempt record, the README and the
    paper's full text. Its report is transcripts/adams-2017/verifier-2-report.md. No finding in the
    record is rated critical, so the round has no findings to record. The verifier also said of the
    two findings rated major that finding 1 (repeated rows) describes exact repeats, visible from the
    values and easily dropped, with outcomes that do not change under clean, so that minor fits better
    than major; and that major is defensible for finding 2 (timing columns that disagree), as it is
    detectable by comparing the columns. In reply finding 1 is now rated minor and finding 2 is kept
    as major. The verifier listed eight sentences the printed outputs do not support (cells 8, 12,
    30, the table7 notes, finding 1, the table8 deviations and the README); each is corrected below
    under the claim it concerns, or here. Cell 8 and finding 4 now give 209 of the 217 users for the
    UPDRS field. Cell 12, the summary and finding 2 now give the printed share within 20 ms (38%), the
    quartiles (-32 and +27 ms) and the 5th and 95th percentiles (-165 and +86 ms) in place of "30 ms
    or more in half the rows", and 5 hold times near minus one day in place of four. Finding 1 named a
    participant and a count that no output printed and that were wrong; a new cell tagged
    finding-repeated-rows prints the repeats among the 53 (32 participants, the most 7,552 rows in
    COK8G1W7JY), and the finding now gives these. The README now gives the run time printed by the
    notebook (about 24 minutes). The tappy.py docstring said one or more rows per Group B file had a
    non-positive time; it now says 819 rows in 78 of the 116 files, as printed. The notebook cell
    numbers the verifier cites are those of the notebook it reviewed; the new cell after the
    table3-analysis-subset cell shifts later cells by one.
  results:
  - claim: table3-all-participants
    agrees: true
    outcome: reproduced
    reason: 'Cell 16: 217 / 162 / 55, Mild 64, Medium 70, Severe 24, all within tolerance.'
    response: No change.
  - claim: table3-analysis-subset
    agrees: true
    outcome: reproduced
    reason: 'Cell 19: 53 / 20 / 33, 26 M / 27 F, 10 with tremors, sidedness 7 / 8 / 5. Without the
      assumption the count is 52 and sidedness "None" is 4, outside tolerance. The assumption (an
      empty Impact field counts as Mild) is stated in the deviations and is reasonable, since Table
      3''s 68 = 64 + 4.'
    response: No change.
  - claim: table7-fig6-group-a
    agrees: true
    outcome: not_reproduced
    reason: 'Cells 25 and 26: 0 of 192 combinations under all 5 claim seeds and seeds 0 to 9. The O3 b
      reading (2017 scikit-learn defaults) is partly resolved: the gaps are now stated, but there was
      no run under 0.19; this does not bear on any outcome. Two sentences are not supported by the
      outputs. Cell 30 and the table7 notes say random features under O1 a, e-a and d give "52% to
      53%", but cell 29 prints medians of 51.9, 51.3 and 52.6, so the range is 51% to 53%. The table7
      notes say "Over all combinations sensitivity is at most 75%", which holds under the claim seed
      only; under seeds 0 to 9 cell 26 prints a maximum sensitivity of 95 (seed 4).'
    response: Cell 30 and the notes now say 51% to 53%. The notes and cell 30 now say sensitivity is at
      most 75% under the claim seed and at most 95% under seeds 0 to 9 (seed 4). No run under
      scikit-learn 0.19 was made, as it cannot be installed on the entry's Python 3.13; the deviation
      already says so. Outcome unchanged.
  - claim: fig7-group-a-probabilities
    agrees: true
    outcome: reproduced
    reason: 'Cell 32: 4 of 384 readings match, and the count is 4 / 2 / 4 / 0 / 20 over the five seeds.
      I agree only as the letter of the criterion. Every match is grouped by predicted class, which is
      circular: cell 29 shows 118 of 120 readings on noise features reach p < 0.01 this way. The
      record, the result text and the README all say the match is not evidence. B1 remains the only
      round-1 point that bears on a conclusion: the criterion follows the paper''s own wording (paper
      line 619), so this is not a misreading by the claims file, but a reader should treat the outcome
      as uninformative, and the attempt has put that question to one. Under the true-status grouping
      Group A reaches p < 0.01 only under the upward-biased schemes O1 b, e-b and c.'
    response: No change. The outcome follows the criterion as written, the record and notebook already
      say the match is not evidence, and the question is in questions/adams-2017.yaml.
  - claim: latency-better-than-hold
    agrees: true
    outcome: not_reproduced
    reason: Cell 35. The record's counts match the outputs.
    response: No change.
  - claim: ensemble-better-than-single-models
    agrees: true
    outcome: not_reproduced
    reason: Cell 38. The record's counts match the outputs. B5 is resolved, the 4 readings are listed in
      cell 38.
    response: No change.
  - claim: lda-improves-accuracy
    agrees: true
    outcome: not_reproduced
    reason: Cell 41. The record's counts match the outputs. B6 is resolved, the text in cell 42 now says
      the no-LDA arm is in effect a 7-model ensemble.
    response: No change.
  - claim: weight-1-2-optimal
    agrees: true
    outcome: not_reproduced
    reason: Cell 44. The record's counts match the outputs.
    response: No change.
  - claim: individual-features-unreliable
    agrees: true
    outcome: not_reproduced
    reason: Cell 47. The assumption is stated (O1 a with O3 a, O4 a, O5 a and cleaned rows, the
      defaults the claims file names for the 400-words claim) and is reasonable. The comparison still
      cannot discriminate (the ensemble scores 43.4%, below the 62.3% majority class), and the record
      says so.
    response: No change.
  - claim: group-b-subset
    agrees: true
    outcome: blocked
    reason: 'Blocked (metadata_insufficient). Cell 55: there are no medication columns, and the readme
      has 0 mentions of dopa, medication, drug or treatment.'
    response: No change.
  - claim: table8-fig8-group-b
    agrees: true
    outcome: not_reproduced
    reason: 'Cell 59. The table8 deviations give "press time near -1.4e9 s" and "a latency of about
      1.4e12 ms" in the first round, but neither value is printed; cell 54 prints only the count (819
      rows in 78 files).'
    response: The Group B data check (cell 54, now 55) now prints the press and release times of the
      dropped rows (press -1.46e9 to -1.40e9 s) and the median press time of the kept rows (396 s),
      from which the latency of about 1.4e9 s (1.4e12 ms) after each such row follows. The deviation
      now gives these values. Outcome unchanged.
  - claim: fig9-group-b-probabilities
    agrees: true
    outcome: reproduced
    reason: 'Cell 62: 9 matches, and 4 to 9 under every seed. The same caveat as for fig7 applies (cell
      63: 20 of 20 noise draws reach p < 0.01 grouped by predicted class). The matches also use 54 or
      61 subjects, not 50. Under the true-status grouping, the only one that is not circular, Group B
      never reaches p < 0.01 (cell 62).'
    response: No change. The record and notebook already say the match is not evidence and uses 54 or
      61 subjects, and the question is in questions/adams-2017.yaml.
  - claim: table9-better-than-clinicians
    agrees: true
    outcome: not_reproduced
    reason: Cell 66.
    response: No change.
  - claim: under-400-words-sufficient
    agrees: true
    outcome: not_reproduced
    reason: Cell 50. The assumption is stated (file order, cleaned rows, space keys counted) and is
      reasonable, and the variant using letter keys in time order gives the same outcome.
    response: No change.
  - claim: abstract-two-groups-combined
    agrees: true
    outcome: not_reproduced
    reason: Cell 69.
    response: No change.
EOF
python -c "import yaml;d=yaml.safe_load(open('attempts/adams-2017-01.yaml'));print(len(d['verifications']))"; date -u
```

```
2
Thu Dec  3 05:16:09 UTC 2026
```

**Agent**

Record written. Entry files changed after the last run, so I'm running it again.

**Agent calls Bash**

```bash
grep -n "—\|rather" attempts/adams-2017-01.yaml entries/adams-2017/README.md; python tools/entry.py all entries/adams-2017 2>&1 | tail -5; date -u
```

```
Installed kernelspec registry-adams-2017 in executed/adams-2017/.venv/share/jupyter/kernels/registry-adams-2017
0 error(s)
pass  reproduce_adams_2017.ipynb  (1441 s)
Thu Dec  3 05:40:27 UTC 2026
```

**Agent calls Bash**

```bash
python - <<'EOF' > $TMPDIR/out2.txt
import json
nb=json.load(open('executed/adams-2017/reproduce_adams_2017.ipynb'))
for i,c in enumerate(nb['cells']):
    if c['cell_type']!='code': continue
    print('=====',i,c['metadata'].get('tags'))
    for o in c.get('outputs',[]):
        print(''.join(o.get('text', o.get('data',{}).get('text/plain','')))[:2500])
EOF
diff <(grep -v " s; \| in [0-9]* s\|run time\|read in" $TMPDIR/out.txt) <(grep -v " s; \| in [0-9]* s\|run time\|read in" $TMPDIR/out2.txt) && echo IDENTICAL; tail -1 $TMPDIR/out2.txt; python tools/entry.py check entries/adams-2017 2>&1 | tail -3
```

```
IDENTICAL

0 error(s)
```

**Agent calls Bash**

```bash
grep "run time" $TMPDIR/out2.txt; git status --short | grep -v "^??"
```

```
Notebook run time: 23.8 min; peak memory 5.1 GB
 M attempts/adams-2017-01.yaml
 M entries/adams-2017/README.md
 M entries/adams-2017/reproduce_adams_2017.ipynb
 M entries/adams-2017/tappy.py
```

**Agent**

No outcome changed. The verifier agreed with all 15 in round 2, and I proposed no changes, so there is nothing for a third round. The outcomes stay at 4 reproduced, 10 not reproduced and 1 blocked (group-b-subset). The final `python tools/entry.py all entries/adams-2017` passed in 23.8 min with 0 errors, and its claim outputs are identical to the run before.

**What I corrected or added, by report point:**
- **Finding 1 (repeated rows):** the claim that one participant (VCFUOTMSKT) has 3,233 repeats in 6,864 rows was never printed. A new cell tagged `finding-repeated-rows` now prints the repeats among the 53 participants, and it shows the claim was wrong: 32 of the 53 have repeats, and the most is COK8G1W7JY with 7,552 of 416,916 rows. The finding now says that. I also lowered its severity from `major` to `minor`, as the verifier suggested, since the repeats are exact and easy to drop.
- **Finding 2 (timing columns):** "30 ms or more in half the rows" is replaced by what the notebook prints: only 38% of latencies are within 20 ms of the timestamp step, the quartiles are −32 and +27 ms, and the 5th and 95th percentiles are −165 and +86 ms. The same fix is in cell 12 and the summary, and the count of hold times near minus one day is now 5 rather than four. The finding stays `major`, which the verifier called defensible.
- **Cell 8 and finding 4:** the UPDRS "Don't know" count is now 209 of the 217 users, not 211.
- **table7 (cell 30 and notes):** the range for random features is now 51% to 53%. The sensitivity cap of 75% now says it holds under the claim seed only; under seeds 0 to 9 it reaches 95% (seed 4).
- **table8 deviations:** the notebook now prints the press times of the dropped Group B rows (−1.46e9 to −1.40e9 s) and the median press time of the kept rows (396 s). The 1.4e12 ms latency the deviation mentions follows from those, and the deviation now cites them.
- **README:** run time corrected to about 24 minutes.
- **`tappy.py`:** a docstring said every Group B file had bad rows; it now says 819 rows in 78 of the 116 files.
- **Round 2 in the record:** added under `verifications`, with the verifier's reasons for each claim and my response. No finding is rated `critical`, so the round has no `findings` entries. Its comments on findings 1 and 2 are recorded under `reviewed` instead.

**What I did not do:**
- I did not run the analysis under scikit-learn 0.19, which the verifier noted as partly resolved. That version cannot be installed on the entry's Python 3.13, the deviation already says so, and the verifier said it does not bear on any outcome.
- Fig7 and fig9 stay "reproduced", following the criterion as written. The verifier agrees with that wording but considers both outcomes uninformative, because grouping by predicted class makes the test significant by construction. The record and notebook already say this, and the question is already open for a reader in `questions/adams-2017.yaml`.
- The verifier reported no new place where the claims file misreads the paper, so I added no new questions.

Adding a cell shifts later notebook cells by one, so the verifier's cell numbers are one lower than the new notebook's from cell 20 on. The record notes this. Nothing is committed.

## End of run

28 turns, 52 minutes, $1.39 at API prices, result: success.
