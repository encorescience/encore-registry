# Verifier report, round 2: Brands et al. (2024), OPENNEURO:ds004194 v3.0.0

Cell indices refer to `reproduce_brands_2024.ipynb` unless marked CV (`cross_validation.ipynb`). I did not re-run the notebooks or download any data.

## 1. Outcomes and assumptions

The claims file has 30 claims and the attempt record has 30 matching outcomes: 25 reproduced, 4 partially reproduced, 1 not reproduced. **I agree with all 30.** This includes the two that changed after round 1, `fig5b-second-response-shape` (now partial) and `fig7c-exponent` (now not reproduced).

**The exponent n: weighing the new variant (cells 16, 74).** With the shift held at 30 samples and the fit converged, n is 0.72/0.97/0.91, which would be "reproduced". My round-1 sentence "No reading supports the claim for LOTC" still holds for the claims file's two readings, but not for this variant. I keep "not reproduced" for three reasons:
- The variant fixes a parameter that the Methods say is fitted, and fixes it at an arbitrary start value.
- It fits worse than the free-shift fit, whose summed error is 0.959 of the variant's in the median.
- It is outside the claims file's readings.

It does show that n is fragile. "Fixed" and "sum" share the same objective and constraint and differ by only 0.6% in median error, yet give different orders of n.

**Outcomes marked `assumed: true` (7)**

