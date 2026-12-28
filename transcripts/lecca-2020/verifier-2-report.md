# Verifier report, round 2: lecca-2020-01

Cell numbers are 0-based indices in the current notebook. I read printed outputs only and did not open the data.

## 1. Outcomes and assumptions

The claims file has 40 claims and the attempt record has 40 outcomes: 19 reproduced, 9 partially_reproduced, 2 not_reproduced and 10 blocked (all data_missing). The Summary (cell 140) and the README table agree with the record on every claim.

**I agree with all 40 outcomes.** These need a comment:

| Claim | Comment |
|---|---|
| fig1c-speed-changes | Agree. Action-locking is outside tolerance under both baseline readings, which is enough for partial. The runaway miss is less firm than stated (section 2, item 1). |
| figs1a-shadow-strategy | Agree with the change to partial. The 0.30 border is chosen on the printed number of trials outside, without using the strategy. That is reasonable and stated. |
| fig2b-action-locking-decrease, fig2b-auc-runaway-larger | Agree on the evidence shown. A baseline closer to the Methods is available and was not run (section 3, item 1). |
| figs4b-response-categories | Agree. No baseline named in the criterion makes excited/inhibited the largest group (cell 72). The outcome rests on the -2 to 0 s baseline, which I accept (see the claims file point below). |
| figs4c-single-trial-reliability | Agree under the -2 to 0 s baseline. With the baseline before the looming, neither mean is in tolerance (40.93 and 22.89, cell 78, using all three action-locking epochs). The note does not say so. |
| fig3c-clusters-3-6-pre-action | Agree. Under the authors' numbering rule, four of five seeds would give partial (cell 94). The note describes the exchange of numbers but not that consequence. |
| fig4d-clusters-3-6-predict, fig4d-other-clusters-after-action | Agree under the claim's seed. Both are fragile and marked `seed_sensitive`. |
| 10 blocked claims | Agree with data_missing. The words searched occur in no parsed file and in no readable string of the two binary files (cell 115). |

**Assumptions**
- All 18 outcomes with `assumed: true` state their assumption, and each one is reasonable.
- fig2b-runaway-increase and figs2b-pre-onset-auc-similar call their trial set "an assumption" in the deviations but lack `assumed: true`. The two sister claims with the same text have it.

**Claims file: one place where it misses a reading of the paper**
- In round 1 I said I found no misreading. I now report one, in the criterion of figs4b-response-categories, which figs4c-single-trial-reliability inherits.
- The criterion offers only baselines before the looming. The Methods (Analysis, paragraph 3) classify cells "by comparing the fluorescence Ca2+ signals of individual cells before and after a given event, using 2 s time span".
- That supports 2 s before the behaviour as a reading of the paper itself. The record presents this baseline as coming only from the dataset's sheets. It should cite the sentence.

## 2. Sentences the outputs do not support

**Bearing on a conclusion or its strength**

1. **fig1c, cell 15 and the record.**
   - Cell 15: "its peak speeds are not those of the first trials with a track, smoothed or not". The record says the same, "with no smoothing or with averages over up to 21 frames", and the response to round 1 says it holds "under any of these".
   - Cell 14 shows POD165 at 2.50 in both the table and the track.
   - Smoothed or re-limited peaks are printed only as means over mice, never per mouse.
   - Some of those means are within 4.1 ± 0.56: 3.85 and 3.63 with 15 frames, and 4.57 under reading (b) with a limit of 8. "The sizes from the raw tracks do not match" therefore depends on these choices for runaway.
2. **fig4d-clusters-3-6-predict, record note.** "With partly blank trials dropped cluster 6 is above chance under all seeds and cluster 3 under none."
   - This is true only with the intercept at the start of the epoch. With the intercept at the action, no cluster passes under any seed (cell 102).
   - Cell 103 states this correctly; the note omits it.
3. **fig4c, cell 98.** "corrected p ≤ 0.0021), under all five seeds". The bound holds for the claim's seed only. Seed +2000 gives q = 0.0075 (cell 97).
4. **fig3c-eight-clusters, cell 83, the record's note and finding 16.** "The authors' own seed gives 8, as printed."
   - The authors' code in cell 82 sets `np.random.seed(1)` after the number of clusters has been read from the saved silhouette scores. The cell that computes those scores shows no seed.
   - Seed 1 is therefore the seed of their final fit, not shown to be that of their choice of 8.
5. **Finding 3 and cell 36.** Cell 36: "The files have 1.5 s before it". This is incomplete (section 3, item 1).

**Overstated or not printed**

6. **Finding 7, cells 120 and 140.** "The printed reliability of 38% follows from the flags". No cell computes reliability from the flags. The outputs give 37.59% from a 1.5 SD threshold and 38.006% from the deposited values (cell 78).
7. **fig4c, record note.** "the values printed in the authors' notebook". No output shows the authors' accuracies.
8. **Finding 5, cells 116 and 140, and the figs4g note.** "None of the 24 files gives the position or the cluster".
   - The tables of two binary files were not read, and this caveat is missing here.
   - Cell 117 looks for columns with a value per cell in four Prism files only.
   - The sheet 'Cluster ID and mouse contributi' (listed in cell 131) is never shown.
