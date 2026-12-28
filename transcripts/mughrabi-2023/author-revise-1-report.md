The round-1 revision of `mughrabi-2023-01` is done. The entry ran from a clean environment with 0 errors, and the round is recorded under `verifications`. Nothing is committed or pushed.

## Outcomes
The record now has 9 reproduced, 3 partially reproduced, 6 not reproduced and 10 blocked, the same as the verifier's outcomes.

Three outcomes changed from partially reproduced to **not reproduced**:
- `fig2a-spns-transient-not-sham`
- `fig2a-magnitude-duration-intensity`
- `fig2b-qo-spns-intensity`

Each holds in 1 of 2 animals, and the criterion asks for "most", so I had been wrong to count that as partial. The text now says these results come from the integration-window rule and are not evidence that the effects are absent. Over one fixed window, which is not in the paper, both animals have a Qo above sham, and Qo and peak current rise with intensity.

Three reproduced claims are now marked as resting on an assumption. For `fig1c-io-dose` and `fig1d-detection-threshold` it is how the dose labels are read. For `fig3f-splanchnic-elicits` it is that the stimulation trains differ from the paper's.

## Added or corrected
- **Unfinished signals:** there is a table of Qo over a fixed window for every recording. A test on four real recordings shows that the authors' code gives an unfinished signal a window only if the recording is short.
- **Lidocaine:** the text now says that p = 0.008 with the whole recording does not support the claim.
- **Authors' example recordings:** these are shown beside the Figure 2 claims and decide nothing. In a third animal the sham also gives a window, so the full contrast holds in 1 of 3.
- **Shams of the norepinephrine (NE) animals:** their Qo is now printed. One (3.16 uC) is above that animal's lowest NE dose.
- **The 19.84 uC mismatch:** the value in the authors' table is that trace's integral up to sweep 703, while the table's window runs to 1800.
- **Smaller points:** I added an artefact table for the vagus and splanchnic recordings, the optogenetic frequency confound, the limits of the latency test and the negative Qo values.
- **New findings (13 to 15):**
  - The dataset holds only animals that responded.
  - Four large signals never reach the end the authors' algorithm needs, although the readme says recordings run until baseline.
  - The code's padding of short recordings is not in the paper's methods.

## Not done
- **Vagus and optogenetic stimulus timing** is still not confirmed by the recordings. It rests on the authors' table, which has no optogenetic recordings.
- **Three points can't be settled** from the public files: which of the paper's animals these are, whether the saline and NE volumes were equal, and how the authors scored unfinished signals. The last is recorded as a question for them.
- **No reader question was added**, because the verifier found no misreading in the claims file.
- **The sham-label finding keeps its `critical` rating**, which is reviewed in round 2.
