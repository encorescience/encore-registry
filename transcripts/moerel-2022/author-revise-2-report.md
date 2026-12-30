The round-2 revision of `moerel-2022-01` is done. The entry re-ran cleanly in 505 s, and its check and the record's schema both pass. Nothing is committed.

**Outcomes:** none changed and none is proposed for change. The verifier agreed with all 16 (15 reproduced, 1 not reproduced: `behaviour-foil-false-alarms`), so no third round is needed.

**Corrected**
- **Foil rates:** the conclusion and note now separate two cases.
  - Moving only the missing foil presses would lower the non-target rate to 0.311% and 0.315%. Moving the missing hits as well gives 0.302% and 0.300%.
  - The files do hold the press that would give participant 15 the paper's 13 of 46. It was logged 2.1 s after the foil and scored as neither.
  - At 2.5 and 3 s the ranges match the paper's, but the means are not both within tolerance. The cause is still open.
- **Non-target rate:** the match is now called consistent with the paper using the experiment's own scoring, not proof of it.
- **Smaller text fixes:**
  - The Summary and README say only the first three time points of the stored epochs were compared.
  - The notebook says the files do not show which `target_col` value is blue.
- **Findings:** the noisy-channel finding names the file its numbers come from. The foil finding says "none of the seven windows tried".
- **Round-1 record:** I added the verifier remarks that were missing.

**Added outputs**
- The time each snapshot was made, and the checksum of every dataset file read.
- The lowest foil rate and the non-target rate for each window, and participant 15's presses.
- The 308 ms onset for temporal expectation.
- The noisy channels in the raw recording.
- A new cell, `finding-foil-rates`, which shows the rates from both copies of the behaviour tables.

**Not done, and why**
- **`onset` finding stays `major`:** the verifier called this defensible but close to minor. The onsets are off by a factor of 4 if read as milliseconds, and still fall inside the recording, so their range does not show the error.
- **Figure curves:** these are still unchecked because no figure images were supplied. No claim depends on them.
- **No reader question or critical-finding review:** the verifier found no misreading of the paper that changes an outcome, and no finding is rated critical.
