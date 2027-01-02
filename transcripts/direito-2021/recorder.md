# direito-2021 · recorder · run 53182260337

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); do echo "== $f"; cat $f; done; python tools/readme_row.py direito-2021; ls transcripts/direito-2021 summaries | head -40; wc -c transcripts/direito-2021/* attempts/direito-2021-01.yaml claims/direito-2021.yaml; python3 -c "
import json
d=json.load(open('targets/dandisets.json'))
def w(o):
  if isinstance(o,dict):
    if any('ds004142' in str(v) for v in o.values() if not isinstance(v,(dict,list))): print(json.dumps(o,indent=1))
    for k,v in o.items():
      if 'ds004142' in k: print(k,json.dumps(v,indent=1))
      w(v)
  elif isinstance(o,list):
    for v in o: w(v)
w(d)"
```

**Agent calls Read**

```json
{
 "file_path": "attempts/direito-2021-01.yaml"
}
```

**Agent calls Read**

```json
{
 "file_path": "claims/direito-2021.yaml"
}
```

```
<persisted-output>
Output too large (37.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b8cc0d1e-3ee8-43d9-a422-befbc2169e80/tool-results/b12af7ths.txt

Preview (first 2KB):
== docs/pilot-notes/abramson-2023-01.md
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
1	# Claims for Direito et al. (2021), "Directly Exploring the Neural Correlates of Feedback-Related
2	# Reward Saliency and Valence During Real-Time fMRI-Based Neurofeedback", Frontiers in Human
3	# Neuroscience, doi:10.3389/fnhum.2020.578119.
4	#
5	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2027-01-01,
6	# protocol as stated in docs/protocol.md.
7	#
8	# Text read: the full text served by PubMed Central (PMC7893090, JATS), with its Methods, legends
9	# and Table 1. The text cites no supplement, and a search of the publisher's page found none. No PDF
10	# was supplied, so the images of Figures 1 to 9 were viewed on the publisher's site, for what only
11	# they show. Values called "read from the figure" are approximate and are not expected values.
12	#
13	# Code: the paper links none. It names Turbo-BrainVoyager 3.2, BrainVoyager 21.2, Psychtoolbox-3 and
14	# "custom MATLAB scripts" that it does not share. Nothing below is settled by code.
15	#
16	# Dataset: not opened. Seen before writing: the registry's match record and report, which say that
17	# ds004142 has ten subjects with one session, a T1w image, one run named loc and four named nf each.
18	#
19	# Data the paper used
20	# - 10 healthy volunteers (5 male, 19 to 35 years, mean 26, SD 5.25; one left-handed), one session.
[... 521 more lines not kept]
```

```
1	schema_version: 3
2	id: direito-2021-01
3	datasets:
4	  - archive: openneuro
5	    id: ds004142
6	    version: 1.0.1
7	    doi: 10.18112/openneuro.ds004142.v1.0.1
8	    relation: primary
9	paper: doi:10.3389/fnhum.2020.578119
10	date: '2027-01-01'
11	entry: direito-2021
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-21
20	  runner:
[... 798 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "transcripts/direito-2021/author-report.md"
}
```

```
1	The attempt on direito-2021 is recorded and handed over for verification. Of its 20 claims, 10 are reproduced, 5 partially reproduced, 2 not reproduced and 3 blocked. `tools/entry.py check` gives 0 errors, and nothing is committed.
2	
3	## 1. Outcomes
4	
5	"A" marks an outcome that rests on an assumption; "S" marks one that changes with the alignment's random seed.
6	
7	| Claim | Outcome | Main numbers |
8	|---|---|---|
9	| fig2-target-identified | Reproduced, A | 10 of 10 participants |
10	| text-target-volume | Blocked, data_missing | authors' masks absent |
11	| text-threshold-tau | Not reproduced | mean 0.41, range 0.15 to 0.64 (paper 0.52, 0.34 to 0.74) |
12	| table1-condition-clusters | Partially reproduced, A, S | 11 of 15; 12 needed, which two of five seeds give |
13	| fig3-reward-salience-clusters | Reproduced, A | 5 of 5 |
14	| text-target-no-condition-difference | Reproduced | F(2,18) = 0.462, p = 0.637 |
15	| fig4-success-declines | Partially reproduced | t 1.22, 0.88, -0.18, 0.14 |
16	| text-four-of-ten-modulate | Reproduced, A | 4 participants |
17	| fig5-response-shape | Partially reproduced | holds for four directions only |
18	| fig5-peak-4omi-higher | Reproduced, A | 0.135 against 0.130%, nearly tied |
19	| fig6-threshold-unrelated-to-success | Not reproduced, A, S | r = -0.32 and -0.63 (p = 0.049); three of five seeds reproduce it |
20	| fig7ab-putamen-active | Reproduced | both sides, all 8 readings |
[... 59 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b8cc0d1e-3ee8-43d9-a422-befbc2169e80/tool-results/b12af7ths.txt"
}
```

```
1	== docs/pilot-notes/abramson-2023-01.md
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
[... 546 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/direito-2021; for f in *-report.md; do [ $f = author-report.md ] || { echo "=== $f"; cat $f; }; done
```

```
=== author-revise-1-report.md
The round 1 revision of `direito-2021-01` is finished, and no outcome changed: 10 reproduced, 5 partially reproduced, 2 not reproduced, 3 blocked. The clean run passed in 23 minutes, `entry.py check` gives 0 errors, and nothing is committed.

## The one disagreement
The verifier would call `table1-condition-clusters` reproduced, because the run it read found 12 of 15 clusters, which is the cut-off. I kept it as partially reproduced and recorded the disagreement.

- **Why the counts differ:** the same code and seed give 11 here. The brain alignment amplifies tiny rounding differences between processors, which is the most likely cause. The notebook now fixes the numerical kernels, but I could not test that on a second machine.
- **How close it is:** two of the five seeds give 12, and so do leaving out sub-06 and the main map with ten 1 mm voxels.

## What the added checks show
- **Positive against negative feedback** (`fig8-positive-stronger`): the difference is already there before the cue. With that level taken away, positive no longer exceeds negative in all four regions in any of 16 readings. The criterion is met, but this does not show a response to valence.
- **Ventral striatum** (`text-ventral-striatum-valence`): the result depends on sub-04, who moves most. Without sub-04, p is 0.066 or 0.100, depending on whether the map is remade.
- **Threshold against modulation** (`fig6-threshold-unrelated-to-success`): now stated as fragile. It is significant in only 3 of 10 leave-one-out samples.
- **Table 1 matching by named region:** about 13.7 of 15 matches are expected by chance, so that rule tells us almost nothing.
- **Participants left out:** six outcomes would change without sub-04, sub-06 or both. The recorded outcomes keep all ten, as the paper does.

## Other corrections
- Every primary reading is now declared in the notebook's first table.
- The 1 mm voxel reading is now run on 1 mm voxels, using first-level estimates interpolate
[... 268 more lines not kept]
```

**Agent calls Bash**

```bash
ls summaries | tail -4; for f in $(git log --diff-filter=A --name-only --format= -- summaries | head -n 3); do echo "== $f"; cat $f; done; head -3 docs/pilot-notes/knierim-2000-02.md
```

```
Exit code 1
ls: cannot access 'summaries': No such file or directory
head: cannot open 'docs/pilot-notes/knierim-2000-02.md' for reading: No such file or directory
```

**Agent calls Bash**

```bash
cd  cat summaries/README.md; for f in $(git log --diff-filter=A --name-only --format= -- summaries | grep -v README | head -n 3); do echo "== $f"; cat $f; done; grep -n -i -B12 -A25 'ds004142' targets/dandisets.json | head -80; cat questions/direito-2021.yaml; python tools/readme_row.py --help | head -20; cat tools/readme_row.py | head -60; git status --short
```

```
# Attempt summaries

One file per attempt, `summaries/<attempt id>.md`: a paragraph of at most five sentences, written by the recorder (docs/agents/recorder.md, step 2) and shown at the top of the dataset's page.
== summaries/abramson-2023-01.md
The paper's main finding held up in this data: whether a hippocampal cell codes time or distance depends on whether the rat ran for a fixed time or a fixed distance. Time cells dominated fixed-time sessions as reported, and distance cells were the majority in fixed-distance sessions, though at 60% against the paper's 67%. The comparison with shuffled session types was not significant once long runs were truncated as the paper describes, most likely because the authors' script did not apply that limit to fixed-distance runs. The reported best threshold for separating session types was narrowly missed, and the paper leaves open how cells were selected. Three of the paper's sessions are missing from the dataset.
== summaries/adams-2017-01.md
The paper's main finding, near-perfect detection of early Parkinson's disease from keystroke timing, did not hold up in this data. On the 53 Tappy participants the classifier was at chance with pre-processing kept inside the cross-validation folds, and its best accuracy, 83%, came only when test participants entered the fitting; the paper does not say how it evaluated the model. On the neuroQWERTY test set no reading came near the reported AUC of 0.97, though the paper's subset could not be formed without medication records. The cohort counts reproduced, and the tests on predicted probabilities matched only because they group participants by those predictions. Minor claims on latency features, LDA, weighting and short typing samples did not reproduce.
== summaries/aerts-2018-01.md
Most of the paper's main findings held up in this data: tuning a brain network model to each person improved its prediction of functional connectivity, and local inhibition, corrected for region size, was lower in
[... 100 more lines not kept]
```

**Agent calls Bash**

```bash
ls targets; grep -rlE 'ds004142|4142' targets | head; python3 - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
print(type(d),len(d)); 
x=d if isinstance(d,list) else list(d.items())
print(str(x[0])[:600]); print(str(x[-1])[:600])
E
grep -rn 'direito' --include=*.json --include=*.yaml --include=*.md . -il | head -20; grep -n -i 'openneuro\|catalystneuro' docs/agents/recorder.md; grep -il '^# .*' docs/pilot-notes/*.md | xargs grep -l 'openneuro\|converted by' | head; tail -60 transcripts/direito-2021/author-revise-2.md | cut -c1-600
```

```
contributors.yaml
crcns.json
dandisets.json
description_papers.yaml
dryad.json
ebrains.json
ebrains_choices.yaml
figshare.json
openneuro.json
osf.json
physionet.json
pilot.yaml
reuse.yaml
reuse_datasets.json
sparc.json
zenodo.json
targets/osf.json
targets/sparc.json
targets/physionet.json
targets/openneuro.json
[... 97 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p summaries
cat > docs/pilot-notes/direito-2021-01.md <<'E'
# direito-2021, Direito et al. 2021

Ten claims reproduced on the dataset, five partially and two not reproduced, and
two blocked for missing data; `text-worse-than-previous-study`, which also needs
the t-values of Sousa et al. 2016 (`with_inputs`), is counted apart and is
blocked for missing data as well. Nine outcomes rest on an assumption, most
often a correction for serial correlation (AR(2)), a rule for motion spikes or a
rule for matching clusters that the paper does not give, and two are marked seed
sensitive. The first verification round agreed with 19 of the 20 outcomes and
gave `table1-condition-clusters` as reproduced where the record had partially
reproduced; the author kept it. The second round agreed with all 20 and the
author proposed no change after it, so there was no third round. It pins version
1.0.1. The paper, "Directly Exploring the Neural Correlates of Feedback-Related
Reward Saliency and Valence During Real-Time fMRI-Based Neurofeedback"
(Frontiers in Human Neuroscience, doi:10.3389/fnhum.2020.578119), trains ten
volunteers to raise activity in the motion area hMT+/V5 by imagining motion in
two or four directions, with vocalizations as feedback, and reports that four of
them succeeded, that the task engages parts of the reward and salience networks,
and that striatum and insula respond more to positive than to negative feedback.
The claims were written from the full text and the figure images; the paper
links no code. The volume of the authors' target masks, the comparison with the
earlier study and the debriefing reports could not be tested; the other 17
claims were, with the BrainVoyager pipeline rebuilt in Python and the target
region rebuilt around the localizer peak. The localizer finds hMT+/V5 on both
sides in 10 of 10 participants, though with as few as 1 voxel inside the atlas
outline, and four participants (01, 07, 09, 10) modulate it when the two
feedback runs enter one model. The target region does not differ between
conditions (F(2,18) = 0.462, p = 0.637, against 0.527 and 0.599). The feedback
threshold is not reproduced: its mean of 0.41 is in range, but it runs from 0.15
to 0.64 where the paper has 0.34 to 0.74%, and none of 16 readings matches all
three values. `fig6-threshold-unrelated-to-success` fails on r = -0.633 (p =
0.049) in the second feedback run, which is fragile and no evidence of a
relation, as only 5 of 128 combinations of readings are significant and three of
five seeds reproduce the claim. Of the 15 clusters of Table 1, 11 are found
where 12 are needed, a count two of five seeds reach, and about 7 are expected
by chance. The five reward and salience clusters are all found, but by the
Harvard-Oxford atlas only 13 and 14% of the left and right putamen clusters lie
in the putamen, and none of the ventral striatum cluster is in the caudate or
accumbens. Putamen activity is greater for four directions than for two in all 8
readings; the insula shows the same, but not less than the putamen as the paper
says, so that claim is partial. The decline over the session is partial because
the group mean t rises from -0.18 to 0.14 in the last run, and a question on
whether a fall at every step is required went to a reader in
`questions/direito-2021.yaml`. In the four successful participants the peak is
higher for four directions by a near tie (0.135 against 0.130%), and the
response shape holds for four directions only. Positive cues give the stronger
response in 4 of 4 regions, but the curves differ already before the cue, as
valence was chosen from the preceding signal, and with that level taken away
positive exceeds negative in all four regions in none of 16 readings, so this is
not evidence of a response to valence. The betas are higher for positive cues in
6 of 6 regions and significant in 3, and the ventral striatum result (p = 0.045,
n = 9) depends on nearly every participant. Round 1 found that several primary
readings were not declared, that the valence differences precede the cue and
that no test left out sub-04, who moves most; in reply the readings were
declared and these checks added. The run it read had given 12 clusters under the
same seed and code on another machine, most likely because that processor rounds
differently, and the numerical kernels are now fixed. Round 2 found sentences
the outputs did not support, which were corrected, and asked whether the logs of
sub-02's two feedback runs could be swapped; a check of every scan with both
logs found no swap. Early alignments of sub-02 and sub-06 fitted the skull,
which masking fixed. The clean run took 21 minutes at first, 23 after round 1
and 18 after round 2.

All five functional files of sub-06 are cut off (major): they hold 192.9 of 200
volumes in the localizer and 190.7, 191.2, 193.1 and 191.8 of 275 in the imagery
runs, about 30% of each imagery run is missing, and readers that need the whole
file fail. The checksums match the archive's, so the files were deposited this
way; the participant was analysed on the complete volumes and has no positive
cue in a motion-imagery block within them. No file describes the event labels,
and `two_directions` stands for the condition the paper calls four directions
(two axes of motion) and `vertical` for its two directions, so read literally
the labels swap the paper's conditions; the feedback runs use other names for
the same conditions, CrossMoving and VerticalMoving (major). The target regions
drawn by hand, the individual feedback thresholds and any derived data are not
in the dataset, so the analysis of the target region cannot be repeated exactly
and its volume cannot be tested (major). The other findings on the data are
minor. The event files of the two feedback runs list only the one-second cues
and not the 22 s blocks, which must be rebuilt from the names and times of the
cues. The sidecars of sub-01's two feedback runs name the protocols MTRun1 and
MTRun2 where all other participants have MTRun2 and MTRun3; the auditory
response to the cue times shows that both are feedback runs. All five findings
hold for versions 1.0.0 and 1.0.1. In the paper, the ANOVA of the target region
is described as comparing two conditions, but F(2, 18) needs three; the Methods
give the imagery contrast with conditions the imagery runs do not have, and the
legend of Figure 6 has "<" where the text has ">"; and Table 1 calls z-score a
column whose values fit the F scale of Figure 3. The questions put to the
paper's authors are what the size and rule of the target box were, whether the
region's data were smoothed and which baseline and volumes set the threshold;
how the two feedback runs made one verdict per participant, whether the test was
one-sided, which rule defined the spike predictors and whether serial
correlation was corrected; what the asterisks of Figure 9 mark and by which
test, whether cues in static-imagery blocks enter, and which analysis supports
the statement on the left ventral striatum; and how the block response was
measured when the insular pattern was called less evident.

The author's points on the protocol: the seed rule is per claim, but one
alignment serves all claims, and the first claim's seed was used for all of
them; the CRC32 seed can exceed the 31 bits that ANTs takes, and it was reduced
modulo 2^31; it does not warn that a library can ignore its seed argument, as
ANTs did until `ANTS_RANDOM_SEED` was set; five seeds on a slow step conflict
with "under ten minutes", and all five were kept; the handover tool removes only
the result cells and the summary, so other cells that showed outcomes were
removed by hand, and three still print the criterion's verdict for each reading;
it is unclear whether an outcome counts as assumed when only a minor reading
differs, and every such case was marked; the severity of labels that look
swapped could be critical or major, and major was chosen because the label is
ambiguous and not false; and there is no rule for replacing a closed program
that cannot be installed, whose steps were rebuilt and recorded as a deviation
in place of blocking with `not_runnable`.
E
cat > summaries/direito-2021-01.md <<'E'
Most of the paper's main findings held up in this data, but the evidence that the brain responds to feedback valence is weak. Four of ten participants raised activity in motion area hMT+/V5 during neurofeedback, and imagery conditions differed at the reported striatal and insular sites. Responses there were stronger for positive than for negative feedback, but the difference preceded the cue, because feedback was chosen from the ongoing signal. The feedback thresholds, and their lack of relation to success, did not reproduce, most likely because the authors' target regions and thresholds are not in the dataset. The reported weaker modulation than in the group's earlier study could not be tested, as that study's data are not public.
E
wc -w summaries/direito-2021-01.md; grep -nE '—|–|rather|\*\*' summaries/direito-2021-01.md docs/pilot-notes/direito-2021-01.md; git status --short docs summaries attempts claims entries
```

```
118 summaries/direito-2021-01.md
?? docs/pilot-notes/direito-2021-01.md
?? summaries/direito-2021-01.md
```

**Agent**

# direito-2021, Direito et al. 2021

Ten claims reproduced on the dataset, five partially and two not reproduced, and two blocked for missing data; `text-worse-than-previous-study`, which also needs the t-values of Sousa et al. 2016 (`with_inputs`), is counted apart and is blocked for missing data as well. Nine outcomes rest on an assumption, most often a correction for serial correlation (AR(2)), a rule for motion spikes or a rule for matching clusters that the paper does not give, and two are marked seed sensitive. The first verification round agreed with 19 of the 20 outcomes and gave `table1-condition-clusters` as reproduced where the record had partially reproduced; the author kept it. The second round agreed with all 20 and the author proposed no change after it, so there was no third round. It pins version 1.0.1. The paper, "Directly Exploring the Neural Correlates of Feedback-Related Reward Saliency and Valence During Real-Time fMRI-Based Neurofeedback" (Frontiers in Human Neuroscience, doi:10.3389/fnhum.2020.578119), trains ten volunteers to raise activity in the motion area hMT+/V5 by imagining motion in two or four directions, with vocalizations as feedback, and reports that four of them succeeded, that the task engages parts of the reward and salience networks, and that striatum and insula respond more to positive than to negative feedback. The claims were written from the full text and the figure images; the paper links no code. The volume of the authors' target masks, the comparison with the earlier study and the debriefing reports could not be tested; the other 17 claims were, with the BrainVoyager pipeline rebuilt in Python and the target region rebuilt around the localizer peak. The localizer finds hMT+/V5 on both sides in 10 of 10 participants, though with as few as 1 voxel inside the atlas outline, and four participants (01, 07, 09, 10) modulate it when the two feedback runs enter one model. The target region does not differ between conditions (F(2,18) = 0.462, p = 0.637, against 0.527 and 0.599). The feedback threshold is not reproduced: its mean of 0.41 is in range, but it runs from 0.15 to 0.64 where the paper has 0.34 to 0.74%, and none of 16 readings matches all three values. `fig6-threshold-unrelated-to-success` fails on r = -0.633 (p = 0.049) in the second feedback run, which is fragile and no evidence of a relation, as only 5 of 128 combinations of readings are significant and three of five seeds reproduce the claim. Of the 15 clusters of Table 1, 11 are found where 12 are needed, a count two of five seeds reach, and about 7 are expected by chance. The five reward and salience clusters are all found, but by the Harvard-Oxford atlas only 13 and 14% of the left and right putamen clusters lie in the putamen, and none of the ventral striatum cluster is in the caudate or accumbens. Putamen activity is greater for four directions than for two in all 8 readings; the insula shows the same, but not less than the putamen as the paper says, so that claim is partial. The decline over the session is partial because the group mean t rises from -0.18 to 0.14 in the last run, and a question on whether a fall at every step is required went to a reader in `questions/direito-2021.yaml`. In the four successful participants the peak is higher for four directions by a near tie (0.135 against 0.130%), and the response shape holds for four directions only. Positive cues give the stronger response in 4 of 4 regions, but the curves differ already before the cue, as valence was chosen from the preceding signal, and with that level taken away positive exceeds negative in all four regions in none of 16 readings, so this is not evidence of a response to valence. The betas are higher for positive cues in 6 of 6 regions and significant in 3, and the ventral striatum result (p = 0.045, n = 9) depends on nearly every participant. Round 1 found that several primary readings were not declared, that the valence differences precede the cue and that no test left out sub-04, who moves most; in reply the readings were declared and these checks added. The run it read had given 12 clusters under the same seed and code on another machine, most likely because that processor rounds differently, and the numerical kernels are now fixed. Round 2 found sentences the outputs did not support, which were corrected, and asked whether the logs of sub-02's two feedback runs could be swapped; a check of every scan with both logs found no swap. Early alignments of sub-02 and sub-06 fitted the skull, which masking fixed. The clean run took 21 minutes at first, 23 after round 1 and 18 after round 2.

All five functional files of sub-06 are cut off (major): they hold 192.9 of 200 volumes in the localizer and 190.7, 191.2, 193.1 and 191.8 of 275 in the imagery runs, about 30% of each imagery run is missing, and readers that need the whole file fail. The checksums match the archive's, so the files were deposited this way; the participant was analysed on the complete volumes and has no positive cue in a motion-imagery block within them. No file describes the event labels, and `two_directions` stands for the condition the paper calls four directions (two axes of motion) and `vertical` for its two directions, so read literally the labels swap the paper's conditions; the feedback runs use other names for the same conditions, CrossMoving and VerticalMoving (major). The target regions drawn by hand, the individual feedback thresholds and any derived data are not in the dataset, so the analysis of the target region cannot be repeated exactly and its volume cannot be tested (major). The other findings on the data are minor. The event files of the two feedback runs list only the one-second cues and not the 22 s blocks, which must be rebuilt from the names and times of the cues. The sidecars of sub-01's two feedback runs name the protocols MTRun1 and MTRun2 where all other participants have MTRun2 and MTRun3; the auditory response to the cue times shows that both are feedback runs. All five findings hold for versions 1.0.0 and 1.0.1. In the paper, the ANOVA of the target region is described as comparing two conditions, but F(2, 18) needs three; the Methods give the imagery contrast with conditions the imagery runs do not have, and the legend of Figure 6 has "<" where the text has ">"; and Table 1 calls z-score a column whose values fit the F scale of Figure 3. The questions put to the paper's authors are what the size and rule of the target box were, whether the region's data were smoothed and which baseline and volumes set the threshold; how the two feedback runs made one verdict per participant, whether the test was one-sided, which rule defined the spike predictors and whether serial correlation was corrected; what the asterisks of Figure 9 mark and by which test, whether cues in static-imagery blocks enter, and which analysis supports the statement on the left ventral striatum; and how the block response was measured when the insular pattern was called less evident.

The author's points on the protocol: the seed rule is per claim, but one alignment serves all claims, and the first claim's seed was used for all of them; the CRC32 seed can exceed the 31 bits that ANTs takes, and it was reduced modulo 2^31; it does not warn that a library can ignore its seed argument, as ANTs did until `ANTS_RANDOM_SEED` was set; five seeds on a slow step conflict with "under ten minutes", and all five were kept; the handover tool removes only the result cells and the summary, so other cells that showed outcomes were removed by hand, and three still print the criterion's verdict for each reading; it is unclear whether an outcome counts as assumed when only a minor reading differs, and every such case was marked; the severity of labels that look swapped could be critical or major, and major was chosen because the label is ambiguous and not false; and there is no rule for replacing a closed program that cannot be installed, whose steps were rebuilt and recorded as a deviation in place of blocking with `not_runnable`.

---

Most of the paper's main findings held up in this data, but the evidence that the brain responds to feedback valence is weak. Four of ten participants raised activity in motion area hMT+/V5 during neurofeedback, and imagery conditions differed at the reported striatal and insular sites. Responses there were stronger for positive than for negative feedback, but the difference preceded the cue, because feedback was chosen from the ongoing signal. The feedback thresholds, and their lack of relation to success, did not reproduce, most likely because the authors' target regions and thresholds are not in the dataset. The reported weaker modulation than in the group's earlier study could not be tested, as that study's data are not public.

## End of run

11 turns, 1 minutes, $0.92 at API prices, result: success.
