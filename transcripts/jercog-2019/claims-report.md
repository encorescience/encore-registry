I wrote `claims/jercog-2019.yaml` and did not commit it. The quote checker passes: 22 claims, 22 quotes, 7 statistical values, 0 problems.

**Text read:** the version of record (PMC6536526, from Europe PMC) with its Results, figure legends, Methods and Data availability, plus the Supplementary Information PDF (legends of Supplementary Figs. 1 to 9). The paper links no analysis code, so every method comes from the Methods and legends.

**What the paper is missing**
- **Equations:** the extraction dropped the Methods' display equations: spatial information, the model equation and the variance-explained formulas. The model equation is also stated in words in the Results; the variance-explained formulas are missing outright.
- **End of the Methods:** the last paragraph ("In Fig. 2c, we compared ... and") breaks off mid-sentence.
- **Figures:** no PDF of the main article was supplied, so I could not see the figures.
- **Not supplied:** the Source Data file was not under `paper/`.
- None of these stopped the run: the Methods are otherwise complete.

**Claims**
- **Quotes:** all 22 have one.
- **Statistics:** recorded on 3 claims.
  - The chi-square tests for Fig. 1d (p = 6e-14) and Fig. 2b (p = 4e-15).
  - The Pearson tests for Fig. 3g (r = −0.05, p = 0.27; r = −0.03, p = 0.52), with the shuffle range −0.13 to 0.13.
  - Fig. 3f's paired t-test (p < 0.05).
- **Expected values:** 11 claims have them. Most use ±10% tolerance. Fig. 3g's r values use ±0.13, the width of the paper's shuffle range.
- **Criteria:** 18 claims have one. `model-fit` is a method claim the later claims depend on.
- **Fixed by me:** six criteria have bounds or tests I set myself, because the paper gives none. These are:
  - "similar" percentages in the other two environments;
  - the robustness check at a 0.1 Hz cutoff;
  - θp peaked at zero;
  - significant cells having the same parameter ranges as the others;
  - global remapping between environments;
  - Supp. Fig. 3, where I chose the monotonic-decrease test.

**Details the paper leaves open, with the readings named**
- **The 697 analysed neurons:** the criteria are not fully listed. Readings: (a) cells above 0.1 Hz with at least one used bin, (b) cells that also meet the model-fitting rule (20 bins, more than 50°), (c) cells with more than 400 spikes.
- **Occupancy rule:** 500 ms on 4 visits applies (a) per spatial-and-heading bin, as the Results say, or (b) per spatial bin, as the Methods say. How a failing heading bin is handled is also open.
- **Averaging rates across visits:** the mean of each visit's rate, or total spikes over total time.
- **95% shuffle limit:** the 95th or the 97.5th percentile.
- **Chi-square test:** a histogram goodness-of-fit, or counts above against below the diagonal.
- **Variance explained (formula missing):** computed on raw rates, or on the ratio R.
- **Fig. 1f measure:** the summed dot product (Results) or the per-bin correlation averaged over bins (Methods).
- **Fig. 1f numbers:** which of 13.4% and 11.2% goes with velocity and which with direction of motion. The Fig. 1f legend contradicts the Results and Supp. Fig. 5.
- **Reference-heading binning:** angles per bin or per frame; and whether the model is refitted for each shuffle.
- **"Responsive heading range" in the fitting rule:** the span of occupied heading bins, or of bins with a rate above zero.
- **Distal cutoff:** more than 150 cm or more than 75 cm from the centre.
- **Fig. 3f surrogates:** actual distances with random angles, or uniform placement.
- **Fig. 3g neurons:** reference points inside the box only, or all fitted neurons.
- **Supp. Fig. 9d, "between any two environments":** at least one pair, every pair, or pooled over all pairs.
- **Supp. Fig. 3 uniformity measure:** resultant length, or entropy.
- **Standard choices (cannot change the outcome much):** normalising the vector sum by 10, the time-shift steps, the circular-histogram bins, and the surrogate counts.

**Other gaps**
- The 1244 recorded neurons do not match the dataset description's 1326; I noted this in the file's header.
- The paired t-test in Fig. 3f is not described well enough to repeat, so that criterion uses the paper's surrogate band instead.
