# taswell-2018 · recorder · run 51755262845

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5 | while read f; do echo "=== $f"; cat "$f"; done; echo; python tools/readme_row.py taswell-2018; ls transcripts/taswell-2018 summaries | head -80; head -5 docs/pilot-notes/knierim-2000-02.md; wc attempts/taswell-2018-01.yaml claims/taswell-2018.yaml transcripts/taswell-2018/*report.md; python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
def w(x):
    if isinstance(x,dict):
        if any('002098' in str(v) for v in x.values() if not isinstance(v,(dict,list))): print(json.dumps(x,indent=1)); return
        for k,v in x.items():
            if '002098' in k: print(json.dumps(v,indent=1))
            else: w(v)
    elif isinstance(x,list):
        for v in x: w(v)
w(d)
E
```

**Agent calls Bash**

```bash
cat claims/taswell-2018.yaml
```

```
<persisted-output>
Output too large (39.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e0a00520-c395-4f70-adb5-0256498be3a5/tool-results/b7kssoq6h.txt

Preview (first 2KB):
=== docs/pilot-notes/adams-2017-01.md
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
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/taswell-2018-01.yaml
```

**Agent calls Bash**

```bash
for f in transcripts/taswell-2018/*report.md; do echo "=== $f"; cat "$f"; done
```

```
<persisted-output>
Output too large (104.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e0a00520-c395-4f70-adb5-0256498be3a5/tool-results/btmck214w.txt

Preview (first 2KB):
# Claims for Taswell, Costa, Murray & Averbeck (2018), PNAS 115(52):E12398-E12406, on DANDI:002098.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-25,
# protocol as stated in docs/protocol.md (pilot-20). The writer did not look at the dandiset's data
# or files; only its title and description on the archive were read.
#
# Text read: the version of record, full text with Methods, and its one supplement (SI Appendix,
# Figures S1 to S6; the results for the familiar blocks are printed under Figures S1 to S4). The
# figures were seen in the PDFs. The paper links no code and names no data deposit, so every method
# below comes from the Methods, Results, legends or supplement.
#
# Data the paper used. Seven rhesus macaques (six male, one female): three males with bilateral
# excitotoxic (quinolinic acid) lesions of the ventral striatum (VS group), four unoperated
# controls (three male, one female). One male control did not complete task 4, which has three
# controls. Two-armed bandit with tokens: fixation 500 ms, two images left and right, choice by
# saccade and 500 ms hold, tokens added or removed (never below zero), cash-out for juice every
# four to seven trials. Four tasks in a fixed order:
[... 10 more lines not kept]
```

```
Exit code 1
bwrap: Can't get type of source .git/config.worktree.lock: No such file or directory
```

```
<persisted-output>
Output too large (50.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e0a00520-c395-4f70-adb5-0256498be3a5/tool-results/bn1t71ift.txt

Preview (first 2KB):
=== transcripts/taswell-2018/author-report.md
The attempt on taswell-2018 is finished: all 53 claims were tested and none is blocked. 31 are reproduced, 12 partially reproduced and 10 not reproduced. The entry passes its checks, the notebook ran cleanly from a fresh environment, and the handover is built. Nothing is committed or pushed.

The paper's central result, an overall impairment after ventral striatum (VS) lesions in tasks 3 and 4, was not reproduced. With the animal as the unit, the group effect has p = 0.71 in task 3 and 0.50 in task 4. It appears only when sessions stand in for animals (p = 0.046 and 0.0008). A failure to reproduce here may be a failure of this attempt, not of the paper.

## 1. Outcomes

"(A)" marks the 13 outcomes that rest on an assumption about a method the paper leaves open.

| Claim | Outcome |
|---|---|
| fig2-condition-effect | Reproduced |
| fig2-best-conditions | Reproduced |
| fig2-no-group-difference | Reproduced |
| fig2-loss-loss-learning | Partial |
| fig3-condition-effect | Reproduced |
[... 23 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e0a00520-c395-4f70-adb5-0256498be3a5/tool-results/b7kssoq6h.txt"
}
```

```
1	=== docs/pilot-notes/adams-2017-01.md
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
[... 622 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e0a00520-c395-4f70-adb5-0256498be3a5/tool-results/bn1t71ift.txt"
}
```

```
1	=== transcripts/taswell-2018/author-report.md
2	The attempt on taswell-2018 is finished: all 53 claims were tested and none is blocked. 31 are reproduced, 12 partially reproduced and 10 not reproduced. The entry passes its checks, the notebook ran cleanly from a fresh environment, and the handover is built. Nothing is committed or pushed.
3	
4	The paper's central result, an overall impairment after ventral striatum (VS) lesions in tasks 3 and 4, was not reproduced. With the animal as the unit, the group effect has p = 0.71 in task 3 and 0.50 in task 4. It appears only when sessions stand in for animals (p = 0.046 and 0.0008). A failure to reproduce here may be a failure of this attempt, not of the paper.
5	
6	## 1. Outcomes
7	
8	"(A)" marks the 13 outcomes that rest on an assumption about a method the paper leaves open.
9	
10	| Claim | Outcome |
11	|---|---|
12	| fig2-condition-effect | Reproduced |
13	| fig2-best-conditions | Reproduced |
14	| fig2-no-group-difference | Reproduced |
15	| fig2-loss-loss-learning | Partial |
16	| fig3-condition-effect | Reproduced |
17	| fig3-no-group-difference | Reproduced |
18	| fig3-2v1-no-group-difference | Reproduced |
19	| fig3-loss-loss-learning | Reproduced |
20	| fig3-null-vs-minus1-learning | Partial (A) |
[... 536 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/taswell-2018-01.yaml"
}
```

```
1	schema_version: 3
2	id: taswell-2018-01
3	datasets:
4	  - archive: dandi
5	    id: "002098"
6	    version: 0.261126.1721
7	    doi: 10.48324/dandi.002098/0.261126.1721
8	    relation: primary
9	paper: doi:10.1073/pnas.1809833115
10	date: 2026-12-25
11	entry: taswell-2018
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 1743 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/taswell-2018.yaml"
}
```

```
1	# Claims for Taswell, Costa, Murray & Averbeck (2018), PNAS 115(52):E12398-E12406, on DANDI:002098.
2	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-25,
3	# protocol as stated in docs/protocol.md (pilot-20). The writer did not look at the dandiset's data
4	# or files; only its title and description on the archive were read.
5	#
6	# Text read: the version of record, full text with Methods, and its one supplement (SI Appendix,
7	# Figures S1 to S6; the results for the familiar blocks are printed under Figures S1 to S4). The
8	# figures were seen in the PDFs. The paper links no code and names no data deposit, so every method
9	# below comes from the Methods, Results, legends or supplement.
10	#
11	# Data the paper used. Seven rhesus macaques (six male, one female): three males with bilateral
12	# excitotoxic (quinolinic acid) lesions of the ventral striatum (VS group), four unoperated
13	# controls (three male, one female). One male control did not complete task 4, which has three
14	# controls. Two-armed bandit with tokens: fixation 500 ms, two images left and right, choice by
15	# saccade and 500 ms hold, tokens added or removed (never below zero), cash-out for juice every
16	# four to seven trials. Four tasks in a fixed order:
17	#   Task 1 (TkD) cues +2, +1, -1, -2, deterministic; 6 conditions (cue pairs); novel blocks of 108
18	#     trials (18 per condition), familiar blocks of 36 (6 per condition).
19	#   Task 2 (TkN in Methods, NtK in Fig. 1) cues +2, +1, 0, -1, -2, deterministic; 10 conditions;
20	#     novel and familiar blocks of 120 trials (12 per condition).
[... 1650 more lines not kept]
```

**Agent calls Bash**

```bash
cat summaries/README.md; for f in alonso-2020-01 adams-2017-01 allen-2026-01; do echo "== $f"; cat summaries/$f.md; done
```

```
# Attempt summaries

One file per attempt, `summaries/<attempt id>.md`: a paragraph of at most five sentences, written by the recorder (docs/agents/recorder.md, step 2) and shown at the top of the dataset's page.
== alonso-2020-01
In simulations of the deposited models, the paper's central result held in part: frequency rose with temperature as stated and 36 of 38 models stayed triphasic, but duty cycles and phases did not stay approximately constant in example models. The shift from A to KCa current at burst end, hysteresis on temperature ramps and a model's need for KCa only at high temperature reproduced. The reorganized currentscapes, the high-temperature crash with PD silenced, and quiescence at both temperatures after removing H did not, in tests resting on a spike threshold and burst bounds the paper does not give. Slow time scales in crashed networks could not be tested, as three of their five models are not in the deposit.
== adams-2017-01
The paper's main finding, near-perfect detection of early Parkinson's disease from keystroke timing, did not hold up in this data. On the 53 Tappy participants the classifier was at chance with pre-processing kept inside the cross-validation folds, and its best accuracy, 83%, came only when test participants entered the fitting; the paper does not say how it evaluated the model. On the neuroQWERTY test set no reading came near the reported AUC of 0.97, though the paper's subset could not be formed without medication records. The cohort counts reproduced, and the tests on predicted probabilities matched only because they group participants by those predictions. Minor claims on latency features, LDA, weighting and short typing samples did not reproduce.
== allen-2026-01
The paper's main physiological and behavioural findings on squid reared under ocean acidification hold up in this data: chronic exposure raises metabolic rate and blood PCO2 and bicarbonate and lowers ammonia excretion, acutely exposed squid stay high in the
[... 1 more lines not kept]
```

**Agent calls Write**

```json
{
 "file_path": "docs/pilot-notes/taswell-2018-01.md",
 "content": "# taswell-2018, Taswell et al. 2018\n\nThirty claims reproduced on the dataset, 12 partially, 10 not reproduced and\none, `inverse-temperature-by-task-not-group`, blocked as\n`methods_underspecified`. Twelve outcomes rest on an assumption, among them\nthat the learning correlation is taken on each animal's accuracy averaged over\nsessions, that a model's performance is its fitted choice probability, and\nthat the pairwise comparisons use the six conditions of Figure 7. The first\nverification round agreed with 51 of the 53 outcomes and gave\n`fig3-null-vs-minus1-learning` as reproduced and `figs5-other-fits-unbiased` as\npartially reproduced where the record had partially reproduced and not\nreproduced; the author kept both, as the verifier, without a copy of the\nprotocol, had taken the best outcome among the open readings. The second round\nagreed with all 53 and called the upper bound of 50 on the inverse temperature\narbitrary; the author repeated that test with eleven bounds and proposed to\nblock the claim, and a third round reviewed that one claim and agreed. It pins\nversion 0.261126.1721, the only published version. The paper, Taswell, Costa,\nMurray and Averbeck, \"Ventral striatum's role in learning from gains and\nlosses\" (PNAS 115(52):E12398-E12406), has three monkeys with ventral striatum\n(VS) lesions and four controls choose between images that add or remove tokens\nin four tasks, and reports no group difference in the two deterministic tasks\n1 and 2, an impairment of the VS group with stochastic outcomes (task 3) and\nwith a large loss (task 4), driven by choices between two gains, lower learning\nrates for the gain cues in the VS group, and a model with one learning rate per\ncue (CUE) that fits better than one with a rate per valence (VALENCE). The\nclaims were written from the version of record and its supplement; the paper\nlinks no code. All 53 claims could be tested, the blocked one with an outcome\nthat turns on the bound: in the reading that decides it, it is reproduced for\nbounds of 30 to 100, partially reproduced for 2 to 20 and not reproduced for\n200 to 1000. The central result is not reproduced: with the animal as the unit\nthe group effect has p = 0.71 in task 3 and 0.50 in task 4, and it appears only\nwhen sessions stand in for animals (p = 0.046 and 0.0008). The paper prints 70\nand 31 denominator degrees of freedom for these tests, where seven and six\nanimals give 5 and 4, and no set of random terms tried gives its printed\nvalues. The same error term leaves the group effects in the familiar blocks of\ntasks 2 to 4 unconfirmed, so those claims are partial. The condition effects,\nthe absence of a group difference in tasks 1 and 2 and the overprediction of\nthe VALENCE model in the 2 vs. 1 condition reproduce.\n`deficit-specific-to-gain-pairs` meets its criterion on weak support, as the\n2 vs. 1 deficit is not significant after correction in either task and task 2\nhas one of the same size (0.062). No single level of the learning correlation\ngives the paper's pattern for all six learning claims. The CUE model has the\nlower BIC in 56.8% of sessions, against the paper's 57%, but the preference is\nnot significant (p = 0.38), with 45.9% in controls and 71.3% in the VS group.\nThe learning rates do not differ between groups (p = 0.48), but those of the\ngain cues are a quarter to a half of the rates in Figure 6C and a parameter\nends at a bound in 123 of 528 sessions, so the failed learning-rate claims are\nweak evidence against the paper. Round 1 found that the criterion misreads the\nprinted degrees of freedom of Group, that the bars of Figure 7A and 7B are not\nthe measure the legend describes, and that the scale of the learning rates was\nnot mentioned; in reply other error terms, both learning readings and other\nfits were shown, and the author found and fixed a numerical error in the\npairwise comparisons that the report had not mentioned, with no verdict\nchanged. Round 2 found twelve sentences the outputs did not support, which were\ncorrected. Questions went to a reader in `questions/taswell-2018.yaml`, on the\nerror term of Group, the abort measure and the definition of an abort. The\nauthor's attempt ran from 01:08 to about 03:03 UTC, and the notebook ran in\n1,014 s at first and 1,099 s at the end. Three things failed along the way and\nwere fixed: the first model optimizer stopped at poor solutions in many\nsessions, an early version of the session-based group test was wrong, and the\nfirst attempt record was not valid YAML.\n\nAll seven findings about the data are minor. Novel and familiar blocks are not\nlabelled, and the image names are reused in every session; accuracy on the\nfirst presentation of a pair, 0.83 to 0.94 for image sets 10 to 12 and 0.49 to\n0.61 for sets 1 to 9, shows which are familiar. The recorded hold time is 315 to\n420 ms in 40 sessions of the control Sparkles, all of this animal's sessions in\ntasks 1 and 2, where the paper gives 500 ms, and leaving them out changes the\ngroup pattern of three task 2 learning claims. In 50 of 528 sessions, most of\nthem Sparkles', the gaze trace leaves fixation only after the marker of image\nacquisition on more than 5% of completed trials, and the cause could not be\nestablished. Some image sets come twice in a session with nothing marking them\n(47 novel blocks in 41 sessions of task 1, 6 blocks in task 2 and 15 in task\n3). Most sessions hold fewer than the nine novel and three familiar blocks the\npaper describes: all twelve are complete in 55 of 146 sessions of task 1, 18 of\n133 of task 2, 18 of 146 of task 3 and 0 of 103 of task 4. Tokens are cashed out\nafter four to six completed trials, where the paper says four to seven, and the\nsex and age of the animals are recorded as unknown. In the paper, the bars of\nFigure 7A and 7B match each condition's share of a session's aborted trials,\nwhile the legend describes the fraction of trials aborted; a share has a task\neffect by construction, which may explain the printed F(3,23) = 4,653, and\n`fig7-loss-loss-aborts-familiar-higher` changes outcome with the measure in one\nreading. Nine questions are put to the paper's authors: which measure of aborts\nentered the tests, how the denominators for Group arise, the level of the\nlearning correlation, the optimizer, bounds and starting points of the fits\nwith the fitted inverse temperatures, whether model performance was fitted or\nsimulated and arcsine transformed, how reaction time was defined and which\ninteractions with Monkey were random, which conditions entered the pairwise\ncomparisons, whether the 17.5% of zero-token choices in task 2 includes the\nnull cue (17.21% with it, 10.71% without), and whether the test under Figure S3\nis against chance or a correlation with trial.\n\nThe author's points on the protocol: one rule calls a claim reproduced if any\nreading matches and another asks for the outcome all readings give; all\nreadings must be run, so the author sees the results before adopting one; the\nclaims file says the printed degrees of freedom support reading (a), which does\nnot reproduce them exactly, least of all for Group; it does not say whether an\noptimizer or a bound counts as a reading; it is unclear whether fetching a\nwhole file into memory counts as streaming; five seeds multiply the run time of\nmodel fits, which took the notebook past the ten-minute target; no kind of\nfinding fits files that differ from the paper's description, and `other` was\nused; dependence is covered for a blocked claim but not for one that was not\nreproduced; `docs/design.md` describes a layout that differs from the actual\none; and the example record follows pilot-5 and lacks the current findings\nfields, so the author departed from the instructions and read part of\n`attempts/alvarez-estevez-2022-01.yaml` for the format.\n"
}
```

```
File created successfully at: docs/pilot-notes/taswell-2018-01.md (file state is current in your context — no need to Read it back)
```

**Agent calls Write**

```json
{
 "file_path": "summaries/taswell-2018-01.md",
 "content": "The paper's central finding, that monkeys with ventral striatum lesions learn worse when outcomes are stochastic or a loss is large, did not reproduce in this data. The group difference is not significant when animals are the unit of analysis (p = 0.71 and 0.50), and the paper does not explain the error term behind its own test. The lower learning rates for gain cues after lesions also did not reproduce, but the paper does not give its fitting settings and the rates found here are smaller than its own. The absence of a lesion effect in the two deterministic tasks held up, as did learning to choose the smaller of two losses across all animals. The preference for a model with a separate learning rate per cue was not significant.\n"
}
```

```
File created successfully at: summaries/taswell-2018-01.md (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
wc -w summaries/taswell-2018-01.md; grep -nE '—|–|\brather\b|\*\*' summaries/taswell-2018-01.md docs/pilot-notes/taswell-2018-01.md; awk 'length>80' docs/pilot-notes/taswell-2018-01.md; git status --short; tail -n 30 questions/taswell-2018.yaml | cut -c1-160
```

```
131 summaries/taswell-2018-01.md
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
?? docs/pilot-notes/taswell-2018-01.md
?? scripts
?? summaries/taswell-2018-01.md
      7B, S6A and S6B reads "Errors per condition", and the ten bars of each group in Figure S6A
      add up to about 1, as shares do. Results, Aborted Trials and Reaction Times, paragraph 1 -
      "The number of aborted trials was also larger in the familiar than novel tasks in the -1
      vs. -2 condition [Novel vs. Familiar, F(1,5) = 8.95, P = 0.031]", and for task "F(3,23) =
      4,653.0".
  why: >-
[... 24 more lines not kept]
```

**Agent**

The summary is over the limit, so I'm trimming it.

**Agent calls Bash**

```bash
cat > summaries/taswell-2018-01.md <<'E'
The paper's central finding, that monkeys with ventral striatum lesions choose worse when outcomes are stochastic or a loss is large, did not reproduce in this data. With animals as the unit of analysis the group difference is not significant (p = 0.71 and 0.50), and the paper does not explain the error term of its own test. The lower learning rates for gain cues after lesions did not reproduce either, but the paper does not give its fitting settings. The absence of a lesion effect in the two deterministic tasks held up, as did learning to choose the smaller of two losses across all animals. The preference for a model with a separate learning rate per cue was not significant.
E
wc -w summaries/taswell-2018-01.md; cat docs/pilot-notes/taswell-2018-01.md
```

```
121 summaries/taswell-2018-01.md
# taswell-2018, Taswell et al. 2018

Thirty claims reproduced on the dataset, 12 partially, 10 not reproduced and
one, `inverse-temperature-by-task-not-group`, blocked as
`methods_underspecified`. Twelve outcomes rest on an assumption, among them
that the learning correlation is taken on each animal's accuracy averaged over
sessions, that a model's performance is its fitted choice probability, and
that the pairwise comparisons use the six conditions of Figure 7. The first
verification round agreed with 51 of the 53 outcomes and gave
`fig3-null-vs-minus1-learning` as reproduced and `figs5-other-fits-unbiased` as
partially reproduced where the record had partially reproduced and not
reproduced; the author kept both, as the verifier, without a copy of the
protocol, had taken the best outcome among the open readings. The second round
agreed with all 53 and called the upper bound of 50 on the inverse temperature
arbitrary; the author repeated that test with eleven bounds and proposed to
block the claim, and a third round reviewed that one claim and agreed. It pins
version 0.261126.1721, the only published version. The paper, Taswell, Costa,
Murray and Averbeck, "Ventral striatum's role in learning from gains and
losses" (PNAS 115(52):E12398-E12406), has three monkeys with ventral striatum
[... 87 more lines not kept]
```

**Agent calls Bash**

```bash
sed -i 's/The preference for a model with a separate learning rate per cue was not significant\./The preference for a model with one learning rate per cue was not significant./; s/ did not reproduce either, but the paper does not give its fitting settings/ did not reproduce either, but the paper omits its fitting settings/; s/ of its own test/ of its test/' summaries/taswell-2018-01.md; wc -w summaries/taswell-2018-01.md; cat summaries/taswell-2018-01.md; git status --short docs summaries attempts claims entries
```

```
117 summaries/taswell-2018-01.md
The paper's central finding, that monkeys with ventral striatum lesions choose worse when outcomes are stochastic or a loss is large, did not reproduce in this data. With animals as the unit of analysis the group difference is not significant (p = 0.71 and 0.50), and the paper does not explain the error term of its test. The lower learning rates for gain cues after lesions did not reproduce either, but the paper omits its fitting settings. The absence of a lesion effect in the two deterministic tasks held up, as did learning to choose the smaller of two losses across all animals. The preference for a model with one learning rate per cue was not significant.
?? docs/pilot-notes/taswell-2018-01.md
?? summaries/taswell-2018-01.md
[This command modified 1 file you've previously read: summaries/taswell-2018-01.md. Call Read before editing.]
```

**Agent**

# taswell-2018, Taswell et al. 2018

Thirty claims reproduced on the dataset, 12 partially, 10 not reproduced and
one, `inverse-temperature-by-task-not-group`, blocked as
`methods_underspecified`. Twelve outcomes rest on an assumption, among them
that the learning correlation is taken on each animal's accuracy averaged over
sessions, that a model's performance is its fitted choice probability, and
that the pairwise comparisons use the six conditions of Figure 7. The first
verification round agreed with 51 of the 53 outcomes and gave
`fig3-null-vs-minus1-learning` as reproduced and `figs5-other-fits-unbiased` as
partially reproduced where the record had partially reproduced and not
reproduced; the author kept both, as the verifier, without a copy of the
protocol, had taken the best outcome among the open readings. The second round
agreed with all 53 and called the upper bound of 50 on the inverse temperature
arbitrary; the author repeated that test with eleven bounds and proposed to
block the claim, and a third round reviewed that one claim and agreed. It pins
version 0.261126.1721, the only published version. The paper, Taswell, Costa,
Murray and Averbeck, "Ventral striatum's role in learning from gains and
losses" (PNAS 115(52):E12398-E12406), has three monkeys with ventral striatum
(VS) lesions and four controls choose between images that add or remove tokens
in four tasks, and reports no group difference in the two deterministic tasks
1 and 2, an impairment of the VS group with stochastic outcomes (task 3) and
with a large loss (task 4), driven by choices between two gains, lower learning
rates for the gain cues in the VS group, and a model with one learning rate per
cue (CUE) that fits better than one with a rate per valence (VALENCE). The
claims were written from the version of record and its supplement; the paper
links no code. All 53 claims could be tested, the blocked one with an outcome
that turns on the bound: in the reading that decides it, it is reproduced for
bounds of 30 to 100, partially reproduced for 2 to 20 and not reproduced for
200 to 1000. The central result is not reproduced: with the animal as the unit
the group effect has p = 0.71 in task 3 and 0.50 in task 4, and it appears only
when sessions stand in for animals (p = 0.046 and 0.0008). The paper prints 70
and 31 denominator degrees of freedom for these tests, where seven and six
animals give 5 and 4, and no set of random terms tried gives its printed
values. The same error term leaves the group effects in the familiar blocks of
tasks 2 to 4 unconfirmed, so those claims are partial. The condition effects,
the absence of a group difference in tasks 1 and 2 and the overprediction of
the VALENCE model in the 2 vs. 1 condition reproduce.
`deficit-specific-to-gain-pairs` meets its criterion on weak support, as the
2 vs. 1 deficit is not significant after correction in either task and task 2
has one of the same size (0.062). No single level of the learning correlation
gives the paper's pattern for all six learning claims. The CUE model has the
lower BIC in 56.8% of sessions, against the paper's 57%, but the preference is
not significant (p = 0.38), with 45.9% in controls and 71.3% in the VS group.
The learning rates do not differ between groups (p = 0.48), but those of the
gain cues are a quarter to a half of the rates in Figure 6C and a parameter
ends at a bound in 123 of 528 sessions, so the failed learning-rate claims are
weak evidence against the paper. Round 1 found that the criterion misreads the
printed degrees of freedom of Group, that the bars of Figure 7A and 7B are not
the measure the legend describes, and that the scale of the learning rates was
not mentioned; in reply other error terms, both learning readings and other
fits were shown, and the author found and fixed a numerical error in the
pairwise comparisons that the report had not mentioned, with no verdict
changed. Round 2 found twelve sentences the outputs did not support, which were
corrected. Questions went to a reader in `questions/taswell-2018.yaml`, on the
error term of Group, the abort measure and the definition of an abort. The
author's attempt ran from 01:08 to about 03:03 UTC, and the notebook ran in
1,014 s at first and 1,099 s at the end. Three things failed along the way and
were fixed: the first model optimizer stopped at poor solutions in many
sessions, an early version of the session-based group test was wrong, and the
first attempt record was not valid YAML.

All seven findings about the data are minor. Novel and familiar blocks are not
labelled, and the image names are reused in every session; accuracy on the
first presentation of a pair, 0.83 to 0.94 for image sets 10 to 12 and 0.49 to
0.61 for sets 1 to 9, shows which are familiar. The recorded hold time is 315 to
420 ms in 40 sessions of the control Sparkles, all of this animal's sessions in
tasks 1 and 2, where the paper gives 500 ms, and leaving them out changes the
group pattern of three task 2 learning claims. In 50 of 528 sessions, most of
them Sparkles', the gaze trace leaves fixation only after the marker of image
acquisition on more than 5% of completed trials, and the cause could not be
established. Some image sets come twice in a session with nothing marking them
(47 novel blocks in 41 sessions of task 1, 6 blocks in task 2 and 15 in task
3). Most sessions hold fewer than the nine novel and three familiar blocks the
paper describes: all twelve are complete in 55 of 146 sessions of task 1, 18 of
133 of task 2, 18 of 146 of task 3 and 0 of 103 of task 4. Tokens are cashed out
after four to six completed trials, where the paper says four to seven, and the
sex and age of the animals are recorded as unknown. In the paper, the bars of
Figure 7A and 7B match each condition's share of a session's aborted trials,
while the legend describes the fraction of trials aborted; a share has a task
effect by construction, which may explain the printed F(3,23) = 4,653, and
`fig7-loss-loss-aborts-familiar-higher` changes outcome with the measure in one
reading. Nine questions are put to the paper's authors: which measure of aborts
entered the tests, how the denominators for Group arise, the level of the
learning correlation, the optimizer, bounds and starting points of the fits
with the fitted inverse temperatures, whether model performance was fitted or
simulated and arcsine transformed, how reaction time was defined and which
interactions with Monkey were random, which conditions entered the pairwise
comparisons, whether the 17.5% of zero-token choices in task 2 includes the
null cue (17.21% with it, 10.71% without), and whether the test under Figure S3
is against chance or a correlation with trial.

The author's points on the protocol: one rule calls a claim reproduced if any
reading matches and another asks for the outcome all readings give; all
readings must be run, so the author sees the results before adopting one; the
claims file says the printed degrees of freedom support reading (a), which does
not reproduce them exactly, least of all for Group; it does not say whether an
optimizer or a bound counts as a reading; it is unclear whether fetching a
whole file into memory counts as streaming; five seeds multiply the run time of
model fits, which took the notebook past the ten-minute target; no kind of
finding fits files that differ from the paper's description, and `other` was
used; dependence is covered for a blocked claim but not for one that was not
reproduced; `docs/design.md` describes a layout that differs from the actual
one; and the example record follows pilot-5 and lacks the current findings
fields, so the author departed from the instructions and read part of
`attempts/alvarez-estevez-2022-01.yaml` for the format.

---

The paper's central finding, that monkeys with ventral striatum lesions choose worse when outcomes are stochastic or a loss is large, did not reproduce in this data. With animals as the unit of analysis the group difference is not significant (p = 0.71 and 0.50), and the paper does not explain the error term of its test. The lower learning rates for gain cues after lesions did not reproduce either, but the paper omits its fitting settings. The absence of a lesion effect in the two deterministic tasks held up, as did learning to choose the smaller of two losses across all animals. The preference for a model with one learning rate per cue was not significant.

## End of run

15 turns, 1 minutes, $1.55 at API prices, result: success.