9. **figs4h, record note and response.** "there are no tracks for them" and no "speed for the miniscope mice". Neither is printed. "Speed" was not a search word, and the table names of 'Analysis LHb Ensembles.pzfx' are not listed in full.
10. **Cell 4.** Table and track blocks "part in two" places. Cell 3 shows two more in POD198: trial 4 is labelled "E" on the block and AL in the table, and trial 9 is "F" on the block and R in the table. Trial 4 is that mouse's only action-locking trial and is used in fig1c, fig1d and figs1a.
11. **fig1d-distance-strategy, cell 20 and the record.** "69 of the 79 trials". At the looming, which includes the quoted chi2 = 18.49, the counts sum to 67 (cell 19), as two positions are missing (cell 17).
12. **README.** "the per-cell baselines equal those written in the sheets". Cell 8 checks the first cell of the runaway sheet only.
13. **Finding 1, cells 108 and 140.** "130.9 on average for the nearest other pair". Cell 109 compares runaway column 71 with the other action-locking traces, not all pairs.
14. **Cell 95.** Clusters 3 and 6 "have the largest such differences". This holds only for differences towards action-locking. Cluster 1 differs by -1.93, more than cluster 6 (1.75).
15. **Finding 13.** The quoted note on POD521 continues "(not in the analysis so far" (cell 133). The finding leaves that out.

I found no other unsupported numbers in the "**Result:" cells, the Summary, the README or the record's notes.

**My round-1 reasons.** The record states them faithfully, close to my wording, with my numbers and the problem references. figs1a is correctly marked `agrees: false`. Two small omissions:
- Problem 4 (traces of doubtful identity) is attached to fig2b-auc-runaway-larger but not to fig2b-action-locking-decrease, whose all-trials baselines it also covers.
- The per-mouse accuracies of problem 8 are left out.

## 3. Round-1 points

| Point | Status |
|---|---|
| 1. Incomplete search | Resolved for the frontal, Jaws and firing-rate data. For positions, clusters and locomotion, the wording in items 8 and 9 remains. |
| 2. Baseline and biased subset | Partly resolved. The bias is stated and the unmatched traces are listed. The baseline can be improved (item 1 below). |
| 3. Tracks against the authors' table | Shown in more detail but unexplained. It is now a question for the authors, which is acceptable once section 2, item 1 is corrected. |
| 4. Onset traces of doubtful identity | Resolved as far as the files allow. The effect is shown (p = 0.155 and 0.047, cell 45). |
| 5. Single-cell baseline | Resolved. The baseline before the looming was run. |
| 6. Cluster numbering | Resolved. The authors' rule is shown for the cluster claims, and no outcome changes under the claim's seed. |
| 7. Shadow borders | Resolved. |
| 8. Dependence between cells in decoding | Resolved. The trial-level shuffle gives p 0.031 to 0.048 for the first epoch, and the text calls the evidence weak. |
| 9. ANOVA time points | Resolved (71 points). |
| 10. Seeds for the other readings | Resolved. |
| 11. Nest estimate | Resolved. Two variants were added. |

**What remains that bears on a conclusion**

1. **A longer baseline before the looming exists for many matched trials.** I missed this in round 1.
   - The onset-aligned traces start 3 s before the behaviour. A matched trial with reaction time r therefore holds 3 - r s before the looming.
   - By the reaction times in cell 6, this exceeds 1.5 s in 12 of 15 action-locking and 27 of 46 runaway trials. It is at least 2.4 s in 9 of the 15 action-locking trials.
   - Using the longer of the two baselines per trial would come closer to the Methods. It could change fig2b-action-locking-decrease and fig2b-auc-runaway-larger, so it should be run or its absence stated.
2. **The sheet 'Cluster ID and mouse contributi' should be printed.** If it holds a label per cell, the criterion requires those labels for every cluster claim. If it holds counts, one line settles it.
3. **The POD198 label conflicts** (trials 4 and 9) should be stated, with fig1d and figs1a shown without those two trials.

## 4. Critical findings

One finding is rated `critical`: **number 1** (finding-shared-trial, cell 109).

- **Does the cell show it?** Yes, for the main statement. Runaway column 71 and action-locking column 52 agree over 867 samples at a shift of 1.33 s, to within 0.57 counts. Both traces are in 'Behavior ONSET' with correlation 1.000000.
- **What the cell does not show.** The "nearest other pair" wording is too wide (section 2, item 13). "Nothing in the files marks it" is only partly shown: cell 111 prints the header text of the runaway sheet, not of the action-locking sheet.
- **Is `critical` right?** Yes. One recording is deposited as two trials under opposite labels, and a user who takes the sheets as given would count it in both groups.
- **Versions.** It gives no `versions` or `fixed_in`, so there is nothing to check.

**Ratings I would change**
- **Finding 2** (finding-onset-labels, rated major): I would rate it `critical`. Cell 111 shows action-locking column 53 is the same recording as a looming trace labelled runaway, and runaway column 71 the same as one labelled action-locking. That is data under conflicting labels with no mark in the sheets. It could also be merged with finding 1, as both involve column 71.
- **Finding 8** (finding-swapped-titles, rated major): I would rate it `minor`. The swap is evident from the values (cell 123).
