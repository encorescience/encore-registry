# jacobsen-2022-mobile · recorder · run 52751537090

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd docs/pilot-notes; for f in $(git log --diff-filter=A --name-only --format= -- . | head -n 5); do echo "== $f"; cat "$(basename $f)"; done; head -5 knierim-2000-02.md; cd ../..; python tools/readme_row.py jacobsen-2022-mobile; ls -la transcripts/jacobsen-2022-mobile attempts/jacobsen* summaries | head -60; wc attempts/jacobsen* claims/jacobsen* transcripts/jacobsen-2022-mobile/*report.md; grep -n -B5 -A40 'ds003039' targets/dandisets.json | head -120
```

**Agent calls Bash**

```bash
cat claims/jacobsen-2022-mobile.yaml
```

**Agent calls Bash**

```bash
cat transcripts/jacobsen-2022-mobile/author-report.md
```

```
<persisted-output>
Output too large (41.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/280a7788-170e-4ee2-8268-1b18909d7562/tool-results/bqbua1wr7.txt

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
The attempt is finished and ready for verification. Of 30 claims, 17 reproduced, 10 partially reproduced, 2 did not reproduce and 1 is blocked. The clean run passed, `entry.py check` gives 0 errors, and the handover package is in `executed/jacobsen-2022-mobile/handover/`. I haven't committed anything.

The paper's central result, a stronger beta decrease after heel strike on uneven terrain, reproduces with the gait events as deposited. **It is no longer significant once the gait clocks of two recordings are corrected** (smallest p 0.087).

## 1. Outcomes

| Claim | Outcome | Main numbers (paper in brackets) |
|---|---|---|
| terrain-difficulty-rating | reproduced | medians 2 and 1, T = 171 (same) |
| stride-time-terrain | reproduced | eta² 0.830, d −2.14 (0.85, −2.32) |
| stride-time-task | partial | eta² 0.532, d −1.03 (0.60, −1.19) |
| stride-time-no-interaction | reproduced | p = 0.25 |
| stride-variability-terrain | partial | eta² 0.374, d −0.75 (0.47, −0.95) |
| stride-variability-no-task-effect | reproduced | p = 0.17 |
| stride-variability-no-interaction | reproduced | p = 0.77 |
| gait-detection-accuracy | blocked, `data_missing` | no motion capture is shared |
| gait-cycles-detected | reproduced | 211 per condition (209) |
| eeg-preprocessing-yield | partial | 6 of 7 values fit; 4.3 channels removed (2) |
| gpm-cz-pattern-all-conditions | reproduced | all signs hold in all four conditions |
| gpm-terrain-effect | reproduced | p = 0.008 |
[... 65 more lines not kept]
```

```
<persisted-output>
Output too large (52.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/280a7788-170e-4ee2-8268-1b18909d7562/tool-results/bz5j3zp9k.txt

Preview (first 2KB):
# Claims for Jacobsen, Blum, Scanlon, Witt & Debener (2022), "Mobile electroencephalography
# captures differences of walking over even and uneven terrain but not of single and dual-task
# gait", Frontiers in Sports and Active Living, tested on OPENNEURO:ds003039.
#
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-29, protocol as stated in docs/protocol.md.
#
# Text read: the version of record as served by PubMed Central (PMC9582531, open access JATS,
# flattened), main text with Methods, and the supplement (Data Sheet 1, PDF, 10 pages). The main
# article's figures were not at hand; their legends were. No claim rests on a value that only a
# figure shows. The dataset's data and files were not looked at.
#
# Code read:
# - github.com/NadineJac/gaitEEG_task_terrain, tag v1.0.1 (commit ac695c5), "the analysis code":
#   preprocessing, time-frequency analysis, spectral PCA, footprint, cluster tests, stride times,
#   and four JASP files of the behavioural statistics. Of the JASP files only the printed result
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
cat docs/pilot-notes/abramson-2023-01.md | tail -n +36; head -5 docs/pilot-notes/knierim-2000-02.md; python tools/readme_row.py jacobsen-2022-mobile; ls -la transcripts/jacobsen-2022-mobile attempts/jacobsen*; ls -t summaries | head -5; wc attempts/jacobsen* claims/jacobsen* transcripts/jacobsen-2022-mobile/*report.md
```

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5 | sed -n 2,3p); do echo "== $f"; cat $f; done
```

```
histogram bar heights has little power. Round 1 found that some outcomes hang on
a narrow choice of reading, that failures from missing sessions should be kept
apart from the others, that the shuffle conclusion needed careful wording and
that the check of the port against the authors' table left out the FIT slopes;
adding them exposed an outlier rule that removed too few runs, and once
corrected the slopes agreed in all 594 cells, against 556 before, with no
outcome changed. Round 2 found statements of the record that no output
supported, among them that the authors' published peak rates are higher than the
posted script's, which holds in 275 of 334 cells and was corrected. The author
asked a reader no questions. The author's run took about 30 minutes, and the
notebook ran in 106 s at first and 97 s at the end. GitHub's file host returned
503 errors twice and stopped one draft run, so the helper now retries and falls
back to GitHub's API at the same commit.

Three of the 18 sessions the paper analyses, bk49-0214, bk49-0217 and bk49-0222
(170 of 930 cells), are not in the dataset; they are three of the four sessions
of rat BK49, so the paper's counts cannot be reached (major). The other findings
on the data are minor. In bk26-0401, bk33-0723 and bk49-0210 the speeds start at
25.6, 30.6 and 25.6 cm/s, and 50 of their 115 runs are slower than 35 cm/s,
where the paper gives 35 to 49 cm/s; the settings stored in the files agree with
[... 98 more lines not kept]
```

```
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
detection of early Parkinson's Disease using multiple characteristics of
finger movement while typing" (PLoS ONE 12(11):e0188226), computes 27 hold
time and latency features from keystrokes that 217 people with and without
PD logged at home with the Tappy app, passes them through LDA and an
[... 174 more lines not kept]
```

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5 | sed -n 4,5p); do echo "== $f"; cat $f; done; grep -n -B5 -A40 'ds003039' targets/dandisets.json | cut -c1-600 | head -90
```

```
== docs/pilot-notes/aimon-2019-01.md
# aimon-2019, Aimon et al. 2019

Four claims reproduced on the dataset and 21 blocked, 14 for insufficient
metadata and seven for missing data; the two claims on data elsewhere are
counted apart, with `s2-psf-resolution`, tested on the paper's own bead widths
in S1 Data, reproduced and `s27-two-photon-comparison` blocked, as the
two-photon data of Mann and colleagues cannot be identified. Two outcomes rest
on an assumption: `fig5-turning-components-r` and `fig5-v-precedes-lag` take
the inverted V and claw-like shapes from the colours the paper's code gives the
components, as the shapes could not be judged from the maps. The first
verification round agreed with 25 of the 27 outcomes and gave
`fig5-turning-components-r` as partially reproduced and `fig5-v-precedes-lag`
as blocked where the record had reproduced and not reproduced; the author kept
the first, and with saved checkpoint copies of the turning notebooks that
colour three more flies changed the second to reproduced (assumed). The second
round agreed with 25 outcomes, would have rated `fig5-v-precedes-lag`
partially reproduced, which the author kept as reproduced with the
disagreement recorded, and held that `methods-photobleaching` had not been
shown too large; the author proposed reproduced, and a third round reviewed
[... 198 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/jacobsen-2022-mobile; for f in *-report.md; do [ $f != author-report.md ] && echo "== $f" && cat $f; done | head -c 29000
```

```
== author-revise-1-report.md
The round 1 revision is finished. The notebook re-ran from a clean environment in 39 minutes, the entry's checks give 0 errors, and I matched the conclusions to the new outputs. Nothing is committed.

## Main correction
**Channel rejection was wrong (B4).** I had used the 40% limit inside `clean_channels.m`. The authors call it through `pop_clean_rawdata`, which passes 50%. With that fixed, the average number of channels removed falls from 4.3 to 3.3 (paper: 2), and every EEG number was recomputed. The remaining gap is unexplained, because the authors don't publish which channels they removed.

## Outcomes
There are now 16 reproduced, 10 partially reproduced, 3 not reproduced and 1 blocked.

| Claim | Before | Now | Why |
|---|---|---|---|
| `supp-pipeline-comparison` | partially reproduced | not reproduced | Pipeline D now changes the footprint more than E, including under three of five seeds |
| `supp-dipolar-clustering-similar` | reproduced | partially reproduced | The beta increase appears in only one of the two windows |

- **Now seed-sensitive:** `terrain-cluster-sources` keeps its outcome, but two of five seeds would give not reproduced.
- **Disagreement kept:** the verifier would give `gpm-terrain-cluster` partially reproduced. I kept reproduced because the protocol uses the claim's own seed. There d is 1.332 against a limit of 1.342, and three of the five seeds exceed it.

## Added
- **Gait clocks (B1):**
  - The terrain effect survives leaving out the two misaligned recordings (p = 0.03), but not correcting their clocks (p = 0.084).
[... 295 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 29000 attempts/jacobsen-2022-mobile-01.yaml
```

```
Exit code 1
head: cannot open 'attempts/jacobsen-2022-mobile-01.yaml' for reading: No such file or directory
```

**Agent calls Bash**

```bash
tail -c +29001 attempts/jacobsen-2022-mobile-01.yaml | head -c 29000
```

```
tail: cannot open 'attempts/jacobsen-2022-mobile-01.yaml' for reading: No such file or directory
```

**Agent calls Bash**

```bash
head -c 28000 claims/jacobsen-2022-mobile.yaml
```

```
Exit code 1
head: cannot open 'claims/jacobsen-2022-mobile.yaml' for reading: No such file or directory
```

**Agent calls Bash**

```bash
tail -c +28001 claims/jacobsen-2022-mobile.yaml
```

```
Exit code 1
tail: cannot open 'claims/jacobsen-2022-mobile.yaml' for reading: No such file or directory
```

**Agent calls Bash**

```bash
cd  && head -c 28000 attempts/jacobsen-2022-mobile-01.yaml
```

```
# Attempt to reproduce Jacobsen et al. (2022) on OPENNEURO:ds003039, snapshot 1.0.2.
schema_version: 3
id: jacobsen-2022-mobile-01
datasets:
  - archive: openneuro
    id: ds003039
    version: 1.0.2
    doi: 10.18112/openneuro.ds003039.v1.0.2
    relation: primary
paper: doi:10.3389/fspor.2022.945341
date: '2026-12-30'
entry: jacobsen-2022-mobile
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-6
    protocol: pilot-20
[... 365 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +28001 attempts/jacobsen-2022-mobile-01.yaml | head -c 28000
```

```
s
      from 0.91 to 1.02 and from 0.44 to 0.62 dB. All variants and seeds agree. The rise is descriptive, as
      in the paper; 10 and 11 of 15 participants show it, and the printed Wilcoxon tests over participants
      are not significant in these two bands (p = 0.277 and 0.188). In theta the rise is clearer (0.330 to
      0.441 dB, p = 0.007).
    deviations:
      - Sample. 15 distinct recordings of 1.0.2 with whole EEG in place of the paper's 19 folders, of which
        three are repeats and one (sub-019) is cut short. Variants use 19 different people, with four recordings
        from 1.0.0, and the paper's 19 folders.
      - EEG processing in Python. ICA by extended Infomax (Picard) for AMICA, the ONNX copy of the IClabel
        network with standard 10-05 positions, and rewritten channel rejection, ASR and zapline steps (chunks
        of 150 s, no adaptive limit). The Methods' tools are MATLAB toolboxes. The linear-algebra routines
        are fixed (OPENBLAS_CORETYPE=Haswell), as the results otherwise differ slightly between processors.
      - Strides are resampled to 100 points by linear interpolation (Methods, linearly resampled), and the
        wavelets run on the continuous data of each condition.
      - The stored gait events are used as they are, as the criterion asks, although those of sub-011 and sub-017
        are not on the EEG's clock. A variant corrects them.
      - Channel rejection draws random subsets of channels. Its seed is that of gpm-cz-pattern-all-conditions,
        shared by the EEG claims; permutations and k-means use the claim's own seed. Each seed was also run
        with 1000, 2000, 3000 and 4000 added.
[... 318 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +56001 attempts/jacobsen-2022-mobile-01.yaml | head -c 28000
```

```
lets run on the continuous data of each condition.
      - The stored gait events are used as they are, as the criterion asks, although those of sub-011 and sub-017
        are not on the EEG's clock. A variant corrects them.
      - Channel rejection draws random subsets of channels. Its seed is that of gpm-cz-pattern-all-conditions,
        shared by the EEG claims; permutations and k-means use the claim's own seed. Each seed was also run
        with 1000, 2000, 3000 and 4000 added.
      - The kernel is the authors' own (BS_kernel.mat). The regions are the Desikan-Killiany atlas of Brainstorm's
        default cortex at commit c7a8356, with its lobe grouping, as the paper names no atlas.
  - claim: supp-pipeline-comparison
    outcome: not_reproduced
    notebook: reproduce_jacobsen_2022_mobile.ipynb
    output: claim:supp-pipeline-comparison
    measured:
      - 0.97
      - 1.97
      - 1.41
      - 0.83
      - 2.61
      - 0.0
      - 1.34
[... 373 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +84001 attempts/jacobsen-2022-mobile-01.yaml
```

```
outcome: reproduced
        reason: All five features fall in every variant (cell 54).
        response: Outcome kept. The numbers are updated after the correction of the channel rejection.
      - claim: footprint-distance
        agrees: true
        outcome: partially_reproduced
        reason: The test holds, but the median is 2.11 against 2.94 ± 0.294. No variant exceeds 2.30 (cell
          56).
        response: Outcome kept. The numbers are updated after the correction of the channel rejection.
      - claim: ersp-cz-power-decreases
        agrees: true
        outcome: not_reproduced
        reason: Only two of six band values are below 0 dB under either reading (cell 58). The released code's
          settings reach four or five. B9. Averaging rejected strides as zeros lowers the ERSPs, and the zapline
          output is discarded. With both included the claim becomes partially reproduced. This is a likely
          source of the paper's result and worth stating.
        response: Outcome kept. Added a table with the two faults one at a time and together (four, three and
          five of six values below 0 dB), and the conclusion names them as a likely source of the paper's result.
      - claim: ersp-double-support-broadband-reduced
        agrees: true
[... 347 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +10400 transcripts/jacobsen-2022-mobile/verifier-2-report.md; cat transcripts/jacobsen-2022-mobile/verifier-3-report.md; grep -n -B25 -A25 'ds003039' targets/dandisets.json | cut -c1-500
```

```
channels of sub-018 and the disordered events of sub-006 and sub-008 are visible on reading or checking the files, so `major` fits.
# Verification report, round 3: jacobsen-2022-mobile-01

The attempt record has 30 outcomes: 16 reproduced, 10 partially reproduced, 3 not reproduced and 1 blocked. One of them carries a `proposed` block, and I reviewed only that one. Cell indices count from 0 in the current notebook. I read the code and stored outputs and re-ran nothing.

| Claim id | Proposed outcome | Agree | Different outcome | Reason |
|---|---|---|---|---|
| supp-dipolar-clustering-similar | reproduced (now partially_reproduced), staying `seed_sensitive` | **Yes, narrowly** | None | Under the claim's own seed, both windows are above 0: +0.009 and +0.030 dB (cell 107). The criterion calls that reproduced and sets no minimum size. Four of five seeds give partially reproduced, so the flag and the caveats must stay. |

## Checks

**The numbers derive from the data (cells 102 and 107).**
- Cell 102 clusters the components of the 15 distinct recordings. Cell 107 averages the resulting cluster's gait-phase power modulation (GPM). No result is typed in.
- The seed is computed from the claim's name (cell 1), and this claim uses it with no offset.

**The criterion is applied as written.**
- These settings match the criterion and supplement sections 1.3 and 1.4:
  - residual variance below 15%, and dipoles restricted to inside the head
  - weights of 1, 1, 1 and 3, and the 3 to 25 Hz range
  - 1000 repetitions with 50 clusters
[... 43 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 24000 claims/jacobsen-2022-mobile.yaml; ls docs/pilot-notes | grep jacobsen; cat summaries/zheng-2022-01.md summaries/zaki-2024-02.md
```

```
# Claims for Jacobsen, Blum, Scanlon, Witt & Debener (2022), "Mobile electroencephalography
# captures differences of walking over even and uneven terrain but not of single and dual-task
# gait", Frontiers in Sports and Active Living, tested on OPENNEURO:ds003039.
#
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-29, protocol as stated in docs/protocol.md.
#
# Text read: the version of record as served by PubMed Central (PMC9582531, open access JATS,
# flattened), main text with Methods, and the supplement (Data Sheet 1, PDF, 10 pages). The main
# article's figures were not at hand; their legends were. No claim rests on a value that only a
# figure shows. The dataset's data and files were not looked at.
#
# Code read:
# - github.com/NadineJac/gaitEEG_task_terrain, tag v1.0.1 (commit ac695c5), "the analysis code":
#   preprocessing, time-frequency analysis, spectral PCA, footprint, cluster tests, stride times,
#   and four JASP files of the behavioural statistics. Of the JASP files only the printed result
#   tables were read (group statistics), not the data stored in them.
# - github.com/NadineJac/gaitEEGfootprint, tag v1.2 (commit 8788f1a), "the footprint code":
#   the folder gaitEEGfootprint_lite is the one the analysis code uses.
# - github.com/NadineJac/gaitEEG_postICAopt (commit b05a668), "the pipeline comparison code":
[... 367 more lines not kept]
```

**Agent calls Bash**

```bash
cat tools/readme_row.py; grep -rl ds003039 targets questions docs/*.md README.md | head; grep -n "ds003039" targets/dandisets.json | head -c 600; python3 - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
print(type(d), list(d)[:5] if isinstance(d,dict) else d[:1])
def w(o,p=''):
    if isinstance(o,dict):
        if any('ds003039' in str(v) for v in o.values() if not isinstance(v,(dict,list))): print(p,json.dumps(o)[:1500])
        for k,v in o.items():
            if 'ds003039' in k: print(p,k,json.dumps(v)[:1500])
            w(v,p+'/'+k)
    elif isinstance(o,list):
        for i,v in enumerate(o): w(v,p+'/'+str(i))
w(d)
E
```

```
"""The README's table row for a paper, from its latest attempt.

    python tools/readme_row.py PAPER              # print the row (a paper key, or a dataset listed for one)

Counts are of the paper's findings on the dandiset, including those that name its codes from
elsewhere (`with_labels`); findings that also use outside data (`with_inputs`) are shown in brackets;
findings on data in other archives (`elsewhere`) and the registry's link checks (`kind: link`) are
left out, as the README says. A deprecated attempt's row has no counts.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
[... 66 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +24000 claims/jacobsen-2022-mobile.yaml | head -c 29800
```

```
alue (maxsum) as cluster statistic and FieldTrip's Monte Carlo method, and leaves
    the rest to EEGLAB 2020.0 and FieldTrip, whose defaults are a dependent samples t with a
    two-sided test at 0.05 overall, 4000 permutations, and a cluster-forming threshold of 0.05.
    These are followed. Reproduced when at least one cluster is significant and not reproduced
    otherwise. The paper prints no p-value for this test. The code enters the maps of the two
    tasks as separate units (38 pairs from 19 participants) where the Methods average them; the
    Methods' test with 19 pairs is the main result and the code's a variant.
- id: gpm-terrain-cluster
  statement: The beta power decrease after the right heel strike is larger on uneven than on even
    terrain, in a cluster from 18 to 34 Hz at 2 to 15% of the gait cycle with an average effect of
    d = 1.22.
  source: Results, Gait-phase related power modulations; Figure 6
  quote: Descriptively, a greater power decrease over uneven than even terrain was observed in a
    cluster ranging from 18 to 34 Hz at 2 to 15% of the gait cycle. The average cluster effect was d
    = 1.22
  depends_on:
  - gpm-terrain-effect
  expected:
    quantity: Cohen's d of the mean terrain difference within the cluster, even minus uneven
    value: 1.22
[... 355 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '/^10\. /,$p' transcripts/jacobsen-2022-mobile/verifier-2-report.md | head -c 9000; for f in $(ls -t docs/pilot-notes | head -300 | xargs -I{} grep -l "OpenNeuro\|OPENNEURO" docs/pilot-notes/{} | head -2); do echo; echo "== $f"; head -c 2500 $f; done; cat questions/jacobsen-2022-mobile.yaml
```

```
10. **Cell 34 and its note:** "nor in any other sample (smallest p 0.16)".
    - The 0.16 is from the authors' file. The smallest p computed here is 0.19 (cell 33).
11. **Cell 107 and its note:** "in the first version … it had more components".
    - No output shows this. The text does say that version was not run here.
12. **Cell 108:** "passes it under three of five seeds".
    - This can be read as meeting the tolerance. "Exceeds" would be clear.
13. **README:** "It takes about 45 minutes".
    - Cell 109 prints 35 min.
14. **README:** "Checks made on the data: … amplitudes".
    - The data-check cells print amplitudes for sub-018 only (cell 6).

I found no other unsupported sentence in the conclusions, Summary, README or notes. Statements about the authors' code rest on the source, not on outputs.

**My round-1 reasons in the record.** They are in my words, joined from sections A and B, with short linking phrases such as "It called the outcome fragile". The meaning is kept. Two parts are missing:
- Under terrain-cluster-topography, that the 19 restored people change it to reproduced (B2).
- Under eeg-preprocessing-yield, that the rejection "feeds every EEG result" (B4).

## 3. Round-1 points

| Point | Status |
[... 143 more lines not kept]
```

**Agent calls Bash**

```bash
cat > docs/pilot-notes/jacobsen-2022-mobile-01.md <<'E'
# jacobsen-2022-mobile, Jacobsen et al. 2022

Fifteen claims reproduced on the dataset, seven partially and three not
reproduced, and one is blocked for missing data; the three source claims, which
also use the authors' inversion kernel and a Brainstorm atlas (`with_inputs`),
are counted apart, with one reproduced and two partially, and so is
`terrain-difficulty-rating`, tested on the ratings in the authors' code
repository (`data: elsewhere`) and reproduced. Five outcomes rest on an
assumption, a rule for a term the paper leaves undefined, and four are marked
seed sensitive. The first verification round agreed with 29 of the 30 outcomes
and would have rated `gpm-terrain-cluster` partially reproduced, as d left the
tolerance under three of five seeds; the author kept reproduced, the outcome
under the first seed, and the second round accepted it and agreed with all 30.
The author then proposed changing `supp-dipolar-clustering-similar` from
partially reproduced to reproduced, and a third round reviewed that one claim
and agreed, narrowly. It pins version 1.0.2, the version the paper cites. The
paper, Jacobsen, Blum, Scanlon, Witt and Debener, "Mobile
electroencephalography captures differences of walking over even and uneven
terrain but not of single and dual-task gait" (Frontiers in Sports and Active
Living, doi:10.3389/fspor.2022.945341), records mobile EEG outdoors in 19
participants walking on a paved path and a lawn, with and without button
presses, and reports longer strides on the lawn and in the dual task, a stronger
beta power decrease after the right heel strike on the lawn, no effect of the
task on gait-phase related power modulations (GPMs) at Cz, and a smaller gait
artifact after spectral PCA. The claims were written from the version of record,
the supplement and the authors' code, without the main figures. All could be
tested but the 2 ms accuracy of the gait detection, as no motion capture is
shared. The main sample is the distinct recordings, 16 for behaviour and 15 for
EEG, with 19 different people (the lost recordings taken from snapshot 1.0.0)
and the paper's 19 folders as variants. Strides are longer on uneven terrain
(partial eta squared 0.830, d = -2.140) and in the dual task (p = 0.00089),
where the effect is smaller than printed (d = -1.033 against -1.19) and the
paper's size returns only with its repeated recordings. The terrain effect on
GPMs is significant (p = 0.011, 20 to 28 Hz, 4 to 16% of the cycle, d = 1.328
against 1.22), but fragile: with the gait clocks of two recordings corrected the
test on participant means finds no significant cluster (smallest p 0.088), while
the released code's test with 38 pairs still finds the beta cluster (p = 0.013).
The absence of a task effect (p = 0.115) is not firm either, as a cluster is
significant in five of twelve variants, among them the released code's settings
on the paper's folders (p = 0.008), and the interaction test as written is
significant with either sample of 19 under the settings of the Methods. The
largest terrain difference is at I1 over the neck, not at the vertex, unless the
sign of the effect is taken into account, when it is at Cz. Power at Cz falls
below standing in only two of six values, and two faults of the released code
are a likely source of the decreases in the paper. All five footprint features
fall, but the median distance is 2.117 against 2.94. Pipeline D, not E, changes
the footprint most, and the paper's order returns when its script is run as
released. `supp-dipolar-clustering-similar` is weak, with +0.009 and +0.030 dB
under its own seed and no other of ten seeds meeting the criterion. Round 1
found the misaligned clocks' effect on the terrain result, the excess of
rejected channels, the one-tailed threshold of the authors' cluster test and the
fault in the script for pipelines C and D; in reply the author found that a 40%
limit had been used where the authors' call passes 50%, which lowered the
channels removed from 4.3 to 3.3 (paper 2), recomputed every EEG number and
moved `supp-pipeline-comparison` from partially to not reproduced and
`supp-dipolar-clustering-similar` from reproduced to partially reproduced. The
rest of the excess is unexplained and feeds every EEG result. Round 2 found
sentences the outputs did not support, which were corrected, and in that
revision the author found that the EEG results differed between processors and
fixed the linear-algebra routines. The dipole, IClabel and clustering steps were
not tested separately. The author put two questions on the claims file to a
reader in `questions/jacobsen-2022-mobile.yaml`, on the level of the cluster
test and on signed or absolute topography. The notebook ran in 53 and 52 minutes
at first, close to the 60-minute limit, and in 31 minutes at the end. No run
failed, though the attempt record failed its check twice while it was written.

Three recordings are deposited twice under different subjects (critical): the
EEG files of sub-005 and sub-007, of sub-006 and sub-008, and of sub-009 and
sub-013 are identical, with different entries in `participants.tsv`, so 1.0.2
holds 16 people, not 19; the three that were replaced seem to be sub-07, sub-08
and sub-13 of 1.0.0. The gait events of sub-011 and sub-017 are not on the clock
of the EEG (critical): they are late by 0.60 s at the first stride and 0.92 s at
the last in sub-011, and by 4.73 s and 1.13 s in sub-017. The EEG file of
sub-019 is cut short at 810 s of 3554.7 s, before the first walk, and is whole
in 1.0.0 as sub-26 (major). The EEG file of sub-018 has 73 channels where its
description gives 67, so that the samples are scrambled when read as described,
and its gait events have names `events.json` does not describe (major). Those
events do not give the stride time variability in the authors' statistics file,
3.16 and 2.83% on uneven terrain against 4.61 and 3.89% (major); without this
recording `stride-variability-terrain`, which is partial, would be within
tolerance. Many strides of the recording stored as sub-006 and sub-008 lack a
gait event or have them out of order, with as few as 2% of strides in order in
one condition (major). The difficulty ratings and the shoe accelerometer signals
are not in the dataset, and the `trial_type` column is empty in all recordings
(both minor). The paper's 19 participants include the three repeats, as the
stride times in the authors' file are identical for two of the pairs and nearly
so for the third, though its ranges of detected gait cycles fit 19 different
people. The printed F values for terrain (102.15.21 and 4.68) are misprints or
disagree with the authors' output (102.145 and 16.205). The released code
averages rejected strides as zeros, which lowers power relative to standing,
does not use the output of its line noise step, and uses other amplitude limits
than the Methods; its cluster tests enter 38 pairs where the Methods average to
19, compare the p of one tail with 0.05, and test an interaction that reduces to
dual-task even against single-task uneven; and the script for pipelines C and D
removes the first components in place of keeping the best cluster. The questions
put to the paper's authors include which gait clocks were used for sub-011 and
sub-017, whether the printed cluster came from 19 means or 38 pairs, whether the
published spectra include the rows of zeros, whether the released code finds the
task cluster on the published snapshot, which channels were removed, which
events were used for sub-018, how the footprint features combine, and what
measures lie behind terms such as "negligible".

The author's points on the protocol: it does not say which sample is the main
one when the paper itself counted duplicates, and distinct recordings were used
with the paper's 19 folders as a variant; restoring recordings from an earlier
snapshot is not covered, and 1.0.0 was used for variants only and listed under
`inputs`; the check fails if `related` in `entry.yaml` also lists 1.0.0, so it
was left out; it does not say who sets a claim's `data` field, and the author
set four; it does not say whether GitHub counts as another public archive, and
the tagged repository was treated as one; it does not cover a criterion tied to
stored events that are on the wrong clock, and the stored events were kept as
the main result with the correction as a variant; it gives no seed rule for a
step many claims share, and channel rejection took the seed of
`gpm-cz-pattern-all-conditions` for all EEG claims; and the handover strips
conclusions but not the header, whose first version listed outcomes and was
changed to tested or blocked before a second run.
E
cat > summaries/jacobsen-2022-mobile-01.md <<'E'
The main findings on terrain held up in this data, though the EEG result is fragile. Strides were longer on the lawn than on the paved path and longer in the dual task, though the task effect was smaller than reported. The stronger beta power decrease after heel strike on uneven terrain reproduced (p = 0.011), but correcting misaligned gait events in two recordings removed it in the main test. The task had no significant effect on EEG power over the gait cycle, as reported, but the released code's settings do find one. Artifact attenuation reduced all gait artifact measures, while the terrain effect was not largest at the vertex, a result that depends on whether its sign is counted.
E
wc -w summaries/jacobsen-2022-mobile-01.md; grep -nE '—|–|\brather\b|\*\*' docs/pilot-notes/jacobsen-2022-mobile-01.md summaries/jacobsen-2022-mobile-01.md; git status --short | head
grep -n "0.10\|as few as" docs/pilot-notes/jacobsen-2022-mobile-01.md | head
```

```
120 summaries/jacobsen-2022-mobile-01.md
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
82:gait event or have them out of order, with as few as 2% of strides in order in
```

**Agent calls Bash**

```bash
cat > summaries/jacobsen-2022-mobile-01.md <<'E'
The main effects of terrain on gait and EEG held up in this data, but the EEG result is fragile. Strides were longer on the lawn than on the paved path and, by less than reported, in the dual task. The stronger beta power decrease after heel strike on uneven terrain reproduced (p = 0.011), but correcting misaligned gait events in two recordings removed it in the main test. The task had no significant effect on EEG power over the gait cycle, as reported, though the released code's settings find one. Artifact attenuation reduced all gait artifact measures, but the terrain effect was not largest at the vertex, which depends on whether its sign is counted.
E
sed -i "s/^at first, close/at first, close/; s/reported by less/&/" docs/pilot-notes/jacobsen-2022-mobile-01.md
python3 - <<'E'
p='docs/pilot-notes/jacobsen-2022-mobile-01.md'
s=open(p).read()
a="Round 1\nfound the misaligned clocks' effect on"
assert a in s
s=s.replace(a,"Round 1\nraised the misaligned clocks' effect on")
open(p,'w').write(s)
E
wc -w summaries/jacobsen-2022-mobile-01.md; git status --short docs summaries attempts claims entries; cat docs/pilot-notes/jacobsen-2022-mobile-01.md
```

```
116 summaries/jacobsen-2022-mobile-01.md
?? docs/pilot-notes/jacobsen-2022-mobile-01.md
?? summaries/jacobsen-2022-mobile-01.md
# jacobsen-2022-mobile, Jacobsen et al. 2022

Fifteen claims reproduced on the dataset, seven partially and three not
reproduced, and one is blocked for missing data; the three source claims, which
also use the authors' inversion kernel and a Brainstorm atlas (`with_inputs`),
are counted apart, with one reproduced and two partially, and so is
`terrain-difficulty-rating`, tested on the ratings in the authors' code
repository (`data: elsewhere`) and reproduced. Five outcomes rest on an
assumption, a rule for a term the paper leaves undefined, and four are marked
seed sensitive. The first verification round agreed with 29 of the 30 outcomes
and would have rated `gpm-terrain-cluster` partially reproduced, as d left the
tolerance under three of five seeds; the author kept reproduced, the outcome
under the first seed, and the second round accepted it and agreed with all 30.
The author then proposed changing `supp-dipolar-clustering-similar` from
partially reproduced to reproduced, and a third round reviewed that one claim
and agreed, narrowly. It pins version 1.0.2, the version the paper cites. The
paper, Jacobsen, Blum, Scanlon, Witt and Debener, "Mobile
[... 99 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
p='docs/pilot-notes/jacobsen-2022-mobile-01.md'
s=open(p).read()
a="""fall, but the median distance is 2.117 against 2.94. Pipeline D, not E, changes
the footprint most, and the paper's order returns when its script is run as
released."""
assert a in s
s=s.replace(a,"""fall, but the median distance is 2.117 against 2.94. Of the supplement's five
pipelines, D (clustering of dipolar components) and not E (spectral PCA) changes
the footprint most, and E comes first, as in the paper, when the script for C
and D is run as released.""")
open(p,'w').write(s)
E
git status --short docs summaries
```

```
?? docs/pilot-notes/jacobsen-2022-mobile-01.md
?? summaries/jacobsen-2022-mobile-01.md
```

**Agent**

# jacobsen-2022-mobile, Jacobsen et al. 2022

Fifteen claims reproduced on the dataset, seven partially and three not reproduced, and one is blocked for missing data; the three source claims, which also use the authors' inversion kernel and a Brainstorm atlas (`with_inputs`), are counted apart, with one reproduced and two partially, and so is `terrain-difficulty-rating`, tested on the ratings in the authors' code repository (`data: elsewhere`) and reproduced. Five outcomes rest on an assumption, a rule for a term the paper leaves undefined, and four are marked seed sensitive. The first verification round agreed with 29 of the 30 outcomes and would have rated `gpm-terrain-cluster` partially reproduced, as d left the tolerance under three of five seeds; the author kept reproduced, the outcome under the first seed, and the second round accepted it and agreed with all 30. The author then proposed changing `supp-dipolar-clustering-similar` from partially reproduced to reproduced, and a third round reviewed that one claim and agreed, narrowly. It pins version 1.0.2, the version the paper cites. The paper, Jacobsen, Blum, Scanlon, Witt and Debener, "Mobile electroencephalography captures differences of walking over even and uneven terrain but not of single and dual-task gait" (Frontiers in Sports and Active Living, doi:10.3389/fspor.2022.945341), records mobile EEG outdoors in 19 participants walking on a paved path and a lawn, with and without button presses, and reports longer strides on the lawn and in the dual task, a stronger beta power decrease after the right heel strike on the lawn, no effect of the task on gait-phase related power modulations (GPMs) at Cz, and a smaller gait artifact after spectral PCA. The claims were written from the version of record, the supplement and the authors' code, without the main figures. All could be tested but the 2 ms accuracy of the gait detection, as no motion capture is shared. The main sample is the distinct recordings, 16 for behaviour and 15 for EEG, with 19 different people (the lost recordings taken from snapshot 1.0.0) and the paper's 19 folders as variants. Strides are longer on uneven terrain (partial eta squared 0.830, d = -2.140) and in the dual task (p = 0.00089), where the effect is smaller than printed (d = -1.033 against -1.19) and the paper's size returns only with its repeated recordings. The terrain effect on GPMs is significant (p = 0.011, 20 to 28 Hz, 4 to 16% of the cycle, d = 1.328 against 1.22), but fragile: with the gait clocks of two recordings corrected the test on participant means finds no significant cluster (smallest p 0.088), while the released code's test with 38 pairs still finds the beta cluster (p = 0.013). The absence of a task effect (p = 0.115) is not firm either, as a cluster is significant in five of twelve variants, among them the released code's settings on the paper's folders (p = 0.008), and the interaction test as written is significant with either sample of 19 under the settings of the Methods. The largest terrain difference is at I1 over the neck, not at the vertex, unless the sign of the effect is taken into account, when it is at Cz. Power at Cz falls below standing in only two of six values, and two faults of the released code are a likely source of the decreases in the paper. All five footprint features fall, but the median distance is 2.117 against 2.94. Of the supplement's five pipelines, D (clustering of dipolar components) and not E (spectral PCA) changes the footprint most, and E comes first, as in the paper, when the script for C and D is run as released. `supp-dipolar-clustering-similar` is weak, with +0.009 and +0.030 dB under its own seed and no other of ten seeds meeting the criterion. Round 1 raised the misaligned clocks' effect on the terrain result, the excess of rejected channels, the one-tailed threshold of the authors' cluster test and the fault in the script for pipelines C and D; in reply the author found that a 40% limit had been used where the authors' call passes 50%, which lowered the channels removed from 4.3 to 3.3 (paper 2), recomputed every EEG number and moved `supp-pipeline-comparison` from partially to not reproduced and `supp-dipolar-clustering-similar` from reproduced to partially reproduced. The rest of the excess is unexplained and feeds every EEG result. Round 2 found sentences the outputs did not support, which were corrected, and in that revision the author found that the EEG results differed between processors and fixed the linear-algebra routines. The dipole, IClabel and clustering steps were not tested separately. The author put two questions on the claims file to a reader in `questions/jacobsen-2022-mobile.yaml`, on the level of the cluster test and on signed or absolute topography. The notebook ran in 53 and 52 minutes at first, close to the 60-minute limit, and in 31 minutes at the end. No run failed, though the attempt record failed its check twice while it was written.

Three recordings are deposited twice under different subjects (critical): the EEG files of sub-005 and sub-007, of sub-006 and sub-008, and of sub-009 and sub-013 are identical, with different entries in `participants.tsv`, so 1.0.2 holds 16 people, not 19; the three that were replaced seem to be sub-07, sub-08 and sub-13 of 1.0.0. The gait events of sub-011 and sub-017 are not on the clock of the EEG (critical): they are late by 0.60 s at the first stride and 0.92 s at the last in sub-011, and by 4.73 s and 1.13 s in sub-017. The EEG file of sub-019 is cut short at 810 s of 3554.7 s, before the first walk, and is whole in 1.0.0 as sub-26 (major). The EEG file of sub-018 has 73 channels where its description gives 67, so that the samples are scrambled when read as described, and its gait events have names `events.json` does not describe (major). Those events do not give the stride time variability in the authors' statistics file, 3.16 and 2.83% on uneven terrain against 4.61 and 3.89% (major); without this recording `stride-variability-terrain`, which is partial, would be within tolerance. Many strides of the recording stored as sub-006 and sub-008 lack a gait event or have them out of order, with as few as 2% of strides in order in one condition (major). The difficulty ratings and the shoe accelerometer signals are not in the dataset, and the `trial_type` column is empty in all recordings (both minor). The paper's 19 participants include the three repeats, as the stride times in the authors' file are identical for two of the pairs and nearly so for the third, though its ranges of detected gait cycles fit 19 different people. The printed F values for terrain (102.15.21 and 4.68) are misprints or disagree with the authors' output (102.145 and 16.205). The released code averages rejected strides as zeros, which lowers power relative to standing, does not use the output of its line noise step, and uses other amplitude limits than the Methods; its cluster tests enter 38 pairs where the Methods average to 19, compare the p of one tail with 0.05, and test an interaction that reduces to dual-task even against single-task uneven; and the script for pipelines C and D removes the first components in place of keeping the best cluster. The questions put to the paper's authors include which gait clocks were used for sub-011 and sub-017, whether the printed cluster came from 19 means or 38 pairs, whether the published spectra include the rows of zeros, whether the released code finds the task cluster on the published snapshot, which channels were removed, which events were used for sub-018, how the footprint features combine, and what measures lie behind terms such as "negligible".

The author's points on the protocol: it does not say which sample is the main one when the paper itself counted duplicates, and distinct recordings were used with the paper's 19 folders as a variant; restoring recordings from an earlier snapshot is not covered, and 1.0.0 was used for variants only and listed under `inputs`; the check fails if `related` in `entry.yaml` also lists 1.0.0, so it was left out; it does not say who sets a claim's `data` field, and the author set four; it does not say whether GitHub counts as another public archive, and the tagged repository was treated as one; it does not cover a criterion tied to stored events that are on the wrong clock, and the stored events were kept as the main result with the correction as a variant; it gives no seed rule for a step many claims share, and channel rejection took the seed of `gpm-cz-pattern-all-conditions` for all EEG claims; and the handover strips conclusions but not the header, whose first version listed outcomes and was changed to tested or blocked before a second run.

---

The main effects of terrain on gait and EEG held up in this data, but the EEG result is fragile. Strides were longer on the lawn than on the paved path and, by less than reported, in the dual task. The stronger beta power decrease after heel strike on uneven terrain reproduced (p = 0.011), but correcting misaligned gait events in two recordings removed it in the main test. The task had no significant effect on EEG power over the gait cycle, as reported, though the released code's settings find one. Artifact attenuation reduced all gait artifact measures, but the terrain effect was not largest at the vertex, which depends on whether its sign is counted.

## End of run

24 turns, 2 minutes, $1.29 at API prices, result: success.
