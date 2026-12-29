# morea-2025 · verifier-2 · run 50766316298

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  ls -la; ls paper docs 2>/dev/null; cat round-1-report.md
```

```
total 276
drwxr-xr-x 6 runner runner    4096 Dec 21 09:21 .
drwxr-xr-x 8 runner runner    4096 Dec 21 09:21 ..
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 21 09:04 .bash_profile
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 21 09:04 .bashrc
drwxr-xr-x 5 runner runner    4096 Dec 21 09:21 .claude
-rw-r--r-- 1 runner runner       0 Dec 21 09:21 .env
-rw-r--r-- 1 runner runner       0 Dec 21 09:21 .env.development
-rw-r--r-- 1 runner runner       0 Dec 21 09:21 .env.development.local
-rw-r--r-- 1 runner runner       0 Dec 21 09:21 .env.local
-rw-r--r-- 1 runner runner       0 Dec 21 09:21 .env.production
-rw-r--r-- 1 runner runner       0 Dec 21 09:21 .env.production.local
-rw-r--r-- 1 runner runner       0 Dec 21 09:21 .env.test
-rw-r--r-- 1 runner runner       0 Dec 21 09:21 .env.test.local
drwx------ 2 runner runner    4096 Dec 21 09:21 .git
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 21 09:04 .gitconfig
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 21 09:04 .github
-rw-r--r-- 1 runner runner       0 Dec 21 09:21 .gitmodules
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 21 09:04 .idea
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 21 09:04 .mcp.json
[... 78 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat README.md; head -50 morea-2025.yaml; echo ----; head -50 morea-2025-01.yaml
```

```
# Morea, Francis, Herzog & Manassi (2025) from OSF 4rn7p

Tests the findings of [Morea et al. (2025)](https://doi.org/10.1167/jov.25.12.16), "Dynamics of
vision: Grouping takes longer than crowding", on [OSF 4rn7p](https://osf.io/4rn7p/), which holds
one vernier threshold per observer and condition for each of the paper's four experiments and the
LAMINART simulation code with one simulated trial per condition.

| Claim | Outcome |
|---|---|
| Exp. 1: flanked thresholds above the unflanked vernier at 160 ms | Reproduced |
| Exp. 1: duration by flanker interaction | Reproduced |
| Exp. 1: less crowding with Cubes or Rectangles than Lines at 160 ms | Reproduced |
| Exp. 1: strong crowding by every flanker at 20 ms | Partially reproduced |
| Exp. 1: no difference between flankers at 20 ms | Reproduced |
| Exp. 1: thresholds drop from 20 to 160 ms for Cubes and Rectangles, not Lines | Reproduced |
| Exp. 1: model evidence follows the behaviour | Reproduced |
| Exp. 1: model segments the Cubes, not the Lines, by 160 ms | Reproduced |
| Exp. 2: strong crowding at 20 ms | Reproduced |
| Exp. 2: flanker by design interaction | Partially reproduced |
| Exp. 2: Cubes preview reduces crowding | Reproduced |
[... 136 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 50,1000p morea-2025-01.yaml
```

```
<persisted-output>
Output too large (34.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/8f83750e-fcf2-47ad-ae76-4abe3f416b49/tool-results/bylgppnvd.txt

Preview (first 2KB):
  output: claim:exp1-uncrowding-160ms
  measured: [1.29, 1.08]
  notes: Under reading (P)(b), family (i), Lines against Cubes at 160 ms t(51.8) = 4.81,
    d = 1.29, adjusted p = 0.0002; Lines against Rectangles t(51.8) = 4.02, d = 1.08,
    p = 0.0028; Cubes against Rectangles t(51.8) = -0.79, p = 1.0. The df and t match the
    paper's. Reading (a) gives t = 4.76, 3.98 and -0.78; (a') t(65) = 4.61, 3.86 and -0.76; paired
    t-tests (c) 5.43, 3.88 and -1.49 (Lines against Rectangles adjusted p 0.029 over 15).
  deviations:
  - Reading (P)(a), the mixed model, was fitted with statsmodels, which gives no Satterthwaite
    df; its t is shown with the df of reading (b). All nine Experiment 1 fits converged. The
    outcome rests on reading (b).
- claim: exp1-crowding-20ms
  outcome: partially_reproduced
  notebook: reproduce_morea_2025.ipynb
  output: claim:exp1-crowding-20ms
  measured: [2.59, 2.80, 2.35]
[... 16 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 50,1000p morea-2025.yaml
```

```
<persisted-output>
Output too large (38.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/8f83750e-fcf2-47ad-ae76-4abe3f416b49/tool-results/bck4xl5qb.txt

Preview (first 2KB):
# (E) Effect sizes. The paper does not define d. Every reported d equals |t| divided by the
#     square root of the number of observers (for example 8.22/sqrt(14) = 2.20; 7.44/sqrt(10)
#     = 2.35); this is read from the numbers, not stated.
# (P) Post hoc tests. Experiments 1 and 2 report post hoc contrasts with fractional degrees of
#     freedom (t(51.8), t(37.2), t(35.9)), which are not paired t-tests; their figure legends
#     call them "post hoc paired t-tests". Readings: (b) contrasts from the two-way
#     repeated-measures ANOVA's univariate model, error strata pooled with Satterthwaite
#     degrees of freedom (as emmeans gives for such a model), the main reading, since only it
#     fits the printed df: a flanker contrast within a duration in Experiment 1 combines two
#     26-df strata (at most 52; printed 51.8), a duration contrast within a flanker combines
#     13- and 26-df strata (at most 39; printed 37.2), and a design contrast within a flanker
#     in Experiment 2 combines two 18-df strata (at most 36; printed 35.9); (a) a linear mixed
#     model with random intercepts for observer and for observer by each factor, which gives
#     the same contrasts; (a') a model with an observer random intercept alone is a variant
#     only, as it gives integer df (65 in Experiment 1, 45 in Experiment 2) and cannot
#     produce the printed values; (c) paired t-tests, a variant. The Bonferroni family
[... 11 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work--temp-work/8f83750e-fcf2-47ad-ae76-4abe3f416b49/tool-results/bylgppnvd.txt"
}
```

```
1	  output: claim:exp1-uncrowding-160ms
2	  measured: [1.29, 1.08]
3	  notes: Under reading (P)(b), family (i), Lines against Cubes at 160 ms t(51.8) = 4.81,
4	    d = 1.29, adjusted p = 0.0002; Lines against Rectangles t(51.8) = 4.02, d = 1.08,
5	    p = 0.0028; Cubes against Rectangles t(51.8) = -0.79, p = 1.0. The df and t match the
6	    paper's. Reading (a) gives t = 4.76, 3.98 and -0.78; (a') t(65) = 4.61, 3.86 and -0.76; paired
7	    t-tests (c) 5.43, 3.88 and -1.49 (Lines against Rectangles adjusted p 0.029 over 15).
8	  deviations:
9	  - Reading (P)(a), the mixed model, was fitted with statsmodels, which gives no Satterthwaite
10	    df; its t is shown with the df of reading (b). All nine Experiment 1 fits converged. The
11	    outcome rests on reading (b).
12	- claim: exp1-crowding-20ms
13	  outcome: partially_reproduced
14	  notebook: reproduce_morea_2025.ipynb
15	  output: claim:exp1-crowding-20ms
16	  measured: [2.59, 2.80, 2.35]
17	  notes: All three 20 ms flanked conditions are far above the unflanked vernier, adjusted p below
18	    1e-5 under both families, and d for Lines is 2.59 as printed. d is 2.80 for Rectangles (paper
19	    2.34) and 2.35 for Cubes (paper 2.80), outside tolerance. The data give t(13) = -10.47 for
20	    Rectangles and -8.78 for Cubes; the paper prints -8.77 for Rectangles and -10.47 for Cubes, so
[... 544 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work--temp-work/8f83750e-fcf2-47ad-ae76-4abe3f416b49/tool-results/bck4xl5qb.txt"
}
```

```
1	# (E) Effect sizes. The paper does not define d. Every reported d equals |t| divided by the
2	#     square root of the number of observers (for example 8.22/sqrt(14) = 2.20; 7.44/sqrt(10)
3	#     = 2.35); this is read from the numbers, not stated.
4	# (P) Post hoc tests. Experiments 1 and 2 report post hoc contrasts with fractional degrees of
5	#     freedom (t(51.8), t(37.2), t(35.9)), which are not paired t-tests; their figure legends
6	#     call them "post hoc paired t-tests". Readings: (b) contrasts from the two-way
7	#     repeated-measures ANOVA's univariate model, error strata pooled with Satterthwaite
8	#     degrees of freedom (as emmeans gives for such a model), the main reading, since only it
9	#     fits the printed df: a flanker contrast within a duration in Experiment 1 combines two
10	#     26-df strata (at most 52; printed 51.8), a duration contrast within a flanker combines
11	#     13- and 26-df strata (at most 39; printed 37.2), and a design contrast within a flanker
12	#     in Experiment 2 combines two 18-df strata (at most 36; printed 35.9); (a) a linear mixed
13	#     model with random intercepts for observer and for observer by each factor, which gives
14	#     the same contrasts; (a') a model with an observer random intercept alone is a variant
15	#     only, as it gives integer df (65 in Experiment 1, 45 in Experiment 2) and cannot
16	#     produce the printed values; (c) paired t-tests, a variant. The Bonferroni family
17	#     is not stated: (i) all pairwise contrasts among the six cells of the 2 by 3 design (15),
18	#     or (ii) only the contrasts the paper reports.
19	schema_version: 2
20	paper: doi:10.1167/jov.25.12.16
[... 705 more lines not kept]
```

**Agent**

Now the notebook outputs.

**Agent calls Bash**

```bash
cd  python3 - <<'EOF' > $TMPDIR/nb.txt
import json
nb=json.load(open('reproduce_morea_2025.ipynb'))
for i,c in enumerate(nb['cells']):
    tags=c.get('metadata',{}).get('tags',[])
    print(f"=== CELL {i} [{c['cell_type']}] tags={tags}")
    src=''.join(c['source'])
    if c['cell_type']=='markdown': print(src)
    else:
        print(src[:600] + ('...' if len(src)>600 else ''))
        for o in c.get('outputs',[]):
            if 'text' in o: print('OUT>', ''.join(o['text']))
            elif 'data' in o and 'text/plain' in o['data']: print('OUT>', ''.join(o['data']['text/plain'])[:3000])
            elif o.get('output_type')=='error': print('ERR>', o['ename'], o['evalue'])
EOF
wc -l $TMPDIR/nb.txt; grep -n "=== CELL" $TMPDIR/nb.txt | wc -l
```

```
1278 /tmp/claude-1001/nb.txt
96
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt"
}
```

```
1	=== CELL 0 [markdown] tags=[]
2	# Reproducing Morea, Francis, Herzog & Manassi (2025) from OSF 4rn7p
3	
4	**Paper.** Morea, Francis, Herzog & Manassi (2025), "Dynamics of vision: Grouping takes longer
5	than crowding", *Journal of Vision* 25(12):16, doi:10.1167/jov.25.12.16. The claims file
6	(`claims/morea-2025.yaml`) was written from the version of record (Europe PMC, PMC12517361); the
7	paper cites no supplement and links no analysis code.
8	
9	**Dataset.** OSF project [4rn7p](https://osf.io/4rn7p/) ("Preview crowding",
10	doi:10.17605/osf.io/4rn7p), OSF Storage only, no components, no wiki, no README. Project
11	`date_modified` 2025-07-16T08:14:56.242640, recorded as the dataset's version. Files read, each at
12	the version the target list gives, with its SHA-256 checked (printed below):
13	
14	| File | Version | SHA-256 |
15	|---|---|---|
16	| `Behavioral Data/EXP1.csv` | 1 | 30d49b77afc5d9b781814479feeac444a505a0056c947ab6cd946c9008f45617 |
17	| `Behavioral Data/EXP2.csv` | 1 | 22990bbcf00699883bc1fbdb6ee484a5f84c7b695537098df30c26c78164d38a |
18	| `Behavioral Data/EXP3.csv` | 2 | c0c3af7d1d4d53d8464c988974a012ddd34650290e49c25eeebbf32dd8a53db6 |
19	| `Behavioral Data/EXP4.csv` | 1 | 8a4842701cac7db1f93075ae96d3b14ff428af047eb327563058ea903a321be4 |
20	| `OSFfiles.zip` | 2 | aaa35f954b1fca32d36657a24b8a1b5292715bf782eaa01b1695f2a46fcc4ec9 |
[... 665 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt",
 "offset": 686,
 "limit": 600
}
```

```
686	a_t            0.162
687	a_p15              1
688	a1_t           0.158
689	a1_df             45
690	a1_p15             1
691	c_t            0.168
692	c_d           0.0531
693	c_p15              1
694	c_pRep             1
695	paper's test (b), family (i): adjusted p >= 0.05: True
696	means: Lines 20 ms 1139.3 , Lines preview 1122.8
697	paper's printed t(35.9) = 1.62 and d = 0.51: 1.62/sqrt(10) = 0.512, so its d follows its t; data t = 0.162, ratio printed/data = 10.0
698	
699	=== CELL 50 [markdown] tags=[]
700	**Result: reproduced.** The contrast is not significant: t(35.9) = 0.16, d = 0.05, adjusted
701	p = 1.0, and no variant finds an effect. The paper prints t(35.9) = 1.62, d = 0.51 for this
702	contrast, about ten times the t the data give; its d is its t divided by the square root of 10
703	(0.512), so the printed d was computed from the printed t. Its other three Experiment 2 contrasts
704	match the data to the printed precision.
705	
[... 574 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -o ".\{200\}51\.8.\{200\}" paper/*.txt | head; grep -c "^- id:" morea-2025.yaml; grep -c "^- claim:" morea-2025-01.yaml; grep "^  outcome:" morea-2025-01.yaml | sort | uniq -c; grep -n "assumed" morea-2025-01.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  grep -o ".\{300\}4\.81.\{300\}" paper/*.txt; grep -o ".\{100\}0\.18) as intermediate.\{50\}" paper/*.txt; grep -o ".\{150\}Central Square.\{50\}" paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  grep -o ".\{300\}Crowding was lower.\{400\}" paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  grep -o ".\{100\}rowding was lower.\{500\}" paper/*.txt; grep -o "t (51[^)]*) = [−0-9.]*" paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  python3 -c "
import json;nb=json.load(open('reproduce_morea_2025.ipynb'))
print(nb['metadata'])
ts=[c['metadata'].get('execution') for c in nb['cells'] if c['cell_type']=='code']
print(ts[0], ts[-1])
"; grep -n "comment\|maximize" preview.py | head; grep -n "def mixed_oneway_F" -A40 preview.py | head -60
```

```
{'kernelspec': {'display_name': 'Python 3', 'language': 'python', 'name': 'python3'}, 'language_info': {'codemirror_mode': {'name': 'ipython', 'version': 3}, 'file_extension': '.py', 'mimetype': 'text/x-python', 'name': 'python', 'nbconvert_exporter': 'python', 'pygments_lexer': 'ipython3', 'version': '3.13.18'}}
{'iopub.execute_input': '2026-12-21T09:07:30.302113Z', 'iopub.status.busy': '2026-12-21T09:07:30.301917Z', 'iopub.status.idle': '2026-12-21T09:07:38.344224Z', 'shell.execute_reply': '2026-12-21T09:07:38.343281Z'} {'iopub.execute_input': '2026-12-21T09:07:43.218739Z', 'iopub.status.busy': '2026-12-21T09:07:43.218582Z', 'iopub.status.idle': '2026-12-21T09:07:43.279354Z', 'shell.execute_reply': '2026-12-21T09:07:43.278478Z'}
320:def mixed_oneway_F(d: pd.DataFrame, level_col: str):
321-    """Reading (b) of exp3-isi-effect: linear mixed model with an observer random intercept,
322-    Wald F test of the condition (statsmodels). statsmodels gives no Satterthwaite or
323-    Kenward-Roger df, so the denominator df is computed from the data: the number of
324-    observations less the rank of the design with observer and condition as fixed effects.
325-    For a random-intercept model the condition effect is a within-observer contrast, so its
326-    Satterthwaite and Kenward-Roger df are this residual df when every observer has every
327-    level; `complete` says whether that holds. On complete data the F equals the
328-    repeated-measures ANOVA's, so readings (a) and (b) of the claims file coincide."""
329-    import statsmodels.formula.api as smf
330-    m = smf.mixedlm(f"threshold ~ C({level_col})", d, groups="observer").fit(reml=True)
331-    names = [x for x in m.fe_params.index if x.startswith("C(")]
332-    k = len(names)
333-    b = m.fe_params[names].values
334-    V = m.cov_params().loc[names, names].values
335-    F = float(b @ np.linalg.solve(V, b)) / k
336-    X = pd.get_dummies(d[["observer", level_col]].astype(str), drop_first=True).astype(float
[... 24 more lines not kept]
```

**Agent**

## Verifier report, round 2: Morea et al. 2025 (OSF 4rn7p)

The claims file has 24 claims and the attempt record has 24 outcomes: 20 reproduced, 3 partially reproduced and 1 not reproduced. One outcome is marked `assumed: true`. The cell numbers have changed since round 1. The cells cited below are those of the re-executed notebook.

### 1. Outcomes

I agree with all 24 stated outcomes. Each one follows from its claim's criterion and the printed outputs:

- **exp1:**
  - exp1-crowding-160ms: cell 13.
  - exp1-interaction: cell 16.
  - exp1-uncrowding-160ms: cell 20.
  - exp1-crowding-20ms, partially reproduced: cell 23.
  - exp1-no-difference-20ms: cell 26.
  - exp1-duration-effect: cell 29.
  - exp1-model: cell 32.
  - exp1-model-segmentation: cell 35.
- **exp2:**
  - exp2-crowding-20ms: cell 40.
  - exp2-interaction, partially reproduced: cell 43.
  - exp2-cubes-preview-uncrowding: cell 46.
  - exp2-lines-preview-no-effect: cell 49.
  - exp2-postview-no-effect: cell 52.
  - exp2-preview-comparable-to-160ms: cell 55.
  - exp2-model: cell 58.
- **exp3:**
  - exp3-isi-effect, partially reproduced: cell 63.
  - exp3-preview-up-to-1000ms: cell 66.
  - exp3-model: cell 69.
- **exp4:**
  - exp4-flanker-effect: cell 74.
  - exp4-cubes-rectangles-uncrowd: cell 78.
  - exp4-gestalt-uncrowd: cell 81.
  - exp4-scrambled-lines-no-uncrowd, not reproduced: cell 84. Scrambled Cubes has adjusted p = 0.0471 under the main reading (a).
  - exp4-table1-pairwise: cell 87, 20 of 21 pairs.
  - exp4-model: cell 90.

**The one assumed outcome, exp2-preview-comparable-to-160ms.** The assumption is stated in the outcome's deviations and is reasonable. The paper gives no measure of "comparable", and both of the claims file's readings agree: a ratio of 1.04 and a Welch p of 0.846 (cell 55).

**Assumptions not marked `assumed`.** Three label mappings are stated as deviations and are reasonable:
- `Square` is taken as the paper's Central-Rectangle, and Table 1's values confirm it (cell 87).
- `Vernier` is taken as the 20 ms unflanked vernier.
- ISI `0` is taken as the no-preview baseline. Version 1 of EXP3.csv lacks this level, which supports the reading (cell 3).

### 2. Sentences the printed numbers do not support

- **Cell 21, and the exp1-uncrowding-160ms notes:** "The degrees of freedom and t values match the paper's to the printed precision" / "The df and t match the paper's." The paper prints Lines vs Rectangles as t(51.8) = **4.04**, but cell 20 gives 4.02. Lines vs Cubes d is 1.29 against the printed 1.28. Both are within tolerance, so the outcome stands, but "to the printed precision" is not true.
- **Cell 30, and the exp1-duration-effect notes:** "All as printed." Lines d is 0.106 (cell 29), which rounds to 0.11, against the printed 0.10. This is trivial.
- **Cell 82:** "Central-Rectangle t(11) = 3.11, d = 0.90, as printed." The paper prints d = 0.89; cell 81 gives 0.898. The attempt record states this one correctly, without "as printed".
- **Cell 6:** the quoted code comment ("A bit after vernier onset to maximize integration") does not appear in any printed output. Cell 5 prints only the `templateTime` lines.
- **Cell 0:** the version dates of EXP3.csv (2024-10-23 and 2025-01-24) are not printed by any cell. Cell 3 shows only the row and ISI comparison.

Everything else is supported by the cells it cites, including the following:
- the Summary (cell 95);
- the log-threshold section (cells 93–94);
- the README;
- the attempt record's notes and findings, for example the 14 values above 1,600 with 8 at exactly 2,000 (cell 7), the 13 reversed signs out of 21 (cell 87), and the 21 + 3 evidence windows (cell 5).

The README's "under a minute" matches the cell execution timestamps, which span about 13 s.

**My round-1 reasons in the attempt record.** The record gives them accurately, nearly verbatim, with each problem number attached to its claim. Problems 9 and 12 and my "Not checked" items appear in the `reviewed` text.

### 3. Round-1 points

**Resolved:**
- **Problem 2:** exp4-scrambled is now not reproduced under the strict rule, and the clash between the criterion's two clauses has gone to a reader.
- **Problem 3:** the helper now computes df2 from the data (63) and checks that the data are complete. The notebook says that readings (a) and (b) are one test on these data.
- **Problems 5, 10 and 11:** each is now stated in its cell and in the notes.
- **Problem 9:** a log-threshold variant was added (cells 93–94), and the conclusions about significance are unchanged.
- **Problems 4, 6, 7, 8 and 12:** these were already covered, which I accept.
- **Not checked, GIF scale:** resolved. Cell 5 prints line 517 (`maxBoundary = amax(...)` over the whole sequence) and line 611 (each layer divided by it).
- **Not checked, evidence windows:** resolved. Cell 5 prints the window of each of the 24 conditions.

**Still open and bearing on a conclusion:**
- **exp4-scrambled-lines-no-uncrowd:** the outcome still depends on how the claims file's internally conflicting criterion is read, which is pending a reader. Under the lenient clause it would be reproduced.
- **exp2-interaction:** the partial outcome rests on the claims file taking the printed F = 25.26 at face value. The claims file does not flag that this F contradicts the printed partial η² of 0.63; that is now a question for a reader.
- **exp3-isi-effect:** the model behind F(7, 64) is still unknown, and the deposit holds no analysis script. The outcome is partial under every reading in the claims file. Only a between-subjects ANOVA, which is outside the claims file, comes close to the printed values.

### 4. Critical findings

No finding in the attempt record's `findings` is rated `critical`. The four data findings (1–4) are rated `minor`, and that rating is right. The remaining findings concern the paper or the code and carry no severity.

## End of run

15 turns, 2 minutes, $1.25 at API prices, result: success.
