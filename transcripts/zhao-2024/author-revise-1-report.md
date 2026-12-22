The revision for `zhao-2024-01` is finished. The entry passes its checks with 0 errors and runs clean in 26 s. No outcome changed: the verifier agreed with all 35 (30 reproduced, 1 partially reproduced, 2 not reproduced, 2 blocked).

**Now marked as resting on an assumption**
- **`fig3e-overlap-five-sessions`:** four of the five state 3 values are taken as deposited. If they also count unclassified time as a match, by more than 6.1 points on average, the claim drops to partially reproduced.
- **`fig4g-gamma-gc-directions` and `discussion-gc-md-vp-asymmetry`:** both assume the README's Granger directions for Fig4G are right and those for Fig4F are wrong. With Fig4F's labels, neither would be reproduced.

**Added**
- **README:** the notebook now prints the passages behind the labels and column orders.
- **Granger causality:** the storage order was checked against the toolbox source. Tests are also shown separately for sessions with and without V1.
- **Animal order:** the coupling values support the assumed order. The Granger values support it only for animal 1795.
- **HMM (hidden Markov model):** a trial fit on the 3 h extract agrees with Fig. 1g in 65 to 68% of steps. It decides nothing, because the full-session thresholds are not deposited.
- **Sleep preferred angle:** two exact tests give p = 0.027 and 0.016 for AC against VP, so "no difference" at 0.01 still holds.
- **Spectra:** the frequency axis appears to be one bin too high. This shifts the example session's DMN band values by less than 0.1 dB.
- **High-delta example (Fig6D against Fig6F):** the mismatch goes away if one borderline epoch is dropped.
- **Questions for the authors:** two new findings ask whether V1 was in the Granger model and how unclassified time is counted in Fig. 3e.

**Corrected**
- The notebook header no longer says the upstream steps cannot be tried at all.
- One MD coupling angle was misquoted as -1.18 and is now -1.17.
- The results now state three limits:
  - The delta test uses non-independent pairs.
  - The coupling interaction does not survive a sphericity correction.
  - The dwell-time failure is shown for one reading only.

**Not done**
- **CircStat reference output:** there is no MATLAB or Octave here. I read the source at the cited commit and matched the port to scipy's chi-square test, which computes the same statistic.
- **Pooled reading of Fig. 6f, and dwell times from state sequences for 14 sessions:** the data are not deposited.
- **Two printed P values:** Fig. 3f and V1 gamma still differ from the recomputed ones, and I found no explanation.
- **Questions to a reader:** none, since the verifier found no misreading in the claims file that changes an outcome.

The critical rating on the Granger label finding stands for the verifier to review in round 2. Nothing is committed.
