# pavlov-2020 · recorder · run 53003824202

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); do echo "=== $f"; cat $f; done; python tools/readme_row.py pavlov-2020; ls transcripts/pavlov-2020 summaries | head -50; cat attempts/pavlov-2020-01.yaml
```

```
<persisted-output>
Output too large (122.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/457f5b8e-0dd5-4941-b5cd-af06ae79379c/tool-results/bawj2brud.txt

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
cat claims/pavlov-2020.yaml; grep -n -B12 -A25 'ds003655' targets/dandisets.json
```

```
<persisted-output>
Output too large (42.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/457f5b8e-0dd5-4941-b5cd-af06ae79379c/tool-results/bh0ze0cub.txt

Preview (first 2KB):
# Claims for Pavlov & Kotchoubey (2020), Scientific Reports, "The electrophysiological underpinnings
# of variation in verbal working memory capacity", tested on OPENNEURO:ds003655.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-31,
# protocol as stated in docs/protocol.md.
#
# Text read: the version of record as served by PubMed Central (PMC7527344, JATS, flattened to
# text), complete with Methods, and the supplement (41598_2020_72940_MOESM1_ESM.docx: Figures S1 to
# S5, Tables S1 to S4, model formulas). The numbers of Figure S5 were read from the text records of
# its embedded vector image. The images of the main figures (1 to 4) were not supplied; their legends
# are in the text, and no claim below takes a number from them. The paper links no analysis code, and
# none was read. No data file of the dataset was looked at, only its title, archive summary (156
# subjects, EEG, one task) and identifiers.
#
# Data the paper used (Methods): 156 participants (82 females, mean age 21.23, SD 3.22), left from 186
# after excluding 8 with overall accuracy below 60% and 22 with fewer than 12 clean trials in any
# condition. One session of a verbal working memory task: 2 tasks (Retention, cue word "forward";
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/pavlov-2020 && for f in author-report.md $(ls *-report.md | grep -v author-report); do echo "=== $f"; cat $f; done
```

```
<persisted-output>
Output too large (36.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/457f5b8e-0dd5-4941-b5cd-af06ae79379c/tool-results/bdtn52s9d.txt

Preview (first 2KB):
=== author-report.md
The attempt on pavlov-2020 is finished: all 28 claims were tested. 20 are reproduced, 7 partially reproduced, 1 not reproduced and none blocked. The entry passes its checks, ran cleanly from a fresh environment, and the handover package is built. I haven't verified it, committed it or pushed it.

## 1. Outcomes

| Claim | Outcome | Main numbers (paper) |
|---|---|---|
| fig1b-accuracy-task-load | reproduced | F 432.1 and 138.0 (431.8 and 138.8) |
| fig1b-task-load-interaction | reproduced* | F 22.7 (22.1) |
| fig1b-pairwise-conditions | reproduced | pattern holds in 8 of 8 readings |
| figs1-evoked-response-early-delay | reproduced* | two peaks, at -6.52 and -6.24 s |
| figs2-s4-roi-topography | reproduced* | all three bands agree |
| fig2-theta-task-performance-interaction | reproduced* | β -2.88, p 0.0048 (-3.07, 0.004); fragile |
| fig2-theta-high-performers | reproduced* | 23.5% against 13.3% |
| fig2-theta-main-effect-task | reproduced* | β -3.28 (-3.41) |
| fig2c-theta-executive-index | partial* | rho 0.200, p 0.013 (0.24, 0.002) |
[... 14 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/457f5b8e-0dd5-4941-b5cd-af06ae79379c/tool-results/bdtn52s9d.txt"
}
```

```
1	=== author-report.md
2	The attempt on pavlov-2020 is finished: all 28 claims were tested. 20 are reproduced, 7 partially reproduced, 1 not reproduced and none blocked. The entry passes its checks, ran cleanly from a fresh environment, and the handover package is built. I haven't verified it, committed it or pushed it.
3	
4	## 1. Outcomes
5	
6	| Claim | Outcome | Main numbers (paper) |
7	|---|---|---|
8	| fig1b-accuracy-task-load | reproduced | F 432.1 and 138.0 (431.8 and 138.8) |
9	| fig1b-task-load-interaction | reproduced* | F 22.7 (22.1) |
10	| fig1b-pairwise-conditions | reproduced | pattern holds in 8 of 8 readings |
11	| figs1-evoked-response-early-delay | reproduced* | two peaks, at -6.52 and -6.24 s |
12	| figs2-s4-roi-topography | reproduced* | all three bands agree |
13	| fig2-theta-task-performance-interaction | reproduced* | β -2.88, p 0.0048 (-3.07, 0.004); fragile |
14	| fig2-theta-high-performers | reproduced* | 23.5% against 13.3% |
15	| fig2-theta-main-effect-task | reproduced* | β -3.28 (-3.41) |
16	| fig2c-theta-executive-index | partial* | rho 0.200, p 0.013 (0.24, 0.002) |
17	| figs5-theta-by-task-correlations | partial* | rho 0.167 (0.2) |
18	| theta-retention-no-correlation | reproduced* | rho -0.003 (-0.01) |
19	| theta-retention-load5-no-correlation | reproduced* | rho -0.008 (-0.03) |
20	| fig3-alpha-no-performance-effect | reproduced* | smallest p 0.097 |
[... 368 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/457f5b8e-0dd5-4941-b5cd-af06ae79379c/tool-results/bh0ze0cub.txt"
}
```

```
1	# Claims for Pavlov & Kotchoubey (2020), Scientific Reports, "The electrophysiological underpinnings
2	# of variation in verbal working memory capacity", tested on OPENNEURO:ds003655.
3	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-31,
4	# protocol as stated in docs/protocol.md.
5	#
6	# Text read: the version of record as served by PubMed Central (PMC7527344, JATS, flattened to
7	# text), complete with Methods, and the supplement (41598_2020_72940_MOESM1_ESM.docx: Figures S1 to
8	# S5, Tables S1 to S4, model formulas). The numbers of Figure S5 were read from the text records of
9	# its embedded vector image. The images of the main figures (1 to 4) were not supplied; their legends
10	# are in the text, and no claim below takes a number from them. The paper links no analysis code, and
11	# none was read. No data file of the dataset was looked at, only its title, archive summary (156
12	# subjects, EEG, one task) and identifiers.
13	#
14	# Data the paper used (Methods): 156 participants (82 females, mean age 21.23, SD 3.22), left from 186
15	# after excluding 8 with overall accuracy below 60% and 22 with fewer than 12 clean trials in any
16	# condition. One session of a verbal working memory task: 2 tasks (Retention, cue word "forward";
17	# Manipulation, cue word "alphabetical") by 3 loads (5, 6, 7 Cyrillic letters), 20 consecutive trials per
18	# condition, blocks in random order. A trial: exclamation mark 200 ms, fixation 3000 ms, cue 600 ms,
19	# letters 3000 ms, delay 6700 ms, letter-digit probe 1000 ms, button press (correct or wrong). EEG from
20	# 19 electrodes (10-20 system, averaged earlobes reference) and 2 EOG, 500 Hz, 150 Hz low-pass.
[... 641 more lines not kept]
```

**Agent calls Bash**

```bash
cd  for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); do echo "=== $f"; cat $f; done; python tools/readme_row.py pavlov-2020; ls transcripts/pavlov-2020; ls summaries | tail -4; head -1 docs/pilot-notes/knierim-2000-02.md; wc attempts/pavlov-2020-01.yaml
```

**Agent calls Read**

```json
{
 "file_path": "attempts/pavlov-2020-01.yaml",
 "allow_large": true
}
```

```
<persisted-output>
Output too large (36.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/457f5b8e-0dd5-4941-b5cd-af06ae79379c/tool-results/bb6zkgqq6.txt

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
1	schema_version: 3
2	id: pavlov-2020-01
3	datasets:
4	- archive: openneuro
5	  id: ds003655
6	  version: 1.0.2
7	  doi: 10.18112/openneuro.ds003655.v1.0.2
8	  relation: primary
9	paper: doi:10.1038/s41598-020-72940-5
10	date: '2026-12-31'
11	entry: pavlov-2020
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 1252 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/457f5b8e-0dd5-4941-b5cd-af06ae79379c/tool-results/bb6zkgqq6.txt"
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
[... 516 more lines not kept]
```

**Agent calls Grep**

```json
{
 "pattern": "ds003655",
 "path": "targets/dandisets.json",
 "output_mode": "content",
 "context": 20
}
```

```
No matches found
```

**Agent calls Bash**

```bash
python tools/readme_row.py pavlov-2020; ls transcripts/pavlov-2020; ls -t summaries | head -4; for f in $(git log --diff-filter=A --name-only --format= -- summaries | head -n 3); do echo "== $f"; cat $f; done; wc -w $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5)
```

```
| [OPENNEURO:ds003655](https://openneuro.org/datasets/ds003655/versions/1.0.2) | [Pavlov et al. 2020](https://doi.org/10.1038/s41598-020-72940-5) | 22 | 6 | 0 | 0 | [`pavlov-2020`](entries/pavlov-2020) |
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
verifier-1-report.md
verifier-1.md
verifier-2-report.md
verifier-2.md
zhu-2026-01.md
zheng-2024-01.md
zhu-2023-02.md
zheng-2026-01.md
== summaries/README.md
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
grep -rn "003655\|pavlov" targets README.md 2>/dev/null | cut -c1-600 | head; ls targets; python - <<'E'
import json,itertools
d=json.load(open('targets/dandisets.json'))
print(type(d), list(d)[:5] if isinstance(d,dict) else d[0])
E
grep -rln "openneuro\|OPENNEURO" docs/pilot-notes | head -5; grep -c "assumed: true" attempts/pavlov-2020-01.yaml; grep -rh "CatalystNeuro" docs/pilot-notes | head -5; git status --short
```

```
targets/crcns.json:1679:     "title": "Dynamic modulation of activity in cerebellar nuclei neurons during pavlovian eyeblink conditioning in mice",
targets/openneuro.json:45853:   "id": "ds003655",
targets/openneuro.json:45855:   "url": "https://openneuro.org/datasets/ds003655/versions/1.0.2",
targets/openneuro.json:45856:   "doi": "10.18112/openneuro.ds003655.v1.0.2",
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
[... 22 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 45845,45900p targets/openneuro.json; cat docs/pilot-notes/dimakopoulos-2022-01.md | head -30; ls -la scripts
```

```
"preprint": false,
     "pmid": "33168623",
     "pmcid": "PMC7726546"
    }
   ],
   "catalystneuro": []
  },
  {
   "id": "ds003655",
   "name": "VerbalWorkingMemory",
   "url": "https://openneuro.org/datasets/ds003655/versions/1.0.2",
   "doi": "10.18112/openneuro.ds003655.v1.0.2",
   "published_version": "1.0.2",
   "git_commit": "4807ef6e9930eddb6baa531be18118035f3e827c",
   "versions": 3,
   "latest": true,
   "published": "2023-05-31",
   "license": "CC0",
   "bids_version": "1.1.1",
   "modalities": [
[... 67 more lines not kept]
```

**Agent**

The dataset's entry is in `targets/openneuro.json`, not `targets/dandisets.json`. I'm checking its `catalystneuro` field there, then writing the two files.

**Agent calls Bash**

```bash
python - <<'E'
import json
d=json.load(open('targets/openneuro.json'))
t=[x for x in d['targets'] if x['id']=='ds003655'][0]
print(t.get('catalystneuro','MISSING')); print(json.dumps(t.get('papers',t.get('publications')),indent=1)[:1500])
E
cat > docs/pilot-notes/pavlov-2020-01.md <<'E'
# pavlov-2020, Pavlov et al. 2020

Twenty-two claims reproduced on the dataset and six partially; none is not
reproduced and none is blocked. Twenty-five outcomes rest on an assumption, for
the EEG claims mostly the rule used to remove eye components and artefact trials,
which the paper did by eye, and a baseline averaged over the trials of a
condition, which the paper does not specify. The first verification round agreed
with 27 of the 28 outcomes and gave `figs4-beta-task-load-interaction` as
partially reproduced where the record had not reproduced. The author's first run
had 20 reproduced, seven partially and one not reproduced; the revision after
round 1 changed that claim and `fig4-beta-task-performance-interaction` to
reproduced. The second round agreed with all 28 and withdrew its objection, and
nothing was proposed after it, so there was no third round. It pins version
1.0.2. The paper, Pavlov and Kotchoubey, "The electrophysiological underpinnings
of variation in verbal working memory capacity" (Scientific Reports,
doi:10.1038/s41598-020-72940-5), records EEG in 156 participants who hold 5, 6 or
7 letters in memory as given (Retention) or in alphabetical order (Manipulation),
and reports that theta at Fz and central beta during the delay relate to
performance differently in the two tasks, with opposite signs, while posterior
alpha does not relate to it. The claims were written from the version of record
and the supplement, without the images of Figures 1 to 4, so the mean accuracies
of Figure 1B are not tested; the paper links no code. Every claim could be tested,
on 155 participants, as one recording is in the dataset twice. The behaviour
reproduces, with F 432.1 for Task and 138.0 for Load against 431.8 and 138.8, and
the paper's values come out with all 156 rows. The theta interaction reproduces
at -2.88 (p = 0.0048) against -3.07, but it is fragile: p is under 0.005 in 6 of
16 combinations of amplitude limit and eye cleaning, and 0.005 or more in 50 of
155 fits with one participant left out. The beta interaction is 1.37 (p = 0.0014)
against 1.51, with p under 0.005 in 5 of the 16. The beta index, Manipulation
minus Retention, correlates with performance at rho -0.250 against -0.26, and the
alpha claims of no relation hold. Six claims are partial: the theta index has rho
0.200 (p = 0.012) against 0.24, its residual change score 0.1965 against 0.24, and
the correlations within Manipulation are 0.167 for theta and -0.169 for beta
against 0.2 and -0.23; the beta intercept is -10.19 against -8.95; and the model
with both indices is preferred with a Bayes factor of 54.9 against 135.48. Round 1
found that the rule of always keeping 12 trials per condition let in three trials
of sub-038 between 631 and 1506 microvolts, which decided the two beta outcomes
(p = 0.0056 and 0.17 with them, 0.0014 and 0.0010 without). The rule now keeps no
trial of 500 microvolts or more, a change made with its effect known, as the
record says. Round 1 also found that the baseline had been chosen by comparison
with the paper's tables, so agreement with them is not independent support, and
that outcomes near a threshold depend on the cleaning; in reply the author added
the grid of cleanings, the fits with each participant left out and a reading
without the 12 participants whose marker timing is not established. Round 2 found
sentences the outputs did not support, among them a comparison with a fit in R
that no output showed, and an incomplete list of the outcomes that change with the
cleaning, which were corrected. That the rest of the cleaning rule was fixed
before any claim was computed is shown only by the transcript of the author's
first run. The mixed models were fitted with code written for the entry, as R
cannot be installed in its locked environment. The author asked a reader no
questions. The notebook ran in 469 s at first, 556 s after round 1 and 676 s at
the end. Nothing failed in the first clean run; earlier development runs had
small code errors, which were fixed.

sub-146 and sub-149 are one recording deposited as two participants (critical):
their EEG files have the same checksum, their events files are identical, and
sex, age and all six accuracies are equal, with only `orig_ID` differing (176 and
179), in versions 1.0.0, 1.0.1 and 1.0.2. The dataset so holds 155 distinct
recordings, and as the paper's ANOVA values are obtained exactly with both rows,
the copy was also in its behavioural analysis; which identifier is right, and
whether another participant's data were lost, cannot be told from the files. The
recordings are raw and carry no ICA weights, no list of the eye components
removed and no marks of the rejected epochs, so the paper's trial selection
cannot be recovered, and theta, alpha and beta results near its 0.005 level
change with the rule used in its place (major). The other findings on the data
are minor. 947 of 18719 trials hold more than one response marker and 107 hold
none, and no file says which response counts; the accuracies of
`participants.tsv` follow the last press, with no press counted as incorrect,
and taking the first press changes 304 of 936 values by up to 25 points. sub-060
has the markers of 119 trials, with 19 in Retention of 6 letters where every
other condition has 20, and a gap of 67.5 s between two probes suggests that one
trial was not marked. The events files hold 862 events of type STATUS with values
1, 2 and 3 that are not described, and `events.json` has no entry for the column
`trial_type`. In the paper, the p-value of the main effect of Performance on
alpha is 0.359 in the Results and 0.395 in Supplementary Table S2, whose t of
-0.85 fits 0.395. The questions put to the paper's authors are whether the percent
change used each trial's own baseline or one averaged over trials, where Tables
S1 to S4 fit the average over a condition; which components and epochs were
removed, as in sub-038 only 9 of 20 trials of Manipulation of 5 letters stay under
500 microvolts here while the paper required at least 12 clean ones; and which
pairwise test and correction, Bayes factor prior, residual change score,
Cronbach's alpha items, input of the alpha by load regression, coding of the mixed
models and scoring of missing responses were used.

The author's points on the protocol: its step on readings assumes a short list,
while cleaning by eye leaves unlimited choices, and one rule was fixed before any
claim was computed, with 10 variants shown; it does not say what to do when a rule
set in advance turns out to have a flaw after the results are seen, and in the
first run the rule was kept and the effect disclosed; counting each recording once
conflicts with matching the paper's n when the paper counted the copy, and 155
were used with 156 shown; it does not say whether printed results may be used to
choose a reading, which was done for the baseline and stated, though one of the
values used, the beta intercept, is itself tested by a claim; it gives no guidance
on methods that exist only in R, which were rewritten in Python; listing every
file identifier in the header is impractical for 315 files, and a notebook cell
prints them; and it is unclear on when to set `assumed` if only some readings
differ, and it was set on every EEG claim and on the one behavioural claim whose
readings disagree.
E
cat > summaries/pavlov-2020-01.md <<'E'
The paper's main findings largely held up in this data: during the memory delay, frontal theta and central beta relate to working memory performance differently when letters are reordered than when they are only held, and posterior alpha does not relate to it. The theta result is fragile, as its significance depends on how artefacts are removed, which the paper did by eye without giving a rule. The theta increase from holding to reordering did track performance, but more weakly than reported (rho 0.20 against 0.24), most likely for the same reason. The matching beta correlation reproduced, and combining both signals still predicted performance best, though with weaker evidence. The effects of task and memory load on accuracy reproduced closely.
E
wc -w docs/pilot-notes/pavlov-2020-01.md summaries/pavlov-2020-01.md; grep -nE "—|–|\brather\b|\*\*" docs/pilot-notes/pavlov-2020-01.md summaries/pavlov-2020-01.md; awk 'length>82' docs/pilot-notes/pavlov-2020-01.md; git status --short docs summaries
```

```
[]
[
 {
  "doi": "10.1038/s41598-020-72940-5",
  "title": "The electrophysiological underpinnings of variation in verbal working memory capacity",
  "relation": "metadata",
  "resource_type": "JournalArticle",
  "preprint": false,
  "pmid": "32999329",
  "pmcid": "PMC7527344"
 }
]
1275 docs/pilot-notes/pavlov-2020-01.md
 120 summaries/pavlov-2020-01.md
1395 total
?? docs/pilot-notes/pavlov-2020-01.md
?? summaries/pavlov-2020-01.md
```

**Agent calls Bash**

```bash
cat > summaries/pavlov-2020-01.md <<'E'
The paper's main findings largely held up in this data: during the memory delay, theta at Fz and central beta relate to performance differently when letters are reordered than when they are only held, and posterior alpha does not relate to it. Both interactions are fragile, as their significance depends on how artefacts are removed, which the paper did by eye without giving a rule. The theta difference between tasks tracked performance more weakly than reported (rho 0.20 against 0.24), most likely for the same reason. The matching beta correlation reproduced, and combining both signals still predicted performance best, though with weaker evidence. The effects of task and memory load on accuracy reproduced closely.
E
wc -w summaries/pavlov-2020-01.md; git status --short docs summaries; cat docs/pilot-notes/pavlov-2020-01.md
```

```
114 summaries/pavlov-2020-01.md
?? docs/pilot-notes/pavlov-2020-01.md
?? summaries/pavlov-2020-01.md
# pavlov-2020, Pavlov et al. 2020

Twenty-two claims reproduced on the dataset and six partially; none is not
reproduced and none is blocked. Twenty-five outcomes rest on an assumption, for
the EEG claims mostly the rule used to remove eye components and artefact trials,
which the paper did by eye, and a baseline averaged over the trials of a
condition, which the paper does not specify. The first verification round agreed
with 27 of the 28 outcomes and gave `figs4-beta-task-load-interaction` as
partially reproduced where the record had not reproduced. The author's first run
had 20 reproduced, seven partially and one not reproduced; the revision after
round 1 changed that claim and `fig4-beta-task-performance-interaction` to
reproduced. The second round agreed with all 28 and withdrew its objection, and
nothing was proposed after it, so there was no third round. It pins version
1.0.2. The paper, Pavlov and Kotchoubey, "The electrophysiological underpinnings
of variation in verbal working memory capacity" (Scientific Reports,
doi:10.1038/s41598-020-72940-5), records EEG in 156 participants who hold 5, 6 or
7 letters in memory as given (Retention) or in alphabetical order (Manipulation),
[... 81 more lines not kept]
```

**Agent**

Both files are written: `docs/pilot-notes/pavlov-2020-01.md` and `summaries/pavlov-2020-01.md`. I changed nothing else and committed nothing. The dataset's entry is in `targets/openneuro.json`, not `targets/dandisets.json`. Its `catalystneuro` field is empty, so the notes don't open with the CatalystNeuro sentence.

# pavlov-2020, Pavlov et al. 2020

Twenty-two claims reproduced on the dataset and six partially; none is not
reproduced and none is blocked. Twenty-five outcomes rest on an assumption, for
the EEG claims mostly the rule used to remove eye components and artefact trials,
which the paper did by eye, and a baseline averaged over the trials of a
condition, which the paper does not specify. The first verification round agreed
with 27 of the 28 outcomes and gave `figs4-beta-task-load-interaction` as
partially reproduced where the record had not reproduced. The author's first run
had 20 reproduced, seven partially and one not reproduced; the revision after
round 1 changed that claim and `fig4-beta-task-performance-interaction` to
reproduced. The second round agreed with all 28 and withdrew its objection, and
nothing was proposed after it, so there was no third round. It pins version
1.0.2. The paper, Pavlov and Kotchoubey, "The electrophysiological underpinnings
of variation in verbal working memory capacity" (Scientific Reports,
doi:10.1038/s41598-020-72940-5), records EEG in 156 participants who hold 5, 6 or
7 letters in memory as given (Retention) or in alphabetical order (Manipulation),
and reports that theta at Fz and central beta during the delay relate to
performance differently in the two tasks, with opposite signs, while posterior
alpha does not relate to it. The claims were written from the version of record
and the supplement, without the images of Figures 1 to 4, so the mean accuracies
of Figure 1B are not tested; the paper links no code. Every claim could be tested,
on 155 participants, as one recording is in the dataset twice. The behaviour
reproduces, with F 432.1 for Task and 138.0 for Load against 431.8 and 138.8, and
the paper's values come out with all 156 rows. The theta interaction reproduces
at -2.88 (p = 0.0048) against -3.07, but it is fragile: p is under 0.005 in 6 of
16 combinations of amplitude limit and eye cleaning, and 0.005 or more in 50 of
155 fits with one participant left out. The beta interaction is 1.37 (p = 0.0014)
against 1.51, with p under 0.005 in 5 of the 16. The beta index, Manipulation
minus Retention, correlates with performance at rho -0.250 against -0.26, and the
alpha claims of no relation hold. Six claims are partial: the theta index has rho
0.200 (p = 0.012) against 0.24, its residual change score 0.1965 against 0.24, and
the correlations within Manipulation are 0.167 for theta and -0.169 for beta
against 0.2 and -0.23; the beta intercept is -10.19 against -8.95; and the model
with both indices is preferred with a Bayes factor of 54.9 against 135.48. Round 1
found that the rule of always keeping 12 trials per condition let in three trials
of sub-038 between 631 and 1506 microvolts, which decided the two beta outcomes
(p = 0.0056 and 0.17 with them, 0.0014 and 0.0010 without). The rule now keeps no
trial of 500 microvolts or more, a change made with its effect known, as the
record says. Round 1 also found that the baseline had been chosen by comparison
with the paper's tables, so agreement with them is not independent support, and
that outcomes near a threshold depend on the cleaning; in reply the author added
the grid of cleanings, the fits with each participant left out and a reading
without the 12 participants whose marker timing is not established. Round 2 found
sentences the outputs did not support, among them a comparison with a fit in R
that no output showed, and an incomplete list of the outcomes that change with the
cleaning, which were corrected. That the rest of the cleaning rule was fixed
before any claim was computed is shown only by the transcript of the author's
first run. The mixed models were fitted with code written for the entry, as R
cannot be installed in its locked environment. The author asked a reader no
questions. The notebook ran in 469 s at first, 556 s after round 1 and 676 s at
the end. Nothing failed in the first clean run; earlier development runs had
small code errors, which were fixed.

sub-146 and sub-149 are one recording deposited as two participants (critical):
their EEG files have the same checksum, their events files are identical, and
sex, age and all six accuracies are equal, with only `orig_ID` differing (176 and
179), in versions 1.0.0, 1.0.1 and 1.0.2. The dataset so holds 155 distinct
recordings, and as the paper's ANOVA values are obtained exactly with both rows,
the copy was also in its behavioural analysis; which identifier is right, and
whether another participant's data were lost, cannot be told from the files. The
recordings are raw and carry no ICA weights, no list of the eye components
removed and no marks of the rejected epochs, so the paper's trial selection
cannot be recovered, and theta, alpha and beta results near its 0.005 level
change with the rule used in its place (major). The other findings on the data
are minor. 947 of 18719 trials hold more than one response marker and 107 hold
none, and no file says which response counts; the accuracies of
`participants.tsv` follow the last press, with no press counted as incorrect,
and taking the first press changes 304 of 936 values by up to 25 points. sub-060
has the markers of 119 trials, with 19 in Retention of 6 letters where every
other condition has 20, and a gap of 67.5 s between two probes suggests that one
trial was not marked. The events files hold 862 events of type STATUS with values
1, 2 and 3 that are not described, and `events.json` has no entry for the column
`trial_type`. In the paper, the p-value of the main effect of Performance on
alpha is 0.359 in the Results and 0.395 in Supplementary Table S2, whose t of
-0.85 fits 0.395. The questions put to the paper's authors are whether the percent
change used each trial's own baseline or one averaged over trials, where Tables
S1 to S4 fit the average over a condition; which components and epochs were
removed, as in sub-038 only 9 of 20 trials of Manipulation of 5 letters stay under
500 microvolts here while the paper required at least 12 clean ones; and which
pairwise test and correction, Bayes factor prior, residual change score,
Cronbach's alpha items, input of the alpha by load regression, coding of the mixed
models and scoring of missing responses were used.

The author's points on the protocol: its step on readings assumes a short list,
while cleaning by eye leaves unlimited choices, and one rule was fixed before any
claim was computed, with 10 variants shown; it does not say what to do when a rule
set in advance turns out to have a flaw after the results are seen, and in the
first run the rule was kept and the effect disclosed; counting each recording once
conflicts with matching the paper's n when the paper counted the copy, and 155
were used with 156 shown; it does not say whether printed results may be used to
choose a reading, which was done for the baseline and stated, though one of the
values used, the beta intercept, is itself tested by a claim; it gives no guidance
on methods that exist only in R, which were rewritten in Python; listing every
file identifier in the header is impractical for 315 files, and a notebook cell
prints them; and it is unclear on when to set `assumed` if only some readings
differ, and it was set on every EEG claim and on the one behavioural claim whose
readings disagree.

**Summary**

The paper's main findings largely held up in this data: during the memory delay, theta at Fz and central beta relate to performance differently when letters are reordered than when they are only held, and posterior alpha does not relate to it. Both interactions are fragile, as their significance depends on how artefacts are removed, which the paper did by eye without giving a rule. The theta difference between tasks tracked performance more weakly than reported (rho 0.20 against 0.24), most likely for the same reason. The matching beta correlation reproduced, and combining both signals still predicted performance best, though with weaker evidence. The effects of task and memory load on accuracy reproduced closely.

## End of run

15 turns, 1 minutes, $1.18 at API prices, result: success.
