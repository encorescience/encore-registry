# lee-2026 · recorder · run 51789621296

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5 | while read f; do echo "== $f"; cat "$f"; done; python tools/readme_row.py lee-2026; ls -la transcripts/lee-2026 summaries | tail -n 40; wc -c attempts/lee-2026-01.yaml claims/lee-2026.yaml; python -c "
import json
d=json.load(open('targets/dandisets.json'))
def w(x):
  if isinstance(x,dict):
    if any(isinstance(v,str) and '001958' in v for v in x.values()): print(json.dumps(x,indent=1)[:4000]);return
    for k,v in x.items():
      if '001958' in k: print(k,json.dumps(v,indent=1)[:4000])
      else: w(v)
  elif isinstance(x,list):
    for v in x: w(v)
w(d)"
```

**Agent calls Read**

```json
{
 "file_path": "attempts/lee-2026-01.yaml",
 "allow_large": true
}
```

```
<persisted-output>
Output too large (39.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/79c73a61-5f9b-4e6d-97c8-07507719f4e4/tool-results/bjty65lfu.txt

Preview (first 2KB):
== docs/pilot-notes/adams-2017-01.md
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

**Agent calls Read**

```json
{
 "file_path": "claims/lee-2026.yaml",
 "allow_large": true
}
```

**Agent calls Read**

```json
{
 "file_path": "transcripts/lee-2026/author-report.md",
 "allow_large": true
}
```

```
1	# Claims for Lee, Adenekan, Gao, Zhou, Hernandez, Yorita, Haque, Kay, Scanziani & Frank (2026),
2	# "A cognitive representation in primary visual cortex modulated by vision", bioRxiv,
3	# doi:10.64898/2026.08.29.748029.
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-25,
5	# protocol as stated in docs/protocol.md.
6	#
7	# Text read. The bioRxiv preprint posted September 3, 2026 (a preprint, not a version of record),
8	# full text with figure legends, Materials and Methods, and the supplementary figures S1 to S8 with
9	# their legends (repeated in a separate supplement PDF). Numbers and significance marks that are
10	# printed only inside figure panels were read from the panels; claims that rest on one say so.
11	#
12	# Code read. https://github.com/khl02007/v1ca1 at commit 9899abb8c6399800a8b9ce8e1a87cc847a1771fc
13	# (2026-11-04, the head of the default branch). It differs from the last commit before the preprint
14	# (b8683524, 2026-08-28) only in the brain-region assignment of L12 multiday sessions and its test.
15	# It holds the analysis modules (src/v1ca1/task_progression, ripple, signal_dim, motor), the
16	# database pipeline with the parameter presets of the manuscript (src/v1ca1/spyglass/table_specs.py
17	# and populate_figures.py), and the figure builders with the published panels
18	# (src/v1ca1/paper_figures, paper_figures/output/spyglass). The paper also names a Zenodo archive
19	# of the code (10.5281/zenodo.22155663) and two Docker images, which were not opened.
20	#
[... 612 more lines not kept]
```

```
1	schema_version: 3
2	id: lee-2026-01
3	datasets:
4	- archive: dandi
5	  id: 001958
6	  version: 0.260829.0404
7	  doi: 10.48324/dandi.001958/0.260829.0404
8	  relation: primary
9	paper: doi:10.64898/2026.08.29.748029
10	date: '2026-12-25'
11	entry: lee-2026
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 1048 more lines not kept]
```

```
1	The reproduction attempt on Lee et al. 2026 is finished and handed over: 23 of 29 claims reproduced, 5 partially, 1 not, none blocked. All four notebooks ran in the locked environment, `check` gives 0 errors, and nothing is committed.
2	
3	## 1. Outcomes
4	
5	| Claim | Outcome | Result |
6	|---|---|---|
7	| recorded-neurons | reproduced | 1262 V1 and 429 CA1 units |
8	| figs1b-dark-active-fraction | reproduced | 73.4% |
9	| fig1b-visual-example | reproduced | all conditions met |
10	| figs1c-tuning-stability | reproduced | 0.58 in V1, 0.68 in CA1 (first of four readings) |
11	| fig1c-path-invariant-examples | reproduced | both cells |
12	| fig1d-same-turn-sequences | reproduced | 800 units |
13	| fig1e-beyond-motor | reproduced, seed sensitive | 98.3%, median 0.077 bits/spike |
14	| fig1f-beyond-allocentric-place | reproduced | 92.7%, median 0.050 |
15	| fig1f-beyond-distance | reproduced | 94.8%, median 0.033 |
16	| fig1g-cross-path-decoding | reproduced | 0.052, 0.223, 0.119 |
17	| fig2a-gain-examples | reproduced | 7 of 8 cells |
18	| fig2b-tuning-location-preserved | reproduced | median 0.460 |
19	| fig2c-pii-correlated | reproduced | R squared 0.368 |
20	| fig2c-pii-lower-in-light | reproduced | 88.1% of neurons |
[... 66 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/79c73a61-5f9b-4e6d-97c8-07507719f4e4/tool-results/bjty65lfu.txt",
 "allow_large": true
}
```

```
1	== docs/pilot-notes/adams-2017-01.md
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
[... 561 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/lee-2026; ls -la; for f in $(ls *-report.md | grep -v author-report); do echo "=== $f"; cat $f; done | head -c 28000
```

```
total 1044
drwxr-xr-x   2 runner runner   4096 Dec 25 13:09 .
drwxr-xr-x 516 runner runner  20480 Dec 25 13:09 ..
-rw-r--r--   1 runner runner   1865 Dec 25 13:09 answer-report.md
-rw-r--r--   1 runner runner  17236 Dec 25 13:09 answer.md
-rw-r--r--   1 runner runner   2774 Dec 25 13:09 author-answers-report.md
-rw-r--r--   1 runner runner  36953 Dec 25 13:09 author-answers.md
-rw-r--r--   1 runner runner   5871 Dec 25 13:09 author-report.md
-rw-r--r--   1 runner runner   3376 Dec 25 13:09 author-revise-1-report.md
-rw-r--r--   1 runner runner 150530 Dec 25 13:09 author-revise-1.md
-rw-r--r--   1 runner runner   2591 Dec 25 13:09 author-revise-2-report.md
-rw-r--r--   1 runner runner  99188 Dec 25 13:09 author-revise-2.md
-rw-r--r--   1 runner runner 435854 Dec 25 13:09 author.md
-rw-r--r--   1 runner runner   2853 Dec 25 13:09 claims-check-report.md
-rw-r--r--   1 runner runner  45778 Dec 25 13:09 claims-check.md
-rw-r--r--   1 runner runner   2542 Dec 25 13:09 claims-report.md
-rw-r--r--   1 runner runner 103017 Dec 25 13:09 claims.md
-rw-r--r--   1 runner runner  11766 Dec 25 13:09 verifier-1-report.md
-rw-r--r--   1 runner runner  44157 Dec 25 13:09 verifier-1.md
-rw-r--r--   1 runner runner  11140 Dec 25 13:09 verifier-2-report.md
[... 284 more lines not kept]
```

**Agent calls Bash**

```bash
cat verifier-2-report.md; cd  for f in $(git log --diff-filter=A --name-only --format= -- summaries | head -n 3); do echo "== $f"; cat $f; done; ls -la docs/pilot-notes/lee-2026* summaries/lee-2026*; git status --short
```

```
# Round 2 verification report, lee-2026-01

Cells are given as notebook.cell, counted from 0 in the current notebooks. The claims file has 29 claims. The attempt record has 29 outcomes: 24 reproduced and 5 partially reproduced. `docs/protocol.md`, `questions/lee-2026.yaml` and the transcripts are not in my directory.

## 1. Outcomes and assumptions

**I agree with all 29 stated outcomes.**

| Claim | Stated outcome | Basis |
|---|---|---|
| recorded-neurons | reproduced | 1.18; SDs match in the sample form only |
| figs1b-dark-active-fraction | reproduced | 1.21; 0.734 and 0.266 |
| fig1b-visual-example | reproduced | 1.24 |
| figs1c-tuning-stability | reproduced | 1.27; reading (a) only |
| fig1c-path-invariant-examples | reproduced | 1.30 |
| fig1d-same-turn-sequences | reproduced | 1.33; pooled and averaged, but only L15 on its own |
| fig1e-beyond-motor | reproduced | 2.5; now n 799, 0.985, 0.0794, all five seeds pass |
| fig1f-beyond-allocentric-place, fig1f-beyond-distance | reproduced | 1.37, 1.40; all seeds pass |
| fig1g-cross-path-decoding | reproduced | 1.43; L19 p 0.0091 to 0.0099 against a bound of 0.01 |
| fig2a-gain-examples | reproduced | 1.47; 7 of 8 |
[... 131 more lines not kept]
```

**Agent calls Bash**

```bash
cat > docs/pilot-notes/lee-2026-01.md <<'EOF'
# lee-2026, Lee et al. 2026

Twenty-four claims reproduced on the dataset and five partially, with none not
reproduced and none blocked. Five outcomes rest on an assumption:
`fig2a-gain-examples`, `fig2c-pii-lower-in-light` and `figs7ab-ripple-modulation`
on cuts the claims file reads into the words "often", "many" and "weak",
`figs5b-motor-similar` on a median correlation of 0.5 as the bar for "similar",
and `fig4a-distinct-coactive-subsets` on the groups drawn in the panel as the
measure of distinct subsets. Three more are seed sensitive. The first
verification round agreed with 28 of the 29 outcomes and gave `figs6c-three-way`
as partially reproduced, since three of its five seeds miss the tolerance; the
author kept reproduced, as the protocol judges a claim under its own seed. The
second round agreed with all 29, and nothing was proposed after it, so there was
no third round. It pins version 0.260829.0404. The paper, Lee, Adenekan, Gao,
Zhou, Hernandez, Yorita, Haque, Kay, Scanziani and Frank, "A cognitive
representation in primary visual cortex modulated by vision" (bioRxiv,
doi:10.64898/2026.08.29.748029), records V1 and CA1 in four rats on a W-maze in
light and darkness, and reports that V1 neurons in the dark encode progression
along a path in a form shared by paths with the same turn direction, that visual
stimuli modulate this tuning as a multiplicative gain, and that CA1 activity in
ripples predicts the V1 neurons that carry it. The claims were written from the
preprint and its supplement, and the paper's code (khl02007/v1ca1) was read for
method details but not run. All 29 claims could be tested; ripples were taken
from the deposited intervals and not detected again. The Figure 1 claims all
reproduce: the path-invariant model beats the motor model in 98.5% of 799 units,
allocentric place in 92.7% and distance in 94.8% of 800, and cross-path decoding
gives median errors of 0.052, 0.223 and 0.119. The location of tuning is kept in
light (median overlap 0.466 at zero shift). The multiplicative model is better
than the independent one for 74.2% of 766 neurons and than the additive one for
91.9%, as in the paper, but the median gains are 0.082 and 1.21 bits/spike
against 0.07 and 0.90, so both claims are partial; the medians follow a ridge and
a number of splines that cross-validation barely separates, and with the
authors' settings and the gain moved without the light offset delta, as their
code does, they are 0.065 and 0.849, within tolerance.
`figs6ab-consistent-across-animals` holds in 31 of 32 combinations, and in all 32
without delta. `figs4a-cross-path-worse-in-light` has the right direction in every
rat, but p is 0.006 in L19 against a bound of 1e-4, and at most 3e-5 in every rat
with the units active in light that the authors' deposited decoding uses.
`fig4e-dark-active-better-predicted` gives p = 0.017 against 0.01. CA1 predicts
54.4% of 992 V1 units. Several reproduced outcomes carry limits the record
states: the rule for Figure 4A cannot fail (it is met in 20 of 20 runs with no
relation between V1 and CA1) and is no evidence for distinct subsets, the motor
variables are similar in the shape of their profiles and not in size, and
`fig4e-dark-active-enriched` and `fig4f-predictable-more-path-invariant` depend
on counting 270 units never entered into the ripple model as not predictable,
with p of 0.28 and 0.10 among the modelled units. The first of these two was not
reproduced at first; the author asked a reader about the comparison group, and
the criterion was amended to follow the paper's code, with the p-values of both
groups known, which made it reproduced. Round 1 also led to a corrected unit
selection for Figure 2B (2213 profiles from 767 neurons, where the paper has 2212
from 766), the Methods' selection for Figure 1E, the control for Figure 4A and
the measured chance level of the Figure 4D test. Round 2 found sentences the
outputs did not support, among them a wrong statement on delta for
`figs6c-three-way`, which were corrected, had three outcomes marked as assumed,
and left two questions for a reader in `questions/lee-2026.yaml`, on the source of
the fig. S6B percentages and the turn labels of the Figure 2 legend; neither
would change an outcome. In the first full run notebook 1 stopped when the DANDI
API sent a reply that was not JSON; retries were added and the second run passed.
The four notebooks took 49 min in the author's final run and about 47 min after
round 1.

One V1 neuron of L14 is deposited as two units: units 0 and 144 share about 99%
of their spikes within 0.1 ms, 64.7% at the identical time, are listed on
different shanks, and no column of the units table marks the pair (critical).
Sixteen further pairs of units share more than 30% of the smaller unit's spikes
(4 in L12, 10 in L14, 2 in L15), up to 85%, among them units 131 and 142 of L12,
which share 80% and 72% (major). The session file of L12 does not say which run
epoch was in light, with swapped stimuli or in darkness, and the conditions were
taken from the claims file, which has them from the paper's code (major). Seven
epochs have recordings but no position, five of them run epochs, and one is the
first of L15's two dark epochs, so only its second can be analysed (major). The
dark epoch of L12 has video at 30 frames/s where the Methods give 15, and the run
epochs last 20 to 28.5 min where the paper gives 25; L19's dark epoch is noted as
affected by 60 Hz noise without naming channels, units or times, though the
sorted units show no clear sign of it; the settings stored with the ripple times
lack the frequency band, the least duration and the detector's version; and the
dandiset has no related resource for the paper (all minor). In the paper, the
Methods move the multiplicative gain with delta while the printed numbers match
the deposited scores without it, the light decoding of Figure S4A uses other units
than the Methods say, and Figure S6C counts neuron and path pairs where the text
speaks of neurons. The shuffle test of Figure 4D draws a new permutation in every
fold and calls 9.5% of V1 units predicted when their responses have no relation to
CA1; one permutation for all folds gives 4.2%, and 48.0% of units predicted in
place of 54.4%. The paper does not say that the comparison groups of Figures 4E
and 4F include the 270 untested units, its mean of 316.5 V1 units per rat does not
fit its total of 1262, which gives 315.5, and the legend of Figure 2A swaps the
left-turn and right-turn pairs. Five questions are put to the paper's authors:
the denominator of the Figure S1C fractions, whether the dependence of the Figure
3C medians on nearly tied settings was examined, what measure supports similar
motor variables, what supports distinct subsets in Figure 4A, and what counts or
measures stand behind "often", "many" and "weak".

The author's points on the protocol: it gives no seed rule when several claims
use one fit, and the first claim's seeds were used; it does not say where the
summary goes when an entry has several notebooks, and the full table was put in
the last one; the severity table covers only a unit deposited as two and not
units that partly overlap; no finding kind fits files that differ from the
paper's stated rates, and `other`, about the data, was used; some criteria leave
gaps between outcomes, such as one number fitting and the other not, and their
wording was followed and explained in the notes; the use of the authors'
deposited results is not covered, and they served only as cross-checks; it is
unclear whether `assumed` applies when the claims file makes the assumption, and
it was set; and any edit to the entry forces every notebook to run again, even
after a failure in one.
EOF
cat > summaries/lee-2026-01.md <<'EOF'
Most of the paper's main findings held up in this data, some of them with limits. In darkness, V1 neurons encoded progress along a path in a form shared by same-turn paths, better than motor variables, place or distance explained. Light kept the location of this tuning, and a multiplicative gain model predicted most neurons best, but the size of its advantage did not match, as it depends on nearly tied model settings. Hippocampal CA1 activity during ripples predicted 54% of tested V1 neurons, though the link to dark-active, path-invariant neurons was not shown when only tested neurons were compared. The match on distinct V1 subsets for single CA1 neurons is no evidence for them, because the available test cannot fail.
EOF
wc -w summaries/lee-2026-01.md; grep -nE '—|–|[Rr]ather|\*\*' docs/pilot-notes/lee-2026-01.md summaries/lee-2026-01.md; awk 'length>85' docs/pilot-notes/lee-2026-01.md; git status --short docs summaries; cat docs/pilot-notes/lee-2026-01.md | wc -w
```

```
121 summaries/lee-2026-01.md
?? docs/pilot-notes/lee-2026-01.md
?? summaries/lee-2026-01.md
1324
```

**Agent calls Bash**

```bash
cat > summaries/lee-2026-01.md <<'EOF'
Most of the paper's main findings held up in this data, some of them with limits. In darkness, V1 neurons encoded progress along a path in a form shared by same-turn paths, which predicted their firing better than motor variables, place or distance alone. Light kept the location of this tuning, and a multiplicative gain model predicted most neurons best, but the size of its advantage did not match, as it depends on nearly tied model settings. Hippocampal CA1 activity during ripples predicted 54% of tested V1 neurons, though their link to dark-active, path-invariant neurons was not shown among tested neurons alone. The match on distinct V1 subsets for single CA1 neurons is no evidence, because the test cannot fail.
EOF
wc -w summaries/lee-2026-01.md; git status --short docs summaries
```

```
120 summaries/lee-2026-01.md
?? docs/pilot-notes/lee-2026-01.md
?? summaries/lee-2026-01.md
```

**Agent**

The notes are written. The summary is one word over its limit, so I'm trimming it.

**Agent calls Bash**

```bash
sed -i 's/, some of them with limits\././; s/motor variables, place or distance alone/motor variables alone, place or distance/' summaries/lee-2026-01.md; sed -i 's/^Most of the paper.s main findings held up in this data\./Most of the paper'"'"'s main findings held up in this data, some with limits./' summaries/lee-2026-01.md; wc -w summaries/lee-2026-01.md; cat docs/pilot-notes/lee-2026-01.md summaries/lee-2026-01.md
```

```
118 summaries/lee-2026-01.md
# lee-2026, Lee et al. 2026

Twenty-four claims reproduced on the dataset and five partially, with none not
reproduced and none blocked. Five outcomes rest on an assumption:
`fig2a-gain-examples`, `fig2c-pii-lower-in-light` and `figs7ab-ripple-modulation`
on cuts the claims file reads into the words "often", "many" and "weak",
`figs5b-motor-similar` on a median correlation of 0.5 as the bar for "similar",
and `fig4a-distinct-coactive-subsets` on the groups drawn in the panel as the
measure of distinct subsets. Three more are seed sensitive. The first
verification round agreed with 28 of the 29 outcomes and gave `figs6c-three-way`
as partially reproduced, since three of its five seeds miss the tolerance; the
author kept reproduced, as the protocol judges a claim under its own seed. The
second round agreed with all 29, and nothing was proposed after it, so there was
no third round. It pins version 0.260829.0404. The paper, Lee, Adenekan, Gao,
Zhou, Hernandez, Yorita, Haque, Kay, Scanziani and Frank, "A cognitive
representation in primary visual cortex modulated by vision" (bioRxiv,
doi:10.64898/2026.08.29.748029), records V1 and CA1 in four rats on a W-maze in
light and darkness, and reports that V1 neurons in the dark encode progression
along a path in a form shared by paths with the same turn direction, that visual
[... 86 more lines not kept]
```

**Agent**

I wrote both files and changed nothing else. Nothing is committed. The summary is 118 words in five sentences. The `catalystneuro` field for this dataset is empty, so the notes do not open with the conversion line.

**`docs/pilot-notes/lee-2026-01.md`**

# lee-2026, Lee et al. 2026

Twenty-four claims reproduced on the dataset and five partially, with none not
reproduced and none blocked. Five outcomes rest on an assumption:
`fig2a-gain-examples`, `fig2c-pii-lower-in-light` and `figs7ab-ripple-modulation`
on cuts the claims file reads into the words "often", "many" and "weak",
`figs5b-motor-similar` on a median correlation of 0.5 as the bar for "similar",
and `fig4a-distinct-coactive-subsets` on the groups drawn in the panel as the
measure of distinct subsets. Three more are seed sensitive. The first
verification round agreed with 28 of the 29 outcomes and gave `figs6c-three-way`
as partially reproduced, since three of its five seeds miss the tolerance; the
author kept reproduced, as the protocol judges a claim under its own seed. The
second round agreed with all 29, and nothing was proposed after it, so there was
no third round. It pins version 0.260829.0404. The paper, Lee, Adenekan, Gao,
Zhou, Hernandez, Yorita, Haque, Kay, Scanziani and Frank, "A cognitive
representation in primary visual cortex modulated by vision" (bioRxiv,
doi:10.64898/2026.08.29.748029), records V1 and CA1 in four rats on a W-maze in
light and darkness, and reports that V1 neurons in the dark encode progression
along a path in a form shared by paths with the same turn direction, that visual
stimuli modulate this tuning as a multiplicative gain, and that CA1 activity in
ripples predicts the V1 neurons that carry it. The claims were written from the
preprint and its supplement, and the paper's code (khl02007/v1ca1) was read for
method details but not run. All 29 claims could be tested; ripples were taken
from the deposited intervals and not detected again. The Figure 1 claims all
reproduce: the path-invariant model beats the motor model in 98.5% of 799 units,
allocentric place in 92.7% and distance in 94.8% of 800, and cross-path decoding
gives median errors of 0.052, 0.223 and 0.119. The location of tuning is kept in
light (median overlap 0.466 at zero shift). The multiplicative model is better
than the independent one for 74.2% of 766 neurons and than the additive one for
91.9%, as in the paper, but the median gains are 0.082 and 1.21 bits/spike
against 0.07 and 0.90, so both claims are partial; the medians follow a ridge and
a number of splines that cross-validation barely separates, and with the
authors' settings and the gain moved without the light offset delta, as their
code does, they are 0.065 and 0.849, within tolerance.
`figs6ab-consistent-across-animals` holds in 31 of 32 combinations, and in all 32
without delta. `figs4a-cross-path-worse-in-light` has the right direction in every
rat, but p is 0.006 in L19 against a bound of 1e-4, and at most 3e-5 in every rat
with the units active in light that the authors' deposited decoding uses.
`fig4e-dark-active-better-predicted` gives p = 0.017 against 0.01. CA1 predicts
54.4% of 992 V1 units. Several reproduced outcomes carry limits the record
states: the rule for Figure 4A cannot fail (it is met in 20 of 20 runs with no
relation between V1 and CA1) and is no evidence for distinct subsets, the motor
variables are similar in the shape of their profiles and not in size, and
`fig4e-dark-active-enriched` and `fig4f-predictable-more-path-invariant` depend
on counting 270 units never entered into the ripple model as not predictable,
with p of 0.28 and 0.10 among the modelled units. The first of these two was not
reproduced at first; the author asked a reader about the comparison group, and
the criterion was amended to follow the paper's code, with the p-values of both
groups known, which made it reproduced. Round 1 also led to a corrected unit
selection for Figure 2B (2213 profiles from 767 neurons, where the paper has 2212
from 766), the Methods' selection for Figure 1E, the control for Figure 4A and
the measured chance level of the Figure 4D test. Round 2 found sentences the
outputs did not support, among them a wrong statement on delta for
`figs6c-three-way`, which were corrected, had three outcomes marked as assumed,
and left two questions for a reader in `questions/lee-2026.yaml`, on the source of
the fig. S6B percentages and the turn labels of the Figure 2 legend; neither
would change an outcome. In the first full run notebook 1 stopped when the DANDI
API sent a reply that was not JSON; retries were added and the second run passed.
The four notebooks took 49 min in the author's final run and about 47 min after
round 1.

