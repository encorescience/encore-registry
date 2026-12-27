# Round 3 verifier report: Di Nardo et al. 2022 (doi:10.3390/s22134886) on PhysioNet semg 1.0.1

The claims file has 16 claims and the attempt record has 16 outcomes. Only one outcome carries a `proposed` change: fig10-min-frequency-variable-in-stance, which goes from reproduced to not_reproduced.

| Claim | Proposed outcome | Agree? | My outcome if different | Reason |
|---|---|---|---|---|
| fig10-min-frequency-variable-in-stance | not_reproduced | Yes | | See below (cell 72; text in cell 73). |

**Numbers derive from the data (cell 72).**
- The table of 48 single-leg combinations per grid is built with `bars()` from cell 69. It shows the only pass on each grid:
  - CWT (a), left leg, order grouping, fmin, all groups kept: 1.935 against 1.920 Hz.
  - The same combination on the 10 to 1000 Hz grid: 4.029 against 3.904 Hz.
- The other 47 on each grid have the swing SD higher. That includes the same reading on the right leg, at 2.653 against 4.735 Hz.
- Leg reading (c), built with `bars_both()` from cell 69, gives 0 of 24 on each grid.
- The bootstrap printouts match the record and the proposal:
  - Stance SD above swing SD in 50.2, 48.7, 49.5, 47.8 and 47.3% of 2000 draws under seeds +0 to +4000 (`SEEDS` defined in cell 20).
  - Median difference 0.001 Hz under seed +0, 95% interval -0.906 to 0.930 Hz.
  - 56.3 to 58.7% on the wide grid, and 10.5 to 11.2% for the right leg.
- The bootstrap uses `std(ddof=1)`, the same as the pandas `.std()` behind the table. Its median is close to the observed difference of 0.015 Hz, so it resamples the same statistic.

**The choice was not made to reach the result.**
- The bootstrap is run on the one combination that passes. It resamples subjects, which are the unit the bars are averaged over.
- It is run under all five seeds and on both grids, and the right leg is shown as a comparison.
- Without it the argument would still stand: 47 of 48 combinations on each grid and 48 of 48 under leg reading (c) go against the claim. The bootstrap only confirms that the single pass is a tie.
- The proposal also makes fig10 consistent with fig9, where a literal pass that measures the grid edge was set aside. That inconsistency was my round-2 objection.

**The criterion as written.** The criterion says reproduced "when, under one reading, the SD across stance bars exceeds the SD across swing bars". Taken literally, the 1.935 against 1.920 Hz combination meets it. The proposal departs from the letter of the criterion, and the record says so openly. I accept the departure for two reasons:
- The criterion sets the SD across bars as its own measure, since the paper gives none. A difference the resampling cannot tell from zero does not show that stance varies more, which is what the criterion is there to test.
- Every other reading, on each leg, on both legs together and on both grids, goes the other way.

This is the outcome I gave in rounds 1 and 2.

**Possible misreading of the paper in the claims file (reported, not corrected).**
- The quote is "Minimum frequency variability was also detected, mainly during the stance phase". It could refer to variability within strides or within subjects, not only to the spread across bars. The criterion fixes the SD across bars and does not test the SD over strides within subjects.
- This is the measure that fig9's criterion adds for the maximum frequency. For fig10 the notebook does not compute it, so I cannot say whether that reading would change the outcome.
- On the 20 to 450 Hz grid the minimum frequency is on the bottom edge in 83 to 87% of co-contractions, under frequency reading (a). Any measure of its variability there is mostly set by the grid.
