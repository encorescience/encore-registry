**Ready for an attempt (`ready: true`).** I checked `claims/koloski-2024.yaml` against the paper's text and its linked code, at the commit the file cites. The checker's result after my edits:

`claims/koloski-2024.yaml: 33 claims, 32 quotes, 26 statistical values, 0 problems`

**Changes to the header**
- **N1 (trials and choice):** the script that exports trials for the computational model also counts a trial as small when port 2 was entered at all. The file had named only `DD_FTgranger.m`.
- **N5 (normalization):** at long delays the pre-trial baseline falls outside the reward-locked epoch, and this is now stated. The variant that follows the code's full chain is corrected to match the code.

**Changes by claim**
- **`fig1b-delay-effect`:** added that the 82 error degrees of freedom imply 66 of 72 filled subject by delay cells.
- **`fig2b-trial-type-effect`:** the direction of the main effect is now marked as inferred, since the paper prints only F and p.
- **`fig2c-lofc-small-stable`:** the criterion accepted a rise of any size, but the paper says no substantial change or a slight increase. Rises and falls now have the same limit.
- **`fig3b-wpli-choice-positive`:** removed the p ≤ 0.05 statistic, which is a selection threshold and not a result.
- **`table2-significant-pairs`:** noted that Table 2 prints no p-value between 0.099 and 1.000. I recounted the 25 pairs and the per-electrode counts used in `fig3b-network-hubs`, and both hold.
- **`fig4b-posterior-predictive`:** subject is now a blocking factor, which gives the printed 109 degrees of freedom. Delay is now marked as an assumed factor.
- **`fig4c-subjective-value-crossover`:** averaging over subjects is now marked as an assumption. The file had cited a figure that nobody saw.
- **`subjective-value-model-beats-delay`:** added the missing finding that this model accounts for more variance than the other two. Also noted what the printed AIC and BIC imply about the number of observations.
- **`fig6a-stimulation-no-trial-number-effect`:** noted that the printed p = 0.645 does not follow from its F without a sphericity correction.
- **`fig6-recovery-similar-to-baseline`:** new claim. The paper gives no test for this finding, so using its follow-up t-test is marked as an assumption.

**Still open**
- The supplement and the figures were not available, so the full model tables and all panels are unchecked.
- The Methods z-score "over time", while the code uses a pre-reward baseline. The file follows the code because a whole-epoch z-score cannot produce the reported 5.19 difference.
- For the beta comparison, the printed t(34) = 2.14 and p = 0.006 do not agree with each other.
- The paper does not say how the behavioral AIC was combined over rats, which sessions were fitted, or how many observations lie behind the AIC of 391.3.
- The limits for partial outcomes and for words such as "several" are the file's own, as its header says.

Nothing was committed or pushed.
