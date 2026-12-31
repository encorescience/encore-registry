The round 1 revision of `mishra-2022-01` is done. One outcome changed, so the record now has 1 claim reproduced and 14 blocked. The entry re-ran cleanly in 44 minutes, its checks pass, the handover package is built and nothing is committed.

## Outcomes
- **`trials-with-clicks` changed from partially reproduced to reproduced, resting on an assumption.**
  - The paper deleted "three ECG recordings"; I take these as three participants. Every possible choice of three then leaves 237 to 255 trials and 37 participants, all within tolerance.
  - This is a range, not a count. If three single trials were deleted instead, 261 are left, which is just outside the tolerance.
- **The other 14 claims stay blocked (`data_missing`)**, as the verifier agreed. I dropped my 50% power rule. They are blocked because 150 of 235 observations and 16 of 40 participants are missing.

## Corrected
- **Channel rejection:** it now follows EEGLAB's own calculation. Automatic rejections rose from 23 to 167, which changed every EEG number.
- **Right parieto-occipital theta:** this test went from p = 0.042 to 0.293 in the main reading, and runs from 0.040 to 0.316 across readings. The text states this openly.
- **A problem the verifier did not report:** my earlier conclusions did not match the executed copy, because the ICA result depends on the processor. I fixed the linear algebra setting, and three full runs on this machine gave the same numbers.

## Added
- **Stimulus variance:** now run under all 16 readings.
- **ICA checks:** convergence, band power before and after cleaning, rejected electrodes and random restarts. The cleaning is unstable: restarting it shifts power by a median of 9% to 96% per participant.
- **Robustness:** runs leaving out single participants, sets of three ECG deletions, or the four participants whose clock match is unproven, plus residual checks.
- **Data checks:** a table of clips by label, and click times for the participants without ratings.
- **Three findings:**
  - The clip numbers have no key to the film names.
  - The ECG of sub-mit123 is lost from about 1012 s.
  - The paper says 15 clips but its Table A1 lists 16.

On these few trials, some blocked claims would meet their criteria if taken literally, such as stronger coupling with familiarity. The notebook says so and explains why that is weak evidence.

## Not done
- **No question to a reader:** the claims file repeats the paper's own "15 stimuli", so I recorded the mismatch as an inconsistency in the paper.
- **Clip labels not matched to Table A1:** the dataset has no key.
- **ICA restarts on six of the 24 participants only**, to keep the notebook under an hour.
