The claims file is fit for an attempt (`ready: true`), after the corrections below. Only `claims/kanitscheider-2015.yaml` was edited; nothing is committed.

**Checker result:** `claims/kanitscheider-2015.yaml: 27 claims, 27 quotes, 0 statistical values, 0 problems`. The file also validates against the schema.

**Changes, by claim:**
- **Opening comment:** added that the Fig 6 counts are read as 30 to 280 ms after onset. The Fig 7C legend says its 250 ms panel starts 30 ms after onset and is identical to Fig 6 top-left.
- **fig6-asymptote-between-bounds:** the criterion said "under either reading" of the T = 900 decoder. It now says one reading is enough and both are shown, as the protocol's rule for readings requires.
- **fig6-decoder-gap-all-conditions:** the criterion also required each end of the 9% to 95% range to match within 10%. The protocol judges a reported range as the range widened by 10% of each bound, so it now does that and only reports the ends.
- **fig6-bc-50-150-trials** and **s7-other-decoders:** both now say their expected entries are the two ends of a range, judged together.
- **s5-shuffle-diag-cortical:** the statement claimed the direct estimators "converge with fewer trials" than the decoder. The paper says only that the results are "analogous" to Figs 4 and 5, so I restated it. The criterion had borrowed its test from the Fig 6 paragraph without saying so. It now names two readings as choices made here: an MSE comparison as in Figs 4 and 5 (using the S4 Fig ground truth), or the Fig 6 convergence comparison.
- **fig7c-50ms-low-counts:** added a reading that counts silent trials over the three no-noise stimuli (2,700 trials). Over the 1,800 trials of one condition, no whole number of trials gives 0.07% within the 10% tolerance, since one trial is 0.056%. Under that reading the tolerance is now one trial, with the reason given.
- **fig7c-50ms-bc-biased:** now says that the 10% band and using T = 600 to test "asymptotically unbiased" are choices made here.
- **fig4-ishuffle:** the paper does not define "gap". Added the difference of relative errors as a second reading next to the MSE ratio.
- **fig2bcd-population-size:** now says that its test of "roughly independent" of population size is a reading made here.

**Still open (recorded in `checks`):**
- **Figure readings:** the trial grids, the rad⁻² units and the 200 ms window were taken from figure images that are not under `paper/`, so I could not verify them.
- **Relative error:** reading it as sqrt(MSE)/I rests on the Results wording. The flattened Fig 2 legend shows "MSE / I", probably with the square root lost.
- **Percent correct:** the paper calls its conversion from Fisher information "known" but never gives it. Both readings stand until the deposited code is read.
- **Decoder details:** the deposited code sits among the dataset's files, which a reader does not open, so it was not read. The decoder's learning rate, initialization and stopping details are left to it.

Every main finding has a claim, and every claim comes from this paper.
