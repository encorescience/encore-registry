**A. Outcomes**

The claims file has 21 claims. 10 are tested in the notebook and 11 (all EEG) are blocked.

| Claim | Outcome | Reason |
|---|---|---|
| sample | partially_reproduced | The counts of 26 and 23 hold only because cell 19 chose the exclusions to match Table 1, so the match is circular. Ages are within tolerance on either sample (cell 32: 22.58 and 71.57; available 22.56 and 71.24). The older group's sex count is 14 male / 9 female, against Table 1's 9/14. Cell 21 shows that no two exclusions can give 14 women, and the questionnaire agrees with E-Prime. |
| cognitive-tests | reproduced | Reconstructed sample: DSST t(47) = −6.76 and MWT-B t(46) = 8.39, means 41.48/60.69 and 27.59/20.04 (cell 34). The reconstructed match is partly circular (problem 2). The available sample also passes: t = −7.17 and 8.95, both within tolerance. |
| acc-learning-block | reproduced | Learning Block F(3,141) = 180.5 (type III) or 183.3 (type II) under O5 (a), inside 152.4–186.3, p < 0.001. Accuracy rises 0.691 → 0.846 (cell 36). The available sample is outside tolerance (F = 192). |
| acc-feedback-condition | reproduced | F(1,47) = 78.3 (III) or 73.7 (II), inside 67.8–82.9. Strong 0.849 > weak 0.735 (cell 38). |
| acc-age-interactions | partially_reproduced | All three effects are significant with younger higher. Age F = 18.36 and Age × Condition F = 21.00 are within tolerance. The three-way F is 4.20 (p = 0.007), outside 4.63–5.65, and no reading brings all three into tolerance (cell 40). |
| acc-blocks-within-groups | reproduced | Reconstructed sample, O5 (a), uncorrected: 8/8 increases significant and 4/4 LB3–LB4 not significant (cell 42). The criterion does not judge t tolerance; only 4/8 t are within it (problem 7). |
| acc-age-by-block | partially_reproduced | Reconstructed sample, O5 (a), uncorrected: the five stated differences are significant. Strong LB2 has p = 0.044, which breaks the "only LB1" part (7/8). The other readings are no better on the paper's uncorrected null test (0/3 nulls hold) (cell 44). |
| rt-age | reproduced | F(1,47) = 46.47, inside 42.01–51.35. Older 547 ms against younger 449 ms (cell 46). |
| rt-learning-block | partially_reproduced | Learning Block F = 45.49 / 45.42 is within tolerance. LB1–LB2 t = 8.21 and LB2–LB3 t = 5.42 are within tolerance. LB3–LB4 is t(97) = 1.85, p = 0.067, not significant, which is the "LB3 vs LB4 alone fails" case. On the available sample LB3–LB4 is significant (t = 2.24, p = 0.028), but LB1–LB2 and F are outside tolerance (cell 48). |
| rt-feedback-condition | partially_reproduced | Both ANOVA effects are significant, and both groups are faster after strong feedback, with older \|d\| 0.99 > younger 0.66. Age × Condition F = 13.57 is outside 9.79–11.97 in every reading, and older t = −9.49 is just outside −9.44 (cell 50). The criterion defines no partial outcome; this is my call. |
| frn-age, frn-no-condition-effects, frn-halves-anova, frn-halves-age-differences, frn-halves-older, frn-halves-younger | blocked (data_missing) | I checked the OSF API myself. There are 58 files, all in osfstorage: 53 `.eeg`, 3 `.xlsx`, 2 `.csv`, and no `.vhdr` or `.vmrk` files. The node has no child components, linked nodes or registrations. The wiki says only "BrainVision Recorder … E-prime". Without the marker files there are no feedback onsets, and without the headers no channel names or scale, so no part can be tested, including the trial counts. |
| p3b-age, p3b-omnibus-effects, p3b-age-by-valence-and-condition, p3b-younger, p3b-older | blocked (data_missing) | Same as the FRN claims: Fz/Cz/Pz cannot be identified and no epochs can be cut. |

**B. Problems**

1. [affects a conclusion] Cells 19–20, `reconstruct_sample`: every behavioural outcome depends on the reconstructed sample (excluding 305, 357 and 370), which is an assumption. Outcomes change on the available sample: acc-learning-block F leaves tolerance, and rt-learning-block LB3–LB4 becomes significant. The assumption is well supported:
   - The exact match is unique.
   - The Welch df in cell 44 (44.4, 41.4, 45.6, 32.1) track the paper's (44, 41.1, 45.3, 31.8).
   - Participant 305 is the only one with questionnaire Gender code 3 ("divers"), and Table 1 lists 0 divers.

   However, it is not tested for robustness. The near-ties (excluding 307 or 316; 354+370) were not run through the borderline tests: rt LB3–LB4 at p = 0.067, and acc strong LB2 at p = 0.044.
2. [does not affect a conclusion] Cell 20 says the cognitive-tests t values "were not used to choose" the sample. Student t is fully determined by the means, SDs and n that were matched, so the exact t match is circular. The available sample passes anyway.
3. [does not affect a conclusion] Cell 21 and the `sample` claim: the older sex counts are exactly reversed relative to Table 1 (14/9 against 9/14). This more likely points to a label swap in the paper than to a wrong sample, but the notebook only reports the mismatch.
4. [does not affect a conclusion] Cells 15–16, `eeg_layout_scores`: the float32 layouts with 32 and 64 channels rank first with roughness 0.0000. This is a degenerate result (NaN/denormal values set to 0), yet the text says "only that layout [int16 × 64] is smooth" without explaining it. The blocking does not depend on it.
5. [does not affect a conclusion] Cell 44 prints totals that mix Bonferroni p for the null (strong LB2–LB4) comparisons; with ×8 correction under O5 (b) this gives "8/8". The criterion judges the nulls at uncorrected p < 0.05, so that reading cannot support "reproduced". This only becomes a problem if the conclusion cites it.
6. [does not affect a conclusion] Cells 36–50 contain leftover template conditions (`if "acc" == "rt"`). They are harmless.
7. [does not affect a conclusion] Claims file, not the notebook: the criteria for acc-blocks-within-groups and acc-age-by-block list t tolerances in `expected` but do not use them, and rt-feedback-condition defines no partial outcome. I followed the criterion text as written.
8. Checks that came out correct:
   - `mixed_anova`: type II matches pingouin's mixed ANOVA, type III matches an OLS sum-to-zero type III, and the GG epsilon matches. Mauchly's test uses the within-group error matrix (df N − 2), which is correct for a split-plot design.
   - `welch` matches scipy.
   - `cell_means` handles RT < 100 ms and both timeout readings as documented.
   - The strong/weak mapping (`emotional` = strong, `neutral_scr` = weak) is corroborated by the per-condition Welch df matching the paper.

**C. Not checked, and what would have let me**

- Robustness of the borderline results to the sample choice. A table of the rt LB3–LB4 test, acc strong LB2–LB4 and the acc three-way F under the next-best exclusion sets in cell 19 would show this.
- The first-language rows of Table 1 (younger: 22 German, 2 Farsi, 1 Arabic, 1 Moroccan Arabic) as an independent check of the reconstruction. A crosstab of the questionnaire's first-language column for the reconstructed sample would provide it.
- Whether the `.eeg` files contain a trigger or photodiode channel that could stand in for the missing markers. I did not download the data. Per-channel summaries over a full file (for example, the count of step-like transitions) would have answered it.
- Raw data values: per the instructions I neither downloaded the data nor re-ran the notebook, so every number above is taken from the notebook's printed outputs.
