The round-1 revision of `brands-2024-01` is finished, and two outcomes changed. The final `python tools/entry.py all entries/brands-2024` passed with 0 errors. Apart from timing lines, both notebooks print the same output as the run the conclusions were written from. Nothing is committed.

## Outcomes
The totals are now 25 reproduced, 4 partially reproduced and 1 not reproduced. All 30 match the verifier's outcomes.

- **`fig5b-second-response-shape`: reproduced → partially reproduced.** The decay measure is now the area after the peak without mixing in peak height. The ratios are 1.09, 0.91 and 1.12 for V1-V3, VOTC and LOTC, so the claimed ordering across areas does not appear.
- **`fig7c-exponent`: partially reproduced → not reproduced.** I now use the fit the Methods describe, with the shift fitted. It gives n = 1.06, 0.77 and 0.70 for V1-V3, VOTC and LOTC.
    - **For round 2 to weigh:** the result depends on the fitting choice. Holding the shift at 30 samples gives 0.72, 0.97 and 0.91, which would count as reproduced. The authors' stored values are 1.00, 1.03 and 0.97.

## Added
- **Broadband signal:** the recipe is checked on one run from each of the four patients (r above 0.999 in 12 electrodes).
- **Category selectivity:** d' is computed over three time windows. No combination gives all three published counts, so this stays partial.
- **Model fits:** there is a fixed-shift variant, plus a check of how the shift and the stopping point affect the results.
- **Offset responses:** sizes now have 68% intervals. In LOTC the model predicts 0.23 and the data show 0.02.
- **Cross-validation:** the V1-V3 model comparison is repeated over five fold draws with the summed residual. The DN model leads in each, but p runs from 0.046 to 0.142, so `s1a` stays partial. The notebook also reports how often fits stop at the evaluation cap.
- **Area and patient:** areas are compared within the two patients sub-p13 and sub-p14.
- **New finding:** a minor one about the authors' stored Figure 7C values.

## Corrected
- The affected conclusions, summary, README (with a new "Limits" section) and record notes match the new numbers.
- The record's `verifications` section now has round 1, including the two disagreements.
- `questions/brands-2024.yaml` is new and raises two reader questions, on `fig4c-fwhm-grows-with-duration` and `fig5b-second-response-shape`. No claims were changed.

## Not done
- **Five fold draws with the summed residual for all electrodes (`fig3c`):** this would bring the notebook close to its 60-minute limit, so it was run for V1-V3 only.
- **`s1bc` stays partial:** its criterion counts any local maximum, and I did not reinterpret it.
- **Machine differences:** the verifier's fits differ slightly from mine (S1D ranges of 4.8 and 3.8, against 5.3 and 5.0 here). I recorded this but did not remove it.
