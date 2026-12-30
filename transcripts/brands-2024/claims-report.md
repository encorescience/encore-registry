I wrote `claims/brands-2024.yaml` with 28 claims, and the quote checker reports 0 problems. Nothing was committed.

**Text read**
- I read the version of record (PMC11166327): main text, Methods and all supplement legends.
- I opened Figures 3 to 9 on the publisher's site, S1, S2, S4, S5, S7 and S8 Figs, S1 to S4 Tables, and the published review letters. The other supplementary figures were read from their legends only.
- I read the code in `tAdaptation_ECoG` (commit 09cd778) and `ECoG_utils` (commit 1dd4ea4).
- Of the dataset, I saw only its title and archive description.

**Counts**

| Claims with | Number |
|---|---|
| Quote | 28 |
| Criterion | 28 |
| Statistics (18 entries) | 10 |
| Expected values | 3 |

All claims use the dataset's own recordings.

**Details left open, with the readings named**
- **Broadband bands:** drop every band touching 60, 120 or 180 Hz, or do the same from 80 Hz up.
- **Responsive electrodes:**
  - z-score across time samples, or across trials as in the code.
  - Six electrodes were assigned by hand; use the authors' list, or only the 73 atlas-labelled ones.
- **d′:** variance over time or over trials; scrambled images in or out of "other".
- **First-response estimate:** plain mean or the code's running average.
- **Model fit:** vector of errors, or the code's single summed error.
- **Model comparison test level:** 0.01 or 0.008.
- **Findings with no measure in the paper:** sustained level, decay of the second response, growth with duration, "longer" intervals, rise of normalization, offset response and "more pronounced". Each has a named measure or readings in its criterion. A few cut-offs for full or partial reproduction are also mine.

Where Methods and code disagree (baseline window, onset threshold, half-maximum, trials used), the Methods lead and the code is a variant.

**Contradictions in the paper**
- The text says the exponent n is higher in VOTC and LOTC, but Figure 7C shows it lower. The claim follows the text and the criterion notes the conflict.
- The tau2 values in Figure 7C lie outside the code's bounds for that parameter and look like the shift parameter.
- The Figure 2C legend swaps the V1-V3 and VOTC counts (15 and 17). I used 17 and 15, as S3 Table and the Data summary give.
- The text and legends disagree on the direction of the model's recovery (Figure 6C) and of the A+S model's (S1D Fig). I followed the legends.

**Missing from the paper**
- It prints no summary-metric values and no exact p-values. The recovery values at 533 ms (88, 71 and 73%) are read by eye from Figure 6A and serve as expected values.
- The hand-assigned electrodes are not identified.
- `mkSuppFigure4.py`, the script for S1B and S1C Fig, is not in the repository.
