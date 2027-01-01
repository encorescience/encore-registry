**`claims/keren-2021.yaml` is ready for an attempt (`ready: true`).** I corrected it from the paper, its supplements, the author response and the OSF code. I did not open any behavioral or imaging data. Nothing was committed.

**Checker:** `32 claims, 32 quotes, 51 statistical values, 4 problems`. The four are the `model-recovery` p-values. They are printed only in Supplementary file 1, not in the text the checker reads, and I confirmed them there. All quotes, Table 1 values and expected values match the paper, and each main finding has a claim.

**Changes**
- **Opening comment:**
  - The OSF behavioral file counts were each one too high; they are 68, 79 and 83.
  - The Recency notebook's learning rate of 3e-5 is added.
  - One Table 1 z-value (3.6770) does not fit the "20 pairs" pattern, so "every z-value" is corrected.
- **`manipulation-unnoticed`:** the statement said "adolescents", but the paper does not name the sample.
- **`baseline-mood-cesd`:** the printed p fits about 81 to 83 people, so the structured-adaptive sample is adopted if the readings disagree.
- **`structured-mood-fluctuates`:** a note now says Figure 2B does not clearly show the printed fall in block 3.
- **Five `...-recency-variants` claims:** I added the missing "not reproduced" outcome. The source now says Figure 3B shows only three of the four variants.
- **`diagnosis-no-group-difference-in-mood`:** using the first rating as baseline mood is now marked as a choice the paper does not make, with the fitted M0 as a variant.
- **`primacy-beats-decay-models`:** the old readings of the decay contradicted the supplementary figure and the Discussion. They are replaced, and one is kept as a variant.
- **`primacy-expectation-weight-exceeds-rpe-weight`:** the sample adopted before (80 adults) cannot give p = 0.009 with t = 2.6. All four samples pooled is now adopted, and two other poolings are added as readings.
- **`fig4c-primacy-vs-recency-contrast`:** the file said the author response gives no values for the second Recency contrast. It gives 328 voxels around [-11.2, 48.8, 3.8], now added. The p of 0.0017 is a threshold, so it is recorded as a bound.

**Still open** (the file names each one)
- What counts as a pair in the Table 1 tests: the text says participants, but the z-values fit 20 pairs in every sample.
- Which 56 of the 72 adolescents are in the brain analysis.
- How the mood-change effect size is defined, and the units of the mixed-model coefficients.
- The sample and the exact five models behind the decay comparison. Neither new reading of the decay reproduces the drawn curves exactly.
- Whether the CESD, MFQ and diagnosis data are deposited.
