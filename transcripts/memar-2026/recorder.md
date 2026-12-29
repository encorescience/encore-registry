# memar-2026 · recorder · run 52491678066

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5 | while read f; do echo "=== $f"; cat "$f"; done; python tools/readme_row.py memar-2026; ls -la transcripts/memar-2026 summaries | head -60; wc attempts/memar-2026-01.yaml claims/memar-2026.yaml; python -c "
import json
d=json.load(open('targets/dandisets.json'))
def w(x):
    if isinstance(x,dict):
        if '000055' in str(x.get('id',''))+str(x.get('dandiset',''))+str(x.get('identifier','')): print(json.dumps(x,indent=1))
        else:
            for k,v in x.items():
                if '000055' in k: print(k,json.dumps(v,indent=1))
                else: w(v)
    elif isinstance(x,list):
        for y in x: w(y)
w(d)"
```

**Agent calls Bash**

```bash
cat claims/memar-2026.yaml
```

**Agent calls Bash**

```bash
cat attempts/memar-2026-01.yaml
```

```
<persisted-output>
Output too large (41.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/964ef95c-b913-4fb6-b249-c84ab350b94c/tool-results/bhrk4v9ej.txt

Preview (first 2KB):
=== docs/pilot-notes/abramson-2023-01.md
# abramson-2023, Abramson et al. 2023

Ten claims reproduced on the dataset, three partially and three not
reproduced; none is blocked. Seven outcomes rest on an assumption, the rule for
keeping cells, which the paper leaves open: all 12 combinations of its readings
were run, and where they differ the one whose counts are closest to the paper's
444 and 235 cells (acb) decides, as the claims file directs. Both verification
rounds agreed with all 16 outcomes and nothing was proposed after the second,
so there was no third round. It pins version 288013. The paper, Abramson,
Kraus, White, Hasselmo, Morris and Derdikman, "Flexible coding of time or
distance in hippocampal cells" (eLife 12:e83930), re-analyses CA1 recordings of
Kraus et al. (2013) from six rats running on a treadmill for a fixed time or a
fixed distance, and reports that distance cells are the majority in
fixed-distance sessions (67%) and time cells in fixed-time sessions (68%). The
claims were written from the version of record and the authors' code, without
[... 14 more lines not kept]
```

```
<persisted-output>
Output too large (34.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/964ef95c-b913-4fb6-b249-c84ab350b94c/tool-results/b5yrlujhi.txt

Preview (first 2KB):
# Claims for Ostadsharif Memar & Dehghani (2026), "Spatially Masked Regression Reveals Local and
# Distributed Predictability in Electrophysiological Recordings", doi:10.48550/arxiv.2606.11415.
#
# Provenance. Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"),
# 2026-11-21, protocol as stated in docs/protocol.md (pilot-18), Reader role.
#
# Text read. The arXiv preprint, version 1 (arXiv:2606.11415v1, dated 11 June 2026), full text as
# stored under paper/ (paper/10.48550-arxiv.2606.11415.txt, "Version: preprint"): main text,
# Material and Methods (sections II A to II H, Algorithms 1 to 4), Results, Discussion, and the
# appendix Tables II (iEEG) and III (EEG) and Figure 6. The paper has no separate supplement and
# cites none. No version of record was available. The PDF was not needed; the table values were
# read from the text, row by row in the column order the headers give.
#
# Code read. GitHub neurovium/SpatiallyMaskedRegression (linked in the paper's footnote and Code
# Availability), commit 244dcdbd67f217873c2a52b77485d97c6fa9bf0e (2026-06-24, after the preprint's
# date). It holds the model (ReconModel.py, model.py), intra-subject training and the EEG
[... 10 more lines not kept]
```

```
<persisted-output>
Output too large (47.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/964ef95c-b913-4fb6-b249-c84ab350b94c/tool-results/bdqoff1qc.txt

Preview (first 2KB):
schema_version: 3
id: memar-2026-01
datasets:
- archive: dandi
  id: '000055'
  version: 0.220127.0436
  doi: 10.48324/dandi.000055/0.220127.0436
  relation: reuses
paper: doi:10.48550/arxiv.2606.11415
date: 2026-11-21
entry: memar-2026
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 28 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/964ef95c-b913-4fb6-b249-c84ab350b94c/tool-results/bhrk4v9ej.txt",
 "allow_large": true
}
```

```
1	=== docs/pilot-notes/abramson-2023-01.md
2	# abramson-2023, Abramson et al. 2023
3	
4	Ten claims reproduced on the dataset, three partially and three not
5	reproduced; none is blocked. Seven outcomes rest on an assumption, the rule for
6	keeping cells, which the paper leaves open: all 12 combinations of its readings
7	were run, and where they differ the one whose counts are closest to the paper's
8	444 and 235 cells (acb) decides, as the claims file directs. Both verification
9	rounds agreed with all 16 outcomes and nothing was proposed after the second,
10	so there was no third round. It pins version 288013. The paper, Abramson,
11	Kraus, White, Hasselmo, Morris and Derdikman, "Flexible coding of time or
12	distance in hippocampal cells" (eLife 12:e83930), re-analyses CA1 recordings of
13	Kraus et al. (2013) from six rats running on a treadmill for a fixed time or a
14	fixed distance, and reports that distance cells are the majority in
15	fixed-distance sessions (67%) and time cells in fixed-time sessions (68%). The
16	claims were written from the version of record and the authors' code, without
17	the figure images, so counts printed only in figures are not held to a value.
18	Every claim could be tested, but on 15 of the paper's 18 sessions, and rat
19	BK49's own dependence on session type could not. Cell type depends on session
20	type in every reading (chi-square 28.2, p = 1.1e-07 in the adopted one, against
[... 603 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/964ef95c-b913-4fb6-b249-c84ab350b94c/tool-results/b5yrlujhi.txt",
 "allow_large": true
}
```

```
1	# Claims for Ostadsharif Memar & Dehghani (2026), "Spatially Masked Regression Reveals Local and
2	# Distributed Predictability in Electrophysiological Recordings", doi:10.48550/arxiv.2606.11415.
3	#
4	# Provenance. Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"),
5	# 2026-11-21, protocol as stated in docs/protocol.md (pilot-18), Reader role.
6	#
7	# Text read. The arXiv preprint, version 1 (arXiv:2606.11415v1, dated 11 June 2026), full text as
8	# stored under paper/ (paper/10.48550-arxiv.2606.11415.txt, "Version: preprint"): main text,
9	# Material and Methods (sections II A to II H, Algorithms 1 to 4), Results, Discussion, and the
10	# appendix Tables II (iEEG) and III (EEG) and Figure 6. The paper has no separate supplement and
11	# cites none. No version of record was available. The PDF was not needed; the table values were
12	# read from the text, row by row in the column order the headers give.
13	#
14	# Code read. GitHub neurovium/SpatiallyMaskedRegression (linked in the paper's footnote and Code
15	# Availability), commit 244dcdbd67f217873c2a52b77485d97c6fa9bf0e (2026-06-24, after the preprint's
16	# date). It holds the model (ReconModel.py, model.py), intra-subject training and the EEG
17	# cross-subject path (train.py, main.py), the iEEG cross-subject path (similarity.py,
18	# generate_adj_matrix_ieeg_unseen.py, Test_new_subject_iEEG.py), the coverage experiment
19	# (run_coverage_experiment.py), surrogates (Load_preprocess_data.py), the neighborhood and mask
20	# (neighborhood.py), settings (configs/settings.yaml), a METHODS.md map from the paper to the code,
[... 517 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/964ef95c-b913-4fb6-b249-c84ab350b94c/tool-results/bdqoff1qc.txt",
 "allow_large": true
}
```

```
1	schema_version: 3
2	id: memar-2026-01
3	datasets:
4	- archive: dandi
5	  id: '000055'
6	  version: 0.220127.0436
7	  doi: 10.48324/dandi.000055/0.220127.0436
8	  relation: reuses
9	paper: doi:10.48550/arxiv.2606.11415
10	date: 2026-11-21
11	entry: memar-2026
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-5
19	    protocol: pilot-18
20	  runner:
[... 712 more lines not kept]
```

**Agent calls Bash**

```bash
wc -c transcripts/memar-2026/*; cat transcripts/memar-2026/author-report.md
```

```
5158 transcripts/memar-2026/author-report.md
  4205 transcripts/memar-2026/author-revise-1-report.md
157010 transcripts/memar-2026/author-revise-1.md
  2609 transcripts/memar-2026/author-revise-2-report.md
 86623 transcripts/memar-2026/author-revise-2.md
177043 transcripts/memar-2026/author.md
  3296 transcripts/memar-2026/claims-check-report.md
 26882 transcripts/memar-2026/claims-check.md
  3494 transcripts/memar-2026/claims-report.md
 53464 transcripts/memar-2026/claims.md
 10404 transcripts/memar-2026/verifier-1-report.md
 31477 transcripts/memar-2026/verifier-1.md
  9826 transcripts/memar-2026/verifier-2-report.md
 29701 transcripts/memar-2026/verifier-2.md
601192 total
The iEEG part of the attempt is done: 11 claims tested, 7 reproduced, 1 partially reproduced and 3 not reproduced. The 9 EEG claims are blocked. The record is `attempts/memar-2026-01.yaml`, the handover is built, and `entry.py check` reports 0 errors. The entry was not run end to end by `entry.py all`: the tool cut that run at 60 minutes, and I ran the last two notebooks myself (point 1 below).

**1. Outcomes**

| Claim | Outcome | Measured |
[... 41 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/memar-2026; cat author-revise-1-report.md author-revise-2-report.md claims-report.md claims-check-report.md
```

```
## Round 1 revision of memar-2026-01

No outcome changed. The verifier agreed with all 20, and the re-run gives the same outcomes: 7 reproduced, 1 partially reproduced, 3 not reproduced, and 9 EEG claims blocked. `entry.py check` reports 0 errors. Five outcomes are now marked `assumed`, because they rest on a reading I could not run or on one preprocessing reading: cross-ieeg-mean, cross-below-intra-ieeg, table2-ieeg-cross-subjects, fig5a-coverage-ieeg and surrogate-order-ieeg.

**What I fixed or added**
- **Event times (problem 5).** This was a real error in the first run. In sub-01 ses-7, sub-04 ses-3 and sub-06 ses-3, every time in the `reaches` table is later than its `ReachEvents` time by exactly the gap between 19:00 of the previous day and the session start (8.1 to 8.5 h). A high-gamma check at both sets of times shows that `ReachEvents` is the one on the recording's clock: sub-06 gives |t| 9.28 at `ReachEvents` times against 2.90 at `reaches` times. All trials are now built from `ReachEvents` (7957 trials), and I raised finding 1 to `critical`, which the round-2 verifier will review.
- **Preprocessing reading (b) (problem 2)**, now run for:
  - cross-subject: 0.315 to 0.318, outside the tolerance, so cross-ieeg-mean now rests on reading (a);
  - coverage: Local 0.569 against Non-local 0.571, still failing;
  - surrogates: IAAFT is still lowest;
  - the two ends of the mask sweep, and the full-mask claim.
- **End-matched phase surrogates (problem 3).** One 900-sample segment per series, as the verifier proposed. The phase average drops from 0.202 to 0.196, still above IAAFT (0.184), so surrogate-order-ieeg stays not reproduced.
- **Speed check (problem 4)** now covers the lagged, Local and surrogate fits on sub-07: running to 1000 epochs changes each score by at most 0.0002. The median best epoch is printed for every model.
- **Other outputs the verifier asked for:**
  - `starting_time` of every file (all 0);
  - counts of the epoch labels per subject;
  - tr
[... 102 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/memar-2026; cat verifier-1-report.md verifier-2-report.md
```

```
/bin/bash: line 1: cd: transcripts/memar-2026: No such file or directory
**A. Outcomes** (20 claims in the claims file: 11 iEEG claims tested, 9 EEG claims blocked)

| Claim | My outcome | Reason |
|---|---|---|
| intra-ieeg-mean | reproduced | Reading a gives 0.602 ± 0.058 and reading b gives 0.570 ± 0.066. Both fall inside 0.553 ± 0.068 (main nb cell 11), and five seeds give 0.598 to 0.602 (cell 13). Reading a sits near the upper edge (0.621). The m = 0 variant would be 0.712, which is outside (masking nb cell 6). |
| table2-ieeg-intra-subjects | partially_reproduced | 8 of 12 subjects are within tolerance under preprocessing reading b and 4 of 12 under reading a (cell 15). Spearman ρ is 0.78 and 0.71. The outcome depends on reading b. |
| cross-ieeg-mean | reproduced | The mean is 0.340 to 0.351 under all four readings (C from all or val trials, paired or concatenated), inside 0.389 ± 0.064 (cell 17). The SD across subjects (about 0.106) is larger than the paper's 0.064, and sub-12 (0.647) is an outlier. |
| table2-ieeg-cross-subjects | not_reproduced | 0 of 12 subjects are within tolerance under every reading, and Spearman ρ is 0.14 to 0.28 (cell 19). |
| cross-below-intra-ieeg | reproduced | Under every reading the cross average (0.34 to 0.35) is below intra (0.602), and cross-ieeg-mean is reproduced. 11 or 12 of 12 subjects have cross below intra (cell 21). |
| fig4a-mask-sweep-ieeg | reproduced | The average falls at every step: 0.712, 0.673, 0.650, 0.628, 0.602. All 12 subjects fall at every step, and the result holds with the round rule (masking nb cells 6, 8). |
| full-mask-above-zero-ieeg | reproduced | Reading b: the m = 1.0 average of 0.602 is above the phase-shuffle average of 0.201, in 12 of 12 subjects. Reading a also holds, with the smallest electrode at 0.226 (surrogates nb cell 12). |
| fig5a-coverage-ieeg | not_reproduced | All 0.712 > Non-local 0.602 > Local 0.567, so the required order All > Local > Non-local fails. Local beats Non-local in onl
[... 160 more lines not kept]
```

**Agent calls Bash**

```bash
cat summaries/README.md; for f in abramson-2023 aksenov-2026 aimon-2019; do cat summaries/$f-01.md; echo; done; grep -rh -A3 "converted by" docs/pilot-notes | head -60; grep -rn "contributor" docs/pilot-notes | grep -i catalyst | head; head -5 docs/pilot-notes/knierim-2000-02.md; grep -rl "00005[5]" docs/pilot-notes attempts | head; grep -rlE "Dichter|contributor" docs/*.md tools | head; git status --short
```

```
cat: summaries/README.md: No such file or directory
cat: summaries/abramson-2023-01.md: No such file or directory

cat: summaries/aksenov-2026-01.md: No such file or directory

cat: summaries/aimon-2019-01.md: No such file or directory

grep: docs/pilot-notes: No such file or directory
grep: docs/pilot-notes: No such file or directory
head: cannot open 'docs/pilot-notes/knierim-2000-02.md' for reading: No such file or directory
grep: docs/pilot-notes: No such file or directory
grep: attempts: No such file or directory
grep: docs/*.md: No such file or directory
grep: tools: No such file or directory
?? ../../.bash_profile
?? ../../.bashrc
?? ../../.gitconfig
?? ../../.idea
?? ../../.mcp.json
?? ../../.profile
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat summaries/README.md; for f in abramson-2023 aksenov-2026 aimon-2019; do cat summaries/$f-01.md; echo; done; grep -rh -A3 -i "converted by" docs/pilot-notes | head -50; echo ----; grep -rn -i "Dichter\|CatalystNeuro" docs/pilot-notes | grep -vi "converted by" | head -20; head -5 docs/pilot-notes/knierim-2000-02.md; echo ---; grep -rl "000055" docs/pilot-notes attempts entries --include=*.md --include=*.yaml | head; grep -rn "catalystneuro" docs/*.md tools/*.py | head -20
```

```
# Attempt summaries

One file per attempt, `summaries/<attempt id>.md`: a paragraph of at most five sentences, written by the recorder (docs/agents/recorder.md, step 2) and shown at the top of the dataset's page.
The paper's main finding held up in this data: whether a hippocampal cell codes time or distance depends on whether the rat ran for a fixed time or a fixed distance. Time cells dominated fixed-time sessions as reported, and distance cells were the majority in fixed-distance sessions, though at 60% against the paper's 67%. The comparison with shuffled session types was not significant once long runs were truncated as the paper describes, most likely because the authors' script did not apply that limit to fixed-distance runs. The reported best threshold for separating session types was narrowly missed, and the paper leaves open how cells were selected. Three of the paper's sessions are missing from the dataset.

The paper's main findings mostly hold up in this data: more rabbit cortex experiments have a neuron correlated with tissue PO2 than surrogate experiments give by chance, only delta of seven LFP bands exceeds chance, and participating neuron clusters predict PO2 better. The delta result needed each LFP file's bands paired with their own recording's PO2, as the deposited files pair them with another experiment's. The single-neuron counts match only in part, as the paper leaves the defining time window open, and the cluster result cannot separate participation from cluster size. The model of how much synchrony multi-unit activity needs did not reproduce under the reading taken. Bulk activity was tested without multi-unit data, which is not deposited.

Of the paper's main findings, the correlation of global brain activity with walking and the components that track turning, with inverted V components leading claw-like ones, held up in this data. The turning results take the component shapes from colours in the authors' code, and the lead rests on 2 of the 
[... 108 more lines not kept]
```

**Agent calls Bash**

```bash
cat > docs/pilot-notes/memar-2026-01.md <<'EOF'
# memar-2026, Memar et al. 2026

Seven claims reproduced on the dataset, one partially and three not
reproduced; none is blocked. The nine claims that need the paper's scalp EEG
data (`data: elsewhere`) are counted apart and are blocked as `not_runnable`.
All 11 tested outcomes rest on an assumption, at least that the trials are the
wrist movement events alone. Both verification rounds agreed with all 20
outcomes and nothing was proposed after the second, so there was no third
round; round 1 gave the EEG claims as `data_missing`, and round 2 accepted
`not_runnable`. It pins version 0.220127.0436, the only published version
according to the author's report; `targets/dandisets.json` now lists
0.261123.1703. The paper, Ostadsharif Memar and Dehghani, "Spatially Masked
Regression Reveals Local and Distributed Predictability in Electrophysiological
Recordings" (arXiv 2606.11415), predicts each electrode from the others with
its spatial neighbours masked, in iEEG of the 12 AJILE12 subjects and in EEG of
15 subjects, and scores the reconstruction by distance correlation (DistCorr).
The claims were written from version 1 of the preprint and the authors' code,
which is dated after it and may not be the code behind the reported numbers.
The iEEG claims could be tested; the EEG data (BNCI Horizon 2020) are not in
the dataset, the paper gives no accession or version for them, and they were
not fetched, the time going to the iEEG claims. Preprocessing before cutting
trials (a) and on each trial (b) are both allowed readings, and no single one
gives the whole set of outcomes. The intra-subject mean is 0.602 (a) or 0.571
(b) against 0.553 ± 0.068. The subject values are partial on (b), the weaker
reading, with 8 of 12 within tolerance, where (a) gives 4 and would be not
reproduced. The cross-subject mean reproduces on (a), 0.353 against 0.389 ±
0.064, and is outside under (b) at 0.313 to 0.318; at most 1 of its 12 subject
values is within the table's tolerances of 0.004 to 0.016. DistCorr falls at
every masking step in all 12 subjects, from 0.714 to 0.602 under (a), stays
above the phase-shuffled surrogates with the whole neighbourhood masked, and
gains 0.3% from lagged predictors. `fig5a-coverage-ieeg` is not reproduced:
local electrodes alone give 0.567 against 0.602 for non-local ones under (a),
and nearly tie under (b), 0.569 against 0.571, with local lower under all five
seeds. The three surrogate averages reproduce, but IAAFT is the lowest (0.184
against 0.202 for phase shuffling), so `surrogate-order-ieeg` does not. Trials
of movement and rest together were not run, as neither the paper nor its code
defines a rest trial, so the three outcomes not reproduced and the partial one
stay conditional on movement trials. Training used every 10th sample and
stopped at 200 epochs, which changes the scores of one subject by at most
0.0003. Round 1 found that reading (b) and the end-matched surrogates had not
been run for most claims and that two event tables disagree in four files; in
reply most of these were run and all trials were rebuilt from `ReachEvents`
(7957 trials), with no outcome changed. Round 2 found figures left from an
earlier execution, three outcomes not marked as assumed and no seed check on
the near tie; all were addressed. The author asked a reader no questions. The
first full run was cut by a 60-minute tool limit, and in the first revision one
run was killed when its tool call ended and another lost a parallel worker, so
the notebooks were run one at a time (45, 37 and 50 minutes, peak memory 8.7
GB); in the second revision the full run passed, at 32, 36 and 35 minutes. That
revision was made with `claude-opus-5-6`, while the record names
`claude-opus-5-5`.

The dataset was converted by CatalystNeuro (Benjamin Dichter and Micheal Scheid
of CatalystNeuro are listed as contributors). In sub-01 ses-7, sub-04 ses-3 and
sub-06 ses-3 every start time of the `reaches` table is later than the matching
`ReachEvents` timestamp, by 30682.4, 30048.3 and 29240.6 s, the time from 19:00
of the previous day to the session start (major). The table puts 132, 22 and 83
events after the end of the recording and the others 8.1 to 8.5 h from the
movements. High-gamma power shows that `ReachEvents` is on the recording's
clock in sub-06 (|t| 9.28 at its times against 2.90 at the `reaches` times);
the evidence is weak in sub-01 and absent in sub-04, where the case rests
mainly on the same offset rule and on the times staying inside the recording.
In sub-08 ses-4 one event of the `reaches` table is 24 h later than in
`ReachEvents`, and all other events agree within 1 ms. The finding was raised
to critical in the first revision and lowered to major in round 2, as the files
show the disagreement. The other findings on the data are minor. The location
of every electrode is "unknown", so the atlas neighbourhood that is the code's
default could not be built. Sixteen electrodes of sub-03 and eight of sub-12
have no MNI coordinates and were left out. The paper says each subject's
electrodes are in one hemisphere, but sub-09 has 16 of 126 at x > 0 with the
rest at x < 0, and sub-06 and sub-12 have 1 and 4 at x > 0. An event-locked
high-gamma change is seen in 10 of 12 subjects but not in sub-02 and sub-09, so
the alignment of events and signal is not established for those two, and 131
events have NaN samples in or within 5 s of their window. Four questions are
put to the paper's authors: which movement events and days form the trials and
whether and how rest trials were chosen, whether preprocessing was applied to
the continuous recordings or to each trial, how the rows of Table II map to the
AJILE12 participants, and which mask intensity the intra-subject, lagged and
surrogate columns use.

The author's points on the protocol: it asks for one `entry.py all` run, which
the tool's default limit of 60 minutes per command cut short; it does not say
how to write the conclusion cells when the notebooks take most of the run to
execute, and they were added after execution with code and outputs untouched;
the five-seed rule did not fit the time with this many model fits, and was
first applied to `intra-ieeg-mean` only; training was shortened for speed, with
the effect checked on one subject; it names no block reason for `data:
elsewhere` claims stopped by the time limit, and `not_runnable` was used; the
end-matched reading of the surrogate claim is not well defined, as trimming
gives series of different lengths, and was at first not run; and the
criterion's second event reading, movement and rest trials, has no definition
of rest trials in the paper or its code.
EOF
cat > summaries/memar-2026-01.md <<'EOF'
Most of the paper's main intracranial (iEEG) findings held up in this data: an electrode's signal can be predicted from the others, prediction weakens as its neighbours are masked but stays above surrogate level, and models transfer between subjects with reduced accuracy. Time lags added almost nothing, as reported, while values for individual subjects matched only in part. Local electrodes did not outperform non-local ones, though one preprocessing choice gave a near tie, and phase shuffling was not the most damaging surrogate. For both, the paper leaves open whether rest trials were included, and only movement trials were tested. The scalp EEG findings and the EEG to iEEG comparison could not be tested, as those recordings are not in this dataset.
EOF
wc -w summaries/memar-2026-01.md; grep -nP "—|–|\*\*|\brather\b" docs/pilot-notes/memar-2026-01.md summaries/memar-2026-01.md; awk 'length>82' docs/pilot-notes/memar-2026-01.md; git status --short docs summaries; cat docs/pilot-notes/memar-2026-01.md | wc -w
```

```
121 summaries/memar-2026-01.md
?? docs/pilot-notes/memar-2026-01.md
?? summaries/memar-2026-01.md
1137
```

**Agent**

The notes are written. The summary is 121 words, just over the limit, so I'm trimming it.

**Agent calls Bash**

```bash
sed -i -e 's/Time lags added almost nothing, as reported, while values/Time lags added almost nothing, as reported; values/' -e 's/ could not be tested, as those recordings are not in this dataset\./ could not be tested, as this dataset holds no EEG./' summaries/memar-2026-01.md; wc -w summaries/memar-2026-01.md; cat summaries/memar-2026-01.md; git status --short docs summaries attempts claims entries
```

```
118 summaries/memar-2026-01.md
Most of the paper's main intracranial (iEEG) findings held up in this data: an electrode's signal can be predicted from the others, prediction weakens as its neighbours are masked but stays above surrogate level, and models transfer between subjects with reduced accuracy. Time lags added almost nothing, as reported; values for individual subjects matched only in part. Local electrodes did not outperform non-local ones, though one preprocessing choice gave a near tie, and phase shuffling was not the most damaging surrogate. For both, the paper leaves open whether rest trials were included, and only movement trials were tested. The scalp EEG findings and the EEG to iEEG comparison could not be tested, as this dataset holds no EEG.
?? docs/pilot-notes/memar-2026-01.md
?? summaries/memar-2026-01.md
```

**Agent**

I wrote both files, `docs/pilot-notes/memar-2026-01.md` and `summaries/memar-2026-01.md` (118 words), and changed and committed nothing else.

- **Heading name:** I used "Memar et al.", as the registry's own table does. The claims file gives the first author's surname as "Ostadsharif Memar", which the notes use in the text.
- **CatalystNeuro repository:** the `catalystneuro` field names two contributors but no repository, so the opening sentence names them, as the notes for the same dataset already do.

**Notes**

# memar-2026, Memar et al. 2026

Seven claims reproduced on the dataset, one partially and three not reproduced; none is blocked. The nine claims that need the paper's scalp EEG data (`data: elsewhere`) are counted apart and are blocked as `not_runnable`. All 11 tested outcomes rest on an assumption, at least that the trials are the wrist movement events alone. Both verification rounds agreed with all 20 outcomes and nothing was proposed after the second, so there was no third round; round 1 gave the EEG claims as `data_missing`, and round 2 accepted `not_runnable`. It pins version 0.220127.0436, the only published version according to the author's report; `targets/dandisets.json` now lists 0.261123.1703. The paper, Ostadsharif Memar and Dehghani, "Spatially Masked Regression Reveals Local and Distributed Predictability in Electrophysiological Recordings" (arXiv 2606.11415), predicts each electrode from the others with its spatial neighbours masked, in iEEG of the 12 AJILE12 subjects and in EEG of 15 subjects, and scores the reconstruction by distance correlation (DistCorr). The claims were written from version 1 of the preprint and the authors' code, which is dated after it and may not be the code behind the reported numbers. The iEEG claims could be tested; the EEG data (BNCI Horizon 2020) are not in the dataset, the paper gives no accession or version for them, and they were not fetched, the time going to the iEEG claims. Preprocessing before cutting trials (a) and on each trial (b) are both allowed readings, and no single one gives the whole set of outcomes. The intra-subject mean is 0.602 (a) or 0.571 (b) against 0.553 ± 0.068. The subject values are partial on (b), the weaker reading, with 8 of 12 within tolerance, where (a) gives 4 and would be not reproduced. The cross-subject mean reproduces on (a), 0.353 against 0.389 ± 0.064, and is outside under (b) at 0.313 to 0.318; at most 1 of its 12 subject values is within the table's tolerances of 0.004 to 0.016. DistCorr falls at every masking step in all 12 subjects, from 0.714 to 0.602 under (a), stays above the phase-shuffled surrogates with the whole neighbourhood masked, and gains 0.3% from lagged predictors. `fig5a-coverage-ieeg` is not reproduced: local electrodes alone give 0.567 against 0.602 for non-local ones under (a), and nearly tie under (b), 0.569 against 0.571, with local lower under all five seeds. The three surrogate averages reproduce, but IAAFT is the lowest (0.184 against 0.202 for phase shuffling), so `surrogate-order-ieeg` does not. Trials of movement and rest together were not run, as neither the paper nor its code defines a rest trial, so the three outcomes not reproduced and the partial one stay conditional on movement trials. Training used every 10th sample and stopped at 200 epochs, which changes the scores of one subject by at most 0.0003. Round 1 found that reading (b) and the end-matched surrogates had not been run for most claims and that two event tables disagree in four files; in reply most of these were run and all trials were rebuilt from `ReachEvents` (7957 trials), with no outcome changed. Round 2 found figures left from an earlier execution, three outcomes not marked as assumed and no seed check on the near tie; all were addressed. The author asked a reader no questions. The first full run was cut by a 60-minute tool limit, and in the first revision one run was killed when its tool call ended and another lost a parallel worker, so the notebooks were run one at a time (45, 37 and 50 minutes, peak memory 8.7 GB); in the second revision the full run passed, at 32, 36 and 35 minutes. That revision was made with `claude-opus-5-6`, while the record names `claude-opus-5-5`.

The dataset was converted by CatalystNeuro (Benjamin Dichter and Micheal Scheid of CatalystNeuro are listed as contributors). In sub-01 ses-7, sub-04 ses-3 and sub-06 ses-3 every start time of the `reaches` table is later than the matching `ReachEvents` timestamp, by 30682.4, 30048.3 and 29240.6 s, the time from 19:00 of the previous day to the session start (major). The table puts 132, 22 and 83 events after the end of the recording and the others 8.1 to 8.5 h from the movements. High-gamma power shows that `ReachEvents` is on the recording's clock in sub-06 (|t| 9.28 at its times against 2.90 at the `reaches` times); the evidence is weak in sub-01 and absent in sub-04, where the case rests mainly on the same offset rule and on the times staying inside the recording. In sub-08 ses-4 one event of the `reaches` table is 24 h later than in `ReachEvents`, and all other events agree within 1 ms. The finding was raised to critical in the first revision and lowered to major in round 2, as the files show the disagreement. The other findings on the data are minor. The location of every electrode is "unknown", so the atlas neighbourhood that is the code's default could not be built. Sixteen electrodes of sub-03 and eight of sub-12 have no MNI coordinates and were left out. The paper says each subject's electrodes are in one hemisphere, but sub-09 has 16 of 126 at x > 0 with the rest at x < 0, and sub-06 and sub-12 have 1 and 4 at x > 0. An event-locked high-gamma change is seen in 10 of 12 subjects but not in sub-02 and sub-09, so the alignment of events and signal is not established for those two, and 131 events have NaN samples in or within 5 s of their window. Four questions are put to the paper's authors: which movement events and days form the trials and whether and how rest trials were chosen, whether preprocessing was applied to the continuous recordings or to each trial, how the rows of Table II map to the AJILE12 participants, and which mask intensity the intra-subject, lagged and surrogate columns use.

The author's points on the protocol: it asks for one `entry.py all` run, which the tool's default limit of 60 minutes per command cut short; it does not say how to write the conclusion cells when the notebooks take most of the run to execute, and they were added after execution with code and outputs untouched; the five-seed rule did not fit the time with this many model fits, and was first applied to `intra-ieeg-mean` only; training was shortened for speed, with the effect checked on one subject; it names no block reason for `data: elsewhere` claims stopped by the time limit, and `not_runnable` was used; the end-matched reading of the surrogate claim is not well defined, as trimming gives series of different lengths, and was at first not run; and the criterion's second event reading, movement and rest trials, has no definition of rest trials in the paper or its code.

**Summary**

Most of the paper's main intracranial (iEEG) findings held up in this data: an electrode's signal can be predicted from the others, prediction weakens as its neighbours are masked but stays above surrogate level, and models transfer between subjects with reduced accuracy. Time lags added almost nothing, as reported; values for individual subjects matched only in part. Local electrodes did not outperform non-local ones, though one preprocessing choice gave a near tie, and phase shuffling was not the most damaging surrogate. For both, the paper leaves open whether rest trials were included, and only movement trials were tested. The scalp EEG findings and the EEG to iEEG comparison could not be tested, as this dataset holds no EEG.

## End of run

14 turns, 1 minutes, $1.05 at API prices, result: success.
