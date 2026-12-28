The round-2 revision is complete. No recorded outcome changed, but I propose changing figs13 from partially reproduced to reproduced. A third verification round has to review that. The entry was re-run with `python tools/entry.py all entries/mills-2026`: the checks report 0 errors and both notebooks pass. I spot-checked the cited numbers in the new executed copies against the earlier run, and they match.

**Outcomes**
- All 48 verified outcomes are kept.
- **figs13 (proposed change):** the imaging session J933 is deposited twice. To print the comparison the verifier asked for, I checked the two copies against each other. They have identical pose, but their cue times differ by 19 to 72 s.
  - In the copy the attempt had been using, the cues are off the pose clock: body speed after the shock is 1.7 cm/s.
  - In the other copy the cues line up with the shock: 23.4 cm/s after it, against 2.0 before the tone.
  - With the second copy now used, the Drd2 paired test gives p = 0.042 under the adopted reading (it was 0.055), and the criterion holds in 8 of 18 readings (it was 2).
  - It still fails with the scale times 0.8 and under the lenient freezing reading. The analysis is in the notebook, and the old copy's result is printed beside it.

**Added outputs**
- **J933 copies:** the comparison of the two copies' cue and trial times, imaging frames, pose and movement at the shock.
- **figs15 rooms:** the room is now read from each file name and printed, which backs the room sentence.
- **Freezing and scale:** the share of frames that a ±20% scale change could reclassify is now printed, 0.03 to 7.7%. It replaces the sentence the verifier called an inference.
- **Freezing and tracking (the verifier's remaining point):**
  - Across sessions, freezing follows the share of very small single-point steps (Spearman rho 0.91).
  - The CS-shock minus CS-reward difference that figs13 tests does not (rho 0.04).
  - For figs15 the per-mouse differences do follow each other (rho 0.88).
  - The notes now say the outputs cannot separate behaviour from tracking there.

**Corrected text**
- Every sentence the verifier quoted is fixed, in the notebooks, the summaries, the README and the record:
  - the fig2p CeA shares
  - the 3024 shock count
  - the unit-count ratios (6.1 to 8.9 times)
  - the 3012 exception to shock pairing
  - the imaged-trial exceptions
  - the TS wording
  - the C6-J588 shock movement
  - the spike clock holding in 8 of 12 sessions
  - "one reading of the claims file's 'peaks above 2 SD'"
- Finding 3 now states what the comparison shows. Finding 7 now lists 4 sessions without movement at the shock, since J933 shows it in the copy now used.
- The new J933 copy changed the fig5j, fig5k and fig5m numbers. In particular, no fig5m reading reaches p < 0.05 any more; the earlier best was p = 0.049. Those claims stay blocked, and their notes are updated.
- Round 2 is recorded under `verifications`, with all 48 claims and the reviews of the three critical findings (1 to 3). The verifier agreed with all three ratings, and they are kept.

**Not done**
- I added nothing to `questions/mills-2026.yaml`, because the verifier found no place where the claims file misreads the paper.
- I did not run `handover`, since round 3 reviews only the proposed change.
- Nothing is committed.
