The round 2 revision of `lerousseau-2022-01` is finished, and no outcome changed or is proposed to change. The verifier agreed with all 36 outcomes: 8 reproduced, 13 partially reproduced, 11 not reproduced and 4 blocked.

The full run passes in 54 minutes, close to the 60-minute limit. The check gives 0 errors, and I compared the changed text with the new outputs. Nothing is committed.

**Corrected**
- **Channel label finding:** lowered from `critical` to `major`, as the verifier rated it. The claim that blinks are left in is gone, and the evidence for the eye channel is now described as weak. The other two critical findings stay `critical`.
- **Time constants:** the earlier "10 of 13" came from searches that had not converged. With the best fit for each participant, the visual constant is longer in 13 of 13, and only the audiovisual mean depends on the search bounds.
- **Model fits to the MEG:** the notes now say that the assumed settings also decide the outcome for MCD_CORR in both tasks and for MCD_LAG in temporal order blocks.
- **Wording:** all the sentences the verifier listed are fixed, including two overstated round 1 responses. The uncheckable remark about an earlier version is removed.

**Added**
- **Critical findings:** the code now compares the duplicated run in full, and reads all 130 events files and the README for the exchanged names. Dataset versions are given for the three findings the verifier reviewed.
- **Late cluster and response:** there is now a check of how far a few epochs matter. The outcome holds in every variant.

**New weaknesses, both stated in the notes**
- **`fig4b-order-mcdlag`:** the verifier's point about the matching rule was right. With the corrected rule, setting time zero at the trigger meets the whole criterion. I kept "not reproduced" because the Methods place time zero at the first event.
- **`fig3c-activity-not-predict-order-report`:** the base p is 0.051, but it falls to 0.041 without 19 extreme trials. I kept "reproduced" because the criterion uses the test as written.

**Not done**
- **Final re-run:** after the full run I corrected only the runtime and memory figures in `README.md` and `entry.yaml`. The executed notebook still matches the entry's code, but the run stamp is out of date, so the next `run` will execute everything again.
- **Reader questions:** none filed, because the verifier found no misreading of the paper that changes an outcome.
- **Source localization:** still not run, for the reasons already in the record.
