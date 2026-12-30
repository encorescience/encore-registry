**Verifier report, round 2: doi:10.1371/journal.pcbi.1011760 on ds004357 v1.0.1**

The claims file has 33 claims and the attempt record has 33 outcomes, all "reproduced". D = `reproduce_decoding.ipynb`, S = `reproduce_similarity.ipynb`; cell numbers are from this round.

## 1. Outcomes and assumptions

**I agree with all 33 outcomes.** I recomputed the group results from the accuracies now attached in D cell 113, using my own Bayes factor code. All feature and conjunction onsets, peaks, peak accuracies and counts of points with BF > 10 match the printed values. I did not recompute the interaction or time-generalisation Bayes factors.

These outcomes hold only under conditions, which the record states:

| Claim | Condition |
|---|---|
| fig2b-two-stages | Holds under the lenient reading (b) only; weak for orientation (D54). |
| disc-prolonged-decoding | Holds under reading (c) only, whose threshold is the registry's (D61). |
| fig4-no-orientation-interactions | Largest BF is 6.87 as recorded and 12.6 with the average reference (D78). |
| s6-interactions-20hz | Covers the five named interactions only (D84). |
| fig2a-central-occipital | Would be partially reproduced with the deposited reference and the code's neighbour count together (D47). |

**Assumptions.** No outcome is marked `assumed: true`. Dropping the round-1 assumption about the reference is justified by the outputs:
- The authors' searchlight results have 127 channels for all 16 participants (D13).
- Their decoding is nearer to the data as recorded in 10 of 10 participants, with a mean difference of 0.00026 against 0.00114 (D13).
- Their own accuracies give 0 of 36 pairs, with a largest BF of 7.23 (D78).

The record should also mention that the Methods say decoding used "the 128 electrodes". The recordings and the authors' searchlight results have 127. This does not overturn the conclusion.

**Claims file.** I found no misreading of the paper.

## 2. Sentences the numbers do not support

**Errors to correct**

1. **README table.** "…duration, single participants (12)" should be 13, and "Conjunctions of features… (9)" should be 8. The total of 33 is right.
2. **Record, finding 6.** "Running the scripts on the deposited epochs changes one outcome". The scripts use the neighbour count of 4. With the deposited reference that count puts one best channel at P5, outside both sets (D47). D48 itself says the claim "would be partially reproduced". So two outcomes change.
3. **Record, finding 8.** "No outcome here depends on these." This is true for the data as recorded. It is not true of the neighbour count when combined with the deposited reference (D47).
4. **Record, disc-prolonged-decoding note.** "the share of points with BF > 10 is 0.94 and 0.93". D61 prints 0.93 and 0.93. I get 100 of 108 points (0.926) for both.
5. **D62.** "93% or more of the points from 70 to 500 ms". Both shares are 92.6%, so "about 93%" would be right.
6. **D16.** "Every recording decodes the features with a peak near 100 ms… (spatial frequency, colour and contrast…)". The spatial frequency peak of sub-10 is at 168 ms (D15). Its colour and contrast peaks, at 112 and 96 ms, still support the shared clock.

**Wording to tighten**

7. **D55.** "Reading (b) is not met by chance alone here". For contrast, 12 of 31 pre-stimulus windows do meet it at one test stage (D54). The supported statement is that the real blocks have 15 to 110 such points, against at most 1.
8. **D10.** "Five recordings have a channel with a standard deviation of thousands of microvolts". Six exceed 1000 µV (sub-03, 06, 07, 09, 12, 15); five exceed 2000 (D9).
9. **D115.** The deposited reference gives "the same outcome for every claim here except fig4-no-orientation-interactions". This holds with the main neighbours only; the exception in D48 should be added.

The README could also say that the duration claim holds under one of three readings, as the notebook summary does. I found no unsupported sentence in the other "Result:" conclusions, the S summary or the remaining notes.

**My round-1 reasons.** All 33 are in the record word for word. The additions from my problems 1 to 4 are fair summaries. Their cell numbers follow the round-1 notebooks and no longer match, so the record should say so.

## 3. Round-1 points

| Point | Status |
|---|---|
| 1. Dependence on the reference | Resolved (D78, D79, D13) |
| 2. 20 Hz absences | Resolved (D84, D85) |
| 3. Lenient reading for the two stages | Resolved, apart from the wording in item 7 |
| 4. Registry threshold for duration | Resolved, apart from items 4 and 5 |
| 5. Chance rate of the Figure 3 rule | Resolved: 6% to 11% over five seeds (D58) |
| 6. sub-02 event rows | No change was needed |
| 7. Neighbour count of 4 | Resolved (D47) |
| 8. Two-fold split | Resolved by the record's account of `cosmo_chunkize`; the notebook prints no check, and it affects a variant only |
| 9. Approximate solver | Resolved, with the note below |
| 10. Pre-stimulus points | Resolved: times and BFs are printed (D17); the cause is untested, as stated |

**Note on point 9.** D12 prints identical differences at 100 and 148 ms, for sub-06 and again for sub-09. The code indexes the two times separately and I found no error, so this may be coincidence. Printing the number of differing trials at each time would settle it.

**Earlier limits**
- **Closed:** participant accuracies are attached, epochs are compared on 127 channels at nine times (lowest r 0.999925), and the FieldTrip neighbours are listed.
- **Still open:** I did not re-run the notebooks on the recordings, and the S1 to S8 image files were not supplied.

**What remains that bears on a conclusion:** no outcome needs to change. Findings 6 and 8 need correcting, because they understate what the deposited epochs change.

## 4. Critical findings

Only **finding 1** (the sub-02 `events.tsv`) is rated `critical`.

**The named cell shows it.** The output `finding-sub02-events` is D5, which prints:
- `events.tsv` lists sequences 0 to 59, while the authors' epochs hold 20 to 79.
- The stimulus rate in the authors' epochs agrees with the markers for all 60 sequences. For `events.tsv` it agrees for 0.55 of rows.
- The highest accuracy is 0.265 with the `events.tsv` labels and 0.355 with the authors' labels.
- The first recorded sequence has 220 of 256 markers. That these are the last 220 stimuli of the sequence before is inferred, not printed.

**"No feature can be decoded"** is well shown for spatial frequency, colour and contrast. It is not shown for orientation, which reaches only 0.27 and 0.262 even with the right labels.

**Versions.** D5 tests 1.0.1 only. D1 shows that 1.0.0 differs only in `CHANGES`, `README` and `dataset_description.json`, so the problem is in both versions. The finding should cite D1 for this. It gives no `fixed_in`, so there is no fixed version to check.

**Rating: `critical` is right.** The labels belong to other sequences, and an analysis that takes them as given comes out wrong for this participant. The table has 15,324 rows against 15,580 markers, which a careful user could notice. That mismatch does not reveal that the labels are wrong, and nothing in the dataset says so.
