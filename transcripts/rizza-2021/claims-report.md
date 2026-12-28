I wrote `claims/rizza-2021.yaml`, and the quote checker passes it: 25 claims, 23 quotes, 9 statistical values, 0 problems. Nothing is committed.

**Text read:** the version of record from Europe PMC (PMC7886897): main text, Methods and figure legends. I also read the Supplementary Information PDF (MOESM5). The text extraction drops Supplementary Tables 2 to 5, which are images, so I rendered PDF pages 4 and 5 and read them there. I did not read the four Supplementary Movies, and no claim rests on them.

**Code:** the paper links none. Its Data availability statement names only the EBRAINS dataset and says the models "will be made available" on the HBP Brain Simulation Platform, the Knowledge Graph and ModelDB, with no identifier. So every method comes from the Methods, the legends and the supplement.

**Claims:** 25 in all. 23 have quotes and 2 are `inferred`, both read from the Supplementary Table 4/5 image. 9 claims carry statistics (12 test entries) and 24 have criteria.
- **On the dataset (12):** passive properties, spike shape, the Supplementary Table 4/5 features, spontaneous rate, ISI peak, no amplitude–threshold correlation, sag and rebound, sag/delay/first ISI, f-I slope 2.79 Hz/pA, pause growing with current, EPSC facilitation then depression, burst delay of about 50 ms, and the 154.5% frequency increase.
- **Needing model output as an outside input (5):** the Fig. 4B R², and the model-against-experiment comparisons in Figs. 2 and 3 and Supplementary Tables 4/5.
- **Data elsewhere (8):** the morphology and the pure simulations (Figs. 5C, 6C/D, 7 and 8). None of these has an identifier.

**Details left open, with the readings named:**
- **Passive properties:** which time constant is τVC (fast biexponential or single exponential). f VC is computed both with the printed formula 1/(2π·2τ) and with 1/(2πτ). Its unit is missing; kHz is assumed.
- **Spike features:** eFEL with default settings, or the Methods' second-derivative threshold; Clampfit values as a variant. AHP and threshold are taken as absolute potentials. "Vm" during spontaneous firing is read as either the mean potential or the mean interspike minimum.
- **ISI peak:** per-cell mode, per-cell mean ISI, or the mode of the pooled histogram.
- **Sag/rebound:** the −16 pA step only, or all hyperpolarizing steps.
- **f-I slope:** fitted over 0–20 or 4–20 pA, as a fit to the mean curve or as the mean of per-cell slopes.
- **Pause:** measured from the end of the step, or from the last spike.
- **EPSC base:** the current just before each pulse, or the pre-train baseline.
- **Burst delay:** first-spike instantaneous-frequency rise, first PSTH bin above threshold, or the PSTH peak. Its tolerance is 20 ms (half the 40 ms PSTH bin) instead of 10%, with the reason given.
- **Burst frequency:** peak 40 ms bin, rate from onset to 200 ms, or instantaneous frequency during the train. The paper does not say whether the n = 4 behind 154.5% are cells or models.
- **Fig. 2C test variable:** amplitude or threshold.
- **PC cut-off:** about 10 Hz in the Results and about 20 Hz in the Discussion; both are accepted.
- **Tests and thresholds the paper does not name:** I chose these myself and the file labels them as such. They are Pearson correlation for the absence-of-correlation claims, Spearman for the pause trend, a paired t-test for 154.5%, and the windows, 2 SD thresholds and 20% bounds.

**Missing from the paper:**
- **Models:** the SC and PC models have no identifier, so 13 claims cannot be tested without finding them.
- **Morphology:** the four reconstructions are not deposited.
- **Untested experiments:** the paper reports no experimental values for the 50 and 200 Hz EPSP trains its Methods describe.
- **Inconsistency:** Supplementary Tables 4/5 show model spike amplitude differing significantly from experiment (p = 0.04 and 0.01). This contradicts the Results' "p > 0.1", and I recorded it as its own inferred claim.
- **Unequal n:** the sag decay constant has n = 6 cells, but the CC step experiments have n = 5.
