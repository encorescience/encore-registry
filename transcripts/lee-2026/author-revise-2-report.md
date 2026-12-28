The round-2 revision of `lee-2026-01` is done. No outcome changed and none is proposed: 24 claims are reproduced and 5 partially reproduced, as the verifier agreed. The full entry re-ran in a clean environment. All four notebooks passed, the entry check gives 0 errors, and every result printed before came out the same.

**Outcomes**
- `fig2a-gain-examples`, `fig2c-pii-lower-in-light` and `figs7ab-ripple-modulation` are now marked `assumed`. Their cut-offs are the claims file's readings of "often", "many" and "weak", not numbers from the paper.

**Added**
- **fig3c, missed medians:** the authors' deposited file also gives their number of splines. At the claim's seed this attempt differs from their settings twice: L14's splines and L15's ridge.
    - With their settings and the gain moved without delta, the medians are 0.065 and 0.849 bits/spike, both within tolerance.
    - Both claims stay partial, because the criterion moves the gain with delta and picks settings by cross-validation.
- **60 Hz noise in L19:** compared with 50 other frequencies, there is no clear sign that units lock to the mains, so the earlier wording is gone.
- **Smaller outputs:**
    - the clock check for the swap epoch
    - results without L19 for figs5b, figs7ab and figs7c
    - the 4.6% chance level of the shuffle within runs of 10 ripples

**Corrected**
- **Critical finding:** it now covers only the L14 pair, which the verifier confirmed as critical. The L12 pair moved to finding 2, rated major. The units table is now printed and has no column marking the pair.
- **Text:** I fixed or completed all 12 sentences the verifier listed, including the wrong delta statement for figs6c. I also restored the two omissions from its round-1 reasons.

**Recorded**
- Round 2 is recorded under `verifications` with all 29 claims and the review of the critical finding.
- `questions/lee-2026.yaml` has two new questions for a reader: the source of the fig. S6B percentages, and the contradictory turn labels in the Figure 2 legend. Neither would change an outcome.
- I added one finding that asks the authors what stands behind "often", "many" and "weak".

**Not done**
- The verifier noted that the claims file's `checks` list does not record the fig4e amendment. That file belongs to the readers, so I left it alone; the amendment is in the reader's answer and in the claim's notes.
- The verifier does not consider the fig4a rule a reasonable test of "distinct". The criterion sets that rule, so I kept the outcome with its disclaimer, which the verifier accepts.
- Nothing is committed or pushed.
