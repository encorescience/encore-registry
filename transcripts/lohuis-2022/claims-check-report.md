## Check of `claims/lohuis-2022.yaml`

**Checker result:** `claims/lohuis-2022.yaml: 25 claims, 24 quotes, 12 statistical values, 0 problems`. Before my edits it also passed with 0 problems and 9 statistical values.

### Changes, by claim
- **behavior-lateralized-licks:** the source said Results paragraph 2, but the sentence ends paragraph 1. I fixed that and added a reading that counts catch-trial false alarms as spout errors, because the paper never defines the denominator.
- **fig1e-more-responsive-in-trained:** the source is now Results paragraph 2 (it said paragraph 3).
- **fig2-no-laterality:**
  - The statement now also covers the Figure 2 finding that the rise in responsive neurons holds in both pairings. The criterion already tested this.
  - The source is now the Figure 2 legend, which is where the quote comes from.
  - I added the four chi-square results with p < 0.001 that were missing.
  - The legend does not name the test behind BF = 0.35, and the criterion now says so.
- **fig3-encoding-model-fit:** the two readings of the explained-variance window were the same reading. Reading (b) is now EV over all bins from -0.5 to 2 s, as the Methods describe.
- **fig3e-mixed-selectivity:** the text extracted from Figure 3E holds seven region percentages. Only three of them can be placed using the Figure 3H legend; the note says so.
- **table1-decoding-accuracy:** the criterion sets each tolerance to half the interquartile range in Table 1, but five of the six values did not follow that rule (auditory, modality, reward, frequency and orientation). I recomputed them.
- **fig4i-decision-before-response:**
  - I removed the statistics entry. "p < 0.05, Benjamini-Yekutieli corrected" is the significance level from the Methods, not a result reported for this finding.
  - I gave the reason for the 50 ms tolerance: it is one step of the sliding window.
- **fig6-ppc-silencing-effective:**
  - The criterion used "deepest third of depths", which the paper does not give. The paper also does not say what the V1 baseline is. Both are now named as open, with readings.
  - I noted that the Methods give 20 Hz pulses and the Figure 6D legend gives 25 Hz.
- **fig7a-ppc-inactivation-no-effect** and **fig10-conflict-choice-unchanged:** the criteria now say that the expected Bayes factors and effect sizes are reported, and the absence rule decides the outcome.
- **fig8-psychometric-unaffected:**
  - The statement now adds that the paper also found no evidence for absence of an effect on the parameters.
  - I removed a reading of the parameter labels that named a quantity outside the eight parameters the Methods say Figure 8 shows.
  - I added the hit-rate comparison from Figure 8A, which the statement covers.
- **fig9b-history-predicts-choice:** added Cohen's d for the trial number model (0.67) and the sensory history model (1.34).
- **fig9c-choice-weights:** noted that the Methods and the Figure 9A key code the last-lick regressor in opposite ways.
- **fig9d-h-history-not-ppc-dependent:** the Figure 9F legend does not name which model is used; this is now named as open.
- **fig10-conflict-choice-unchanged:** added the visual-choice Cohen's d (-0.404) and the two photostimulation median reaction times (255 and 390 ms). Noted that the legend does not say the t-tests are paired.

### Open
- **Figure 3E regions:** where four of the seven Venn percentages belong is still unknown. No PDF renderer was available in this run, so I could not look at the figure.
- **Shared method details:** the scale of the Bayesian t-test prior and how the signal detection model is fitted are not fixed by the paper. The readings named in the file's opening comment still apply.
- **No claim:** Figure 6G (V1 inactivation is more effective in deep layers) and Figure 3G (explained variance by cortical depth) have no claim. Both are secondary findings.

**Ready:** yes. The `checks` entry is added with `ready: true`. Nothing is committed or pushed.
