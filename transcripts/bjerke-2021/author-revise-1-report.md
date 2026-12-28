The round-1 revision of `bjerke-2021-01` is finished. The full re-run passes with 0 errors in about 2.5 minutes, the conclusions match the new numbers, and the handover package for round 2 is built. Nothing is committed.

## Outcomes
No outcome changed. The verifier agreed with all 57: 46 reproduced, 3 partially reproduced, 2 not reproduced and 6 blocked. The round is recorded under `verifications`, with its reasons quoted or closely paraphrased and a reply for each claim.

## Corrected or added
- **Gradients (problems 1 to 3):**
  - Every reading now shows its size, and Spearman readings their rho and p. The number of animals behind each level is printed, and the test is repeated with a minimum of 1 to 4 animals per level.
  - Both postrhinal outcomes depend on edge levels averaged from few animals. The mouse increase is hidden by one level that comes from two of the four mice. The rat decrease appears once each level has at least three rats.
  - I kept every level because the Methods name no exclusion. The mouse result is now stated to be of low confidence.
  - The count of "21 of 32 readings reproduced" for the mouse overstated support. With both regions judged by the same measure, 8 reproduce the claim, 17 do so in part and 7 do not.
- **Kim et al. comparison (5, 6, 8):**
  - The conclusion now gives the signed differences: 2.1%, 19.3% and 1.4%, where the paper says 41%, 35% and 21%.
  - The overwritten column is fixed.
  - A variant maps 7 more regions by hand.
- **Literature comparison (4):** the conclusion now says this is weak evidence and does not support the paper's 19/13 split. The notebook shows what a random order would give.
- **Parahippocampal order (7):** the conclusion now opens with the failure of the strict order in both species. I added a question for a reader in `questions/bjerke-2021.yaml`.
- **Variant without corrections (9):** it now undoes every corrected cell. No outcome changed under it.
- **Other output requested:**
  - Counts per section and side for rat 25205 are printed.
  - Mouse volumes match Table S1, except for the medial thalamic group. Table S1 prints 2.08 mm³ and the file has 2.017, which I recorded as a new finding at the end of the list.

## Not done
- **Rat volumes:** I did not check them against an outside source. They are only shown to be consistent with the section areas.
- **Figure 6 and Figure S1:** the gradient rows were not compared with Figure 6, which was not available. The new section counts were not compared with the bars of Figure S1, because the paper does not print their values.
- **Problem 10:** it needed no change, as the notebook already says that these claims start from the authors' own counts.
- **Critical findings:** none is rated `critical`, so round 2 has none to review.
