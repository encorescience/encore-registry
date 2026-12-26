The round-2 revision of `zheng-2026-01` is finished. No outcome changed and none is proposed for change, so a third verification round isn't needed. The verifier agreed with all 31 outcomes: 10 reproduced, 8 partially reproduced, 3 not reproduced and 10 blocked. The entry re-ran cleanly in 147 s with 0 check errors, and I haven't committed anything.

## Corrected
- **`fig6c-time-to-valley-differs`:** I withdrew the suggestion that too few thalamus runs explains the failure. All 41 deposited traces also miss significance (p = 0.0665). The gap comes from latencies read off the traces differing from the values the authors deposited.
- **`fig6-remote-similar-to-direct`:**
  - The order of valley and peak is now declared as an assumption. With either order allowed, the claim would be reproduced.
  - The difference in time to peak is confounded with subject and day. Insula runs don't differ from thalamus runs of the same day (p = 0.87) or the same subject (p = 0.36).
  - I kept the outcome because the criterion compares all runs.
- **`fig2f-tactile-lfp-faster`:** the record now says that "partially reproduced" departs from the letter of the criterion. The 0–500 ms window alone would give "not reproduced".
- **`fig6j-insula-fus-spiking`:** the result of using the paired test for both parts is added.
- **Wording:** I fixed the Summary, findings 1, 3 and 8, the text on tactile bins and unit channels, and one deviation wrongly marked "Assumed".
- **Figure:** the LFP trace and amplitude figure now shows the adopted run set and window.

## Added
- **Empty channels:** every sample in all 21 files with 96 channels was checked, and channels 33 to 96 are zero throughout.
- **4 Hz grid:** the spectral peak is at 4 Hz, so the outcome is the same.
- **Gamma, ultrasound against tactile:** with a baseline that ends before the response, gamma differs at 4 steps instead of 11. Every band still differs somewhere.
- **Record:** round 2 is recorded for all 31 claims and for the one `critical` finding (duplicate sessions), which the verifier confirmed. A new last finding notes that the paper calls Figure 1b both group-level and from one subject.

## Not done, and why
- **No reader question:** the verifier found no misreading in the claims file that changes a test. Its remarks on the file's header and on Figure 1b are in the record.
- **Ultrasound pressure per run:** the dataset doesn't give it, so it stays unknown.
