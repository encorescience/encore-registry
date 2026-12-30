# campbell-2023 · recorder · run 52621091580

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5 | while read f; do echo "=== $f"; cat "$f"; echo; done; echo; python tools/readme_row.py campbell-2023; ls -la transcripts/campbell-2023 entries/campbell-2023 summaries | head -80; wc attempts/campbell-2023-01.yaml claims/campbell-2023.yaml transcripts/campbell-2023/*.md
```

**Agent calls Bash**

```bash
cat attempts/campbell-2023-01.yaml; grep -n -B3 -A40 'ds004595' targets/dandisets.json | head -120
```

```
<persisted-output>
Output too large (42.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e99f35d7-c692-49b9-bfa0-4cf95d69c754/tool-results/b0ppva6t5.txt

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

**Agent calls Bash**

```bash
cat claims/campbell-2023.yaml
```

```
<persisted-output>
Output too large (81.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e99f35d7-c692-49b9-bfa0-4cf95d69c754/tool-results/barhji8c9.txt

Preview (first 2KB):
schema_version: 3
id: campbell-2023-01
datasets:
- archive: openneuro
  id: ds004595
  version: 1.0.0
  doi: 10.18112/openneuro.ds004595.v1.0.0
  relation: primary
paper: doi:10.5334/cpsy.96
date: '2026-12-29'
entry: campbell-2023
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 41 more lines not kept]
```

```
<persisted-output>
Output too large (51.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e99f35d7-c692-49b9-bfa0-4cf95d69c754/tool-results/bynewgz0d.txt

Preview (first 2KB):
# Claims for Campbell et al. (2023), "Electrophysiological Markers of Aberrant Cue-Specific
# Exploration in Hazardous Drinkers", Computational Psychiatry 7(1), doi:10.5334/cpsy.96, on
# OpenNeuro ds004595.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-29, protocol as stated in docs/protocol.md.
#
# Text read: the full text as served by PubMed Central (PMC11104413, open access JATS, flattened),
# with main text, Methods and figure legends, and the supplement (Supplemental Table 1 and
# Supplemental Figure 1, PDF). The images of Figures 1 to 5 were not supplied. No expected value
# below comes from them, but the scale of their axes could not be checked.
#
# Code: the paper links no code repository. It says that all data and code are in the dataset
# itself (OpenNeuro ds004595). A reader does not open the dataset's files, so the code was NOT
# read. Every detail named as open below is open in the text. Where the deposited code settles
# one, that code is the paper's own and comes next after the Methods (protocol, Reader, step 2).
#
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
for f in transcripts/campbell-2023/*report.md; do echo "=== $f"; cat "$f"; echo; done
```

```
<persisted-output>
Output too large (39.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e99f35d7-c692-49b9-bfa0-4cf95d69c754/tool-results/bd4sm7lt9.txt

Preview (first 2KB):
=== transcripts/campbell-2023/author-report.md
Steps 1 to 6 are done for campbell-2023. The entry passes its checks with 0 errors, the notebook runs from a clean environment, and the handover package is built. Of 25 claims, 17 were reproduced, 3 partially reproduced, 3 not reproduced and 2 blocked. I have not verified my own work, and nothing is committed or pushed.

## 1. Outcomes

"Assumed" marks outcomes that rest on a stated assumption.

| Claim | Outcome | Key numbers (paper in brackets) |
|---|---|---|
| demographics-groups-matched | reproduced | smallest p .152 |
| audit-bdi-group-difference | reproduced | means 1.31, 10.59, 4.62, 11.44 |
| bdi-audit-correlation | partially reproduced | rho .388, p .046 (.445) |
| alcohol-image-ratings | blocked, data_missing | ratings not deposited |
| alcohol-ratings-audit-correlation | blocked, data_missing | ratings not deposited |
| fig2a-exploration-peaks-post-insertion | reproduced | .264 to .403 and .282 to .420 |
| fig2a-exploit-more-than-explore | not reproduced | .061, p .118 (.063, p .008) |
[... 13 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e99f35d7-c692-49b9-bfa0-4cf95d69c754/tool-results/b0ppva6t5.txt",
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
[... 599 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e99f35d7-c692-49b9-bfa0-4cf95d69c754/tool-results/barhji8c9.txt",
 "allow_large": true
}
```

```
1	schema_version: 3
2	id: campbell-2023-01
3	datasets:
4	- archive: openneuro
5	  id: ds004595
6	  version: 1.0.0
7	  doi: 10.18112/openneuro.ds004595.v1.0.0
8	  relation: primary
9	paper: doi:10.5334/cpsy.96
10	date: '2026-12-29'
11	entry: campbell-2023
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 1202 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e99f35d7-c692-49b9-bfa0-4cf95d69c754/tool-results/bynewgz0d.txt",
 "allow_large": true
}
```

```
1	# Claims for Campbell et al. (2023), "Electrophysiological Markers of Aberrant Cue-Specific
2	# Exploration in Hazardous Drinkers", Computational Psychiatry 7(1), doi:10.5334/cpsy.96, on
3	# OpenNeuro ds004595.
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
5	# 2026-12-29, protocol as stated in docs/protocol.md.
6	#
7	# Text read: the full text as served by PubMed Central (PMC11104413, open access JATS, flattened),
8	# with main text, Methods and figure legends, and the supplement (Supplemental Table 1 and
9	# Supplemental Figure 1, PDF). The images of Figures 1 to 5 were not supplied. No expected value
10	# below comes from them, but the scale of their axes could not be checked.
11	#
12	# Code: the paper links no code repository. It says that all data and code are in the dataset
13	# itself (OpenNeuro ds004595). A reader does not open the dataset's files, so the code was NOT
14	# read. Every detail named as open below is open in the text. Where the deposited code settles
15	# one, that code is the paper's own and comes next after the Methods (protocol, Reader, step 2).
16	#
17	# Data the paper used: 53 participants, 27 hazardous drinkers (HD, 15 female, AUDIT > 7 for men
18	# and > 6 for women, recruited from ABQDrinQ) and 26 controls (15 female, AUDIT < 4), left from
19	# 30 and 28 recruited after five exclusions (one control with a high AUDIT score on the day, two
20	# with poor EEG, two outliers at SD >= 3 on the outcome measures). The groups of the last four
[... 820 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e99f35d7-c692-49b9-bfa0-4cf95d69c754/tool-results/bd4sm7lt9.txt",
 "allow_large": true
}
```

```
1	=== transcripts/campbell-2023/author-report.md
2	Steps 1 to 6 are done for campbell-2023. The entry passes its checks with 0 errors, the notebook runs from a clean environment, and the handover package is built. Of 25 claims, 17 were reproduced, 3 partially reproduced, 3 not reproduced and 2 blocked. I have not verified my own work, and nothing is committed or pushed.
3	
4	## 1. Outcomes
5	
6	"Assumed" marks outcomes that rest on a stated assumption.
7	
8	| Claim | Outcome | Key numbers (paper in brackets) |
9	|---|---|---|
10	| demographics-groups-matched | reproduced | smallest p .152 |
11	| audit-bdi-group-difference | reproduced | means 1.31, 10.59, 4.62, 11.44 |
12	| bdi-audit-correlation | partially reproduced | rho .388, p .046 (.445) |
13	| alcohol-image-ratings | blocked, data_missing | ratings not deposited |
14	| alcohol-ratings-audit-correlation | blocked, data_missing | ratings not deposited |
15	| fig2a-exploration-peaks-post-insertion | reproduced | .264 to .403 and .282 to .420 |
16	| fig2a-exploit-more-than-explore | not reproduced | .061, p .118 (.063, p .008) |
17	| fig2a-explore-more-than-worst | partially reproduced | .119, p < .001 (.064) |
18	| fig2b-group-cue-interaction | reproduced | -.424; -.469 with ties left out (-.416) |
19	| fig2b-hd-explore-alcohol | reproduced | -.237; -.226 with ties left out (-.208) |
20	| fig2b-controls-explore-nonalcohol | reproduced | .186; .243 with ties left out (.208) |
[... 440 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
def w(o):
    if isinstance(o,dict):
        if any(isinstance(v,str) and 'ds004595' in v for v in o.values()): print(json.dumps(o,indent=1)[:2500])
        for k,v in o.items():
            if 'ds004595' in str(k): print(k,json.dumps(v)[:2500])
            w(v)
    elif isinstance(o,list):
        for v in o: w(v)
w(d)
E
cat summaries/README.md summaries/abramson-2023-01.md summaries/aksenov-2026-01.md summaries/adams-2017-01.md; head -5 docs/pilot-notes/knierim-2000-02.md; ls docs/pilot-notes/campbell* summaries/campbell* ; git status --short; grep -rhi "campbell" targets/*.json | head -5 | cut -c1-400; grep -n -i "author.*Campbell\|Campbell,\|Campbell E" transcripts/campbell-2023/claims.md transcripts/campbell-2023/author.md entries/campbell-2023/README.md | head
```

```
# Attempt summaries

One file per attempt, `summaries/<attempt id>.md`: a paragraph of at most five sentences, written by the recorder (docs/agents/recorder.md, step 2) and shown at the top of the dataset's page.
The paper's main finding held up in this data: whether a hippocampal cell codes time or distance depends on whether the rat ran for a fixed time or a fixed distance. Time cells dominated fixed-time sessions as reported, and distance cells were the majority in fixed-distance sessions, though at 60% against the paper's 67%. The comparison with shuffled session types was not significant once long runs were truncated as the paper describes, most likely because the authors' script did not apply that limit to fixed-distance runs. The reported best threshold for separating session types was narrowly missed, and the paper leaves open how cells were selected. Three of the paper's sessions are missing from the dataset.
The paper's main findings mostly hold up in this data: more rabbit cortex experiments have a neuron correlated with tissue PO2 than surrogate experiments give by chance, only delta of seven LFP bands exceeds chance, and participating neuron clusters predict PO2 better. The delta result needed each LFP file's bands paired with their own recording's PO2, as the deposited files pair them with another experiment's. The single-neuron counts match only in part, as the paper leaves the defining time window open, and the cluster result cannot separate participation from cluster size. The model of how much synchrony multi-unit activity needs did not reproduce under the reading taken. Bulk activity was tested without multi-unit data, which is not deposited.
The paper's main finding, near-perfect detection of early Parkinson's disease from keystroke timing, did not hold up in this data. On the 53 Tappy participants the classifier was at chance with pre-processing kept inside the cross-validation folds, and its best accuracy, 83%, came only when test participants 
[... 28 more lines not kept]
```

**Agent calls Bash**

```bash
grep -c ds004595 targets/dandisets.json; grep -rl ds004595 targets | head; grep -o '"id": "[^"]*"' targets/dandisets.json | grep -vi '"0' | head -5; head -c 1200 targets/dandisets.json; git log -5 --format='%h %s' ; git status --short summaries docs
```

```
0
targets/openneuro.json
{
 "schema_version": 1,
 "generated": "2026-12-21T00:16:19+00:00",
 "source": "https://api.dandiarchive.org/api",
 "counts": {
  "public_dandisets": 698,
  "with_a_paper": 425,
  "with_a_published_version": 376,
  "papers": 411,
  "converted_by_catalystneuro": 52
 },
 "targets": [
  {
   "dandiset": "000003",
   "name": "Physiological Properties and Behavioral Correlates of Hippocampal Granule Cells and Mossy Cells",
   "published_version": "0.261122.2143",
   "asset_count": 101,
   "size_gb": 1887.65,
[... 26 more lines not kept]
```

**Agent calls Bash**

```bash
cat > docs/pilot-notes/campbell-2023-01.md <<'E'
# campbell-2023, Campbell et al. 2023

Seventeen claims reproduced on the dataset, three partially and three not
reproduced, and two are blocked for missing data. Nine outcomes rest on an
assumption: `fig2c-hd-higher-alcohol-bonus` on taking the p-value without the
correction the Methods state, and the eight P3 claims on automatic rules in
place of the authors' visual rejection of EEG data and on the two variables of
the outlier rule. Both verification rounds agreed with all 25 outcomes and
nothing was proposed after the second, so there was no third round. It pins
version 1.0.0, the only one published. The paper, Campbell et al.,
"Electrophysiological Markers of Aberrant Cue-Specific Exploration in Hazardous
Drinkers" (Computational Psychiatry 7(1), doi:10.5334/cpsy.96), records EEG
while 27 hazardous drinkers and 26 controls play a three-armed bandit with
alcohol and non-alcohol images, and reports that hazardous drinkers explore
novel alcohol cues more, give them a higher exploration BONUS in a POMDP model,
and show P3a and P3b amplitudes related to choice and to the model's values.
The claims were written from the full text and the supplement, without the
images of Figures 1 to 5 and without reading the deposited code. Every claim
could be tested except the two on the pleasantness ratings of the images. The
group by cue type interaction in exploration is -0.469 with tied alternatives
left out and -0.424 with either tied image as best, against -0.416, and all 20
readings by the type of the inserted image are within tolerance; by the type of
the chosen image the effect is absent. The model claims are a recomputation from
the authors' own trial table, with weights equal to the deposited ones to 4e-05.
The BONUS interaction (-0.126, p .041) is fragile, as leaving out one participant
puts p above .05 in 18 of 53 cases and separate fits per cue type reverse it, and
the higher BONUS for alcohol cues in hazardous drinkers has p .032 uncorrected
and .064 corrected. Participants did not choose the best alternative
significantly more often than the novel image under any reading (0.061, p .118,
in the one nearest the paper, against 0.063, p .008); the novel image against
the worst alternative (0.119 against 0.064) and the correlation of BDI with
AUDIT (rho 0.388 against 0.445) are partial, being significant but outside
tolerance. The two claims of Figure 3 are not reproduced: the three-way
interaction with P3a is 0.112 (p .179) against 0.155, and significant in none of
47 readings or 360 further ones. The rebuilt P3a correlates at 0.66 with the
deposited one, which with the choices rebuilt here gives 0.156 (p .041), so the
record calls these failures no strong evidence against the finding, and every P3
outcome a limited test. BONUS is related more strongly to P3a for alcohol cues,
in hazardous drinkers only, and IEV to P3b as reported, but none of these holds
with the insertion trial as the pre-insertion trial, and the P3b result is not
significant with the authors' own component numbers (p .117), which leave the
blinks in 14 participants. `fig4-iev-p3a-three-way` is partial at -0.322, just
outside the limit of -0.309, and would be met in full without any outlier
removal, which is what the authors' code ends up with. Round 1 found that the
tuning constant of the robust model had been chosen to match the printed
standard errors, that several conclusions hang on the correction, the outlier
rule and the cue type, and that blink removal had not been checked; in reply the
constant was read from the source of robustlmm, which corrected a wrong
statement about its default, a new blink rule was chosen before any claim was
run with it, and 848 further models were run, with no outcome changed. Round 2
found sentences the outputs did not support, among them that both Figure 3
estimates have the finding's direction, where the contrast between groups is
-0.023, and these were corrected. The author asked a reader no questions. The
author's session ran from 14:35 to 16:45 UTC, and the notebook took 276 s at
first and about 17 minutes at the end. One draft run outside the notebook took
55 minutes because a test script set the thread limit too late.

The model value files `code/Model/<Original_ID>_aud_pomdp_itrl_values.txt` end
with rows of another participant in 47 of the 53 participants' files, up to 34
rows, with nothing to mark them, and their BONUS columns of options 1 and 2 are
swapped against the order given in the script's comment (critical); no outcome
uses these files. The pleasantness ratings of the 36 images are not in the
dataset, though the paper says all its data are, which blocks two claims
(major). In sub-026, sub-027 and sub-028 each event code above 15 is split into
two rows, so an analysis by `trial_type` finds no cues and counts missed
responses as button presses (major). The events do not say which images were
shown, their cue type, their reward probability or whether one was newly
inserted; this is only in `code/Model/model_dat_aud_bandit.csv`, which no
description links to the events, though by order the two agree on every
response, image and outcome (major). In the authors' analysis table,
`megadf_long.csv`, 37 of 50 columns are named in no README, JSON file or script,
and `pexploit_postins`, half of the main behavioural measure, is not obtained
from the trials by any of five readings of ties (best correlation 0.89) (major).
In six recordings (sub-004, sub-005 and sub-020 to sub-023) the eye channels are
named FT9 and FT10 and the mastoid channels TP9 and TP10, with scalp positions
(major). What was rejected from the EEG is deposited only in part, with no list
of rejected epochs and with component numbers of decompositions that are not in
the dataset, so the paper's P3 amplitudes cannot be rebuilt exactly (major). The
other findings on the data are minor: `AUD_allsubspomdpparamfit.csv` has shifted
lines; the EEG sidecars give the ground as AFz, which is also a recorded channel,
and count all 66 channels as MISC; 9 of the 27 hazardous drinkers have an AUDIT
score at or below the paper's criterion for the group, the lowest 3, and the
files do not say which of two scorings they hold; and the model fit of
participant 10615 in the authors' table is that of participant 10617. The
deposited code departs from the paper in several places: the R script takes the
P3 of the insertion trial where the printed results come from the post-insertion
trial, the ERP script overwrites the averages without outliers by averages of
all trials, the model fit applies the non-alcohol weights to alcohol images,
which gives the printed SD of 0.267 where the fitted weights give 0.185, no false
discovery rate correction is requested, and the ERPs are sorted by the inserted
cue type where the Results say "chosen cue type". In the paper, the BONUS by P3a
result for hazardous drinkers is printed as b = 0.04, SE = 0.037, p = 0.003,
which cannot all hold, the estimate and SE being those of controls; the contrasts
0.133 and 0.171 are described as between groups but are within hazardous
drinkers; and Supplemental Figure 1A and 1B do not match the trial data or
Figure 2B. The questions put to the paper's authors are which electrodes, epochs
and components were removed, by what rule, and which trials the Mahalanobis rule
removed, on which two variables; how the best alternative was chosen when two
images tied (31.8% of insertions), whether trials without a response counted and
which values went into the t-tests of Figure 2A; and whether the printed p-values
of the paired comparisons are corrected.

The author's points on the protocol: "reproduced if any reading matches" and
"adopt the best-supported reading" can conflict, and the first was used only
where the criterion says so; the Methods come first, but the printed p-values
show that the stated correction was not applied, and the printed version was
adopted as an assumption; it does not say whether the authors' derived tables
inside the dataset can decide an outcome, and they were used only as checks; it
offers `not_runnable` for software that cannot be installed but does not mention
reimplementing the method, and the R estimator was written in Python and checked
against the printed numbers; it is unclear whether a choice settled by deposited
code counts as assumed, and those were not marked; `measured` is undefined when
no reading matches, and the reading nearest the paper was recorded; the seed
rules do not cover a fully deterministic analysis, and it was stated that none
are used; the handover tool removes only the Result cells, so interpretation
elsewhere reaches the first verifier, and one such paragraph was moved into a
Result cell; and "Step 6" can mean step 1.6 or the handover step.
E
cat > summaries/campbell-2023-01.md <<'E'
The paper's main behavioural finding held up in this data: hazardous drinkers explored novel alcohol cues more than controls did. Their higher modelled exploration bonus for alcohol cues also reproduced, but only without the multiple-comparison correction the Methods state. The link between exploring alcohol cues and a larger P3a in hazardous drinkers did not reproduce, most likely because the P3a had to be rebuilt without a full record of the EEG data the authors rejected. With the same rebuilt EEG, the P3a tracked the exploration bonus more strongly for alcohol cues in hazardous drinkers only, as reported. Whether hazardous drinkers rate alcohol images as more pleasant could not be tested, as the ratings are not in the dataset.
E
wc -w summaries/campbell-2023-01.md; wc docs/pilot-notes/campbell-2023-01.md; grep -nwi "rather\|—" docs/pilot-notes/campbell-2023-01.md summaries/campbell-2023-01.md; awk 'length>82' docs/pilot-notes/campbell-2023-01.md; git status --short docs summaries
```

```
118 summaries/campbell-2023-01.md
 117 1469 8771 docs/pilot-notes/campbell-2023-01.md
?? docs/pilot-notes/campbell-2023-01.md
?? summaries/campbell-2023-01.md
```

**Agent**

# campbell-2023, Campbell et al. 2023

Seventeen claims reproduced on the dataset, three partially and three not reproduced, and two are blocked for missing data. Nine outcomes rest on an assumption: `fig2c-hd-higher-alcohol-bonus` on taking the p-value without the correction the Methods state, and the eight P3 claims on automatic rules in place of the authors' visual rejection of EEG data and on the two variables of the outlier rule. Both verification rounds agreed with all 25 outcomes and nothing was proposed after the second, so there was no third round. It pins version 1.0.0, the only one published. The paper, Campbell et al., "Electrophysiological Markers of Aberrant Cue-Specific Exploration in Hazardous Drinkers" (Computational Psychiatry 7(1), doi:10.5334/cpsy.96), records EEG while 27 hazardous drinkers and 26 controls play a three-armed bandit with alcohol and non-alcohol images, and reports that hazardous drinkers explore novel alcohol cues more, give them a higher exploration BONUS in a POMDP model, and show P3a and P3b amplitudes related to choice and to the model's values. The claims were written from the full text and the supplement, without the images of Figures 1 to 5 and without reading the deposited code. Every claim could be tested except the two on the pleasantness ratings of the images. The group by cue type interaction in exploration is -0.469 with tied alternatives left out and -0.424 with either tied image as best, against -0.416, and all 20 readings by the type of the inserted image are within tolerance; by the type of the chosen image the effect is absent. The model claims are a recomputation from the authors' own trial table, with weights equal to the deposited ones to 4e-05. The BONUS interaction (-0.126, p .041) is fragile, as leaving out one participant puts p above .05 in 18 of 53 cases and separate fits per cue type reverse it, and the higher BONUS for alcohol cues in hazardous drinkers has p .032 uncorrected and .064 corrected. Participants did not choose the best alternative significantly more often than the novel image under any reading (0.061, p .118, in the one nearest the paper, against 0.063, p .008); the novel image against the worst alternative (0.119 against 0.064) and the correlation of BDI with AUDIT (rho 0.388 against 0.445) are partial, being significant but outside tolerance. The two claims of Figure 3 are not reproduced: the three-way interaction with P3a is 0.112 (p .179) against 0.155, and significant in none of 47 readings or 360 further ones. The rebuilt P3a correlates at 0.66 with the deposited one, which with the choices rebuilt here gives 0.156 (p .041), so the record calls these failures no strong evidence against the finding, and every P3 outcome a limited test. BONUS is related more strongly to P3a for alcohol cues, in hazardous drinkers only, and IEV to P3b as reported, but none of these holds with the insertion trial as the pre-insertion trial, and the P3b result is not significant with the authors' own component numbers (p .117), which leave the blinks in 14 participants. `fig4-iev-p3a-three-way` is partial at -0.322, just outside the limit of -0.309, and would be met in full without any outlier removal, which is what the authors' code ends up with. Round 1 found that the tuning constant of the robust model had been chosen to match the printed standard errors, that several conclusions hang on the correction, the outlier rule and the cue type, and that blink removal had not been checked; in reply the constant was read from the source of robustlmm, which corrected a wrong statement about its default, a new blink rule was chosen before any claim was run with it, and 848 further models were run, with no outcome changed. Round 2 found sentences the outputs did not support, among them that both Figure 3 estimates have the finding's direction, where the contrast between groups is -0.023, and these were corrected. The author asked a reader no questions. The author's session ran from 14:35 to 16:45 UTC, and the notebook took 276 s at first and about 17 minutes at the end. One draft run outside the notebook took 55 minutes because a test script set the thread limit too late.

The model value files `code/Model/<Original_ID>_aud_pomdp_itrl_values.txt` end with rows of another participant in 47 of the 53 participants' files, up to 34 rows, with nothing to mark them, and their BONUS columns of options 1 and 2 are swapped against the order given in the script's comment (critical); no outcome uses these files. The pleasantness ratings of the 36 images are not in the dataset, though the paper says all its data are, which blocks two claims (major). In sub-026, sub-027 and sub-028 each event code above 15 is split into two rows, so an analysis by `trial_type` finds no cues and counts missed responses as button presses (major). The events do not say which images were shown, their cue type, their reward probability or whether one was newly inserted; this is only in `code/Model/model_dat_aud_bandit.csv`, which no description links to the events, though by order the two agree on every response, image and outcome (major). In the authors' analysis table, `megadf_long.csv`, 37 of 50 columns are named in no README, JSON file or script, and `pexploit_postins`, half of the main behavioural measure, is not obtained from the trials by any of five readings of ties (best correlation 0.89) (major). In six recordings (sub-004, sub-005 and sub-020 to sub-023) the eye channels are named FT9 and FT10 and the mastoid channels TP9 and TP10, with scalp positions (major). What was rejected from the EEG is deposited only in part, with no list of rejected epochs and with component numbers of decompositions that are not in the dataset, so the paper's P3 amplitudes cannot be rebuilt exactly (major). The other findings on the data are minor: `AUD_allsubspomdpparamfit.csv` has shifted lines; the EEG sidecars give the ground as AFz, which is also a recorded channel, and count all 66 channels as MISC; 9 of the 27 hazardous drinkers have an AUDIT score at or below the paper's criterion for the group, the lowest 3, and the files do not say which of two scorings they hold; and the model fit of participant 10615 in the authors' table is that of participant 10617. The deposited code departs from the paper in several places: the R script takes the P3 of the insertion trial where the printed results come from the post-insertion trial, the ERP script overwrites the averages without outliers by averages of all trials, the model fit applies the non-alcohol weights to alcohol images, which gives the printed SD of 0.267 where the fitted weights give 0.185, no false discovery rate correction is requested, and the ERPs are sorted by the inserted cue type where the Results say "chosen cue type". In the paper, the BONUS by P3a result for hazardous drinkers is printed as b = 0.04, SE = 0.037, p = 0.003, which cannot all hold, the estimate and SE being those of controls; the contrasts 0.133 and 0.171 are described as between groups but are within hazardous drinkers; and Supplemental Figure 1A and 1B do not match the trial data or Figure 2B. The questions put to the paper's authors are which electrodes, epochs and components were removed, by what rule, and which trials the Mahalanobis rule removed, on which two variables; how the best alternative was chosen when two images tied (31.8% of insertions), whether trials without a response counted and which values went into the t-tests of Figure 2A; and whether the printed p-values of the paired comparisons are corrected.

The author's points on the protocol: "reproduced if any reading matches" and "adopt the best-supported reading" can conflict, and the first was used only where the criterion says so; the Methods come first, but the printed p-values show that the stated correction was not applied, and the printed version was adopted as an assumption; it does not say whether the authors' derived tables inside the dataset can decide an outcome, and they were used only as checks; it offers `not_runnable` for software that cannot be installed but does not mention reimplementing the method, and the R estimator was written in Python and checked against the printed numbers; it is unclear whether a choice settled by deposited code counts as assumed, and those were not marked; `measured` is undefined when no reading matches, and the reading nearest the paper was recorded; the seed rules do not cover a fully deterministic analysis, and it was stated that none are used; the handover tool removes only the Result cells, so interpretation elsewhere reaches the first verifier, and one such paragraph was moved into a Result cell; and "Step 6" can mean step 1.6 or the handover step.

---

The paper's main behavioural finding held up in this data: hazardous drinkers explored novel alcohol cues more than controls did. Their higher modelled exploration bonus for alcohol cues also reproduced, but only without the multiple-comparison correction the Methods state. The link between exploring alcohol cues and a larger P3a in hazardous drinkers did not reproduce, most likely because the P3a had to be rebuilt without a full record of the EEG data the authors rejected. With the same rebuilt EEG, the P3a tracked the exploration bonus more strongly for alcohol cues in hazardous drinkers only, as reported. Whether hazardous drinkers rate alcohol images as more pleasant could not be tested, as the ratings are not in the dataset.

## End of run

12 turns, 1 minutes, $1.18 at API prices, result: success.
