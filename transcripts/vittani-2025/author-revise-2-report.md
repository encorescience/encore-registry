The round-2 revision of `vittani-2025-01` is finished. The notebook ran from a clean environment in 38 minutes with no errors, and the entry check passes. Nothing is committed or pushed.

## Outcomes
- **No outcome changed and none is proposed.** The verifier agreed with all 40: 13 reproduced, 18 partially reproduced, 9 not reproduced.
- **`fig6c-e-camp-mild` is now marked as assumed**, as the verifier asked. Its second match needs the peak to be looked for in the whole recording. In the first 60 s at most 1 of 4 values matches, which would be not reproduced.
- **`figs5a-d-ca-transient-camp-sustained` is now also marked as assumed**, which was my decision.
  - The arteriole onset at the first frame depends on the 100-frame filter running across the LED.
  - Filtering only the frames after the LED puts the onset after the Ca2+ peak in all four groups. Three groups then meet every condition, which would be partially reproduced.
  - I did not propose that change, because the criterion fixes the onset reading and the SI does not describe that filter order.

## Outputs added
- **Other ROIs and Blood Offsets:** the tests now appear for the seven claims that lacked them.
  - The outcomes of the four Ca2+ claims do not depend on the choice.
  - With the whole frame as the ROI, `fig1f` (q 0.049, one of its two correction families) and `fig3cd` (p 0.0495) would just cross the threshold. Their notes say so.
- **Whisker cAMP:** every recording is shown with its bleaching fit, simpler fits and a shared 30 s window. The late maximum in one 0.5 min recording is confirmed.
- **Two-photon correlation:** new checks do not exclude leftover light or crosstalk between channels, and the notes say so.
- **Startle Ca2+:** the signal rises more at the shock times than midway between them in all 7 mice.
- **Dilation rate:** a table compares all eight groups with the paper under each unit.

## Text corrected
- All 17 statements the verifier listed are corrected, removed or now backed by a printed output.
- The `fig1g-j` notes now say the match also depends on reading peaks from the filtered trace.
- The README and Summary give the `figs5a-d` dependence.
- Two questions for the paper's authors were added or widened: the peak window and the arteriole filter.
- Round 2 is recorded under `verifications` for all 40 claims.

## Not done
- I added no question for a reader, because the only misreading the verifier noted (recordings 1 and 6 in Table S1) was already asked.
- The cause of the awake controls' Ca2+ peaks was not measured, so that explanation was removed.

I also made one helper in `vittani.py` stop once it converges. This changed p values by less than 1e-8 in a direct comparison.
