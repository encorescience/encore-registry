The attempt at reproducing Fontenele et al. 2024 (`fontenele-2024-01`) is finished and handed over for verification. Of 44 claims, 31 were reproduced, 4 partially reproduced, 8 not reproduced and 1 blocked. I have not verified it, and nothing is committed.

Two things weigh on these results:
- **Missing recordings:** Figshare holds only 11 of the paper's 19 recordings.
- **An assumed fit rule:** 30 outcomes rest on an assumption, in most cases the allowed range of power-law exponents, which the paper does not state.

## 1. Outcomes

"A" means the outcome rests on an assumption. "S" means the five random seeds do not all agree.

| Claim | Outcome | Main numbers |
|---|---|---|
| recordings-and-units | not reproduced | 11 recordings (paper: 19), at most 189 units (247), mean 113.7 (148) |
| mean-firing-rate | not reproduced | 1.79 Hz (about 3) |
| fig1c-pcs-for-95-percent | not reproduced | 51.0% (45 ± 4.5) |
| fig1ef-power-law-avalanches | reproduced | both ranges at least 1.5 decades in 10 of 11 |
| fig1g-crackling-noise | not reproduced, A | exponents off by 17% and 16%, cut-off 15% |
| fig1ei-five-pcs-keep-criticality | reproduced, A | 6 of 11, the smallest majority |
| fig1ef-rest-not-power-law | not reproduced, A | 4 of 11 |
| fig1j-first-pcs-carry-power-law | reproduced, A | kept 11 of 11, removed 10 of 11 |
| fig1k-critical-dimension | not reproduced, A | largest 17 (13), above 3 in 7 of 11 |
| figs1-subspace-stable | partially reproduced, A | above 0.9 in 7 of 11 at 50 ms, 9 of 11 at 500 ms |
| figs1-stability-needs-coarse-graining | reproduced, A | median 0.65 at 5 ms, 0.91 at 50 ms |
| cv-spike-count-range | not reproduced | recording means 0.30 to 1.02 (0.35 to 0.55) |
| cv-isi-range | reproduced | recording means 1.02 to 1.25 |
| figs2-unrelated-to-running | reproduced, A | all p ≥ 0.33, low power with 11 recordings |
| figs3-discard-20-percent | reproduced, A, S | 10 of 11; one seed gives 9 |
| figs3-discard-half | not reproduced, A, S | 0.798, cut-off 0.8; the other four seeds pass |
| figs3-discard-top-loadings | reproduced, A | 0.840 rounding 2% of units down, 0.740 rounding up |
| fig2a-variance-first-five-pcs | reproduced | 24.1% at 10 ms, 51.8% at 500 ms |
| fig2b-engaged-neurons | reproduced, A | 5% of units at 3 ms, 41% at 500 ms |
| fig2c-correlation-with-population-sum | reproduced | 0.52 at 1 ms, 0.91 at 50 ms |
| fig2d-range-needs-coarse-graining | reproduced, A | at most 1.96 decades below 10 ms, 3.32 above |
| fig2d-remaining-pcs-never-two-decades | reproduced, A | highest mean 1.73 decades |
| fig2f-threshold-dependence | reproduced, A | 3.2 to 3.6 decades at 2 to 10%, 2.55 at 40% |
| figs4-zero-threshold-misses-power-law | reproduced | 0.71 against 3.30 decades at 100 ms |
| fig2g-size-exponent | partially reproduced, A | value holds (1.52), its course below 10 ms does not |
| fig2gj-scaling-law-above-10-ms | partially reproduced, A | 6% off above 10 ms, only 8 to 11% below |
| figs5-exponential-without-coarse-graining | reproduced | 11 of 11 under several readings, 0 under others |
| figs5-power-law-with-coarse-graining | reproduced | 11 of 11 |
| figs5-lognormal | reproduced, A | 11 of 11 with discrete durations, 2 with continuous |
| fig3gh-experiments-in-isi-units | reproduced, A | 1.96 decades at one interval, at least 2.13 from 15 |
| fig3gh-isi-units-more-consistent | reproduced, A | SD 0.630 against 0.775; the other reading reverses it |
| fig4cd-variance | reproduced, A | larger in 11 of 11 |
| fig4d-skewness | reproduced, A | median 1.47 against 0.20 |
| fig4e-autocorrelation | reproduced, A | 0.25 s against 0.05 s |
| fig4f-pairwise-correlations | reproduced, A | 0.348 against 0.054 |
| fig4g-wheel-speed | reproduced, A | meets the criterion, but only 0.003 with the paper's filter |
| fig3c-model-critical-at-one | reproduced, S | rate and correlation time rise at every step |
| fig3dg-model-power-law-near-criticality | reproduced, A | at most 1.57 decades at 0.9, at least 2.57 at 0.99 |
| fig3f-model-exponents-match | reproduced, A | all three exponents within the recordings' range |
| fig3gh-experiments-match-near-critical-model | reproduced, A | 0.37 decades from the 0.99 model, 1.45 from 0.9 |
| fig3i-model-one-dimensional | reproduced, A | 3.19 falls to 1.13 decades without PC1 |
| figs6-model-subsampling | partially reproduced, A, S | the 200-unit part holds, the insensitivity part does not |
| figs7-local-connectivity-higher-dimension | reproduced, A | dimension 26, 5, 5, 2 as connections widen |
| tables1-previous-studies | blocked | Table S1 exists only as a picture |

