# Verifier report, round 2: Prentice et al. 2016, DRYAD:1f1rc v1813

NB1 to NB7 are the seven notebooks, and [n] is the cell index in the current versions. I did not re-run anything or download the data. The claims file and the record both hold 47 claims. The record now states 30 reproduced, 8 partially reproduced, 8 not reproduced and 1 blocked. The README and the notebook summary tables match the record on every outcome.

## 1. Outcomes and assumptions

**I agree with all 47 stated outcomes.** The three that differed in round 1:

| Claim | Now | My view |
|---|---|---|
| fig7f-spike-count-distribution | not reproduced | Agree. All seven tree fits fail at k ≥ 19 (NB2 [23]). |
| fig9-ln-model-6-modes | partially reproduced | Agree. The best M is 25 and 20, against 60 for the data, over ten folds (NB3 [8]). It is marginal: 20, 25 and 30 differ by less than 0.001 under the full HMM, and two of four further seeds give 30. |
| fig9-checkerboard-50-modes | reproduced, assumed | I now agree, but only on the stated assumption. See below. |

**fig9-checkerboard-50-modes.**
- I checked the quoted passage in the paper. It ties the 50-mode checkerboard model to a fit on "the non-repeated data". It is about Figure 11, so it supports the choice for Figure 9 but does not prove it.
- On that reading both likelihoods peak at 60 over ten folds (NB3 [5]).
- The result is fragile. These readings fall outside 30 to 70:
  - single-bin folds with the full HMM (20);
  - ordinary folds on the whole recording (200, the edge of the grid);
  - repeats kept together, with the mixture (100);
  - two of the four further seeds with the full HMM (85), and one with the mixture (85).

**Assumptions (`assumed: true`, nine claims).** All are stated.

| Claims | Assumption | Reasonable? |
|---|---|---|
| fig6a | K-pairwise fitting algorithm | Yes. The order holds from 100 to 1600 steps in two splits (NB2 [8]). |
| fig9-checkerboard, fig9-ln | Block folds; for the checkerboard, also non-repeated data | Yes. |
| fig10-mode-types, union-intersection-size, radii, mode-polarity | Radius error by the formula; 3x3 kernel | Yes, as a reading of the supplement. The error is shown to be too small. Eq. 35 is a conditional statement in the noise-mode test, not about the radius error, so it is weaker support than Eq. 39. |
| fig10c-dipole-modes | 3x3 kernel | Yes. The outcome depends on it, and this is stated. |
| mode-temporal-profiles-slower | 3x3 kernel | **The flag looks wrong.** `rf.separable` takes the temporal profile before any smoothing, so the kernel does not enter this outcome. |

**A missing flag.** figs4-independent-modes-match-cells is blocked only because the formula's error leaves 4 independent modes. It rests on the same assumption as its neighbours but is not marked. I still agree with blocked.

**Claims file.** I found no plain misreading of the paper. Two gaps:
- fig4a-dwell-times does not list p/(1 − p).
- fig9-checkerboard-50-modes says the choice of data "is not said" and lists the whole recording first. It does not mention the Figure 11 passage.

## 2. Sentences against the printed outputs

**Not supported, or overstated:**

1. **Record, fig4a-dwell-times:** "The paper's numbers come from another formula." The outputs show only a match on the deposited fit (19.8 to 76.7 ms, NB1 [42]). NB1 [43] correctly says "probably".
2. **Record, fig3c-capacity-grows-faster:** "The effect has the paper's sign and is close to significance, so this is a weak failure."
   - NB1 [36] also prints the correlation for modes with an average count of 1 or more. It is −0.02 (p = 0.85) for start 0 and at most 0.10 over the five starts.
   - The weak rise therefore comes from the modes with an average count below 1. Neither the note nor NB1 [37] says so.
3. **Record, fig10-radii:** "The order fails in all five starts." Start 4 has no independent mode under the deciding error, and its median is `nan` (NB5 [15]). The order cannot be judged there. It does fail in all five starts under the bootstrap error.
4. **Record, fig10-radii, and NB5 [17]:** "neither the values nor the full order holds." The cell median (153 µm) is within tolerance. Three of the four values fail.
5. **Record, fig6b deviations:** "fits of 75 iterations are shown beside it." NB2 [11] prints no 75-iteration result for this claim. The values are computed in [5] but never shown.
6. **Record, figs2, and NB4 [8]:** the slope of "0.00" for the movie with repeats is offered as evidence of no growth. All three sizes peak at 20 modes, the lowest point of the grid (NB4 [7]), so that slope is uninformative. The best M for 150 cells sits at the same floor in all four fits of these two recordings.
7. **Record, figs2, and NB4 [8]:** "The best number of modes falls with the number of cells" is weak for the mixture. It rests on one 30-cell set, and the second repetition has a slope of +0.03 (NB4 [5]).
8. **Record, fig9-shuffled-1-mode:** "One mode is best in every fold … with folds of single bins … and under all five seeds." Per-fold results are printed only for the non-repeated and whole data (NB3 [11]). The others show averages only.
9. **NB1 [4]:** "The two stretches hold the same spikes to within one sample." The median over cells is 99.2%, but the lowest cell is 79.5% (NB1 [5]).
10. **Finding 1:** "count every bin twice." The sum is 180,001, not 180,002, and one word is counted once. "Almost every bin" would be exact.

