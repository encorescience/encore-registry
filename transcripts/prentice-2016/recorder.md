# prentice-2016 · recorder · run 52361564296

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5) docs/pilot-notes/knierim-2000-02.md; do echo "== $f"; cat $f; done; python tools/readme_row.py prentice-2016; ls -la transcripts/prentice-2016 attempts/prentice* summaries | head -60; wc attempts/prentice-2016-01.yaml claims/prentice-2016.yaml transcripts/prentice-2016/*report.md
```

**Agent calls Bash**

```bash
cat claims/prentice-2016.yaml; grep -n -B8 -A30 '1f1rc' targets/dandisets.json
```

**Agent calls Bash**

```bash
cat attempts/prentice-2016-01.yaml
```

```
<persisted-output>
Output too large (43.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4d61fe8d-bc81-4da7-9ae4-10364058fb80/tool-results/biezu3gmr.txt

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
<persisted-output>
Output too large (94.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4d61fe8d-bc81-4da7-9ae4-10364058fb80/tool-results/b8ofyya4m.txt

Preview (first 2KB):
schema_version: 3
id: prentice-2016-01
datasets:
- archive: dryad
  id: 1f1rc
  version: '1813'
  doi: 10.5061/dryad.1f1rc
  relation: primary
paper: doi:10.1371/journal.pcbi.1005148
date: 2026-12-28
entry: prentice-2016
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 38 more lines not kept]
```

```
<persisted-output>
Output too large (71.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4d61fe8d-bc81-4da7-9ae4-10364058fb80/tool-results/brlpmnudu.txt

Preview (first 2KB):
# Claims for Prentice, Marre, Ioffe, Loback, Tkacik & Berry (2016), PLoS Comput Biol 12(11)
# e1005148, on Dryad dataset doi:10.5061/dryad.1f1rc.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-28,
# protocol as stated in docs/protocol.md.
#
# Text read: the version of record, from PubMed Central (PMC5113862, JATS XML flattened), main text
# and Methods, and the supplement (S1 Text, pcbi.1005148.s001.pdf, 18 pages, with Figures S1 to S4
# and Table 1), read from text extracted from its PDF and, for Figures S2 and S4, the page images.
# The main figures themselves were not available, only their legends, so nothing here is read off a
# main figure. A publisher correction exists (10.1371/journal.pcbi.1005855); it says the
# article was republished to correct the dimensions of Figures 2, 3, 7 and 9, a typesetting error.
#
# Code: the paper links none (Data Availability names only the Dryad deposit), the Dryad page lists
# none, and a web search found none. Every method below is from the Methods, legends or supplement.
#
# Data the paper used. Spike trains of larval tiger salamander retinal ganglion cells on a
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
for f in transcripts/prentice-2016/*report.md; do echo "== $f"; cat $f; done
```

```
<persisted-output>
Output too large (44KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4d61fe8d-bc81-4da7-9ae4-10364058fb80/tool-results/bdpii2p8f.txt

Preview (first 2KB):
== transcripts/prentice-2016/author-report.md
# Reproduction attempt: prentice-2016-01

**The attempt is finished.** Of 47 claims, 30 are reproduced, 8 partially reproduced, 8 not reproduced and 1 blocked. All six notebooks passed the clean run, `check` gives 0 errors and the handover package is built. Nothing is committed.

## 1. Outcomes

(A) means the outcome rests on an assumption. (S) means it changes with the random seed.

| Claim | Outcome | Main numbers (paper's in brackets) |
|---|---|---|
| fig1-synchronous-bouts | Reproduced | median count 5.0 (about 10); just inside the accepted range |
| fig1c-sharp-modes-at-high-count | Reproduced | 0.999 at high count, 0.795 in quiescence |
| fig2d-number-of-modes | Reproduced | best 40 or 30 (70; accepted 30 to 100) |
| fig3a-one-dominant-mode | Reproduced (S) | 2.3 times the second mode |
| fig3b-active-modes-less-dense | Reproduced | rho 0.71 and 0.82 |
[... 16 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4d61fe8d-bc81-4da7-9ae4-10364058fb80/tool-results/biezu3gmr.txt"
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
[... 607 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4d61fe8d-bc81-4da7-9ae4-10364058fb80/tool-results/bdpii2p8f.txt"
}
```

```
1	== transcripts/prentice-2016/author-report.md
2	# Reproduction attempt: prentice-2016-01
3	
4	**The attempt is finished.** Of 47 claims, 30 are reproduced, 8 partially reproduced, 8 not reproduced and 1 blocked. All six notebooks passed the clean run, `check` gives 0 errors and the handover package is built. Nothing is committed.
5	
6	## 1. Outcomes
7	
8	(A) means the outcome rests on an assumption. (S) means it changes with the random seed.
9	
10	| Claim | Outcome | Main numbers (paper's in brackets) |
11	|---|---|---|
12	| fig1-synchronous-bouts | Reproduced | median count 5.0 (about 10); just inside the accepted range |
13	| fig1c-sharp-modes-at-high-count | Reproduced | 0.999 at high count, 0.795 in quiescence |
14	| fig2d-number-of-modes | Reproduced | best 40 or 30 (70; accepted 30 to 100) |
15	| fig3a-one-dominant-mode | Reproduced (S) | 2.3 times the second mode |
16	| fig3b-active-modes-less-dense | Reproduced | rho 0.71 and 0.82 |
17	| fig3c-entropy-increases-with-count | Reproduced | rho 0.988 |
18	| fig3c-capacity-grows-faster | Not reproduced | rho 0.20, p = 0.096 |
19	| fig4a-self-transition | Reproduced | 0.701 (0.70) |
20	| fig4a-dwell-times | Not reproduced | 44 to 103 ms (20 to 77) |
[... 428 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4d61fe8d-bc81-4da7-9ae4-10364058fb80/tool-results/b8ofyya4m.txt",
 "allow_large": true
}
```

```
1	schema_version: 3
2	id: prentice-2016-01
3	datasets:
4	- archive: dryad
5	  id: 1f1rc
6	  version: '1813'
7	  doi: 10.5061/dryad.1f1rc
8	  relation: primary
9	paper: doi:10.1371/journal.pcbi.1005148
10	date: 2026-12-28
11	entry: prentice-2016
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 1676 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4d61fe8d-bc81-4da7-9ae4-10364058fb80/tool-results/brlpmnudu.txt",
 "allow_large": true
}
```

```
1	# Claims for Prentice, Marre, Ioffe, Loback, Tkacik & Berry (2016), PLoS Comput Biol 12(11)
2	# e1005148, on Dryad dataset doi:10.5061/dryad.1f1rc.
3	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-28,
4	# protocol as stated in docs/protocol.md.
5	#
6	# Text read: the version of record, from PubMed Central (PMC5113862, JATS XML flattened), main text
7	# and Methods, and the supplement (S1 Text, pcbi.1005148.s001.pdf, 18 pages, with Figures S1 to S4
8	# and Table 1), read from text extracted from its PDF and, for Figures S2 and S4, the page images.
9	# The main figures themselves were not available, only their legends, so nothing here is read off a
10	# main figure. A publisher correction exists (10.1371/journal.pcbi.1005855); it says the
11	# article was republished to correct the dimensions of Figures 2, 3, 7 and 9, a typesetting error.
12	#
13	# Code: the paper links none (Data Availability names only the Dryad deposit), the Dryad page lists
14	# none, and a web search found none. Every method below is from the Methods, legends or supplement.
15	#
16	# Data the paper used. Spike trains of larval tiger salamander retinal ganglion cells on a
17	# 252-electrode array, spike-sorted. Four recordings are described:
18	#   (1) natural movie, non-repeated, 152 cells (Figures 1 to 8, S1; 70 modes). A 7 minute movie was
19	#       looped with a different pixel centered on the recording area each time, so that the retinal
20	#       input was effectively non-repeated (Methods, Visual stimulation);
[... 1040 more lines not kept]
```

**Agent**

The dataset grep matched nothing, so I'll look for its entry another way and check the summary format.

**Agent calls Bash**

```bash
cat summaries/README.md; for i in abramson-2023 aimon-2019 aksenov-2026 bech-2026; do echo; echo "== $i"; cat summaries/$i-01.md; done; echo; ls targets; grep -rn -i 'prentice\|1f1rc' targets | cut -c1-1500; python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
print(type(d), list(d)[:5] if isinstance(d,dict) else d[0])
E
grep -rn 'Error-Robust\|error-robust' --include=*.y*ml --include=*.json --include=*.md . | grep -i prentice | cut -c1-300 | head; git status --short
```

```
# Attempt summaries

One file per attempt, `summaries/<attempt id>.md`: a paragraph of at most five sentences, written by the recorder (docs/agents/recorder.md, step 2) and shown at the top of the dataset's page.

== abramson-2023
The paper's main finding held up in this data: whether a hippocampal cell codes time or distance depends on whether the rat ran for a fixed time or a fixed distance. Time cells dominated fixed-time sessions as reported, and distance cells were the majority in fixed-distance sessions, though at 60% against the paper's 67%. The comparison with shuffled session types was not significant once long runs were truncated as the paper describes, most likely because the authors' script did not apply that limit to fixed-distance runs. The reported best threshold for separating session types was narrowly missed, and the paper leaves open how cells were selected. Three of the paper's sessions are missing from the dataset.

== aimon-2019
Of the paper's main findings, the correlation of global brain activity with walking and the components that track turning, with inverted V components leading claw-like ones, held up in this data. The turning results take the component shapes from colours in the authors' code, and the lead rests on 2 of the paper's 6 pairs. The regional maps of responses to odor, light, walking, grooming and turning, the match of components to anatomy and the ArcLight voltage findings could not be tested, mainly because the template alignment and region masks are not deposited. Several recordings are also missing, among them the norpA, Cha-Gal4 and GFP control flies. Two methods details, photobleaching and the point spread function, held up.

== aksenov-2026
The paper's main findings mostly hold up in this data: more rabbit cortex experiments have a neuron correlated with tissue PO2 than surrogate experiments give by chance, only delta of seven LFP bands exceeds chance, and participating neuron clusters predict PO2 better. The delta resu
[... 46 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 3512,3560p targets/dryad.json
```

```
"relation": "primary_article",
     "resource_type": "JournalArticle",
     "preprint": false
    }
   ],
   "catalystneuro": []
  },
  {
   "id": "1f1rc",
   "name": "Error-robust modes of the retinal population code",
   "url": "https://datadryad.org/dataset/doi:10.5061/dryad.1f1rc",
   "doi": "10.5061/dryad.1f1rc",
   "published_version": "1813",
   "version_number": 1,
   "published": "2017-10-18",
   "license": "https://spdx.org/licenses/CC0-1.0.html",
   "asset_count": 1,
   "size_gb": 0.0875,
   "data_standards": [
    "zip"
[... 29 more lines not kept]
```

**Agent calls Bash**

```bash
cat > docs/pilot-notes/prentice-2016-01.md <<'E'
# prentice-2016, Prentice et al. 2016

Thirty claims reproduced on the dataset, eight partially and eight not
reproduced, and one, `figs4-independent-modes-match-cells`, is blocked
(`other`). Eight outcomes rest on an assumption: the fitting algorithm of the
K-pairwise model, the data and folds of the Figure 9 cross-validation, and the
smoothing kernel and radius error of the receptive fields. Nine are marked seed
sensitive. The first verification round agreed with 44 of the 47 outcomes; the
author took the verifier's outcome for `fig7f-spike-count-distribution`
(partially to not reproduced) and, after adding a grid point at 25 modes, for
`fig9-ln-model-6-modes` (not to partially reproduced), and kept
`fig9-checkerboard-50-modes` as reproduced, now marked as assumed. The second
round agreed with all 47 and nothing was proposed after it, so there was no
third round. It pins version 1813, the only one published. The paper, Prentice,
Marre, Ioffe, Loback, Tkacik and Berry, "Error-Robust Modes of the Retinal
Population Code" (PLoS Comput Biol 12(11):e1005148), fits a hidden Markov model
with tree-structured emissions to the spikes of 140 to 170 salamander retinal
ganglion cells, and reports that the population response falls into collective
modes that are discriminable, reproducible over repeats and tuned to stimulus
features that differ from those of single cells. The claims were written from
the version of record and the supplement, without the main figure images, and no
code was found. Every claim but the blocked one could be tested, the
checkerboard stimulus claims on the non-repeated half only. The structure of
the 70 modes of the natural movie mostly reproduces: median self-transition
0.701 (0.70), 12.8 cells per mode (13), 5.91 modes per cell (6) and a smallest
nearest-neighbour d' of 1.58, though the best number of modes is 40 or 30, in
the paper's range of 30 to 100 but below its 70. Dwell times of 43.8 to 103 ms
do not match 20 to 77 ms; p / (1 - p) times 20 ms gives 19.8 to 76.7 ms on the
authors' deposited fit, and a reader is asked in `questions/prentice-2016.yaml`
whether the criterion should list it. The HMM scores below the K-pairwise model
in all 10 splits, by a median of 0.013 nats per bin of about -13.06, an order
that rests on an algorithm the paper does not describe. On the checkerboard the
real data are best fit by 60 modes (50) and shuffled data by 1, but simulated
linear-nonlinear data by 25 or 20 where the paper has 6, and the 60 is fragile,
as other folds, data and seeds fall outside 30 to 70. Of the 50 checkerboard
modes 36 are intersection, 8 union, 2 dipole, 4 independent and 0 noise, against
24, 8, 3, 14 and 1; the paper's formula for the radius error comes out 11 to 15
times too small on known fields, and with an error 5 times larger all five
counts would be within tolerance. The same formula leaves only 4 independent
modes, too few for the blocked claim's test to reach p below 0.05, while a
bootstrap error gives 18 and would reproduce it. Over repeats, modes are far
more reliable than words, and their median efficiency is 0.559 for the movie and
0.595 for the bar, in tolerance, but 0.533 for white noise against 0.44. The
best number of modes does not grow with the number of cells (slope -0.48 or
-0.18 against 0.63), in a run reduced to five sizes and two repetitions. Round 1
found the bias of the radius error, that the whole-recording grid ended at its
own best value and that results at half the iterations were missing; in reply
the grids were widened, the bootstrap added and a seventh notebook made. Round 2
found ten sentences the outputs did not support or that overstated them, which
were corrected. The first clean run took about 59 minutes and the last, with
seven notebooks, about 70; during development one parallel run hit the one-hour
tool limit through thread oversubscription, which was fixed.

The second presentation of the non-repeated movie is a copy of the first
(critical): a median of 99.2% of each cell's spikes (lowest cell 79.5%) lie
within 0.1 ms of those in the first, at one shift for all cells, while the
description says the movie was presented twice, and the deposited word counts
count almost every bin twice (their sum is 180,001 for 90,001 bins). The
deposited model fit of the checkerboard is not a fit of the deposited recording
(major): it has 115 cells and 197,833 bins where the recording has 155 cells and
208,665 bins, and its expected spike count does not follow the recording's at
any offset (correlation 0.008), so the 0.44 for white noise may come from
another fit or data set. The checkerboard frames cover only the 34.4 minutes of
non-repeated stimulation, with none for the 69 repeats, half of the 69.6 minute
recording (major). The other findings on the data are minor. The deposited mode
sequences are not the most likely paths of the deposited models, agreeing with
the exact Viterbi path in 70% of bins for the movie and 78% for the bar. In the
repeated movie's fit the fields data_frequency and model_probability hold each
other's values, 68 of 100 log-likelihood values there and 8 of 100 in the
checkerboard fit are not a number, and 11 spike trains of the repeated movie are
not in time order. The moving bar lists 238 repeats, of which 108 last 60 s, as
in the paper, and 130 last 6 s with no explanation. The spikes used for the
movie fit start 600 s into the first presentation, which the files do not say,
and the description gives the looped clip as 10 minutes long where the paper has
7. In the paper, the supplement's text gives 7 union modes where its Table 1 and
the main text give 8, which the printed p of 0.0039 needs, and Figure S2 shows
about 163 modes at 115 cells where the main text has 70 modes for 152 cells. Six
questions are put to the paper's authors: how dwell time was computed, how the
K-pairwise model was fitted, stopped and normalized, which data, folds and
likelihood Figure 9 used, how large the smoothing kernel was and how the error
of the radii was scaled, how r2 and the triplet correlation of Figure 7 are
defined, and how the silent word was assigned in the random partition.

The author's points on the protocol: it forbids local paths and `check` rejects
a literal `/tmp` path, while the Dryad guide says to read staged files there, so
the path was built from its parts; seeds are set per claim but many claims share
one fit, and one claim's seed was used per shared fit and recorded as a
deviation; some criteria have no rule for a partial outcome, and the general
definition was used; five seeds are costly for cross-validation, so the extra
seeds of Figure 9 use one fold, or two for shuffled data, and
`figs2-modes-against-cells` has two repetitions in their place; it does not say
how to use the authors' own deposited fits, from which iteration counts and
filter length were taken and which were otherwise shown for comparison only; the
listed dwell-time readings miss the formula that matches the paper, which was
printed as a variant and did not decide the outcome; and editing the README or
`entry.yaml` appears to invalidate the executed copies, so the estimated
runtimes were left there, though notebook 3 took 25 minutes and not the 20
stated.
E
cat > summaries/prentice-2016-01.md <<'E'
The paper's central finding held up in this data: salamander retinal activity falls into discrete collective modes that are well separated and far more reproducible across stimulus repeats than individual spike words. The claim that the hidden Markov model outperforms the K-pairwise maximum entropy model did not reproduce, by a very small margin that rests on a fitting method the paper does not describe. Modes with receptive fields smaller or larger than their cells' appeared, but their numbers and sizes matched only in part, as the outcome depends on how the radius error is estimated. Simulated independent cells needed fewer modes than real ones, but about 20 to 25, not the reported 6. Whether some modes simply match their cells' field sizes could not be tested.
E
wc -w summaries/prentice-2016-01.md; grep -nE -i '—|rather|\*\*' docs/pilot-notes/prentice-2016-01.md summaries/prentice-2016-01.md; awk 'length>80' docs/pilot-notes/prentice-2016-01.md; git status --short docs summaries attempts entries claims
```

```
126 summaries/prentice-2016-01.md
?? docs/pilot-notes/prentice-2016-01.md
?? summaries/prentice-2016-01.md
```

**Agent calls Bash**

```bash
cat > summaries/prentice-2016-01.md <<'E'
The paper's central finding held up in this data: salamander retinal activity falls into collective modes that are well separated and far more reproducible across stimulus repeats than individual spike words. The claim that the hidden Markov model outperforms the K-pairwise maximum entropy model did not reproduce, by a small margin that rests on a fitting method the paper does not describe. Modes with receptive fields smaller or larger than their cells' appeared, but their numbers and sizes matched only in part, probably because the paper leaves the radius error unclear. Simulated independent cells needed fewer modes than real ones, though not as few as the reported 6. Whether some modes simply match their cells' field sizes could not be tested.
E
python - <<'E'
p='docs/pilot-notes/prentice-2016-01.md'
s=open(p).read()
for a,b in [("as other folds, data and seeds fall outside 30 to 70.","as some other folds, data and seeds fall outside 30 to 70."),
("bootstrap error gives 18 and would reproduce it.","bootstrap error gives 18 and would reproduce it, and the formula's error taken\n5 times larger gives 15 and would not.")]:
    assert s.count(a)==1; s=s.replace(a,b)
open(p,'w').write(s)
E
wc -w summaries/prentice-2016-01.md; awk 'length>80' docs/pilot-notes/prentice-2016-01.md; cat docs/pilot-notes/prentice-2016-01.md
```

```
121 summaries/prentice-2016-01.md
as some other folds, data and seeds fall outside 30 to 70. Of the 50 checkerboard
# prentice-2016, Prentice et al. 2016

Thirty claims reproduced on the dataset, eight partially and eight not
reproduced, and one, `figs4-independent-modes-match-cells`, is blocked
(`other`). Eight outcomes rest on an assumption: the fitting algorithm of the
K-pairwise model, the data and folds of the Figure 9 cross-validation, and the
smoothing kernel and radius error of the receptive fields. Nine are marked seed
sensitive. The first verification round agreed with 44 of the 47 outcomes; the
author took the verifier's outcome for `fig7f-spike-count-distribution`
(partially to not reproduced) and, after adding a grid point at 25 modes, for
`fig9-ln-model-6-modes` (not to partially reproduced), and kept
`fig9-checkerboard-50-modes` as reproduced, now marked as assumed. The second
round agreed with all 47 and nothing was proposed after it, so there was no
third round. It pins version 1813, the only one published. The paper, Prentice,
Marre, Ioffe, Loback, Tkacik and Berry, "Error-Robust Modes of the Retinal
Population Code" (PLoS Comput Biol 12(11):e1005148), fits a hidden Markov model
with tree-structured emissions to the spikes of 140 to 170 salamander retinal
ganglion cells, and reports that the population response falls into collective
[... 81 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import textwrap
p='docs/pilot-notes/prentice-2016-01.md'
b=open(p).read().strip().split('\n\n')
b[1]=textwrap.fill(' '.join(b[1].split()),80,break_long_words=False,break_on_hyphens=False)
open(p,'w').write('\n\n'.join(b)+'\n')
p='summaries/prentice-2016-01.md'
s=open(p).read()
for a,c in [("by a small margin that rests on a fitting method the paper does not describe","by a small margin resting on a fitting method the paper does not describe"),("far more reproducible across stimulus repeats than individual spike words","far more reproducible across repeats than individual spike words"),("Whether some modes simply match their cells' field sizes","Whether some modes match their cells' field sizes")]:
    assert a in s; s=s.replace(a,c)
open(p,'w').write(s)
E
wc -w summaries/prentice-2016-01.md; cat summaries/prentice-2016-01.md; awk 'length>80' docs/pilot-notes/prentice-2016-01.md; sed -n 1,58p docs/pilot-notes/prentice-2016-01.md; git status --short docs summaries attempts entries claims
```

```
118 summaries/prentice-2016-01.md
The paper's central finding held up in this data: salamander retinal activity falls into collective modes that are well separated and far more reproducible across repeats than individual spike words. The claim that the hidden Markov model outperforms the K-pairwise maximum entropy model did not reproduce, by a small margin resting on a fitting method the paper does not describe. Modes with receptive fields smaller or larger than their cells' appeared, but their numbers and sizes matched only in part, probably because the paper leaves the radius error unclear. Simulated independent cells needed fewer modes than real ones, though not as few as the reported 6. Whether some modes match their cells' field sizes could not be tested.
# prentice-2016, Prentice et al. 2016

Thirty claims reproduced on the dataset, eight partially and eight not
reproduced, and one, `figs4-independent-modes-match-cells`, is blocked
(`other`). Eight outcomes rest on an assumption: the fitting algorithm of the
K-pairwise model, the data and folds of the Figure 9 cross-validation, and the
smoothing kernel and radius error of the receptive fields. Nine are marked seed
sensitive. The first verification round agreed with 44 of the 47 outcomes; the
author took the verifier's outcome for `fig7f-spike-count-distribution`
(partially to not reproduced) and, after adding a grid point at 25 modes, for
`fig9-ln-model-6-modes` (not to partially reproduced), and kept
`fig9-checkerboard-50-modes` as reproduced, now marked as assumed. The second
round agreed with all 47 and nothing was proposed after it, so there was no
third round. It pins version 1813, the only one published. The paper, Prentice,
Marre, Ioffe, Loback, Tkacik and Berry, "Error-Robust Modes of the Retinal
Population Code" (PLoS Comput Biol 12(11):e1005148), fits a hidden Markov model
with tree-structured emissions to the spikes of 140 to 170 salamander retinal
ganglion cells, and reports that the population res
[... 42 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import textwrap
p='docs/pilot-notes/prentice-2016-01.md'
b=open(p).read().strip().split('\n\n')
t=' '.join(b[1].split())
a="as reproduced, now marked as assumed."
assert a in t
t=t.replace(a,"as reproduced on its stated assumption.")
b[1]=textwrap.fill(t,80,break_long_words=False,break_on_hyphens=False)
open(p,'w').write('\n\n'.join(b)+'\n')
E
cat docs/pilot-notes/prentice-2016-01.md | sed -n 1,16p; grep -nEi '—|rather|\*\*' docs/pilot-notes/prentice-2016-01.md summaries/prentice-2016-01.md
```

```
# prentice-2016, Prentice et al. 2016

Thirty claims reproduced on the dataset, eight partially and eight not
reproduced, and one, `figs4-independent-modes-match-cells`, is blocked
(`other`). Eight outcomes rest on an assumption: the fitting algorithm of the
K-pairwise model, the data and folds of the Figure 9 cross-validation, and the
smoothing kernel and radius error of the receptive fields. Nine are marked seed
sensitive. The first verification round agreed with 44 of the 47 outcomes; the
author took the verifier's outcome for `fig7f-spike-count-distribution`
(partially to not reproduced) and, after adding a grid point at 25 modes, for
`fig9-ln-model-6-modes` (not to partially reproduced), and kept
`fig9-checkerboard-50-modes` as reproduced on its stated assumption. The second
round agreed with all 47 and nothing was proposed after it, so there was no
third round. It pins version 1813, the only one published. The paper, Prentice,
Marre, Ioffe, Loback, Tkacik and Berry, "Error-Robust Modes of the Retinal
Population Code" (PLoS Comput Biol 12(11):e1005148), fits a hidden Markov model
```

**Agent**

I wrote the notes to `docs/pilot-notes/prentice-2016-01.md` and the summary to `summaries/prentice-2016-01.md`, and changed no other file. The dataset has no entry in `targets/dandisets.json`. Its entry is in `targets/dryad.json`, where the `catalystneuro` field is empty, so the notes leave out the conversion sentence. I took the paper's title from that same entry.

# prentice-2016, Prentice et al. 2016

Thirty claims reproduced on the dataset, eight partially and eight not reproduced, and one, `figs4-independent-modes-match-cells`, is blocked (`other`). Eight outcomes rest on an assumption: the fitting algorithm of the K-pairwise model, the data and folds of the Figure 9 cross-validation, and the smoothing kernel and radius error of the receptive fields. Nine are marked seed sensitive. The first verification round agreed with 44 of the 47 outcomes; the author took the verifier's outcome for `fig7f-spike-count-distribution` (partially to not reproduced) and, after adding a grid point at 25 modes, for `fig9-ln-model-6-modes` (not to partially reproduced), and kept `fig9-checkerboard-50-modes` as reproduced on its stated assumption. The second round agreed with all 47 and nothing was proposed after it, so there was no third round. It pins version 1813, the only one published. The paper, Prentice, Marre, Ioffe, Loback, Tkacik and Berry, "Error-Robust Modes of the Retinal Population Code" (PLoS Comput Biol 12(11):e1005148), fits a hidden Markov model with tree-structured emissions to the spikes of 140 to 170 salamander retinal ganglion cells, and reports that the population response falls into collective modes that are discriminable, reproducible over repeats and tuned to stimulus features that differ from those of single cells. The claims were written from the version of record and the supplement, without the main figure images, and no code was found. Every claim but the blocked one could be tested, the checkerboard stimulus claims on the non-repeated half only. The structure of the 70 modes of the natural movie mostly reproduces: median self-transition 0.701 (0.70), 12.8 cells per mode (13), 5.91 modes per cell (6) and a smallest nearest-neighbour d' of 1.58, though the best number of modes is 40 or 30, in the paper's range of 30 to 100 but below its 70. Dwell times of 43.8 to 103 ms do not match 20 to 77 ms; p / (1 - p) times 20 ms gives 19.8 to 76.7 ms on the authors' deposited fit, and a reader is asked in `questions/prentice-2016.yaml` whether the criterion should list it. The HMM scores below the K-pairwise model in all 10 splits, by a median of 0.013 nats per bin of about -13.06, an order that rests on an algorithm the paper does not describe. On the checkerboard the real data are best fit by 60 modes (50) and shuffled data by 1, but simulated linear-nonlinear data by 25 or 20 where the paper has 6, and the 60 is fragile, as some other folds, data and seeds fall outside 30 to 70. Of the 50 checkerboard modes 36 are intersection, 8 union, 2 dipole, 4 independent and 0 noise, against 24, 8, 3, 14 and 1; the paper's formula for the radius error comes out 11 to 15 times too small on known fields, and with an error 5 times larger all five counts would be within tolerance. The same formula leaves only 4 independent modes, too few for the blocked claim's test to reach p below 0.05, while a bootstrap error gives 18 and would reproduce it, and the formula's error taken 5 times larger gives 15 and would not. Over repeats, modes are far more reliable than words, and their median efficiency is 0.559 for the movie and 0.595 for the bar, in tolerance, but 0.533 for white noise against 0.44. The best number of modes does not grow with the number of cells (slope -0.48 or -0.18 against 0.63), in a run reduced to five sizes and two repetitions. Round 1 found the bias of the radius error, that the whole-recording grid ended at its own best value and that results at half the iterations were missing; in reply the grids were widened, the bootstrap added and a seventh notebook made. Round 2 found ten sentences the outputs did not support or that overstated them, which were corrected. The first clean run took about 59 minutes and the last, with seven notebooks, about 70; during development one parallel run hit the one-hour tool limit through thread oversubscription, which was fixed.

The second presentation of the non-repeated movie is a copy of the first (critical): a median of 99.2% of each cell's spikes (lowest cell 79.5%) lie within 0.1 ms of those in the first, at one shift for all cells, while the description says the movie was presented twice, and the deposited word counts count almost every bin twice (their sum is 180,001 for 90,001 bins). The deposited model fit of the checkerboard is not a fit of the deposited recording (major): it has 115 cells and 197,833 bins where the recording has 155 cells and 208,665 bins, and its expected spike count does not follow the recording's at any offset (correlation 0.008), so the 0.44 for white noise may come from another fit or data set. The checkerboard frames cover only the 34.4 minutes of non-repeated stimulation, with none for the 69 repeats, half of the 69.6 minute recording (major). The other findings on the data are minor. The deposited mode sequences are not the most likely paths of the deposited models, agreeing with the exact Viterbi path in 70% of bins for the movie and 78% for the bar. In the repeated movie's fit the fields data_frequency and model_probability hold each other's values, 68 of 100 log-likelihood values there and 8 of 100 in the checkerboard fit are not a number, and 11 spike trains of the repeated movie are not in time order. The moving bar lists 238 repeats, of which 108 last 60 s, as in the paper, and 130 last 6 s with no explanation. The spikes used for the movie fit start 600 s into the first presentation, which the files do not say, and the description gives the looped clip as 10 minutes long where the paper has 7. In the paper, the supplement's text gives 7 union modes where its Table 1 and the main text give 8, which the printed p of 0.0039 needs, and Figure S2 shows about 163 modes at 115 cells where the main text has 70 modes for 152 cells. Six questions are put to the paper's authors: how dwell time was computed, how the K-pairwise model was fitted, stopped and normalized, which data, folds and likelihood Figure 9 used, how large the smoothing kernel was and how the error of the radii was scaled, how r2 and the triplet correlation of Figure 7 are defined, and how the silent word was assigned in the random partition.

The author's points on the protocol: it forbids local paths and `check` rejects a literal `/tmp` path, while the Dryad guide says to read staged files there, so the path was built from its parts; seeds are set per claim but many claims share one fit, and one claim's seed was used per shared fit and recorded as a deviation; some criteria have no rule for a partial outcome, and the general definition was used; five seeds are costly for cross-validation, so the extra seeds of Figure 9 use one fold, or two for shuffled data, and `figs2-modes-against-cells` has two repetitions in their place; it does not say how to use the authors' own deposited fits, from which iteration counts and filter length were taken and which were otherwise shown for comparison only; the listed dwell-time readings miss the formula that matches the paper, which was printed as a variant and did not decide the outcome; and editing the README or `entry.yaml` appears to invalidate the executed copies, so the estimated runtimes were left there, though notebook 3 took 25 minutes and not the 20 stated.

**Summary**

The paper's central finding held up in this data: salamander retinal activity falls into collective modes that are well separated and far more reproducible across repeats than individual spike words. The claim that the hidden Markov model outperforms the K-pairwise maximum entropy model did not reproduce, by a small margin resting on a fitting method the paper does not describe. Modes with receptive fields smaller or larger than their cells' appeared, but their numbers and sizes matched only in part, probably because the paper leaves the radius error unclear. Simulated independent cells needed fewer modes than real ones, though not as few as the reported 6. Whether some modes match their cells' field sizes could not be tested.

## End of run

15 turns, 1 minutes, $1.46 at API prices, result: success.
