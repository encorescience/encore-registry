**Verifier report, round 1: doi:10.1371/journal.pone.0169551, ds000203 v00001**

The claims file holds 30 claims. My outcomes are 16 reproduced, 4 partially reproduced, 9 not reproduced and 1 blocked. They follow the claims file's rule: where the readings disagree, the (a) readings decide. Problems 1 and 2 list the outcomes that depend on that rule.

## A. Outcomes

| Claim | Outcome | Reason |
|---|---|---|
| recall-scores | reproduced | PP 25.38 and WP 9.54 (cell 25), against 25.4 and 9.5. |
| rt-false-memories-longer | reproduced | 1860 against 1576 ms, t(25) = 4.43, two-sided p = 0.00017 (cell 27). I recomputed the test. It still holds without sub-13. |
| imagery-subgroups | reproduced | 7 and 9 participants, means 2.86 and 0.67, t(14) = 9.62 (cell 29). The groups come from the file's own flag, because the two items are not deposited. |
| imagery-correlates-with-proneness | reproduced | All 26 participants: r = .426 (sum) or .451 (non-verbal), rho = .454, all p < .05 and within tolerance (cell 31). |
| imagery-lower-than-norm | blocked (data_missing) | The 210 participants' scores are not in the archive. The sample's own mean, 1.77, matches. |
| table1-pictures-over-words | reproduced | 4/4 regions under the (a) readings, by both O4 rules (cell 34). |
| table1-words-over-pictures | not_reproduced | 0/2. The right supramarginal cluster has 70 voxels, FWE p = 0.367 (cell 38). With 3.5 s events in SRI24 space it is 2/2. |
| table1-encoding-pictures-loc | partially_reproduced | Left cluster p = 0.107, so it fails. The right cluster exists at T = 3 (p = 0.203), so it counts only under "bilateral" reading (a) (cell 41). With 3.5 s events both sides count. |
| table1-encoding-words-none | reproduced | No significant cluster, lowest p 0.976. Clean in 16 of 16 readings (cell 50). |
| table1-encoding-words-over-pictures | partially_reproduced | 2/4: precuneus and the right temporal/angular/parietal cluster (cell 44). With 3.5 s events it is 4/4. |
| table1-false-memory-none-over-ww | reproduced | No significant cluster, lowest p 0.885. Clean in 16 of 16 (cell 52). |
| table1-false-memory-over-pp | not_reproduced | 0/2, supramarginal p = 0.586 (cell 47). With 3.5 s events in SRI24 space it is 1/2 by O4 (a) and 2/2 by O4 (b). |
| table2-imagery-correct-none | not_reproduced | PP > PW has a 284-voxel cluster, p = 0.0058 (cell 55). No cluster passes with the non-verbal score or with 3.5 s events. |
| table2-imagery-wp-ww | not_reproduced | 0/3 at T = 4.0 (cell 57). |
| table2-imagery-wp-pp | not_reproduced | 0/4 (cell 60). With the non-verbal score it is 1/4, which would be partial. |
| encoding-hallucination-none | reproduced | Clean in 32 of 32 readings (cell 63). |
| encoding-delusion-none | not_reproduced | WP > PP has a 198-voxel cluster, p = 0.030 (cell 65). This is fragile: 94 of 96 readings are clean, and p = 0.21 at T = 3.1. |
| table3-recall-pp-pw | partially_reproduced | 1/5, right caudate only, p = 0.0495 (cell 68). With the other excluded run it is 0/5. |
| table3-recall-pp-ww | partially_reproduced | 2/3: both caudates, but no calcarine or lingual cluster (cell 71). |
| table3-recall-ww-none | reproduced | Lowest p 0.947. Clean in 16 of 16 (cell 74). |
| table3-recall-false-none | reproduced | Lowest p 0.311. Clean in 16 of 16 (cell 76). |
| table4-imagery-pp-ww | not_reproduced | 0/2 in all 48 readings with the assumed clock and exclusions (cell 79). |
| table4-imagery-correct-none | reproduced | No high > low cluster, clean in 96 of 96 (cell 88). |
| table4-imagery-wp-ww | not_reproduced | 0/5 (cell 82). With the non-verbal score it is 2/5, and up to 5/5 when 3.5 s events are used too. |
| table4-imagery-wp-pp | not_reproduced | 0/2 in every reading, clock and exclusion (cell 85). |
| recall-hallucination-none | reproduced | Clean in 32 of 32 (cell 90). |
| recall-delusion-none | reproduced | Clean in 96 of 96 (cell 92). |
| scores-not-associated-with-imagery | reproduced | Lowest p 0.38 with the sum and 0.22 under any score (cell 95). I recomputed these. |
| table5-imagery-slower-false-memories | reproduced | The non-verbal score gives 2224 and 1596 ms, β .83, p = .010, R² .64, all within tolerance (cell 97). I recomputed these. |
| table5-other-response-times | reproduced | With the sum, p = .35, .67 and .73. The other scores also give no p below .05 (cell 99). |

## B. Problems

