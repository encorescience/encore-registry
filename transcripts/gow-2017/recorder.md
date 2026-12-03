# gow-2017 · recorder · run 47076864457

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5; python tools/readme_row.py gow-2017; ls transcripts/gow-2017/; cat attempts/gow-2017-01.yaml claims/gow-2017.yaml
```

```
<persisted-output>
Output too large (87.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4ddcf810-8c3e-40d6-a767-008e0ed4779d/tool-results/b4czzzqeb.txt

Preview (first 2KB):
docs/pilot-notes/adams-2017-01.md
docs/pilot-notes/allen-2026-01.md
docs/pilot-notes/alonso-2020-01.md
docs/pilot-notes/alvarez-estevez-2022-01.md
docs/pilot-notes/amjad-2025-01.md
| [PHYSIONET:taichidb](https://physionet.org/content/taichidb/1.0.2/) | [Gow et al. 2017](https://doi.org/10.1371/journal.pone.0186212) | 8 | 7 | 3 | 1 | [`gow-2017`](entries/gow-2017) |
author-report.md
author-revise-1-report.md
author-revise-1.md
author-revise-2-report.md
author-revise-2.md
author-revise-3-report.md
author-revise-3.md
author.md
claims-check-report.md
claims-check.md
[... 46 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4ddcf810-8c3e-40d6-a767-008e0ed4779d/tool-results/b4czzzqeb.txt"
}
```

```
1	docs/pilot-notes/adams-2017-01.md
2	docs/pilot-notes/allen-2026-01.md
3	docs/pilot-notes/alonso-2020-01.md
4	docs/pilot-notes/alvarez-estevez-2022-01.md
5	docs/pilot-notes/amjad-2025-01.md
6	| [PHYSIONET:taichidb](https://physionet.org/content/taichidb/1.0.2/) | [Gow et al. 2017](https://doi.org/10.1371/journal.pone.0186212) | 8 | 7 | 3 | 1 | [`gow-2017`](entries/gow-2017) |
7	author-report.md
8	author-revise-1-report.md
9	author-revise-1.md
10	author-revise-2-report.md
11	author-revise-2.md
12	author-revise-3-report.md
13	author-revise-3.md
14	author.md
15	claims-check-report.md
16	claims-check.md
17	claims-report.md
18	claims.md
19	verifier-1-report.md
20	verifier-1.md
[... 928 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4ddcf810-8c3e-40d6-a767-008e0ed4779d/tool-results/b4czzzqeb.txt",
 "offset": 949,
 "limit": 680
}
```

```
949	    minimum number of points across time series was 425.
950	  expected:
951	  - quantity: mean number of stride intervals per filtered walk
952	    value: 527
953	    tolerance: 52.7
954	    unit: strides
955	  - quantity: SD of the number of stride intervals per walk
956	    value: 46
957	    tolerance: 4.6
958	    unit: strides
959	  - quantity: minimum number of stride intervals in a walk
960	    value: 425
961	    tolerance: 42.5
962	    unit: strides
963	  criterion: Counts are taken after the filter of the Methods (Assessment of gait, paragraph 2),
964	    over every 10-minute walk of the 87 subjects at every visit that passes the 5% discontinuity
965	    rule. D2 is open; reproduced when all three values are within tolerance under one of its
966	    readings. Whether a count is of strides or of intervals cannot differ by more than one.
967	- id: table1-experts-vs-naive
968	  statement: Tai Chi experts and Tai Chi-naive adults had similar mean age and MMSE, but the
[... 659 more lines not kept]
```

**Agent calls Bash**

```bash
for f in adams-2017-01 allen-2026-01 alonso-2020-01 alvarez-estevez-2022-01 amjad-2025-01; do echo "=== $f"; cat docs/pilot-notes/$f.md; done; echo ===; head -5 summaries/*.md | head -40; python -c "
import json;d=json.load(open('targets/dandisets.json'))
it=d if isinstance(d,list) else d.get('dandisets',d)
import sys
for x in (it if isinstance(it,list) else it.values()):
  if 'taichidb' in json.dumps(x): print(json.dumps(x,indent=1))
"
```

```
<persisted-output>
Output too large (38.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4ddcf810-8c3e-40d6-a767-008e0ed4779d/tool-results/bbneywex1.txt

Preview (first 2KB):
=== adams-2017-01
# adams-2017, Adams et al. 2017

Three claims reproduced on the dataset and seven not reproduced; the four
claims that also use the neuroQWERTY MIT-CSXPD dataset (PhysioNet nqmitcsxpd,
`with_inputs`) are counted apart, with one reproduced and three not
reproduced, and `group-b-subset`, on that dataset alone (`data: elsewhere`),
is blocked as `metadata_insufficient`. Three outcomes rest on an assumption:
`table3-analysis-subset`, that a PD participant with an empty Impact field
counts as Mild, and `individual-features-unreliable` and
`under-400-words-sufficient`, on the readings and cleaning used where the
criterion fixes only the evaluation scheme. The first verification round
agreed with 14 of the 15 outcomes and gave `group-b-subset` as blocked where
the record had not reproduced; the author took it. The second round agreed
with all 15, and nothing was proposed after it, so there was no third round.
It pins version 1.0.0, the only version. The paper, Adams, "High-accuracy
[... 15 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4ddcf810-8c3e-40d6-a767-008e0ed4779d/tool-results/bbneywex1.txt"
}
```

```
1	=== adams-2017-01
2	# adams-2017, Adams et al. 2017
3	
4	Three claims reproduced on the dataset and seven not reproduced; the four
5	claims that also use the neuroQWERTY MIT-CSXPD dataset (PhysioNet nqmitcsxpd,
6	`with_inputs`) are counted apart, with one reproduced and three not
7	reproduced, and `group-b-subset`, on that dataset alone (`data: elsewhere`),
8	is blocked as `metadata_insufficient`. Three outcomes rest on an assumption:
9	`table3-analysis-subset`, that a PD participant with an empty Impact field
10	counts as Mild, and `individual-features-unreliable` and
11	`under-400-words-sufficient`, on the readings and cleaning used where the
12	criterion fixes only the evaluation scheme. The first verification round
13	agreed with 14 of the 15 outcomes and gave `group-b-subset` as blocked where
14	the record had not reproduced; the author took it. The second round agreed
15	with all 15, and nothing was proposed after it, so there was no third round.
16	It pins version 1.0.0, the only version. The paper, Adams, "High-accuracy
17	detection of early Parkinson's Disease using multiple characteristics of
18	finger movement while typing" (PLoS ONE 12(11):e0188226), computes 27 hold
19	time and latency features from keystrokes that 217 people with and without
20	PD logged at home with the Tappy app, passes them through LDA and an
[... 446 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -B3 -A15 'taichidb' targets/dandisets.json | head -40; wc -w transcripts/gow-2017/*-report.md; cat transcripts/gow-2017/author-report.md
```

```
853 transcripts/gow-2017/author-report.md
  749 transcripts/gow-2017/author-revise-1-report.md
  556 transcripts/gow-2017/author-revise-2-report.md
  298 transcripts/gow-2017/author-revise-3-report.md
  400 transcripts/gow-2017/claims-check-report.md
  624 transcripts/gow-2017/claims-report.md
 1462 transcripts/gow-2017/verifier-1-report.md
 1215 transcripts/gow-2017/verifier-2-report.md
  640 transcripts/gow-2017/verifier-3-report.md
 6797 total
The entry, the attempt record and the verifier's package are done. `entry.py check` reports 0 errors, the notebook passed in a clean environment in 27.6 min, and the handover is in `executed/gow-2017/handover/`. I did not commit anything.

**1. Outcomes**

| Claim | Outcome |
|---|---|
| stride-series-length | Partially reproduced: mean 554 is within tolerance of 527; SD 82 (paper 46) and minimum 277 (paper 425) are not |
| table1-experts-vs-naive | Reproduced for the values the dataset holds; race and MMSE are not in it |
| table1-randomized-groups | Reproduced |
| retention-6-months | Reproduced (28 and 27 from the subject table) |
[... 37 more lines not kept]
```

**Agent**

Read the records and author report; now checking the dataset's entry in `targets/dandisets.json`, which a first grep did not find.

**Agent calls Bash**

```bash
grep -n -i 'taichi\|gow' targets/dandisets.json | head; python -c "
import json;d=json.load(open('targets/dandisets.json'));print(type(d), list(d)[:5] if isinstance(d,dict) else d[0])"; grep -n -A12 -i 'physionet' targets/dandisets.json | head -30
```

```
<class 'dict'> ['schema_version', 'generated', 'source', 'counts', 'targets']
```

**Agent**

The dataset has no entry in `targets/dandisets.json` (it is a PhysioNet dataset), so there is no CatalystNeuro conversion to report. Reading the revision reports for how the run went.

**Agent calls Bash**

```bash
cd transcripts/gow-2017; cat author-revise-1-report.md author-revise-2-report.md author-revise-3-report.md; tail -40 verifier-3-report.md
```

```
I've revised the entry for all nine points in the round-1 report, re-run it with `python tools/entry.py all entries/gow-2017` (it passes, 0 errors, 29 minutes), and recorded the round under `verifications`. Nothing is committed.

**What changed in the outcomes**
- **rct-tai-chi-slope-greater-all-models**: changed from reproduced to partially reproduced, which is the verifier's own verdict. No model gives p < 0.05 under any of the 64 readings. With signed integration, the Tai Chi slope is higher in all three models only when the box sizes are log-spaced. With every box size from 16 to 58, which includes the primary reading, it is lower in at least one model. In the record I set `agrees: false` for this claim.
- **rct-model3-age-gender**: changed from partially reproduced to reproduced. With the corrected stride rule, two of 64 readings meet the full criterion: difference 0.0120 and effect size 0.0587, against 0.011 and 0.056. The claims file accepts a match under any one reading. The notes say the match is fragile: both readings put age in strata, which gives the model comparison 6 degrees of freedom where Table 3 gives 4. Round 2 should look at this one, since the verifier gave partially reproduced.
- Every other outcome is unchanged, but the numbers behind them moved. The cross-sectional means are now within tolerance under some readings. Models 3 to 5 still show no significant expert advantage, so they stay not reproduced.

**What I fixed**
- **Problem 1 (heel strikes)**: the bug is real. 87 of 196 walks return to the heel within a stance, up to 419 times in one walk. A strike is now the first contact after toe-off and a swing of at least 0.2 s. This follows the Methods passage "the initial and final foot contact times for each stride were determined". It also recovers S0599 V1 (problem 7), and only one walk now fails the 5% rule (19 before). Baseline alpha averages 0.847, close to the paper's 0.841 to 0.925. The notebook compares the old and new rule walk by walk
[... 94 more lines not kept]
```

**Agent**

I have what I need. Writing the notes and the summary.

**Agent calls Write**

```json
{
 "file_path": "docs/pilot-notes/gow-2017-01.md",
 "content": "# gow-2017, Gow et al. 2017\n\nEight claims reproduced, seven partially, three not reproduced and one\nblocked, for missing data. Seven outcomes rest on an assumption:\n`retention-6-months`, that S0610's records are those of S0611;\n`xs-experts-higher-all-models` and `rct-tai-chi-slope-greater-all-models`, on\nsigned DFA integration; the two gait speed claims, that visits without a\nwalking time are left out; `xs-executive-no-difference`, on the unadjusted\ntest; and `rct-model3-age-gender`, whose base criterion does not hold under\nthe primary reading. The first verification round agreed with 18 of the 19\noutcomes and gave `rct-tai-chi-slope-greater-all-models` as partially\nreproduced where the record had reproduced; the author took it, and in the\nsame revision changed `rct-model3-age-gender` from partially reproduced to\nreproduced on a match of the difference and effect size under two of 64\nreadings. The second round agreed with the other 18 outcomes and held that\nthis one should be partially reproduced; as round 2 allows no change of\noutcome, the author proposed it, and a third round reviewed that one claim and\nagreed, as the two matching readings are one model fit and need age in strata,\nwhich gives the test against Model 2 6 degrees of freedom and p 0.348 where\nTable 3 gives 4 and 0.025. It pins version 1.0.2. The paper, Gow, Hausdorff,\nManor, Lipsitz, Bosch, Bloem, Wayne, Lo, Pieper et al., \"Can Tai Chi training\nimpact fractal stride time dynamics, an index of gait health, in older adults?\nCross-sectional and randomized trial studies\" (PLoS ONE 12(10):e0186212),\ncomputes the DFA alpha of left stride intervals in 10-minute walks, compares 27\nTai Chi experts with 60 Tai Chi-naive adults in five linear models and the 31\nnaive adults randomized to six months of Tai Chi with the 29 in usual care in\nthree mixed models, and reports a higher alpha in experts, significant once\nage, gender and hallway length are adjusted for (p = 0.027) and more so with\nBMI, activity and executive function added, small non-significant gains with\nTai Chi, and no group differences in gait speed or executive function. The\nclaims were written from the version of record without viewing its two\nfigures; the paper links no code, and heel strike detection, the SD of the\ndiscontinuity filter, the DFA integration step and the box sizes are among\neleven details left open. Stride times are not deposited, so heel strikes were\ntaken from the left footswitch channel. The cohort, randomization and\nretention claims reproduce, with race and MMSE untestable; experts have the\nhigher alpha in all five models under all 32 readings, but Models 3 to 5 are\nnot reproduced, as no reading gives p < 0.05 with the means in tolerance\n(primary reading p 0.249, 0.135 and 0.125). Models 1 and 2 meet their criteria\nunder 8 and 10 of 32 readings, and no reading gives their effect sizes. The\nstride series have a mean of 530.4 intervals, within tolerance, with SD 60.0\nand minimum 143 outside it; over the 184 complete walks all three are within\ntolerance. Gait speed gives the paper's 1.100 and 1.103 m/s and p 0.929. No\nlongitudinal model gives p < 0.05 under any of 64 readings, but the direction\nof the small slope differences changes with the box sizes, and no reading gives\nthe effect sizes. The dose-response claim is blocked, as the dataset holds no\nTai Chi exposure hours. Round 1 found that the first stride rule counted\nreturns to the heel within a stance, which 87 of 196 walks have, that outcomes\nrested on different readings of the integration step claim by claim, and that\nthe S0618 duplicate, the S0610 records and the missing walking times were not\nhandled; in reply a heel strike became the first contact after toe-off and a\nswing of at least 0.2 s, signed integration was adopted, S0618 V2 was left out,\nS0610 joined to S0611 was run as a variant, and visits without a walking time\nwere left out of gait speed, which gave the paper's numbers. Round 2 found\nsentences the outputs did not support, among them the count of walks under 425\nintervals, the lowest longitudinal p and the footswitch run lengths, which were\ncorrected, and ref 41 was then read and builds the executive function score as\nthe attempt does. The author's first full read of the data failed after 32\nminutes because RECORDS names files that do not exist, and a second read had to\nbe repeated when the footswitch coding turned out to vary between records; the\nnotebook ran in 27.6 min at first and 1765 s at the end, slowed by PhysioNet's\nstreaming at about 1 MB/s.\n\nThe single-task files S0618_ST_V1.dat and S0618_ST_V2.dat are identical (same\nSHA-256, same 516 left heel strikes), as are the dual-task files, so one visit's\nrecordings are deposited as two visits with nothing to say which (critical).\nThe footswitch channels hold coded values that no file describes, and the\ncoding differs between records (four codings of the left foot across 85, 106, 3\nand 2 records); in 156 of 200 records -32767 codes both swing and the phase\nwith heel and toe down, and a rule that ignores this counts up to 952 strides in\na 600 s walk (major). Subject S0610 has three single-task records and no row in\nTCPCHA_Subjects.csv, while S0611, a usual care subject with three visits in the\ntable, has no records; a stride length of 1.28 to 1.34 m fits their being one\nperson, but is weak evidence (major). Race, MMSE and Tai Chi exposure hours are\nnot in the dataset (major). The left footswitch of S0599_ST_V1 has no heel\nvalue, those of S0698_ST_V3 and S0675_ST_V3 stop changing at 152.7 s and 371.0\ns, RECORDS lists three records under names that are not among the files, the\nsubject table gives two subjects' hallway as short, long, short where the paper\nsays testing moved once from the long to the short hallway, and it has no\nwalking time for 12 visits and no distance for one, with column names that\ncarry form labels and no units (all minor). In the paper, Tables 2 and 3 give 2\nand 4 degrees of freedom for hallway length where the Methods name two lengths,\nand the Results give the Model 3 change in the Tai Chi group as 0.002 where\nTable 3 gives 0.009. Three questions are put to the paper's authors: which DFA\nintegration the analysis used, how heel strikes were found with which filter SD\nand box sizes (with a request for the Matlab code), and which test and\ncovariates gave the executive function p of 0.185.\n\nThe author's points on the protocol: reader step 3 accepts a match under any\nlisted reading while author step 1.6 asks for the best-supported reading, and\nthe criterion was applied as written with `assumed` set where the match rests\non a non-standard reading; there is no rule for choosing between partially and\nnot reproduced when some expected counts miss, and partially was used where the\ndirection held; `measured` cannot record expected values the dataset cannot\ntest, and it was left out for that claim; there is no guidance for a project\nPhysioNet serves itself in place of its S3 bucket, which limits streaming to\nabout 1 MB/s; the records' naming (`_master`, `_er`, lower-case `v1`, walks in\ntwo parts) needed an interpretation the protocol does not cover; and D5's\nthree-level hallway reading cannot be built from two hallway values, which was\nrecorded as a deviation.\n"
}
```

```
File created successfully at: docs/pilot-notes/gow-2017-01.md (file state is current in your context — no need to Read it back)
```

**Agent calls Write**

```json
{
 "file_path": "summaries/gow-2017-01.md",
 "content": "The paper's cross-sectional finding that Tai Chi experts have more fractal stride dynamics than Tai Chi-naive adults held only in direction: experts had the higher DFA alpha in every model, but the significant differences after adjustment for covariates did not reproduce. Stride times are not deposited, and the paper does not say how heel strikes were detected or fix the DFA integration and box sizes. The trial's null result held, with no significant effect of six months of Tai Chi on alpha, though the Tai Chi slope was higher only under some box sizes. Gait speed, executive function and baseline characteristics matched the paper. The dose-response analysis could not be tested without exposure hours.\n"
}
```

```
File created successfully at: summaries/gow-2017-01.md (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd  wc -w summaries/gow-2017-01.md; grep -n -i 'rather\|—\|–' summaries/gow-2017-01.md docs/pilot-notes/gow-2017-01.md; git status --short
```

```
114 summaries/gow-2017-01.md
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
?? docs/pilot-notes/gow-2017-01.md
?? scripts
?? summaries/gow-2017-01.md
```

**Agent**

I wrote `docs/pilot-notes/gow-2017-01.md` and `summaries/gow-2017-01.md` and changed no other file. The summary is 114 words, and neither file uses em dashes or "rather". Nothing is committed. `targets/dandisets.json` has no entry for taichidb, so there is nothing about a CatalystNeuro conversion and the second paragraph opens with the most serious finding. `git status` also lists untracked files I did not create (`.bashrc`, `.gitconfig`, `.idea`, `.mcp.json`, `scripts` and others). I left them alone, but they should be kept out of the workflow's commit.

**docs/pilot-notes/gow-2017-01.md**

# gow-2017, Gow et al. 2017

Eight claims reproduced, seven partially, three not reproduced and one blocked, for missing data. Seven outcomes rest on an assumption: `retention-6-months`, that S0610's records are those of S0611; `xs-experts-higher-all-models` and `rct-tai-chi-slope-greater-all-models`, on signed DFA integration; the two gait speed claims, that visits without a walking time are left out; `xs-executive-no-difference`, on the unadjusted test; and `rct-model3-age-gender`, whose base criterion does not hold under the primary reading. The first verification round agreed with 18 of the 19 outcomes and gave `rct-tai-chi-slope-greater-all-models` as partially reproduced where the record had reproduced; the author took it, and in the same revision changed `rct-model3-age-gender` from partially reproduced to reproduced on a match of the difference and effect size under two of 64 readings. The second round agreed with the other 18 outcomes and held that this one should be partially reproduced; as round 2 allows no change of outcome, the author proposed it, and a third round reviewed that one claim and agreed, as the two matching readings are one model fit and need age in strata, which gives the test against Model 2 6 degrees of freedom and p 0.348 where Table 3 gives 4 and 0.025. It pins version 1.0.2. The paper, Gow, Hausdorff, Manor, Lipsitz, Bosch, Bloem, Wayne, Lo, Pieper et al., "Can Tai Chi training impact fractal stride time dynamics, an index of gait health, in older adults? Cross-sectional and randomized trial studies" (PLoS ONE 12(10):e0186212), computes the DFA alpha of left stride intervals in 10-minute walks, compares 27 Tai Chi experts with 60 Tai Chi-naive adults in five linear models and the 31 naive adults randomized to six months of Tai Chi with the 29 in usual care in three mixed models, and reports a higher alpha in experts, significant once age, gender and hallway length are adjusted for (p = 0.027) and more so with BMI, activity and executive function added, small non-significant gains with Tai Chi, and no group differences in gait speed or executive function. The claims were written from the version of record without viewing its two figures; the paper links no code, and heel strike detection, the SD of the discontinuity filter, the DFA integration step and the box sizes are among eleven details left open. Stride times are not deposited, so heel strikes were taken from the left footswitch channel. The cohort, randomization and retention claims reproduce, with race and MMSE untestable; experts have the higher alpha in all five models under all 32 readings, but Models 3 to 5 are not reproduced, as no reading gives p < 0.05 with the means in tolerance (primary reading p 0.249, 0.135 and 0.125). Models 1 and 2 meet their criteria under 8 and 10 of 32 readings, and no reading gives their effect sizes. The stride series have a mean of 530.4 intervals, within tolerance, with SD 60.0 and minimum 143 outside it; over the 184 complete walks all three are within tolerance. Gait speed gives the paper's 1.100 and 1.103 m/s and p 0.929. No longitudinal model gives p < 0.05 under any of 64 readings, but the direction of the small slope differences changes with the box sizes, and no reading gives the effect sizes. The dose-response claim is blocked, as the dataset holds no Tai Chi exposure hours. Round 1 found that the first stride rule counted returns to the heel within a stance, which 87 of 196 walks have, that outcomes rested on different readings of the integration step claim by claim, and that the S0618 duplicate, the S0610 records and the missing walking times were not handled; in reply a heel strike became the first contact after toe-off and a swing of at least 0.2 s, signed integration was adopted, S0618 V2 was left out, S0610 joined to S0611 was run as a variant, and visits without a walking time were left out of gait speed, which gave the paper's numbers. Round 2 found sentences the outputs did not support, among them the count of walks under 425 intervals, the lowest longitudinal p and the footswitch run lengths, which were corrected, and ref 41 was then read and builds the executive function score as the attempt does. The author's first full read of the data failed after 32 minutes because RECORDS names files that do not exist, and a second read had to be repeated when the footswitch coding turned out to vary between records; the notebook ran in 27.6 min at first and 1765 s at the end, slowed by PhysioNet's streaming at about 1 MB/s.

The single-task files S0618_ST_V1.dat and S0618_ST_V2.dat are identical (same SHA-256, same 516 left heel strikes), as are the dual-task files, so one visit's recordings are deposited as two visits with nothing to say which (critical). The footswitch channels hold coded values that no file describes, and the coding differs between records (four codings of the left foot across 85, 106, 3 and 2 records); in 156 of 200 records -32767 codes both swing and the phase with heel and toe down, and a rule that ignores this counts up to 952 strides in a 600 s walk (major). Subject S0610 has three single-task records and no row in TCPCHA_Subjects.csv, while S0611, a usual care subject with three visits in the table, has no records; a stride length of 1.28 to 1.34 m fits their being one person, but is weak evidence (major). Race, MMSE and Tai Chi exposure hours are not in the dataset (major). The left footswitch of S0599_ST_V1 has no heel value, those of S0698_ST_V3 and S0675_ST_V3 stop changing at 152.7 s and 371.0 s, RECORDS lists three records under names that are not among the files, the subject table gives two subjects' hallway as short, long, short where the paper says testing moved once from the long to the short hallway, and it has no walking time for 12 visits and no distance for one, with column names that carry form labels and no units (all minor). In the paper, Tables 2 and 3 give 2 and 4 degrees of freedom for hallway length where the Methods name two lengths, and the Results give the Model 3 change in the Tai Chi group as 0.002 where Table 3 gives 0.009. Three questions are put to the paper's authors: which DFA integration the analysis used, how heel strikes were found with which filter SD and box sizes (with a request for the Matlab code), and which test and covariates gave the executive function p of 0.185.

The author's points on the protocol: reader step 3 accepts a match under any listed reading while author step 1.6 asks for the best-supported reading, and the criterion was applied as written with `assumed` set where the match rests on a non-standard reading; there is no rule for choosing between partially and not reproduced when some expected counts miss, and partially was used where the direction held; `measured` cannot record expected values the dataset cannot test, and it was left out for that claim; there is no guidance for a project PhysioNet serves itself in place of its S3 bucket, which limits streaming to about 1 MB/s; the records' naming (`_master`, `_er`, lower-case `v1`, walks in two parts) needed an interpretation the protocol does not cover; and D5's three-level hallway reading cannot be built from two hallway values, which was recorded as a deviation.

**summaries/gow-2017-01.md**

The paper's cross-sectional finding that Tai Chi experts have more fractal stride dynamics than Tai Chi-naive adults held only in direction: experts had the higher DFA alpha in every model, but the significant differences after adjustment for covariates did not reproduce. Stride times are not deposited, and the paper does not say how heel strikes were detected or fix the DFA integration and box sizes. The trial's null result held, with no significant effect of six months of Tai Chi on alpha, though the Tai Chi slope was higher only under some box sizes. Gait speed, executive function and baseline characteristics matched the paper. The dose-response analysis could not be tested without exposure hours.

## End of run

12 turns, 2 minutes, $1.00 at API prices, result: success.
