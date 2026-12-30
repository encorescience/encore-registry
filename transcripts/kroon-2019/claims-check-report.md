I checked `claims/kroon-2019.yaml` against the paper and made eight corrections. The file is ready for an attempt (`ready: true`).

**Checker result** (before and after my edits): `claims/kroon-2019.yaml: 27 claims, 27 quotes, 24 statistical values, 0 problems`

**Changes, by claim**
- **fig1e, fig1f, fig1g:** the criteria said the repeated-measures ANOVA comes from these panels' legends. Those legends only give F(2,10). The criteria now say the test is taken from the Figure 1D legend, which names it.
- **fig2h-grm-in-sst:** the criterion cited the Methods for "superficial layers", but the Methods only say "selected cortical layers of interest". "Superficial" now cites Discussion, paragraph 1. The layers are named as open (layers 2 and 3, or layers 1 to 3). The comparison with PVALB and L1 cells now cites the Discussion's "lower abundance".
- **results-fs-no-correlation:** the paper gives no n for the Spearman test. The n of 6 is now marked as taken from Figure 4F.
- **fig5c-grm-in-pyr:** the 0.9 threshold for "virtually all" was called a standard choice, but it can change the outcome. It is now recorded as an open reading, alongside "above one half" for "most".
- **fig5g-sepsc-unchanged-anova:** the criterion picked frequency or amplitude by whichever came closer to the paper's F value. A claim of absence has to be judged on the paper's test as written, so it now tests frequency, as the legend says, with amplitude as a variant. It also notes that the paper doesn't explain why 13 of the 14 cells went into this test.
- **fig5j-eepsc-depression:** the criterion assumed the Bonferroni correction covered four comparisons, which the paper doesn't state. It now lists two readings: four comparisons (each bin against baseline) or ten (all pairs).
- **discussion-mc-mediate-inhibition:** the paper concludes that Martinotti cells mediate the extra inhibition onto pyramidal neurons, but only proposes the same for other interneurons. The statement now says that, and the source adds Discussion, paragraph 2.

Everything else matched the paper: the quotes, statistics, n from degrees of freedom, expected values and tolerances, and the assignment of the unlabeled legends to figures. Every main finding has a claim, and none comes from outside the paper.

**Still open** (logged under `checks`)
- The Figure 5 legend letters disagree with how the Results and Methods cite the panels (5G against 5H for the evoked protocol). The file follows the legend, and this can't be settled without the PDF.
- The paper doesn't give the analysis windows, event detection settings, the threshold for a holding-current shift, the IPSP latency windows or how the membrane time constant was measured. The criteria name readings for each, but those readings are the file's own choices.
