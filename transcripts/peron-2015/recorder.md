# peron-2015 · recorder · run 52618355680

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5) docs/pilot-notes/knierim-2000-02.md; do echo "== $f"; cat $f; done; python tools/readme_row.py peron-2015; ls transcripts/peron-2015 summaries docs/pilot-notes attempts | head -150; wc attempts/peron-2015* claims/peron-2015.yaml transcripts/peron-2015/*
```

**Agent calls Bash**

```bash
grep -n -i -B12 -A25 "ssc-1\|peron" targets/dandisets.json | cut -c1-1500 | head -150
```

```
Exit code 1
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
[... 123 more lines not kept]
```

```
(Bash completed with no output)
```

**Agent calls Bash**

```bash
python tools/readme_row.py peron-2015; ls transcripts/peron-2015 summaries; ls docs/pilot-notes | grep -E "peron|-02"; wc attempts/peron-2015* claims/peron-2015.yaml transcripts/peron-2015/*; grep -n -i "ssc-\|peron" targets/*.json | cut -c1-400; git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5
```

**Agent calls Bash**

```bash
cat docs/pilot-notes/knierim-2000-02.md; head -c 9000 docs/pilot-notes/aksenov-2026-01.md
```

**Agent calls Bash**

```bash
head -c 28000 attempts/peron-2015-02.yaml
```

```
| [CRCNS:ssc-1](http://crcns.org/data-sets/ssc/ssc-1/about-ssc-1), [CRCNS:ssc-2](http://crcns.org/data-sets/ssc/ssc-2) | [Peron et al. 2015](https://doi.org/10.1016/j.neuron.2015.03.027) | 10 | 3 | 4 | 33 | [`peron-2015`](entries/peron-2015) |
summaries:
README.md
abramson-2023-01.md
adams-2017-01.md
agarwal-2018-01.md
aimon-2019-01.md
aksenov-2026-01.md
alagapan-2016-01.md
alasfour-2024-01.md
ali-2023-01.md
allen-2026-01.md
alonso-2020-01.md
alvarez-estevez-2022-01.md
amjad-2025-01.md
amjad-2025-02.md
ammann-2025-01.md
anderson-2025-01.md
andreassen-2022-01.md
andrews-2024-01.md
[... 946 more lines not kept]
```

```
schema_version: 3
id: peron-2015-02
datasets:
- archive: crcns
  id: ssc-1
  version: unversioned
  doi: 10.6080/K000001D
  relation: primary
- archive: crcns
  id: ssc-2
  version: unversioned
  doi: 10.6080/K0TB14TN
  relation: primary
paper: doi:10.1016/j.neuron.2015.03.027
date: 2026-12-28
entry: peron-2015
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
[... 405 more lines not kept]
```

```
# 001754 again, on the fixed draft (2026-10-15)

The first repeat attempt, under the rules added for it (docs/agents/author-again.md).
The conversion was redone (`mcnaughton2000-to-nwb` at commit `7346882`) and
the draft re-uploaded on 2026-10-14, and the attempt pins `draft`. Three
claims reproduced, one not reproduced and three blocked, against two, two
and three before; both rounds agreed with every outcome and nothing was
proposed, so there was no third round.

The one change of outcome, `fd4-abnormal-selectivity` from not reproduced to
reproduced (one-sided p 0.024 against 0.055), comes from the data, not the
analysis: the draft drops every copy of each group of identical rate maps,
which removes three near-empty Rat2 maps the first attempt counted, and a
notebook cell runs the same test on the earlier maps to show it. Dropping
every copy instead of keeping one also removed six maps from the dandiset.
`flight-spatial-code` stays not reproduced (Rat1 10 of 25 significant on
flight day 9, Rat2 2 of 28); the rounds added tests of the shuffle null on
real spike trains cut off from position, which give fewer false positives
than the 0.05 the test assumes, and the record now calls a low fraction weak
evidence against a spatial code, since the test's power is unmeasured.
[... 137 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +28000 attempts/peron-2015-02.yaml | head -c 28000
```

```
he folds of the claim's
    own seed.
  - The measured values are over all ROIs, where the claim is on L2/3 excitatory neurons. ROIs with a red nucleus
    (index above 3, 64 to 74% of the neurons of a mouse) stand for these and are shown beside them. With all frames
    they give 46% for touch from day 1, below the 51% needed, so they would not lead to the same outcome.
  assumed: true
- claim: fig7-touch-declines-surround
  outcome: blocked
  blocked_by: metadata_insufficient
  notes: The comparison is between the principal and surround columns for given layers and classes, and the files
    give none of these.
- claim: fig7-whisking-uniform
  outcome: blocked
  blocked_by: metadata_insufficient
  notes: The comparison is between the principal and surround columns for given layers and classes, and the files
    give none of these.
- claim: fig3d-touch-uniform-l5-gaba
  outcome: blocked
  blocked_by: metadata_insufficient
  notes: The comparison is between the principal and surround columns for given layers and classes, and the files
[... 447 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +56000 attempts/peron-2015-02.yaml | head -c 29000
```

```
.8. The 55.0 comes from
      a variant the claims file does not list. All values exceed 20 degrees.
    response: The share of trials with extreme angles and the values without an171923_2012_06_16 are now shown.
  - claim: fig6d-psychometric-improves
    agrees: true
    outcome: reproduced
    reason: Response trials give 51.8% on day 2 and 67.2% on the final two days.
    response: No change.
  - claim: fig6b-touch-fraction-stable
    agrees: false
    outcome: reproduced
    reason: Reproduced, borderline. Means 0.099, 0.102, 0.097; p = 0.529 and 0.834. The first mean is 0.0988 against
      a lower bound of 0.10, so it passes only at the paper's two decimals.
    response: Kept as partially reproduced. The criterion gives the bound as 0.10 and names no rounding, and the
      first mean is below it. The other seeds on all neurons were started and did not finish.
  - claim: fig6b-whisking-fraction-early
    agrees: true
    outcome: reproduced
    reason: Means 0.141, 0.197, 0.206; p = 0.009 and 0.529.
    response: No change of outcome. The other four seeds on all neurons, which the verifier asked for, were started
[... 581 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +85000 attempts/peron-2015-02.yaml; sed -n 1430,1465p targets/crcns.json; sed -n 3492,3525p targets/crcns.json; grep -n "| Reproduced\|| Not\|| Dataset\|| Dandiset" README.md; grep -rn "crcns.*catalystneuro\|catalystneuro.*crcns" targets README.md docs/*.md | cut -c1-300 | head; cat summaries/README.md summaries/peron-2015-01.md
```

```
.
  - finding: 3
    status: still_present
    now: 4
    note: Finding 4 reports that no ROI has a layer, cell class or barrel column. It adds that the NWB files of
      ssc-2, which peron-2015-01 did not read, give a depth per plane, on a grid they call a place-holder.
  - finding: 4
    status: still_present
    now: 20
    note: Not reported as a finding by peron-2015-02, which counts the single-plane recordings in its table-s1-roi-counts
      notes. In earlier_findings.ipynb (finding-earlier-4) the recording of an197522_2013_03_08 is unchanged at
      29.4 Hz, ssc-2 has 15 of them in four mice, and 95 of 601 recordings at 7 Hz have ROIs on one or two planes
      only.
  - finding: 5
    status: still_present
    now: 21
    note: Not reported by peron-2015-02. In earlier_findings.ipynb (finding-earlier-5) all 137 files use eventSeriesArrayHash,
      the misspelt file name is there, and the PDF of the ssc-1 description still has the placeholder citation,
      while its Word file and the description of ssc-2 cite the paper.
  - finding: 6
[... 223 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/peron-2015; cat author-report.md claims-report.md claims-check-report.md author-revise-?-report.md reconcile-report.md
```

```
I finished the repeat attempt on `peron-2015`: 16 of the 51 claims were tested and 35 are blocked. Of the 16, 9 reproduced, 4 partially reproduced and 3 did not. The entry's checks pass with 0 errors and the handover is written. I came across no earlier attempt's results, and I did not verify my own work.

**The executed copies need care.** After the final run I corrected the text of five markdown cells and copied that text into the executed notebooks. The code cells are identical and the outputs untouched. The run stamp no longer matches, so the next `run` will execute everything again (about 72 minutes).

## 1. Outcomes

| Claim | Outcome | Main numbers |
|---|---|---|
| table-s1-roi-counts | reproduced | 108,374 ROIs; exact in all 8 mice |
| results-trials-per-session | reproduced | 300 ± 86 (paper 245 ± 71) |
| results-imaging-sampling | reproduced | 31.9 trials per visit, 4.1 sessions, 125 trials per neuron |
| fig6d-psychometric-improves | reproduced | 51.8% to 67.2% |
| fig1g-early-stereotypy | reproduced (assumed) | stereotypy at its final level by day 4; d-prime not within 13 days |
| fig6b-whisking-fraction-early | reproduced (assumed, seed-sensitive) | 0.14, 0.20, 0.21; p = 0.009 |
| fig6efg-rfit-vectors-stabilize | reproduced (assumed) | touch r 0.17 to 0.24; whisking 0.39 to 0.49 |
| fig8b-direction-tuned | reproduced (assumed) | 64% tuned, 48% prefer protraction |
| figs3d-neuropil-correction | reproduced (assumed) | touch fraction 0.18 without correction, 0.03 to 0.05 with it |
| table-s1-learning-mice | partially | neuron counts exact; sessions 10, 13, 14, 17 against 7, 10, 13, 17 |
| fig6b-touch-fraction-stable | partially (assumed, seed-sensitive) | constant, but the first mean is 0.099 and the limit is 0.10 |
| fig6d-neurometric-flat | partially (assumed, seed-sensitive) | 72.5, 73.5, 72.98%; the last needed 73% |
[... 284 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/peron-2015; cat verifier-1-report.md verifier-2-report.md
```

```
/bin/bash: line 1: cd: transcripts/peron-2015: No such file or directory
**Verifier report, round 1: Peron et al. 2015 on CRCNS ssc-1 and ssc-2**

M, L and N are the main, learning and neuropil notebooks; `[n]` is the cell index. The claims file has 51 claims. The notebooks test 16 and treat 35 as blocked. `docs/protocol.md` and `docs/archives/` were not among my materials, so I applied the claims file's criteria directly.

## A. Outcomes

**Claims the notebooks test**

| Claim | My outcome | Reason |
|---|---|---|
| table-s1-roi-counts | reproduced | M[15]: all 8 mice match Table S1 exactly (total 108,374), and the spared whiskers match. |
| table-s1-learning-mice | partially_reproduced | M[17]: neuron counts are exact (6,378). Session counts are 10, 13, 14, 17 against 7, 10, 13, 17, so three of four match. The 13 includes a session without imaging; counting imaged sessions only (10, 12, 14, 17), two match. |
| results-trials-per-session | reproduced | M[19]: 300.0 pooled and 303.3 over mice, inside 245 ± 71. |
| results-imaging-sampling | reproduced | M[21]: 31.9 trials per visit, 4.12 sessions and 124.8 trials per neuron, all within tolerance. |
| discussion-neurons-per-subvolume | not_reproduced | M[23]: 815 or 740 against 1,200 ± 120. A somatic-only count could only be lower. |
| fig1e-days-to-criterion | not_reproduced | M[25]: 17.3 to 19.5 days under the four readings, against 11 ± 4. Only 4 of 8 mice have training records. |
| fig1g-early-stereotypy | reproduced | M[29]: both measures hold for both windows. In the sample-epoch window, (a) holds only for the mean and fails in each of the three mice. |
| results-whisking-amplitude | not_reproduced | M[31]: 73.9, 36.9 and 31.3 degrees under readings a, b and c, all outside 42.2 to 68.8. The 55.0 comes from a variant the claims file does not list. All values exceed 20 degrees. |
| fig6d-psychometric-improves | reproduced | M[27]: response trials give 51.8% on day 2 and 67.2% on the final two days. |
[... 239 more lines not kept]
```

**Agent calls Bash**

```bash
cat transcripts/peron-2015/verifier-3-report.md docs/pilot-notes/peron-2015-01.md; head -60 docs/pilot-notes/pasquereau-2013-02.md
```

```
Exit code 1
cat: transcripts/peron-2015/verifier-3-report.md: No such file or directory
cat: docs/pilot-notes/peron-2015-01.md: No such file or directory
head: cannot open 'docs/pilot-notes/pasquereau-2013-02.md' for reading: No such file or directory
```

**Agent calls Bash**

```bash
head -c 25000 claims/peron-2015.yaml
```

```
Exit code 1
head: cannot open 'claims/peron-2015.yaml' for reading: No such file or directory
```

**Agent calls Bash**

```bash
grep -nE "^- id:|^  - id:|figure:|statement:|location:" claims/peron-2015.yaml | cut -c1-260; ls entries/peron-2015; cat docs/pilot-notes/adams-2017-01.md
```

```
Exit code 1
grep: claims/peron-2015.yaml: No such file or directory
ls: cannot access 'entries/peron-2015': No such file or directory
cat: docs/pilot-notes/adams-2017-01.md: No such file or directory
```

**Agent calls Bash**

```bash
cd  && cat transcripts/peron-2015/verifier-3-report.md docs/pilot-notes/peron-2015-01.md; head -60 docs/pilot-notes/pasquereau-2013-02.md
```

```
**Verifier report, round 3: Peron et al. 2015 on CRCNS ssc-1 and ssc-2**

D and L are the detector and learning notebooks; `[n]` is the cell index. The attempt record contains one `proposed` entry, on fig6h-days-different, and I reviewed only that. `docs/protocol.md` was not among my materials. I read code and stored outputs and re-ran nothing.

| Claim id | Proposed outcome | Agree? | My outcome if different | Reason |
|---|---|---|---|---|
| fig6h-days-different | reproduced (verified outcome: not_reproduced) | **Yes, with weak support** | – | The criterion asks for one reading in which all four values are within tolerance and both fall. Fitting all imaged frames, on all neurons, does this (D[10]): touch 61% to 10%, whisking 50% to 20%. The claims file lists both choices. It holds under all five split seeds. |

## 1. Do the numbers derive from the data?

Yes.
- **Computation:** D[1] fits the model to each learning session. D[10] correlates the Rfit vectors between days and compares each later day with the 5th percentile of 25 split-half correlations of the reference day. The reference days are day 1 and f-5. This follows the paper and the criterion.
- **Consistent treatment:** the full-day fits and the half-day fits both use all frames.
- **Arithmetic:** the per-mouse values give the printed means.

| All frames, all neurons (D[10]) | Per mouse, day 1 | Mean | Per mouse, f-5 | Mean | Tolerance, day 1 / f-5 |
|---|---|---|---|---|---|
| Touch | 44, 46, 81, 73 | 61 | 40, 0, 0, 0 | 10 | 51 to 103 / up to 50 |
| Whisking | 0, 38, 69, 91 | 50 | 20, 60, 0, 0 | 20 | 17 to 103 / up to 69 |

[... 224 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 12000 claims/peron-2015.yaml; grep -nE "id:|figure|statement:" claims/peron-2015.yaml | cut -c1-300
```

```
# Claims for Peron, Freeman, Iyer, Guo & Svoboda (2015), "A Cellular Resolution Map of Barrel Cortex
# Activity during Tactile Behavior", Neuron 86:783-799, doi:10.1016/j.neuron.2015.03.027, tested on
# two datasets: CRCNS ssc-1 (folder crcns-ssc-1, doi:10.6080/K0TB14TN, the deposit the paper names)
# and CRCNS ssc-2 (folder crcns-ssc-2, its extension).
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-28,
# protocol as stated in docs/protocol.md (Reader). It updates the file of 2026-12-08 (first written
# 2026-11-09), keeping ids where the finding is the same. What changed is listed at the end of this
# comment.
#
# Text read. The version of record with its Supplemental Information, as supplied under paper/
# (10.1016-j.neuron.2015.03.027.txt, PyMuPDF text of the journal PDF followed by the supplement):
# Summary, Results, Discussion, Experimental Procedures, figure legends, and the supplement (legends
# of Figures S1 to S7, Table S1, Supplemental Experimental Procedures). The main figures and Figures S3
# to S7 were viewed on the PDF pages in this run, for the first time. Numbers taken from a figure alone
# (Figures 6F, 8E, 8H to 8K) are not in the extracted text, so tools/claims_check.py cannot find the
# p-values 0.003 (Figure 8E) and 0.358 (Figure 8I); both were confirmed by reading the figure. The data
# descriptors of both datasets (paper/ssc-1.data-description.txt, version 0.8;
# paper/ssc-2.data-description.txt, version 0.51) are for what the datasets are meant to hold, and no
# claim comes from them.
#
[... 233 more lines not kept]
```

**Agent calls Bash**

```bash
cat docs/pilot-notes/adams-2017-01.md docs/pilot-notes/agarwal-2018-01.md; grep -n "eproduced" README.md | head; ls entries/peron-2015; git status --short; cat questions/peron-2015.yaml
```

```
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
ensemble of eight scikit-learn classifiers, and reports 100% sensitivity,
[... 214 more lines not kept]
```

**Agent calls Bash**

```bash
cat > docs/pilot-notes/peron-2015-02.md <<'EOF'
# peron-2015, Peron et al. 2015, second attempt

Ten claims reproduced, three partially, four not reproduced and 33 blocked, 21
for insufficient metadata and 12 for missing data; `methods-event-detection`,
which uses recordings from another study, is also blocked, as methods
underspecified, and is left out of those counts. Nine outcomes rest on an
assumption and two are marked seed sensitive. The author worked without seeing
`peron-2015-01`, which read only the five sessions of ssc-1, had one claim
reproduced and one not, and blocked the rest; this attempt also read ssc-2, to
which the paper's DOI resolves and which holds all 137 sessions of the eight
mice. Twelve claims changed outcome, all blocked before, ten because of the
added data and two because neurons with a red nucleus were taken to stand for
L2/3 excitatory neurons. The first verification round agreed with 45 of the 51
outcomes; in reply `fig6h-days-different` and `figs7-direction-stable` became
not reproduced, and the other four were kept. The second agreed with all 51,
and a third reviewed one proposed change, `fig6h-days-different` to reproduced,
and agreed, with weak support. CRCNS does not version its datasets, so both are
recorded as unversioned. The paper, "A Cellular Resolution Map of Barrel Cortex
Activity during Tactile Behavior" (Neuron 86:783-799), images L1 to L3 of
barrel cortex in eight mice locating a pole with one spared whisker, and
reports how touch and whisking are represented across layers, cell classes and
barrel columns, how this changes during learning, and that touch neurons are
tuned to direction. The learning, behavior and sampling claims could be tested,
with direction tuning and the neuropil correction; the comparisons between
layers, classes and columns could not, nor the claims on L4 axons, anesthetized
mice and pairs of L5 somata and dendrites. The ROI counts match Table S1
exactly in all eight mice (108,374). During learning the fraction of whisking
neurons rises (0.141, 0.197 and 0.206, first against final p = 0.009) under all
five seeds, and the Rfit vectors stabilize (mean r with later days 0.168 to
0.236 for touch, 0.392 to 0.486 for whisking). Two partial outcomes are near
misses: the touch fraction is constant (0.0987, 0.1017 and 0.0972), but its
first mean is below the 0.10 allowed, which the four other seeds meet, and
ensemble discrimination is flat (72.45%, 73.47% and 72.98%), but its final mean
is 0.02 below the 73% needed, and permuted labels already give 66.4 to 69.0%.
The third, `table-s1-learning-mice`, has exact neuron counts but one session
count of 14 where the paper has 7. `fig6h-days-different` holds when all imaged
frames are fitted (touch 61% to 10%, whisking 50% to 20%), a reading tried after
the main one had failed; with the frames that have whisker video, touch from
day 1 is 41%, below the 51% needed. Direction tuning reproduces weakly, as 64%
of touch neurons with a red nucleus have |DI| above 0.5 but so do 86% of those
that are not touch. Not reproduced are the days to criterion (18.25 against 11
± 4, in the four mice with training records), the neurons per subvolume (815
against about 1,200, where Table S1 itself gives 847), the whisking amplitude
(73.9, 36.9 or 31.3 degrees by reading against 55.5 ± 13.3) and the stability of
direction tuning, where one neuron passes the cutoff against 118 in the paper;
the last may be a failure of the attempt, as the calcium events are not in the
files and the detector was rebuilt without the paper's settings. Round 1 also
found that the red channel and the NWB files had been missed and that the
decoder had no chance level, and round 2 asked for the other seeds, the effect
of the detector and the learning claims on neurons with a red nucleus, all
added after it. The author's final run took 72 minutes. The full re-runs of the
first two revisions did not finish, the first stopping at an 81-minute cap
after about 2.5 hours had gone to a hung test script and a wrong thread
setting; after round 3 all six notebooks were run in five parts and passed, the
learning notebook in 58 minutes against the 60-minute limit.

In three sessions of ssc-2 the imaging or the behavior is paired with the wrong
trials (critical). an198503_2013_03_21 carries the trial table of the day
before, identical in all 348 trials, and was left out of the behavioral claims.
In an194672_2013_01_31 the imaging trials before 163 are labelled one too high,
and moving them by one trial raises the share of whisking neurons from 7% to
13%, over a fixed third of the neurons. In an171923_2012_06_04 they are one too
high in the whole session, on weaker correlations; this finding came from a
point of round 2, and no verifier reviewed it as written. No ROI has a layer,
cell class or barrel column, and the depth in the NWB files is on a grid they
call a place-holder, so 19 claims cannot be tested and two more depend on them
(major). The MATLAB files hold dF/F only, without the raw fluorescence and
calcium events that the descriptions announce, or neuropil signals (major). The
L4 axon mice, the anesthetized mice, the pairs of L5 somata and dendrites and
the high-resolution stacks are in neither dataset (major). All 137 files give
the genotype Emx1-Cre x LSL-H2B-mCherry, where Table S1 gives no marker for
an171923 and a GABAergic one for an194181; 78% of the ROIs of an194181 have a
red nucleus, which fits the files (major). Whisker labels are wrong or
contradictory in four sessions of an198503 (major), and the whisker angle holds
tracking errors that the descriptions do not mention, with a step over 30
degrees that returns within 50 ms in 2,277 of 41,606 trials (major). The minor
findings are that 79 of 601 three-plane recordings list a plane of another
subvolume, that curvature change is not zero outside touches, that one learning
session has no imaging and two hold only part of the ROIs, that
an171923_2012_06_16 looks like a session after all whiskers were trimmed but is
not labelled so, that 15 recordings are an undescribed single plane at 29.4 Hz,
that the event series structure and one file are misnamed, and that the DOI the
paper gives is that of ssc-2, not ssc-1. Of the nine findings of
`peron-2015-01`, eight are still present; the ninth, on the clock of an197522 on
2013-03-10, was checked and is not a problem of the data. In the paper, the
Discussion's 1,200 neurons at a time disagrees with Table S1. The questions to
the paper's authors are on the penalty, tents and frames of the encoding model,
the settings of the event detector, the decoder's input, how d-prime and
whisking amplitude were computed, and which neurons, splits, fit and baseline
were used for Figures 6F to 6H and 8B and the neuropil correction. One question
went to a reader in `questions/peron-2015.yaml`, on which dataset the claims on
the anesthetized and L5 mice belong to, as the claims file gives the DOI of
ssc-2 to ssc-1.

The author's points on the protocol: two Discussion claims depend on a blocked
claim but could be computed over all ROIs, and were blocked with the numbers
shown; it does not say how to treat a mean that misses tolerance by 0.001 or
0.02, and the limits were applied literally; it does not say whether five seeds
may be run on a subset when an analysis is slow; it is unclear when
`seed_sensitive` applies if a smaller sample, not the seed, may cause the
change; some criteria define no partial outcome, or one that does not fit, and
the general definition was used; nothing says whether to repair a misalignment
in the data, which was repaired with both versions shown; the claims file gives
the paper's DOI to ssc-1 where DataCite registers it to ssc-2, and the DataCite
DOIs were recorded; and any edit after a long run, even to prose, makes the run
stale.
EOF
cat > summaries/peron-2015-02.md <<'EOF'
The paper's central map of touch and whisking across layers, cell types and barrel columns could not be tested, because the data carry no labels for any of these. Its findings on learning largely held up: more neurons came to encode whisking, individual representations stabilized, and the share of touch neurons and the ensemble discrimination stayed flat, though both narrowly missed the paper's values. Touch neurons were tuned to whisker direction as reported, but this is weak support, since most other neurons passed the same test. Mice took about 18 days to learn the task against the paper's 11, possibly because only four of the eight have training records. Responses under anesthesia and in L4 axons could not be tested, as those mice are missing.
EOF
wc -w summaries/peron-2015-02.md docs/pilot-notes/peron-2015-02.md
grep -nE "—|\brather\b|\*\*" summaries/peron-2015-02.md docs/pilot-notes/peron-2015-02.md; git status --short docs summaries
grep -n -A22 "id: fig1e-days\|id: table-s1-learning\|id: fig6d-neuro" claims/peron-2015.yaml; grep -c "assumed: true" attempts/peron-2015-02.yaml
```

```
125 summaries/peron-2015-02.md
1334 docs/pilot-notes/peron-2015-02.md
1459 total
?? docs/pilot-notes/peron-2015-02.md
?? summaries/peron-2015-02.md
259:- id: fig1e-days-to-criterion
260-  statement: Mice reached criterion performance (d-prime > 1.5) after 11 ± 4 days of training (mean ±
261-    SD, n = 8 mice).
262-  source: Results, Imaging Large Neuronal Populations in Behaving Mice, paragraph 2; Figure 1E
263-  quote: Mice reached criterion level performance (d-prime > 1.5, or approximately 70% trials correct;
264-    Figure 1E) after 11 ± 4 days (mean ± SD; n = 8 mice) of training
265-  datasets:
266-  - crcns-ssc-1
267-  - crcns-ssc-2
268-  expected:
269-    quantity: training days to criterion
270-    value: 11
271-    tolerance: 4
272-    unit: days
273-  criterion: d-prime per training day. The paper does not define d-prime. It is read as the usual
[... 57 more lines not kept]
```

**Agent**

The notes are drafted and the word check found nothing banned. The summary runs to 125 words, so I'm trimming it under 120 and fixing one ambiguous clause in the notes.

**Agent calls Bash**

```bash
python - <<'EOF'
p='docs/pilot-notes/peron-2015-02.md'
s=open(p).read()
a="""first mean is below the 0.10 allowed, which the four other seeds meet, and
ensemble"""
assert a in s
s=s.replace(a,"""first mean is below the 0.10 allowed, though the criterion is met under the four
other seeds, and ensemble""")
open(p,'w').write(s)
EOF
cat > summaries/peron-2015-02.md <<'EOF'
The paper's central map of touch and whisking across layers, cell types and barrel columns could not be tested, because the data carry no labels for any of these. Its findings on learning largely held up: more neurons came to encode whisking, individual representations stabilized, and the share of touch neurons and ensemble discrimination stayed flat, though both narrowly missed the expected range. Touch neurons were tuned to direction as reported, but the support is weak, since most other neurons passed the same test. Mice took about 18 days to learn the task against the paper's 11, possibly because only four of the eight have training records. Responses under anesthesia and in L4 axons could not be tested, as those mice are missing.
EOF
wc -w summaries/peron-2015-02.md; cat docs/pilot-notes/peron-2015-02.md; git status --short docs summaries attempts claims entries
```

```
123 summaries/peron-2015-02.md
# peron-2015, Peron et al. 2015, second attempt

Ten claims reproduced, three partially, four not reproduced and 33 blocked, 21
for insufficient metadata and 12 for missing data; `methods-event-detection`,
which uses recordings from another study, is also blocked, as methods
underspecified, and is left out of those counts. Nine outcomes rest on an
assumption and two are marked seed sensitive. The author worked without seeing
`peron-2015-01`, which read only the five sessions of ssc-1, had one claim
reproduced and one not, and blocked the rest; this attempt also read ssc-2, to
which the paper's DOI resolves and which holds all 137 sessions of the eight
mice. Twelve claims changed outcome, all blocked before, ten because of the
added data and two because neurons with a red nucleus were taken to stand for
L2/3 excitatory neurons. The first verification round agreed with 45 of the 51
outcomes; in reply `fig6h-days-different` and `figs7-direction-stable` became
not reproduced, and the other four were kept. The second agreed with all 51,
and a third reviewed one proposed change, `fig6h-days-different` to reproduced,
and agreed, with weak support. CRCNS does not version its datasets, so both are
recorded as unversioned. The paper, "A Cellular Resolution Map of Barrel Cortex
Activity during Tactile Behavior" (Neuron 86:783-799), images L1 to L3 of
[... 89 more lines not kept]
```

**Agent**

The summary is still 123 words, so one more trim, plus a rewrap of the edited lines in the notes.

**Agent calls Bash**

```bash
python - <<'EOF'
import textwrap
p='docs/pilot-notes/peron-2015-02.md'
b=open(p).read().strip().split("\n\n")
b=[b[0]]+[textwrap.fill(" ".join(x.split()),79,break_long_words=False,break_on_hyphens=False) for x in b[1:]]
open(p,'w').write("\n\n".join(b)+"\n")
p='summaries/peron-2015-02.md'
s=open(p).read()
for a,c in [("because the data carry no labels for any of these","as the data label none of these"),("as reported, but the support is weak, since","as reported, but with weak support, since")]:
    assert a in s; s=s.replace(a,c)
open(p,'w').write(s)
EOF
wc -w summaries/peron-2015-02.md; cat summaries/peron-2015-02.md; head -45 docs/pilot-notes/peron-2015-02.md; grep -nE "—|\brather\b|\*\*" summaries/peron-2015-02.md docs/pilot-notes/peron-2015-02.md; git status --short docs summaries attempts claims entries
```

```
119 summaries/peron-2015-02.md
The paper's central map of touch and whisking across layers, cell types and barrel columns could not be tested, as the data label none of these. Its findings on learning largely held up: more neurons came to encode whisking, individual representations stabilized, and the share of touch neurons and ensemble discrimination stayed flat, though both narrowly missed the expected range. Touch neurons were tuned to direction as reported, but with weak support, since most other neurons passed the same test. Mice took about 18 days to learn the task against the paper's 11, possibly because only four of the eight have training records. Responses under anesthesia and in L4 axons could not be tested, as those mice are missing.
# peron-2015, Peron et al. 2015, second attempt

Ten claims reproduced, three partially, four not reproduced and 33 blocked, 21
for insufficient metadata and 12 for missing data; `methods-event-detection`,
which uses recordings from another study, is also blocked, as methods
underspecified, and is left out of those counts. Nine outcomes rest on an
assumption and two are marked seed sensitive. The author worked without seeing
`peron-2015-01`, which read only the five sessions of ssc-1, had one claim
reproduced and one not, and blocked the rest; this attempt also read ssc-2, to
which the paper's DOI resolves and which holds all 137 sessions of the eight
mice. Twelve claims changed outcome, all blocked before, ten because of the
added data and two because neurons with a red nucleus were taken to stand for
L2/3 excitatory neurons. The first verification round agreed with 45 of the 51
outcomes; in reply `fig6h-days-different` and `figs7-direction-stable` became
not reproduced, and the other four were kept. The second agreed with all 51,
and a third reviewed one proposed change, `fig6h-days-different` to reproduced,
and agreed, with weak support. CRCNS does not version its datasets, so both are
recorded as unversioned. The paper, 
[... 29 more lines not kept]
```

**Agent**

Both files are written, and nothing else was changed. These datasets have no entry in `targets/dandisets.json`. I used their entries in `targets/crcns.json`, where `catalystneuro` is empty, so the notes have no conversion sentence.

`docs/pilot-notes/peron-2015-02.md`:

# peron-2015, Peron et al. 2015, second attempt

Ten claims reproduced, three partially, four not reproduced and 33 blocked, 21 for insufficient metadata and 12 for missing data; `methods-event-detection`, which uses recordings from another study, is also blocked, as methods underspecified, and is left out of those counts. Nine outcomes rest on an assumption and two are marked seed sensitive. The author worked without seeing `peron-2015-01`, which read only the five sessions of ssc-1, had one claim reproduced and one not, and blocked the rest; this attempt also read ssc-2, to which the paper's DOI resolves and which holds all 137 sessions of the eight mice. Twelve claims changed outcome, all blocked before, ten because of the added data and two because neurons with a red nucleus were taken to stand for L2/3 excitatory neurons. The first verification round agreed with 45 of the 51 outcomes; in reply `fig6h-days-different` and `figs7-direction-stable` became not reproduced, and the other four were kept. The second agreed with all 51, and a third reviewed one proposed change, `fig6h-days-different` to reproduced, and agreed, with weak support. CRCNS does not version its datasets, so both are recorded as unversioned. The paper, "A Cellular Resolution Map of Barrel Cortex Activity during Tactile Behavior" (Neuron 86:783-799), images L1 to L3 of barrel cortex in eight mice locating a pole with one spared whisker, and reports how touch and whisking are represented across layers, cell classes and barrel columns, how this changes during learning, and that touch neurons are tuned to direction. The learning, behavior and sampling claims could be tested, with direction tuning and the neuropil correction; the comparisons between layers, classes and columns could not, nor the claims on L4 axons, anesthetized mice and pairs of L5 somata and dendrites. The ROI counts match Table S1 exactly in all eight mice (108,374). During learning the fraction of whisking neurons rises (0.141, 0.197 and 0.206, first against final p = 0.009) under all five seeds, and the Rfit vectors stabilize (mean r with later days 0.168 to 0.236 for touch, 0.392 to 0.486 for whisking). Two partial outcomes are near misses: the touch fraction is constant (0.0987, 0.1017 and 0.0972), but its first mean is below the 0.10 allowed, though the criterion is met under the four other seeds, and ensemble discrimination is flat (72.45%, 73.47% and 72.98%), but its final mean is 0.02 below the 73% needed, and permuted labels already give 66.4 to 69.0%. The third, `table-s1-learning-mice`, has exact neuron counts but one session count of 14 where the paper has 7. `fig6h-days-different` holds when all imaged frames are fitted (touch 61% to 10%, whisking 50% to 20%), a reading tried after the main one had failed; with the frames that have whisker video, touch from day 1 is 41%, below the 51% needed. Direction tuning reproduces weakly, as 64% of touch neurons with a red nucleus have |DI| above 0.5 but so do 86% of those that are not touch. Not reproduced are the days to criterion (18.25 against 11 ± 4, in the four mice with training records), the neurons per subvolume (815 against about 1,200, where Table S1 itself gives 847), the whisking amplitude (73.9, 36.9 or 31.3 degrees by reading against 55.5 ± 13.3) and the stability of direction tuning, where one neuron passes the cutoff against 118 in the paper; the last may be a failure of the attempt, as the calcium events are not in the files and the detector was rebuilt without the paper's settings. Round 1 also found that the red channel and the NWB files had been missed and that the decoder had no chance level, and round 2 asked for the other seeds, the effect of the detector and the learning claims on neurons with a red nucleus, all added after it. The author's final run took 72 minutes. The full re-runs of the first two revisions did not finish, the first stopping at an 81-minute cap after about 2.5 hours had gone to a hung test script and a wrong thread setting; after round 3 all six notebooks were run in five parts and passed, the learning notebook in 58 minutes against the 60-minute limit.

In three sessions of ssc-2 the imaging or the behavior is paired with the wrong trials (critical). an198503_2013_03_21 carries the trial table of the day before, identical in all 348 trials, and was left out of the behavioral claims. In an194672_2013_01_31 the imaging trials before 163 are labelled one too high, and moving them by one trial raises the share of whisking neurons from 7% to 13%, over a fixed third of the neurons. In an171923_2012_06_04 they are one too high in the whole session, on weaker correlations; this finding came from a point of round 2, and no verifier reviewed it as written. No ROI has a layer, cell class or barrel column, and the depth in the NWB files is on a grid they call a place-holder, so 19 claims cannot be tested and two more depend on them (major). The MATLAB files hold dF/F only, without the raw fluorescence and calcium events that the descriptions announce, or neuropil signals (major). The L4 axon mice, the anesthetized mice, the pairs of L5 somata and dendrites and the high-resolution stacks are in neither dataset (major). All 137 files give the genotype Emx1-Cre x LSL-H2B-mCherry, where Table S1 gives no marker for an171923 and a GABAergic one for an194181; 78% of the ROIs of an194181 have a red nucleus, which fits the files (major). Whisker labels are wrong or contradictory in four sessions of an198503 (major), and the whisker angle holds tracking errors that the descriptions do not mention, with a step over 30 degrees that returns within 50 ms in 2,277 of 41,606 trials (major). The minor findings are that 79 of 601 three-plane recordings list a plane of another subvolume, that curvature change is not zero outside touches, that one learning session has no imaging and two hold only part of the ROIs, that an171923_2012_06_16 looks like a session after all whiskers were trimmed but is not labelled so, that 15 recordings are an undescribed single plane at 29.4 Hz, that the event series structure and one file are misnamed, and that the DOI the paper gives is that of ssc-2, not ssc-1. Of the nine findings of `peron-2015-01`, eight are still present; the ninth, on the clock of an197522 on 2013-03-10, was checked and is not a problem of the data. In the paper, the Discussion's 1,200 neurons at a time disagrees with Table S1. The questions to the paper's authors are on the penalty, tents and frames of the encoding model, the settings of the event detector, the decoder's input, how d-prime and whisking amplitude were computed, and which neurons, splits, fit and baseline were used for Figures 6F to 6H and 8B and the neuropil correction. One question went to a reader in `questions/peron-2015.yaml`, on which dataset the claims on the anesthetized and L5 mice belong to, as the claims file gives the DOI of ssc-2 to ssc-1.

The author's points on the protocol: two Discussion claims depend on a blocked claim but could be computed over all ROIs, and were blocked with the numbers shown; it does not say how to treat a mean that misses tolerance by 0.001 or 0.02, and the limits were applied literally; it does not say whether five seeds may be run on a subset when an analysis is slow; it is unclear when `seed_sensitive` applies if a smaller sample, not the seed, may cause the change; some criteria define no partial outcome, or one that does not fit, and the general definition was used; nothing says whether to repair a misalignment in the data, which was repaired with both versions shown; the claims file gives the paper's DOI to ssc-1 where DataCite registers it to ssc-2, and the DataCite DOIs were recorded; and any edit after a long run, even to prose, makes the run stale.

`summaries/peron-2015-02.md`:

The paper's central map of touch and whisking across layers, cell types and barrel columns could not be tested, as the data label none of these. Its findings on learning largely held up: more neurons came to encode whisking, individual representations stabilized, and the share of touch neurons and ensemble discrimination stayed flat, though both narrowly missed the expected range. Touch neurons were tuned to direction as reported, but with weak support, since most other neurons passed the same test. Mice took about 18 days to learn the task against the paper's 11, possibly because only four of the eight have training records. Responses under anesthesia and in L4 axons could not be tested, as those mice are missing.

## End of run

20 turns, 2 minutes, $1.30 at API prices, result: success.
