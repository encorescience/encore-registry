I've revised the attempt for verifier round 1, re-run the full entry (all three notebooks pass), and rewritten every conclusion from the new outputs. Nothing is committed. The new tally is 9 reproduced, 1 partially reproduced, 36 not reproduced and 8 blocked, against 4, 3, 43 and 4 before.

**Changes to outcomes**
- **Now reproduced** (all rest on the new `code_b` detection reading, described below):
  - fig2i: 211.6 pockets per recording.
  - fig2lm: 1879 µm² and 46.6 s.
  - fig2op: 45.9 µm and circularity 0.731, now in tolerance once circularity uses Matlab's perimeter.
  - fig4h-running: 7.6 s shorter.
  - fig4j-running: 25.0% smaller.
  - fig4k: group p = 0.16 under `code_b`. The Methods reading still finds an effect (p = 0.0059), which is recorded.
  - figs15-fewer: 36.5% fewer, p = 0.0044.
- **Now not reproduced:**
  - fig3g: under `code_b` the after value is above the before value. With the whole-field rise removed, the difference is 1.5 to 2.0 points under every reading.
  - figs9: against BLI recorded at the same 6.75 µm pixel size, mNeonGreen gives more events than BLI under the code readings.
- **Now blocked:**
  - figs3b and figs3d (`metadata_insufficient`): the electrode and camera do not share a clock (see below).
  - fig1i and figs6 (`metadata_insufficient`), as the verifier gave: the puff times are missing from 15 of 16 files.
  - fig3tx, now run (`methods_underspecified`): my spot detection finds 931 to 8,395 events where the paper has 261, with no BLI dip beyond the random reference windows.
- **Kept:**
  - fig4m: now 47.9% under `code_b` with the mean amplitude. The notes say the absolute burdens are far below the paper's, so the matching ratio is weak support.
  - figs5 stays blocked, now `metadata_insufficient`.

**What I added or corrected**
- **Active area (problem 1):** the Methods reading now computes it on raw frames. On detrended frames it covered the whole field in every recording, and both fractions are printed.
- **Detection readings (problem 4):** a third reading, `code_b`, adds the code's automatic filters and its event start and end (D5 b and D7 b). Under it the KX counts, durations and sizes come close to the paper's. Amplitudes stay at 4 to 10% against 27%.
- **Adopted reading:** where the readings disagree and the criterion does not accept any reading, I adopted `code_b` and the minimum amplitude. This is recorded as an assumption.
- **Electrode clock (problem 2):** no camera trigger is in the files. Pulses on the electrode's fourth analog channel place the camera 4 to 17 s after the electrode, about the size of the lags. The fig1e, fig1f and figs8b outcomes hold under every clock variant.
- **Smaller fixes:**
  - Onsets that are never reached are now NaN instead of 0 (problem 3).
  - Whisker file inventory and the phase of the 60 s response (problem 5).
  - Matlab perimeter, checked against Matlab's own 2×2 example (problem 7).
  - Vessel overlays and an orientation check (problem 9).
  - Whole-field-corrected amplitudes (problem 10).
  - FB2319 trigger check, protocol-order variant, comment fix (problems 13 and 14).
- **Findings:** I added two:
  - nm190910-01001 is filed as a calibration but looks like a whisker session, possibly the one in fig. S5. Rated major.
  - A question for the authors about the active-area rule.

  I also updated the findings on electrode timing, the paper's own filters and manual curation, and missing data. The round is recorded under `verifications`: the verifier disagreed with 3 of my original outcomes.

**Not done**
- figs5's own test is not run: the file gives neither the two BLI regions nor a shared clock.
- fig3tx reading (b) and figs9 reading (b) are not run.
- I added no questions to `questions/`, because the verifier reported no misreading of the claims file.
- No critical findings, so there was no critical-finding review to record.
- The record's `runner.url` still points to the original author run, since I had no URL for this one.
