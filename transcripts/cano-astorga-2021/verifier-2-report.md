# Verifier report, round 2

I read the notebook, helper module, claims file, attempt record and README. I did not re-run the notebook or download data. The supplement is in my materials this time. I extracted its text and Supplementary Figure 4 from the PDF.

## 1. Outcomes and assumptions

I agree with all 32 outcomes: 1 reproduced, 7 partially reproduced, 3 not reproduced, 21 blocked (all `data_missing`). I counted these from the claims file and the attempt record. The ids match one to one, and every output the record names exists in the notebook.

**Outcomes marked `assumed: true`.** There are six. Each assumption is stated and reasonable.

| Claim | Assumption | Effect on the outcome |
|---|---|---|
| table2-density-overall | Frame A; AB1-S2 left out | Decides it. With AB1-S2 over its whole depth the values are 0.486 and 0.468, outside tolerance. Over its segmented depth they are 0.495 and 0.492, inside (cell 19). |
| supptable1-density-by-case | Same | Frame C without artifact correction gives 3 of 5, which would be partial (cell 22). |
| supptable1-counts-by-case | Frame A | Frame B gives 2 of 3, which would be partial (cell 25). |
| supptable1-nearest-neighbor-by-case | Frame A; AB1-S2 left out | With AB1-S2, all five available cases pass under one reading (cell 31). |
| fig8ab-sas-distribution-as-vs-ss | Which faces exclude | With the high faces excluding, biopsy P = 0.040 and the claim would be **reproduced** (cell 53). |
| fig8c-as-size-same-autopsy-biopsy | Mann-Whitney test on case means | On single synapses the claim would be not reproduced (cell 56). |

- For fig8ab, cell 54 and the record say the biopsy half "depends on the assumed frame". They do not say that the outcome would change to reproduced. The other sensitive claims do say so, and this one should too.
- The five tested outcomes without the flag do not change with the frame. Leaving the flag off is correct.

**Claims file.**
- I found no misreading of the paper.
- All its quotes are in the paper's text.
- Its case values, and those typed into the notebook, agree with Supplementary Tables 1 to 4.
- `target-as-ss-ratio` still has no criterion, and `targets-overall-as-spines-ss-shafts` has no outcome rule. Both are blocked, so no outcome is affected.

## 2. Sentences the outputs do not support

None of these changes an outcome.

1. **Wrong number.** Cell 27: "The dataset has 2 of the 5 biopsy cases, and 3 of their 14 stacks." The record's note on `table2-density-autopsy-lower` says "3 of 14 stacks". It should be 15. The paper has 22 stacks and 7 are autopsy, or equally 5 biopsy cases with 3 stacks each.
2. **Incomplete.** Cell 29: "The two biopsy cases do not show the paper's direction".
   - This holds for density without AB1-S2 (0.515 against 0.499) and for neighbours among counted synapses.
   - With AB1-S2, density is 0.477 against 0.499, which is the paper's direction (cell 28).
   - Among all synapses the distances are 722.9 and 721.8 nm, in the paper's direction by 1 nm.
   - The record's density note has the same gap. It quotes 0.477 and then says that 0.499 does not show the direction.
3. **Stronger than the check.** Cell 4: "No synapse appears in two stacks." README: "no synapse is in two stacks". Cell 3 shows only that no two rows have identical centroids. That rules out copied rows, not a synapse imaged in two overlapping stacks with different coordinates.
4. **Combination not shown.** Cell 51: "for every way of counting and both measures". The record says "under every frame and both measures". Cell 50 varies the frame for `sas` only, and shows `mid` in frame A only.
5. **Measure not named.** Cell 51: "under reading (a) H18 AS and H38 SS are within, and under (b) H18 AS only". This is true of `sas`. For `mid`, AB2 AS and AB3 AS are within under (a), and AB3 SS also under (b) (cell 50).
6. **Undercount.** Cell 61: "25 notes in Spanish by the annotators, 13 of them asking for a review". The code searches for "revis" and misses "revísala mejor" (Asymmetric 56). The count is at least 14 (cell 11).
7. **Broader than the evidence.** Cell 61, README and finding 3: the files are "not the finished segmentations behind the paper".
   - The outputs show this for AB1, which has fewer synapses than the paper counted. They support it strongly for H38, through the notes.
   - For AB2, AB3 and H18 it is an inference. AB2 has more counted synapses than the paper.
