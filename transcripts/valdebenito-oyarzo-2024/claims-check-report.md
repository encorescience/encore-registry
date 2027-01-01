The claims file is ready for an attempt: `ready: true` is recorded under `checks`. I corrected what the paper shows to be wrong; no claim id changed, no claim was added or removed, and nothing was committed.

**Checker (after the edits):** `58 claims, 58 quotes, 132 statistical values, 1 problems`. The one problem is `fig2b-ambiguity-degree` 5e-07. The paper prints it as "p = 5-e7", so the value is a correct reading of a misprint.

I checked the file against:
- the full text, S1 to S3 Tables and both reviewer response files
- the scripts and models on OSF, and the publisher's equations
- Figures 2, 5 and 6

I did not open any raw data. Every main finding has a claim, and no claim comes from outside the paper.

## Changes by claim
- **`parietal-tms-lowers-probability-weight`, `parietal-tms-spares-reward-weight`**:
  - The criteria used a two-sided p_MCMC, but the means and SDs in S3 Table show one-sided values for this model. The one-sided value now decides.
  - How the regressors were scaled is now named as open, with readings.
  - The reward claim had no outcome when only one of its two models was significant; that is now partially reproduced.
- **`fig6b-parietal-tms-lowers-theta`**: the recorded p < 0.05 was the cluster-forming threshold. It is now the corrected p < .03 printed in the panel.
- **`figs1-replication-ambiguity-degree`**: the printed d.f. imply that all 3,000 trials were used, so keeping the equal-share trials is now a reading.
- **`fig3b-ips-connectivity`**: the Figure 3 legend gives a different seed from the Results; added as a reading.
- **`fig2d-no-reward-bias`**: S1 Table lists this parameter as "Er", and its row "Wr" is a different one. Noted, so the wrong row is not compared.
- **`fig3a-objective-uncertainty-regions`**: the p-value is now tied to the four regions it covers.
- **`logit-probability-and-reward-weights`**: corrected the note on the misprint in Eq 19.
- **`parietal-bold-attenuates-shift`, `mcc-bold-no-effect-on-shift`**: added the exclusion of equal-share trials, from the code.
- **`parietal-tms-ambiguity-degree`, `ips-ppc-tms-no-difference-behavior`, `ips-and-ppc-tms-each-modulate`**: noted that the printed d.f. support excluding equal-share trials.
- **`parietal-tms-no-change-in-earnings`**: the unstated random effects are now named as open.
- **`fig5a-delta-prediction-error`, `fig5a-parietal-tms-disrupts-delta`**: noted that the legend (whole scalp) and the Methods (frontal electrodes) disagree. The Methods are followed.
- **Opening comment**: added the titles of the other OSF components and three more places where the paper disagrees with itself.

## Still open
- The prediction error and discount models have no printed equation or deposited script.
- The fMRI smoothing, filter, group model and event durations are not given; the FSL defaults are an assumption.
- The paper does not say how the trial-wise BOLD signal was extracted. The 4 to 6 s window is this file's choice.
- The simulation grid (0 to 3) and the "near 1" band (0.5 to 1.5) are also this file's choices, and are labelled so.
- The TMS effect on tau_i is 0.66 in the Results and 0.497 in S3 Table; both are within tolerance.
- The 48 d.f. of the replication correlation are unexplained.