| Claim | Stated | Reasonable |
|---|---|---|
| electrodes-category-selective (selection within the 79) | yes | Yes. The paper says "A subset of these electrodes". One of the authors' 26 (G03) contradicts it, and this is disclosed. |
| fig4c-fwhm (authors' list) | yes | Yes |
| fig5b-second-response-shape (reading (b) of decay) | partly | Yes, but a second dependence is not listed; see section 3, item 1. |
| fig6b-average-recovery (authors' list) | yes | Yes |
| fig7c-exponent (residual at all samples, shift fitted) | yes | Yes |
| s1bc-two-channel-response-shape (533 ms stimulus) | yes | Yes |
| s1d-two-channel-recovery (authors' list) | yes | Yes. The main reading passes by only 5.25 against 5.03 points (cell 101). The summed residual, the stored fits and the held-shift fit support it more clearly. |

The three `seed_sensitive` flags match the printed letters (cells 32, 51, 101).

**Where the claims file misreads the paper or is stricter than it**
- **fig4c-fwhm-grows-with-duration:** the paper's "to a lesser degree" is about growth, but the criterion compares mean differences.
- **fig5b, reading (a):** the area measure includes the peak, which the paper names as a separate cause.
- **s1bc:** the criterion counts an offset maximum of any size. The Discussion says only that "we did not observe strong stimulus offset responses", so small bumps in the data do not contradict the paper. The author's question about a margin is justified, and a margin would probably give "reproduced".

## 2. Sentences the outputs do not support

**Bearing on a conclusion**

1. **Attempt record, finding 11:** "Together these move average recovery by 1 to 3 points and change no outcome." This is false for fig5b. In cell 45, the row "all of the code's choices | (b) time to half" gives RRRRR against PPPPP in the main row.
2. **Attempt record, finding 17:** "Under the claim's seed they give the same outcomes". This is false for fig5b. In cell 45, "first response (b) | (b) time to half" gives RRPPR, so the claim's own seed gives "reproduced" (1.086 against 1.079).
3. **Attempt record, finding 2:** "the claims tested with the authors' stored parameters have the same outcomes as with new fits to the correct input." This is false for n as now adopted. In cell 74 the stored fits give PPPPP and the adopted vector fits give NNNNN. It holds only against new fits with the summed residual.
4. **CV cell 11:** "p is 0.046 to 0.142, never below 0.01". This is true for separately drawn electrodes only.
   - The paragraph also cites the same-electrodes test ("p 0.034 … still above 0.01").
   - That test reaches **0.005** at seed +3000 (CV cell 10), and this is not mentioned.
   - The record's notes and its response ("none reaches 0.01") have the same omission. The outcome stands, because the code's test draws electrodes separately.
5. **Cell 105:** "under the claims' own seeds only the exponent n changes its outcome". Cell 104 runs eight claims. It does not run six other claims that use the DN fits (s2, s4-s5, fig8-dn, fig8c-dn-overestimates, s7-s8, fig9) or the two cross-validated ones. The sentence should say "of the eight claims tested".
6. **Cell 135:** "Two outcomes are fragile". Three are marked seed-dependent. The omitted one, s1d, has the narrowest margin.
7. **Cell 135:** "Holding the shift reverses the order of n between areas." **README:** the order "depends on whether the shift of the model is fitted … or held, as in the code."
   - Only the held *and converged* variant puts both higher areas above V1-V3.
   - The code's own held-shift fits give 1.04/1.05/0.96, with LOTC lowest (cell 74).

**Minor**

8. **Cell 114:** "The area labels in the same rows are not affected: the notebook takes them by name from `electrodes.txt`."
   - The main analysis takes areas from the list's own `varea` column (cell 1, `LIST79`). Only the rule-based selection uses `electrodes.txt`.
   - No cell prints a row-by-row comparison. The matching counts in cell 9 (200 ms rows) support the conclusion indirectly.
9. **README:** "Epochs cut from the broadband files equal the authors' epoch files". Cell 3 compares one channel per patient.
10. **Cell 123:** "so the files come from a *later* run of the script". The settings come close to the stored values (0.547/0.555 against 0.540/0.547), but nothing shows the order of the runs.
11. **README:** LOTC does not differ from V1-V3 "in response shape". Only time-to-peak and the width at 533 ms were tested (cell 107).
12. **README:** "about 7 minutes". Cell 134 prints 8.2.
13. **Attempt record, fig5b deviation:** the peak-divided area "agrees with (b)". This is not so for the atlas-labelled electrodes, where it gives RRRPR against PPPPP (cell 45).

I found no other unsupported sentence in the Result cells, summaries, README or outcome notes.

**My round-1 reasons in the record.** They are given in my words, shortened, with the right outcomes and agreement flags. Four omissions matter somewhat:
- **fig5b:** the sentence about dividing by the peak is dropped, so "LOTC then shows no faster decay" has lost its premise. My statement that the RRRRR rows should not count as independent evidence is also missing.
- **fig7c-exponent:** the evidence for mislabelling (published "n" close to the stored scale) is missing.
- **s1bc:** "The authors' stored fits give P under both readings" is missing.
- **fig4c-fwhm-grows:** "Rank correlation does favour LOTC (0.94 against 0.70)" is missing.

## 3. Round-1 points

| Point | Status |
|---|---|
| B1 decay confounded with peak | Resolved, with the remaining item 1 below |
| B2 choice of residual for n | Resolved: vector leads, the reason is stated, stored Figure 7C values are printed |
| B3 growth of the width | Resolved in the notebook and record. The README table shows plain "Reproduced" without the caveat. |
| B4 offset measure | Resolved as far as the criterion allows: sizes, intervals and times are printed (cell 98) |
| B5 electrode pool and d' window | Resolved: 36 combinations, none matches all three counts (cell 12) |
| B6 area and patient confounded | Resolved by disclosure and a within-patient bootstrap (cell 107). The limitation itself remains. |
| B7 borderline p-values | Resolved for the two claims named |
| B8 convergence | Resolved for the eight claims in cell 104 |
| B9 single fold draw | Resolved for the deciding comparison (CV cell 10). For fig3c it is disclosed only. |
| B10 hand-assigned electrodes | Resolved by disclosure |
| Broadband checked in one patient | Resolved: r at least 0.9992 in 12 electrodes (cell 7) |

**What remains that bears on a conclusion**
1. **fig5b** also rests on the plain mean for the first response. With the code's running average the claim's own seed gives "reproduced". Add this to the assumption, and correct findings 11 and 17.
2. **s1a:** report the same-electrodes p of 0.005 at one fold draw.
3. **Finding 2:** except n from "the same outcomes".
4. **Held-shift check:** limit the heading of cell 105 to the claims tested, or run the other six DN claims.
5. **Summary:** name s1d as fragile, and correct the sentence on holding the shift.
6. **All LOTC against V1-V3 claims** stay limited by the patient confound. This is stated adequately.

None of these changes an outcome.

## 4. Critical findings

One finding is rated `critical`: **number 1**, the coordinates in `electrodes_visuallyResponsive_manuallyAssigned.txt`.

- **Does the named cell show it?** Yes. The output `finding-coordinates` is cell 113, and it prints:
  - 14 of 38, 0 of 7, 3 of 15 and 16 of 25 mismatched rows, which is 33 of 85.
  - A largest error of 142 mm (PT01 of sub-p11).
  - A match to row `electrode_idx` of `coordinates.txt` in every row.
  - Median distances to the BIDS position of 7.0, 11.0 and 15.6 mm for the listed values, against 1.4, 4.3 and 3.8 mm by name.
- **Not shown by that cell:** "The area labels are not affected" (section 2, item 8).
- **Is `critical` right?** Yes. Positions are filed under the wrong electrode, the values look plausible, and nothing in the file reveals it. An analysis of location that takes them as given comes out wrong. Two limits are worth adding to the finding:
  - Some errors are small. The three sub-p11 grid examples printed are off by one neighbouring contact, about 2 to 3 mm.
  - No claim tested here uses the coordinates.
- **Versions:** the finding gives no `versions` or `fixed_in`, so there is nothing to check. Only 3.0.0 was read.
