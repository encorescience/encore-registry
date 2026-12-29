The file is ready for an attempt. I made 8 corrections and left 3 problems open.

**Checker:** `claims/aksenov-2026.yaml: 18 claims, 18 quotes, 9 statistical values, 0 problems`. This is the same result before and after my edits.

**Changes, by claim:**
- **lfp-theta-not-above-chance:** the note was wrong when it said the MAP 0.110 and 4.25/43 both give p near 0.094. 4.25/43 gives 0.057, and only 0.110 gives the printed 0.0935. The note now says this, and flags the theta mean as a possible copy error, since it is identical to the alpha row.
- **fig1b-surrogates-correlate-every-band:** the threshold "in at least half of the 100 iterations" is not in the paper. I replaced it with "more than one Bonferroni-correlated surrogate experiment per band", taken from the Results' "multiple correlations".
- **figs4-no-total-synchronization:** the criterion gave no outcome for a significant result with SI lower at the best-fit window. The Results say "no significant difference", so p <= 0.05 in either direction now counts as not reproduced.
- **fig4-mua-model-synchrony-needed:** the file called its correlation matrix for the 75%/25% case "the one valid matrix" the paper describes. It is not. The paper does not give the correlation within the negative 25%, the size of the negative correlation, or which part the reference unit is in. These are now named as open, and the matrix as the reading taken.
- **fig5i-participating-clusters-predict-po2:** the paper never says Fig. 5I uses 15 experiments, so `n` no longer gives that number. The criterion now uses the set the Methods define: experiments with a Bonferroni-correlated neuron during the best-fit window.
- **fig5-example-clusters-fit-better:** the file misread the legend's "For comparison". It means the Figure 3 experiments are reused, not that the fit is compared with the single neuron. I corrected this and added a reading (c): the fit beats the averaged single-unit activity and MUA of Figures 3B, 3C, 3H and 3I.
- **Header:**
  - The Methods paragraph on limited synchronization supports reading W-a, so W-a is not only the code's choice.
  - The LFP p-values match the binomial only to within the rounding of the printed MAP, not "to printed precision".

**Verified without change:** I recomputed every Table 1 binomial p-value. I also spot-checked the code at commit cb6269c, reading code only and no data CSVs. These hold:
- lags 0 to 10 samples
- 240-sample windows
- Lasso alpha 0.1
- SI threshold that divides by M twice
- 100 SI surrogates
- participation threshold 0.3

The rest of the claims cover the paper's main findings, and all come from this paper.

**Open:**
- The single-unit p of 6.53e-6 does not follow from 15 experiments and p_null 0.124, which give 1.2e-4. The printed value equals the probability of 17 or more. The claim keeps it as the paper's value but does not use it as a target.
- The supplement is not under `paper/`, so the statistics for Figure S4, which figs4-no-total-synchronization rests on, were not read.
- I did not re-read the header's remaining code notes.

The `checks` entry is appended with `ready: true`. Nothing is committed.
