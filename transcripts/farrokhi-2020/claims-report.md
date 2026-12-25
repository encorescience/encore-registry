I wrote `claims/farrokhi-2020.yaml` with 36 claims, and the quote checker reports 0 problems. Nothing is committed.

**Text read**
- I read the full text with Methods and Figures 1 to 15, opening the PDF for the figures.
- The file header says "version of record", but every page is stamped as the author submitted manuscript, JNE-103206.R2. The claims file notes this.
- The paper cites no supplement and links no code. I read the dataset's published description, but none of its data or files.

**Counts**

| Field | Claims |
|---|---|
| Quotes | 36 |
| Statistics | 15 |
| Expected values | 16 |
| Criteria | 36 |

All claims use the paper's own recordings.

**Details left open, with the readings named**

For O1 to O7, the first reading is the base and the others are varied one at a time. The paper gives no preference for O8.

| | Open detail | Readings |
|---|---|---|
| O1 | Labelling idle and movement samples | Whole movement cycle, or hand in motion by speed. No threshold is given for either, so the author must assume one and vary it. |
| O2 | Place of the 1 s window | Ends at t, or centred on t |
| O3 | Cross-validation folds | Contiguous blocks, or random samples |
| O4 | Constant in the linear models | None (as equation 10 is printed), or added |
| O5 | Kalman filter | State of position, velocity and acceleration, or position only. One filter per direction, or one joint filter. |
| O6 | Unit for tests and spread | Session by direction, or session means. "±" is read as the standard deviation. |
| O7 | Test for comparing three or more methods | Friedman with Tukey-Kramer, or pairwise rank-sum |
| O8 | Mutual information estimator | Histogram, or nearest neighbour |

- **Single claims:** some criteria name further readings, such as which bands count as "high", the window after movement, the LDA weight scaling, and the PCA state features.
- **Measures fixed by me:** the paper judges Figures 4 to 7 by eye. I fixed a measure for those claims, and each criterion says which parts the paper does not give.
- **Kalman state:** the position, velocity and acceleration reading comes from general knowledge of reference 77, which I did not read.

**Missing from the paper**
- **Example sessions:** Figures 9, 10 and 13 do not name theirs. The criteria identify them from the measured trajectory alone, or the claim cannot be judged.
- **Test names:** most method comparisons, and the "median performance" comparison, do not say which test was used.
- **Electrode order:** Figure 1(c) numbers the electrodes, but whether the dataset's channels follow that order is for the author to establish.

**Inconsistencies in the paper**
- Left-hand r in Z is printed as both 0.75 ± 0.07 and 0.77 ± 0.09.
- Some spreads differ between sections.
- The high-frequency bands include gamma1 in the Results but not in the Discussion.
