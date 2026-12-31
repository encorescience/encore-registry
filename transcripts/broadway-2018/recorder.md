# broadway-2018 · recorder · run 52972379547

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5 | while read f; do echo "=== $f"; cat "$f"; done; echo; head -5 docs/pilot-notes/knierim-2000-02.md; python tools/readme_row.py broadway-2018; ls -la transcripts/broadway-2018 summaries; wc attempts/broadway-2018-01.yaml claims/broadway-2018.yaml transcripts/broadway-2018/*.md; grep -n -B5 -A40 ds003519 targets/dandisets.json
```

**Agent calls Read**

```json
{
 "file_path": "attempts/broadway-2018-01.yaml"
}
```

**Agent calls Read**

```json
{
 "file_path": "claims/broadway-2018.yaml"
}
```

```
<persisted-output>
Output too large (92.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/fd71331c-3113-49e3-a25d-cdd4b43fd159/tool-results/b3ki87wiy.txt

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
1	# Claims for Broadway et al. (2018), "Dopamine D2 agonist affects visuospatial working
2	# memory distractor interference depending on individual differences in baseline working memory
3	# span", doi:10.3758/s13415-018-0584-6, on OpenNeuro dataset ds003519.
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-31,
5	# protocol as stated in docs/protocol.md.
6	#
7	# Text read: the full text as served by PubMed Central (PMC6686845, JATS XML flattened to text), with
8	# the Method, Results, figure legends and Tables 1 to 4. The text names no supplement of its own. Not
9	# supplied: the images of Figures 1 to 5 and the reference list. No value was read from a figure;
10	# every number below is printed in the text, a legend or a table.
11	# Code: the paper links no code and no data. It names E-Prime and Psychophysics Toolbox for the tasks
12	# and no statistics software, so no open detail is settled by code.
13	# Seen of the dataset: the registry's match record (papers/match/openneuro-ds003519.yaml) and its entry
14	# in targets/openneuro.json, which prints the title, 27 subjects, two sessions and a summary of file
15	# names. No file of the dataset was opened. No criterion was changed for what was seen.
16	#
17	# Data the paper used (Method; Results, Ospan).
18	# - 30 healthy people took part (12 female); 3 did not complete the study because of adverse reactions
19	#   to cabergoline; 2 of the other 27 were excluded as low Ospan outliers. Final N = 25 (age 18 to 26,
20	#   M = 20.56, SD = 2.256, 12 female).
[... 850 more lines not kept]
```

```
1	schema_version: 3
2	id: broadway-2018-01
3	datasets:
4	- archive: openneuro
5	  id: ds003519
6	  version: 1.1.0
7	  doi: 10.18112/openneuro.ds003519.v1.1.0
8	  relation: primary
9	paper: doi:10.3758/s13415-018-0584-6
10	date: '2026-12-31'
11	entry: broadway-2018
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 1227 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "transcripts/broadway-2018/author-report.md"
}
```

```
1	All 33 claims were tested and none is blocked: 24 are reproduced, 3 partially reproduced and 6 not reproduced. The entry passes its checks, runs from a clean environment, and the handover package is built.
2	
3	Two problems matter most. The dataset gives the drug order in two opposite ways, and the paper's "distractor-location" errors match the wrong set of probes.
4	
5	## 1. Outcomes
6	
7	"Assumed" means the outcome rests on a stated assumption.
8	
9	| Claim | Outcome | Assumed |
10	|---|---|---|
11	| ospan-final-sample | reproduced | |
12	| k-condition-main-effect | reproduced | |
13	| distractor-decrement | reproduced | |
14	| table1-k-condition-by-drug | reproduced | drug order |
15	| k-no-drug-main-effect | reproduced | |
16	| k-no-condition-by-drug | reproduced | |
17	| dprime-same-results | partially reproduced | |
18	| omnibus-condition-drug-ospan | reproduced | |
19	| omnibus-ancova-condition-by-drug | reproduced | raw Ospan |
20	| filtering-condition-drug-ospan | reproduced | |
[... 67 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '1246,$p' attempts/broadway-2018-01.yaml; echo ======; ls transcripts/broadway-2018; for f in transcripts/broadway-2018/*-report.md; do case $f in *author-report.md) ;; *) echo "=== $f"; cat $f;; esac; done
```

```
<persisted-output>
Output too large (31.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/fd71331c-3113-49e3-a25d-cdd4b43fd159/tool-results/b82gkdzjh.txt

Preview (first 2KB):
    response: Severity changed from critical to major.
======
answer-report.md
answer.md
author-answers-report.md
author-answers.md
author-report.md
author-revise-1-report.md
author-revise-1.md
author-revise-2-report.md
author-revise-2.md
author.md
claims-check-report.md
claims-check.md
claims-report.md
claims.md
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5 | xargs wc; cat $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 2)
```

```
101  1312  7429 docs/pilot-notes/abramson-2023-01.md
   93  1134  6600 docs/pilot-notes/adams-2017-01.md
   99  1227  7179 docs/pilot-notes/agarwal-2018-01.md
   99  1230  7293 docs/pilot-notes/aimon-2019-01.md
  117  1422  8284 docs/pilot-notes/aksenov-2026-01.md
  509  6325 36785 total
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
[... 180 more lines not kept]
```

**Agent calls Bash**

```bash
cat $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5 | tail -n 3)
```

```
# agarwal-2018, Agarwal et al. 2018

No claim reproduced on the dataset, none partially, none not reproduced and 23
blocked, 20 for missing data and three for insufficient metadata; the three
cAMP concentration claims, which also use constants from Agarwal et al. 2014
(`with_inputs`), are counted apart and are blocked for missing data as well.
The link claim `link-figs3-example-traces`, which the author added after a
first look at the match, is left out of these counts and reproduced. No
outcome rests on an assumption. Both verification rounds agreed with all 27
outcomes, and nothing was proposed after the second, so there was no third
round. It pins version 1, the only published version. The paper, Agarwal,
Gratwohl, Cozad, Yang, Clancy and Harvey, "Compartmentalized cAMP Signaling
Associated With Lipid Raft and Non-raft Membrane Domains in Adult Ventricular
Myocytes" (Frontiers in Pharmacology, doi:10.3389/fphar.2018.00332), expresses
three FRET biosensors in cultured rat ventricular myocytes, one in the cytosol
(Epac2-camps), one in non-raft membrane (Epac2-CAAX) and one in lipid rafts
(Epac2-MyrPalm), and reports that the responses to isoproterenol (Iso) are
similar at all three, that those to PGE1, to the adenylyl cyclase inhibitor
MDL12330A and to a low dose of forskolin are largest in non-raft membrane,
that basal cAMP is higher there, and that PDE2 and PDE4 inhibition act more
[... 295 more lines not kept]
```

**Agent calls Bash**

```bash
head -5 docs/pilot-notes/knierim-2000-02.md; python tools/readme_row.py broadway-2018; ls summaries | tail; f=$(ls -t summaries/*.md | head -2); cat $f; python3 - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
def w(o):
    if isinstance(o,dict):
        if any(isinstance(v,str) and 'ds003519' in v for v in o.values()): print(json.dumps(o)[:3000])
        for k,v in o.items():
            if 'ds003519' in k: print(k,json.dumps(v)[:3000])
            w(v)
    elif isinstance(o,list):
        for v in o: w(v)
w(d)
E
grep -rl ds003519 targets; grep -n -A25 ds003519 targets/openneuro.json | cut -c1-600 | head -60
```

```
# 001754 again, on the fixed draft (2026-10-15)

The first repeat attempt, under the rules added for it (docs/agents/author-again.md).
The conversion was redone (`mcnaughton2000-to-nwb` at commit `7346882`) and
the draft re-uploaded on 2026-10-14, and the attempt pins `draft`. Three
| [OPENNEURO:ds003519](https://openneuro.org/datasets/ds003519/versions/1.1.0) | [Broadway et al. 2018](https://doi.org/10.3758/s13415-018-0584-6) | 24 | 3 | 6 | 0 | [`broadway-2018`](entries/broadway-2018) |
zhao-2024-01.md
zheng-2022-01.md
zheng-2024-01.md
zheng-2026-01.md
zhong-2026-01.md
zhu-2022-01.md
zhu-2023-02.md
zhu-2026-01.md
zhuang-2025-01.md
zynudheen-2026-01.md
The central finding, that a classifier on selected gastric features separates vagus nerve stimulation from baseline, held up on the deposited features (mean AUC 0.69 at 10 Hz, 0.67 at 30 Hz), though the 30 Hz result depends on the seed. Those features were computed with a wider filter than the paper states, which lets in the stimulation frequencies. The advantages of feature selection and of frequency-specific feature sets matched, but disappeared when selection excluded the test samples. Petrosian Fractal Dimension ranked first at 30 Hz, as reported. At 10 Hz, Sample Entropy and RMS did not lead and amplitude features were a minority, probably because the authors' code uses selection steps the paper does not describe.
Most of the paper's findings on how honeybee mushroom body output neurons combine light and odour hold up in this data, but the sizes of the response classes do not. The recordings give 31 bimodal neurons of 140 against the paper's 15 to 18, most likely because the paper gives neither its kernel width nor its exact response test. Enhancement and suppression of compound responses, up and down modulation of unimodal neurons, and faster light than odour responses held, though light setting the compound latency in bimodal neurons held under few readings. More tonic activity with odours was not seen. The cir
[... 30 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '44959,45040p' targets/openneuro.json | grep -n -i -A2 catalyst; cd transcripts/broadway-2018; cat answer-report.md author-answers-report.md author-revise-1-report.md author-revise-2-report.md; cd ../..; cat questions/broadway-2018.yaml | head -60
```

```
There was one question, it is answered, and the claims file changed.

**`fig2b-group-tests-not-significant`** (also covers `fig2a-no-drug-difference-by-group` and `fig2b-crossover-means`)
- **Question:** does shared method M4, in the claims file's opening comment, wrongly fix high Ospan as a score of 68 or more?
- **Answer:** yes. The paper prints only "Mdn = 68; high span N = 13, low span N = 12" and never says on which side a score of 68 falls.
- **Why the old wording was too strong:** it holds only if 68 is the median of the final 25 people. If 68 is the median of all 27, before the two low outliers were left out, high has to be above 68 to give 13 and 12. The paper does not say which median it is.
- **Change:** M4 now lets the printed sizes decide. High is 68 or more, or above 68, whichever gives 13 high and 12 low. The other split is shown as a variant and does not decide.
- **Unchanged:** the statements, quotes, expected values and criteria of the three claims, which use M4 by reference.

The question told me how each split would change the outcomes. The amendment rests on the paper's printed sizes, not on those outcomes, and the answer says so.

**Quote check:** `tools/claims_check.py` found no quote problems. It exits non-zero because it could not find two confidence interval bounds, -.243 (`fig3ab-correlations-differ`) and -.382 (`fig5ab-correlations-differ`). The file's earlier check had already confirmed both by reading, and this edit did not touch them. I saw -.243 in the paper text, but did not re-read the passage with -.382.

Only `claims/broadway-2018.yaml` and `questions/broadway-2018.yaml` were edited, and nothing was committed.
There was one question, about the median split. The reader's answer changed none of the outcomes. I re-ran the three affected claims under the amended claims file and updated the notebook and the attempt record. Lock, check (0 errors), the full run (118 s) and handover all passed. Nothing is committed or pushed, and I did no
[... 91 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/broadway-2018; cat verifier-1-report.md verifier-2-report.md
```

```
## A. Outcomes

These are judged on the `Placebo_Sessions.mat` drug order (`mat`) and readings a, b and c of O1. The claims file holds 33 claims. I get 24 reproduced, 3 partially reproduced, 6 not reproduced and 0 blocked.

† marks claims whose stated direction reverses, or whose outcome changes, under the drug order of `participants.tsv` (problem 1).

| Claim | Outcome | Reason |
|---|---|---|
| ospan-final-sample | reproduced | Cell 19: 64.963 / 11.315, N = 25, 67.760 / 5.349, range 54–75. All within tolerance. |
| k-condition-main-effect | reproduced | Cell 21: F = 48.9–63.1, all corrected pairs p ≤ .007, and the three means are within tolerance under a, b and c. |
| distractor-decrement | reproduced | Cell 23: −0.126 to −0.134, corrected p = .002–.007. |
| table1-k-condition-by-drug † | reproduced | Cell 25: 6 of 6 means within tolerance and cabergoline higher in every condition. Under `tsv`, only 2–4 means fit and the order flips. |
| k-no-drug-main-effect | reproduced | Cell 27: p = .259–.489. |
| k-no-condition-by-drug | reproduced | Cell 29: F < 1, p ≥ .704. |
| dprime-same-results † | partially_reproduced | Cell 31: 8 of 9 tests match under a, b and c with both O4 corrections. Ospan with placebo KΔ is significant (p = .018–.043), unlike the paper. |
| omnibus-condition-drug-ospan | reproduced | Cell 33: p = .004–.005. |
| omnibus-ancova-condition-by-drug | reproduced | Cell 35, raw Ospan (assumption O2a): Condition x Drug p = .004–.006, others ≥ .80. With z-scored Ospan, p = .60–.85 and condition is significant. |
| filtering-condition-drug-ospan | reproduced | Cell 37: three-way p = .001; Condition x Drug (z-scored) p = .36–.72. |
| load-no-interactions | reproduced | Cell 39: all p ≥ .55. |
| fig2a-no-drug-difference-by-group | reproduced | Cell 44: smallest p = .054–.061, so none is below .05. This is close, and far from the printed "p > .319". |
[... 173 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/broadway-2018; cat claims-report.md claims-check-report.md
```

```
/bin/bash: line 1: cd: transcripts/broadway-2018: No such file or directory
I wrote `claims/broadway-2018.yaml` with 33 claims, and it is ready for the second reader. All quotes match the text. The checker still exits with 2 "value not found" reports. Both are confidence bounds printed as "−.243" and "−.382", a form it doesn't recognise. I confirmed both in the paper.

**Text read**
- I read the full text as served by PubMed Central (PMC6686845): Method, Results, legends and Tables 1 to 4.
- The paper cites no supplement of its own and links no code or data.
- The figure images and the reference list were not supplied. No claim needed them, because every number used is printed in the text, legends or tables.

**Claims**

| | Count |
|---|---|
| Total | 33 |
| With a quote | 31 |
| Marked `inferred` (numbers found only in tables) | 2 |
| With statistics | 24 |
| With expected values | 13 |
| With a criterion | 33 |

**Details the paper leaves open, with the readings named**
[... 44 more lines not kept]
```

**Agent calls Bash**

```bash
cd 
cat > docs/pilot-notes/broadway-2018-01.md <<'E'
# broadway-2018, Broadway et al. 2018

Twenty-four claims reproduced on the dataset, three partially and six not
reproduced; none is blocked. Twelve outcomes rest on an assumption: eleven on
which session was the drug, taken from `Placebo_Sessions.mat` against
`participants.tsv`, one of these also on raw Ospan and one on the attempt's own
rule that reading (a) of unanswered trials decides when the readings differ,
and `omnibus-ancova-condition-by-drug` on raw Ospan alone. Both verification
rounds agreed with all 33 outcomes and nothing was proposed after the second,
so there was no third round. It pins version 1.1.0. The paper, Broadway et al.,
"Dopamine D2 agonist affects visuospatial working memory distractor
interference depending on individual differences in baseline working memory
span" (doi:10.3758/s13415-018-0584-6), gives 1.25 mg cabergoline or placebo in
two sessions to healthy people, 25 in the final sample, and reports that
distractors lower visuospatial working memory capacity (K), that the drug has
no main effect on K, that people with a higher operation span (Ospan) show a
larger distractor decrement under cabergoline, and that this increase goes with
more false alarms at distractor locations (FA-in errors). The claims were
written from the full text without the figure images; the paper reports
behaviour only, so the EEG was not read, and it links no code, though the
dataset holds the task code. Every claim could be tested, but the direction of
the drug effects could not be settled, as the files contradict each other on
the drug order. The sample matches (mean Ospan 67.76, SD 5.349), and K is lower
with distractors by 0.126 to 0.134. Ospan moderates the effect of the drug on
the decrement (F(1, 23) = 14.033, p = .001), and its correlation with the drug
difference is -.616 against the printed -.543, partial because it is stronger
than the tolerance allows; with the order of `participants.tsv` it is +.616.
`kdelta-drug-effect` is reproduced on raw Ospan, which tests the drug at an
Ospan of zero, and does not show a greater average decrement under cabergoline
(paired t test p = .526). `fig3a-ospan-kdelta-placebo` is not reproduced, as
the correlation the paper finds absent under placebo is significant (r = .490,
p = .013), nor is `fig2b-group-tests-not-significant`, as the high-span group
differs between drugs (p = .035), a fragile result that leaving out any one of
8 of its 13 people takes above .05 under reading (a).
`fig4-partial-correlations` keeps the paper's pattern but not its values. With
the task code's score, which takes one hit away for each unanswered target
probe, these three and the partial `fig3c-ospan-kdeltadd` and
`table3-ospan-kdeltadd-subsample` would be reproduced. The other three failures
are on FA-in errors: 22 people made one where the paper has 20, their
correlation with the drug effect on the decrement is -.347 (p = .113) against
-.535, and it does not differ from that under placebo (p = .213).
`table4-fa-in-cabergoline-unique` is reproduced with weak support, under
reading (a) only. Round 1 found that the README supports `participants.tsv`,
which the notebook had left out, that the match to Table 1 makes the higher K
under cabergoline circular, that the conclusions should say which claims the
task code's score would reproduce, and that the paper's use of other probes is
inferred, not shown; in reply the text was corrected and values per person were
printed. Round 2 found a misplaced sentence in the notes on Figure 3A, that the
paper's p of .080 is sensitive to three people and not to one, and that the
match on FA-in errors depends on one error of sub-008 whose place is not known,
which were corrected. One question went to a reader in
`questions/broadway-2018.yaml`, on which side of the median split an Ospan of
68 falls; the claims file was amended so that the printed sizes of 13 and 12
decide, and no outcome changed. The author's run took about 45 minutes, and the
notebook ran in about 1 minute at first and 96 s after round 1. The search for
the trial order did not succeed for five of the 54 sessions.

The files give the drug order in two opposite ways for all 27 people, and
nothing says so (critical): `participants.tsv` and `NSF_Metadata.xlsx` agree
with each other, while `Placebo_Sessions.mat`, which the authors' script
`BP_AFFECT.m` reads, names the other session as placebo. The paper's Table 1 is
matched with the order of `Placebo_Sessions.mat`, and with the other the
paper's main result is reversed; the README, signed by an author, points to
`participants.tsv`, and blood pressure, heart rate, symptoms and people's own
guess of the drug (p = .136) do not settle which is true. The labels of the two
response codes are exchanged in all 54 events files, so that accuracy with the
labels as given would be 11.7% in a task with a chance level of 50%; the
finding was rated critical and lowered to major in round 2. The events files do
not give the squares of the targets, distractors and probe, or say whether a
negative probe lay where a distractor had been, which the FA-in analysis needs
(major); for 49 of 54 sessions the order of trials was recovered by repeating
the task code's shuffle, and it agrees with every recorded trigger and with the
onset jitter (r at least 0.996). The trigger of the first array is missing in 23
of 54 sessions, three probe triggers are missing in two sessions, and the
columns duration, sample, response_time and stim_file are empty in every events
file (minor). In the paper, the printed values on FA-in errors are matched by
the 12 negative probes that were not on a distractor, not by the 13 that were,
if the open error of sub-008 lay on a distractor. The task code `WM.m` scores an
unanswered trial as -1 in the hit count, which the Methods do not say, and with
this score the printed statistics on K are matched, most to every digit; 73
trials have no answer, 44 of them in three sessions, and without sub-009, who
left 19 unanswered under placebo, the paper's two non-significant results are
significant with that score too (p = .013 and .008). The text says Ospan was
normalized, but two printed effects are matched only with raw Ospan and the F <
1 for filtering only with z-scored Ospan. The questions put to the paper's
authors are which session was the drug for each person, whether the flag for
distractor probes was read the wrong way round, on what scale Ospan was entered,
how unanswered trials and rates of 0 or 1 in d' were treated, which N entered
the second comparison of correlations, and whose median the split used and on
which side a score of 68 falls.

The author's points on the protocol: trusting the data does not help when two
files disagree and the values cannot decide, and the order the paper's numbers
fit was used, marked as assumed, with both shown; the rules cap unsettled
problems at major, and the drug order was rated critical because one file is
certainly wrong and nothing shows it; it does not say what standing code in the
dataset has when the paper does not link it, and its scoring was kept as a
variant that never decides; a criterion can contradict itself once the data are
seen, as the median split did, and the printed group sizes were used and a
reader asked; an effect stronger than printed counts against a claim, so
`fig4-partial-correlations` is not reproduced although its pattern holds; the
handover removes only the result cells and the summary, so outcomes are printed
only after the summary heading, while the text on the drug order and the
distractor probes stays in because the analysis needs it; and the rule on seeds
does not cover repeating a program's own random numbers, where it was noted that
no result uses a random draw.
E
cat > summaries/broadway-2018-01.md <<'E'
Most of the paper's main findings hold up in this data, but the direction of its drug effects is unsettled. Distractors lowered visuospatial working memory capacity, and cabergoline had no overall effect on capacity. Working memory span moderated the drug's effect on distractor interference, more strongly than reported (r = -.616 against -.543). Higher span went with more interference under cabergoline only if the drug sessions are those in the file the authors' script reads; the dataset's participants table says the opposite, which reverses the result. The reported link between this drug effect and false alarms at distractor locations did not reproduce, probably because the paper's values come from probes away from distractors.
E
wc -w summaries/broadway-2018-01.md; grep -niE '—|–|\brather\b|\*\*' docs/pilot-notes/broadway-2018-01.md summaries/broadway-2018-01.md; awk 'length>80' docs/pilot-notes/broadway-2018-01.md; git status --short
```

```
113 summaries/broadway-2018-01.md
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
?? docs/pilot-notes/broadway-2018-01.md
?? scripts
?? summaries/broadway-2018-01.md
```

**Agent**

# broadway-2018, Broadway et al. 2018

Twenty-four claims reproduced on the dataset, three partially and six not reproduced; none is blocked. Twelve outcomes rest on an assumption: eleven on which session was the drug, taken from `Placebo_Sessions.mat` against `participants.tsv`, one of these also on raw Ospan and one on the attempt's own rule that reading (a) of unanswered trials decides when the readings differ, and `omnibus-ancova-condition-by-drug` on raw Ospan alone. Both verification rounds agreed with all 33 outcomes and nothing was proposed after the second, so there was no third round. It pins version 1.1.0. The paper, Broadway et al., "Dopamine D2 agonist affects visuospatial working memory distractor interference depending on individual differences in baseline working memory span" (doi:10.3758/s13415-018-0584-6), gives 1.25 mg cabergoline or placebo in two sessions to healthy people, 25 in the final sample, and reports that distractors lower visuospatial working memory capacity (K), that the drug has no main effect on K, that people with a higher operation span (Ospan) show a larger distractor decrement under cabergoline, and that this increase goes with more false alarms at distractor locations (FA-in errors). The claims were written from the full text without the figure images; the paper reports behaviour only, so the EEG was not read, and it links no code, though the dataset holds the task code. Every claim could be tested, but the direction of the drug effects could not be settled, as the files contradict each other on the drug order. The sample matches (mean Ospan 67.76, SD 5.349), and K is lower with distractors by 0.126 to 0.134. Ospan moderates the effect of the drug on the decrement (F(1, 23) = 14.033, p = .001), and its correlation with the drug difference is -.616 against the printed -.543, partial because it is stronger than the tolerance allows; with the order of `participants.tsv` it is +.616. `kdelta-drug-effect` is reproduced on raw Ospan, which tests the drug at an Ospan of zero, and does not show a greater average decrement under cabergoline (paired t test p = .526). `fig3a-ospan-kdelta-placebo` is not reproduced, as the correlation the paper finds absent under placebo is significant (r = .490, p = .013), nor is `fig2b-group-tests-not-significant`, as the high-span group differs between drugs (p = .035), a fragile result that leaving out any one of 8 of its 13 people takes above .05 under reading (a). `fig4-partial-correlations` keeps the paper's pattern but not its values. With the task code's score, which takes one hit away for each unanswered target probe, these three and the partial `fig3c-ospan-kdeltadd` and `table3-ospan-kdeltadd-subsample` would be reproduced. The other three failures are on FA-in errors: 22 people made one where the paper has 20, their correlation with the drug effect on the decrement is -.347 (p = .113) against -.535, and it does not differ from that under placebo (p = .213). `table4-fa-in-cabergoline-unique` is reproduced with weak support, under reading (a) only. Round 1 found that the README supports `participants.tsv`, which the notebook had left out, that the match to Table 1 makes the higher K under cabergoline circular, that the conclusions should say which claims the task code's score would reproduce, and that the paper's use of other probes is inferred, not shown; in reply the text was corrected and values per person were printed. Round 2 found a misplaced sentence in the notes on Figure 3A, that the paper's p of .080 is sensitive to three people and not to one, and that the match on FA-in errors depends on one error of sub-008 whose place is not known, which were corrected. One question went to a reader in `questions/broadway-2018.yaml`, on which side of the median split an Ospan of 68 falls; the claims file was amended so that the printed sizes of 13 and 12 decide, and no outcome changed. The author's run took about 45 minutes, and the notebook ran in about 1 minute at first and 96 s after round 1. The search for the trial order did not succeed for five of the 54 sessions.

The files give the drug order in two opposite ways for all 27 people, and nothing says so (critical): `participants.tsv` and `NSF_Metadata.xlsx` agree with each other, while `Placebo_Sessions.mat`, which the authors' script `BP_AFFECT.m` reads, names the other session as placebo. The paper's Table 1 is matched with the order of `Placebo_Sessions.mat`, and with the other the paper's main result is reversed; the README, signed by an author, points to `participants.tsv`, and blood pressure, heart rate, symptoms and people's own guess of the drug (p = .136) do not settle which is true. The labels of the two response codes are exchanged in all 54 events files, so that accuracy with the labels as given would be 11.7% in a task with a chance level of 50%; the finding was rated critical and lowered to major in round 2. The events files do not give the squares of the targets, distractors and probe, or say whether a negative probe lay where a distractor had been, which the FA-in analysis needs (major); for 49 of 54 sessions the order of trials was recovered by repeating the task code's shuffle, and it agrees with every recorded trigger and with the onset jitter (r at least 0.996). The trigger of the first array is missing in 23 of 54 sessions, three probe triggers are missing in two sessions, and the columns duration, sample, response_time and stim_file are empty in every events file (minor). In the paper, the printed values on FA-in errors are matched by the 12 negative probes that were not on a distractor, not by the 13 that were, if the open error of sub-008 lay on a distractor. The task code `WM.m` scores an unanswered trial as -1 in the hit count, which the Methods do not say, and with this score the printed statistics on K are matched, most to every digit; 73 trials have no answer, 44 of them in three sessions, and without sub-009, who left 19 unanswered under placebo, the paper's two non-significant results are significant with that score too (p = .013 and .008). The text says Ospan was normalized, but two printed effects are matched only with raw Ospan and the F < 1 for filtering only with z-scored Ospan. The questions put to the paper's authors are which session was the drug for each person, whether the flag for distractor probes was read the wrong way round, on what scale Ospan was entered, how unanswered trials and rates of 0 or 1 in d' were treated, which N entered the second comparison of correlations, and whose median the split used and on which side a score of 68 falls.

The author's points on the protocol: trusting the data does not help when two files disagree and the values cannot decide, and the order the paper's numbers fit was used, marked as assumed, with both shown; the rules cap unsettled problems at major, and the drug order was rated critical because one file is certainly wrong and nothing shows it; it does not say what standing code in the dataset has when the paper does not link it, and its scoring was kept as a variant that never decides; a criterion can contradict itself once the data are seen, as the median split did, and the printed group sizes were used and a reader asked; an effect stronger than printed counts against a claim, so `fig4-partial-correlations` is not reproduced although its pattern holds; the handover removes only the result cells and the summary, so outcomes are printed only after the summary heading, while the text on the drug order and the distractor probes stays in because the analysis needs it; and the rule on seeds does not cover repeating a program's own random numbers, where it was noted that no result uses a random draw.

---

Most of the paper's main findings hold up in this data, but the direction of its drug effects is unsettled. Distractors lowered visuospatial working memory capacity, and cabergoline had no overall effect on capacity. Working memory span moderated the drug's effect on distractor interference, more strongly than reported (r = -.616 against -.543). Higher span went with more interference under cabergoline only if the drug sessions are those in the file the authors' script reads; the dataset's participants table says the opposite, which reverses the result. The reported link between this drug effect and false alarms at distractor locations did not reproduce, probably because the paper's values come from probes away from distractors.

## End of run

13 turns, 1 minutes, $1.03 at API prices, result: success.
