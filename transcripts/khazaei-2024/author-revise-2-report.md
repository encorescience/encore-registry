I've finished the round-2 revision of `khazaei-2024-01`. The entry's checks give 0 errors, and the full re-run passed in about 27 minutes. Nothing is committed.

**Outcomes.** None changed, and none has a `proposed` change. The verifier agreed with all 14.

**Corrected**
- **P-value range:** for `hpi-1back-higher-than-3back` it is now 1.1e-34 to 4.3e-06.
- **Miscoded block:** it is the eighth 3-back block, not the seventh.
- **Targets:** they are about 23% of trials once code 1 is counted.
- **Wording:** I fixed the sentences on deoxygenated haemoglobin, the HbT window, the "a little weaker" claim, participant 2's performance index and the run time.
- **Round-1 cell numbers:** the record now says they refer to the earlier notebook.

**Added**
- **The paper's printed performance curve:** I read it from Figures S1 to S5, where it is the same for all five participants.
    - With it, this dataset's HbO gives correlations close to the printed ones, at the paper's region and session for 4 of 5 participants.
    - By the criterion that would be partial. It is a comparison only and decides no outcome.
- **Participant mapping:** it no longer rests on circular support. With the printed curve, ascending order fits the printed r values far better than any of the other 119 orders.
- **Skin conductance:** I ran variants with a wider rise-time limit and with participant 3's spikes removed. No outcome would differ.
- **`performance-drop-earlier-calming`:** the paper's own curves fail this criterion, so "not reproduced" is now described as weak evidence against the paper.
- **Deoxygenated haemoglobin:** the notebook now shows total minus oxygenated haemoglobin as the likely way to recover it.

**Findings.** Finding 1 stays `critical`, with the verifier's agreement. I split the answer-key finding as the verifier suggested:
- The miscoded block stays `major`.
- The 26 other wrong keys per subject are the new finding 13, rated `critical`. The verifier has not reviewed it in this form.

**Questions for a reader.** I added two, on the criteria of `performance-drop-earlier-calming` and `hpi-elevated-exciting-except-p2`, and updated the one on the shared curve.

**Not done.** I left the claims file alone, including its header saying the supplement's figures could not be rendered; that point is in the questions file. How the authors made their shared curve is still unknown, because it is not the mean of the curves decoded here. The record asks them.
