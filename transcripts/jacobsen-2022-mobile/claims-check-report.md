The claims file for `jacobsen-2022-mobile` is ready for an attempt (`ready: true`). I made corrections and logged them under `checks`.

**Checker:** `claims/jacobsen-2022-mobile.yaml: 30 claims, 30 quotes, 8 statistical values, 0 problems`, both before and after my edits.

I checked every claim against the main text and the supplement. I also checked the criteria against the three linked code repositories, the printed JASP results and the EEGLAB 2020.0 statistics functions. Quotes, sources, p-values and expected values are the paper's. Each main finding has a claim, and none comes from another source. No claim ids changed.

**Changes, by claim**
- **Header:** added the dataset version the paper cites (1.0.2) and its OSF record.
- **`gpm-cz-pattern-all-conditions`** (its processing is shared by the other EEG claims):
  - The code averages rejected gait cycles in as zeros, which shifts the ERSPs but not the GPMs.
  - The code's 0.5 s lower limit has no effect, and its order check only tests that the events are present.
  - For both, the Methods stay the main result and the code is a variant.
  - Two code steps the Methods don't mention are now listed.
- **`gpm-terrain-cluster`:** added the cluster and d from the code's 38-pair test as a variant.
- **`gpm-modulation-greater-uneven`:** reading (a) now matches Figure 5H, with absolute values taken per participant before averaging.
- **`gpm-beta-topography`:** restored "in all conditions" to the statement and named its two readings.
- **`supp-pipeline-comparison`:** noted that Supplementary Figure 1 gives 6 to 60 Hz where the Methods and code use 2 to 60 Hz. Both amplitude thresholds now apply to the data without attenuation.

**Still open**
- **Misprinted F values:** the paper prints 102.15.21 and 4.68, where JASP gives 102.145 and 16.205. F is not judged.
- **Stride variability effect size:** d is -0.95 in the paper and -0.924 in JASP, which is within tolerance.
- **Terrain cluster:** the paper doesn't say whether the printed cluster came from 19 participant means (Methods) or 38 pairs (code).
- **Footprint values:** the median distance and the supplement's table may reflect the code's zero-averaging and its 300 and 600 microvolt thresholds. Read any mismatch beside the variants.
- **Descriptive wording:** the paper gives no measure for terms such as "negligible" or "not fully diminished", so those rules are marked as assumptions.
- **`gait-detection-accuracy`:** probably can't be tested, because the paper gives no motion capture data or details.
