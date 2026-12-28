# romero-2022 · claims · run 52131336144

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims | head -50; wc paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml; cat tools/claims_check.py
```

```
# Claims for Fouke, He, Loring & Naumann (2025) on dandiset 001453.
# Source: the accepted author manuscript in PubMed Central (PMC12218792), full text, read
# from its Results, figure legends and STAR Methods. The version of record is not open access.
#
# When these criteria were written, the author had seen the data check only: the file list,
# subject metadata, frame rates, units, trial structure and stimulus codes of every file, and
# the extent of positions. No claim's analysis had been run. The author had also read the
# outputs printed in the paper's own analysis notebook (Fig1-S1.ipynb, GitLab commit 33a5c29),
# which include per-stimulus median speeds and angular velocities and its statistics.
#
# The dandiset holds only the freely swimming tracking data of Figure 1 and Figure S1. Its
# stimulus codes 0 to 20 carry no names. The names come from the paper's code and from the
# stimulus software's protocol file (see stimulus-code-link), so the claims that need them
# use outside data and depend on that claim.
#
# Method choices fixed here, from the paper's Fig1-S1.ipynb where the Methods are silent: a
# trial is one stim_index; tracked frames only; positions smoothed with a Savitzky-Golay filter
# (21 frames, order 2); trials rejected when the absolute cumulative heading change exceeds
# 1000 degrees in the first 10 s or 2000 degrees in the first 35 s, or the mean speed exceeds
# 100 mm/s; measures taken from 3 s to 35 s after the first frame (the 3 s stationary phase is
[... 413 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 40,330p docs/protocol.md; ls -la paper claims | head -50; wc paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat schemas/claims.schema.json; head -c 24000 paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 65,400p schemas/claims.schema.json; ls -la paper; cat papers/datasets/romero-2022.yaml; ls claims | grep -i -E "romero|merken"
```

```
"additionalProperties": false,
        "required": [
          "id",
          "statement",
          "source"
        ],
        "properties": {
          "id": {
            "description": "Stable within the file, e.g. fig2b.",
            "type": "string",
            "pattern": "^[a-z0-9]+(-[a-z0-9]+)*$"
          },
          "statement": {
            "description": "The finding in one or two sentences, in words. Not a copy of the figure.",
            "type": "string",
            "minLength": 1
          },
          "source": {
            "description": "Where the paper shows it, precise enough to find without searching: a figure panel, e.g. 'Figure 2B', or a section and paragraph, e.g. 'Results, Place fields, paragraph 3'.",
            "type": "string"
[... 281 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 27000 paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +27001 paper/*.txt | head -c 27000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +54001 paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent**

The full text has the main text, Methods, tables and figure-supplement legends. I'll read the archive's title and description, but none of its files.

**Agent calls Bash**

```bash
curl -sS -m 30 'https://datadryad.org/api/v2/datasets/doi%3A10.5061%2Fdryad.ns1rn8pvr' | python3 -I -c "
import json,sys,re
d=json.load(sys.stdin)
for k in ('title','abstract','methods','usageNotes','versionNumber','publicationDate','lastModificationDate'): print(k,':',re.sub('<[^>]+>',' ',str(d.get(k))))"; grep -il "code" claims/*.yaml | head -3; grep -l "deposit.*code\|code.*deposit" claims/*.yaml | head -5; grep -n -i "github\|code" paper/*.txt | cut -c1-200
```

Result: the fetched text is not kept.

**Agent**

The analysis code is only inside the Dryad deposit, whose files I may not open. The criteria will therefore name those details as open and say that the code settles them.

**Agent calls Bash**

```bash
cat > claims/romero-2022.yaml <<'EOF'
# Claims for Romero, Merken, Janssen & Davare (2022), "Neural effects of continuous theta-burst
# stimulation in macaque parietal neurons", eLife, doi:10.7554/elife.65536.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-27, protocol as stated in docs/protocol.md.
#
# Text read: the version of record, full text (PubMed Central JATS XML, PMC9470151, flattened),
# with the Results, Methods, Tables 1 and 2, all legends and the legend of Figure 4 - figure
# supplement 1. That figure supplement is the only supplement the text cites. No PDF was
# supplied, so no figure image was seen. Whatever only a figure shows (which epochs carry
# asterisks, axis ranges) is not used here and is said to be unseen where it matters.
# The dataset's title and description on Dryad were read, and none of its files. The
# description says the files used to build the final graphs are there, and that the filtered
# continuous raw signal is not, for its size, and can be shared on demand.
#
# Code: the paper links to no repository. The Methods say only "code availability: DRYAD
# database", so the code, if any, is among the files of the dataset, which a reader may not
# open. It was NOT read. Details called open below are open in the text. Where the deposited
# code settles one of them, the code is the paper's own and comes next after the Methods, so
# the author follows it and cites it.
#
# Data the paper used. Two adult male rhesus monkeys (Y, 12 kg; A, 8 kg), single units in
# parietal area PFG of the right hemisphere, 90 sessions, 86 neurons with an excitatory response
# to single-pulse TMS (51 in Y, 35 in A). Passive fixation; an object is lit (light onset) after
# 500 ms of fixation. sTMS at 120% of resting motor threshold, at light onset, randomly
# interleaved with no-stimulation trials, for 20 min before cTBS and for 60 min or more after
# it. cTBS is 300 pulses in 20 s (50 Hz triplets every 200 ms) at 80% of threshold. 34 neurons
# were followed to 90 min and 15 to 2 hr. 18 neurons had responses to the object. Variables are
# spike times or rates per trial, trial type, time from cTBS and monkey.
#
# COMMON METHOD, used by the criteria that name it.
#  Alignment: trials aligned on the sTMS pulse at light onset; no-stimulation trials on the same
#    time bin (Methods, Data analysis, paragraph 1).
#  Baseline: mean rate in the 800 ms before TMS (same paragraph).
#  sTMS response: the net response, rate after sTMS minus baseline (same paragraph), in the first
#    40 ms after onset. The 40 ms is the only window the paper gives for the sTMS response
#    (Methods, Data analysis, paragraph 3, for the sTMS effect; Results, Effect of cTBS on
#    individual neurons, paragraph 3, "in the first 40 ms after TMS onset", for pre against post).
#  Epochs: six consecutive 10 min intervals after cTBS (Figure 5 legend). "10 min post-cTBS" is
#    minutes 0 to 10 (the Results call it "the first 10 min"), "20 min" is 10 to 20, and so on.
#    The pre-cTBS epoch is the 20 min recorded before cTBS (Methods; Figure 1C legend).
#  Test within one neuron: two-sided Wilcoxon rank sum test over trials, post epoch against pre,
#    p < 0.05 (Results, Population analysis, paragraph 1; Figure 5 legend).
#  Test across neurons: two-sided Wilcoxon rank sum test, post against pre (Results, Population
#    analysis; Figure 4 legend).
# OPEN DETAILS of the common method, with the readings the text allows.
#  O1 Test across neurons. (a) rank sum, as the Results and the Figure 4 legend say of these very
#    numbers; (b) signed rank, as Methods, Data analysis, paragraph 3 says. (a) is best supported
#    for the reported z values. The reported r equals z over the square root of twice the number
#    of neurons, which fits either.
#  O2 sTMS response. (a) net of baseline, as the Methods define it; (b) the rate in the window
#    without subtraction, as Figure 4 plots spike rates. (a) is best supported.
#  O3 Percent reduction. (a) from the ratio of the averages across neurons, as Figure 4 compares
#    average responses; (b) the mean across neurons of each neuron's percent change. (a) is best
#    supported.
#  O4 Trials for the baseline. (a) stimulation trials only, as in Figure 4 and "the spike rate
#    before sTMS"; (b) all trials. (a) is best supported.
#  O5 TMS artifact. The artifact lasts 8 to 12 ms (Methods) and was subtracted online. The text
#    does not say whether those first ms are left out of the 40 ms. (a) 0 to 40 ms as written;
#    (b) 12 to 40 ms as a variant. (a) is best supported.
#  O6 Number of comparisons for Bonferroni. (a) 6 epochs per neuron; (b) the 4 epochs of Table 1;
#    (c) 86 neurons. The paper does not say. (a) is best supported, as the Table 1 note speaks of
#    tests "calculated for 10' intervals" and there are six.
#  For a reported number, a match under any reading is a match. For a test, the outcome is the
#  one all readings give; if they differ the best supported one is adopted as an assumption.
#
# Tolerances are 10% of the reported value unless a claim says otherwise. The sign of z depends
# on the order of the two samples and is not consistent in the paper, so z is compared by size.
# Some reported z and p pairs do not agree with each other; each is noted at its claim.
schema_version: 2
paper: doi:10.7554/elife.65536
claims:
- id: stms-responsive-neurons
  statement: Of the neurons recorded in PFG, 86 (51 in monkey Y, 35 in monkey A) increased their
    firing rate significantly in response to single-pulse TMS and were recorded before and after
    cTBS.
  source: Results, paragraph 1
  quote: a total of 86 neurons (51 neurons in monkey Y; 35 in monkey A) showed a significant increase
    in their firing rate in response to sTMS, and were further recorded before and after cTBS during
    passive fixation
  expected:
  - quantity: neurons with a significant excitatory sTMS response
    value: 86
    tolerance: 8.6
    unit: neurons
  - quantity: of these, in monkey Y
    value: 51
    tolerance: 5.1
    unit: neurons
  - quantity: of these, in monkey A
    value: 35
    tolerance: 3.5
    unit: neurons
  criterion: For each neuron, pre-cTBS rates in the first 40 ms after light onset in stimulation
    against no-stimulation trials, two-sided Wilcoxon rank sum test (Methods, Data analysis,
    paragraph 3), with a higher rate in stimulation trials. The threshold for this selection is
    not stated; p < 0.05, the level the paper uses for its other tests on single neurons, is
    taken. Reproduced when the three counts are within tolerance. If the dataset holds only the
    selected neurons, the count of neurons that pass the test is still what is judged, and the
    notes say that the selection itself could not be tested.
- id: fig2a-immediate-reduction-recovery
  statement: In a first example neuron cTBS reduced the sTMS-evoked response at once, so that
    stimulation and no-stimulation trials no longer differed in the first 10 min; the response
    then recovered gradually and returned to its pre-cTBS level at 60 min.
  source: Results, Effect of cTBS on individual neurons, paragraph 2; Figure 2A
  quote: Thus, cTBS caused a marked and immediate reduction in excitability in this parietal example
    neuron, which recovered over the course of 1 hr.
  statistics:
  - about: sTMS-evoked response, pre against first 10 min post-cTBS
    test: Wilcoxon test
    statistic: z = 3.88, r = 0.60
    p: 0.000106
  - about: stimulation against no-stimulation trials, 10 min post-cTBS
    test: Wilcoxon test
    statistic: z = 1.81, r = 0.17
    p: 0.07
  - about: stimulation against no-stimulation trials, 20 min post-cTBS
    test: Wilcoxon test
    statistic: z = 4.99, r = 0.46
    p: 6.01e-07
  - about: stimulation against no-stimulation trials, 30 min post-cTBS
    test: Wilcoxon test
    statistic: z = 6.58, r = 0.60
    p: 4.57e-11
  - about: stimulation against no-stimulation trials, 40 min post-cTBS
    test: Wilcoxon test
    statistic: z = 5.27, r = 0.48
    p: 1.35e-07
  - about: stimulation against no-stimulation trials, 50 min post-cTBS
    test: Wilcoxon test
    statistic: z = 4.74, r = 0.43
    p: 2.17e-06
  - about: sTMS-evoked response, pre against 60 min post-cTBS
    test: Wilcoxon test
    statistic: z = 1.63, r = 0.26
    p: 0.103
  criterion: The common method within one neuron (opening comment), with stimulation against
    no-stimulation trials compared in the first 40 ms (Methods, Data analysis, paragraph 3).
    Reproduced when the neuron of Figure 2A shows (i) a response significantly lower than pre at
    10 min, (ii) no significant difference between trial types at 10 min, (iii) a significant
    difference at 20, 30, 40 and 50 min, and (iv) no significant difference from pre at 60 min,
    all at p < 0.05. Partially reproduced when (i) and (iv) hold and one of the others fails.
    The text gives no identifier for the neuron. If the dataset does not mark it, it is looked for
    as the neuron whose seven z values are nearest those reported, and the notes say that it was
    identified by the values under test. Readings O2 and O5 are run.
- id: fig2b-delayed-reduction-hyperexcitability
  statement: A second example neuron was unaffected in the first 10 min after cTBS, lost its sTMS
    response at 20 and 30 min while it kept its visual response, was hyperexcitable at 40 and
    50 min, and returned to its pre-cTBS level at 60 min.
  source: Results, Effect of cTBS on individual neurons, paragraph 3; Figure 2B
  quote: Only in the 20 and 30 min intervals after cTBS, this neuron’s excitability dropped
    considerably ... Surprisingly, in the 40 and 50 min intervals, the excitability of this neuron
    temporarily increased significantly ... Only in the 60 min interval did the neuron return to its
    pre-cTBS excitability level
  statistics:
  - about: sTMS-evoked response, pre against first 10 min post-cTBS
    statistic: z = -0.61, r = -0.10
    p: 0.548
  - about: stimulation against no-stimulation trials, 20 min post-cTBS
    statistic: z = -0.84, r = -0.07
    p: 0.399
  - about: stimulation against no-stimulation trials, 30 min post-cTBS
    statistic: z = -0.20, r = -0.02
    p: 0.839
  - about: visual response, baseline against post-light activity in no-stimulation trials
    statistic: z = -4.72, r = -0.32
    p: 2.32e-06
  - about: sTMS-evoked response, pre against 40 min post-cTBS
    statistic: z = -2.24, r = -0.355
    p: 0.025
  - about: sTMS-evoked response, pre against 50 min post-cTBS
    statistic: z = -2.68, r = -0.42
    p: 0.007
  - about: sTMS-evoked response, pre against 60 min post-cTBS
    statistic: z = -2.61, r = -0.41
    p: 0.08
  criterion: The common method within one neuron (opening comment), first 40 ms after TMS onset.
    Reproduced when the neuron of Figure 2B shows no significant change from pre at 10 min, no
    significant difference between stimulation and no-stimulation trials at 20 and at 30 min, a
    response significantly higher than pre at 40 and at 50 min, and no significant difference from
    pre at 60 min, all at p < 0.05. Partially reproduced when all hold but the last. The reported
    values at 60 min do not agree (z = -2.61 corresponds to a two-sided p of about 0.009, not
    0.08), so whether the paper's own test shows a return to the pre-cTBS level is unclear and is
    reported on its own. The window and epochs for the visual response are not stated, so it is
    reported and not judged; the readings are the 0 to 80 ms and 100 to 500 ms intervals of the
    Methods, at 20 and 30 min. The neuron is identified as for fig2a-immediate-reduction-recovery.
- id: fig3a-growing-reduction-no-recovery
  statement: In a third example neuron the sTMS response was reduced at once after cTBS and the
    reduction grew over the hour without recovery, with a 91% drop in baseline activity at 40 min.
  source: Results, Effect of cTBS on individual neurons, paragraph 3; Figure 3A
  quote: The strong burst of activity evoked by sTMS was immediately reduced after cTBS ... However,
    this reduction in excitability grew markedly over time and reached its peak only after 50 min ...
    we also observed a significant reduction in the baseline activity in this neuron (by 91%
  statistics:
  - about: sTMS-evoked response, pre against first 10 min post-cTBS
    statistic: z = 3.64, r = 0.68
    p: 0.0002741
  - about: baseline activity, pre against 40 min post-cTBS
    statistic: z = 3.64, r = 0.65
    p: 0.00001251
  expected:
  - quantity: reduction of baseline activity at 40 min post-cTBS
    value: 91
    tolerance: 9.1
    unit: percent
  criterion: The common method within one neuron (opening comment). Reproduced when the neuron of
    Figure 3 has an sTMS response significantly below pre at 10 min and at 60 min (p < 0.05), a
    lower mean response at 50 and at 60 min than at 10 min, and a baseline at 40 min significantly
    below pre with a reduction within tolerance. Partially reproduced when the changes of the sTMS
    response hold and the baseline reduction is significant but out of tolerance. The z and p
    reported for the baseline do not agree (z = 3.64 is the value given for the sTMS response, and
    p = 1.251e-05 corresponds to z of about 4.4), so that z is not a target. Readings O4 and O5
    are run. The neuron is identified as for fig2a-immediate-reduction-recovery.
- id: fig3b-waveform-stable
  statement: The spike waveform of the third example neuron was virtually identical before and
    60 min after cTBS although its rate had fallen to barely 4 spikes/s, so the unit was not lost.
  source: Results, Effect of cTBS on individual neurons, paragraph 3; Figure 3B
  quote: The firing rate of this neuron in the 60 min post-cTBS interval was reduced to barely 4
    spikes/s, but the spike waveform was virtually identical compared to the pre-cTBS epoch
  expected:
  - quantity: firing rate of the neuron at 60 min post-cTBS
    value: 4
    tolerance: 0.4
    unit: spikes/s
  criterion: The paper judges waveforms by eye, on overlaid spikes from six consecutive trials
    before and 60 min after cTBS (Figure 3B legend; Methods, Data analysis, paragraph 3), and
    gives no measure of similarity. The same overlay is made from the raw signal. Reproduced when
    the rate is within tolerance and the overlaid waveforms have the same shape and polarity, with
    the mean post-cTBS waveform inside the range of the single pre-cTBS spikes, the plainest form
    of the visual comparison and an assumption. Whether the 4 spikes/s is the baseline, the rate
    after sTMS or the whole trial is not stated; all three are readings. The archive's description
    says the continuous raw signal was not deposited.
- id: table1-stms-effect-grows
  statement: The share of neurons whose sTMS response changed significantly grew from 43% in the
    first 10 min after cTBS (39% in monkey Y, 49% in monkey A) to 53% at 20 min, 86% at 40 min and
    99% (85 of 86) at 60 min.
  source: Results, Population analysis, paragraph 1; Table 1, row sTMS effect
  quote: almost half of the PFG neurons (43%; 39% in monkey Y and 49% in monkey A) showed a
    significant (two-sided Wilcoxon rank sum test p<0.05) change in their sTMS response ... the
    proportion of neurons in which cTBS affected the sTMS response gradually increased over time,
    such that in the 60 min post-cTBS interval, virtually all neurons (85/86) were significantly
    affected by cTBS
  depends_on:
  - stms-responsive-neurons
  expected:
  - quantity: neurons with a changed sTMS response, 10 min post-cTBS
    value: 43
    tolerance: 4.3
    unit: percent
  - quantity: the same in monkey Y, 10 min
    value: 39
    tolerance: 3.9
    unit: percent
  - quantity: the same in monkey A, 10 min
    value: 49
    tolerance: 4.9
    unit: percent
  - quantity: neurons with a changed sTMS response, 20 min post-cTBS
    value: 53
    tolerance: 5.3
    unit: percent
  - quantity: neurons with a changed sTMS response, 40 min post-cTBS
    value: 86
    tolerance: 8.6
    unit: percent
  - quantity: neurons with a changed sTMS response, 60 min post-cTBS
    value: 99
    tolerance: 9.9
    unit: percent
  criterion: The common method within one neuron (opening comment), uncorrected p < 0.05, change in
    either direction, over the 86 neurons. Reproduced when the four pooled percentages are within
    tolerance under one combination of readings O2 and O5 and rise from 10 to 60 min. Partially
    reproduced when they rise and at least two are within tolerance. A signed rank test, which the
    Methods name for the effect of cTBS, needs paired trials and is not a reading for a single
    neuron. The percentages per monkey are reported beside the counts of Table 1.
- id: table1-stms-effect-bonferroni
  statement: With Bonferroni correction the share of neurons with a changed sTMS response still grew,
    from 24% at 10 min to 33% at 20 min, 57% at 40 min and 62% at 60 min.
  source: Results, Population analysis, paragraph 1; Table 1, row sTMS effect, second entries
  quote: with Bonferroni correction, the proportions of affected neurons grew from 24% at 10 min
    post-cTBS to 62% at 60 min post-cTBS
  depends_on:
  - stms-responsive-neurons
  expected:
  - quantity: neurons with a changed sTMS response, Bonferroni, 10 min post-cTBS
    value: 24
    tolerance: 2.4
    unit: percent
  - quantity: neurons with a changed sTMS response, Bonferroni, 20 min post-cTBS
    value: 33
    tolerance: 3.3
    unit: percent
  - quantity: neurons with a changed sTMS response, Bonferroni, 40 min post-cTBS
    value: 57
    tolerance: 5.7
    unit: percent
  - quantity: neurons with a changed sTMS response, Bonferroni, 60 min post-cTBS
    value: 62
    tolerance: 6.2
    unit: percent
  criterion: As table1-stms-effect-grows, with the threshold 0.05 divided by the number of
    comparisons. That number is open (O6), with the readings 6, 4 and 86. Reproduced when the four
    percentages are within tolerance under one reading and rise from 10 to 60 min. Partially
    reproduced when they rise under all readings and at least two are within tolerance under one.
- id: table1-baseline-effect-grows
  statement: The share of neurons whose baseline activity changed significantly grew from 34% in the
    first 10 min after cTBS to 50% at 20 min, 77% at 40 min and 93% at 60 min.
  source: Results, Population analysis, paragraph 1; Table 1, row Baseline effect
  quote: cTBS induced an immediate and significant change in the baseline activity (i.e., the spike
    rate before sTMS) in about one third of the neurons (34%, two-sided Wilcoxon rank sum test
    p<0.05), which reached its maximum 1 hr post-cTBS (93% of the neurons
  depends_on:
  - stms-responsive-neurons
  expected:
  - quantity: neurons with a changed baseline, 10 min post-cTBS
    value: 34
    tolerance: 3.4
    unit: percent
  - quantity: neurons with a changed baseline, 20 min post-cTBS
    value: 50
    tolerance: 5.0
    unit: percent
  - quantity: neurons with a changed baseline, 40 min post-cTBS
    value: 77
    tolerance: 7.7
    unit: percent
  - quantity: neurons with a changed baseline, 60 min post-cTBS
    value: 93
    tolerance: 9.3
    unit: percent
  criterion: The common method within one neuron (opening comment) applied to the baseline (800 ms
    before TMS), uncorrected p < 0.05, change in either direction. Reproduced when the four
    percentages are within tolerance under one reading of O4 and the largest is at 60 min.
    Partially reproduced when the largest is at 60 min and at least two are within tolerance. The
    Bonferroni values of Table 1 (22, 33, 44 and 50%) are shown as a variant under the readings
    of O6.
- id: combined-stms-baseline-effect
  statement: The share of neurons with an effect on both the sTMS response and the baseline rose from
    21% in the first 10 min to 83% one hour after cTBS.
  source: Results, Population analysis, paragraph 1
  quote: Overall, 21% of the neurons showed an effect both in the sTMS response and the baseline
    activity in the first 10 min post-cTBS, compared to 83% of the neurons showing a combined effect
    1 hr post-cTBS.
  depends_on:
  - table1-stms-effect-grows
  - table1-baseline-effect-grows
  expected:
  - quantity: neurons with both effects, 10 min post-cTBS
    value: 21
    tolerance: 2.1
    unit: percent
  - quantity: neurons with both effects, 60 min post-cTBS
    value: 83
    tolerance: 8.3
    unit: percent
  criterion: The two tests of the claims it depends on, uncorrected, both significant in the same
    neuron and epoch, in either direction. The paper does not say whether these percentages are
    corrected. Uncorrected is the only reading that fits Table 1, where at most 50% of the neurons
    have a corrected baseline effect at 60 min. Reproduced when both percentages are within
    tolerance under one combination of readings O2, O4 and O5.
- id: table1-hyperexcitability-stms
  statement: The share of neurons whose sTMS response was significantly increased was 10% at 10 and at
    20 min after cTBS, 19% at 40 min and 28% at 60 min.
  source: Table 1, row Hyperexcitability in sTMS response
  inferred: The numbers are only in Table 1. The Results cite the table for the share of neurons
    hyperexcitable in at least one interval and give no sentence on the single epochs.
  depends_on:
  - stms-responsive-neurons
  expected:
  - quantity: neurons with an increased sTMS response, 10 min post-cTBS
    value: 10
    tolerance: 1.0
    unit: percent
  - quantity: neurons with an increased sTMS response, 20 min post-cTBS
    value: 10
    tolerance: 1.0
    unit: percent
  - quantity: neurons with an increased sTMS response, 40 min post-cTBS
    value: 19
    tolerance: 1.9
    unit: percent
  - quantity: neurons with an increased sTMS response, 60 min post-cTBS
    value: 28
    tolerance: 2.8
    unit: percent
  criterion: As table1-stms-effect-grows, uncorrected p < 0.05, counting only neurons with a higher
    response after cTBS than before. Reproduced when the four percentages are within tolerance under
    one combination of readings O2 and O5. Partially reproduced when at least two are within
    tolerance and the share at 60 min exceeds that at 10 min. The Bonferroni values of Table 1 (3,
    7, 15 and 23%) are shown as a variant under the readings of O6.
- id: table1-hyperexcitability-baseline
  statement: The share of neurons whose baseline activity was significantly increased rose from 10% at
    10 min after cTBS to 12% at 20 min, 15% at 40 min and 24% at 60 min.
  source: Table 1, row Hyperexcitability in baseline activity
  inferred: The numbers are only in Table 1. No sentence of the Results states them epoch by epoch.
  depends_on:
  - stms-responsive-neurons
  expected:
  - quantity: neurons with an increased baseline, 10 min post-cTBS
    value: 10
    tolerance: 1.0
    unit: percent
  - quantity: neurons with an increased baseline, 20 min post-cTBS
    value: 12
    tolerance: 1.2
    unit: percent
  - quantity: neurons with an increased baseline, 40 min post-cTBS
    value: 15
    tolerance: 1.5
    unit: percent
  - quantity: neurons with an increased baseline, 60 min post-cTBS
    value: 24
    tolerance: 2.4
    unit: percent
  criterion: As table1-baseline-effect-grows, uncorrected p < 0.05, counting only neurons with a higher
    baseline after cTBS than before. The star that marks the test stands before the first value of
    each cell in this row and after it in the other rows; the first, larger value is read as
    uncorrected, as it must be. Reproduced when the four percentages are within tolerance under one
    reading of O4. Partially reproduced when at least two are within tolerance and the share at 60
    min exceeds that at 10 min. The Bonferroni values (6, 10, 13 and 21%) are shown as a variant.
- id: hyperexcitable-at-least-once
  statement: Almost half of the neurons (47%) were hyperexcitable to sTMS in at least one interval
    after cTBS, while 53% showed hypoexcitation in all epochs.
  source: Results, Population analysis, paragraph 5
  quote: although cTBS in general reduced neuronal excitability (53% of the neurons showed
    hypoexcitation in all time epochs post-cTBS), transient phases of hyperexcitability were not
    uncommon in our neuronal population. Overall, almost half of the neurons (47%) were
    hyperexcitable in at least one interval post-cTBS
  depends_on:
  - stms-responsive-neurons
  expected:
  - quantity: neurons hyperexcitable in at least one epoch
    value: 47
    tolerance: 4.7
    unit: percent
  - quantity: neurons with hypoexcitation in all epochs
    value: 53
    tolerance: 5.3
    unit: percent
  criterion: Over the six 10 min epochs, the common method within one neuron. The 47% has the readings
    (a) a significant increase in at least one epoch, uncorrected p < 0.05, the best supported as
    the sentence cites Table 1; (b) the same with Bonferroni correction (O6); (c) an increase of
    the mean response in at least one epoch, without a test. The 53% is the complement of the 47%,
    so its readings are (a) never significantly increased and (b) mean response below pre in all
    six epochs. A significant decrease in all six is not a reading, as Table 1 has only 43% of the
    neurons changed in the first epoch. Reproduced when both percentages are within tolerance, each
    under one of its readings.
- id: hyperexcitability-follows-hypoexcitability
  statement: Most hyperexcitable neurons (91%) were first less excitable and then hyperexcitable; in a
    few, hyperexcitability appeared at once, alone for the whole session (6%) or followed by
    hypoexcitability (3%).
  source: Results, Population analysis, paragraph 5
  quote: The large majority of these neurons (91%) were initially less excitable followed by an epoch
    of hyperexcitability ... However, in a small number of neurons, hyperexcitability appeared
    immediately after cTBS, either as the only effect throughout the entire recording session (6%) or
    followed by hypoexcitability after a variable time interval (10–40 min, 3%)
  depends_on:
  - hyperexcitable-at-least-once
  expected:
  - quantity: hyperexcitable neurons that were first less excitable
    value: 91
    tolerance: 9.1
    unit: percent
  - quantity: neurons with hyperexcitability as the only effect
    value: 6
    tolerance: 0.6
    unit: percent
  - quantity: neurons with immediate hyperexcitability followed by hypoexcitability
    value: 3
    tolerance: 0.3
    unit: percent
  criterion: Each neuron counted as hyperexcitable in hyperexcitable-at-least-once is classed by the
    order of its epochs. The paper does not say how epochs without a significant change are treated.
    The readings are (a) the order of significant changes only, and (b) the sign of the mean change
    in the first epochs before the first significant increase. The denominator of the 6% and 3% is
    (a) the hyperexcitable neurons, best supported as the three shares add to 100%, or (b) all 86
    neurons. Reproduced when the three percentages are within tolerance, or within one neuron of
    the reported share where that is wider, as 10% of 6% or 3% is less than one neuron. Partially
    reproduced when only the 91% is.
- id: baseline-hyperexcitable-at-least-once
  statement: In 44% of the neurons baseline activity was increased in at least one epoch after cTBS.
  source: Results, Population analysis, paragraph 5
  quote: Significant increases in baseline activity were also not uncommon, since 44% of the neurons
    showed hyperexcitability in at least one epoch post-cTBS
  depends_on:
  - stms-responsive-neurons
  expected:
  - quantity: neurons with a significantly increased baseline in at least one epoch
    value: 44
    tolerance: 4.4
    unit: percent
  criterion: As table1-hyperexcitability-baseline, over the six 10 min epochs, a significant increase
    in at least one. Whether the count is corrected is not said; the readings are uncorrected p <
    0.05 (best supported, as for the counts in the text) and Bonferroni (O6). Reproduced when the
    percentage is within tolerance under one reading, with O4.
- id: fig4-stms-reduction-first-10-min
  statement: In the first 10 min after cTBS the average sTMS response of the population was 24% lower
    than before cTBS.
  source: Results, Population analysis, paragraph 2; Figure 4
  quote: In the first 10 min interval post-cTBS, the average sTMS response was 24% lower than pre-cTBS
    (z=2.11, p=0.03, r=0.16)
  statistics:
  - test: two-sided Wilcoxon rank sum test
    statistic: z = 2.11, r = 0.16
    p: 0.03
    n: 86 neurons
  depends_on:
  - stms-responsive-neurons
  expected:
  - quantity: reduction of the average sTMS response, 10 min post-cTBS
    value: 24
    tolerance: 2.4
    unit: percent
  criterion: The common method across neurons (opening comment), one mean response per neuron and epoch.
    Reproduced when the reduction is within tolerance under one combination of readings O2, O3 and
    O5 and the test is significant at p < 0.05 with the post-cTBS response lower. Partially
    reproduced when the test holds and the reduction is out of tolerance. Test readings O1.
- id: fig4-stms-reduction-peak
  statement: The reduction of the average sTMS response grew over time, and peaked and plateaued 30 to
    50 min after cTBS at 32%.
  source: Results, Population analysis, paragraph 2; Figure 4
  quote: this reduction peaked and plateaued 30–50 min post-cTBS (32% reduction)
  depends_on:
  - fig4-stms-reduction-first-10-min
  expected:
  - quantity: reduction of the average sTMS response at its peak, 30 to 50 min post-cTBS
    value: 32
    tolerance: 3.2
    unit: percent
  criterion: As fig4-stms-reduction-first-10-min, for each of the six epochs. The 32% has the readings
    (a) the largest reduction of the 30, 40 and 50 min epochs, (b) the mean of the three, (c) all
    three epochs pooled. Reproduced when the largest of the six reductions falls in the 30, 40 or
    50 min epoch, it exceeds that at 10 min, and the 32% is matched within tolerance under one
    reading. Partially reproduced when only the time of the peak holds. The test of each epoch
    against pre is reported (Figure 4 marks significance with asterisks, which were not seen).
- id: fig4-baseline-reduction
  statement: The average baseline activity was also reduced after cTBS, by 14% in the first 20 min and
    28% at 40 min, and recovered partially at 60 min (20%).
  source: Results, Population analysis, paragraph 2; Figure 4
  quote: the reduction in the average baseline activity induced by cTBS emerged already in the first 20
    min post-cTBS (by 14%; z=1.42, p=0.04, r=0.15), became more apparent 40 min post-cTBS (28%
    reduction, z=3.23, p=0.001, r=0.25), and recovered partially at 60 min post-cTBS (20% reduction
  statistics:
  - about: baseline, pre against 20 min post-cTBS
    test: two-sided Wilcoxon rank sum test
    statistic: z = 1.42, r = 0.15
    p: 0.04
    n: 86 neurons
  - about: baseline, pre against 40 min post-cTBS
    test: two-sided Wilcoxon rank sum test
    statistic: z = 3.23, r = 0.25
    p: 0.001
    n: 86 neurons
  - about: baseline, pre against 40 min post-cTBS, monkey Y
    test: two-sided Wilcoxon rank sum test
    statistic: z = 2.66, r = 0.26
    p: 0.01
    n: 51 neurons
  - about: baseline, pre against 40 min post-cTBS, monkey A
    test: two-sided Wilcoxon rank sum test
    statistic: z = 1.86, r = 0.22
    p: 0.06
    n: 35 neurons
  depends_on:
  - stms-responsive-neurons
  expected:
  - quantity: reduction of the average baseline, 20 min post-cTBS
    value: 14
    tolerance: 1.4
    unit: percent
  - quantity: reduction of the average baseline, 40 min post-cTBS
    value: 28
    tolerance: 2.8
    unit: percent
  - quantity: reduction of the average baseline, 60 min post-cTBS
    value: 20
    tolerance: 2.0
    unit: percent
  criterion: The common method across neurons (opening comment), on the baseline in the 800 ms before TMS.
    "The first 20 min" can be read as (a) the 20 min epoch, minutes 10 to 20, or (b) minutes 0 to
    20. Reproduced when the three reductions are within tolerance under one combination of readings
    with O3 and O4, and the baseline is significantly lower at 40 min (p < 0.05). Partially
    reproduced when it is significantly lower at 40 min and the reduction at 60 min is smaller than
    at 40 min, with values out of tolerance. The z and p given at 20 min do not agree (z = 1.42 is
    a two-sided p of about 0.16), so significance there is reported and not required. The tests per
    monkey at 40 min are reported beside the paper's. Test readings O1.
- id: figs4-effect-similar-in-both-monkeys
  statement: The effect was similar in the two animals, with a maximum reduction of the sTMS response of
    32% at 30 min in monkey Y and 29% at 40 min in monkey A.
  source: Results, Population analysis, paragraph 3; Figure 4 - figure supplement 1
  quote: The cTBS effect was highly similar in both animals (maximum 32% reduction in sTMS response in
    monkey Y, and 29% reduction in sTMS response in monkey A), but the timing of the effect differed
    slightly, since the maximum reduction appeared at 30 min post-cTBS in monkey Y and at 40 min
    post-cTBS in monkey A
  depends_on:
  - stms-responsive-neurons
  expected:
  - quantity: maximum reduction of the sTMS response, monkey Y
    value: 32
    tolerance: 3.2
    unit: percent
  - quantity: maximum reduction of the sTMS response, monkey A
    value: 29
    tolerance: 2.9
    unit: percent
  criterion: As fig4-stms-reduction-first-10-min, for each monkey (51 and 35 neurons) and each of the six
    epochs. Reproduced when both maxima are within tolerance under one combination of readings O2,
    O3 and O5 and fall in the 30 min epoch in Y and the 40 min epoch in A. Partially reproduced
    when both maxima are within tolerance at other epochs.
- id: fig5-stms-baseline-correlation
  statement: Across neurons the change in the sTMS response and the change in baseline activity were
    correlated in every epoch after cTBS, with r from 0.54 at 60 min to 0.80 at 30 min.
  source: Results, Population analysis, paragraph 4; Figure 5; Table 2
  quote: across all neurons combined, we measured significant and high correlation coefficients ranging
    from 0.54 (at 60 min post-cTBS) to 0.80 (at 30 min post-cTBS)
  statistics:
  - about: correlation at 10 min post-cTBS, r = 0.66
    ci: {level: 0.95, low: 0.51, high: 0.76}
    n: 86 neurons
  - about: correlation at 20 min post-cTBS, r = 0.79
    ci: {level: 0.95, low: 0.69, high: 0.86}
    n: 86 neurons
  - about: correlation at 30 min post-cTBS, r = 0.80
    ci: {level: 0.95, low: 0.70, high: 0.86}
    n: 86 neurons
  - about: correlation at 40 min post-cTBS, r = 0.79
    ci: {level: 0.95, low: 0.69, high: 0.86}
    n: 86 neurons
  - about: correlation at 50 min post-cTBS, r = 0.77
    ci: {level: 0.95, low: 0.67, high: 0.85}
    n: 86 neurons
  - about: correlation at 60 min post-cTBS, r = 0.54
    ci: {level: 0.95, low: 0.36, high: 0.68}
    n: 86 neurons
  depends_on:
  - stms-responsive-neurons
  expected:
  - quantity: correlation, 10 min post-cTBS (tolerance to the farther bound of the 95% CI)
    value: 0.66
    tolerance: 0.15
  - quantity: correlation, 20 min post-cTBS (same)
    value: 0.79
    tolerance: 0.10
  - quantity: correlation, 30 min post-cTBS (same)
    value: 0.80
    tolerance: 0.10
  - quantity: correlation, 40 min post-cTBS (same)
    value: 0.79
    tolerance: 0.10
  - quantity: correlation, 50 min post-cTBS (same)
    value: 0.77
    tolerance: 0.10
  - quantity: correlation, 60 min post-cTBS (same)
    value: 0.54
    tolerance: 0.18
  criterion: Per neuron and epoch, the difference of the average response between pre and post against
    the difference of the baseline, in spikes/s (Figure 5 legend), and their correlation. The
    coefficient is not named. It is taken as Pearson's, as Figure 5 draws a least squares line and
    the intervals of Table 2 are those of Pearson's r for 86 neurons; Spearman's is a variant.
    Reproduced when all six coefficients are inside the printed 95% intervals (bounds included) and
    each is significant at p < 0.05. Partially reproduced when all six are positive and significant
    and at least three are inside. Reading O2 matters here, as an unsubtracted response contains
    the baseline; both are shown.
- id: fig5-correlation-rises-then-falls
  statement: The correlation between the two effects was higher at 20 to 50 min than in the first 10 min,
    and lower again at 60 min than in the intervals before.
  source: Results, Population analysis, paragraph 4; Table 2
  quote: This correlation increased significantly over time (20, 30, 40, and 50 min interval compared to
    the first 10 min post-cTBS) ... At 60 min post-cTBS, the correlation declined significantly
    compared to the preceding intervals
  depends_on:
  - fig5-stms-baseline-correlation
  criterion: The paper names no test for these comparisons and prints no p-value. The readings are (a)
    by the 95% confidence intervals of Table 2, a coefficient differing when it lies outside the
    interval of the other epoch, which is how the printed values support the sentence (0.66 is below
    the lower bounds at 20 to 50 min, and 0.54 is below them too); (b) a two-sided test of the
    difference of two Fisher-transformed coefficients at p < 0.05, a standard choice the paper does
    not name. Under each, the 10 min coefficient is compared with those at 20, 30, 40 and 50 min,
    and the 60 min coefficient with those at 20, 30, 40 and 50 min. Whether "the preceding
    intervals" include the first 10 min is open; that comparison is reported and not required.
    Reproduced when all eight comparisons go the stated way and are significant. Partially
    reproduced when all go the stated way and some are not significant. (a) is best supported.
- id: no-effect-on-spike-timing
  statement: cTBS had no significant effect on the Fano factor of the neurons nor on the distribution of
    their interspike intervals.
  source: Results, Population analysis, paragraph 6 (data not shown)
  quote: We could not detect any significant effect of cTBS on the variance to mean ratio (the Fano
    factor) of the neurons, nor on the distribution of the interspike intervals (ISIs, data not
    shown).
  depends_on:
  - stms-responsive-neurons
  criterion: A claim of absence, for which the paper names neither the test, the counting window, the
    trials nor the measure of the interval distribution. The Fano factor is the variance over the
    mean of spike counts across trials, per neuron and epoch. Open are the window, with the readings
    the 800 ms baseline and the first 40 ms after sTMS, the two windows the Methods define; the
    trials, stimulation or no-stimulation; and the test, the rank sum or the signed rank test across
    neurons (O1), p < 0.05, pre against each of the six epochs. For the intervals, the readings are
    the mean interval and the coefficient of variation per neuron, as the text speaks of "the
    variability of the interspike intervals". Reproduced when no reading finds an effect in any
    epoch, not reproduced when every reading finds one. When they differ, the deposited code
    decides if it holds this analysis, and otherwise the claim is methods_underspecified. The size
    of each effect is given.
- id: fig6-low-frequency-power-reduced
  statement: The power of the spike trains below 5 Hz was significantly lower than before cTBS in every
    epoch after cTBS, in both stimulation and no-stimulation trials.
  source: Results, Population analysis, paragraph 6; Figure 6
  quote: the power spectrum of the spike trains changed significantly after cTBS, both in the
    stimulation and in no-stimulation trials ... In every epoch post-cTBS, the power in the low
    frequencies (below 5 Hz) was significantly reduced compared to pre-cTBS.
  depends_on:
  - stms-responsive-neurons
  criterion: Per neuron, trial type and 10 min epoch, the power spectrum of the spike trains, averaged
    below 5 Hz, post against pre across neurons. The Methods do not describe this analysis. Open are
    (i) the test, with the readings rank sum and signed rank across neurons (O1), p < 0.05; (ii) the
    part of the trial, with the readings the whole aligned trial and the period after light onset;
    (iii) the scaling, raw power or power relative to the total, which matters because a lower rate
    alone lowers raw power; (iv) the estimator (bin, taper, smoothing), which the text does not
    allow to be listed. The deposited code settles these if it holds the analysis. Without it, a
    periodogram of the 1 ms spike train of each trial with its mean removed, averaged over trials,
    is the standard choice and is recorded as an assumption. The pre-cTBS period is (a) all 20 min
    or (b) its 10 min intervals, as the Figure 6 legend divides the data in 10 min intervals pre and
    post. Reproduced when the power is significantly lower in all six epochs for both trial types.
    Partially reproduced when that holds for one trial type, or for at least four of the six epochs
    in both.
- id: task-related-neurons
  statement: Although the task required no grasp, a subset of 18 of the PFG neurons responded
    significantly to the lighting of the object.
  source: Results, Effect of cTBS on task-related neural activity, paragraph 1
  quote: Despite the absence of a grasping movement, a subset of the neurons we recorded in PFG showed
    significant task-related activity (i.e., object responses) after light onset (N=18).
  expected:
  - quantity: neurons with task-related activity
    value: 18
    tolerance: 1.8
    unit: neurons
  criterion: Wilcoxon signed rank test of pre-light against post-light activity over no-stimulation
    trials, in an early (0 to 80 ms) and a late (100 to 500 ms) interval (Methods, Data analysis,
    paragraph 3). The Figure 7 legend gives other limits, 20 to 100 and 120 to 500 ms; the Methods
    are followed and the legend's limits are a variant. The threshold is not stated and is taken as
    p < 0.05. Open are (i) whether a neuron needs one interval or both, with the readings either
    (best supported, "in two different intervals") and both; (ii) the direction, with the readings
    increase only and any change; (iii) the pre-light window, taken as the 800 ms baseline of the
    Methods; (iv) the trials, taken as pre-cTBS. Reproduced when the count is within tolerance
    under one reading.
- id: fig7a-late-task-activity-reduced
  statement: In task-related neurons, without sTMS, the late activity after light onset (100 to 500 ms)
    was significantly reduced in every epoch from 30 to 60 min after cTBS.
  source: Results, Effect of cTBS on task-related neural activity, paragraph 1; Figure 7A
  quote: The later task-related activity (100–500 ms after light onset) differed significantly compared
    to the pre-cTBS epoch in every epoch from 30 to 60 min post-cTBS ... Overall, cTBS also induced a
    reduction in task-related activity in parietal neurons
  depends_on:
  - task-related-neurons
  criterion: Across the task-related neurons, no-stimulation trials, the activity in the 40 ms around the
    maximal response within the late interval (Results, same paragraph), post against pre, two-sided
    Wilcoxon signed rank test, p < 0.05 (same paragraph; Figure 7 legend), in the 30, 40, 50 and 60
    min epochs. The interval is 100 to 500 ms (Results and Methods); 120 to 500 ms (Figure 7 legend)
    is a variant. Open are (i) where the maximum is found, with the readings per neuron in the pre
    epoch and the same window used after cTBS, per neuron in each epoch, or on the population
    average; (ii) whether the activity is net of baseline (O2). Reproduced when activity is
    significantly lower than pre in all four epochs. Partially reproduced when it is in two or three.
- id: fig7a-early-task-activity-unchanged
  statement: In the same neurons the early activity after light onset (0 to 80 ms) did not differ
    significantly from the pre-cTBS epoch in any epoch.
  source: Results, Effect of cTBS on task-related neural activity, paragraph 1; Figure 7A
  quote: whereas the early interval after light onset did not show a significant difference in any epoch
    post-cTBS (Wilcoxon signed rank test
  depends_on:
  - task-related-neurons
  criterion: A claim of absence, judged on the paper's test, the two-sided Wilcoxon signed rank test
    across the task-related neurons at p < 0.05, with the measure and open details of
    fig7a-late-task-activity-reduced in the early interval, 0 to 80 ms (Results and Methods), in each
    of the six epochs. 20 to 100 ms (Figure 7 legend) is a variant. Reproduced when no epoch differs
    significantly, not reproduced when any does. The size of the change is given in each epoch.
- id: fig7b-task-neurons-stms-reduced
  statement: When probed with sTMS, the task-related neurons behaved like the rest of the population,
    their excitability being significantly reduced at 30 min after cTBS.
  source: Results, Effect of cTBS on task-related neural activity, paragraph 1; Figure 7B
  quote: When probed with sTMS, this subpopulation of task-related neurons behaved similar to the rest of
    the population, since the neuronal excitability was significantly reduced at 30 min post-cTBS
  depends_on:
  - task-related-neurons
  criterion: The common method across neurons (opening comment) on the sTMS response of the task-related
    neurons, stimulation trials, 30 min epoch against pre, two-sided Wilcoxon rank sum test
    (Figure 7B legend). Reproduced when the response is lower at 30 min with p < 0.05. Readings O1
    (the legend supports the rank sum test), O2 and O5 are run.
- id: fig8-most-neurons-reduced-at-90-min
  statement: Of 34 neurons followed for 90 min after cTBS, 18 (53%) still had a significantly reduced
    sTMS response.
  source: Results, Effect of cTBS on neuronal excitability beyond 1 hr, paragraph 1; Figure 8A
  quote: Even 90 min after cTBS, most neurons (18/34, 53%) showed significantly reduced sTMS responses
    compared to pre-cTBS
  expected:
  - quantity: neurons with a significantly reduced sTMS response at 90 min
    value: 53
    tolerance: 5.3
    unit: percent
  criterion: The common method within one neuron (opening comment), in the neurons recorded for up to
    90 min, whose signal-to-noise ratio was at least 5 to 1 throughout (same paragraph). The 90 min
    epoch is minutes 80 to 90, following the 10 min epochs of the Methods. Reproduced when the share
    with a response significantly below pre (uncorrected p < 0.05) is within tolerance. Whether the
    count is corrected is not said; uncorrected is best supported, and Bonferroni (nine epochs) is
    the other reading. If the dataset does not mark the 34 neurons, they are those with trials in
    that epoch. O2 and O5 are run.
- id: fig8-average-response-reduced-at-90-min
  statement: The average normalized sTMS-evoked response of these neurons was still significantly reduced
    90 min after cTBS.
  source: Results, Effect of cTBS on neuronal excitability beyond 1 hr, paragraph 1; Figure 8A
  quote: the average normalized sTMS-evoked response was significantly reduced at this late time period
    post-cTBS (z=1.99, p=0.02, r=0.24)
  statistics:
  - test: Wilcoxon rank sum test
    statistic: z = 1.99, r = 0.24
    p: 0.02
    n: 34 neurons
  criterion: The common method across neurons (opening comment) in the neurons of
    fig8-most-neurons-reduced-at-90-min, minutes 80 to 90 against pre, with rates normalized to the
    peak of the sTMS-evoked response (Figure 8 legend). Which peak is not said. It is taken as each
    neuron's pre-cTBS peak, since dividing each epoch by its own peak would remove the effect tested.
    The test is the rank sum test of the Figure 7 legend, whose conventions Figure 8 follows; the
    signed rank test is the other reading (O1). Reproduced when the response is lower at 90 min with
    two-sided p < 0.05. The reported p of 0.02 is the one-sided value for z = 1.99 (two-sided, about
    0.047), which is reported and does not change the threshold.
- id: fig8-late-activity-reduced-at-90-min
  statement: At 90 min after cTBS the activity after the sTMS-evoked burst, 200 to 500 ms after sTMS, was
    also significantly reduced.
  source: Results, Effect of cTBS on neuronal excitability beyond 1 hr, paragraph 1; Figure 8A
  quote: we also detected a significant reduction in neuronal activity after the sTMS-evoked burst (in
    the interval 200–500 ms after sTMS; z=−2.58, p=0.01, r=–0.32)
  statistics:
  - test: Wilcoxon rank sum test
    statistic: z = -2.58, r = -0.32
    p: 0.01
    n: 34 neurons
  criterion: As fig8-average-response-reduced-at-90-min, with the rate 200 to 500 ms after sTMS in
    stimulation trials. Reproduced when it is lower at 90 min than pre with two-sided p < 0.05.
    Whether this rate is net of baseline and whether it is normalized are not said; the readings are
    with and without each. The normalized rate without subtraction, as Figure 8A plots it, is best
    supported.
- id: no-recovery-at-2-hr
  statement: In 15 neurons followed for up to 2 hr after cTBS no recovery of excitability was detectable.
  source: Results, Effect of cTBS on neuronal excitability beyond 1 hr, paragraph 1 (data not shown)
  quote: A smaller subset of neurons (N=15) was monitored for up to 2 hr post-cTBS, but again no recovery
    was detectable in this subpopulation (data not shown).
  expected:
  - quantity: neurons followed for up to 2 hr after cTBS
    value: 15
    tolerance: 1.5
    unit: neurons
  criterion: The common method across neurons (opening comment) in the neurons with trials in minutes 110
    to 120. The paper gives no test for "no recovery". The readings are (a) the average sTMS response
    in the last epoch is still significantly below pre (p < 0.05), as shown for the 34 neurons at 90
    min and joined to it by "again"; (b) the response in the last epoch is not significantly higher
    than at 60 min. (a) is best supported. Reproduced when the count is within tolerance and the
    response is still reduced under the readings. Test readings O1, with O2.
EOF
python tools/claims_check.py claims/romero-2022.yaml paper/10.7554-elife.65536.txt
grep -nP "—|\brather\b" claims/romero-2022.yaml; git status --short
python -c "
import yaml;d=yaml.safe_load(open('claims/romero-2022.yaml'))['claims'];ids={c['id'] for c in d}
print(len(d),*[(k,sum(k in c for c in d)) for k in('quote','inferred','statistics','criterion','expected')],[x for c in d for x in c.get('depends_on',[]) if x not in ids])"
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/romero-2022.yaml`, with 30 claims. Every quote passes the checker, but it still exits non-zero on two p-values that I confirmed by reading.

**Text read**
- I read the version of record in full (PMC9470151, JATS flattened): Results, Methods, Tables 1 and 2, all legends, and the legend of Figure 4 - figure supplement 1.
- That is the only supplement the text cites. No PDF was supplied, so I saw no figure images, and nothing in the file relies on what only a figure shows.
- I also read the Dryad title and description, but opened none of the dataset's files.

**Claims**

| Item | Count |
|---|---|
| Claims | 30 |
| With a quote | 28 |
| Marked `inferred` (Table 1 hyperexcitability rows, which no sentence states) | 2 |
| With statistics | 8 |
| With expected values | 20 |
| With a criterion | 30 |

**The two flagged p-values:** the paper prints "1.06 e−04" (Figure 2A neuron) and "2.741e–04" (Figure 3A neuron). The checker does not recognise those forms. The recorded values are correct.

**Details the paper leaves open** (the claims file names the readings and, for most, the best supported one)
- **Test across neurons:** rank sum (Results and legends) or signed rank (Methods).
- **sTMS response:** net of baseline or raw rate, and with or without the first 12 ms, where the artifact falls.
- **Percent reduction:** ratio of averages, or mean of each neuron's change.
- **Baseline trials:** stimulation trials only, or all trials.
- **Bonferroni:** 6 epochs, 4 epochs or 86 neurons; nine epochs for the 90 min count.
- **Hyperexcitability counts:** the significance rule, how the epochs are ordered, and the denominator for the 6% and 3%.
- **Change in correlation over time:** no test is named. The readings are the Table 2 confidence intervals or a Fisher z comparison.
- **Task-related neurons:** early or late interval, or both; the direction of change; and where the 40 ms peak window is placed. The Methods and the Figure 7 legend also give different interval limits, so I followed the Methods.
- **90 min and 2 hr claims:** which peak is used for normalizing, whether the late rate is net of baseline, and what counts as "no recovery".
- **Fano factor, interspike intervals and power spectrum:** the Methods do not describe these analyses. They are the likeliest to end up as `methods_underspecified`.

**Missing from the paper**
- **Analysis code:** the paper places it only in the Dryad deposit, so I did not read it. The author should check there first, because it may settle many of the points above.
- **Example neurons:** they have no identifiers in the text.
- **Raw signal:** the archive says the continuous recording was not deposited, which probably blocks the waveform claim (`fig3b-waveform-stable`).

**Inconsistencies in the paper**
- Several printed z and p pairs do not agree:
  - the Figure 2B neuron at 60 min
  - the Figure 3 neuron's baseline
  - the population baseline at 20 min
  - the 90 min average, where p looks one-sided
- The "53% hypoexcitation in all epochs" cannot mean significant reduction in every epoch, because Table 1 shows only 43% of neurons changed in the first one.
- Each of these is noted at its claim.

## End of run

11 turns, 4 minutes, $1.25 at API prices, result: success.
