Round 1 of `wijngaarden-2020-01` is answered: two outcomes changed, and every point in the report was fixed or addressed. The entry was re-run (72 s) and passes its checks with 0 errors, and the conclusions match the new numbers. Nothing is committed.

Of 71 claims, 6 are now reproduced, 4 partially reproduced, 1 not reproduced and 60 still blocked. Four of the tested outcomes rest on an assumption.

## Outcomes that changed

| Claim | Before | Now | Why |
|---|---|---|---|
| `fig1e-border-cell-fraction` | not reproduced | partially reproduced (assumed) | 594 of 6827 cells, 8.70%, is within tolerance; both counts are too high |
| `fig4i-hemispheric-bias` | reproduced (assumed) | partially reproduced (assumed) | the left mean is now -154°, outside tolerance; the right is 41° |

- **Cause of both:** seven days have two recordings and no `spatialCorr`. The other 27 two-recording days do have one, so I now take only the first recording as regular on those seven.
- **How much `fig1e` depends on this:** with both recordings regular it would be 7.95%, which is not reproduced. Every affected claim shows the other readings.
- **`fig4i` is a close call:** 33 of 66 left-hemisphere cells are contralateral, 23 are not and 10 sit on the midline. I split the midline cells evenly. Counted literally, 33 of 66 is not "more than half", and the claim would be not reproduced. The verifier also gave partial.

## Added or corrected
- **Border score:** the wall distance is now computed per field. 41.8% of border cells pass in either recording, and no variant reaches 50%.
- **`fig1g`:** still reproduced, but only just (p = 0.065). If the 0.5 Hz rule applies to each recording instead, p = 0.003 and it would not be. The conclusion now says so.
- **Boundary-map axis:** the notebook shows empty bins by row and the contralateral share under 16 readings. The file does not settle which row is straight ahead.
- **Rotation:** maps are now checked day by day. No day in rats 97, 246 or 247 turns by 90° in both middle recordings.
- **Unlabelled sessions:** days are tabulated against the paper's counts for the drop-edge and trimming experiments. No set of days fits, so those claims stay blocked.
- **`figs4-1d`:** the overlap with the original border cells is added (99 of 100 found). It stays blocked because the other reading needs spike trains.
- **Smaller fixes:** missing percentiles, half turns, a permutation version of the Kuiper test, chance levels and candidate exclusions for the cell count.
- **Findings:** the missing `spatialCorr` finding is raised from minor to major, because it decides `fig1e`. No finding is rated critical.

## Not done
- **Time spent near the arena centre:** this is not in the deposit, so I give the area of each distance column instead.
- **6827 neurons against the paper's 5415:** still unexplained; no exclusion I tried gives 5415.
- **Questions for a reader:** none added, as the verifier found no misreading in the claims file.
