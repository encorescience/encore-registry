The round-1 revision of `bender-2026-01` is finished and no outcome changed. The verifier gave the same outcome as the record on all 20 claims: 10 reproduced, 5 partially reproduced and 5 blocked for missing data or unclear methods, tallied as below. The clean run passes in 27 s with 0 check errors, and nothing is committed.

| Outcome | Claims |
|---|---|
| Reproduced | 9 |
| Partially reproduced | 5 |
| Blocked | 6 |

**What changed on a claim**
- **`fig4-block-starting-amplitude`** is still partially reproduced, but is now marked as resting on an assumption.
  - The current channel is labelled "mAp", and I read it as mA peak-to-peak because the Methods define the controller's output that way.
  - If it means peak, the mean is 3.6 mA and the claim would not be reproduced. Both readings are shown.
  - The conclusion now calls the standard deviation undetermined, since the missing ninth set decides it.

**What I added**
- **0% level:** the authors' saved 0% level is not the lowest heart rate of the test stimulation, as the Methods say. It is close to the rate at the end of that stimulation, within 5 bpm of its last 30 s in 25 of 26 trials. The affected conclusions for Figures 5, 7 and 8 now say they rest on the authors' levels.
- **Figure 7 significance:** with 0% at the lowest rate, gain 2 is no longer significantly slower than gains 5 and 10 (p = 0.0074 to 0.23, against the 0.005 level).
- **Block raises heart rate:** at the 30 Hz step, heart rate under block is above the saved 0% level in 25 of 26 trials.
- **Other outputs requested:**
  - plots of all 27 recordings with the detected times
  - the setpoint check
  - rank-sum tests under every reading
  - the source of the authors' classification script, and its result on their three files
  - the full R2 workbook
- **Findings:** one on the ambiguous current unit and one with questions for the authors, both at the end of the list.

**What I corrected**
- **463 s against 411 s:** the 463 s belongs to a gain 10 trial filed in place of the gain 5 one.
- **Rat ages:** the text and the finding now say which file gives which ages.
- **Figure 7:** I removed a false sentence of mine about the order of the gains in the raw signals.
- **Handover:** headings and the summary now have their own cells, so round 2 will not see the conclusions that leaked into round 1.

**Not done**
- **Linked protocol:** only its abstract could be read, so it did not settle the current unit.
- **First rat's current:** the volts-to-mA conversion is not in the dataset.
- **One trial:** the mismatch in Bimodal03-set01-trial03-gain10 is still unexplained, and the notebook says so.
- **Reader questions:** none added, because the verifier found no misreading of the paper that changes an outcome.
