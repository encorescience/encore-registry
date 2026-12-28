The round-1 revision of `abramson-2023-01` is finished. No outcome changed, and the verifier agreed with all 16: 10 reproduced, 3 partially reproduced, 3 not reproduced, none blocked. The entry re-ran cleanly in about 2.5 minutes, its checks give 0 errors, and the attempt record fits its schema.

**Error found and corrected**
- **Outlier rule:** the verifier noted that my check against the authors' table left out the FIT slopes. Adding them showed that my outlier rule removed too few runs in some cells. The slopes matched the authors' in 556 of 594 cells before the fix and in all 594 after it.
- **FIT metric:** with outliers removed, 4 of the 12 cell-selection readings are now partial, where it was 6.
- **Peak-based claim (`figs1-peak-based`):** it now holds under all 12 readings, so it is no longer marked as resting on an assumption. Seven outcomes still are.

**Outputs added**
- **Outcomes by reading:** a table gives each claim's outcome under all 12 readings. The adopted reading (`acb`) wins narrowly over `aca`, which would make `fig3a-fixed-distance-majority` reproduced.
- **Dropped cells:** all 89 of the authors' cells that `acb` leaves out have too few usable runs, 44 because of silent runs and 45 because of peaks after treadmill stop.
- **Silent runs:** the invented onsets alone explain the fall from 66.7% to 56.2%.
- **Best ROC threshold:** the bootstrap interval is -0.03 to 0.03 over cells and -0.02 to 0.04 over sessions, so -0.02 cannot be told apart from 0.
- **Smaller checks:** these cover the low power of the firing-rate test, the other form of Equation 3, silent runs in the average peak rate, the earlier script's smoothing, and per-session counts without the 16 s cut.

**Wording corrected**
- The shuffle conclusion now says the result does not survive a true 16 s cut, not that session type has no effect.
- Failures caused by the three missing sessions are kept apart from the others.
- The shuffle seed is described as the registry's standard one.

**Not done**
- I added no question for a reader. The verifier found reading (b) of Equation 3 unclear, not misread, and both forms put every cell in the time class.
- I did not look up the published author response or the eLife XML equations, because no result here uses them.

Nothing was committed.
