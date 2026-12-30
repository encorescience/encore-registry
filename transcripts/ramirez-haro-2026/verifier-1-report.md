Cell numbers are 0-indexed in the .ipynb. "Main" means 27 participants, 24 folds and smoothed accuracies.

## A. Outcomes

| Claim | My outcome | Reason |
|---|---|---|
| fig2a-exp1-accuracy | blocked (data_missing) | I listed the archive: 64 files, all EEG, events or metadata, with no behavioral file. 1.0.0 is the only snapshot. The README mentions the two behavioral experiments but gives only the OSF link for code and stimuli. No part is testable. |
| fig2a-exp1-rt | blocked (data_missing) | Same. |
| fig2b-exp2-accuracy | blocked (data_missing) | Same. |
| fig2b-exp2-rt | blocked (data_missing) | Same. |
| fig3-alignment-decodable | reproduced | Onset is 148.9 ms (T1) and 149.9 ms (T2), against 150 ± 15 (cell 22). It stays at 144.9–149.9 ms when any one participant is left out. The effect is small (peak accuracy 0.506), and unsmoothed accuracies give no run. |
| fig4a-category-above-chance | partially_reproduced | Both conditions have T1 runs, but onsets are 557.9 ms (aligned) and 189.9 ms (misaligned). The curve reading gives 112.9 and 114.9 ms, just outside 90–110 (cell 25). |
| fig4a-object-above-chance | partially_reproduced | Both conditions are clearly above chance, but earlier than stated. Onsets for aligned/misaligned are 76.9/85.9 ms (T1), 77.9/88.9 ms (T2) and 71.9/76.9 ms (curve), against 90–110 (cell 27). |
| fig4a-category-time-course | reproduced | Reading (b) gives aligned shares of 0.60 and 0.71, and misaligned shares of 0.66 and 0.06. Reading (a) also holds; (c) does not (cell 31). |
| fig4a-object-time-course | reproduced | Under (a) with T2, the last runs end at 360 and 274 ms. Under (b), shares are 0.86 then 0.21 (aligned) and 0.99 then 0.42 (misaligned). T1 fails for misaligned, at 468 ms (cell 32). |
| fig4c-category-no-alignment-effect | reproduced | Main has no run with BF ≥ 3 for 9 samples. The largest BF is 3.44 at 516 ms, and 95% of samples are below 1 (cell 33). The 12-fold variant does have two such runs (B2). |
| fig4c-object-no-sustained-effect | not_reproduced | There is a 13-sample run with BF ≥ 3 at 99–111 ms, with a maximum of 902 (cell 34). This turns on the claims file's 9-sample limit (B1). |
| fig4c-object-brief-misaligned-advantage | reproduced | BF is 902 at 105 ms and 491 at 222 ms, with misaligned higher at both. Both windows hold under every combination of readings (cell 35). |
| objects-decoded-before-illusion | reproduced | Alignment onset minus object onset (aligned/misaligned) is 72/63 ms (T1) and 72/61 ms (T2), all within 25–75 (cell 36). The curve reading reverses the order in the main set (B4). |
| object-category-peak-after-illusion | partially_reproduced | Category peaks at 562 and 234 ms, after the 149 ms alignment onset. Object peaks at 107 ms for misaligned and 94 ms for the mean of the conditions, so it fails under all four combinations (cell 37). |

## B. Problems

1. **[affects a conclusion] fig4c-object-no-sustained-effect rests on an assumed duration (cell 34).**
   - The paper gives no minimum duration. It reports this same 100–110 ms effect and calls it "not sustained enough".
   - The data therefore match the paper's description, while the 9-sample criterion returns not_reproduced.
   - The run disappears at a limit of 14 samples. Unsmoothed, the longest run is 5 samples, and with 12 folds it is exactly 9.
   - The 10-sample smoothing itself lengthens runs.
   - The conclusion should say that the disagreement is about the word "sustained", not about the data.

2. **[affects a conclusion] fig4c-category-no-alignment-effect depends on the fold scheme (cell 33).**
   - The code's 12 folds give BF ≥ 3 runs at 527–536 and 556–565 ms, with a maximum of 19.3. Under that variant the claim would not be reproduced.
   - The Methods state 24 folds, so the main outcome stands, but this must be reported. The times fall in the paper's "500 to 600 ms".
   - The paper's other named time, about 200 ms, is not seen: the largest BF from 180 to 220 ms is 0.11.

