# Round 2 verification: Perronnet et al. 2017, ds002336 v2.0.2

Counts from the claims file and attempt record: 35 claims, comprising 9 reproduced, 3 partially reproduced, 19 not reproduced and 4 blocked (`data_missing`). Of these, 19 outcomes carry `assumed: true` and 3 are seed-sensitive. Cell numbers are 0-based indices in the current notebook. I did not re-run it.

## 1. Outcomes and assumptions

**I agree with all 35 outcomes.** Each follows from the claim's criterion and the printed main analysis. All 35 also match my round-1 outcomes.

| `assumed: true` outcomes | Assumption | Stated? Reasonable? |
|---|---|---|
| Seven fig4 claims | FWE at voxel level | Stated. It is the literal reading and the claims file's first one. It leaves every map empty (cell 27), so these outcomes say little about the paper. The notes say this outright only for `fig4-bimodal-more-widespread`. |
| fig4-execution-imagery-similar | Also the rule for "similar" | Stated. Reasonable, since the paper gives no measure. |
| fig5-eeg-nf-right-m1-negative | Peak searched in the precentral gyrus | Stated, reasonable. |
| fig6-anova-condition, fig6-bimodal-above-eeg-nf, fig6-bimodal-above-mipost | Precentral area and no smoothing; for C against A, also marker timing | Stated, reasonable. All three are correctly called sensitive to these choices. |
| fig7-eeg-laterality-nf2 | FC1–CP1 and FC2–CP2 | Stated, reasonable. Both alternatives reverse the outcome. |
| discussion-asymmetric-tendency | Marker timing | Stated, well supported by cells 7 and 11. |
| fig9-posthoc-eeg-nf-above-zero | 100 µV rejection limit | Stated, reasonable. |
| fig8-posthoc-eeg-no-difference | z-scores over all values | Stated, reasonable. |
| fig8-eeg-nf-above-no-nf, fig8-bimodal-above-mipre, fig8-nf-runs-above-mipre, fig8-nf3-above-mipost | CSP on 8–12 Hz; for NF3 against MI_post, also segment removal | Stated, reasonable. |

- The outcomes without `assumed` have no differing reading under the first seed (cell 135), so leaving them unmarked is correct.
- The three seed-sensitive flags match cell 135.
- I found no place where the claims file misreads the supplied text. The values it takes from figure images and equations are not in that text, so I could not check them.

## 2. Text against the printed outputs

**Result conclusions.** Every number in the "**Result:" cells matches the outputs. No sentence is contradicted. Two are incomplete:
- **Cell 82:** "though with the events tables' timing three of the seeds would give partially reproduced". "z within participant" also gives partially reproduced, under one seed (cell 81).
- **Cell 79:** "as one seed reverses it". This is true of the main reading. With xp104 excluded, two seeds reverse it (cell 78).

**Summary (cell 136).** The outcome table is correct. These sentences need changing:
- **"The added value of NF over imagery without it is not found, in fMRI or in EEG. … the tests … are not significant."** This is too strong for fMRI. C against MI_post is significant with the wider area (p = 0.024), with 8 mm smoothing (p = 0.034) and with both (p = 0.0046), each under all five seeds (cell 84). The preceding bullet calls the same test unstable. The sentence should be limited to the main analysis.
- **"EEG laterality shows no differences between conditions or runs, as in the paper."** True, but the bullet omits that the paper's one significant EEG laterality result, NF2 above zero, was not reproduced (cell 95).
- **"The stored EEG scores use a Laplacian around C3, where the README says C1."** Cell 21 reads the filter from one file only, xp102 EEG-NF. The README's wording is not printed.

**Entry README.** The outcome table and explanations are correct, with one exception:
- **"It takes about 30 minutes"**. Cell 135 prints 17 minutes, and cell 10 prints 15 minutes for the fMRI part. The memory figure is not printed anywhere.

