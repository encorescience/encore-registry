# wang-2020 · recorder · run 51874265878

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5) docs/pilot-notes/knierim-2000-02.md; do echo "=== $f"; cat $f; done; ls -la transcripts/wang-2020 summaries | head -60; python tools/readme_row.py wang-2020; wc -c attempts/wang-2020-01.yaml claims/wang-2020.yaml transcripts/wang-2020/*report.md
```

```
<persisted-output>
Output too large (43KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/fb38d4c3-73e3-477a-970c-c6fe020b8110/tool-results/bg4rr8rpe.txt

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
cat claims/wang-2020.yaml; python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
def w(o):
    if isinstance(o,dict):
        if '1c59zw3rs' in json.dumps({k:v for k,v in o.items() if not isinstance(v,(dict,list))}): print(json.dumps(o,indent=1)[:4000])
        for k,v in o.items():
            if '1c59zw3rs' in k: print(k,json.dumps(v,indent=1)[:4000])
            w(v)
    elif isinstance(o,list):
        for v in o: w(v)
w(d)
E
```

```
<persisted-output>
Output too large (71.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/fb38d4c3-73e3-477a-970c-c6fe020b8110/tool-results/bo4mf7yee.txt

Preview (first 2KB):
# Claims for Wang, Liu & Yao (2020), "Control of adaptive action selection by secondary motor
# cortex during flexible visual categorization", eLife, doi:10.7554/elife.54474, on
# DRYAD:1c59zw3rs.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-25, protocol pilot-20 as stated in docs/protocol.md, reader role.
#
# Text read: the version of record in PubMed Central (PMC7343391, JATS XML flattened), with
# Results, Methods, and the legends of all figures and figure supplements. No PDF was supplied,
# so no figure was seen. The source data files (Figure 1 source data 1 to Figure 6 source data
# 1), which hold the "complete statistics", are named in the text but not supplied. Claims rest
# on the text and legends; a p-value printed only there or as an asterisk whose comparison the
# text does not name is not recorded.
#
# Code: the paper links none. It names psignifit (Wichmann and Hill 2001), Matlab 2017b fmincon
# with the sqp option, fitcsvm, and GraphPad Prism. Every method below is from the text.
#
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/wang-2020-01.yaml
```

**Agent calls Bash**

```bash
for f in transcripts/wang-2020/*report.md; do echo "=== $f"; cat $f; done
```

```
<persisted-output>
Output too large (113.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/fb38d4c3-73e3-477a-970c-c6fe020b8110/tool-results/bw7kl2lqz.txt

Preview (first 2KB):
schema_version: 3
id: wang-2020-01
datasets:
- archive: dryad
  id: 1c59zw3rs
  version: '74099'
  doi: 10.5061/dryad.1c59zw3rs
  relation: primary
paper: doi:10.7554/elife.54474
date: 2026-12-25
entry: wang-2020
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 39 more lines not kept]
```

```
<persisted-output>
Output too large (38.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/fb38d4c3-73e3-477a-970c-c6fe020b8110/tool-results/bb9n5ebdo.txt

Preview (first 2KB):
=== transcripts/wang-2020/author-report.md
I tested 57 of the 61 claims. 43 are reproduced, 9 partially reproduced, 5 not reproduced and 4 blocked. The final run from a clean environment passed, `tools/entry.py check` reports 0 errors, and the handover is built. Nothing is committed.

## 1. Outcomes

A = rests on an assumption about an open method. S = the five seeds do not all give the same outcome.

| Claim | Outcome | |
|---|---|---|
| fig1e, fig1f, fig1g, fig1h, fig1j | reproduced | |
| fig2bc (gamma1, alpha1, alpha2, gamma2, beta; 5 claims) | reproduced | |
| fig3a, fig3b, fig3f, fig3ij, fig3s1ef, fig3s3 | reproduced | |
| fig3s2b-simulated-reversal | reproduced | A |
| fig3s7-history-bias-switching | reproduced | A |
| fig3k-gamma2-predicts-reversal (r = -0.722, paper -0.71) | reproduced | A |
| fig3ab-model4-beats-full (p = 0.49 and 0.77, paper 0.037 and 0.02) | **not reproduced** | |
[... 17 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/fb38d4c3-73e3-477a-970c-c6fe020b8110/tool-results/bg4rr8rpe.txt",
 "allow_large": true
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
[... 602 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/fb38d4c3-73e3-477a-970c-c6fe020b8110/tool-results/bb9n5ebdo.txt",
 "allow_large": true
}
```

```
1	=== transcripts/wang-2020/author-report.md
2	I tested 57 of the 61 claims. 43 are reproduced, 9 partially reproduced, 5 not reproduced and 4 blocked. The final run from a clean environment passed, `tools/entry.py check` reports 0 errors, and the handover is built. Nothing is committed.
3	
4	## 1. Outcomes
5	
6	A = rests on an assumption about an open method. S = the five seeds do not all give the same outcome.
7	
8	| Claim | Outcome | |
9	|---|---|---|
10	| fig1e, fig1f, fig1g, fig1h, fig1j | reproduced | |
11	| fig2bc (gamma1, alpha1, alpha2, gamma2, beta; 5 claims) | reproduced | |
12	| fig3a, fig3b, fig3f, fig3ij, fig3s1ef, fig3s3 | reproduced | |
13	| fig3s2b-simulated-reversal | reproduced | A |
14	| fig3s7-history-bias-switching | reproduced | A |
15	| fig3k-gamma2-predicts-reversal (r = -0.722, paper -0.71) | reproduced | A |
16	| fig3ab-model4-beats-full (p = 0.49 and 0.77, paper 0.037 and 0.02) | **not reproduced** | |
17	| fig3e-rl-equal-stable (p = 0.002 or 0.037, paper 0.32) | **not reproduced** | |
18	| fig3gh-model4-best-most-mice | **not reproduced** | S |
19	| fig3s1g-model4-wins-all-trials | **not reproduced** | |
20	| fig3s2d-simulated-boundary (3 of 4 comparisons agree) | partial | A, S |
[... 399 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/fb38d4c3-73e3-477a-970c-c6fe020b8110/tool-results/bo4mf7yee.txt",
 "allow_large": true
}
```

**Agent calls Read**

```json
{
 "file_path": "attempts/wang-2020-01.yaml",
 "allow_large": true
}
```

```
1	# Claims for Wang, Liu & Yao (2020), "Control of adaptive action selection by secondary motor
2	# cortex during flexible visual categorization", eLife, doi:10.7554/elife.54474, on
3	# DRYAD:1c59zw3rs.
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
5	# 2026-12-25, protocol pilot-20 as stated in docs/protocol.md, reader role.
6	#
7	# Text read: the version of record in PubMed Central (PMC7343391, JATS XML flattened), with
8	# Results, Methods, and the legends of all figures and figure supplements. No PDF was supplied,
9	# so no figure was seen. The source data files (Figure 1 source data 1 to Figure 6 source data
10	# 1), which hold the "complete statistics", are named in the text but not supplied. Claims rest
11	# on the text and legends; a p-value printed only there or as an asterisk whose comparison the
12	# text does not name is not recorded.
13	#
14	# Code: the paper links none. It names psignifit (Wichmann and Hill 2001), Matlab 2017b fmincon
15	# with the sqp option, fitcsvm, and GraphPad Prism. Every method below is from the text.
16	#
17	# The archive's description (title, abstract, usage notes; no file opened) lists two parts.
18	# "Behavior": one file per session, with outcome, block type and stimulus per trial, and response
19	# latency per trial. "Recording": one file per mouse, tracked units after duplicate screening,
20	# spikes aligned to the Go signal, with the trial information of each unit.
[... 1109 more lines not kept]
```

```
1	schema_version: 3
2	id: wang-2020-01
3	datasets:
4	- archive: dryad
5	  id: 1c59zw3rs
6	  version: '74099'
7	  doi: 10.5061/dryad.1c59zw3rs
8	  relation: primary
9	paper: doi:10.7554/elife.54474
10	date: 2026-12-25
11	entry: wang-2020
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 1883 more lines not kept]
```

**Agent calls Bash**

```bash
cat summaries/README.md; for i in adams-2017-01 allen-2026-01 alonso-2020-01 bech-2026-01; do echo "== $i"; cat summaries/$i.md; done; grep -n -i -B12 -A25 "1c59zw3rs" targets/dandisets.json | cut -c1-1500; grep -rl 1c59zw3rs targets; python -c "
import json;d=json.load(open('targets/dandisets.json'));print(type(d),len(d));print(str(d)[:1200])"; grep -c "assumed: true" attempts/wang-2020-01.yaml; ls questions | grep wang; git status --short
```

```
# Attempt summaries

One file per attempt, `summaries/<attempt id>.md`: a paragraph of at most five sentences, written by the recorder (docs/agents/recorder.md, step 2) and shown at the top of the dataset's page.
== adams-2017-01
The paper's main finding, near-perfect detection of early Parkinson's disease from keystroke timing, did not hold up in this data. On the 53 Tappy participants the classifier was at chance with pre-processing kept inside the cross-validation folds, and its best accuracy, 83%, came only when test participants entered the fitting; the paper does not say how it evaluated the model. On the neuroQWERTY test set no reading came near the reported AUC of 0.97, though the paper's subset could not be formed without medication records. The cohort counts reproduced, and the tests on predicted probabilities matched only because they group participants by those predictions. Minor claims on latency features, LDA, weighting and short typing samples did not reproduce.
== allen-2026-01
The paper's main physiological and behavioural findings on squid reared under ocean acidification hold up in this data: chronic exposure raises metabolic rate and blood PCO2 and bicarbonate and lowers ammonia excretion, acutely exposed squid stay high in the arena and hunt longer, exposed squid attack prey less, and flicker fusion frequency is unchanged. The decline of the ERG response at high flicker frequencies did not reproduce on the deposited group means, partly because they are rounded to FFT bins. The optic lobe gene set results match the authors' saved analysis, which could not be rerun here; chronic samples separate on the second principal component only under one reading. Tracks, ERG recordings and seawater chemistry are not deposited.
== alonso-2020-01
In simulations of the deposited models, the paper's central result held in part: frequency rose with temperature as stated and 36 of 38 models stayed triphasic, but duty cycles and phases did not stay approximately co
[... 21 more lines not kept]
```

**Agent calls Bash**

```bash
cat > docs/pilot-notes/wang-2020-01.md <<'E'
# wang-2020, Wang et al. 2020

Forty-three claims reproduced on the dataset, nine partially, five not
reproduced and four blocked, three for insufficient metadata and one for
missing data. Ten outcomes rest on an assumption about a method the paper
leaves open, among them what the trial count means in the reversal fit, the
scale of the psychometric fit, the baseline of the right choice bias and how
response latency was averaged, and five are marked as depending on the seed.
Both verification rounds agreed with all 61 outcomes and nothing was proposed,
so there was no third round. It pins version 74099. The paper, Wang, Liu and
Yao, "Control of adaptive action selection by secondary motor cortex during
flexible visual categorization" (eLife, doi:10.7554/elife.54474), has freely
moving mice sort gratings by spatial frequency (SF) while the category boundary
switches uncued between blocks, fits their choices with a dynamic decision
criterion (DC) model, and reports that sensory history guides the reversal of
choice, that chemogenetic inactivation of secondary motor cortex (M2) impairs it
and lowers the sensory history weight gamma2, and that M2 neurons carry choice
and the previous stimulus, more accurately after a switch. The claims were
written from the version of record without its figures or source data files, and
the paper links no code. The behavior of Figure 1 reproduces (61.74 trials per
block against 61.9, 6.91 switches per session, 6.43 trials to reverse against
6.41), as do the parameter tests of Figure 2, most with the paper's p-values,
the correlation of gamma2 with trials to reverse (r = -0.722 against -0.71) and
the fall of gamma2 with M2 inactivation (p = 0.0195 and 0.0137). The model
comparison does not: model 4, without outcome history, is not better than the
full model (p = 0.4922 and 0.7695 against 0.037 and 0.02) and is not the best
model for the most mice in either period or over all trials, and the
reinforcement learning model is worse in the stable period too (p = 0.002 or
0.0371 against 0.32). The best and second best models differ by 0.00003 to 0.0017
log units per trial, and the paper gives no folds, starting points or
reinforcement learning start values. With M2 inactivated the correct rate after
a switch falls (p = 0.0315) but the latency over all trials does not
significantly (p = 0.2012), the means of trials to reverse match (6.83 and 5.43)
with p = 0.1055 against 0.049, and the DC changes more slowly in model 4 only, so
these three are partial; gamma1 rises in the mPFC mice, which makes the
control claim partial. Among the neuronal claims, the correlation of choice with
previous-stimulus preference reproduces (r = -0.830 and -0.872), the correlation
of choice preference between correct and wrong trials is weaker than the paper's
(0.272 and 0.209 against 0.36 and 0.24), and the stimulus two trials back stays
correlated with choice in all 35 bins of both periods, where the paper finds
most not significant. The three claims that need the recorded hemisphere and the
effect of CNO on firing rates could not be tested. Round 1 found that the
decoding p-values count resamples of the same neurons, that the bias claims
depend on the baseline, that some fitted reversal points lie outside the data,
and that choice and the previous stimulus are tied by the task; in reply
shuffled labels, draws of neurons and mice, a choice-only reference and
comparisons at matched trial positions were added. They show that the decoding
advantage for choice after a switch (0.701 against 0.673) could vanish with other
neurons (95% range -0.029 to +0.104), that neurons coding only the choice give a
correlation at least as strong as the recorded one, and that choices with no
history effect meet the criterion of `fig3s7-history-bias-switching` in 100 of 100
draws, so its match is no evidence of one. Round 2 found sentences the numbers
did not support, on Figures 4H and 5L, the duplicate units, the readings run and
the run time, which were corrected, and asked about the simulated stimulus order
and the starting DC; the added variants show that `fig3s2b-simulated-reversal`
would be partially reproduced with the stimulus order of the files, and that
`fig4h-m2-slows-dc` would be reproduced with a start of 30% correct in place of the
paper's 20%. The author asked a reader no questions. The notebook took 1311 s in
the author's final run, 24 minutes after round 1 and 38 minutes after round 2. No
cell failed.

The hemisphere of each recording is not given in the files, their names or the
Readme, which blocks three claims (major); one label per recorded mouse would
settle it. The recordings of M2 neurons before and after a CNO injection in two
mice (24 and 14 cells, Figure 4B) are not in the dataset (major). Under the
paper's selection rule 150 of the 397 tracked units pass for choice and 96 for
the previous stimulus, where the paper has 113 and 72, no other rule tried gives
both numbers, and the files do not mark the units used (major). The rest are
minor. The first two trials after every switch are the reversing stimulus, in all
4865 blocks that follow a switch, which the paper does not describe and which
bears on simulations and on measures of the previous stimulus. Many blocks do
not end by the stated switch criterion: in the Figure 1 mice 28.7% of 760
switches come with fewer than 7 of 10 correct, and fewer than 8 of 10 are correct
at 37.0% of switches in the M2 mice, 14.8% in the EGFP mice and 47.0% in the
recorded mice. Seven of the 13 EGFP control mice were shown SFs of 0.03 to 0.3
cycles per degree, where the Methods give 0.06 to 0.2. The two frequent stimuli
make up 85% to 92% of trials by group, where the paper says 90%. Seven pairs of
units meet the paper's own rule for duplicates, with spike correlations of 0.10
to 0.17, and leaving out one of each pair changes no tested neuronal outcome. The
unit of the response latencies is not stated; the values fit milliseconds. In the
paper, the right choice bias of the switching period is not specific to the
previous stimulus, as trials after a non-reversing SF come later after the
switch; at matched positions it is +0.020 and -0.029 in the Figure 1 mice
(p = 0.0645), but it holds in the recorded mice (p = 0.001). Twelve questions are
put to the paper's authors: what n counts in the reversal fit, the scale and
limits of the psychometric fit, the baseline and trials of the right choice bias,
whether that bias took the position after the switch into account, how latency
was averaged and tested, which effect Figure 4H was judged on, whether the last
block of a session was counted, the reinforcement learning start values with the
starting points and folds of the fits, which trials entered the analysis of two
trials back, whether the simulations began each block with the reversing
stimulus, the DC at the start of a session, and whether the DC of Figure 4H
started at 20% correct.

The author's points on the protocol: `docs/archives/dryad.md` says to read files
under `/tmp/dryad`, which the entry check rejects, so the path was built from
parts and a proper exception is asked for; seeds are set per claim, but many
claims share fits or decodings, which were seeded from the first claim that uses
them; five seeds of 200 runs of 5-fold fits do not fit the ten-minute runtime
target; finding cells that should load only what they need depend here on the
shared loading cell and earlier selections; the rules say both "reproduced under
any reading" and "adopt the best-supported reading", and the first was used only
where the criterion says so; results per session are asked for when units are
tracked across sessions, but no session has enough trials for the paper's rule;
it does not say which reading seed sensitivity applies to when there are several;
and one unit deposited as two is listed as critical, which did not suit pairs
correlated at only 0.10 to 0.17, and they were rated minor.
E
cat > summaries/wang-2020-01.md <<'E'
Most of the paper's main findings hold up in this data: mice reverse their choices soon after an uncued boundary switch, sensory history shapes those choices, and inactivating secondary motor cortex (M2) weakens that influence. The slower reversal under M2 inactivation matched in size but was not significant (p = 0.11), and the paper describes its trial count in two ways. The model without outcome history was not the best one, but differences between models were tiny and the paper leaves out fitting details. M2 activity predicted choice and the previous stimulus better after a switch, though the small gain for choice may not extend to other neurons. Hemisphere comparisons and the drug's effect on M2 firing could not be tested, as the labels and recordings are not deposited.
E
wc -w summaries/wang-2020-01.md docs/pilot-notes/wang-2020-01.md; grep -n -i -E "—|–|rather|\*\*" docs/pilot-notes/wang-2020-01.md summaries/wang-2020-01.md; grep -c "seed_sensitive: true" attempts/wang-2020-01.yaml; grep -c "kind: methods_unavailable" attempts/wang-2020-01.yaml; grep -c -i "elife.54474" targets/dandisets.json; awk 'length>82' docs/pilot-notes/wang-2020-01.md; git status --short docs summaries
```

```
129 summaries/wang-2020-01.md
1375 docs/pilot-notes/wang-2020-01.md
1504 total
5
11
0
`fig4h-m2-slows-dc` would be reproduced with a start of 30% correct in place of the
?? docs/pilot-notes/wang-2020-01.md
?? summaries/wang-2020-01.md
```

**Agent calls Bash**

```bash
sed -i 's/moving mice sort gratings by spatial/moving mice sort stimuli by spatial/' docs/pilot-notes/wang-2020-01.md
cat > summaries/wang-2020-01.md <<'E'
Most of the paper's main findings hold up in this data: mice reverse their choices soon after an uncued boundary switch, sensory history shapes those choices, and inactivating secondary motor cortex (M2) weakens that influence. Slower reversal under M2 inactivation matched in size but was not significant (p = 0.11), and the paper describes its trial count in two ways. The model without outcome history was not the best, but models differed little and the paper omits fitting details. M2 activity predicted choice and the previous stimulus better after a switch, though the small gain for choice may not extend to other neurons. Hemisphere comparisons and the drug's effect on M2 firing could not be tested, as the data are not deposited.
E
wc -w summaries/wang-2020-01.md; cat docs/pilot-notes/wang-2020-01.md
```

```
122 summaries/wang-2020-01.md
# wang-2020, Wang et al. 2020

Forty-three claims reproduced on the dataset, nine partially, five not
reproduced and four blocked, three for insufficient metadata and one for
missing data. Ten outcomes rest on an assumption about a method the paper
leaves open, among them what the trial count means in the reversal fit, the
scale of the psychometric fit, the baseline of the right choice bias and how
response latency was averaged, and five are marked as depending on the seed.
Both verification rounds agreed with all 61 outcomes and nothing was proposed,
so there was no third round. It pins version 74099. The paper, Wang, Liu and
Yao, "Control of adaptive action selection by secondary motor cortex during
flexible visual categorization" (eLife, doi:10.7554/elife.54474), has freely
moving mice sort stimuli by spatial frequency (SF) while the category boundary
switches uncued between blocks, fits their choices with a dynamic decision
criterion (DC) model, and reports that sensory history guides the reversal of
choice, that chemogenetic inactivation of secondary motor cortex (M2) impairs it
and lowers the sensory history weight gamma2, and that M2 neurons carry choice
and the previous stimulus, more accurately after a switch. The claims were
written from the version of record without its figures or source data files, and
[... 88 more lines not kept]
```

**Agent**

The notes are written, but the summary is 122 words, just over the limit, so I'm trimming it.

**Agent calls Bash**

```bash
cat > summaries/wang-2020-01.md <<'E'
Most of the paper's main findings hold up in this data: mice reverse their choices soon after an uncued boundary switch, sensory history shapes those choices, and inactivating secondary motor cortex (M2) weakens that influence. Slower reversal under M2 inactivation matched in size but was not significant (p = 0.11), and the paper describes its trial count in two ways. The model without outcome history was not the best, but models differed little and the paper omits fitting details. M2 activity predicted choice and the previous stimulus better after a switch, though the small gain for choice may not extend to other neurons. Hemisphere comparisons and the drug's effect on M2 firing could not be tested for lack of data.
E
wc -w summaries/wang-2020-01.md; git status --short docs summaries claims attempts entries
```

```
120 summaries/wang-2020-01.md
?? docs/pilot-notes/wang-2020-01.md
?? summaries/wang-2020-01.md
```

**Agent calls Bash**

```bash
sed -i 's/ soon after an uncued boundary switch/ after an uncued boundary switch/; s/M2 activity predicted choice/M2 activity predicted choice/; s/, though the small gain for choice may/, but the small gain for choice may/; s/but models differed little and/but models differed little and/; s/Slower reversal under M2 inactivation matched/Slower reversal under inactivation matched/' summaries/wang-2020-01.md; wc -w summaries/wang-2020-01.md; cat summaries/wang-2020-01.md
```

```
118 summaries/wang-2020-01.md
Most of the paper's main findings hold up in this data: mice reverse their choices after an uncued boundary switch, sensory history shapes those choices, and inactivating secondary motor cortex (M2) weakens that influence. Slower reversal under inactivation matched in size but was not significant (p = 0.11), and the paper describes its trial count in two ways. The model without outcome history was not the best, but models differed little and the paper omits fitting details. M2 activity predicted choice and the previous stimulus better after a switch, but the small gain for choice may not extend to other neurons. Hemisphere comparisons and the drug's effect on M2 firing could not be tested for lack of data.
```

**Agent**

# wang-2020, Wang et al. 2020

Forty-three claims reproduced on the dataset, nine partially, five not
reproduced and four blocked, three for insufficient metadata and one for
missing data. Ten outcomes rest on an assumption about a method the paper
leaves open, among them what the trial count means in the reversal fit, the
scale of the psychometric fit, the baseline of the right choice bias and how
response latency was averaged, and five are marked as depending on the seed.
Both verification rounds agreed with all 61 outcomes and nothing was proposed,
so there was no third round. It pins version 74099. The paper, Wang, Liu and
Yao, "Control of adaptive action selection by secondary motor cortex during
flexible visual categorization" (eLife, doi:10.7554/elife.54474), has freely
moving mice sort stimuli by spatial frequency (SF) while the category boundary
switches uncued between blocks, fits their choices with a dynamic decision
criterion (DC) model, and reports that sensory history guides the reversal of
choice, that chemogenetic inactivation of secondary motor cortex (M2) impairs it
and lowers the sensory history weight gamma2, and that M2 neurons carry choice
and the previous stimulus, more accurately after a switch. The claims were
written from the version of record without its figures or source data files, and
the paper links no code. The behavior of Figure 1 reproduces (61.74 trials per
block against 61.9, 6.91 switches per session, 6.43 trials to reverse against
6.41), as do the parameter tests of Figure 2, most with the paper's p-values,
the correlation of gamma2 with trials to reverse (r = -0.722 against -0.71) and
the fall of gamma2 with M2 inactivation (p = 0.0195 and 0.0137). The model
comparison does not: model 4, without outcome history, is not better than the
full model (p = 0.4922 and 0.7695 against 0.037 and 0.02) and is not the best
model for the most mice in either period or over all trials, and the
reinforcement learning model is worse in the stable period too (p = 0.002 or
0.0371 against 0.32). The best and second best models differ by 0.00003 to 0.0017
log units per trial, and the paper gives no folds, starting points or
reinforcement learning start values. With M2 inactivated the correct rate after
a switch falls (p = 0.0315) but the latency over all trials does not
significantly (p = 0.2012), the means of trials to reverse match (6.83 and 5.43)
with p = 0.1055 against 0.049, and the DC changes more slowly in model 4 only, so
these three are partial; gamma1 rises in the mPFC mice, which makes the
control claim partial. Among the neuronal claims, the correlation of choice with
previous-stimulus preference reproduces (r = -0.830 and -0.872), the correlation
of choice preference between correct and wrong trials is weaker than the paper's
(0.272 and 0.209 against 0.36 and 0.24), and the stimulus two trials back stays
correlated with choice in all 35 bins of both periods, where the paper finds
most not significant. The three claims that need the recorded hemisphere and the
effect of CNO on firing rates could not be tested. Round 1 found that the
decoding p-values count resamples of the same neurons, that the bias claims
depend on the baseline, that some fitted reversal points lie outside the data,
and that choice and the previous stimulus are tied by the task; in reply
shuffled labels, draws of neurons and mice, a choice-only reference and
comparisons at matched trial positions were added. They show that the decoding
advantage for choice after a switch (0.701 against 0.673) could vanish with other
neurons (95% range -0.029 to +0.104), that neurons coding only the choice give a
correlation at least as strong as the recorded one, and that choices with no
history effect meet the criterion of `fig3s7-history-bias-switching` in 100 of 100
draws, so its match is no evidence of one. Round 2 found sentences the numbers
did not support, on Figures 4H and 5L, the duplicate units, the readings run and
the run time, which were corrected, and asked about the simulated stimulus order
and the starting DC; the added variants show that `fig3s2b-simulated-reversal`
would be partially reproduced with the stimulus order of the files, and that
`fig4h-m2-slows-dc` would be reproduced with a start of 30% correct in place of the
paper's 20%. The author asked a reader no questions. The notebook took 1311 s in
the author's final run, 24 minutes after round 1 and 38 minutes after round 2. No
cell failed.

The hemisphere of each recording is not given in the files, their names or the
Readme, which blocks three claims (major); one label per recorded mouse would
settle it. The recordings of M2 neurons before and after a CNO injection in two
mice (24 and 14 cells, Figure 4B) are not in the dataset (major). Under the
paper's selection rule 150 of the 397 tracked units pass for choice and 96 for
the previous stimulus, where the paper has 113 and 72, no other rule tried gives
both numbers, and the files do not mark the units used (major). The rest are
minor. The first two trials after every switch are the reversing stimulus, in all
4865 blocks that follow a switch, which the paper does not describe and which
bears on simulations and on measures of the previous stimulus. Many blocks do
not end by the stated switch criterion: in the Figure 1 mice 28.7% of 760
switches come with fewer than 7 of 10 correct, and fewer than 8 of 10 are correct
at 37.0% of switches in the M2 mice, 14.8% in the EGFP mice and 47.0% in the
recorded mice. Seven of the 13 EGFP control mice were shown SFs of 0.03 to 0.3
cycles per degree, where the Methods give 0.06 to 0.2. The two frequent stimuli
make up 85% to 92% of trials by group, where the paper says 90%. Seven pairs of
units meet the paper's own rule for duplicates, with spike correlations of 0.10
to 0.17, and leaving out one of each pair changes no tested neuronal outcome. The
unit of the response latencies is not stated; the values fit milliseconds. In the
paper, the right choice bias of the switching period is not specific to the
previous stimulus, as trials after a non-reversing SF come later after the
switch; at matched positions it is +0.020 and -0.029 in the Figure 1 mice
(p = 0.0645), but it holds in the recorded mice (p = 0.001). Twelve questions are
put to the paper's authors: what n counts in the reversal fit, the scale and
limits of the psychometric fit, the baseline and trials of the right choice bias,
whether that bias took the position after the switch into account, how latency
was averaged and tested, which effect Figure 4H was judged on, whether the last
block of a session was counted, the reinforcement learning start values with the
starting points and folds of the fits, which trials entered the analysis of two
trials back, whether the simulations began each block with the reversing
stimulus, the DC at the start of a session, and whether the DC of Figure 4H
started at 20% correct.

The author's points on the protocol: `docs/archives/dryad.md` says to read files
under `/tmp/dryad`, which the entry check rejects, so the path was built from
parts and a proper exception is asked for; seeds are set per claim, but many
claims share fits or decodings, which were seeded from the first claim that uses
them; five seeds of 200 runs of 5-fold fits do not fit the ten-minute runtime
target; finding cells that should load only what they need depend here on the
shared loading cell and earlier selections; the rules say both "reproduced under
any reading" and "adopt the best-supported reading", and the first was used only
where the criterion says so; results per session are asked for when units are
tracked across sessions, but no session has enough trials for the paper's rule;
it does not say which reading seed sensitivity applies to when there are several;
and one unit deposited as two is listed as critical, which did not suit pairs
correlated at only 0.10 to 0.17, and they were rated minor.

---

Most of the paper's main findings hold up in this data: mice reverse their choices after an uncued boundary switch, sensory history shapes those choices, and inactivating secondary motor cortex (M2) weakens that influence. Slower reversal under inactivation matched in size but was not significant (p = 0.11), and the paper describes its trial count in two ways. The model without outcome history was not the best, but models differed little and the paper omits fitting details. M2 activity predicted choice and the previous stimulus better after a switch, but the small gain for choice may not extend to other neurons. Hemisphere comparisons and the drug's effect on M2 firing could not be tested for lack of data.

## End of run

14 turns, 2 minutes, $1.49 at API prices, result: success.