1. **[affects a conclusion] The deciding auditory score (O5) is very probably not the paper's** (cells 0, 97, 99; `AUDITORY` in `grouptests.py`).
   - The non-verbal score matches all 24 printed Table 5 values to within 0.01. The sum misses by up to 0.30.
   - It also gives the printed r = .45 (.451, against .426 for the sum).
   - `participants.json` in the archive describes items 5 and 7 as "related to auditory hallucinations" and items 4, 9 and 10 as "related to verbal hallucinations". The notebook does not mention this.
   - The paper uses one name, "auditory hallucination proneness", for this covariate in both the fMRI tests and Table 5.
   - The claims file does not misread the text, which leaves the score open. Its choice of the sum is still contradicted by the paper's own numbers.
   - With the non-verbal score and the other (a) readings, four outcomes change:
     - table2-imagery-correct-none becomes reproduced.
     - encoding-delusion-none becomes reproduced.
     - table2-imagery-wp-pp becomes partially reproduced.
     - table4-imagery-wp-ww becomes partially reproduced.
   - Any "not reproduced" for these four should state this dependence prominently.

2. **[affects a conclusion] Event duration (O1) decides several Table 1 outcomes, and evidence for 3.5 s is left out** (cell 14).
   - All 4,680 event rows in the archive have a duration of 3.50 s. The notebook lists the `duration` column but never reports its values.
   - This shows how long items were displayed, not what the authors entered in SPM, so it does not settle O1.
   - With 3.5 s events in SRI24 space, table1-words-over-pictures, table1-encoding-pictures-loc and table1-encoding-words-over-pictures become reproduced. table1-false-memory-over-pp becomes partial.

3. **[affects a conclusion] The 4 s shift of the event times is inferred from the images** (cells 6–8, `EVENT_SHIFT`).
   - At encoding it is well supported: 24 of 26 participants peak between −5 and −3 s, and the P > W map collapses without it.
   - At recall it is weak: the mean peaks at −3 s, and only 8 of 26 participants fall in that window.
   - The volume counts do not fit the explanation. If 270 volumes were collected, 267 stored means three are missing (6 s) and 265 means five (10 s), not two (4 s). Dropping five more leaves 262 or 260, not 263.
   - The two 265-volume encoding runs peak at −5 s. Eleven recall runs also have 265 volumes, and no separate check is shown for them.
   - With the times as given, both partial Table 3 outcomes become not reproduced.

4. **[affects a conclusion] The excluded recall run is a weak guess, which the notebook admits** (cells 10, 20, 21).
   - Leaving out sub-24 instead of sub-21 turns table3-recall-pp-pw from 1/5 to 0/5.
   - Four other pairs that fit the paper's subgroup sizes, all keeping sub-02, were not run.
   - At encoding, sub-23 was chosen by how unlike the others its P > W map is. That uses the outcome data, so it is mildly circular for table1-pictures-over-words. That claim also holds with sub-20 left out.

5. **[does not affect a conclusion] sub-13 has no WP trial.** The WP contrasts therefore use 24 participants at encoding and 23 at recall, not 25 and 24. Its WP response time in `participants.tsv` equals its WW time. The notebook reports both facts. It does not say in its text that sub-13 stays in P > W with WW alone on the word side (`contrast_image`).

6. **[does not affect a conclusion] The SRI24 atlas origin was tuned to the paper's printed peaks** (`SRI24_ORIGIN`). This favours O4 (a) matches slightly. It is disclosed, and O4 (b) does not use the atlas.

7. **[does not affect a conclusion] The LOC table is unclear** (cell 41). It prints "1/2" with an empty regions column, because the right side counts without passing FWE. The notebook should name the side and the "bilateral" reading used.

8. **[does not affect a conclusion] The SPM code is a port, not SPM8.** Realignment uses linear interpolation, and normalisation starts from the centre of mass. The SRI24 EPI target was made by warping SPM's template. These differences are disclosed. They could move borderline clusters such as p = 0.0495 and 0.030.

**Helper checks on synthetic data**
- Realignment recovered known motion to 0.02 mm.
- The first-level fit recovered betas of 1.99 and 0.99, where 2 and 1 were expected.
- The one-sample T map equals ordinary least squares.
- Smoothness came out at 5.05–5.10 voxels for a true value of 5.
- Family-wise error rates on null data were 8/256 (one-sample, T = 3), 15/349 (7 against 8, T = 3) and 24/561 (7 against 8, T = 4). All are close to or below 5%.

I found no hard-coded results. I also found no departure from the claims file's contrasts, covariates, thresholds or direction of test. All quotes in the claims file appear in the paper's text.

**Blocked claim.** I checked the archive itself. It has one snapshot, and its files are the 26 participants' data, top-level metadata and MRIQC reports. No validation-sample scores are there. Only the study's own mean can be tested, and it matches.

## C. What I could not check

- **Recall clock by run length.** The recall curve of cell 6 split into 265- and 267-volume runs, with a formal comparison of −3, −4 and 0 s, would show whether one shift suits all recall runs.
- **Normalisation quality.** I did not test `normalise` on synthetic data. The notebook gives only template correlations (0.98–0.99). Overlays of a few normalised mean images, especially around the amygdala, would help.
- **Group mask coverage.** The notebook does not show whether the printed peaks, such as the amygdala and inferior occipital ones, lie inside each group mask. A count of analysed voxels within 8 mm of each peak would settle it.
- **The other four recall exclusion pairs.** Their Table 3 outcomes would show how far the partial results depend on this choice.
- **Median response times (O7).** No single-trial times are in the archive.
- **The first-level results themselves.** I did not download images or re-run the notebook, as instructed, so the fMRI numbers rest on its saved outputs.
