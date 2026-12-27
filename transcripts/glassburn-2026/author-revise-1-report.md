The round 1 revision of `glassburn-2026-01` is finished, and no outcome changed. The verifier's 46 outcomes match mine: 31 reproduced, 2 partially reproduced, 1 not reproduced and 12 blocked. The clean run passed in about 6 minutes, and `entry.py check` gives 0 errors. Nothing was committed or pushed.

## Changes to how outcomes are recorded
- **`fig5f-rebound-not-predictive`** now rests on an assumption. The paper gives no time limit for a rebound spike. Limits of 0.1 or 0.15 s after any step from rest would give P = 0.010 and 0.041, so the claim would not be reproduced.
- **`figa4n-projection-evoked-rate-similar`** now rests on assumptions about which steps and which recording are used.
    - The recording from -60 mV must now be a later one than the first, as the paper describes. This gives 17 and 18 cells, with P = 0.892, or 0.441 without the outlier.
    - I made this change knowing both results, and the notebook says so. Two other rules still give P below 0.05 in some ranges without the outlier.
- **`figa2h-tac1-evoked-rate-similar`** now rests on the range of steps. Up to 300 pA, which only 13 cells reach, P = 0.029.
- **`fig4i-responses-anterior-and-posterior`** is now blocked as `metadata_insufficient` instead of `data_missing`.
- **`fig5-burst-wave-no-marker`** stays blocked, but the record now says that three of its four groups were tested and agree with the paper.

## Added or corrected
- **Mediolateral test:** the paper's F of 92.32 is not a valid test of region. The conclusion now rests on the valid version, F = 71.06.
- **Post hoc model (`fig2h`):** the assumption is now stated before the tests, so it survives the handover.
- **Onset latency (`figa5c`):** every averaged trace is now plotted with its onset. Using the early inward part of cell LG361_2_11f still gives P = 0.037, so "not reproduced" stands, though the evidence is not strong.
- **Gabazine:** all 10 informative cells lose their response. The authors' notes record the result for only two cells.
- **Burst-wave interval:** it leaves the tolerance (11.79 ms) without the two cells whose current steps are inferred.
- **Missing or excluded cells:** no amplitude for the cell without a trace would change `fig4h`. The notebook now explains why LG396_1_2f has no paired-pulse ratio at -60 mV.
- **Tables the verifier asked for:** the authors' sweep notes, rebound latencies, baseline voltage and current per recording, and firing rate by cell and step.
- **New minor finding:** the middle digit of the cell codes seems to number the sections. It gives the paper's 12 and 4 sections for the Tac1 and PV mice, but nothing in the files explains it.

## Not done
- **No question for a reader:** the verifier found no misreading that changes an outcome. Its remark on the post hoc reading comes from the data, not from a misread passage.
- **`fig4i` is still untestable:** nothing in the dataset says which section is anterior.