## 2. Dataset, assumptions and questions

**Dataset**
- **Missing (major):** 8 recordings, including the 208-unit example of Figure 1, and the analysis code the paper says is there.
- **Duplicate units (critical):** 47 pairs of units share more than half of the smaller unit's spikes, in 10 of 11 recordings. Some share all of them.
- **Undocumented selection (major):** no unit has fewer than 100 spikes or fires above 10.0 Hz.
- **No labels (major):** nothing identifies the mouse, the date, or single against multi-units.
- **Wheel speed (minor):** it has no unit and ends about 19 s before the spikes. I could not confirm its alignment with the spikes in recordings 1 and 2.

**Main assumptions**
- **Exponent bounds:** taken as 0.9 to 3.5, with more than 20 events, from a later routine by the same authors. With no bounds, the paper's fit rule also accepts exponential data over 4 decades, and no recording has a critical dimension.
- **Bounds from the paper's ref. 38:** these would make fig1g and fig1ef-rest reproduced and fig1k partially reproduced.
- **Model input rate:** 6 for the whole network, as in the paper's code. Read as 6 per unit, as the equation is written, the model shows no wide power law.

**Questions for the paper's authors**
1. What exponent bounds and least number of events did the fit use?
2. Were sizes and durations fitted with discrete or continuous likelihoods?
3. Was the size-duration slope fitted to single avalanches or to mean sizes?
4. Is the critical dimension the first drop below 1.5 decades, or a lasting one?
5. How many neurons were excluded per PC in Fig. S3?
6. Was the activity filtered before it was correlated with wheel speed?
7. What are the CV extremes taken over?
8. How was consistency across recordings judged?
9. Were engaged neurons found from their original counts?

**Questions to a reader:** none. I found no place where the claims file misreads the paper.

## 3. Where the protocol was unclear

1. **Conflicting method sources.** It doesn't say which to prefer when the authors' later code and the paper's cited method give different bounds. I used the later code, whose steps match the Methods, and reported both.
2. **Main reading of an open detail.** It doesn't say how to pick one when readings disagree. I fixed mine before seeing outcomes and kept it even where another was more favourable.
3. **Counts out of 19 with 11 recordings.** I scaled them as shares.
4. **`measured` with untestable values.** It asks for one number per expected value, with no way to mark one as missing. I left it out for `recordings-and-units` and put the numbers in the notes.
5. **Tables that exist only as pictures.** No blocking reason fits exactly. I used `data_unreadable`.
6. **Criteria that pass on negligible effects.** fig4g passes with a correlation of 0.003. I kept the outcome and said so in the notes.
7. **Seed-decided outcomes.** figs3-discard-half fails only under the claim's own seed. I followed the rule and flagged it.
8. **Outdated code version.** The claims file cites version 1 of the simulation code, which lacks the connectivity function. Version 2 has it, so I used that and listed it as an input.

## 4. Runtime and failures

- **Final run:** the recordings notebook took 5.9 min and the model notebook 6.1 min. `entry.py check` reports 0 errors, and two clean runs gave the same results.
- **Caught before handover:** a cache in my scratch scripts had reused the wrong simulations for one model claim. I corrected its text from the locked run, and the outcome did not change.
- **Not run:** the 6-per-unit reading for fig3c, because it only adds independent copies of the same process.
