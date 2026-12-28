I made five corrections to `claims/ihlefeld-2019.yaml`, and I've marked it ready for an attempt.

**Checker:** before and after my edits it reports `claims/ihlefeld-2019.yaml: 18 claims, 17 quotes, 10 statistical values, 0 problems`. The text file is `paper/10.7554-elife.47027.txt`, not `paper/ihlefeld-2019.txt`.

**Changes, by claim:**
- **Opening comment, Equation 1:** the flattened text leaves it out, so I compared it against the Europe PMC JATS XML. It matches; no change.
- **Opening comment, how sound intensity is measured (O2):** the file allowed only dB SL. The note under Tables 1 and 2 calls αy1 the weight of the "acoustic sound intensity of the auditory target", so I added a second reading: the presented level in dB SPL (SL plus the listener's measured threshold). It applies to every claim that fits the mixed-effects model.
- **fig1c-labelled-line-invariant:** the criterion now says its two readings of "does not change" are our choices. The paper gives no test or threshold.
- **fig1d-rate-medial-bias:** the criterion now says the slope comparison, the Spearman test and the two-standard-error band are our choices. It also notes that the paper doesn't say which intensities Figure 1D plots.
- **training-criterion:** the statement now says the two failed listeners' values are printed as R² (0.84, 0.87), as the paper prints them. The criterion already tests both r and r².
- **fig2c-exp1-medial-bias (and fig2d through it):** the text points at the "colored lines", which the legend says are the model fits. The criterion used only the raw-data circles, so I added the fitted curves as a second reading and marked its thresholds as choices.

I found no other errors. Statements, sources, statistics, expected values and tolerances match the paper and Tables 1 and 2. Coverage of the main findings is complete: the two model predictions, the midline bias in both experiments, and all the model coefficients and variance-explained figures. Everything comes from this paper.

**Still open:**
- The model claims (fig1c, fig1d) and the claims about curve order in the figures (fig2c, fig2d) rest on tests and thresholds the paper doesn't give. An attempt can only run the readings named.
- The Matlab and R code deposited with the data may settle:
  - the RMS reference level (80 dB SPL in the legend, but the Methods simulate only 10 to 70);
  - which intensities were simulated;
  - whether the model has a fixed intercept (O3);
  - how the variance explained is computed (O4).

  Nobody has read that code yet.

**Ready:** yes (`ready: true`). Nothing was committed.
