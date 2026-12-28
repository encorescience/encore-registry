The revision of `o-connor-2022-01` after verification round 1 is finished, and seven of the 29 outcomes changed. The final run of all three notebooks passed (36, 29 and 41 minutes), and its printed numbers match the ones the conclusions were written from. `entry.py check` gives 0 errors, and nothing is committed.

## Outcomes
The attempt now has 9 claims reproduced, 9 partially reproduced and 11 not reproduced. It was 10, 8 and 11.

| Claim | Before | Now | Why |
|---|---|---|---|
| fig4-somatosensory-anesthesia-delta | reproduced | partial | The signs meet the criterion, but over the eight mice they cannot be told from zero. |
| fig5-interneurons-delta | reproduced | partial | The SOM posterior difference is -0.009, and its interval over mice spans zero. |
| fig4-retrosplenial-anesthesia | partial | not reproduced | On six runs the delta seed difference is +0.005, so neither band has all three signs. |
| suppfig2-covariance | partial | not reproduced | The two maps for the visual seed in delta are unrelated (r -0.01). |
| fig6-som-distinct | not reproduced | partial | Three of the six comparisons with SLC are now significant. |
| fig6-pv-vip-transitivity-trend | not reproduced | partial | Four of six comparisons are now lower, up from three. |
| fig7a-wakefulness-delta-biphasic | partial | reproduced | Power is higher awake above 2.5 Hz, so the relation flips and reverts. |

- **Verifier's two disagreements:** these are the first two rows, and both now have the verifier's outcome.
- **Changes from more data:** the other five moved because of the added runs. The verifier had agreed with the earlier outcomes on three runs per session, so round 2 should look at these five closely.
- **fig4-range-greater-infraslow:** it stays reproduced but is now marked as assumed. One of 15 maps fails if range means maximum minus minimum.

## Added or corrected
- **More runs:** two new notebooks use six runs per session and decide 21 claims, on 96 runs for wakefulness and 135 for cell types. The eight claims that need all five groups stay on 99 runs.
- **Brain mask:** the old mask let in bone and cement, so I replaced it. It is drawn on every session's image, and a stricter version is run as a variant.
- **Fixes:** the bleach fit now uses the brain mask, and the biphasic test ignores stretches narrower than the smoothing.
- **New checks:**
  - registration shifts, motion traces and the violet correction
  - leaving out each PV mouse, the largest movements, or runs with unequal channels
  - tests paired by mouse, a mixed model, and 72 combinations of the open details
- **Figure 6 caution:** of 48 cell-type tests, 22 are significant when each run counts as an observation, 9 in the mixed model and 4 on mouse means.
- **Records:** round 1 is recorded under `verifications` with a reply for each claim, and the README and `entry.yaml` are updated.

## Not done
- **All 215 full runs:** they would not fit in one notebook's time limit.
- **56 graph regions:** only 35 to 37 regions are on tissue in every session.
- **Three preprocessing substitutions:** the least-squares motion estimate, the 5-pixel median filter and the 0.08 mm pixels were not compared with the paper's versions, for lack of time.
- **Question to a reader:** I added none. The verifier found no misquotation, and the seed region had been left out of the fig4-somatosensory-anesthesia-delta criterion on purpose.
