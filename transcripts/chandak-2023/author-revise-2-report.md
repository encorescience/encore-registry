I've handled every point in the round-2 report. No recorded outcome changed, and I propose one change for a third verification round. The final entry re-ran from a clean environment with 0 check errors in 665 s, and the conclusions match its numbers. Nothing is committed.

## Outcomes
The recorded outcomes are still 23 reproduced, 10 partially reproduced, 3 not reproduced and 1 blocked.

**Proposed change:** `supp6-manifolds-in-behaving-locusts`, from partially reproduced to **not reproduced**. The verifier is right:
- **Methods' baseline:** with the 1 s baseline the Methods give, neither part of the criterion holds. The first variance is 24.19% against a lower limit of 24.84, and the OFF separation falls after training.
- **Extra check:** I also ran the script's smoothing and its baseline separately. All four variances match only with both together, and the OFF part fails in every version.

## Corrected or added
- **PNs 53 to 60:** the statement that no outcome changes without them was false. The Figure 3a variance rises to 33.32%, above its limit of 33%, so that claim would become partially reproduced. The notebook now prints this check, and the text and the critical finding say so.
- **Supplementary Figure 8:** the text no longer says each panel used a different calculation. It now discusses the authors' stored values and says three of the four values miss the printed ones, not two.
- **Other wording:** I corrected the text on the palp windows, the 0.42 of Supplementary Figure 5a, the Figure 9 clusters and the results that appear only with the authors' code.
- **Dataset description:** the notebook now prints the deposit's two `.rtf` files, which confirms that they do not describe the variables.
- **Record:** round 2 is recorded for all 37 claims, along with the verifier's agreement on the critical finding. I added one new finding at the end, on the Supplementary Figure 6 script differing from the Methods.

## Not done, and why
- **`supp1d-repeated-presentation` stays blocked.** I tried the paper's Source Data file again. The publisher's site returned errors, and Europe PMC timed out after the folders for Figures 1 to 6. The notes say that this was done outside the notebook and that the verifier could not check it.
- **Figure 6a values are still those of the 4 s window.** The protocol asks for the first matching reading, and the notes now say so.
- **No new reader questions.** The verifier found no misreading that changes a test. The questions on Figure 1f and the "eight paradigms" slip were already in `questions/chandak-2023.yaml`, and the Figure 1f notes now point there.
