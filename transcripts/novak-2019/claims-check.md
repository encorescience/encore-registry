# novak-2019 · claims-check · run 46477814880

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls paper/; cat claims/novak-2019.yaml; grep -n "Reader" -A60 docs/protocol.md | head -150
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat claims/novak-2019.yaml
```

```
<persisted-output>
Output too large (35.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/257066b0-9c76-4998-9b65-2495172673a1/tool-results/btw1x1dhv.txt

Preview (first 2KB):
# Claims for Novak, Pimentel Maldonado, Novak (2019), PLoS ONE, on PhysioNet inipdmsa.
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"),
# 2026-11-30, protocol pilot-20 (docs/protocol.md, Reader).
#
# Text read: the version of record, open access, as JATS from Europe PMC (PMC6483338),
# flattened to paper/10.1371-journal.pone.0214364.txt. It holds the main text, the Methods,
# Table 1 and Table 2. The supplement is a CONSORT checklist (S1) and the study protocol
# (Protocol.docx); neither holds results, and neither was in the text read. The paper links
# no analysis code. The analyses were run in JMP 13 (Methods, Statistical analysis).
#
# The data the paper used. A single-center, double-blinded, placebo-controlled parallel pilot
# trial of 40 IU intranasal insulin (INI, Novolin R) or sterile saline, once daily for four
# weeks, in patients with Parkinson disease (PD), one of them also with probable multiple
# system atrophy (MSA). 21 patients contacted, 16 consented, 15 randomized (9 INI, 6 placebo),
# one INI subject excluded for an unrelated adverse event, 14 analysed (8 INI with two women,
# 6 placebo with three women). Two assessment sessions per subject, baseline and post-treatment
[... 11 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/novak-2019.yaml"
}
```

```
1	# Claims for Novak, Pimentel Maldonado, Novak (2019), PLoS ONE, on PhysioNet inipdmsa.
2	# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"),
3	# 2026-11-30, protocol pilot-20 (docs/protocol.md, Reader).
4	#
5	# Text read: the version of record, open access, as JATS from Europe PMC (PMC6483338),
6	# flattened to paper/10.1371-journal.pone.0214364.txt. It holds the main text, the Methods,
7	# Table 1 and Table 2. The supplement is a CONSORT checklist (S1) and the study protocol
8	# (Protocol.docx); neither holds results, and neither was in the text read. The paper links
9	# no analysis code. The analyses were run in JMP 13 (Methods, Statistical analysis).
10	#
11	# The data the paper used. A single-center, double-blinded, placebo-controlled parallel pilot
12	# trial of 40 IU intranasal insulin (INI, Novolin R) or sterile saline, once daily for four
13	# weeks, in patients with Parkinson disease (PD), one of them also with probable multiple
14	# system atrophy (MSA). 21 patients contacted, 16 consented, 15 randomized (9 INI, 6 placebo),
15	# one INI subject excluded for an unrelated adverse event, 14 analysed (8 INI with two women,
16	# 6 placebo with three women). Two assessment sessions per subject, baseline and post-treatment
17	# (end of the four weeks), on usual medications. Measured variables: verbal fluency (F, A, S
18	# word counts and FAS total), MoCA, BDI, modified Hoehn and Yahr (HY), MDS-UPDRS parts I, II
19	# and III, a bradykinesia score, a four meter walk (walk duration, number of steps, average
20	# stride length in inches, gait speed), fasting plasma glucose, heart rate, systolic and
[... 803 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1371-journal.pone.0214364.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python tools/claims_check.py claims/novak-2019.yaml paper/10.1371-journal.pone.0214364.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n "Reader" docs/protocol.md | head; grep -n -i "tolerance\|checks\|untestable\|partially" docs/protocol.md | head -60
```

```
15:  it against the paper. Readers never see the dataset's data.
28:Reader runs are made with the [Paper run](../.github/workflows/papers.yml)
43:## Reader
14:  and how each is to be tested, taken from the paper. A second reader checks
21:- The **verifier** checks the author's work and must not be the author.
100:     numbers the attempt must match, with tolerances, stay in `expected`.
106:   - `expected`: each reported number the claim rests on, with a tolerance.
110:     widened by 10% of each bound. Give the reason for any other tolerance.
175:A second reader, in a separate run, checks the claims file against the paper:
182:show is wrong, and records each change, with its reason, under `checks` at
192:takes it from the paper. The reader, who has not seen the data, checks each
212:it got, then write the attempt record and run the entry's checks. A record
255:     claims are the registry's checks, not findings of the paper, so the
388:notebook shows it, and the entry's README says which checks were made.
431:  run. The verifier's re-run and the pull request's checks allow eighty, as a
521:  - `partially_reproduced`: the effect is present but weaker, or holds only in
634:If any outcome is `not_reproduced` or `partially_reproduced`, the entry's
649:paper, under `paper/`, but checks the analysis against the claims file, and a
696:  writes a `reconciliation` block in the new record. It first checks, with
700:  earlier finding the new attempt did not report, it checks the finding
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 43,
 "limit": 160
}
```

```
43	## Reader
44	
45	### 1. Get the paper
46	
47	The workflow puts the paper's full text, and its PDF where there is one, under
48	`paper/`: the main text, the Methods, and the supplement. Read the text; open
49	the PDF only to read a figure or a table the text garbles. If the full text is
50	not there, or lacks the Methods or a supplement the results rest on, stop:
51	write no claims, and end with a report that names what is missing, so that it
52	can be supplied. Never write claims from the abstract. Do not copy figures.
53	Do not look at the dataset's data: its title and description on the archive
54	are enough to know which paper and which experiments it is meant to hold. A
55	data descriptor under `paper/` (`<id>.data-description.txt`, the dataset's own
56	documentation) is a longer description, to be read for that alone; it is not
57	the paper, and no claim comes from it.
58	
59	### 2. Read the paper's code
60	
61	Read the code the paper links to before writing criteria. Say what it holds,
62	and record the repository and commit read. Where the Methods leave a choice
[... 140 more lines not kept]
```

**Agent calls Bash**

```bash
ls claims | head; grep -l "^checks:" claims/*.yaml | head -3; f=$(grep -l "^checks:" claims/*.yaml | head -1); sed -n '/^checks:/,$p' $f | head -30
```

```
alasfour-2024.yaml
allen-2026.yaml
alonso-2020.yaml
amjad-2025.yaml
andreassen-2022.yaml
andrews-2024.yaml
armstrong-2026.yaml
asari-2009.yaml
ashworth-2025.yaml
athalye-2023.yaml
claims/alasfour-2024.yaml
claims/allen-2026.yaml
claims/alonso-2020.yaml
checks:
- date: 2026-11-10
  kind: agent
  model: claude-opus-5-5
  ready: true
  changes:
  - fig2-rois-three-bands, fig2-inferior-temporal-all-bands, fig2-beta-temporal-only, fig2-single-band-rois. Removed the statistics entries (t-test against finite chance, BH FDR at 0.01); the threshold marks which features count as above chance (Figure 2 legend), a method and not a result. The criteria keep it through M6.
[... 11 more lines not kept]
```

**Agent**

Checker passes. Now applying corrections.

**Agent calls Bash**

```bash
python - <<'EOF'
p='claims/novak-2019.yaml'
s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1, a
    s=s.replace(a,b)
r("""    readings (c) Sinemet only, as the quote names
    it; (d) any levodopa product. Reproduced when every count matches under one combination of
    readings; partially reproduced when at least five of the seven match.""",
"""    readings (c) Sinemet only, as the quote names
    it; (d) any levodopa product. Reproduced when every count matches under one combination of
    readings.""")
r("""  - quantity: INI white / African American
    value: 7
    tolerance: 0
  - quantity: placebo white
    value: 6
    tolerance: 0
""","""  - quantity: INI white
    value: 7
    tolerance: 0
  - quantity: INI African American
    value: 1
    tolerance: 0
  - quantity: placebo white
    value: 6
    tolerance: 0
  - quantity: placebo African American
    value: 0
    tolerance: 0
""")
r("""Reproduced when every value the dataset holds is
    within tolerance; partially reproduced when the counts match and at least half of the
    means are within tolerance. Variables""","""Reproduced when every value the dataset holds is
    within tolerance. Variables""")
r("""  criterion: A claim of absence, judged on the paper's tests (Table 1 legend), two-sample
    Kolmogorov-Smirnov for continuous variables and chi-squared for sex and race, at p < 0.05.
    Reproduced when no test gives p < 0.05. Open in the paper, (a) exact or asymptotic
    Kolmogorov-Smirnov p; (b) Pearson or likelihood-ratio chi-squared (JMP prints both, without
    continuity correction). Every reading is shown with each p beside the printed one.""",
"""  criterion: A claim of absence, judged on the paper's tests (Table 1 legend; Methods,
    Statistical analysis) at p < 0.05. The legend names Kolmogorov-Smirnov and chi-squared
    tests without saying which variable takes which; read as two-sample Kolmogorov-Smirnov for
    the continuous variables and chi-squared for sex and race. Reproduced when no test gives
    p < 0.05. Open in the paper, (a) exact or asymptotic Kolmogorov-Smirnov p; (b) Pearson or
    likelihood-ratio chi-squared, with or without continuity correction. Every reading is shown
    with each p beside the printed one.""")
r("""  statement: The number of S words differed between groups (p = 0.02), increasing only in
    the INI group, while F words (p = 0.09) and A words (p = 0.08) showed only a tendency.""",
"""  statement: The number of F words (p = 0.09) and A words (p = 0.08) tended to increase in
    both groups, while the number of S words (p = 0.02) increased only in the INI group.""")
r("""  expected:
    quantity: Cohen's d, post-treatment FAS total, INI against placebo
    value: 1.33
    tolerance: 0.133
""","""  expected:
  - quantity: Cohen's d, post-treatment FAS total, INI against placebo
    value: 1.33
    tolerance: 0.133
""")
r("""Reproduced when the values under reading (a) lie in the
    range; the share of subjects in range under reading (b) is reported.""",
"""Reproduced when the values lie in the range under
    either reading; the share of subjects in range under reading (b) is reported.""")
r("""group (Methods, Statistical analysis). The paper names the MDS version of the UPDRS; the
    part III total is used as recorded in the dataset, and if only items are held it is their
    sum. Reproduced""","""group (Methods, Statistical analysis). The paper names the MDS version of the UPDRS, and
    says the "Motor score was calculated as proposed by Van Rooden et al." (Methods, reference
    29) without defining it; Table 2 heads these rows "Motor Score". Readings (a) the part III
    total as recorded in the dataset, or the sum of its items if only items are held; (b) a
    motor score recorded in the dataset under that name. Reproduced""")
r("""  criterion: Paired t-test within the INI group. The paper names no threshold for a trend;
    the conventional p < 0.10 is used and named as a choice the paper does not make.
    Reproduced when the mean decreases, 0.05 <= p < 0.10 under that choice, and both means are
    within tolerance; a p below 0.05 also counts as reproduced, with the difference noted. The
    p is reported against the printed 0.07.""",
"""  criterion: Paired t-test within the INI group (Methods, Statistical analysis). The paper
    names no threshold for a trend, so none is applied. Reproduced when the mean decreases and
    both means are within tolerance; the p is reported against the printed 0.07.""")
r("""Paired
    t-test within the INI group; threshold for a trend as in updrs1-trend-ini (p < 0.10, a
    choice the paper does not make). Reproduced when the mean decreases, p < 0.10 and both
    means are within tolerance under one reading.""",
"""Paired
    t-test within the INI group. The paper names no threshold for a trend, so none is applied.
    Reproduced when the mean decreases and both means are within tolerance under one reading;
    the p is reported against the printed 0.08.""")
r("""  statement: Gait speed, average stride length and walk duration were similar between groups
    at baseline and did not change significantly after treatment in either group.""",
"""  statement: Gait speed, average stride length and walk duration were within normal limits
    and similar between groups at baseline, and did not change significantly after treatment
    in either group.""")
r("""(Table 2) is shown as a variant.""","""(Table 2) is shown as a variant. The paper gives no normal
    limits for gait, so that part is not judged.""")
r("""Reproduced when all sixteen values match; partially reproduced when
    at least twelve do. The paper""","""Reproduced when all sixteen values match. The paper""")
s=s.rstrip('\n')+"""
checks:
- date: 2026-11-30
  kind: agent
  model: claude-opus-5-5
  ready: true
  changes:
  - medications, table1-demographics, msa-case-stable. Removed the partial-reproduction rules (five of seven counts, half of the means, twelve of sixteen scores); the paper gives no such thresholds.
  - table1-demographics. Split "INI white / African American" (value 7) into INI white 7 and INI African American 1, and added placebo African American 0, as Table 1 prints 7/1 and 6/0.
  - table1-groups-similar. Removed the statement that JMP prints both chi-squared forms without continuity correction, which is not in the paper; continuity correction is now an open reading. Said that the legend does not assign tests to variables and named the assignment as a reading.
  - fas-letters. The statement said S words differed and F and A words showed a tendency; the paper says F and A words tended to increase in both groups and S words increased only in the INI group (Results, Verbal fluency, paragraph 1). Restated as the paper says it.
  - fas-effect-size. expected was a mapping; made it a one-item list like every other claim.
  - fas-within-normal-range. The criterion reproduced the claim under reading (a) only; per the protocol a claim with several readings is reproduced under any of them.
  - updrs3-decreased-ini. Added the open reading from the Methods, which say the motor score was calculated as proposed by Van Rooden et al. without defining it.
  - updrs1-trend-ini, bradykinesia-trend-ini. Removed the p < 0.10 trend threshold, which the paper does not give; judged on direction and means, with p reported against the printed value.
  - gait-unchanged. The statement left out "within normal limits"; added, and said the paper gives no normal limits, so that part is not judged.
  - Open. Which effect of the repeated-measures MANOVA adjusted for age gives the single between-group p of Table 2 (readings M1 to M3 of the opening comment).
  - Open. What the printed 95% intervals bound; they are recorded and not judged.
  - Open. The Discussion says INI subjects had a lower HY score than placebo, while the Results and Table 2 (p = 0.91) say the groups did not differ; the claims follow the Results.
  - Open. Several Results sentences disagree with Table 2 means (F and A words falling in the placebo group, S words rising in it, HY said to worsen in placebo with equal means); the criteria judge on the tests and report the direction in the data.
"""
open(p,'w').write(s)
EOF
python tools/claims_check.py claims/novak-2019.yaml paper/10.1371-journal.pone.0214364.txt; git diff --stat
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n "five of the seven" claims/novak-2019.yaml; sed -n 96,99p claims/novak-2019.yaml | cat -A | cut -c1-110
```

```
99:    readings; partially reproduced when at least five of the seven match.
    the counts are taken. Readings (a) the 14 analysed subjects; (b) the 15 randomized. Whether$
    levodopa counts Stalevo users is also open; readings (c) Sinemet only, as the quote names$
    it; (d) any levodopa product. Reproduced when every count matches under one combination of$
    readings; partially reproduced when at least five of the seven match.$
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/novak-2019.yaml",
 "old_string": "    readings; partially reproduced when at least five of the seven match.",
 "new_string": "    readings."
}
```

```
The file claims/novak-2019.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
python - <<'EOF'
p='claims/novak-2019.yaml'
s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1, a
    s=s.replace(a,b)
r("""  - quantity: INI white / African American
    value: 7
    tolerance: 0
  - quantity: placebo white
    value: 6
    tolerance: 0
""","""  - quantity: INI white
    value: 7
    tolerance: 0
  - quantity: INI African American
    value: 1
    tolerance: 0
  - quantity: placebo white
    value: 6
    tolerance: 0
  - quantity: placebo African American
    value: 0
    tolerance: 0
""")
r("""Reproduced when every value the dataset holds is
    within tolerance; partially reproduced when the counts match and at least half of the
    means are within tolerance. Variables""","""Reproduced when every value the dataset holds is
    within tolerance. Variables""")
r("""  criterion: A claim of absence, judged on the paper's tests (Table 1 legend), two-sample
    Kolmogorov-Smirnov for continuous variables and chi-squared for sex and race, at p < 0.05.
    Reproduced when no test gives p < 0.05. Open in the paper, (a) exact or asymptotic
    Kolmogorov-Smirnov p; (b) Pearson or likelihood-ratio chi-squared (JMP prints both, without
    continuity correction). Every reading is shown with each p beside the printed one.""",
"""  criterion: A claim of absence, judged on the paper's tests (Table 1 legend; Methods,
    Statistical analysis) at p < 0.05. The legend names Kolmogorov-Smirnov and chi-squared
    tests without saying which variable takes which; read as two-sample Kolmogorov-Smirnov for
    the continuous variables and chi-squared for sex and race. Reproduced when no test gives
    p < 0.05. Open in the paper, (a) exact or asymptotic Kolmogorov-Smirnov p; (b) Pearson or
    likelihood-ratio chi-squared, with or without continuity correction. Every reading is shown
    with each p beside the printed one.""")
r("""  statement: The number of S words differed between groups (p = 0.02), increasing only in
    the INI group, while F words (p = 0.09) and A words (p = 0.08) showed only a tendency.""",
"""  statement: The number of F words (p = 0.09) and A words (p = 0.08) tended to increase in
    both groups, while the number of S words (p = 0.02) increased only in the INI group.""")
r("""  expected:
    quantity: Cohen's d, post-treatment FAS total, INI against placebo
    value: 1.33
    tolerance: 0.133
""","""  expected:
  - quantity: Cohen's d, post-treatment FAS total, INI against placebo
    value: 1.33
    tolerance: 0.133
""")
r("""Reproduced when the values under reading (a) lie in the
    range; the share of subjects in range under reading (b) is reported.""",
"""Reproduced when the values lie in the range under
    either reading; the share of subjects in range under reading (b) is reported.""")
r("""group (Methods, Statistical analysis). The paper names the MDS version of the UPDRS; the
    part III total is used as recorded in the dataset, and if only items are held it is their
    sum. Reproduced""","""group (Methods, Statistical analysis). The paper names the MDS version of the UPDRS, and
    says the "Motor score was calculated as proposed by Van Rooden et al." (Methods, reference
    29) without defining it; Table 2 heads these rows "Motor Score". Readings (a) the part III
    total as recorded in the dataset, or the sum of its items if only items are held; (b) a
    motor score recorded in the dataset under that name. Reproduced""")
r("""  criterion: Paired t-test within the INI group. The paper names no threshold for a trend;
    the conventional p < 0.10 is used and named as a choice the paper does not make.
    Reproduced when the mean decreases, 0.05 <= p < 0.10 under that choice, and both means are
    within tolerance; a p below 0.05 also counts as reproduced, with the difference noted. The
    p is reported against the printed 0.07.""",
"""  criterion: Paired t-test within the INI group (Methods, Statistical analysis). The paper
    names no threshold for a trend, so none is applied. Reproduced when the mean decreases and
    both means are within tolerance; the p is reported against the printed 0.07.""")
r("""Paired
    t-test within the INI group; threshold for a trend as in updrs1-trend-ini (p < 0.10, a
    choice the paper does not make). Reproduced when the mean decreases, p < 0.10 and both
    means are within tolerance under one reading.""",
"""Paired
    t-test within the INI group. The paper names no threshold for a trend, so none is applied.
    Reproduced when the mean decreases and both means are within tolerance under one reading;
    the p is reported against the printed 0.08.""")
r("""  statement: Gait speed, average stride length and walk duration were similar between groups
    at baseline and did not change significantly after treatment in either group.""",
"""  statement: Gait speed, average stride length and walk duration were within normal limits
    and similar between groups at baseline, and did not change significantly after treatment
    in either group.""")
r("""(Table 2) is shown as a variant.""","""(Table 2) is shown as a variant. The paper gives no normal
    limits for gait, so that part is not judged.""")
r("""Reproduced when all sixteen values match; partially reproduced when
    at least twelve do. The paper""","""Reproduced when all sixteen values match. The paper""")
s=s.rstrip('\n')+"""
checks:
- date: 2026-11-30
  kind: agent
  model: claude-opus-5-5
  ready: true
  changes:
  - medications, table1-demographics, msa-case-stable. Removed the partial-reproduction rules (five of seven counts, half of the means, twelve of sixteen scores); the paper gives no such thresholds.
  - table1-demographics. Split "INI white / African American" (value 7) into INI white 7 and INI African American 1, and added placebo African American 0, as Table 1 prints 7/1 and 6/0.
  - table1-groups-similar. Removed the statement that JMP prints both chi-squared forms without continuity correction, which is not in the paper; continuity correction is now an open reading. Said that the legend does not assign tests to variables and named the assignment as a reading.
  - fas-letters. The statement said S words differed and F and A words showed a tendency; the paper says F and A words tended to increase in both groups and S words increased only in the INI group (Results, Verbal fluency, paragraph 1). Restated as the paper says it.
  - fas-effect-size. expected was a mapping; made it a one-item list like every other claim.
  - fas-within-normal-range. The criterion reproduced the claim under reading (a) only; per the protocol a claim with several readings is reproduced under any of them.
  - updrs3-decreased-ini. Added the open reading from the Methods, which say the motor score was calculated as proposed by Van Rooden et al. without defining it.
  - updrs1-trend-ini, bradykinesia-trend-ini. Removed the p < 0.10 trend threshold, which the paper does not give; judged on direction and means, with p reported against the printed value.
  - gait-unchanged. The statement left out "within normal limits"; added, and said the paper gives no normal limits, so that part is not judged.
  - Open. Which effect of the repeated-measures MANOVA adjusted for age gives the single between-group p of Table 2 (readings M1 to M3 of the opening comment).
  - Open. What the printed 95% intervals bound; they are recorded and not judged.
  - Open. The Discussion says INI subjects had a lower HY score than placebo, while the Results and Table 2 (p = 0.91) say the groups did not differ; the claims follow the Results.
  - Open. Several Results sentences disagree with Table 2 means (F and A words falling in the placebo group, S words rising in it, HY said to worsen in placebo with equal means); the criteria judge on the tests and report the direction in the data.
"""
open(p,'w').write(s)
EOF
python tools/claims_check.py claims/novak-2019.yaml paper/10.1371-journal.pone.0214364.txt; git diff --stat; grep -n " — \|rather" claims/novak-2019.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n '/^checks:/,$p' claims/novak-2019.yaml | grep -n ': ' | grep -v '^\(1\|2\|3\|4\|5\|6\):' ; python -c "import yaml;d=yaml.safe_load(open('claims/novak-2019.yaml'));print(len(d['checks'][0]['changes']))"
```

```
13
```

**Agent**

I corrected `claims/novak-2019.yaml` from the paper and marked it ready for an attempt. Nothing is committed or pushed.

**Checker result** (the same before and after my edits): `claims/novak-2019.yaml: 24 claims, 24 quotes, 57 statistical values, 0 problems`

**Changes, by claim** (each one is also recorded under `checks`):
- **medications, table1-demographics, msa-case-stable:** removed the rules for "partially reproduced" (five of seven counts, half of the means, twelve of sixteen scores). The paper gives no such thresholds.
- **table1-demographics:** the entry "INI white / African American = 7" mixed two counts. I split it into INI white 7 and INI African American 1, and added placebo African American 0, as Table 1 prints them (7/1 and 6/0).
- **table1-groups-similar:** removed a statement about how JMP prints chi-squared results. It came from outside the paper. Whether a continuity correction was used is now listed as open. I also noted that the Table 1 legend does not say which test goes with which variable, so that assignment is now named as a reading.
- **fas-letters:** the statement now says what the paper says. F and A words "tended to increase in both groups", and S words increased only in the INI group.
- **fas-effect-size:** `expected` was a single mapping. I made it a one-item list like every other claim.
- **fas-within-normal-range:** the claim counted as reproduced under reading (a) only. The protocol says a claim with several readings is reproduced under any of them, so it now accepts either.
- **updrs3-decreased-ini:** added an open reading. The Methods say the motor score was "calculated as proposed by Van Rooden et al." without defining it, so the score might differ from the part III total.
- **updrs1-trend-ini, bradykinesia-trend-ini:** removed the p < 0.10 cut-off for a "trend", which the paper never gives. These claims are now judged on the direction of change and the means, and the p is reported beside the printed one.
- **gait-unchanged:** the statement now includes "within normal limits", as the paper says. The paper gives no gait norms, so that part is not judged.

**Still open** (recorded in the file):
- Which effect of the "repeated measures MANOVA adjusted for age" produces the single between-group p in Table 2. The file lists three possible readings.
- What the printed 95% intervals bound. They are recorded and not judged.
- The Discussion says the INI group had a lower HY score than placebo. The Results and Table 2 (p = 0.91) say the groups did not differ, and the claims follow the Results.
- Some Results sentences disagree with the Table 2 means. The text says F and A words rose in both groups, but the placebo means fell. It says S words rose only in the INI group, but the placebo mean rose too. It says HY tended to worsen in the placebo group, but the means are equal. The claims are judged on the tests, and the direction in the data is reported.

Every main finding (the FAS result, the HY and UPDRS III changes, the MSA case, safety) has a claim, and every claim comes from this paper.

## End of run

14 turns, 2 minutes, $0.81 at API prices, result: success.
