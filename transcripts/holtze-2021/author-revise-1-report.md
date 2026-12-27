The round-1 revision of `holtze-2021-01` is finished, and no outcome changed: 24 claims are reproduced and 1 is blocked. The verifier agreed with all 25. The final clean run passed with 0 errors (326 s), and nothing is committed.

## Main new result
The verifier asked for the tracking tests to be rerun with a true 15 Hz envelope, as the Methods describe. The deposited envelopes were not made that way. The criteria specify the deposited ones, so the outcomes stand, but several results depend on them:

| Result | Deposited envelope | 15 Hz envelope |
|---|---|---|
| Ignored peak | 50 ms | 80 ms |
| Difference between the two increases | p = 0.122 | p = 0.046 |
| P3 against attended change | r = 0.465 | r = 0.271, not significant |
| Attended against ignored change | r = 0.416 | r = 0.252 |
| Median attended change, lower intelligibility | above zero | -0.0003 |
| P3 against ignored change | r = 0.538 | r = 0.615, above tolerance |

With the 15 Hz envelope, tracking still exceeds the control, attended still exceeds ignored, and both still rise after the name.

## Corrected
- **`fig3b-detected-names-p3-amplitude`:** the conclusion now says that "non-significant" does not hold under the main rule (p = 0.035).
- **`fig4-ignored-peak`:** the conclusion states that the outcome depends on leaving out the two eye (EOG) electrodes, and that the peak is prominent only from 0 to 100 ms.
- **`figs2-increase-in-both-conditions`:** the disagreement between the two readings is stated first, and the missing variants were added.

## Added
- **102 ms delay:** two checks that don't use the paper's values both show the events are already corrected. The brain's response to the start of the sound comes 113 to 124 ms after it in every block. The EEG also jumps exactly 102 ms before the block marker in 84 of 105 block starts.
- **0.60 correlation:** this is slow drift between sub-002 and sub-003; it disappears after a high-pass filter.
- **Other outputs:** scalp maps at 50, 158 and 760 ms, the envelope check extended to all five blocks, and the relevant lines of the authors' code.
- **Two findings:** the `boundary` events lie 102 ms after the real joins in the recordings (minor, no outcome changes), and the code's envelope filter does not do what the Methods say.

## Not done
- **No question to a reader:** the claims file's header repeats the Methods' description of the envelopes. That is what the paper says, so it is not a misreading; the mismatch is recorded as a finding about the data.
- **One 15 Hz filter length tried:** the Methods give none. The p = 0.046 is close to the threshold and could move with another length.
- **Main-text figures:** they are not under `paper/`, so the maps could not be compared with the published panels.
