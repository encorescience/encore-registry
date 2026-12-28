The round 2 revision of `payne-2023-01` is done, and no outcome changed. The verifier agreed with all 36, so the count stays at 12 reproduced, 5 partially reproduced and 19 not reproduced. I propose no changes, so no third round is needed.

The clean run passes (559 s). All earlier results came out the same, the record's notes match the notebook's conclusions, and nothing is committed.

## Corrected
- **`table3-capsaicin-increase`:** the claim that the change is undefined in "every other reading" was wrong. Of 384 readings, 202 leave all three rats undefined and 4 define all three.
- **`integrated-pressure-saline-rats`:** I had said scale, combination and window matter most. How the voids are combined (0.38 of the variance) and rectification (0.17) matter; scale and window do not.
- **`fig6-integrated-strongest`:** the statement about time alone is now limited to rat 225, where it holds in all 24 readings. In the adopted reading it holds in 10 of 14 rats.
- **Nerve block claims:** "peak gone" is now limited to the mean correlation near the control lag, with the counts of voids that still have a peak. The two pelvic block conclusions now give the outcome under both weaker rules for the control.
- **`fig5b-accessory-cut-example`:** no longer marked as resting on an assumption, which leaves 21 that are.
- **Smaller fixes:**
  - The `fig3a-ecap-example` and `fig3c-ecap-lag-alignment` deviations now describe the rule used.
  - `accessory-ttx-small-decrease` names the assumption it rests on.
  - The Summary no longer lists rat 215's crush under what holds.
  - Finding 10 now includes rat 203.
  - The two gaps in the round 1 record are filled.

## Added
- **Duplicate recordings:** the check the README named is now in the notebook, and it finds none.
- **Filter information:** the dataset's documents and recording headers mention no filter.
- **Other outputs:** the gap in rat 217's file, the timing of voids for `fig4-fast-afferent-timecourse`, and the Igor lines showing the order of the correlation.

## Not done
- **Acquisition settings:** the binary `.ccf` files beside each recording may hold filter settings. I did not decode them, and finding 5 says so.
- **Reader questions and critical findings:** there were none to record.
- **Run time:** the README and `entry.yaml` still say about seven minutes, but this run took just over nine. Editing them would have needed another full run.
- **Limits that remain:** the paper's rats and voids are unknown, and evoked responses are detected at the noise level. The dataset can't settle either.