One V1 neuron of L14 is deposited as two units: units 0 and 144 share about 99%
of their spikes within 0.1 ms, 64.7% at the identical time, are listed on
different shanks, and no column of the units table marks the pair (critical).
Sixteen further pairs of units share more than 30% of the smaller unit's spikes
(4 in L12, 10 in L14, 2 in L15), up to 85%, among them units 131 and 142 of L12,
which share 80% and 72% (major). The session file of L12 does not say which run
epoch was in light, with swapped stimuli or in darkness, and the conditions were
taken from the claims file, which has them from the paper's code (major). Seven
epochs have recordings but no position, five of them run epochs, and one is the
first of L15's two dark epochs, so only its second can be analysed (major). The
dark epoch of L12 has video at 30 frames/s where the Methods give 15, and the run
epochs last 20 to 28.5 min where the paper gives 25; L19's dark epoch is noted as
affected by 60 Hz noise without naming channels, units or times, though the
sorted units show no clear sign of it; the settings stored with the ripple times
lack the frequency band, the least duration and the detector's version; and the
dandiset has no related resource for the paper (all minor). In the paper, the
Methods move the multiplicative gain with delta while the printed numbers match
the deposited scores without it, the light decoding of Figure S4A uses other units
than the Methods say, and Figure S6C counts neuron and path pairs where the text
speaks of neurons. The shuffle test of Figure 4D draws a new permutation in every
fold and calls 9.5% of V1 units predicted when their responses have no relation to
CA1; one permutation for all folds gives 4.2%, and 48.0% of units predicted in
place of 54.4%. The paper does not say that the comparison groups of Figures 4E
and 4F include the 270 untested units, its mean of 316.5 V1 units per rat does not
fit its total of 1262, which gives 315.5, and the legend of Figure 2A swaps the
left-turn and right-turn pairs. Five questions are put to the paper's authors:
the denominator of the Figure S1C fractions, whether the dependence of the Figure
3C medians on nearly tied settings was examined, what measure supports similar
motor variables, what supports distinct subsets in Figure 4A, and what counts or
measures stand behind "often", "many" and "weak".