8. **Thin support in part.** Cell 44: "in 7 of 10 stacks under reading (a), K above it at larger distances". The count is right, but in AB3-S2 and H18-S1 the departure is at one distance of 101 (cell 41).

All other numbers in the "Result" conclusions, Summary, README and notes match the outputs. The reading of Supplementary Figure 4 in cell 44 is fair: I read the G envelope at 500 nm as about 0.1 to 0.4.

**My round-1 reasons.** The record states them faithfully for all 32 claims, including where I agreed "by the letter of the criterion only". Two responses cite problems 6 and 9, whose text is not in the reasons beside them. A reader needs my report to follow those.

## 3. Round-1 points

| Point | Status |
|---|---|
| 1. Outcomes left in the notebook | Acknowledged in the record. It cannot be undone, so round 1 was not blind. |
| 2. Randomness rule | Resolved as far as the data allow. Cell 43 passes simulated synapses through the counting rule; 33%, 7% and 4% fit. The text says the rule cannot decide the paper's finding. The author's correction of my figure for reading (a) is supported by the output. |
| 3. Mann-Whitney test with 3 and 2 cases | Resolved (cells 56 and 57). |
| 4. AB1-S2 | Resolved. The sparse segmented part is reported and a variant added (cells 9, 15 and 19). |
| 5. Few symmetric synapses | Resolved. Tests without AB2 and an interval are added (cells 35, 47 and 53). |
| 6. Frame sensitivity | Resolved for density and counts. |
| 7. Image position | Mostly resolved. Cell 16 shows changes of at most 6 synapses. In AB2-S1 the y bounds cross, so the four corners do not bracket the true position there. AB2 is far enough from its limit that this is unlikely to matter. |
| 8. Area measure | Resolved as far as possible. Ring and cap tests are added (cell 7). My cap came out too large and the author's most curved ones too small. The shapes differed, and I did not re-test. |
| 9. Uneven handling of incomplete samples | Resolved. The autopsy means are compared with their tolerances, and the reason for blocking is given. |
| 10. Claims file gaps | Unchanged, with no effect on an outcome. |
| Supplement values not checked | Resolved in this round. |

**What remains that bears on a conclusion**
- The "reproduced" density outcome depends on not counting the empty part of AB1-S2, and it sits near the lower limit.
- The spatial outcome follows a rule that random data also fail, so it is not evidence against the paper.
- The autopsy AS against SS results rest on AB2, which has 33 of the 44 SS.
- The fig8c outcome rests on a test that could not have found a difference.
- The fig8ab outcome changes with the excluding faces, and this should be said outright.

The first four are disclosed in the notebook and the record.

## 4. Findings rated `critical`

No finding is rated `critical`. Four are `major` (1 to 4), two are `minor` (5 and 6), and five are questions to the authors without a rating.

I would not raise any of them. The two closest are:
- **Finding 1** (AB1-S2 segmented in half its depth, cell 9): the output shows it. Its text says that nothing in the files declares the stack unfinished, which is close to the `critical` definition. The gap is evident from the positions and from 56 synapses against 194 or more in the other stacks, so `major` is right.
- **Finding 2** (few symmetric synapses, cell 10): the output shows it. An AS:SS ratio taken from these files would come out wrong. However, the cause is not established, and 2 SS among 500 in AB1 is conspicuous, so `major` is right.

Two smaller points on the other findings:
- **Finding 5** says the data descriptor has 10 stacks. That is stated only in the text of cell 4. Cell 13 prints the description's 9 and the 10 stacks in the files.
- **Finding 6** names no output. Cells 3 and 5 support most of it, but no output tests the front and back distances.
