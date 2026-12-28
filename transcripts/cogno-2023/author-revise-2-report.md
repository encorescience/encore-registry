The round-2 revision is finished, and all 46 outcomes are unchanged. I re-ran the whole entry with `python tools/entry.py all entries/cogno-2023`: the checks gave 0 errors and all four notebooks passed (MEC 43 min, MEC checks 32 min, PaS/VIS 24 min, Neuropixels 12 min). Results that had already been computed came out the same; the conclusions match the new numbers.

**Outcomes**
- **fig1-oscillatory-cells-calcium:** kept as reproduced, with the verifier's disagreement recorded. The verifier's objection was that the rows for the other epoch lengths had only been run under reading a. I ran them under reading b on the example session (2019-01-29): 100, 100, 99.2, 92.2 and 82.4% for 1, 10, 20, 50 and 100 s. They fall with W, and the W = 20 s count was already within tolerance under reading b, so reading b now meets the whole criterion. They fall less steeply than the paper's 99, 99, 91, 74 and 56%, which the criterion does not test; the notes say so.
- **fig1-primary-frequency-below-0p1:** I agree with the verifier. Both expected values fail under both readings: the lowest per-session maximum is 0.0227 or 0.0246 Hz against 0.036 ± 0.0036, and the highest is 0.0331 or 0.0434 Hz against 0.057 ± 0.0057. Since round 2 cannot change outcomes, it stays partially reproduced, with not reproduced written under `proposed` for a third round. The analysis behind the proposal is in the checks notebook.
- **fig1ef-neuropixels-oscillatory-units:** now marked `assumed: true`, and its unit deviation says the unit set is an assumption.

**Outputs added (checks notebook)**
- **Behaviour claims with plateaus disregarded:** fig4b, fig4c, edf2f and onset-in-running, at both plateau thresholds. None changes an outcome. Onsets rise from 15 to 35 or 26, but the ratio of onsets in running to immobility stays at 0.64 to 0.94, against the paper's 3.1 and 2.8.
- **The 11 sessions that score as oscillatory when cells without a noise point are dropped:** I re-identified the sequences there and ran edf9d, fig2g, fig2h and edf6i. Bins are 2.94 to 52.94 s, there are 247 sequences, 89.4% of intervals are 0 s with the longest at 147.7 s, and the largest run is 28. None of these outcomes would change.

**Corrections**
- **Record notes:** fig2h (354.5 s), fig2g (shortest 24.4 to 34.2 s), fig4b (removed the wrong "without the threshold" sentence) and edf7h (removed the 2019-01-30 p-value that no output prints).
- **Notebook conclusions:** edf6c (above 19.8% in 6 of 7 sessions), cells-and-sessions (the lowest count, 420, is not within 10% of 207) and the PaS/VIS cell counts (also out of tolerance, for a reason other than the number of MEC sessions).
- **Example session:** the deviation, in 12 outcomes, plus the README and the summary, now treats the 15.12 s bin and the 0.0066 Hz peak as one fact, also shared with 2019-01-28 under the code reading. The edf9d note says the match is not evidence, since the session was chosen for that value.
- **Finding 2:** it now states the lags the outputs print (0.0 s in 60585 2019-01-29, r = −0.41; −1.9 s in 60355 2018-07-31). The notebook cell that prints them now also carries the finding's tag.
- **Round 2 under `verifications`:** recorded for all 46 claims. It has no `findings` entries, because no finding is rated critical and the verifier proposed none.

**Not done**
- The reading-b rows by epoch length were run on the example session only. Running all 7 sessions would add about 35 minutes and take the checks notebook over its time limit.
- The claims that need the epoch-shuffle or locking tests were not rerun on the 11-session set, for the same reason.
- The circular-shuffle point stays open: the oscillation score is the paper's, and the notes now say the 7-session classification is uncertain because of it.
- Nothing was added to `questions/cogno-2023.yaml`, since the report names no new place where the claims file misreads the paper.

Nothing was committed or pushed.
