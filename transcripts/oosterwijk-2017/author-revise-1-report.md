The round 1 revision is finished. Two outcomes changed, and every point in the report was either fixed or answered. `tools/entry.py all` passed in 91 minutes with no errors, and the conclusions match the numbers from that run. Nothing was committed or pushed.

The totals are now 13 reproduced, 12 partially reproduced, 6 not reproduced and 2 blocked.

## Outcomes that changed
- **`fig4-weight-regions`, partially reproduced to not reproduced.** The verifier was right that the first result came from comparing runs of unequal length. With equal lengths, 4 of 16 regions are present, and 8 are needed. In the old comparison, a run with permuted labels alone gives 10 regions. More regions appear as iterations are added, so this is held with little certainty.
- **`figs6-self-cross-uncorrelated`, not reproduced to reproduced.** With 3000 iterations p is 0.071, where 400 gave 0.033. This sits at the threshold: one of the five seeds gives p = 0.011, and all seeds pooled give 0.049. The record marks it as seed sensitive and keeps the verifier's different outcome.

## Added or corrected
- **Standard space:** maps now go through the transform from fMRIPrep's template to the FSL space of the masks. No Figure 5 outcome changed.
- **Cluster correction:** it now includes FSL's correction for degrees of freedom. FSL's code applies 1.031, not the 1.067 in the report; both are shown, and no outcome depends on it.
- **Other design readings:** these are now run for Figure 4 and Supplementary Figures 2, 3 and 7, and have p-values for Supplementary Figure 8. Across all claims, 16 outcomes depend on this choice.
- **`tables3-no-optimization-set-effect`:** the 13 against 7 test is run with each of the eight possible thirteenth subjects, and the result depends on which one it is. The outcome stays not reproduced, resting on the 12 against 8 split as a stated assumption.
- **`tables3-all-subjects-above-chance-self`:** no longer seed sensitive, because sub-08 is below chance under every seed.
- **Smaller points:** p-values print as below 1/N, and the variant with the code's order of steps has its own null. The notebooks now describe the mask, the folds and the distortion correction.

## Not done
- **100 000 iterations:** too long to run. This matters most for Figure 4.
- **Best settings in Supplementary Figure 2:** still unresolved, because subjects differ by more than the settings do. The ICA step was not run, since the paper does not say how FIX was trained.
- **Effect of the distortion correction:** not tested, as it would need the raw images preprocessed again.
- **Identity of the thirteenth subject:** I did not use the authors' printed ages and sexes, because the dataset's identifiers were shuffled for anonymity.
- **Questions file:** nothing added, as the verifier found no misreading that changes a criterion.
