**Checker result:** `claims/baker-2024.yaml: 20 claims, 20 quotes, 0 statistical values, 0 problems`. That is after my changes; before them it read 19 claims, 0 problems.

I checked the methods details against the paper's code (bakerdh/colourdippers, commit ae68dfa, `manuscript.qmd`). Most of what the file attributes to the code is correct: the facilitation measure (zero pedestal against the third pedestal), the regressions over the highest four pedestals, the summation measure, the Experiment 2 slope averages and the zero-pedestal copies. I did not open any data.

**Changes, by claim**
- **Opening comment and `fig7-bayesian-omega`:** The file said the code (100,000 samples) disagrees with the Methods (over 1 million) and treated the code's number as a variant. That was wrong. The code draws 1,000,320 samples over 64 chains and keeps one in ten, which is exactly what the Methods say ("over 1 million ... retained 10%"). I removed the variant.
- **`fig4a-achromatic-dipper-pattern`:** The test for the dipper shape is not in the paper, so I now label it as the reader's own reading. I also noted that the code enters the pedestals as 12, 18, 24 and 30 dB; this changes the slope by under 0.5% and cannot change the outcome.
- **`fig4def-psychometric-slopes`:** The paper does not say which arrangement gives the slope at detection threshold. I added the possible readings: monocular, binocular, or the mean of the two.
- **`fig6b-disc-slopes`:** The statement says the disc slopes follow "a similar pattern" to gratings, but the criterion never tested that. The paper gives no measure for it, so it is now described, not judged.
- **`table1-simplex-s-exponents`:** The statement said the high p compensates for the low m. The paper only says it "is likely to be compensating", so I put the hedge back.
- **New claim `summation-range-all-stimuli`:** No claim covered the Discussion finding that the summation ratio fell between sqrt(2) and 2 for all four stimuli, higher for chromatic stimuli but short of 2. The range is the paper's own bound, so it is not widened.

**Still open**
- **`figa3-disc-one-participant`:** The paper gives no measure for P7 standing apart from the others. Both readings in the criterion, and the comparison with the achromatic group estimate, are the reader's choices.
- **`fig3-isoluminance-settings`:** The paper does not say how spread is measured, so both readings (range and standard deviation) stay.

**Ready:** yes. The `checks` entry is added with `ready: true`. Nothing was committed or pushed.
