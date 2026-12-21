I answered every point in the round-2 report, re-ran the entry, and made the conclusions match the new numbers. One problem: the Bayesian notebook took 68.0 minutes, over the run's 60-minute limit, so `tools/entry.py all` marks that notebook as failed for time. It ran to the end and its outputs are complete, but there was not time to shorten it and run the entry again. The main notebook passed in 28.3 minutes, and `check` gives 0 errors.

**Outcomes**
- No outcome changed. The verifier agreed with all 20, and they are kept.
- **table1-simplex-s-exponents:** I propose changing it to `not_reproduced`, written under `proposed` on that outcome. A round-3 verifier needs to review it.
  - **Why:** I added a line-by-line port of `pracma::nelder_mead`, the optimiser the paper's code uses, in place of scipy's. It behaves like the code's own optimiser: the median error over its 100 starts is 1.554 to 1.558 dB, against 1.554 for the code's own fits.
  - **Result under the claim's seed:** p 11.80, q 2.22, m 1.055. Only m is within tolerance and the order fails.
  - **Other seeds:** none puts all three values within tolerance on this attempt's thresholds. One seed of five does give the paper's values on the thresholds the code deposited.
  - **The code's own fits:** in the deposited `simplexfits.RData`, the paper's best fit came from 1 of its 100 starts. Its next best start has p 5.44 and q 2.16.
- **fig8-cross-pathway-weights:** the open question is settled. At seed 875282985 the Experiment 1 L-M fit had mixed poorly (R-hat 1.159, 2227 divergent transitions). Refitted with a longer warmup, the weight is 1.17, inside the tolerance. So the earlier 0.62 came from that poorly mixed fit. The `seed_sensitive` flag stays, with the reason given.

**Added or corrected**
- **Text the outputs did not support:**
  - Disc summation at detection is 3.41 dB, not 4.48.
  - The odd threshold point is at the 4% pedestal, not 2%.
  - The fig4def notes and the summary now give the 14.41 dB slope difference at that point, which no slope reading uses.
  - The opening cell of the Bayesian notebook now says which fits run under one seed only.
  - The README run times and the seed-dependence of table1-simplex-s-exponents are fixed, and `entry.yaml` run times are now 30 and 62 minutes.
- **Error-function check:** the "checked while preparing" claim is now a notebook output. The ported error function matches the code's saved errors for all 400 of the code's fits to within 2.7e-15 dB.
- **Finding 3:** reworded so it no longer says "not determined by the data". It now says the exponents depend on which start reaches the lowest error, and that the outputs cannot tell a flat error surface from an optimiser that stops short.
- **New outputs:**
  - Sampler diagnostics for every Experiment 1 fit under all five seeds.
  - Simplex m for every data set under the five seeds: all between 1 and 1.4 and within 10% of Table 1.
- **Question for a reader:** `questions/baker-2024.yaml` asks whether "around β = 1.3", which the paper gives with citations, is the study's own measurement. The claim itself is unchanged.
- **Record:** round 2 is recorded under `verifications`, with the verifier's reasons and my responses. No finding is rated `critical`, so no finding was reviewed as one; the round's `reviewed` text says so.

**Not done**
- **Time limit:** the Bayesian notebook was not shortened to fit under 60 minutes, for lack of time.
- **Other data sets with the pracma port:** I did not refit the achromatic, L-M or disc simplex fits with it. It is slow, about 15 minutes per 1000 fits.
- **pracma version:** the code does not pin one, so the port follows the current release, 2.4.6.

Nothing was committed. The untracked dotfiles in the repository root (`.bashrc`, `.vscode` and the like) are not from this run, and I left them alone.
