# decramer-2019 · recorder · run 52167748395

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); do echo "== $f"; cat $f; done; python tools/readme_row.py decramer-2019; ls -la transcripts/decramer-2019 summaries | head -60; grep -n -B3 -A25 'qd4vd71' targets/dandisets.json
```

**Agent calls Bash**

```bash
cat attempts/decramer-2019-01.yaml; wc claims/decramer-2019.yaml transcripts/decramer-2019/*report.md
```

**Agent calls Bash**

```bash
cat claims/decramer-2019.yaml
```

```
<persisted-output>
Output too large (39.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/43b87ec4-b97d-495d-a9f1-ecad624d97df/tool-results/bdnr2u42v.txt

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
Output too large (93.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/43b87ec4-b97d-495d-a9f1-ecad624d97df/tool-results/b1oofnlhb.txt

Preview (first 2KB):
# Claims for Decramer, Premereur, Uytterhoeven, Van Paesschen, van Loon, Janssen & Theys (2019),
# PLoS Biology, "Single-cell selectivity and functional architecture of human lateral occipital
# complex". Data in DRYAD:qd4vd71.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-27, protocol as stated in docs/protocol.md. The dataset's files were not opened.
#
# Text read: the version of record, full text from PubMed Central (PMC6759181, JATS flattened),
# with its Methods and the legends of S1 to S4 Fig, which are the whole supplement. The formula
# for d' was also read in the publisher's XML, and Figures 2, 3, 5, 6, 7, 8 and 9 were viewed on
# the publisher's site for axes and conventions only. No expected value was measured from a figure.
# The check of 2026-12-27 viewed Figures 2, 3, 5, 6, 7 and 8 again, and read by eye the marks of
# Figure 7A and the ratio in Figure 6D that are noted below; neither is an expected value.
#
# Code: the paper links to none. It says only "custom-written Matlab (MathWorks, MA) software",
# with SPM12, FieldTrip and Plexon Offline Sorter 4. So every choice the text omits stays open.
#
[... 11 more lines not kept]
```

```
<persisted-output>
Output too large (69KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/43b87ec4-b97d-495d-a9f1-ecad624d97df/tool-results/bxx816ajd.txt

Preview (first 2KB):
schema_version: 3
id: decramer-2019-01
datasets:
- archive: dryad
  id: qd4vd71
  version: '38603'
  doi: 10.5061/dryad.qd4vd71
  relation: primary
paper: doi:10.1371/journal.pbio.3000280
date: 2026-12-27
entry: decramer-2019
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 32 more lines not kept]
```

**Agent calls Bash**

```bash
for f in transcripts/decramer-2019/*report.md; do echo "== $f"; cat $f; done; f=$(ls -t summaries/*.md | head -3); tail -n +1 $f
```

```
<persisted-output>
Output too large (37.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/43b87ec4-b97d-495d-a9f1-ecad624d97df/tool-results/bjygy6mw9.txt

Preview (first 2KB):
== transcripts/decramer-2019/author-report.md
# Report: decramer-2019, attempt 01

The Dryad deposit holds the values behind the figures, not trials or single units. So 14 of the 41 claims could be tested: 10 reproduced, 2 partially, 2 not. The other 27 are blocked. The checks pass, the clean run passes, and the handover package is built. Nothing is committed.

## 1. Outcomes

| Claim | Outcome |
|---|---|
| fig3-broadband-response | Reproduced |
| fig3-high-gamma-average | Reproduced |
| mua-selectivity-latency (125 ms) | Reproduced, on an assumption |
| fig5-sua-ranking (0.0404, 0.0443) | Reproduced |
| fig5-half-maximum-rank (17, 16) | Reproduced |
| fig5-scrambled-no-tuning | Reproduced, on an assumption |
| fig6ab-mua-ranking | Reproduced |
[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
D=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/43b87ec4-b97d-495d-a9f1-ecad624d97df/tool-results; head -c 26000 $D/bdnr2u42v.txt
```

```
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
the figure images, so counts printed only in figures are not held to a value.
Every claim could be tested, but on 15 of the paper's 18 sessions, and rat
BK49's own dependence on session type could not. Cell type depends on session
type in every reading (chi-square 28.2, p = 1.1e-07 in the adopted one, against
[... 341 more lines not kept]
```

**Agent calls Bash**

```bash
D=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/43b87ec4-b97d-495d-a9f1-ecad624d97df/tool-results; tail -c +26001 $D/bdnr2u42v.txt
```

**Agent calls Bash**

```bash
head -c 28000 attempts/decramer-2019-01.yaml
```

```
d component
sets hold every ICA component (118 to 236 per ArcLight fly) with no label for
which are activity-related, while the paper counts 28 to 77 per ArcLight fly
(major). The descriptor gives the ball columns as forward speed, right turning
and left turning, but in GSB2 to GSB5 and GSB7 columns 1 and 2 are almost never
high together (0 to 3.4% of samples) while column 3 is high with either, which
fits columns 1 and 2 being turning and column 3 forward speed, as the paper's
code uses them (major). Five behaving flies have no behaviour file, three have
no hand annotation, and in GSB2 the groom and rest columns are all zero (major).
For GSB1 to GSB5 the preprocessed and component series hold 1.8 to 2.9 times as
many frames as the raw volumes, as the fluorescence was interpolated onto the
behaviour video's time stamps, which the dataset does not say, and the video
time stamps are not deposited (major). Four raw volume files store time in the
third axis, and every header gives voxel size 1 and time step 0 or 1; GSB1 to
GSB4 have two behaviour columns the descriptor does not describe; AOL1a, GOL5a
and GOL7 begin with the excitation light off; TDGSB2_psfproj_dff_kfAvROI.mat is
not described; and the Renaming notes head a 20x NA 1.0 group "20X_NA1.5" (all
minor). In the paper's code the lag is one sample short of the cross-correlation
lag, 10 ms at 0.01 s per sample, and the saved turning notebooks carry names
that do not match the fly they load, so which code made Figure 5 is unclear.
[... 180 more lines not kept]
```

```
schema_version: 3
id: decramer-2019-01
datasets:
- archive: dryad
  id: qd4vd71
  version: '38603'
  doi: 10.5061/dryad.qd4vd71
  relation: primary
paper: doi:10.1371/journal.pbio.3000280
date: 2026-12-27
entry: decramer-2019
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-6
    protocol: pilot-20
  runner:
[... 436 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +28001 attempts/decramer-2019-01.yaml | head -c 28000
```

```
of three over 50 to 300 ms.
- claim: fig8c-3d-selective-units
  outcome: blocked
  blocked_by: data_missing
  notebook: reproduce_decramer_2019.ipynb
  output: finding-no-trials
  notes: The deposit holds averages only, with no single trials, spike times or values per single unit
    (cell finding-no-trials). The number of selective units cannot be counted.
- claim: fig8c-selectivity-across-depth
  outcome: partially_reproduced
  notebook: reproduce_decramer_2019.ipynb
  output: claim:fig8c-selectivity-across-depth
  notes: Reading (a) holds. The mean response to the preferred surface is higher at each of the three
    depths for single units (1.11 against 0.62, 1.07 against 0.39, 0.82 against 0.65 over 50 to 300 ms)
    and multi-unit sites (1.17 against 0.88, 1.08 against 0.65, 0.95 against 0.84), and over 0 to 800
    ms. Reading (b), p < 0.05 at each depth, could not be tested, as the file has no spread and no values
    per unit. The outcome is the criterion's for (a) alone and does not say that (b) fails. The preference
    is defined on the same trials and the selection excludes reversals, so (a) is favored by construction.
  deviations:
  - The longer window is 0 to 800 ms, all the file holds, in place of the whole 1,000 ms presentation.
[... 489 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +56001 attempts/decramer-2019-01.yaml
```

```
dent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
  reviewed: Round 2. The full executed notebook after the round-1 revision, with its conclusions and summary,
    the helper module, the claims file, the README and the attempt record, with the paper's text. Its
    report is transcripts/decramer-2019/verifier-2-report.md. The verifier agreed with all 41 outcomes.
    No finding is rated critical and it would raise none to critical, so the round has no findings to
    record. It listed seven sentences that the outputs do not fully support, none of which changes an
    outcome. Those about a claim are answered under it. Of the others, finding 9 (the Figure 2 workbook)
    is rewritten, and the notebook's header and the README no longer say that the notebook compares the
    MD5 digests with Dryad's list; the verifier made that comparison in round 1. It also said that findings
    4 and 13 cite a cell that does not show everything they state. The cell of finding 4 now prints how
    the side of the grid changes the average map, and the cell with the value of 1.809 now carries the
    tag that finding 13 cites. No cell was added, so the cell numbers in its report still hold.
  results:
  - claim: fig1-array-in-loc
    agrees: true
    outcome: blocked
    reason: I agree with all 41 stated outcomes. The array position on slices is partly resolved. Slices
      were added but not matched to the paper's figures. Both claims stay blocked.
    response: No change. The run has the paper's text only and the figures' coordinates are not given,
      so the slices could not be matched to the figures.
[... 244 more lines not kept]
```

**Agent calls Bash**

```bash
D=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/43b87ec4-b97d-495d-a9f1-ecad624d97df/tool-results; head -c 28000 $D/bjygy6mw9.txt
```

```
== transcripts/decramer-2019/author-report.md
# Report: decramer-2019, attempt 01

The Dryad deposit holds the values behind the figures, not trials or single units. So 14 of the 41 claims could be tested: 10 reproduced, 2 partially, 2 not. The other 27 are blocked. The checks pass, the clean run passes, and the handover package is built. Nothing is committed.

## 1. Outcomes

| Claim | Outcome |
|---|---|
| fig3-broadband-response | Reproduced |
| fig3-high-gamma-average | Reproduced |
| mua-selectivity-latency (125 ms) | Reproduced, on an assumption |
| fig5-sua-ranking (0.0404, 0.0443) | Reproduced |
| fig5-half-maximum-rank (17, 16) | Reproduced |
| fig5-scrambled-no-tuning | Reproduced, on an assumption |
| fig6ab-mua-ranking | Reproduced |
| fig6cd-high-gamma-ranking | Reproduced |
| fig6-shape-preference-clustered | Reproduced |
| fig7-average-rf-bilateral | Reproduced |
| fig6cd-high-gamma-range | Partially: holds in patient 1; patient 2 has a ratio of 2.63 and rank 10 to 12 |
[... 297 more lines not kept]
```

**Agent calls Bash**

```bash
D=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/43b87ec4-b97d-495d-a9f1-ecad624d97df/tool-results; tail -c +28001 $D/bjygy6mw9.txt
```

**Agent calls Bash**

```bash
head -c 29000 claims/decramer-2019.yaml
```

```
d.** Its maximum is 1.741, not 1. Printing the four 5 × 5 maps would allow a check at a level of 0.5.
- **Array position.** The crosshair slices of Figures 1B and 8B could perhaps be matched to the deposited anatomy. The notebook did not try this. An overlay of the estimated position on those slices would help.
== transcripts/decramer-2019/verifier-2-report.md
# Round 2 verifier report: decramer-2019-01

## 1. Outcomes and assumptions

I agree with all 41 stated outcomes. Counted from the claims file and the attempt record:

| Outcome | Claims |
|---|---|
| reproduced | 10 |
| partially_reproduced | 2 |
| not_reproduced | 2 |
| blocked, data_missing | 25 |
| blocked, metadata_insufficient | 2 |

**Outcomes marked `assumed: true`**

| Claim | Assumption | Stated? | Reasonable? |
[... 89 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29001 claims/decramer-2019.yaml | head -c 29000
```

**Agent calls Bash**

```bash
tail -c +58001 claims/decramer-2019.yaml | head -c 36000
```

```
# Claims for Decramer, Premereur, Uytterhoeven, Van Paesschen, van Loon, Janssen & Theys (2019),
# PLoS Biology, "Single-cell selectivity and functional architecture of human lateral occipital
# complex". Data in DRYAD:qd4vd71.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-27, protocol as stated in docs/protocol.md. The dataset's files were not opened.
#
# Text read: the version of record, full text from PubMed Central (PMC6759181, JATS flattened),
# with its Methods and the legends of S1 to S4 Fig, which are the whole supplement. The formula
# for d' was also read in the publisher's XML, and Figures 2, 3, 5, 6, 7, 8 and 9 were viewed on
# the publisher's site for axes and conventions only. No expected value was measured from a figure.
# The check of 2026-12-27 viewed Figures 2, 3, 5, 6, 7 and 8 again, and read by eye the marks of
# Figure 7A and the ratio in Figure 6D that are noted below; neither is an expected value.
#
# Code: the paper links to none. It says only "custom-written Matlab (MathWorks, MA) software",
# with SPM12, FieldTrip and Plexon Offline Sorter 4. So every choice the text omits stays open.
#
# Data the paper used: two patients with refractory epilepsy, each with one 96-channel Utah array
# (4 x 4 mm, 400 micron spacing). Patient 1, 28-year-old female, right LOC, MNI 55, -71, 1;
# patient 2, 44-year-old male, left LOC, MNI -55, -77, 6.
#   - LOC localizer: 20 shapes, 20 line drawings and scrambled versions of each, 8.5 degrees,
[... 461 more lines not kept]
```

```
Exit code 1
bwrap: Can't get type of source .git/config.worktree.lock: No such file or directory
```

```
Exit code 1
bwrap: Can't get type of source .git/config.worktree.lock: No such file or directory
```

**Agent calls Bash**

```bash
grep -n -i -A25 'qd4vd71' targets/dandisets.json | cut -c1-600; grep -rln 'qd4vd71' targets; python3 -c "
import json;d=json.load(open('targets/dandisets.json'));print(type(d), list(d)[:3] if isinstance(d,dict) else d[0])" | cut -c1-1500; cat summaries/README.md; grep -rn -i "dryad" $(ls docs/pilot-notes/*.md | head -80) | grep -i "catalystneuro\|targets" | head
```

```
targets/dryad.json
<class 'dict'> ['schema_version', 'generated', 'source']
# Attempt summaries

One file per attempt, `summaries/<attempt id>.md`: a paragraph of at most five sentences, written by the recorder (docs/agents/recorder.md, step 2) and shown at the top of the dataset's page.
```

**Agent calls Bash**

```bash
tail -c +29001 claims/decramer-2019.yaml | head -c 29000
```

**Agent calls Bash**

```bash
tail -c +58001 claims/decramer-2019.yaml | head -c 28000
```

**Agent calls Bash**

```bash
tail -c +86001 claims/decramer-2019.yaml; head -5 summaries/a*-01.md
```

```
n 7) after a 50 Hz notch filter, with the first and last 100 ms of the trial
    discarded, divided per trial and frequency by the mean power in the 100 ms before onset, and
    with trials whose maximum LFP exceeds the 95th percentile removed (Methods, LFP analysis).
    Whether that percentile is taken per channel or over all channels is open, and both are run.
    Per channel, intact against scrambled by permutation test. The averaging window is not
    stated. Readings: (a) 0 to 400 ms, the part of the presentation left after the discarded 100
    ms and shown in Figure 3; (b) 50 to 300 ms, the window given for spikes. The threshold per
    channel is open, as 'p < 0.001' may describe the average or each channel. Readings: (a) p <
    0.001; (b) p < 0.05, the paper's threshold for single channels elsewhere. Which intact
    stimuli are compared is open. Readings: (a) shapes and outlines pooled against both
    scrambled sets, as in the fMRI contrast; (b) shapes against scrambled shapes only. Whether
    the test is one-sided or two-sided is not stated, and both are run. Reproduced when, under
    one combination of these readings, every expected value is within tolerance. Partially
    reproduced when more than half of the channels in both patients prefer intact stimuli but a
    count is missed.
- id: low-frequencies-less-selective
  statement: >-
    LFP power at lower frequencies distinguishes intact from scrambled shapes less reliably than
    high-gamma power.
  source: >-
[... 543 more lines not kept]
```

```
one; (c) the center electrode against the
    mean of its neighbors. The spike count window for the tests is not stated. Readings: (a) 50
    to 300 ms after onset, the window the Methods (Spike rate analysis) give for normalization;
    (b) the whole stimulus presentation, the window the Methods (RFs) give for the RF maps. No
    numbers are given. Reproduced when, under one combination of readings, more than half of the
    channels in each patient have a main effect of position or an interaction at p < 0.05, the
    meaning of the 'large majority' the sentence refers to; partially reproduced when in one
    patient only.
- id: fig6-shape-preference-clustered
  statement: >-
    Shape preference differs between an electrode and its neighbors 400 microns away. Ranking
    the neighbors' responses by the center electrode's preferences gives a much shallower slope
    than for the center electrode, for multi-unit activity and for high-gamma power.
  source: >-
    Results, Shape selectivity and spatial clustering, paragraph 4; Figure 6 (green lines);
    Table 2 (neighbors)
  quote: >-
    The shape preference differed markedly between each center electrode and its neighbors ( Fig
    6A–6D , see Table 2 ), indicating that the shape preference of human LOC neurons is
    clustered on a submillimeter scale
[... 457 more lines not kept]
```

```
Exit code 1
bwrap: Can't get type of source .git/config.worktree.lock: No such file or directory
```

**Agent calls Bash**

```bash
grep -n -A25 'qd4vd71' targets/dryad.json | cut -c1-500; grep -c catalystneuro targets/dryad.json targets/dandisets.json; git status --short; ls docs/pilot-notes | grep -i decramer; for f in summaries/a[bdgl]*-01.md; do cat $f; echo; done
```

```
6607:   "id": "qd4vd71",
6608-   "name": "Single-cell selectivity and functional architecture of human lateral occipital complex",
6609:   "url": "https://datadryad.org/dataset/doi:10.5061/dryad.qd4vd71",
6610:   "doi": "10.5061/dryad.qd4vd71",
6611-   "published_version": "38603",
6612-   "version_number": 2,
6613-   "published": "2019-10-09",
6614-   "license": "https://spdx.org/licenses/CC0-1.0.html",
6615-   "asset_count": 3,
6616-   "size_gb": 1.0431,
6617-   "data_standards": [
6618-    "text",
6619-    "zip"
6620-   ],
6621-   "files": [
6622-    {
6623-     "path": "fMRI_Tmaps_anatomy.zip",
6624-     "size": 17948386,
6625-     "file_id": 171475,
6626-     "sha256": null
[... 37 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
d=json.load(open('targets/dryad.json'))
for v in d.values():
  if isinstance(v,list):
    for x in v:
      if isinstance(x,dict) and x.get('id')=='qd4vd71': x.pop('files',0);print(json.dumps(x,indent=1)[:4000])
E
cat > docs/pilot-notes/decramer-2019-01.md <<'E'
# decramer-2019, Decramer et al. 2019

Ten claims reproduced on the dataset, two partially, two not reproduced and 27
blocked, 25 for missing data and two for insufficient metadata. Four outcomes
rest on an assumption: `mua-selectivity-latency`, that the deposited standard
error is the one of the latency rule and is taken over channels;
`fig5-scrambled-no-tuning` and `fig6cd-scrambled-no-tuning`, that the paper's
regressions are on the 20 rank means; and `fig7-average-rf-bilateral`, that the
workbook's columns run from left to right. Both verification rounds agreed with
all 41 outcomes and no change was proposed after the second, so there was no
third round. It pins version 38603. The paper, Decramer, Premereur,
Uytterhoeven, Van Paesschen, van Loon, Janssen and Theys, "Single-cell
selectivity and functional architecture of human lateral occipital complex"
(PLoS Biology, doi:10.1371/journal.pbio.3000280), records single units,
multi-unit activity and LFP from one 96-channel Utah array in the lateral
occipital complex (LOC) of each of two patients with epilepsy, and reports
selectivity for intact over scrambled objects, for individual shapes and for 3D
structure, preferences that differ between electrodes 400 microns apart, and
large receptive fields. The claims were written from the version of record, with
figures viewed for axes and conventions only; the paper links no code. The
deposit holds the values behind the figures and not the recordings, so 14
claims could be tested, and every count of responsive or selective units and
channels, the single-unit latencies, the ANOVAs and the behavior could not.
High-gamma power over 0 to 400 ms is higher for intact than for scrambled
stimuli in all four comparisons (1.93 against 1.57 for shapes in patient 1, 2.31
against 1.77 in patient 2), and the multi-unit selectivity latency is 125 ms
with shapes and lines pooled. The ranking slopes match Table 2 (0.0404 and
0.0443 for single units), and the neighbors' slopes for shapes are 0.13 to 0.40
of the center electrode's, but these claims show that the table follows from the
deposited curves, not that the curves follow from the recordings.
`fig6cd-high-gamma-range` is partial because patient 2 has a ratio of 2.63 where
the paper gives 3 to 4, and `fig8c-selectivity-across-depth` because the
direction holds at every depth but its significance could not be tested.
`fig6cd-scrambled-no-tuning` is not reproduced because patient 1's interval
(-0.0129 to -0.0025) excludes zero, as it does in the paper's own Table 2, and
`fig7a-rf-size` because the four example maps give 164 to 258 square degrees
against 473; the maps of the other units are not deposited. The average
single-unit receptive field reaches into the ipsilateral hemifield only, with 0
of 10 contralateral positions above half of the maximum. Round 1 found that
dividing each trial's power by its own baseline puts the average above 1 even
without a response, and that the side of the receptive field maps does bear on a
claim, where the notebook said it did not; in reply noise was simulated through
the paper's steps, which leaves the rise from 30 to 120 Hz well supported and
one below 30 Hz not established, and the receptive field outcome was marked as
assumed. Round 2 found seven sentences the outputs did not fully support, which
were corrected with no outcome changed, and that the statement of
`fig7-average-rf-bilateral` is broader than the paper's sentence, which went to
a reader in `questions/decramer-2019.yaml`. The author's work took about 30
minutes, and the notebook ran in about 105 s at first and 137 s at the end. No
run failed.

The deposit holds figure values only, though the README calls the files raw data
(major): there are no spike times, LFP traces, single trials, values per single
unit, reaction times or accuracy, no units of Figure 4, and no receptive field
maps beyond four examples and the averages, which blocks 25 of the 41 claims.
The arrays cannot be placed in the deposited images, as the CT scan and a
transformation to MNI space are missing and the paper gives MNI coordinates only
(major). The stereo T map of patient 1 is named "stereoVsmono_INTERACTION" in
its header and that of patient 2 "MainStereo", where the paper and the README
describe both as the main effect of stereo, and the contrast weights are not
deposited (major). The files do not describe their axes: the spectra have no
time or frequency axis and no electrode numbers, the receptive field maps do not
say which side is left, and the sign of d' in the Figure 9 workbook is not
defined (major). The high-gamma spectra of the 3D-selective sites have 14 and 11
rows, where the paper's numbers imply 16 and 34 sites (major). The other
findings on the data are minor. The LFP power of patient 1 is divided by its
mean over 200 ms before onset, where the Methods state 100 ms, and channels 182
to 268 of patient 2 were normalized to an interval the file does not show. Two
cells of the ranking workbook are mistyped (2006 for 2.006, and 2.42 at rank 12,
where 2.242 would give the slope of Table 2). The time vector of
`Pt2_spikerateMUA.mat` has 22 values for 14 bins, and the Figure 2 workbook and
the .mat files differ in every bin of the single-unit curves, by up to 0.056,
and in five multi-unit bins, by up to 0.172, where the workbook looks
mis-entered. The LFP files hold 163 and 268 channels, where the paper calls 164
and 269 responsive, 25 channels have power above 50 times the baseline at some
point, up to 1,684 times, and example 3 of the receptive fields has a maximum of
1.741 where the others have 1. In the paper, three rows of Table 2 are
misprinted, the high-gamma slope of patient 2's neighbors for shapes is 0.0285
where the deposited means give 0.0296, which is not explained, and the sentence
that scrambled controls show no significant tuning in high gamma disagrees with
Table 2 for patient 1. Four questions are put to the paper's authors: which
units and which rule give 473 square degrees, over what the standard error of
the latency rule is taken and whether the 125 ms is that of the average
response, whether the regressions of Table 2 are on the 20 rank means, and how
the half-maximum of high-gamma power was defined.

The author's points on the protocol: a claim that depends on a blocked claim
must be blocked, but the deposited averages already carry the authors' selection,
so such claims were tested and this was recorded as a deviation; the Dryad guide
tells notebooks to read `/tmp/dryad/...` but the entry check rejects that path as
a quoted string, so it was built from parts; one passage asks for the SHA-256 and
another accepts the MD5 for older files, and both were printed; there is no
outcome for a table that follows from the deposited curves, and the normal
outcomes were used with a note; a claim was blocked when a required part could
not be run, unless its criterion defines a partial outcome; two no-tuning claims
ask for a regression on every channel, and the 20 means were used and the
outcomes marked as assumed; the rules do not cover outside data that decides
nothing, and the MNI template used to show how uncertain the array position is
was listed under `inputs`; and it does not say whether blocked claims name a
cell, and each was pointed to the cell that shows what is missing.
E
cat > summaries/decramer-2019-01.md <<'E'
Only part of the paper's account of human lateral occipital complex could be tested, because the dataset holds averaged figure values and no single trials or unit data. In those averages, high-gamma responses were stronger for intact than for scrambled objects, and shape preference differed between electrodes 400 microns apart, as reported. The shape-tuning match only confirms the paper's table from its own averaged curves. Receptive fields were smaller than the reported 473 square degrees, at most 258 on average, but only four example neurons are deposited and the paper does not say which units it averaged. How many neurons prefer intact objects or are selective for 3D structure, and whether the arrays lay in the fMRI hotspot, could not be tested.
E
wc -w summaries/decramer-2019-01.md; grep -nE '—|–|rather|\*\*' summaries/decramer-2019-01.md docs/pilot-notes/decramer-2019-01.md; awk 'length>81' docs/pilot-notes/decramer-2019-01.md; git status --short docs summaries
```

```
{
 "id": "qd4vd71",
 "name": "Single-cell selectivity and functional architecture of human lateral occipital complex",
 "url": "https://datadryad.org/dataset/doi:10.5061/dryad.qd4vd71",
 "doi": "10.5061/dryad.qd4vd71",
 "published_version": "38603",
 "version_number": 2,
 "published": "2019-10-09",
 "license": "https://spdx.org/licenses/CC0-1.0.html",
 "asset_count": 3,
 "size_gb": 1.0431,
 "data_standards": [
  "text",
  "zip"
 ],
 "readme": true,
 "code": [],
 "species": [],
 "approaches": [],
 "keywords": [
[... 23 more lines not kept]
```

**Agent**

Both drafts are written. The summary is over its limits (122 words, three numbers), so I'm trimming it, and I'm restoring one count in the notes to the way the record states it.

**Agent calls Bash**

```bash
cat > summaries/decramer-2019-01.md <<'E'
Only part of the paper's account of human lateral occipital complex could be tested, because the dataset holds averaged figure values and no single trials. In those averages, high-gamma responses were stronger for intact than for scrambled objects, and shape preference differed between neighboring electrodes, as reported. The shape-tuning match only shows that the paper's table follows from its averaged curves. Receptive fields were smaller than the reported average of 473 square degrees, but only four example neurons are deposited and the paper does not say which units it averaged. How many neurons prefer intact objects or are selective for 3D structure, and whether the arrays lay in the fMRI hotspot, could not be tested.
E
python3 - <<'E'
p='docs/pilot-notes/decramer-2019-01.md'
s=open(p).read()
a="""and 269 responsive, 25 channels have power above 50 times the baseline at some
point, up to 1,684 times, and example 3 of the receptive fields has a maximum of
1.741 where the others have 1."""
b="""and 269 responsive, 22 channels of patient 2 and 3 of patient 1 have power above
50 times the baseline at some point, up to 1,684 times, and example 3 of the
receptive fields has a maximum of 1.741 where the others have 1."""
assert a in s
open(p,'w').write(s.replace(a,b))
E
wc -w summaries/decramer-2019-01.md; git status --short docs summaries; cat docs/pilot-notes/decramer-2019-01.md
```

```
115 summaries/decramer-2019-01.md
?? docs/pilot-notes/decramer-2019-01.md
?? summaries/decramer-2019-01.md
# decramer-2019, Decramer et al. 2019

Ten claims reproduced on the dataset, two partially, two not reproduced and 27
blocked, 25 for missing data and two for insufficient metadata. Four outcomes
rest on an assumption: `mua-selectivity-latency`, that the deposited standard
error is the one of the latency rule and is taken over channels;
`fig5-scrambled-no-tuning` and `fig6cd-scrambled-no-tuning`, that the paper's
regressions are on the 20 rank means; and `fig7-average-rf-bilateral`, that the
workbook's columns run from left to right. Both verification rounds agreed with
all 41 outcomes and no change was proposed after the second, so there was no
third round. It pins version 38603. The paper, Decramer, Premereur,
Uytterhoeven, Van Paesschen, van Loon, Janssen and Theys, "Single-cell
selectivity and functional architecture of human lateral occipital complex"
(PLoS Biology, doi:10.1371/journal.pbio.3000280), records single units,
multi-unit activity and LFP from one 96-channel Utah array in the lateral
occipital complex (LOC) of each of two patients with epilepsy, and reports
selectivity for intact over scrambled objects, for individual shapes and for 3D
[... 83 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import textwrap
p='docs/pilot-notes/decramer-2019-01.md'
ps=open(p).read().strip().split('\n\n')
o=[ps[0]]+[textwrap.fill(' '.join(x.split()),80,break_long_words=False,break_on_hyphens=False) for x in ps[1:]]
open(p,'w').write('\n\n'.join(o)+'\n')
E
awk 'length>80' docs/pilot-notes/decramer-2019-01.md; wc docs/pilot-notes/decramer-2019-01.md; git diff --stat
```

```
100 1247 7371 docs/pilot-notes/decramer-2019-01.md
```

**Agent**

# decramer-2019, Decramer et al. 2019

Ten claims reproduced on the dataset, two partially, two not reproduced and 27 blocked, 25 for missing data and two for insufficient metadata. Four outcomes rest on an assumption: `mua-selectivity-latency`, that the deposited standard error is the one of the latency rule and is taken over channels; `fig5-scrambled-no-tuning` and `fig6cd-scrambled-no-tuning`, that the paper's regressions are on the 20 rank means; and `fig7-average-rf-bilateral`, that the workbook's columns run from left to right. Both verification rounds agreed with all 41 outcomes and no change was proposed after the second, so there was no third round. It pins version 38603. The paper, Decramer, Premereur, Uytterhoeven, Van Paesschen, van Loon, Janssen and Theys, "Single-cell selectivity and functional architecture of human lateral occipital complex" (PLoS Biology, doi:10.1371/journal.pbio.3000280), records single units, multi-unit activity and LFP from one 96-channel Utah array in the lateral occipital complex (LOC) of each of two patients with epilepsy, and reports selectivity for intact over scrambled objects, for individual shapes and for 3D structure, preferences that differ between electrodes 400 microns apart, and large receptive fields. The claims were written from the version of record, with figures viewed for axes and conventions only; the paper links no code. The deposit holds the values behind the figures and not the recordings, so 14 claims could be tested, and every count of responsive or selective units and channels, the single-unit latencies, the ANOVAs and the behavior could not. High-gamma power over 0 to 400 ms is higher for intact than for scrambled stimuli in all four comparisons (1.93 against 1.57 for shapes in patient 1, 2.31 against 1.77 in patient 2), and the multi-unit selectivity latency is 125 ms with shapes and lines pooled. The ranking slopes match Table 2 (0.0404 and 0.0443 for single units), and the neighbors' slopes for shapes are 0.13 to 0.40 of the center electrode's, but these claims show that the table follows from the deposited curves, not that the curves follow from the recordings. `fig6cd-high-gamma-range` is partial because patient 2 has a ratio of 2.63 where the paper gives 3 to 4, and `fig8c-selectivity-across-depth` because the direction holds at every depth but its significance could not be tested. `fig6cd-scrambled-no-tuning` is not reproduced because patient 1's interval (-0.0129 to -0.0025) excludes zero, as it does in the paper's own Table 2, and `fig7a-rf-size` because the four example maps give 164 to 258 square degrees against 473; the maps of the other units are not deposited. The average single-unit receptive field reaches into the ipsilateral hemifield only, with 0 of 10 contralateral positions above half of the maximum. Round 1 found that dividing each trial's power by its own baseline puts the average above 1 even without a response, and that the side of the receptive field maps does bear on a claim, where the notebook said it did not; in reply noise was simulated through the paper's steps, which leaves the rise from 30 to 120 Hz well supported and one below 30 Hz not established, and the receptive field outcome was marked as assumed. Round 2 found seven sentences the outputs did not fully support, which were corrected with no outcome changed, and that the statement of `fig7-average-rf-bilateral` is broader than the paper's sentence, which went to a reader in `questions/decramer-2019.yaml`. The author's work took about 30 minutes, and the notebook ran in about 105 s at first and 137 s at the end. No run failed.

The deposit holds figure values only, though the README calls the files raw data (major): there are no spike times, LFP traces, single trials, values per single unit, reaction times or accuracy, no units of Figure 4, and no receptive field maps beyond four examples and the averages, which blocks 25 of the 41 claims. The arrays cannot be placed in the deposited images, as the CT scan and a transformation to MNI space are missing and the paper gives MNI coordinates only (major). The stereo T map of patient 1 is named "stereoVsmono_INTERACTION" in its header and that of patient 2 "MainStereo", where the paper and the README describe both as the main effect of stereo, and the contrast weights are not deposited (major). The files do not describe their axes: the spectra have no time or frequency axis and no electrode numbers, the receptive field maps do not say which side is left, and the sign of d' in the Figure 9 workbook is not defined (major). The high-gamma spectra of the 3D-selective sites have 14 and 11 rows, where the paper's numbers imply 16 and 34 sites (major). The other findings on the data are minor. The LFP power of patient 1 is divided by its mean over 200 ms before onset, where the Methods state 100 ms, and channels 182 to 268 of patient 2 were normalized to an interval the file does not show. Two cells of the ranking workbook are mistyped (2006 for 2.006, and 2.42 at rank 12, where 2.242 would give the slope of Table 2). The time vector of `Pt2_spikerateMUA.mat` has 22 values for 14 bins, and the Figure 2 workbook and the .mat files differ in every bin of the single-unit curves, by up to 0.056, and in five multi-unit bins, by up to 0.172, where the workbook looks mis-entered. The LFP files hold 163 and 268 channels, where the paper calls 164 and 269 responsive, 22 channels of patient 2 and 3 of patient 1 have power above 50 times the baseline at some point, up to 1,684 times, and example 3 of the receptive fields has a maximum of 1.741 where the others have 1. In the paper, three rows of Table 2 are misprinted, the high-gamma slope of patient 2's neighbors for shapes is 0.0285 where the deposited means give 0.0296, which is not explained, and the sentence that scrambled controls show no significant tuning in high gamma disagrees with Table 2 for patient 1. Four questions are put to the paper's authors: which units and which rule give 473 square degrees, over what the standard error of the latency rule is taken and whether the 125 ms is that of the average response, whether the regressions of Table 2 are on the 20 rank means, and how the half-maximum of high-gamma power was defined.

The author's points on the protocol: a claim that depends on a blocked claim must be blocked, but the deposited averages already carry the authors' selection, so such claims were tested and this was recorded as a deviation; the Dryad guide tells notebooks to read `/tmp/dryad/...` but the entry check rejects that path as a quoted string, so it was built from parts; one passage asks for the SHA-256 and another accepts the MD5 for older files, and both were printed; there is no outcome for a table that follows from the deposited curves, and the normal outcomes were used with a note; a claim was blocked when a required part could not be run, unless its criterion defines a partial outcome; two no-tuning claims ask for a regression on every channel, and the 20 means were used and the outcomes marked as assumed; the rules do not cover outside data that decides nothing, and the MNI template used to show how uncertain the array position is was listed under `inputs`; and it does not say whether blocked claims name a cell, and each was pointed to the cell that shows what is missing.

---

Only part of the paper's account of human lateral occipital complex could be tested, because the dataset holds averaged figure values and no single trials. In those averages, high-gamma responses were stronger for intact than for scrambled objects, and shape preference differed between neighboring electrodes, as reported. The shape-tuning match only shows that the paper's table follows from its averaged curves. Receptive fields were smaller than the reported average of 473 square degrees, but only four example neurons are deposited and the paper does not say which units it averaged. How many neurons prefer intact objects or are selective for 3D structure, and whether the arrays lay in the fMRI hotspot, could not be tested.

---

`targets/dandisets.json` has no entry for this dataset. I used its entry in `targets/dryad.json`, where `catalystneuro` is empty, so the notes carry no conversion sentence.

## End of run

23 turns, 1 minutes, $1.23 at API prices, result: success.