**Attempt record notes.**
- All outcome notes match the outputs, including the seed values that appear only there.
- Finding 6 has the same one-file generalization as the Summary.
- Finding 3 cites cell 7, but its "23 of the 28 runs" is in cell 19. The README instruction it quotes is not printed.

**My round-1 reasons.** They are in my own words, apart from small edits that do not change the meaning:
- The fig5-eeg-nf-right-m1-negative reason drops "rather than the printed 'partially'" without marking the cut.
- The questionnaire reasons are assembled from my table and the paragraph below it.
- My "[affects a conclusion]" labels are dropped throughout.
- Problem 10 named fig6-bimodal-above-eeg-nf and the discussion claim, but it is not attached to either. The `reviewed` text says only that it "needed no change".
- Problem 4 covered every fMRI test with A or NF1, but it is attached to only three claims.

## 3. Round-1 points

| Point | Status |
|---|---|
| 1. FWE level | Resolved. Stated in each conclusion, the section text, the Summary and the README. |
| 2. EEG derivation | Resolved (cell 96). |
| 3. Unstable fig6 results | Resolved. The joint reading was run under five seeds. ANOVA p = 0.14, C against A p = 0.096, C against MI_post p = 0.0046. |
| 4. Missing xp102 run | Mostly resolved. The effect on xp102's post-hoc region is still not stated (see below). |
| 5. Unmatched A and C means | Resolved (cells 64 and 65). |
| 6. Circular selection | Resolved. Tests with the region or filter chosen on other runs, and shuffles for MI_pre and MI_post, were added (cells 90, 109, 130). The code does what the text says. |
| 7. Cluster p-value | Resolved. The formula now uses the three-dimensional term, and cell 29 lists the clusters. |
| 8. xp110 mirror | Resolved. Disclosed in cell 15 (100 against 215 voxels, 14.5 mm). |
| 9. 100 µV limit | Resolved as disclosure. |
| 10. Timing | No change was needed. |
| Unchecked items | Trigger counts (cell 11), score margins (cell 19) and the registration overlay (cell 14) are now shown. |

**What remains and bears on a conclusion**
1. The Summary sentence on the added value of NF should be limited to the main analysis.
2. xp102's post-hoc region comes from a concatenation without its EEG-NF run. This also touches tests that do not use A or NF1: fig6-nf-above-mipre, fig6-bimodal-above-mipost and the fMRI half of fig9-imagery-without-nf-above-zero. Their deviations do not mention it. I do not expect it to change an outcome.
3. For the EEG half of fig9-imagery-without-nf-above-zero:
   - With CSP on 8–30 Hz, MI_post is not significant (p = 0.26) and MI_pre is borderline (p = 0.048) (cell 130). The outcome stays partial, but the conclusion should say so.
   - The true means exceed the shuffles only modestly: 1 to 6.5% of shuffles are as high.

**Minor.** Cell 15 says the normalized brains "follow the template's outline". The overlay shows a visible shortfall near the top of the brain in several participants, and only 80–85% of the template is covered in 8 of 10 (cell 14).

## 4. Critical findings

**No finding is rated `critical`**, and I would not raise any to it.

- **Finding 3 (events-table onsets)** is the nearest candidate, because the tables are wrong and look normal.
  - The raw EEG markers in the same dataset reveal the error (cell 7).
  - Under the first seed, using the tables' timing changes one outcome, fig6-bimodal-above-eeg-nf (cell 135). `major` is right.
- **Finding 1 (missing xp102 run):** cell 5 shows it absent in all six versions named. `major` is right.
- **Finding 2 (xp106 MI_post):** cell 16 shows 55 volumes, 56 triggers, five task blocks and 106 motion rows. `major` is acceptable.
- **Finding 5 (no questionnaire):** cell 133 supports it. `major` is right.
- **Findings 4, 6 and 7:** `minor` is right. Cell 17 supports finding 4. Finding 6 needs the one-file caveat.
