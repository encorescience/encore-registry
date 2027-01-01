I wrote `claims/mather-2020.yaml` with 36 claims. The checker passes with 0 problems: every quote was found word for word, and so were all 52 p-values. Nothing is committed.

**Text read**
- I read the PubMed Central full text (PMC7061882), which is the accepted, unedited manuscript with full Methods and legends.
- It cites no supplement. The version of record, a PDF, the figure images and the reference list were not supplied, and I took no value from a figure.
- **Code:** the only repository the paper links is `EmotionCognitionLab/ET-remove-artifacts`, read at 4e37f5b, with default settings taken from 98c907e. It settles the pupil blink-cleaning step only.

**Claims**

| | Count |
|---|---|
| Claims | 36 |
| With quotes | 36 |
| With statistics | 29 (52 entries) |
| With criteria | 36 |
| With expected values | 16 |
| Data: dataset alone | 14 |
| Data: with outside inputs | 12 |
| Data: elsewhere | 10 |

- **Expected values:** tolerances are the printed standard errors, or 10% for the two spatial correlations. ICA loadings are not targets, because their unit depends on software scaling.
- **Pupil data:** the ten pupil-only claims point to OSF 2y47s. That project is named in the archive's description, as quoted in the registry's match record, and not in the paper. I did not open it.

**Details the paper leaves open (O1 to O10 in the file)**
- **O1, ANOVA:** type III with marginal means, or type II with raw means.
- **O2, post hoc tests:** two-sample t-tests, or pooled ANOVA error.
- **O3, false alarm rate:** over all 108 non-target tones, or the sum of the standard and novel rates.
- **O4, BOLD preprocessing:** the paper describes none. Readings are FSL defaults, the same without smoothing, or the same with motion or noise components removed.
- **O5, the 12-regressor model:** event types with derivatives and motion parameters, four response functions per event type, or the three event types alone.
- **O6, template correlation:** over all voxels, or within the brain mask.
- **O7, LC (locus coeruleus) "3 x 3 cross":** five voxels or nine. Raters placed it by eye.
- **O8, LC group mask:** built from crosses or from peak voxels. The 74 participants used are not listed.
- **O9, missing pupil trials:** judged on the analysis windows, or on the whole trial.
- **O10, dilation in Figure 7C:** the oddball response, or oddball minus standard.
- **In single criteria:** the per-sample test in Figure 2 is unnamed. So are the tests behind two Discussion claims: that the younger groups are similar, and that older handgrip women resemble younger controls.

**Missing for some claims**
- The paper gives no address for the Laird et al. (2011) network maps. All frontoparietal network claims need them.
- The paper does not say whether the raters' LC placements were deposited.
- Units for estradiol and progesterone are not printed.

**Inconsistencies in the paper, noted in the file**
- The progesterone post hoc text says the two younger groups both differ (p = .003) and do not differ (p = .38).
- Two F-tests on the two-level handgrip factor are printed with 2 degrees of freedom.
- The abstract says handgrip speeded detection, but the Results call it a trend (p = .068). The claim follows the Results.

I left out three things as claims: group ages, the progesterone trend by condition, and the sample-by-sample comparison in Figure 4.
