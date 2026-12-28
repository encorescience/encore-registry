Round 1 of the revision is done. The entry re-runs cleanly in about 7 minutes, the check gives 0 errors, and the conclusions match the new outputs. Nothing is committed.

## Outcomes
No outcome changed, and the verifier agreed with all 37: 20 reproduced, 5 partially reproduced, 1 not reproduced and 11 blocked. For the three claims that need only E8 or E9, the verifier gave the block reason as `data_missing`. I kept `other`, because the entry check refuses `data_missing` when the claims file marks a claim `elsewhere`. The responses in the record say so.

## Corrected
- **Equal-precision claims:** the conclusions, summary and README now say that both outcomes depend on leaving out the code's 0.001 likelihood floor. They also give the outcome with the floor, and the notebook says that both readings were run before one was chosen.
- **"Accounts well" claims (Figure 3B, Figure 2 supplement, Figure 4A for E7):** these are now marked as holding on the lenient reading only. A new comparison shows that worse-fitting models also pass that reading in E1 to E6.
- **Saturating stand-in for the Sims cost:** it is now fitted from better starting points and respects its nested limit of 2 AIC points. Its mean AIC difference moved from -0.74 to -0.78, and the claim stays blocked.
- **Smaller fixes:**
  - The helper's description had the main likelihood reading backwards.
  - The finely integrated column no longer copies the stand-in's main fits.
  - The two peak conclusions are now removed at handover.
  - The finding on the likelihood floor no longer overstates the match.

## Added
- **Deposit:** the zip's file list and the four code functions the verifier asked for. None of the Matlab files names Sims.
- **AIC misses:** differences for each subject show that neither miss comes from a few subjects. For the fixed-resource model, the three largest values must be left out before the mean is within tolerance.
- **Nesting check:** the non-parametric fit is better than the rational fit in all 74 subjects.
- **Table 2:** without the subject at the upper bound, lambda in E7 comes within tolerance, while E1 stays outside.
- **Figure 6:** no threshold gets any resource once lambda exceeds 0.0168. The script types the figure's two points in as 1.025 and 0.96, close to the 1.015 and 0.949 found with its lambda of 0.0082. This supports a misprint of 0.08 in the legend.

## Not done
- The E2 parameter mismatch, the larger fixed-resource difference and the opposite sign against the equal-precision power law are still unexplained.
- I could not compare the figures with the published panels, as no PDF was supplied.
- I added no question for a reader, because the verifier found no misreading that changes an outcome.
