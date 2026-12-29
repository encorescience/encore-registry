# romano-2022 · claims-check · run 50791911582

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  ls paper/ | grep -i romano; python tools/claims_check.py claims/romano-2022.yaml paper/romano-2022.txt; cat claims/romano-2022.yaml; grep -n "Reader" -A40 docs/protocol.md | head -80
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  ls paper/; wc -l claims/romano-2022.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  python tools/claims_check.py claims/romano-2022.yaml paper/10.1016-j.cub.2021.12.020.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "claims/romano-2022.yaml"
}
```

```
1	# Claims for Romano, Zhai, van der Horst, Mazza, Jacobs, Bauer, Wang, White & De Zeeuw (2022),
2	# Current Biology 32, 654-670, "Olivocerebellar control of movement symmetry",
3	# doi:10.1016/j.cub.2021.12.020, tested on EBRAINS 42nk-ryf (doi:10.25493/42NK-RYF).
4	# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-21,
5	# protocol as stated in docs/protocol.md (Reader), version pilot-20.
6	#
7	# Text read. The version of record (PDF supplied by a person, extracted to
8	# paper/10.1016-j.cub.2021.12.020.txt): main text, figure legends, STAR Methods (pages e1 to e4)
9	# and both supplements (supp1, the Supplemental Information with the legends of Figures S1 to S7;
10	# supp2, the article with the same supplemental pages). Figure panels were not rendered (no PDF
11	# renderer was available); every number used here is in the text or a legend.
12	#
13	# Code read. The paper links only its whisker tracking post-processing,
14	# github.com/elifesciences-publications/BWTT_PP (the same as github.com/MRIO/BWTT_PP), commit
15	# d83415c17f9b61f3813214e769d2c5a20846ad36 (2018). It holds three MATLAB scripts as .txt files: step 1
16	# computes each tracked whisker's angle to the nose axis per frame (1 kHz) and links whiskers into
17	# tracks; step 2 combines tracks and averages whiskers (its helper function is not in the
18	# repository); step 3 joins the blocks into one angle trace per block and low-pass filters it at
19	# 50 Hz (10th order Butterworth, filtfilt). None of the paper's analyses (coherence,
20	# cross-correlation, shuffling, protraction detection, ISSR, CNN correlation) is in it. The
[... 479 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n "Reader" docs/protocol.md | head; wc -l paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  sed -n 43,140p docs/protocol.md
```

```
## Reader

### 1. Get the paper

The workflow puts the paper's full text, and its PDF where there is one, under
`paper/`: the main text, the Methods, and the supplement. Read the text; open
the PDF only to read a figure or a table the text garbles. If the full text is
not there, or lacks the Methods or a supplement the results rest on, stop:
write no claims, and end with a report that names what is missing, so that it
can be supplied. Never write claims from the abstract. Do not copy figures.
Do not look at the dataset's data: its title and description on the archive
are enough to know which paper and which experiments it is meant to hold. A
data descriptor under `paper/` (`<id>.data-description.txt`, the dataset's own
documentation) is a longer description, to be read for that alone; it is not
the paper, and no claim comes from it.

### 2. Read the paper's code

Read the code the paper links to before writing criteria. Say what it holds,
and record the repository and commit read. Where the Methods leave a choice
[... 78 more lines not kept]
```

**Agent**

The checker passes (22 claims, 0 problems). Now reading the paper text to check each claim.

**Agent calls Bash**

```bash
cd  grep -n -i "Onset of symmetric\|CS activity and kinematics\|SS rate before\|Optogenetically induced\|Bidirectional modulation\|Regions related\|STAR\|Statistics and visualization\|DISCUSSION\|Supplemental Information\|SUMMARY\|Highlights" paper/*.txt | head -60
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.cub.2021.12.020.txt",
 "offset": 12,
 "limit": 80
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.cub.2021.12.020.txt",
 "offset": 390,
 "limit": 320
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.cub.2021.12.020.txt",
 "offset": 675,
 "limit": 20
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  awk 'NR>=760 && NR<=1340 && length($0)>40' paper/10.1016-j.cub.2021.12.020.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  awk 'NR>=1340 && NR<=1700 && length($0)>40' paper/10.1016-j.cub.2021.12.020.txt
```

Result: not kept, because it reads the paper's text.

**Agent**

Now the STAR Methods and supplement.

**Agent calls Bash**

```bash
cd  awk 'NR>=2023 && NR<=2777' paper/10.1016-j.cub.2021.12.020.txt | awk 'length($0)>30'
```

Result: not kept, because it reads the paper's text.

**Agent**

Read the paper, Methods and supplement legends. Now I'll make the corrections I can back with the text.

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/romano-2022.yaml",
 "old_string": "    taken at every time and frequency point between 3 and 30 Hz where MSC exceeds 0.9 (Figure 1B\n    legend; the 3 to 30 Hz band from Figure 1C legend and Methods), pooled per mouse. The paper\n    reports no test; fixed here, the distribution is binned in pi/8 bins from -pi to pi (a plotting\n    choice). Reproduced when the bin holding zero, or one adjacent to it, is the mode of the\n    average distribution and of the distribution of at least 6 of the 8 mice; partially reproduced\n    when it holds for the average only.",
 "new_string": "    taken at every time and frequency point where MSC exceeds 0.9 (Figure 1B legend), pooled per\n    mouse. The legend names no frequency band; readings, (a) 3 to 30 Hz (the whisking band of the\n    Figure 1C legend and the Methods), (b) every frequency wcoherence returns. The paper reports no\n    test; fixed here, the distribution is binned in 16 bins of pi/8 with one bin centred on zero (a\n    plotting choice). Reproduced when, under one reading, the bin centred on zero, or one adjacent\n    to it, is the mode of the average distribution and of the distribution of at least 6 of the 8\n    mice; partially reproduced when it holds for the average only."
}
```

```
The file claims/romano-2022.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/romano-2022.yaml",
 "old_string": "    cumulative sum to the first CS (Figure S1B; the Methods use the same shuffle for Figures 1 to\n    4); at each",
 "new_string": "    cumulative sum to the first CS (Figure S1B, which describes it for Figure 2; the Methods shuffle\n    CS times for Figures 1 to 4 and give no other procedure); at each"
}
```

```
The file claims/romano-2022.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/romano-2022.yaml",
 "old_string": "    the 125 ms window, (a) 0 to 125 ms after the CS (legend), (b) the five windows centred on the\n    CS (Results, \"around\").",
 "new_string": "    the 125 ms window, (a) 0 to 125 ms after the CS (legend), (b) five windows around the CS\n    (Results, \"around\"); the 25 ms windows have an edge at the CS, so no five are centred on it, and\n    (b) is run as -50 to +75 ms and as -75 to +50 ms."
}
```

```
The file claims/romano-2022.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/romano-2022.yaml",
 "old_string": "    the reading that reproduced it. \"Largest change\" is read as the largest absolute differential.\n    The paper",
 "new_string": "    the reading that reproduced it. Open, \"maximum change\" (legend), (a) the largest absolute\n    differential, (b) the largest positive differential (the Results speak of the highest symmetry);\n    and the time given to a change between two windows, (i) their shared edge, (ii) the centre of\n    the later window. The paper"
}
```

```
The file claims/romano-2022.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/romano-2022.yaml",
 "old_string": "    (Methods). Subset, at least one cell with a maximal Z above 2",
 "new_string": "    (Methods). Subset (the paper gives no number here; fixed here), at least one cell with a\n    maximal Z above 2"
}
```

```
The file claims/romano-2022.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/romano-2022.yaml",
 "old_string": "    Gaussian SD; and the middle group, (i) within 0.5 SD (Results), (ii) within 1 SD (Methods). A",
 "new_string": "    Gaussian SD; and the middle group, (i) within 0.5 SD (Results), (ii) within 1 SD (Methods;\n    under it the groups overlap between 0.5 and 1 SD, and such a protraction counts in both). A"
}
```

```
The file claims/romano-2022.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/romano-2022.yaml",
 "old_string": "    window or test, so fixed here, the mean rate in 0 to 50 ms after the CS against -200 to -100\n    ms. Reproduced when at least one pair increases and one decreases by more than two SDs of the\n    baseline bins.",
 "new_string": "    window or test, so fixed here, the mean rate in 10 ms bins, a response window against -200 to\n    -100 ms. The legend of Figure S6A says the CNN modulation begins before the CS, so the window\n    has two readings, (a) 0 to 50 ms after the CS, (b) -50 to +50 ms. Reproduced when, under one\n    reading, at least one pair increases and one decreases by more than two SDs of the baseline\n    bins."
}
```

```
The file claims/romano-2022.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/romano-2022.yaml",
 "old_string": "  criterion: Histology, which the archive's description does not list. Reproduced when every\n    injection outside medial Crus2 shows contralateral nuclear or cortical labeling and no medial\n    Crus2 injection does.",
 "new_string": "  criterion: Histology, which the archive's description does not list. Reproduced when every\n    injection outside medial Crus2 shows both contralateral nuclear labeling and mossy fiber\n    terminals in the contralateral cerebellar cortex, and no medial Crus2 injection shows either."
}
```

```
The file claims/romano-2022.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/romano-2022.yaml",
 "old_string": "  statement: Contralateral projections from the cerebellar nuclei arise from glutamatergic neurons,\n    as nuclear",
 "new_string": "  statement: Contralateral projections from the cerebellar nuclei likely arise from glutamatergic\n    neurons, as nuclear"
}
```

```
The file claims/romano-2022.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent**

Now the checks entry. Let me see how other claims files format it.

**Agent calls Bash**

```bash
cd  grep -l "^checks:" claims/*.yaml | head -2 | xargs -I{} sh -c 'grep -n -A12 "^checks:" {}'
```

```
423:checks:
424-- date: 2026-12-03
425-  kind: agent
426-  model: claude-opus-5-5
427-  ready: true
428-  changes:
429-  - Header O1, table7-fig6-group-a. Added reading (e), metrics computed per fold and averaged over the ten folds, which "results from the ten k-folds were then averaged to produce a single estimation" (Data reliability and cross-validation, paragraph 1) allows; the criterion now names O1 a to e.
430-  - Header O3. Reading (b) named only version 0.19, released after the data collection ended (March 2017); it now names the 2017 releases 0.18 or 0.19.
431-  - Header O7. The reading asserted from outside the paper that the early-PD cohort of nqmitcsxpd typed at two visits; the paper says nothing of visits. Restated as the open treatment of a subject with more than one recording.
432-  - Header O8. The mapping put the semicolon and slash among the right-hand keys, while Table 6 says punctuation keys were removed from Group B. The mapping now covers letter keys only, punctuation dropped.
433-  - Header, standard choices. Folds were fixed as formed without shuffling, called unable to change the outcome; fold assignment can change it, and Pre-processing paragraph 2 says the data were separated randomly. Folds and split are now drawn at random with the stated seeds.
434-  - table3-all-participants. The statement gives Medium 70 and Severe 24 but expected lacked them; added (Table 3, 10%).
435-  - table3-analysis-subset. The statement gives 27 female and sidedness 7, 8 and 5 but expected lacked them; added (Table 3, 10%).
578:checks:
579-- date: 2026-12-08
580-  kind: agent
581-  model: claude-opus-5-5
582-  ready: true
583-  changes:
584-  - Header. It said S1 Data was not supplied; the xlsx is under paper/ and was read, so the header now says so and the claims point to its sheets.
[... 6 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat >> claims/romano-2022.yaml <<'EOF'
checks:
- date: 2026-12-21
  kind: agent
  model: claude-opus-5-5
  ready: true
  changes:
  - fig1b-in-phase-at-high-coherence. The criterion restricted the phase to 3 to 30 Hz as if the Figure 1B legend said so; it names no band. The band is now open, readings 3 to 30 Hz or all frequencies. The pi/8 bins from -pi put zero on a bin edge, so "the bin holding zero" was undefined; bins are now centred on zero.
  - fig1f-coherence-zscore-counts. The criterion said the Methods use the S1B shuffle for Figures 1 to 4; the Methods only say CS times were shuffled for those figures, and S1B describes the shuffle for Figure 2. Reworded.
  - fig2e-crosscorr-zscore-counts. Reading (b) took "the five windows centred on the CS", but the 25 ms windows from -500 ms have an edge at the CS, so no five are centred on it. Reading (b) is now run as -50 to +75 ms and -75 to +50 ms.
  - fig2g-symmetry-change-after-cs. "Largest change" was fixed as the largest absolute differential without saying the legend leaves it open; the largest positive differential is added as a reading. The time given to a change between two windows (their shared edge or the later window's centre) decides whether a change across the CS counts as after it; both readings named.
  - fig3-subset-larger-faster-protractions. The threshold of one cell for "a subset" is the criterion's choice, not the paper's; now marked as fixed here.
  - fig4-cells-with-three-issr-groups. Under the Methods reading of the middle group (within 1 SD) the groups overlap with low and high between 0.5 and 1 SD; how such protractions are counted is now stated.
  - figs6-cnn-bidirectional-around-cs. The fixed window of 0 to 50 ms after the CS ignores the Figure S6A legend, which says the CNN modulation begins before the CS; a window of -50 to +50 ms is added as a reading, and the 10 ms bin of the baseline SD is stated.
  - fig7-contralateral-projections. The criterion asked for nuclear or cortical labeling while the statement and the Results report both for injections outside medial Crus2; it now requires both.
  - figs7-glutamatergic-contralateral. The statement dropped the paper's hedge ("likely originate"); restored.
  - Open, not settled. The paper defines no whisking epoch, onset, or "epoch with CSs" (fig1d and the claims that depend on it, fig6). The readings in fig1d borrow spans from elsewhere in the paper (200 ms from the Figure 6 baseline, 500 ms from the analysis window, the 3 degree protraction threshold); they are declared as readings but are not the paper's.
  - Open, not settled. Which of the dataset's 233 units are the paper's 127 Purkinje cells, whether whisker traces are given per side, and whether cell grid positions are given (fig2h) cannot be told from the paper. The CNN, optogenetic and tracing claims (fig5 to fig7, figs5b, figs6, figs7) are not in the archive's description.
EOF
python tools/claims_check.py claims/romano-2022.yaml paper/10.1016-j.cub.2021.12.020.txt; grep -n " — \|rather" claims/romano-2022.yaml | grep -v "^[0-9]*:#" | head
```

Result: not kept, because it reads the paper's text.

**Agent**

I checked the 22 claims against the paper and made nine corrections. The file is ready for an attempt.

**Checker:** `claims/romano-2022.yaml: 22 claims, 22 quotes, 5 statistical values, 0 problems`. I got the same result before and after my edits.

**Changes, by claim:**
- **fig1b-in-phase-at-high-coherence:** the criterion limited the phase to 3 to 30 Hz, but the Figure 1B legend names no frequency band. That band is now an open choice, with readings 3 to 30 Hz or all frequencies. The bins started at -π, which put zero on a bin edge, so "the bin holding zero" meant nothing. The bins are now centred on zero.
- **fig1f-coherence-zscore-counts:** the criterion said the Methods use the Figure S1B shuffle for Figures 1 to 4. They only say CS times were shuffled for those figures, and S1B describes the shuffle for Figure 2. I reworded it.
- **fig2e-crosscorr-zscore-counts:** reading (b) used "the five windows centred on the CS". The 25 ms windows have an edge at the CS, so no five windows are centred on it. Reading (b) now runs as -50 to +75 ms and as -75 to +50 ms.
- **fig2g-symmetry-change-after-cs:** the criterion took "maximum change" as the largest absolute change without saying the legend leaves this open. I added the largest positive change as a second reading. I also named the open question of what time a change between two windows gets (their shared edge, or the centre of the later window). That choice decides whether a change across the CS counts as after it.
- **fig3-subset-larger-faster-protractions:** "a subset" was set to at least one cell. That threshold is the file's choice, not the paper's, and it is now marked as fixed here.
- **fig4-cells-with-three-issr-groups:** under the Methods reading of the middle group (within 1 SD), it overlaps the low and high groups between 0.5 and 1 SD. The criterion now says such protractions count in both.
- **figs6-cnn-bidirectional-around-cs:** the fixed window of 0 to 50 ms after the CS ignored the Figure S6A legend, which says the nuclei modulation starts before the CS. I added -50 to +50 ms as a second reading and stated the 10 ms bins.
- **fig7-contralateral-projections:** the criterion accepted nuclear *or* cortical labeling, but the paper reports both for injections outside medial Crus2. It now requires both.
- **figs7-glutamatergic-contralateral:** the statement had dropped the paper's hedge "likely". I restored it.

Every statistic is a result rather than a counting threshold. The expected values and tolerances match the paper. Each of the paper's main findings has a claim (the Highlights, symmetry, the spatial map, the effect of simple spike rate, the nuclei neurons, the optogenetics and the tracing). No claim comes from outside this paper.

**Still open (logged under `checks`):**
- The paper never defines a whisking epoch, its onset, or what makes an epoch "with CSs". This affects fig1d and the claims built on it, plus fig6. The readings in fig1d borrow numbers from other parts of the paper (200 ms, 500 ms, the 3° protraction threshold). They are labelled as readings, but they are not the paper's.
- Nothing in the paper says which of the archive's 233 units are its 127 Purkinje cells, whether the whisker traces are given separately for left and right, or whether each cell's electrode position is given (needed for fig2h).
- The archive's description does not list the nuclei neuron, optogenetic or tracing data, so those claims probably cannot be tested on this dataset.

As instructed, I changed only `claims/romano-2022.yaml` and did not commit or push.

## End of run

25 turns, 2 minutes, $1.00 at API prices, result: success.
