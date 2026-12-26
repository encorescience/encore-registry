**Checker:** `claims/washington-2024.yaml: 40 claims, 39 quotes, 24 statistical values, 0 problems`. The file had 38 claims and I added two.

**Ready:** yes, `ready: true` is recorded in the check entry. Nothing was committed, and I did not look at the dataset.

I rendered the supplement's figures with PyMuPDF, installed in the temp directory only.

## Changes by claim
- **Header:**
  - Figures S9 and S11 share an identical left non-cortical panel, so label reading I-a no longer uses it.
  - The seed procedure's source, Grandjean et al. (2020), is now named.
  - The bats listed for the three extra jack-knife networks are the ones left out of those runs, not the ones needed.
  - The text's list of networks covering cingulate cortex disagrees with the supplement's bars, and this is now noted.
- **`fig2a-fifteen-networks`:** removed a rule the paper does not give, that each peak must lie in the region naming its network.
- **`fig2b-dmln-node-overlap`:** the last clause of the statement now gives the authors' inference as they word it.
- **`results-hippocampus-most-networks`:** a tie no longer counts, because the paper says "more".
- **`results-cingulate-most-cortical`:** which networks are counted is shown but does not decide.
- **`figs24-seed-occipital-control`:** added the overlap ROI, which the paper's sentence covers.
- **`figs29-jackknife-eight-connections`:** the statement now includes SC-CG-Hpc, and the criterion says where the eight pairs are listed.
- **`figs31-noise-deactivates-auditory-cortex`:** the baseline was called open. The bars for Bats 1 to 3 show it is the time point at onset. The echolocation claim uses the same measure.
- **`figs33-epi-noise-below-hearing`:** now tests the highest peak (2.6 kHz), since weaker peaks lie above 3 kHz.
- **Added `fig3-icsc-bghpclac-connectivity`:** Z = 0.2305, P = 0.0012, survives FDR.
- **Added `tables3-acc-lapc-survives-fdr`:** ACC with LAPC alone survives FDR in every jack-knife run.

The inferred t test and FDR procedure hold up: they reproduce all 37 P-values in the Figure S19 table to within rounding, and the 16 starred pairs.

## Still open
- Main Figures 1 to 4 were not supplied as images, so `fig4d-networks-overlap-deactivation` rests on the text and legend.
- The paper does not give several method details, so the criteria list readings for them:
  - the map and penetrance thresholds
  - the rule for a network "emerging"
  - the individual seed Z
  - the block-design group model and cluster-forming threshold
- Grandjean et al. (2020) was not supplied, so the seed readings could not be checked against it.
- The bilaterality measure and the bounds for partial reproduction are the file's own choices.
- Results, paragraph 12, says the peaks of "these two components" lie in sound-responsive parietal regions, after naming three networks. Which two is unclear, so I added no claim.
