# burleigh-2023 · recorder · run 53234662123

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5; python tools/readme_row.py burleigh-2023; ls -la transcripts/burleigh-2023 summaries | head -60; wc attempts/burleigh-2023-01.yaml claims/burleigh-2023.yaml transcripts/burleigh-2023/*.md; grep -n "ds004393" -B15 -A25 targets/dandisets.json | head -120
```

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); do echo "=== $f"; cat $f; done; head -3 docs/pilot-notes/knierim-2000-02.md
```

**Agent calls Read**

```json
{
 "file_path": "attempts/burleigh-2023-01.yaml"
}
```

**Agent calls Read**

```json
{
 "file_path": "claims/burleigh-2023.yaml"
}
```

```
docs/pilot-notes/abramson-2023-01.md
docs/pilot-notes/adams-2017-01.md
docs/pilot-notes/aerts-2018-01.md
docs/pilot-notes/agarwal-2018-01.md
docs/pilot-notes/aimon-2019-01.md
| [OPENNEURO:ds004393](https://openneuro.org/datasets/ds004393/versions/1.0.4) | [Burleigh et al. 2023](https://doi.org/10.1093/scan/nsac063) | 36 (+4) | 4 | 3 (+5) | 3 | [`burleigh-2023`](entries/burleigh-2023) |
summaries:
total 3520
drwxr-xr-x  2 runner runner 36864 Jan  2 02:17 .
drwxr-xr-x 19 runner runner  4096 Jan  2 02:17 ..
-rw-r--r--  1 runner runner   213 Jan  2 02:17 README.md
-rw-r--r--  1 runner runner   719 Jan  2 02:17 abramson-2023-01.md
-rw-r--r--  1 runner runner   762 Jan  2 02:17 adams-2017-01.md
-rw-r--r--  1 runner runner   767 Jan  2 02:17 aerts-2018-01.md
-rw-r--r--  1 runner runner   706 Jan  2 02:17 agarwal-2018-01.md
-rw-r--r--  1 runner runner   734 Jan  2 02:17 aimon-2019-01.md
-rw-r--r--  1 runner runner   758 Jan  2 02:17 aksenov-2026-01.md
-rw-r--r--  1 runner runner   701 Jan  2 02:17 alagapan-2016-01.md
-rw-r--r--  1 runner runner   721 Jan  2 02:17 alasfour-2024-01.md
-rw-r--r--  1 runner runner   701 Jan  2 02:17 alatorre-cruz-2022-01.md
[... 67 more lines not kept]
```

```
<persisted-output>
Output too large (36KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/039c4ade-720b-4dee-8b0f-4337a39a3926/tool-results/be2p3gi7g.txt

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
1	# Claims for burleigh-2023, "Fear in the mind's eye: the neural correlates of differential fear
2	# acquisition to imagined conditioned stimuli", Social Cognitive and Affective Neuroscience,
3	# doi:10.1093/scan/nsac063, on OpenNeuro ds004393.
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2027-01-01,
5	# protocol as stated in docs/protocol.md (Reader, steps 1 to 4).
6	#
7	# Text read. The article as served by PubMed Central (PMC10036874, JATS flattened to text), in full,
8	# with Tables 1 to 3 and the figure legends, and its supplement (scan-22-022-File013.docx), in full,
9	# including the tables and the map it holds as images. No PDF was supplied and the main figures were
10	# not seen, so nothing below is read from Figures 1 to 8. The text mentions two supplementary files;
11	# one was supplied, and it holds every supplementary section the text cites. Every quote is from the
12	# article. The p-values of the order, vividness, full-sample and "other pairs" claims are from the
13	# supplement, mostly from tables that are images, so the checker cannot find them in the text; they
14	# were read from the images.
15	#
16	# Code read. None. The paper links no analysis code. The dataset, its page and its files were not opened.
17	#
18	# Data the paper used, as it reports them. 31 healthy adults (17 females, 18 to 33 years). All 31 are
19	# in the imaging analyses. 27 are in the self-report and SCR analyses: two non-responders (no
20	# detectable response after a shock) and two with excessive noise in the SCR are left out. Each person
[... 828 more lines not kept]
```

```
1	schema_version: 3
2	id: burleigh-2023-01
3	datasets:
4	- archive: openneuro
5	  id: ds004393
6	  version: 1.0.4
7	  doi: 10.18112/openneuro.ds004393.v1.0.4
8	  relation: primary
9	paper: doi:10.1093/scan/nsac063
10	date: 2027-01-01
11	entry: burleigh-2023
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-21
20	  runner:
[... 1556 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import yaml
d=yaml.safe_load(open('attempts/burleigh-2023-01.yaml'))
from collections import Counter
print(Counter(o['outcome'] for o in d['outcomes']),sum(bool(o.get('assumed')) for o in d['outcomes']))
for k in d:
  if k not in('outcomes','findings','verifications'):print(k,str(d[k])[:600])
for v in d['verifications']:
  print('\n##',v['date'],v['by'],v['reviewed'],len(v['results']),Counter(r['agrees'] for r in v['results']))
  for r in v['results']:
    if not r['agrees']:print(r)
  print({k:x for k,x in v.items() if k not in('results','reviewed')})
E
ls -d targets; grep -n "4393\|burleigh" -i targets/* | cut -c1-600
cat docs/pilot-notes/README.md summaries/README.md
```

```
Exit code 1
Counter({'reproduced': 40, 'not_reproduced': 8, 'partially_reproduced': 4, 'blocked': 3}) 21
schema_version 3
id burleigh-2023-01
datasets [{'archive': 'openneuro', 'id': 'ds004393', 'version': '1.0.4', 'doi': '10.18112/openneuro.ds004393.v1.0.4', 'relation': 'primary'}]
paper doi:10.1093/scan/nsac063
date 2027-01-01
entry burleigh-2023
provenance {'kind': 'agent', 'accountable': {'name': 'CatalystNeuro'}, 'agent': {'harness': 'Claude Code', 'model': 'claude-opus-5-6', 'protocol': 'pilot-21'}, 'runner': {'platform': 'GitHub Actions', 'url': 'https://github.com/encorescience/encore-registry/actions/runs/53157263430'}}
inputs [{'what': 'Overlap map of Greening et al. (2022), experiment 1, from which the right anterior insula ROI is taken (file conj-thresholdinputs, image 437564).', 'source': 'https://neurovault.org/collections/5138/ image 437564'}, {'what': 'MNI152NLin6Asym template at 2 mm with its brain mask, and the Harvard-Oxford cortical (25%) and subcortical (50%) maximum probability atlases in that space.', 'source': 'https://templateflow.s3.amazonaws.com/ tpl-MNI152NLin6Asym'}]

## 2027-01-01 Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook) The first executed notebook with the conclusion cells and the summary removed, the helper modules and the claims file, with the paper's full text. The verifier had no attempt record. It read the archive's file list, README and CHANGES files, the small events files and the run-01 BOLD sidecars, and did not re-run the notebook. Its report is transcripts/burleigh-2023/verifier-1-report.md. The attempt changed afterwards, as each response says. One problem is tied to no claim. (Problem 9, does not affect a conclusion) RECOVERED is hard-coded, the claimed 72-of-72 trigger match is not printed, and the triggers cannot separate view from imagine. It is used only in shown rows. In reply, the notebook prints the match of each person's triggers with everyone else's and th
[... 64 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/burleigh-2023; cat author-report.md author-revise-*-report.md claims-report.md claims-check-report.md
```

```
The Burleigh et al. 2023 attempt is finished and ready for verification. Of its 55 claims, 38 are reproduced, 3 partially reproduced, 11 not reproduced and 3 blocked. 21 of the outcomes rest on a stated assumption. I have not committed, pushed or verified anything.

The clean run executed without errors, `check` reports 0 errors, and I looked at every plot in the executed copy. The handover is in `executed/burleigh-2023/handover/`.

## 1. Outcomes
An asterisk marks an outcome that rests on an assumption.

| Claims | Outcome |
|---|---|
| fear: three-way-interaction, percept-by-phase, cs-main-effect, imagery-acquisition, visual-acquisition, imagery-to-view-generalization, view-to-imagery-generalization, visual-phase-view-vs-imagine, imagery-phase-imagine-above-view, viewed-stimuli-between-phases, imagined-csplus-between-phases, generalized-csminus*, other-pairs-not-different, full-sample, no-order-effect, bayes-acquisition, bayes-generalization | reproduced (17) |
| effort-interaction, effort-pairs-not-different, vividness-no-effects, vividness-robust | reproduced (4) |
| scr: three-way-interaction*, percept-by-phase*, cs-main-effect*, visual-acquisition*, no-view-to-imagery-generalization*, imagined-csplus-between-phases*, other-pairs-not-different*, no-order-effect* | reproduced (8) |
| scr: imagery-acquisition* (means too low), conditioned-above-generalized-within-phase* (one of two) | partially reproduced |
| scr: no-imagery-to-view-generalization* (p = 0.045), bayes-acquisition*, bayes-generalization* | not reproduced |
| roi: imagery-acquisition, visual-acquisition*, no-csminus-above-csplus | reproduced |
| roi: imagery-to-view-generalization*, view-to-imagery-generalization | not reproduced |
| wholebrain: imagery-acquisition, imagery-csminus-precentral*, visual-no-csminus; no-difference-visual-vs-imagery-acquisition | reproduced |
| wholebrain-visual-acquisition* (two of five regions) | partially reproduced |
| mvpa-ain: no-view-to-imagery-generalization*; mv
[... 209 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/burleigh-2023; cat verifier-1-report.md verifier-2-report.md
```

```
/bin/bash: line 1: cd: transcripts/burleigh-2023: No such file or directory
## Verifier report, round 1: burleigh-2023 (ds004393 v1.0.4)

My tally over the 55 claims in the claims file is 38 reproduced, 3 partially reproduced, 11 not reproduced and 3 blocked.

"(A)" marks an outcome that rests on an assumption, because readings differ or because of the SCR filter. All SCR outcomes are (A).

### A. Outcomes

**Ratings** (27 people; cells 24–68)

| Claim | Outcome | Reason |
|---|---|---|
| fear-three-way-interaction | reproduced | F(1,26)=7.24, p=.012; all 31: p=.004. Conditioned differences 2.70 and 2.04, against 1.44 and 1.30. |
| fear-percept-by-phase | reproduced | F=17.56, p=.0003; all 31: p<.001. Direction correct. |
| fear-cs-main-effect | reproduced | F=39.90, p<.001; same in all 31. |
| fear-imagery-acquisition | reproduced | t=6.11; means 4.52 and 1.81. |
| fear-visual-acquisition | reproduced | t=4.79; means 3.93 and 1.89. |
| fear-imagery-to-view-generalization | reproduced | t=3.54; means 2.81 and 1.37. |
| fear-view-to-imagery-generalization | reproduced | t=3.51; means 3.15 and 1.85. |
[... 244 more lines not kept]
```

**Agent calls Bash**

```bash
cat transcripts/burleigh-2023/verifier-3-report.md; cat docs/pilot-notes/adams-2017-01.md docs/pilot-notes/aerts-2018-01.md
```

```
Exit code 2
cat: transcripts/burleigh-2023/verifier-3-report.md: No such file or directory
cat: docs/pilot-notes/adams-2017-01.md: No such file or directory
cat: docs/pilot-notes/aerts-2018-01.md: No such file or directory
```

**Agent calls Bash**

```bash
cat docs/pilot-notes/abramson-2023-01.md docs/pilot-notes/agarwal-2018-01.md docs/pilot-notes/aimon-2019-01.md; for f in abramson-2023 adams-2017 aerts-2018; do echo "== $f"; cat summaries/$f-01.md; done
```

```
Exit code 1
cat: docs/pilot-notes/abramson-2023-01.md: No such file or directory
cat: docs/pilot-notes/agarwal-2018-01.md: No such file or directory
cat: docs/pilot-notes/aimon-2019-01.md: No such file or directory
== abramson-2023
cat: summaries/abramson-2023-01.md: No such file or directory
== adams-2017
cat: summaries/adams-2017-01.md: No such file or directory
== aerts-2018
cat: summaries/aerts-2018-01.md: No such file or directory
```

**Agent calls Bash**

```bash
cd  cat transcripts/burleigh-2023/verifier-3-report.md; cat docs/pilot-notes/adams-2017-01.md docs/pilot-notes/aerts-2018-01.md; for f in abramson-2023 adams-2017 aerts-2018; do echo "== $f"; cat summaries/$f-01.md; done
```

```
# Round 3 verification, burleigh-2023-01

**I agree with all four proposed changes, and each should stay marked as assumed.** All four rest on one choice: running the 0.01 to 5 Hz SCR filter forwards only, instead of in both directions.

I read the code, printed outputs and plot of cell 148, the related cells, `scr_run` and `scr_cells` in `burleigh.py`, and the paper's SCR passages. I did not re-run the notebook or download the dataset.

## Verdicts

| Claim | Proposed | Agree? | Reason |
|---|---|---|---|
| scr-visual-acquisition | reproduced | **Agree** | Cell 148: t(21) = 3.04, p = 0.0062. The means are 0.338 and 0.204, inside 0.293–0.427 and 0.167–0.233. The test holds under S1 to S3, and both means fit under the main reading and S2 (b). The criterion needs only one such reading. |
| scr-no-imagery-to-view-generalization | reproduced | **Agree** | Cell 148: difference 0.053, t(22) = 1.85, p = 0.078, d = 0.39. The criterion is p ≥ 0.05 under the main reading. S1 to S3 are also above 0.05 (0.26, 0.078, 0.063). This is weak evidence of absence: the paper has d = 0.23, from 27 people against 23 here. |
| scr-other-pairs-not-different | reproduced | **Agree** | Cells 106 and 148: none of the nine pairs is below 0.05 (smallest p = 0.18), as the criterion requires. This is the firmest of the four, because it holds at all three starting levels and at every upper cut-off. |
| scr-bayes-generalization | partially reproduced | **Agree** | Cells 145 and 148: BF01 is 1.07 and 4.48. Both exceed 1 under the main reading, and no reading puts both within tolerance of 2.65 and 2.49. The first passes by only 0.07 and is 0.91 under S3 (b), but the criterion uses the main reading. |

## Checks behind the verdicts

**The numbers derive from the data.**
- The forwards filter is a causal run of the same first-order filter as the main reading, applied to the same trials and people.
- The outcomes are computed in code, and the rules in `judge` match the claims file for these four claims.
[... 238 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat docs/pilot-notes/abramson-2023-01.md docs/pilot-notes/agarwal-2018-01.md docs/pilot-notes/aimon-2019-01.md; head -3 docs/pilot-notes/knierim-2000-02.md
```

```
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
the figure images, so counts printed only in figures are not held to a value.
Every claim could be tested, but on 15 of the paper's 18 sessions, and rat
BK49's own dependence on session type could not. Cell type depends on session
type in every reading (chi-square 28.2, p = 1.1e-07 in the adopted one, against
75.1 in the paper), and also by the FIT and p-value metrics and with peaks in
[... 282 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -ln "ds004393" targets/*.json; grep -c . targets/dandisets.json; grep -n -i "ds004393\|nsac063" -B8 -A30 targets/openneuro.json | cut -c1-500 | head -90; grep -o '"catalystneuro"' targets/*.json | sort | uniq -c; python - <<'E'
import yaml
d=yaml.safe_load(open('attempts/burleigh-2023-01.yaml'))
for v in d['verifications'][1:]:
  print('##',v['reviewed'][:3000], len(v['results']))
  print([ (r['claim'],r['agrees']) for r in v['results']][:6])
E
```

```
targets/openneuro.json
11862
50002-     "preprint": false,
50003-     "pmid": "36516060",
50004-     "pmcid": "PMC9970048"
50005-    }
50006-   ],
50007-   "catalystneuro": []
50008-  },
50009-  {
50010:   "id": "ds004393",
50011-   "name": "Fear in the mind's eye: the neural correlates of differential fear acquisision to imagined conditioned stimuli",
50012:   "url": "https://openneuro.org/datasets/ds004393/versions/1.0.4",
50013:   "doi": "10.18112/openneuro.ds004393.v1.0.4",
50014-   "published_version": "1.0.4",
50015-   "git_commit": "c85d30cb9915cf922e20b9bcb5806d12af817ad4",
50016-   "versions": 5,
50017-   "latest": true,
50018-   "published": "2023-01-17",
50019-   "license": "CC0",
[... 79 more lines not kept]
```

**Agent calls Bash**

```bash
cat > docs/pilot-notes/burleigh-2023-01.md <<'E'
# burleigh-2023, Burleigh et al. 2023

Thirty-six claims reproduced on the dataset, four partially and three not
reproduced, and three blocked for missing data; the nine claims that also use
the right anterior insula map of Greening et al. (2022) (`with_inputs`) are
counted apart, with four reproduced and five not reproduced. Twenty-one
outcomes rest on an assumption, 13 of them the skin conductance (SCR) claims,
for which the paper names no filter. The first two verification rounds agreed
with all 55 outcomes as they stood; the author changed four SCR outcomes after
the first and proposed four more changes after the second, and a third round
reviewed those four and agreed. It pins version 1.0.4. The paper, "Fear in the
mind's eye: the neural correlates of differential fear acquisition to imagined
conditioned stimuli" (Social Cognitive and Affective Neuroscience,
doi:10.1093/scan/nsac063), pairs shock with viewing one Gabor patch in one
phase and with imagining another in a second phase, in 31 healthy adults in the
scanner, and reports that fear is acquired to imagined as to viewed stimuli in
self-report, SCR and right anterior insula activity, that it generalizes
between the two in self-report and insula activity but not in SCR, and that
classifiers in the insula and amygdala carry over between imagery and viewing.
The claims were written from the full text and the supplement, without the main
figures, and the paper links no code. The ratings, SCR, activation and
classifier claims could be tested, the last three in fewer people than in the
paper (21 to 23 of 27 for SCR, 24 to 28 of 31 for imaging); the conjunction of
imagery in the habituation runs and the two visual cortex claims that take
their region from it could not. All 21 claims on ratings reproduce, with the
paper's F and t values, once sub-05, sub-07, sub-19 and sub-28 are left out.
The paper does not name its four exclusions, and these are the only four whose
removal gives all 32 means and SDs of Supplementary Table S2, so the agreement
of the means is partly built in. In SCR the CS+ exceeds the CS- for imagined (p
= 0.012) and viewed stimuli (p = 0.0062), with the means within tolerance. The
absence of generalization from imagery to viewing is weak evidence (p = 0.078,
23 people), as the same filter run in both directions gives p = 0.040. The
partial SCR claims are the two on Bayes factors, whose sizes are outside
tolerance, and the larger response to the conditioned CS+ within each phase,
which holds in the visual phase (p = 0.0019) and not in the imagery phase (p =
0.072). The insula is active for the CS+ in both acquisition contrasts (224 and
133 voxels), but no voxel passes z = 2.3 for generalization in either direction
in the main model; with motion regressors, which the paper does not name, the
imagery-to-view contrast has a cluster of 154 voxels and would be reproduced.
The whole-brain map for viewing is partial, with two of five regions found, and
four of five with motion regressors. Five of the six classifier results the
paper reports as above chance are tested here and none reproduces: in the
insula 53.47% (P = 0.067) from imagery to viewing and 52.08% (P = 0.20) the
other way, and in the amygdala 50.35%, 50.45% and 48.56%. A classifier the
paper reports at chance, from imagery to viewing in the imagery phase, is above
it here (53.87%, P = 0.022). Round 1 found that the author's 1 Hz SCR filter had
no source; it was replaced by the 0.01 to 5 Hz band-pass of Burleigh et al.
(2022). Round 2 found that the direction of that filter decides four outcomes,
and the author then read Bush et al. (2018), which that paper cites, and
proposed running it forwards only. That source was read when the results of
both directions were known, and the third verifier could not rule out that the
results prompted the search but accepted the choice, as it has an outside source
and is applied to all 13 SCR claims. FSL cannot be installed in the locked
environment and PyMVPA does not build in a clean one, so their steps were
written again in Python and were not compared with FSL. The author asked a
reader no questions. The notebook ran in 27 minutes at first and 29 at the end;
in the last revision the first full run failed after 25 minutes on a dropped
network connection, and retries were added to the downloads.

Two SCR files hold another run's recording (critical): sub-03 imagery run 2 is
identical to run 3 and sub-14 visual run 3 to run 4, and the recordings that
belong under those names were not found in the dataset. The acquisition events
of eight person-phases among the 31 people analysed are missing, as their files
hold the design of the habituation runs, which leaves 28 people in the imagery
phase, 26 in the visual phase and 24 in both (major). The 384 habituation BOLD
runs have no events files of their own, so those of 28 of 31 people in the
imagery phase and 26 of 31 in the visual phase cannot be analysed, which blocks
three claims (major). In the visual phase the trial codes give two viewed and
four imagined CS- trials per run, where the paper says four viewed and two
imagined, and the occipital response fits the codes (major). Four SCR files hold
several runs one after another, with the named run last, so an analysis that
starts at the top reads the wrong run or no signal (major). SCR files are
missing for sub-28, 30, 31 and 32 and for sub-25 imagery run 1, and 31 of the 32
T1 images cannot be downloaded, as the version the snapshot points to returns
404 (both major). The other findings on the data are minor. The SCR sidecar
calls six columns unused, but four of them are triggers, which agree with the
events files in all 3636 trials compared. The SCR files hold the unfiltered
signal with scanner noise, which the sidecar does not say, and the paper's peak
measure on the signal as stored follows the noise (r = 0.99 across people). The
BOLD files have 36 slices (38 in one person) and 112 or 76 volumes per run,
where the paper says 76 slices and 109 or 73 volumes, and no slice order or
times are given, so slice-timing correction cannot be repeated. In
`participants.tsv` a phase label is garbled, two ages are missing and the
youngest person is 17, where the paper says 18 to 33, and the README describes
shock and orientation columns that the events files do not have. In the paper,
the text says no other effect on fear was significant where Table S3 has a main
effect of percept (p = 0.005), the direction of one difference in imagery effort
is the reverse of Table S2, and two effect sizes do not follow from their t
values. The questions put to the paper's authors are whether and how the SCR was
filtered, and in which direction; whether motion parameters, temporal
derivatives or volume censoring were in the first-level models; what duration
the events were given; how the trial estimates were normalized, in which space
the voxels were taken and which signal ranked the amygdala voxels; which four
people were left out; whether the doubled CS- trials of the visual phase were
viewed or imagined; and where the right anterior insula mask is.

The author's points on the protocol: it says to pin the version the paper cites,
but 1.0.0 lacks the ratings, so 1.0.4 was pinned and the differences shown; it
does not say whether a claim of absence is marked `assumed` when readings
disagree, and the main model decided and the claims were marked; it does not
cover a main reading that proves unusable, as the unfiltered SCR did, and the
filtered signal was used with every SCR outcome marked; it has no rule for
identifying left-out people from a published table, which was recorded as a
deviation; it does not say when rewriting a method is acceptable in place of
`not_runnable` if the software cannot be locked; it does not cover inputs
without a DOI or commit, such as the NeuroVault and TemplateFlow files, which
were recorded by address and image number; it does not cover restoring missing
events from another data stream, which was shown for two people as a variant that
decides nothing; and a finding may concern both data and paper, as the
visual-phase design does, which was filed under the data with the question under
the paper.
E
python - <<'E'
import yaml
c=yaml.safe_load(open('claims/burleigh-2023.yaml'))['claims']
print([x['id'] for x in c if x['id'].startswith('mvpa')])
E
```

```
['mvpa-ain-imagery-to-visual-acquisition', 'mvpa-ain-visual-to-imagery-acquisition', 'mvpa-ain-no-imagery-to-view-generalization', 'mvpa-ain-no-view-to-imagery-generalization', 'mvpa-amygdala-imagery-to-visual-acquisition', 'mvpa-amygdala-no-visual-to-imagery-acquisition', 'mvpa-amygdala-imagery-to-view-generalization', 'mvpa-amygdala-view-to-imagery-generalization']
```

**Agent calls Bash**

```bash
python - <<'E'
p='docs/pilot-notes/burleigh-2023-01.md'
s=open(p).read()
a="""Five of the six classifier results the
paper reports as above chance are tested here and none reproduces: in the
insula"""
assert a in s
s=s.replace(a,"""None of the five classifier
results the paper reports as above chance reproduces: in the insula""")
# rewrap paragraphs
import textwrap
h,*ps=s.strip().split('\n\n')
s='\n\n'.join([h]+[textwrap.fill(' '.join(x.split()),79,break_on_hyphens=False,break_long_words=False) for x in ps])+'\n'
open(p,'w').write(s)
t="""The paper's behavioral findings held up in this data: people came to fear imagined as well as viewed stimuli paired with shock, and the reported fear generalized between imagery and viewing. Skin conductance showed the same learning without clear generalization, though this rests on an assumed signal filter. The right anterior insula responded to the threat stimulus in both kinds of learning, but its generalization responses did not reproduce, possibly because the paper does not say whether head motion was modelled. Classifiers trained on imagery or viewing did not carry over to the other above chance in the insula or amygdala, with 24 to 28 of 31 people available. Visual cortex activity during imagery could not be tested, as habituation event files are missing.
"""
open('summaries/burleigh-2023-01.md','w').write(t)
print(len(t.split()))
import re
print(re.findall(r'—|–|\brather\b|\*\*',s+t))
E
git status --short; cat docs/pilot-notes/burleigh-2023-01.md summaries/burleigh-2023-01.md
```

```
124
[]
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
?? docs/pilot-notes/burleigh-2023-01.md
?? scripts
?? summaries/burleigh-2023-01.md
# burleigh-2023, Burleigh et al. 2023

Thirty-six claims reproduced on the dataset, four partially and three not
reproduced, and three blocked for missing data; the nine claims that also use
the right anterior insula map of Greening et al. (2022) (`with_inputs`) are
[... 107 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import textwrap
p='docs/pilot-notes/burleigh-2023-01.md'
h,*ps=open(p).read().strip().split('\n\n')
ps=[' '.join(x.split()) for x in ps]
a="so their steps were written again in Python and were not compared with FSL."
assert a in ps[0]
ps[0]=ps[0].replace(a,"so their steps were written again in Python, and the imaging steps were not compared with FSL.")
open(p,'w').write('\n\n'.join([h]+[textwrap.fill(x,79,break_on_hyphens=False,break_long_words=False) for x in ps])+'\n')
t="""The paper's behavioral findings held up in this data: people came to fear imagined as well as viewed stimuli paired with shock, and reported fear generalized between imagery and viewing. Skin conductance showed the same learning without clear generalization, though this rests on an assumed signal filter. The right anterior insula responded during both kinds of learning, but its generalization responses did not reproduce, possibly because the paper does not say whether head motion was modelled. None of the above-chance cross-classification reported between imagery and viewing in the insula and amygdala reproduced, possibly because event files are missing for some participants. Visual cortex activity during imagery could not be tested, as habituation event files are missing.
"""
open('summaries/burleigh-2023-01.md','w').write(t);print(len(t.split()))
E
grep -n "compared with FSL" -B2 docs/pilot-notes/burleigh-2023-01.md; git diff --stat
```

```
116
53-claims. FSL cannot be installed in the locked environment and PyMVPA does not
54-build in a clean one, so their steps were written again in Python, and the
55:imaging steps were not compared with FSL. The author asked a reader no
```

**Agent**

I wrote both files and changed no others. This dataset has no entry in `targets/dandisets.json`. Its entry is in `targets/openneuro.json`, where the `catalystneuro` field is empty, so the notes do not open the findings with a conversion sentence.

`docs/pilot-notes/burleigh-2023-01.md`:

# burleigh-2023, Burleigh et al. 2023

Thirty-six claims reproduced on the dataset, four partially and three not reproduced, and three blocked for missing data; the nine claims that also use the right anterior insula map of Greening et al. (2022) (`with_inputs`) are counted apart, with four reproduced and five not reproduced. Twenty-one outcomes rest on an assumption, 13 of them the skin conductance (SCR) claims, for which the paper names no filter. The first two verification rounds agreed with all 55 outcomes as they stood; the author changed four SCR outcomes after the first and proposed four more changes after the second, and a third round reviewed those four and agreed. It pins version 1.0.4. The paper, "Fear in the mind's eye: the neural correlates of differential fear acquisition to imagined conditioned stimuli" (Social Cognitive and Affective Neuroscience, doi:10.1093/scan/nsac063), pairs shock with viewing one Gabor patch in one phase and with imagining another in a second phase, in 31 healthy adults in the scanner, and reports that fear is acquired to imagined as to viewed stimuli in self-report, SCR and right anterior insula activity, that it generalizes between the two in self-report and insula activity but not in SCR, and that classifiers in the insula and amygdala carry over between imagery and viewing. The claims were written from the full text and the supplement, without the main figures, and the paper links no code. The ratings, SCR, activation and classifier claims could be tested, the last three in fewer people than in the paper (21 to 23 of 27 for SCR, 24 to 28 of 31 for imaging); the conjunction of imagery in the habituation runs and the two visual cortex claims that take their region from it could not. All 21 claims on ratings reproduce, with the paper's F and t values, once sub-05, sub-07, sub-19 and sub-28 are left out. The paper does not name its four exclusions, and these are the only four whose removal gives all 32 means and SDs of Supplementary Table S2, so the agreement of the means is partly built in. In SCR the CS+ exceeds the CS- for imagined (p = 0.012) and viewed stimuli (p = 0.0062), with the means within tolerance. The absence of generalization from imagery to viewing is weak evidence (p = 0.078, 23 people), as the same filter run in both directions gives p = 0.040. The partial SCR claims are the two on Bayes factors, whose sizes are outside tolerance, and the larger response to the conditioned CS+ within each phase, which holds in the visual phase (p = 0.0019) and not in the imagery phase (p = 0.072). The insula is active for the CS+ in both acquisition contrasts (224 and 133 voxels), but no voxel passes z = 2.3 for generalization in either direction in the main model; with motion regressors, which the paper does not name, the imagery-to-view contrast has a cluster of 154 voxels and would be reproduced. The whole-brain map for viewing is partial, with two of five regions found, and four of five with motion regressors. None of the five classifier results the paper reports as above chance reproduces: in the insula 53.47% (P = 0.067) from imagery to viewing and 52.08% (P = 0.20) the other way, and in the amygdala 50.35%, 50.45% and 48.56%. A classifier the paper reports at chance, from imagery to viewing in the imagery phase, is above it here (53.87%, P = 0.022). Round 1 found that the author's 1 Hz SCR filter had no source; it was replaced by the 0.01 to 5 Hz band-pass of Burleigh et al. (2022). Round 2 found that the direction of that filter decides four outcomes, and the author then read Bush et al. (2018), which that paper cites, and proposed running it forwards only. That source was read when the results of both directions were known, and the third verifier could not rule out that the results prompted the search but accepted the choice, as it has an outside source and is applied to all 13 SCR claims. FSL cannot be installed in the locked environment and PyMVPA does not build in a clean one, so their steps were written again in Python, and the imaging steps were not compared with FSL. The author asked a reader no questions. The notebook ran in 27 minutes at first and 29 at the end; in the last revision the first full run failed after 25 minutes on a dropped network connection, and retries were added to the downloads.

Two SCR files hold another run's recording (critical): sub-03 imagery run 2 is identical to run 3 and sub-14 visual run 3 to run 4, and the recordings that belong under those names were not found in the dataset. The acquisition events of eight person-phases among the 31 people analysed are missing, as their files hold the design of the habituation runs, which leaves 28 people in the imagery phase, 26 in the visual phase and 24 in both (major). The 384 habituation BOLD runs have no events files of their own, so those of 28 of 31 people in the imagery phase and 26 of 31 in the visual phase cannot be analysed, which blocks three claims (major). In the visual phase the trial codes give two viewed and four imagined CS- trials per run, where the paper says four viewed and two imagined, and the occipital response fits the codes (major). Four SCR files hold several runs one after another, with the named run last, so an analysis that starts at the top reads the wrong run or no signal (major). SCR files are missing for sub-28, 30, 31 and 32 and for sub-25 imagery run 1, and 31 of the 32 T1 images cannot be downloaded, as the version the snapshot points to returns 404 (both major). The other findings on the data are minor. The SCR sidecar calls six columns unused, but four of them are triggers, which agree with the events files in all 3636 trials compared. The SCR files hold the unfiltered signal with scanner noise, which the sidecar does not say, and the paper's peak measure on the signal as stored follows the noise (r = 0.99 across people). The BOLD files have 36 slices (38 in one person) and 112 or 76 volumes per run, where the paper says 76 slices and 109 or 73 volumes, and no slice order or times are given, so slice-timing correction cannot be repeated. In `participants.tsv` a phase label is garbled, two ages are missing and the youngest person is 17, where the paper says 18 to 33, and the README describes shock and orientation columns that the events files do not have. In the paper, the text says no other effect on fear was significant where Table S3 has a main effect of percept (p = 0.005), the direction of one difference in imagery effort is the reverse of Table S2, and two effect sizes do not follow from their t values. The questions put to the paper's authors are whether and how the SCR was filtered, and in which direction; whether motion parameters, temporal derivatives or volume censoring were in the first-level models; what duration the events were given; how the trial estimates were normalized, in which space the voxels were taken and which signal ranked the amygdala voxels; which four people were left out; whether the doubled CS- trials of the visual phase were viewed or imagined; and where the right anterior insula mask is.

The author's points on the protocol: it says to pin the version the paper cites, but 1.0.0 lacks the ratings, so 1.0.4 was pinned and the differences shown; it does not say whether a claim of absence is marked `assumed` when readings disagree, and the main model decided and the claims were marked; it does not cover a main reading that proves unusable, as the unfiltered SCR did, and the filtered signal was used with every SCR outcome marked; it has no rule for identifying left-out people from a published table, which was recorded as a deviation; it does not say when rewriting a method is acceptable in place of `not_runnable` if the software cannot be locked; it does not cover inputs without a DOI or commit, such as the NeuroVault and TemplateFlow files, which were recorded by address and image number; it does not cover restoring missing events from another data stream, which was shown for two people as a variant that decides nothing; and a finding may concern both data and paper, as the visual-phase design does, which was filed under the data with the question under the paper.

`summaries/burleigh-2023-01.md`:

The paper's behavioral findings held up in this data: people came to fear imagined as well as viewed stimuli paired with shock, and reported fear generalized between imagery and viewing. Skin conductance showed the same learning without clear generalization, though this rests on an assumed signal filter. The right anterior insula responded during both kinds of learning, but its generalization responses did not reproduce, possibly because the paper does not say whether head motion was modelled. None of the above-chance cross-classification reported between imagery and viewing in the insula and amygdala reproduced, possibly because event files are missing for some participants. Visual cortex activity during imagery could not be tested, as habituation event files are missing.

## End of run

16 turns, 2 minutes, $1.45 at API prices, result: success.
