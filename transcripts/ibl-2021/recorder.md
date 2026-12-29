# ibl-2021 · recorder · run 48990549947

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5; ls transcripts/ibl-2021/; python tools/readme_row.py ibl-2021; ls docs/pilot-notes | grep ibl
```

```
docs/pilot-notes/adams-2017-01.md
docs/pilot-notes/alasfour-2024-01.md
docs/pilot-notes/allen-2026-01.md
docs/pilot-notes/alonso-2020-01.md
docs/pilot-notes/alvarez-estevez-2022-01.md
attempt-01
author-report.md
author-revise-1-report.md
author-revise-1.md
author-revise-2-report.md
author-revise-2.md
author-revise-3-report.md
author-revise-3.md
author.md
reconcile-report.md
reconcile.md
verifier-1-report.md
verifier-1.md
verifier-2-report.md
verifier-2.md
[... 7 more lines not kept]
```

**Agent calls Bash**

```bash
cd docs/pilot-notes; for f in adams-2017-01.md alasfour-2024-01.md allen-2026-01.md alonso-2020-01.md alvarez-estevez-2022-01.md knierim-2000-02.md ibl-2021-01.md; do echo "=== $f"; cat $f; done; cd ../..; head -30 tools/readme_row.py; ls transcripts/ibl-2021/attempt-01
```

```
<persisted-output>
Output too large (44.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/12580cf3-9843-4b22-8e04-458fbe471058/tool-results/b6g65x8pm.txt

Preview (first 2KB):
=== adams-2017-01.md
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

**Agent calls Bash**

```bash
cat attempts/ibl-2021-02.yaml claims/ibl-2021.yaml; python -c "
import json;d=json.load(open('targets/dandisets.json'))
items=d if isinstance(d,list) else d.get('dandisets',d)
import sys
for x in (items if isinstance(items,list) else items.values()):
  if '000045' in json.dumps(x)[:300]: print(json.dumps(x,indent=1))
"
```

```
<persisted-output>
Output too large (150KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/12580cf3-9843-4b22-8e04-458fbe471058/tool-results/bzjf6ynke.txt

Preview (first 2KB):
schema_version: 3
id: ibl-2021-02
datasets:
- archive: dandi
  id: '000045'
  version: 0.211209.1413
  doi: 10.48324/dandi.000045/0.211209.1413
  relation: primary
paper: doi:10.7554/elife.63711
date: '2026-12-12'
entry: ibl-2021
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 32 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/12580cf3-9843-4b22-8e04-458fbe471058/tool-results/b6g65x8pm.txt"
}
```

```
1	=== adams-2017-01.md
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
[... 654 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/12580cf3-9843-4b22-8e04-458fbe471058/tool-results/bzjf6ynke.txt"
}
```

```
1	schema_version: 3
2	id: ibl-2021-02
3	datasets:
4	- archive: dandi
5	  id: '000045'
6	  version: 0.211209.1413
7	  doi: 10.48324/dandi.000045/0.211209.1413
8	  relation: primary
9	paper: doi:10.7554/elife.63711
10	date: '2026-12-12'
11	entry: ibl-2021
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-5
19	    protocol: pilot-20
20	  runner:
[... 903 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/12580cf3-9843-4b22-8e04-458fbe471058/tool-results/bzjf6ynke.txt",
 "offset": 924,
 "limit": 500
}
```

```
924	  - claim: full-task-training-time
925	    agrees: true
926	    outcome: partially_reproduced
927	    reason: 'Cell 77 (n=61): mean days 29.89 and mean trials 19896 are in tolerance. Both s.d.s and all min/max values are
928	      out (max 64 days and 43500 trials against 81 and 61316).'
929	    response: Outcome unchanged (29.89 days, 19905 trials).
930	  - claim: fig4cd-biasshift-largest-at-zero
931	    agrees: true
932	    outcome: reproduced
933	    reason: 'Cell 79: mean shift at 0% is 28.50, and each of the 7 lab means is highest at 0%.'
934	    response: Outcome unchanged.
935	  - claim: fig4de-biasshift-no-lab-difference
936	    agrees: true
937	    outcome: reproduced
938	    reason: 'Cell 81: F(6,54)=1.76, p=0.124.'
939	    response: Outcome unchanged.
940	  - claim: fig4f-threshold-unchanged-by-block
941	    agrees: true
942	    outcome: reproduced
943	    reason: 'Cell 83: p=0.91.'
[... 480 more lines not kept]
```

**Agent**

I have the attempt record. Next I'm reading the dataset entry, the author's report and the verifier reports.

**Agent calls Bash**

```bash
grep -n -B3 -A25 '"000045"' targets/dandisets.json | head -60; wc -l transcripts/ibl-2021/*-report.md
```

```
717-   ]
718-  },
719-  {
720:   "dandiset": "000045",
721-   "name": "IBL behavioral data",
722-   "published_version": "0.211209.1413",
723-   "asset_count": 6615,
724-   "size_gb": 97.84,
725-   "data_standards": [
726-    "Neurodata Without Borders (NWB)"
727-   ],
728-   "species": [
729-    "House mouse"
730-   ],
731-   "approaches": [
732-    "behavioral approach",
733-    "electrophysiological approach"
734-   ],
735-   "papers": [
736-    {
[... 18 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/ibl-2021; for f in author-report.md author-revise-1-report.md author-revise-2-report.md author-revise-3-report.md reconcile-report.md verifier-1-report.md verifier-2-report.md verifier-3-report.md; do echo "=== $f"; cat $f; done
```

```
<persisted-output>
Output too large (41.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/12580cf3-9843-4b22-8e04-458fbe471058/tool-results/b2cyxeo4o.txt

Preview (first 2KB):
=== author-report.md
I've finished the attempt; the record is `attempts/ibl-2021-02.yaml` and the entry is `entries/ibl-2021`. The entry passes `check` and a clean run (`all`, 1736 s), and the handover package is built. Of 39 claims, 18 were reproduced, 14 partially reproduced and 6 not reproduced; 1 is blocked as too large. Nothing is committed.

I saw no earlier attempt's results. The claims file does mention attempt ibl-2021-01 twice: the lab-link claim says that attempt's author added it, and the file cites "answers of 2026-10-22". That reveals the earlier attempt's existence and some method choices, but no results.

**1. Outcomes**

| Claim | Outcome |
|---|---|
| cohort-counts | not reproduced (178 / 115 / 79 mice against 206 / 140 / 98) |
| fig2g-days-to-proficiency | partially reproduced (mean 19.3, s.d. 12.0 and max 57 match; min 4 against 3) |
| fig2g-days-differ-across-labs | partially reproduced (p = 0.016, not < 0.001) |
| fig2s1-trials-to-proficiency | partially reproduced |
| fig2h-proportion-learned-40-days | reproduced (0.74) |
| fig2bc-threshold-bias-iqr | partially reproduced (4 of 8 bounds) |
| fig2-abs-bias-threshold-during-training | reproduced |
[... 13 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/12580cf3-9843-4b22-8e04-458fbe471058/tool-results/b2cyxeo4o.txt"
}
```

```
1	=== author-report.md
2	I've finished the attempt; the record is `attempts/ibl-2021-02.yaml` and the entry is `entries/ibl-2021`. The entry passes `check` and a clean run (`all`, 1736 s), and the handover package is built. Of 39 claims, 18 were reproduced, 14 partially reproduced and 6 not reproduced; 1 is blocked as too large. Nothing is committed.
3	
4	I saw no earlier attempt's results. The claims file does mention attempt ibl-2021-01 twice: the lab-link claim says that attempt's author added it, and the file cites "answers of 2026-10-22". That reveals the earlier attempt's existence and some method choices, but no results.
5	
6	**1. Outcomes**
7	
8	| Claim | Outcome |
9	|---|---|
10	| cohort-counts | not reproduced (178 / 115 / 79 mice against 206 / 140 / 98) |
11	| fig2g-days-to-proficiency | partially reproduced (mean 19.3, s.d. 12.0 and max 57 match; min 4 against 3) |
12	| fig2g-days-differ-across-labs | partially reproduced (p = 0.016, not < 0.001) |
13	| fig2s1-trials-to-proficiency | partially reproduced |
14	| fig2h-proportion-learned-40-days | reproduced (0.74) |
15	| fig2bc-threshold-bias-iqr | partially reproduced (4 of 8 bounds) |
16	| fig2-abs-bias-threshold-during-training | reproduced |
17	| fig2s2-variability-decreases | reproduced |
18	| early-sessions-predict-slow-learners | not reproduced |
19	| fig3c-easy-errors-basic | partially reproduced |
20	| fig3de-threshold-bias-basic | reproduced (rests on an assumption) |
[... 361 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 1,80p claims/ibl-2021.yaml
```

```
# Claims for The International Brain Laboratory (2021), "Standardized and reproducible measurement
# of decision-making in mice", eLife 10:e63711, on dandiset 000045 ("IBL behavioral data").
# Written by an agent (model "claude-opus-5-5", Claude Code in GitHub Actions), 2026-10-22, under
# docs/protocol.md version pilot-10.
#
# Text read: the version of record (eLife, PMC8137147, as served by Europe PMC), full text with
# Results, figure legends and figure supplement legends, Materials and methods, Appendix 1 (table 1,
# standardization and proficiency criteria), the decision letter and author response. The only
# supplementary file is eLife's transparent reporting form; it holds no results. The Methods refer
# the psychometric fitting procedure and the full training criteria to "Protocol 2" (IBL Protocol
# for Mice Training, figshare doi:10.6084/m9.figshare.11634729.v3), which is not in paper/ and was
# not read; the code below settles the fitting procedure.
#
# Code read: github.com/int-brain-lab/paper-behavior at commit
# edc453189104a1f76f4b2ab230cd86f2140e3f63 (the commit the paper archives at Software Heritage).
# One script per figure panel; each queries the IBL DataJoint pipeline (or CSV extracts of it) and
# uses paper_behavior_functions.py for the shared selection, trial coding and psychometric fit. The
# psychometric fit itself is brainbox.behavior.pyschofit (ibllib), which the repository imports.
# The code for the Random Forest prediction of slow learners (Results, Training succeeded,
# paragraph 4) and for Figure 5, figure supplement 1c statistics is not in the repository.
[... 60 more lines not kept]
```

**Agent**

Writing the two files now.

**Agent calls Write**

```json
{
 "file_path": "docs/pilot-notes/ibl-2021-02.md",
 "content": "# ibl-2021, International Brain Laboratory et al. 2021 (second attempt)\n\nTwenty-one claims reproduced on the dataset, nine partially, seven not\nreproduced and one blocked, `early-sessions-predict-slow-learners`, as\n`methods_underspecified`; the link claim `lab-link`, which the first attempt's\nauthor added, is counted apart and reproduced. One outcome,\n`fig3de-threshold-bias-basic`, rests on an assumption, that only the\ncomplete-history mice are used: with all 92 mice its threshold s.d. is 4.28,\noutside tolerance. The attempt was made blind to ibl-2021-01; its author saw\nonly the claims file, which names that attempt and its answers but none of its\nresults. The first verification round agreed with 33 of the 39 outcomes; the\nauthor took its outcomes for `fig2g-days-differ-across-labs`,\n`fig2bc-threshold-bias-iqr` and `fig3s2a-trial-duration` (not reproduced) and\n`early-sessions-predict-slow-learners` (blocked), ran\n`fig3s3-other-classifiers`, which round 1 found testable in part, on fewer\nsubsamples and moved it from blocked as too large to reproduced, and kept\n`fig3s1bc-choice-consistency-full` as partially reproduced where round 1 gave\nnot reproduced. Round 2 agreed with every outcome but\n`fig2s2-variability-decreases`, which the author had moved to partially\nreproduced after taking the code's day count and filter and which round 2 gave\nas reproduced on the criterion's days 14 and 39; the author proposed that\nchange, and a third round, reviewing that claim alone, agreed. The match is\nfragile, with 12 mice left at day 39 and the day-14 s.d. 0.11 above its bound.\nIt pins version 0.211209.1413. The paper, The International Brain Laboratory,\n\"Standardized and reproducible measurement of decision-making in mice\" (eLife\n10:e63711), trains mice in seven laboratories on a basic and a full visual\ndecision task and reports that the laboratories differ in how fast mice learn\nbut not in performance, psychometric parameters or use of block priors at\nproficiency, so that classifiers cannot tell them apart. Every claim was tested\nbut the Random Forest prediction of slow learners, whose code is not in the\npaper's repository and whose readings disagree (bottom-quartile recall 0.524\nunder one, 0.190 to 0.429 under the others). The training claims rest on the\n136 mice whose history starts at the first training stage, 82 of them reaching\nbasic proficiency: the proportion proficient by day 40 (0.758) and the mean\ntraining times match, but the lab difference in days to proficiency gives p =\n0.05013 against p < 0.001, and the Figure 2 threshold and bias ranges fail. The\nlab comparisons at proficiency, the Naive Bayes classifiers (accuracy 0.144\nagainst a null mean of 0.106 in the basic task), the time-zone positive\ncontrol, the block effects of Figure 4 and the GLM weights and accuracy of\nFigure 5 reproduce, the lapse and bias-shift p values only as far as 61 mice\nallow; the first full-task sessions differ across labs in three of seven tests,\nand the visual GLM weights in 6 of 19. A blind reconciliation with ibl-2021-01\nfound all ten of its findings on the files still present (its finding on the\npaper's text not checked) and traced the six outcomes that differ to choices of\ndata, reading or label, not to a rule; it also found that the\n`fig5cf-glm-weights` test of rising visual weights leaves out the 50% weight,\nso the outcome rests on reading (b). The author's session ran from 00:43 to\n03:56 UTC, and the notebook took 1736 s at first and 2534 s at the end; in both\nof the reconciliation's full runs it finished without errors but took 66\nminutes, over the 60-minute limit, so the run marked it failed, while the new\n`earlier_findings.ipynb` passed in 319 s and 335 s.\n\nOne session is deposited under two mice (critical): the CSHL_015 and CSHL_013\nsessions of 2019-07-15 have the same rig start time to the microsecond and\nidentical trial tables (562 trials) apart from missing feedback times, and the\nneighbouring sessions show it is CSHL_015's. Sessions before 2019-06-11 are not\nin the dataset (major): 40 of its 178 mice start mid-training, and it holds\n6615 sessions against the 10,903 of the paper's session-end analysis and 178\nmice against the 206 that started training. The files carry no training status\n(major), so proficiency was recomputed from the trials, giving 113 and 79\nproficient mice of the paper's 176 where the paper counts 140 and 98. In 807\nfiles the wheel position data and its timestamps differ in length, 16 files\nhave no wheel series, and in the first five sessions of ibl_witten_07 the wheel\nmoves the opposite way to the recorded choice on every trial but at most one\n(major). stimOn_times is missing on 243636 of the 4162616 trials of the paper's\nmice (5.9%), from 0.4% in Lab 7 to 14.7% in Lab 2, and 1554 trials in 229\nsessions have a response before the stimulus onset. session_start_time holds\neach rig's local clock labelled +00:00; probabilityLeft varies from 0 to 1 in\nall 3502 basic-task sessions, which have no blocks; nine sessions have trial\nstop times of 4.1e11 to 1.3e13 s and six have no end_time; in 16 sessions the\nrig's end-status trial lies beyond the last trial; ZM_1367's session of\n2019-06-11 uses contrasts of 4% and 8%; and the metadata do not say which of\nthe 178 mice are the paper's, with SWC_029 and SWC_030 outside its project by\ntheir subject records. One question is put to the paper's authors: the\nfeatures, labels, accuracy measure and cross-validation of the slow-learner\ndecoder.\n\nThe author's points on the protocol: the claims file of a blind repeat carries\nthe earlier author's link claim and answers; a `too_large` estimate must come\nfrom the notebook though the computation is not to be run, so a few subsamples\nwere timed and extrapolated; five seeds multiply the cost of heavy random\nanalyses, with no rule for checking seed sensitivity on a reduced run; \"count\neach recording once\" does not say which copy to keep when the subject is\nunknown; `measured` is defined only for readings that match; `assumed` covers\nmethod choices, not a selection forced by missing data; many criteria define\nonly reproduced, so the protocol's general definitions decided between partial\nand not reproduced; and the entry's README is part of the run hash, so editing\nit after a run forces another run of about 30 minutes.\n"
}
```

```
File created successfully at: docs/pilot-notes/ibl-2021-02.md (file state is current in your context — no need to Read it back)
```

**Agent calls Write**

```json
{
 "file_path": "summaries/ibl-2021-02.md",
 "content": "The paper's central result holds up in this data: once proficient, mice in the different laboratories show no lab differences in performance, psychometric threshold and bias, or the bias shift with block priors, and classifiers cannot tell the laboratories apart. The learning-phase results hold only in part: the proportion of mice that learn and the mean training times match, but the lab difference in days to proficiency did not reproduce, most likely because the dataset lacks the sessions before mid-2019, leaving 82 mice with a full training history against the paper's 140 proficient mice. The model of choice history reproduces, though in a supplementary test its visual weights differ across labs. Whether early sessions predict slow learners could not be tested, as the paper does not describe its decoder.\n"
}
```

```
File created successfully at: summaries/ibl-2021-02.md (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd  sed -i 's/lacks the sessions before mid-2019,/lacks the earliest training sessions,/' summaries/ibl-2021-02.md; wc -w summaries/ibl-2021-02.md; grep -c '—\|rather' summaries/ibl-2021-02.md docs/pilot-notes/ibl-2021-02.md; git status --short
```

```
129 summaries/ibl-2021-02.md
summaries/ibl-2021-02.md:0
docs/pilot-notes/ibl-2021-02.md:0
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
?? docs/pilot-notes/ibl-2021-02.md
?? scripts
?? summaries/ibl-2021-02.md
```

**Agent calls Write**

```json
{
 "file_path": "summaries/ibl-2021-02.md",
 "content": "The paper's central result holds up in this data: proficient mice show no lab differences in performance, psychometric threshold and bias, or the bias shift with block priors, and classifiers cannot tell the laboratories apart. The learning results hold in part: the proportion of mice that learn and mean training times match, but the lab difference in days to proficiency did not reproduce, most likely because the dataset lacks the earliest training sessions, leaving 82 mice with a full training history against the paper's 140. The choice-history model reproduces, though in a supplementary test its visual weights differ across labs. Whether early sessions predict slow learners could not be tested, as the paper does not describe its decoder.\n"
}
```

```
The file summaries/ibl-2021-02.md has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
wc -w summaries/ibl-2021-02.md
```

```
118 summaries/ibl-2021-02.md
```

**Agent**

I wrote both files and committed nothing. The notes are in `docs/pilot-notes/ibl-2021-02.md` and the summary is in `summaries/ibl-2021-02.md` (118 words). Two things you should know:

- **Overrun:** the reconciliation's full runs of `ibl_2021.ipynb` took 66 minutes, over the 60-minute limit, so the run marked the notebook failed. The notes say so.
- **Other files:** `git status` lists some untracked files (dotfiles, `.idea`, `.vscode`, `scripts`) that I did not create, so I left them alone.

# ibl-2021, International Brain Laboratory et al. 2021 (second attempt)

Twenty-one claims reproduced on the dataset, nine partially, seven not reproduced and one blocked, `early-sessions-predict-slow-learners`, as `methods_underspecified`; the link claim `lab-link`, which the first attempt's author added, is counted apart and reproduced. One outcome, `fig3de-threshold-bias-basic`, rests on an assumption, that only the complete-history mice are used: with all 92 mice its threshold s.d. is 4.28, outside tolerance. The attempt was made blind to ibl-2021-01; its author saw only the claims file, which names that attempt and its answers but none of its results. The first verification round agreed with 33 of the 39 outcomes; the author took its outcomes for `fig2g-days-differ-across-labs`, `fig2bc-threshold-bias-iqr` and `fig3s2a-trial-duration` (not reproduced) and `early-sessions-predict-slow-learners` (blocked), ran `fig3s3-other-classifiers`, which round 1 found testable in part, on fewer subsamples and moved it from blocked as too large to reproduced, and kept `fig3s1bc-choice-consistency-full` as partially reproduced where round 1 gave not reproduced. Round 2 agreed with every outcome but `fig2s2-variability-decreases`, which the author had moved to partially reproduced after taking the code's day count and filter and which round 2 gave as reproduced on the criterion's days 14 and 39; the author proposed that change, and a third round, reviewing that claim alone, agreed. The match is fragile, with 12 mice left at day 39 and the day-14 s.d. 0.11 above its bound. It pins version 0.211209.1413. The paper, The International Brain Laboratory, "Standardized and reproducible measurement of decision-making in mice" (eLife 10:e63711), trains mice in seven laboratories on a basic and a full visual decision task and reports that the laboratories differ in how fast mice learn but not in performance, psychometric parameters or use of block priors at proficiency, so that classifiers cannot tell them apart. Every claim was tested but the Random Forest prediction of slow learners, whose code is not in the paper's repository and whose readings disagree (bottom-quartile recall 0.524 under one, 0.190 to 0.429 under the others). The training claims rest on the 136 mice whose history starts at the first training stage, 82 of them reaching basic proficiency: the proportion proficient by day 40 (0.758) and the mean training times match, but the lab difference in days to proficiency gives p = 0.05013 against p < 0.001, and the Figure 2 threshold and bias ranges fail. The lab comparisons at proficiency, the Naive Bayes classifiers (accuracy 0.144 against a null mean of 0.106 in the basic task), the time-zone positive control, the block effects of Figure 4 and the GLM weights and accuracy of Figure 5 reproduce, the lapse and bias-shift p values only as far as 61 mice allow; the first full-task sessions differ across labs in three of seven tests, and the visual GLM weights in 6 of 19. A blind reconciliation with ibl-2021-01 found all ten of its findings on the files still present (its finding on the paper's text not checked) and traced the six outcomes that differ to choices of data, reading or label, not to a rule; it also found that the `fig5cf-glm-weights` test of rising visual weights leaves out the 50% weight, so the outcome rests on reading (b). The author's session ran from 00:43 to 03:56 UTC, and the notebook took 1736 s at first and 2534 s at the end; in both of the reconciliation's full runs it finished without errors but took 66 minutes, over the 60-minute limit, so the run marked it failed, while the new `earlier_findings.ipynb` passed in 319 s and 335 s.

One session is deposited under two mice (critical): the CSHL_015 and CSHL_013 sessions of 2019-07-15 have the same rig start time to the microsecond and identical trial tables (562 trials) apart from missing feedback times, and the neighbouring sessions show it is CSHL_015's. Sessions before 2019-06-11 are not in the dataset (major): 40 of its 178 mice start mid-training, and it holds 6615 sessions against the 10,903 of the paper's session-end analysis and 178 mice against the 206 that started training. The files carry no training status (major), so proficiency was recomputed from the trials, giving 113 and 79 proficient mice of the paper's 176 where the paper counts 140 and 98. In 807 files the wheel position data and its timestamps differ in length, 16 files have no wheel series, and in the first five sessions of ibl_witten_07 the wheel moves the opposite way to the recorded choice on every trial but at most one (major). stimOn_times is missing on 243636 of the 4162616 trials of the paper's mice (5.9%), from 0.4% in Lab 7 to 14.7% in Lab 2, and 1554 trials in 229 sessions have a response before the stimulus onset. session_start_time holds each rig's local clock labelled +00:00; probabilityLeft varies from 0 to 1 in all 3502 basic-task sessions, which have no blocks; nine sessions have trial stop times of 4.1e11 to 1.3e13 s and six have no end_time; in 16 sessions the rig's end-status trial lies beyond the last trial; ZM_1367's session of 2019-06-11 uses contrasts of 4% and 8%; and the metadata do not say which of the 178 mice are the paper's, with SWC_029 and SWC_030 outside its project by their subject records. One question is put to the paper's authors: the features, labels, accuracy measure and cross-validation of the slow-learner decoder.

The author's points on the protocol: the claims file of a blind repeat carries the earlier author's link claim and answers; a `too_large` estimate must come from the notebook though the computation is not to be run, so a few subsamples were timed and extrapolated; five seeds multiply the cost of heavy random analyses, with no rule for checking seed sensitivity on a reduced run; "count each recording once" does not say which copy to keep when the subject is unknown; `measured` is defined only for readings that match; `assumed` covers method choices, not a selection forced by missing data; many criteria define only reproduced, so the protocol's general definitions decided between partial and not reproduced; and the entry's README is part of the run hash, so editing it after a run forces another run of about 30 minutes.

---

The paper's central result holds up in this data: proficient mice show no lab differences in performance, psychometric threshold and bias, or the bias shift with block priors, and classifiers cannot tell the laboratories apart. The learning results hold in part: the proportion of mice that learn and mean training times match, but the lab difference in days to proficiency did not reproduce, most likely because the dataset lacks the earliest training sessions, leaving 82 mice with a full training history against the paper's 140. The choice-history model reproduces, though in a supplementary test its visual weights differ across labs. Whether early sessions predict slow learners could not be tested, as the paper does not describe its decoder.

## End of run

16 turns, 2 minutes, $1.22 at API prices, result: success.
