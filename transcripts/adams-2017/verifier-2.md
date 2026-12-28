# adams-2017 · verifier-2 · run 47032567014

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  ls -la; ls paper docs 2>/dev/null; cat round-1-report.md
```

```
total 304
drwxr-xr-x 6 runner runner    4096 Dec  3 04:38 .
drwxr-xr-x 8 runner runner    4096 Dec  3 04:38 ..
crw-rw-rw- 1 nobody nogroup   1, 3 Dec  3 04:04 .bash_profile
crw-rw-rw- 1 nobody nogroup   1, 3 Dec  3 04:04 .bashrc
drwxr-xr-x 5 runner runner    4096 Dec  3 04:38 .claude
-rw-r--r-- 1 runner runner       0 Dec  3 04:38 .env
-rw-r--r-- 1 runner runner       0 Dec  3 04:38 .env.development
-rw-r--r-- 1 runner runner       0 Dec  3 04:38 .env.development.local
-rw-r--r-- 1 runner runner       0 Dec  3 04:38 .env.local
-rw-r--r-- 1 runner runner       0 Dec  3 04:38 .env.production
-rw-r--r-- 1 runner runner       0 Dec  3 04:38 .env.production.local
-rw-r--r-- 1 runner runner       0 Dec  3 04:38 .env.test
-rw-r--r-- 1 runner runner       0 Dec  3 04:38 .env.test.local
drwx------ 2 runner runner    4096 Dec  3 04:38 .git
crw-rw-rw- 1 nobody nogroup   1, 3 Dec  3 04:04 .gitconfig
crw-rw-rw- 1 nobody nogroup   1, 3 Dec  3 04:04 .github
-rw-r--r-- 1 runner runner       0 Dec  3 04:38 .gitmodules
crw-rw-rw- 1 nobody nogroup   1, 3 Dec  3 04:04 .idea
crw-rw-rw- 1 nobody nogroup   1, 3 Dec  3 04:04 .mcp.json
[... 77 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat README.md; cat adams-2017-01.yaml
```

```
<persisted-output>
Output too large (40.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/bb78d678-40ca-4346-8208-61bfe909d2dc/tool-results/bjprod2xx.txt

Preview (first 2KB):
# Adams (2017) from PhysioNet tappy

Tests the findings of [Adams (2017)](https://doi.org/10.1371/journal.pone.0188226) on
[PhysioNet tappy 1.0.0](https://physionet.org/content/tappy/1.0.0/), the Tappy keystroke logs of
the paper's Group A, with the paper's independent test set, the neuroQWERTY MIT-CSXPD dataset
([PhysioNet nqmitcsxpd 1.0.0](https://physionet.org/content/nqmitcsxpd/1.0.0/)), as an outside
input.

| Claim | Outcome |
|---|---|
| Complete cohort of Table 3 (217 participants, 162 PD) | Reproduced |
| Analysis subset of Table 3 (53 participants, 20 PD) | Reproduced, resting on an assumption |
| 100% sensitivity, specificity and accuracy on Group A (Table 7, Fig 6) | Not reproduced |
| Welch ANOVA of Group A probabilities (Fig 7) | Reproduced by the letter of the criterion, seed sensitive (see below) |
| Latency features more accurate than Hold features | Not reproduced |
| Ensemble better than single models | Not reproduced |
[... 18 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat adams-2017.yaml
```

```
# Claims for Adams (2017), PLoS ONE 12(11), e0188226, on PhysioNet tappy (Tappy Keystroke Data).
# Written by an agent (model claude-opus-5-5, Claude Code, runner GitHub Actions), 2026-12-03,
# protocol pilot-20 (docs/protocol.md, Reader).
#
# Text read: the version of record as served by Europe PMC (PMC5708704, open access JATS,
# flattened to paper/10.1371-journal.pone.0188226.txt), with Introduction, Materials and
# methods, Results and discussion, Conclusion, Tables 1 to 9 and the figure legends. The paper
# has no supplement. No PDF was available. The two display equations (Eq 1, the n-tuple
# sequence, and Eq 2, the weighted combination of probabilities) were lost in extraction; the
# sentences around Eq 2 say it is a weighted mean of the Hold and Latency probabilities with
# Wt = 1.2 on Latency, and its exact form is named as open below. Figs 1 to 9 are images; Fig 3
# (the keyboard area captured) is described in the text only.
#
# Code: the paper links no code. Features were extracted by a custom VB.NET application with the
# Math.NET Numerics library, and the classification used Python and scikit-learn with default
# parameters (Materials and methods, Data analysis and Data reliability and cross-validation);
# neither program is published.
#
# Data the paper used.
# - Group A, the Tappy cohort (the dataset). 217 participants who installed the Tappy keylogger on
[... 420 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat /home/runner/.claude/projects/-home-runner-work--temp-work/bb78d678-40ca-4346-8208-61bfe909d2dc/tool-results/bjprod2xx.txt
```

```
<persisted-output>
Output too large (40.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/bb78d678-40ca-4346-8208-61bfe909d2dc/tool-results/b1ozqk061.txt

Preview (first 2KB):
# Adams (2017) from PhysioNet tappy

Tests the findings of [Adams (2017)](https://doi.org/10.1371/journal.pone.0188226) on
[PhysioNet tappy 1.0.0](https://physionet.org/content/tappy/1.0.0/), the Tappy keystroke logs of
the paper's Group A, with the paper's independent test set, the neuroQWERTY MIT-CSXPD dataset
([PhysioNet nqmitcsxpd 1.0.0](https://physionet.org/content/nqmitcsxpd/1.0.0/)), as an outside
input.

| Claim | Outcome |
|---|---|
| Complete cohort of Table 3 (217 participants, 162 PD) | Reproduced |
| Analysis subset of Table 3 (53 participants, 20 PD) | Reproduced, resting on an assumption |
| 100% sensitivity, specificity and accuracy on Group A (Table 7, Fig 6) | Not reproduced |
| Welch ANOVA of Group A probabilities (Fig 7) | Reproduced by the letter of the criterion, seed sensitive (see below) |
| Latency features more accurate than Hold features | Not reproduced |
| Ensemble better than single models | Not reproduced |
[... 18 more lines not kept]
```

**Agent**

Odd; let me read files directly.

**Agent calls Read**

```json
{
 "file_path": "README.md"
}
```

```
1	# Adams (2017) from PhysioNet tappy
2	
3	Tests the findings of [Adams (2017)](https://doi.org/10.1371/journal.pone.0188226) on
4	[PhysioNet tappy 1.0.0](https://physionet.org/content/tappy/1.0.0/), the Tappy keystroke logs of
5	the paper's Group A, with the paper's independent test set, the neuroQWERTY MIT-CSXPD dataset
6	([PhysioNet nqmitcsxpd 1.0.0](https://physionet.org/content/nqmitcsxpd/1.0.0/)), as an outside
7	input.
8	
9	| Claim | Outcome |
10	|---|---|
11	| Complete cohort of Table 3 (217 participants, 162 PD) | Reproduced |
12	| Analysis subset of Table 3 (53 participants, 20 PD) | Reproduced, resting on an assumption |
13	| 100% sensitivity, specificity and accuracy on Group A (Table 7, Fig 6) | Not reproduced |
14	| Welch ANOVA of Group A probabilities (Fig 7) | Reproduced by the letter of the criterion, seed sensitive (see below) |
15	| Latency features more accurate than Hold features | Not reproduced |
16	| Ensemble better than single models | Not reproduced |
17	| LDA improves accuracy | Not reproduced |
18	| Weight 1.2 optimal | Not reproduced |
19	| Individual features unreliable | Not reproduced |
20	| Group B subset (50 subjects, 12 PD) | Blocked: the dataset has no medication records |
[... 33 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "adams-2017-01.yaml"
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
cd  python3 - <<'EOF' > $TMPDIR/nb.txt
import json
nb=json.load(open('reproduce_adams_2017.ipynb'))
for i,c in enumerate(nb['cells']):
    print(f"\n===== CELL {i} [{c['cell_type']}] =====")
    print(''.join(c['source']))
    for o in c.get('outputs',[]):
        if 'text' in o: print('--- OUT ---'); print(''.join(o['text']))
        elif 'data' in o and 'text/plain' in o['data']: print('--- OUT ---'); print(''.join(o['data']['text/plain']))
        elif o.get('output_type')=='error': print('--- ERR ---', o['ename'], o['evalue'])
EOF
wc -l $TMPDIR/nb.txt; grep -n "===== CELL" $TMPDIR/nb.txt | head -100
```

```
1869 /tmp/claude-1001/nb.txt
2:===== CELL 0 [markdown] =====
55:===== CELL 1 [code] =====
98:===== CELL 2 [markdown] =====
101:===== CELL 3 [code] =====
149:===== CELL 4 [markdown] =====
159:===== CELL 5 [code] =====
174:===== CELL 6 [markdown] =====
179:===== CELL 7 [code] =====
208:===== CELL 8 [markdown] =====
213:===== CELL 9 [code] =====
240:===== CELL 10 [markdown] =====
246:===== CELL 11 [code] =====
274:===== CELL 12 [markdown] =====
286:===== CELL 13 [markdown] =====
293:===== CELL 14 [code] =====
300:===== CELL 15 [markdown] =====
309:===== CELL 16 [code] =====
347:===== CELL 17 [markdown] =====
353:===== CELL 18 [markdown] =====
[... 54 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt",
 "limit": 700
}
```

```
1	
2	===== CELL 0 [markdown] =====
3	# Reproducing Adams (2017) on PhysioNet tappy
4	
5	Paper. Adams WR (2017). High-accuracy detection of early Parkinson's Disease using multiple
6	characteristics of finger movement while typing. *PLoS ONE* 12(11): e0188226.
7	[doi:10.1371/journal.pone.0188226](https://doi.org/10.1371/journal.pone.0188226). The claims file
8	(`claims/adams-2017.yaml`) was written from the version of record in Europe PMC (PMC5708704); the
9	paper has no supplement and links no code.
10	
11	Dataset. [PhysioNet tappy 1.0.0](https://physionet.org/content/tappy/1.0.0/)
12	(doi:10.13026/c2k08d), Tappy Keystroke Data. It is the only published version, and the one the
13	paper's data statement points to; it is pinned for that reason. Files read whole and checked
14	against `SHA256SUMS.txt` of the version:
15	
16	| File | SHA-256 |
17	|---|---|
18	| Archived-Data.zip | d5fb550625211deed5a712705316bb4c79593d752f8403d9dc25e58c8230e580 |
19	| Archived-users.zip | a15f5eeac9004aaba0aa3c31b81d791256b6012bc8ae64f6fc556cd607df77fd |
20	
[... 680 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt",
 "offset": 700,
 "limit": 600
}
```

```
700	print(NZ.groupby("O1").agg(acc_median=("acc", "median"), acc_max=("acc", "max"), auc_median=("auc", "median"),
701	                           auc_max=("auc", "max"), table7_within=("within", "sum"),
702	                           F_predicted_median=("F predicted", "median"),
703	                           predicted_p_below_001=("p predicted", lambda s: int((s < 0.01).sum())),
704	                           F_true_max=("F true", "max"),
705	                           true_p_below_001=("p true", lambda s: int((s < 0.01).sum()))).round(3).to_string())
706	print("\nSame readings on the real features (claim seed), median and max accuracy and AUC:")
707	print(R7.groupby("O1").agg(acc_median=("acc", "median"), acc_max=("acc", "max"), auc_median=("auc", "median"),
708	                           auc_max=("auc", "max")).round(3).to_string())
709	--- OUT ---
710	Random features, 20 draws, by O1 reading:
711	     acc_median  acc_max  auc_median  auc_max  table7_within  F_predicted_median  predicted_p_below_001  F_true_max  true_p_below_001
712	O1                                                                                                                                   
713	a        51.887   77.358       0.500    0.830              0             128.961                     20      22.540                 2
714	b        78.302   90.566       0.856    0.959              1             131.727                     20      89.574                19
715	c        81.132   92.453       0.870    0.961              0             222.162                     20      85.203                20
716	d        52.632   78.947       0.517    0.864              0              42.719                     18       7.869                 0
717	e-a      51.333   77.000       0.500    0.792              0             128.961                     20      22.540                 2
718	e-b      78.167   90.333       0.867    0.967              1             131.727                     20      89.574     
[... 581 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt",
 "offset": 1299,
 "limit": 580
}
```

```
1299	===== CELL 50 [code] =====
1300	S15 = seed_of("under-400-words-sufficient")
1301	rows = []
1302	for n in (2000, 500):
1303	    Fn = tappy.feature_table(keys_clean, ids, True, False, first_n=n)
1304	    for off in OFFSETS:
1305	        ev = tappy.evaluate(Fn[tappy.HOLD_FEATURES].to_numpy(), Fn[tappy.LAT_FEATURES].to_numpy(), y, "a", S15 + off, False)
1306	        r = tappy.readout(ev, y, "a", "a")
1307	        rows.append({"N": n, "seed": S15 + off, "missing features": int(Fn.isna().sum().sum()),
1308	                     **{m: r[m] for m in ("sens", "spec", "acc", "auc")}})
1309	W400 = pd.DataFrame(rows)
1310	# Variant: rows in time order (date and timestamp) and only letter keys (hand L or R) counted.
1311	kk = keys_clean[keys_clean.user.isin(ids)].copy()
1312	kk["_t"] = kk.date.astype(str) + " " + kk.ts.astype(str)
1313	in_order = kk.groupby("user", observed=True)["_t"].apply(lambda s: pd.Index(s).is_monotonic_increasing)
1314	print("Participants whose rows are in time order in file order:", int(in_order.sum()), "of", len(in_order))
1315	kk = kk.sort_values(["user", "_t"], kind="stable")
1316	kk = kk[kk.hand.isin(["L", "R"])]
1317	rows = []
1318	for n in (2000, 500):
[... 552 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 -c "
import json
nb=json.load(open('reproduce_adams_2017.ipynb'))
for i,c in enumerate(nb['cells']):
    m=c.get('metadata',{})
    if m: print(i,m)
"; grep -n "VCFUOTMSKT\|3233\|3,233\|6864\|1.4e9\|1.4e12" reproduce_adams_2017.ipynb | head; grep -n "14 min\|minutes" README.md
```

```
1 {'execution': {'iopub.execute_input': '2026-12-03T04:05:57.744214Z', 'iopub.status.busy': '2026-12-03T04:05:57.743979Z', 'iopub.status.idle': '2026-12-03T04:06:35.577441Z', 'shell.execute_reply': '2026-12-03T04:06:35.576529Z'}}
3 {'execution': {'iopub.execute_input': '2026-12-03T04:06:35.579264Z', 'iopub.status.busy': '2026-12-03T04:06:35.579077Z', 'iopub.status.idle': '2026-12-03T04:06:50.822365Z', 'shell.execute_reply': '2026-12-03T04:06:50.821459Z'}, 'tags': ['sanity']}
5 {'execution': {'iopub.execute_input': '2026-12-03T04:06:50.824330Z', 'iopub.status.busy': '2026-12-03T04:06:50.824150Z', 'iopub.status.idle': '2026-12-03T04:06:50.926008Z', 'shell.execute_reply': '2026-12-03T04:06:50.924925Z'}, 'tags': ['finding-unlinked-users']}
7 {'execution': {'iopub.execute_input': '2026-12-03T04:06:50.927818Z', 'iopub.status.busy': '2026-12-03T04:06:50.927635Z', 'iopub.status.idle': '2026-12-03T04:06:50.954409Z', 'shell.execute_reply': '2026-12-03T04:06:50.953359Z'}, 'tags': ['finding-blank-impact']}
9 {'execution': {'iopub.execute_input': '2026-12-03T04:06:50.956412Z', 'iopub.status.busy': '2026-12-03T04:06:50.956074Z', 'iopub.status.idle': '2026-12-03T04:06:59.561298Z', 'shell.execute_reply': '2026-12-03T04:06:59.560327Z'}, 'tags': ['finding-repeated-rows']}
11 {'execution': {'iopub.execute_input': '2026-12-03T04:06:59.563214Z', 'iopub.status.busy': '2026-12-03T04:06:59.562992Z', 'iopub.status.idle': '2026-12-03T04:07:28.415654Z', 'shell.execute_reply': '2026-12-03T04:07:28.414723Z'}, 'tags': ['finding-timing-columns']}
14 {'execution': {'iopub.execute_input': '2026-12-03T04:07:28.417576Z', 'iopub.status.busy': '2026-12-03T04:07:28.417354Z', 'iopub.status.idle': '2026-12-03T04:07:28.596572Z', 'shell.execute_reply': '2026-12-03T04:07:28.595769Z'}, 'tags': ['sanity']}
16 {'execution': {'iopub.execute_input': '2026-12-03T04:07:28.598732Z', 'iopub.status.busy': '2026-12-03T04:07:28.598531Z', 'iopub.status.idle': '2026-12-03T04:07:28.615744Z', 'shell.execute_reply': '2026-12
[... 26 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n -i "welch\|Fig 7\|Fig 9" paper/*.txt | head -30
```

Result: not kept, because it reads the paper's text.

**Agent**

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
- **individual-features-unreliable, not reproduced, `assumed: true`.** Cell 47. The assumption is stated: O1 a with O3 a, O4 a, O5 a and cleaned rows, the defaults the claims file names for the 400-words claim. It is reasonable. The comparison still cannot discriminate (the ensemble scores 43.4%, below the 62.3% majority class), and the record says so.
- **group-b-subset, blocked (metadata_insufficient).** Cell 55: there are no medication columns, and the readme has 0 mentions of dopa, medication, drug or treatment.
- **table8 (cell 59), table9 (cell 66), abstract (cell 69): not reproduced.**
- **under-400-words-sufficient, not reproduced, `assumed: true`.** Cell 50. The assumption is stated: file order, cleaned rows, space keys counted. It is reasonable, and the variant using letter keys in time order gives the same outcome.

### 2. Sentences the printed outputs do not support

- **Cell 12:** "6 are negative, four of them about minus one day". Cell 11 prints 5 values below −8.6e7 ms. Finding 2 correctly says 5.
- **Cell 8:** "The UPDRS field is 'Don't know' for 211 of 217 users". Cell 7 prints 209 among the 217 users with keystrokes (219 among all 227). Finding 4 repeats the 211.
- **Cell 12 and finding 2:** "differ by 30 ms or more in half the rows". Cell 11 prints only the quartiles (−32.1 and +26.9 ms) and the share within 20 ms (0.379). That implies somewhat fewer than half differ by 30 ms or more; no printed value gives "half". Cell 12's "by up to 160 ms at the 5th and 95th percentiles" also understates the asymmetry (−164.8 and +86.3).
- **Cell 30 and the table7 notes:** random features under O1 a, e-a and d give "52% to 53%". Cell 29 prints medians of 51.9, 51.3 and 52.6, so the range is 51% to 53%.
- **table7 notes:** "Over all combinations sensitivity is at most 75%". This holds under the claim seed only. Under seeds 0–9, cell 26 prints a maximum sensitivity of 95 (seed 4). Cell 30 correctly says "under the claim seed".
- **Finding 1:** "one user (VCFUOTMSKT) has 3,233 repeats in 6,864 rows". This is not in the output of cell 9 (the `finding-repeated-rows` cell), which prints only the top 6 users.
- **table8 deviations:** "press time near −1.4e9 s" and "a latency of about 1.4e12 ms" in the first round. Neither value is printed. Cell 54 prints only the count (819 rows in 78 files).
- **README:** "It takes about 14 minutes on 4 CPUs". Cell 72 prints 24.3 min.

Everything else checks out against the outputs:

- The other "**Result:**" sentences (cells 17, 20, 30, 33, 36, 39, 42, 45, 48, 51, 56, 60, 64, 67, 70).
- The Summary (cell 71).
- The rest of the README and of the record's notes.

**My round-1 reasons in the record:** the `verifications` entries give them faithfully and in substance in my own wording. That includes `agrees: false` with "blocked" for group-b-subset, and the items from section C.

### 3. Round-1 points

**Resolved:**
- **B2:** the noise-feature baseline is in cell 29 and the text in cell 30.
- **B3:** the claim is now blocked, the readme is quoted in cell 55, and reading (ii) is marked as the attempt's assumption.
- **B4:** the 24-of-27 count is printed in cell 47, with text in cell 48.
- **B5:** the 4 readings are listed in cell 38.
- **B6:** the text in cell 42 now says the no-LDA arm is in effect a 7-model ensemble.
- **B8:** cell 60, with the 10.3% printed in cell 54.
- **B9:** the time-order variant is in cell 50.
- **Section C:**
  - The Group B conversion check is now printed in cell 54. It exposed rows with negative press times, which are now dropped.
  - The readme is quoted.
  - Fold-level fit failures are printed (0 with LDA, cells 23 and 41).
  - The predicted-group sizes and noise baselines are printed (cells 32 and 63).
- **B7 and B10:** these needed no change.

**Partly resolved:** the O3 b reading (2017 scikit-learn defaults). The gaps are now stated, but there was no run under 0.19. This does not bear on any outcome.

**Remaining that bears on a conclusion:** B1 only. The fig7 and fig9 "reproduced" outcomes rest on a criterion that also counts the predicted-class grouping, which is significant by construction (cells 29, 32 and 63). The criterion follows the paper's own wording (paper line 619), so this is not a misreading by the claims file. But a reader should treat both outcomes as uninformative, and the attempt has put that question to one. Under the true-status grouping, the only one that is not circular, Group B never reaches p < 0.01 (cell 62), and Group A does only under the upward-biased schemes O1 b, e-b and c (cells 32 and 29).

### 4. Critical findings

No finding in the attempt record is rated `critical`.

The two data findings rated `major` both describe problems that are visible in the files themselves, so neither would be critical:
- **Finding 1 (repeated rows):** these are exact repeats, visible from the values and easily dropped, and the outcomes do not change under `clean`. By the definitions, `minor` fits better than `major`.
- **Finding 2 (timing columns that disagree):** this is detectable by comparing the columns. `major` is defensible.

## End of run

13 turns, 2 minutes, $1.24 at API prices, result: success.