**Omissions that a reader needs:**

- **Record, fig10-mode-types, and NB5 [13].** At 10 times the formula's error, all five counts are within tolerance (26, 7, 2, 15, 0), and the claim would be fully reproduced. The record gives the counts without saying this. The known-field test puts the error at 11 to 15 times too small, although the bootstrap on the real modes gives about 6 times.
- **README, fig9-checkerboard-50-modes.** The table shows "Reproduced" with no sign that it rests on an assumption and that other readings fail. None of the nine assumed outcomes is marked there.
- **Record, rare-words-share.** The criterion has no partial rule, and the note does not say so. For fig7f the same absence is given as the reason for not reproduced. The difference can be defended, since one of two expected values passes here, but it should be stated.
- **Record, fig6a.** "Matches its constraints" covers means and pairs. The spike-count distribution, also a constraint, is off by up to 0.27 in log ratio (NB2 [5]), and this is not mentioned.

I found no other unsupported sentence in the conclusions, summaries, README or notes.

**My round-1 reasons.** All 47 are in the record. Each opens with my table text word for word, and the outcomes match my report. The three `agrees: false` entries are the right ones. The appended "Problem n" text is a fair condensation. It drops two of my points that favoured the author: the repeat leakage was disclosed (problem 2), and my small-population check of the K-pairwise normalization came out well (problem 8).

## 3. Round-1 points

| Point | Status |
|---|---|
| 1. Radius error | Resolved. The bias is stated and tested, and a bootstrap reading is given for the claims that use the classes. |
| 2. Whole-recording grid | Resolved as far as possible. Ordinary folds still rise at 200 modes, and the leak explains it. The leak-free folds are flat from 70 to 130. |
| 3. LN grid | Resolved (25 added on all ten folds). |
| 4. Movie grid above 152 | Resolved (160 added). |
| 5. Reduced modes-against-cells run | Partly. The 30-cell optimum is now inside the grid. Sizes, repetitions and iterations are still reduced, and the added recordings hit the grid floor. |
| 6. Half the iterations | Resolved except for fig6b (item 5 above). |
| 7. Single-bin folds | Resolved, on three folds for the real data. |
| 8. K-pairwise convergence | Resolved. Shorter fits do not reverse the order. |
| 9. Random partition | Resolved, with the cause shown (NB6 [28]). |
| 10. Kernel | Resolved. |
| 11. Dwell-time formula | Resolved as a question to a reader. I could not see that file. |
| 12. Repeat onsets | Resolved (NB6 [12]). |
| 13. One-frame offset | Resolved (stated in NB3 and NB5). |

**What remains that bears on a conclusion:**

- **fig9-checkerboard-50-modes** depends on the data, folds and likelihood chosen.
- **fig9-ln-model-6-modes** sits at the "less than half" boundary.
- **fig10-mode-types** and **fig10-union-intersection-size** depend on the size of the radius error. The first ranges from partial to fully reproduced. The second ranges from partial to not reproduced.
- **figs4-independent-modes-match-cells** also depends on it. It is blocked under the formula and would be reproduced under the bootstrap. At 10 times the formula's error it would not be reproduced (p = 0.01).
- **fig10c-dipole-modes** would be reproduced with the full kernel.
- **fig4a-dwell-times** would be partial if p/(1 − p) were accepted as a reading.

## 4. Critical findings

One finding is rated `critical`: **number 1**, the second presentation of the non-repeated movie is a copy of the first.

- **Shown by the outputs: yes, in NB1 [5].** The finding names `finding-duplicate-presentation`, which is the tag of that cell. The cell prints:
  - 387,205 and 386,891 spikes;
  - a median of 99.22% of spikes within 0.1 ms, using one shift for all cells;
  - a median of 0.0000 and a maximum of 0.002 when the second presentation is moved by 0.5 s;
  - word counts summing to 180,001 for 90,001 bins.
- **Corrections to the statement:** add the lowest cell (79.5%), and change "every bin twice" to "almost every bin".
- **Rating: `critical` is right.** One recording is deposited as two. The description says the movie "was presented twice", and nothing in the files says the second is a copy. The copy is also offset by 0.65 s from its listed start, which helps to hide it. Pooling the two would double-count the data, and comparing them would give false reproducibility. The description does say that only one presentation was used for analysis, which limits the harm but does not reveal the copy.
- **Versions:** the finding names only 1813, and the outputs show the problem there. It gives no `fixed_in`, so there is nothing to check.

No other finding is rated `critical`, and I would not raise any. Finding 2, the checkerboard fit that does not match its recording, is correctly `major`: the mismatch of 115 against 155 cells is visible to a user.
