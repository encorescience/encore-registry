The round-1 revision is done, and no outcome changed: the verifier agreed with all 18. The counts stay at 9 reproduced, 4 partially reproduced, 1 not reproduced and 4 blocked. The clean re-run passed, the entry's checks give 0 errors, and nothing is committed or pushed.

## Added analyses
- **Printed time constants (Supp. Fig. 4b):** they are not excluded by the data.
  - With a constant term in the equation, they fit within 3% of the best fit up to the peak, and within 3 to 15% up to the end of the stimulus.
  - Starting from zero, they fit at least 2.8 times worse.
  - Moving time zero one or two frames earlier does not change the outcome.
- **Selection effect (Supp. Fig. 4b):** pixels were sorted on the same trials that were then averaged. Noise with no response, sorted that way, accounts for 98.6% of the variance of the deposited trace. The noise model has two fitted values and is an assumption. It does not show there is no response, but the sub-second result is now described as weak evidence.
- **Shift directions (Fig. 3a):** in the brain rows without the damaged sensor tip, four or five of the six directions agree, which is still partial.
- **Other outputs requested:** the workbook header cells now confirm the block positions, and the pre-stimulus mean is printed for each mouse.

## Corrected or clarified
- **Significant pixels by direction (Fig. 5a):** still blocked, but the entry now says the paper's own counts fail the "more than 5% of pixels" condition for every mouse.
- **Pooled t-test (Fig. 5c):** the outcome depends on how values are pooled and which t-test is used, and directions within one animal are not independent.
- **pH sensitivity:** half of the criterion's combinations could not be run.
- **Histology:** the basis for placing the tract in V1 is stated, and two rows wrongly reported as showing the slit are fixed.
- **Findings:** two about the paper were added at the end of the list:
  - the selection effect above;
  - the mismatch between Supp. Fig. 4a and the Fig. 5b counts.

  Finding 12, on the exponential fit, was reworded to match the new result.
- **Question for a reader:** the claims file says the ± at pH 4.01 cannot be an SD, but the data show it is. I asked about this in `questions/horiuchi-2020.yaml` and left the claim unchanged.

## Not done
- **Needs data that are not deposited:** the brain border, trial-level tests, thresholds from all three saline experiments, and a direct test of the selection effect.
- **V1 placement:** I did not compare the section with an atlas, so this remains an assumption.
- **Critical findings:** none are rated critical, so round 2 has none to review.