The author's points on the protocol: it gives no seed rule when several claims
use one fit, and the first claim's seeds were used; it does not say where the
summary goes when an entry has several notebooks, and the full table was put in
the last one; the severity table covers only a unit deposited as two and not
units that partly overlap; no finding kind fits files that differ from the
paper's stated rates, and `other`, about the data, was used; some criteria leave
gaps between outcomes, such as one number fitting and the other not, and their
wording was followed and explained in the notes; the use of the authors'
deposited results is not covered, and they served only as cross-checks; it is
unclear whether `assumed` applies when the claims file makes the assumption, and
it was set; and any edit to the entry forces every notebook to run again, even
after a failure in one.

**`summaries/lee-2026-01.md`**

Most of the paper's main findings held up in this data, some with limits. In darkness, V1 neurons encoded progress along a path in a form shared by same-turn paths, which predicted their firing better than motor variables alone, place or distance. Light kept the location of this tuning, and a multiplicative gain model predicted most neurons best, but the size of its advantage did not match, as it depends on nearly tied model settings. Hippocampal CA1 activity during ripples predicted 54% of tested V1 neurons, though their link to dark-active, path-invariant neurons was not shown among tested neurons alone. The match on distinct V1 subsets for single CA1 neurons is no evidence, because the test cannot fail.

## End of run

11 turns, 1 minutes, $1.10 at API prices, result: success.
