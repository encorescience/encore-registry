I wrote `claims/jager-2018.yaml`, but the checker exits with an error: it flags 3 p-values it cannot find in the text. All 26 quotes match word for word and the schema is valid. The three flagged p-values are the paper's "p ≤ 10⁻³" entries in Table 2. The flattened text prints them as "≤ 1 −3", so the checker cannot match "0.001". I confirmed them by reading the table and left them as they are. They are recorded as `p: 0.001` with `p_relation: "<"`, because the schema has no "≤".

**Text read:** the version of record (open access, Europe PMC PMC6112643): main text, Methods, figure legends and Tables 1–11. The supplement is six figures (S1–S6) and two text files for one example interval. Only their captions are in the text, and no claim rests on them. There was no PDF and none was needed. Two gaps in the text:
- The equations for sample entropy, median frequency and peak amplitude were lost when the text was extracted, so their definitions come from the surrounding prose.
- Table 6 has a header error (it says "preterm" where the Results show the block is against term).

The paper links no code.

**Claims:** 26 claims, all with quotes (none needed `inferred`).
- Four are on the TPEHG DB, a separate PhysioNet database (tpehgdb, doi:10.13026/C2FW2V). They are marked as data held elsewhere.
- Five statistics entries, all two-sample t-tests from Table 2. The checker counts 4 statistical values because one entry covers three signals.
- 24 claims have expected values, and 25 have criteria.
- Expected values carry 10% tolerances except where a reason is given: counts are exact; recording weeks use the paper's SDs; feature counts get ±1; classification accuracies of 100% get ±1 point.

**Details the paper leaves open, and the readings named:**
- **Sample entropy tolerance r = 0.15:** 0.15 × the interval's SD, or 0.15 in absolute units.
- **Butterworth "fourth-order" vs "four-pole":** an order-4 band-pass design (matches the stated −80 dB/decade) as the main reading, a 4-pole total design as a variant.
- **FFT length and the 0.1 Hz smoothing width:** standard choice of no zero padding; padding to a power of two as a variant.
- **Labor boundary:** "< 3 weeks" or "≤ 3 weeks" before delivery, whichever gives the published counts of 35/12/41/12.
- **SMOTE/ADASYN settings and seeds:** standard k = 5, several seeds; tests on the unbalanced data as a variant.
- **Positive class for sensitivity and specificity:** either class (the other swaps them).
- **AUC:** from pooled out-of-fold predictions, or the mean of per-fold AUCs.
- **Bhattacharyya criterion formula:** read as the distance between two normal distributions (what MATLAB's `rankfeatures` reports). The ranks do not depend on this; the values do.
- **Classification features:** the subsets printed in Tables 4, 6 and 9, or rerunning the feature selection.

For figures shown only as images (the example spectrograms, the 1.2–1.5 Hz range, the harmonics, "comparable" distributions), I set a measure and say so in the criterion. Two places where the paper disagrees with itself are noted in the claims:
- The Results say the B1 activity drops in S2, S3 and TOCO for term labor, but Table 1 shows that only partly. That claim is judged on TOCO.
- The TPEHG DB classification balances the classes before cross-validation, as the paper reports. Balancing only inside the training folds is a variant.

**Missing from the paper:** nothing that stops a claim. The lost equations and the lack of linked code are why the open details above exist. I did not commit, as instructed.