3. **[does not affect a conclusion under the criterion] Alignment decoding on partial images only (cell 22).**
   - The claims file pools partial and full images and says the paper does not state this.
   - With partial images only, onset is 176.9 ms (T1) and 178.9 ms (T2), which would make fig3 partially reproduced.
   - Cell 36 does not carry this variant into objects-decoded-before-illusion. From the printed onsets, the differences would be 90–101 ms under T1 and T2 (out of tolerance) and 68/63 ms under the curve reading (within).

4. **[does not affect a conclusion] The curve reading is fragile (`se`, cells 22 and 36).**
   - `se` uses the population SD (ddof = 0), following the authors' notebook. The alignment curve onset is 63.9 ms, from a 12-sample run.
   - With the sample SD it is 138.9 ms, which would remove the reversed order in cell 36. T1 and T2 already decide that claim.
   - The sample-SD check was not run for category or object. A larger SE can only delay those onsets, so the category curve onsets cannot move into tolerance.

5. **[does not affect a conclusion] The 50 ms limit excludes an early object run by about 1 ms (`onset`, cell 27).**
   - The misaligned T1 run at 49–59 ms starts just before the limit, which is the claims file's assumption. The claim is partial either way.
   - There is also a pre-stimulus run at −35 to −27 ms (BF up to 11.6). For the object difference, the pre-stimulus BF reaches 11.9 (cell 34).
   - Short runs with BF around 10 therefore occur where no effect is possible, and the conclusions should say so.

6. **[does not affect a conclusion] The sample is smaller than the paper's (cells 3, 12 and 14).**
   - It has 27 participants, not 29, and sub-12 contributes only 19 of 24 sequences.
   - Results without sub-12 are shown. No outcome changes under the criteria, though the aligned category T1 onset moves from 558 to 151 ms. That onset is therefore unstable.

7. **[does not affect a conclusion] The object-name check failed silently (cell 4).**
   - The regex is over-escaped (`\\d` in a raw string), so all 30 object names print as `nan`.
   - The code-to-object and biological/nonbiological mapping is therefore not shown. The counts (30 objects, 2160 biological trials) and the one printed file name (`0131010_artif_socks1…`) are consistent with it.

8. **[does not affect a conclusion] Noisy channels are kept (cell 10).** Four subjects have a channel above 100 µV SD, up to 429. The paper describes no rejection, so keeping them is faithful.

**Checks that passed**
- I ran the helper functions on synthetic data. `lda_time_course` equals scikit-learn for 2 and 30 classes.
- `preprocess` equals MNE to about 1e-7. `_bf` agrees with direct numerical integration once my shorter integration range is allowed for.
- `runs`, `onset` and `smooth` behave as described.
- Whole sequences are held out, so there is no trial leakage. The same images recur in training and test, as in the paper's design.
- Chance levels (1/2, 1/2, 1/30) match the paper. Units, trial selection and windows follow the claims file.
- All reported numbers derive from the loaded data.
- I found no misreading of the paper in the claims file. Its thresholds, durations and time-course measures are its own, and are marked as such.

## C. What I could not check

- **Raw-data results.** I did not re-run the decoding on the real recordings. Real-data agreement with MNE and scikit-learn rests on cell 8, which covers one subject, one channel and four time samples. The same table for a second subject, such as sub-12 or sub-26, would help.
- **Agreement with the authors' code.** The repository was not among my materials, so statements about `functions.py`, `statistics.R` and the authors' notebook are taken from the claims file and the helper. Quoting the relevant lines in the notebook would have settled this.
- **Object and category labels.** A corrected name table in cell 4 would confirm them.
- **Partial-only alignment in the dependent claims.** Adding that variant to cells 36 and 37, including its peak time, would show whether objects-decoded-before-illusion and the peak claim depend on pooling.
- **Published figures.** Only the text was available, so I could not compare the curves with Figures 3 and 4.
- **Missing participants.** The effect of the two absent participants cannot be assessed. sub-22 has a recording but no events table, and its triggers do not identify the stimuli (cell 15). sub-06 and sub-23 have no recording.
