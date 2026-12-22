I've revised the entry for every point in the round-1 report, re-run it with `python tools/entry.py all entries/valero-2022` (0 errors, passed in 29 min), and checked every conclusion against the new outputs. Nothing is committed.

**Outcome changes**
- **fig3c-unmasked-fields: not reproduced → reproduced, resting on an assumption.** This follows the verifier's problem 1. Spatial coherence is now computed on the smoothed rate map, for control and light maps alike. My reason is the supplement's wording: it builds the smoothed map and says "Place fields were defined from these rate maps". Under that rule, 64.4% of non-place cells have a light field, within 69.3 ± 6.9. On the unsmoothed map it is 2.4%. I added synthetic maps to show neither choice is clean:
  - On the smoothed map almost every map passes, including a flat map with no field, so the bound decides nothing.
  - On the unsmoothed map, a clean 10 Hz field passes only 14% of the time at the light maps' occupancy.

  Every place-field claim now shows both readings.
- **fig3e-ghost-fields stays reproduced, still resting on an assumption, but the verifier disagreed (it gave partially reproduced).** I took its reading of the criterion: the unmasked group is now only the directions of non-place cells. Under the new coherence rule that group has 254 directions (r = 0.465, p = 5e-15). On the unsmoothed map it would be partially reproduced, as the verifier found.
- **fig1c-pulse-protocol kept partially reproduced; the verifier would give reproduced.** The criterion counts every uLED with at least 1000 pulses. The three uLEDs outside the interval range are all on a sparse shank (shank 3) that looks like the non-stimulated one. Without them, 216 of 216 uLEDs are within range. I recorded the disagreement and asked a reader whether that shank should count.
- **fig3h-position-decoding is no longer marked as resting on an assumption.** Breaking ties to the first bin gives the same outcome as random ties.
- The other 18 claims keep their outcomes under both coherence readings.

**Added or corrected**
- **Fixes:**
  - A uLED is now tested from 1000 pulses (it was 1001); no fraction changed.
  - The supplement's 10 ms Gaussian kernel is now applied before the assembly analysis.
- **Outputs the verifier asked for:**
  - fig1e: where the re-run light test disagrees with the lab's `light_driven` flag, split by test, and proof that the bootstrap never changes which cells are responsive (why all five seeds give 66.29%).
  - fig1c: the shank of each out-of-range uLED.
  - The pulse, ripple and lap tables are all sorted by start time.
  - fig3c: light maps in 5 cm bins.
  - figs11: responsiveness reading (b).
  - figs12: the waking rate and all responsive place cells.
  - fig3a: a test stratified by mouse (p = 4.3e-5).
  - figs10: a baseline from a separate epoch, which keeps the correlation negative.
  - fig2b: the computed theta phase matches the phase the lab deposited for each pulse. The sharp-wave check of electrode orientation is inconclusive (51 against 45 shank-sessions).
  - fig3h: the lab's chance level for the decoder and the first-bin tie rule.
- **New finding (major):** in fCamk1 sess16 the shank labelled non-stimulated (shank 1) is in fact stimulated; 16 of its 24 units respond to its own uLEDs. This explains most of that session's gap between the lab's flag (11 cells) and the re-run test (43).
- **Record:** the round is under `verifications` in `attempts/valero-2022-02.yaml`, with the verifier's reasons and my response per claim.
- **Questions for a reader:**
  - fig1c: should the non-stimulated shank count?
  - figs11 and later claims: should they use only the 19 fCamk1/fCamk3 sessions?
  - fig4d: should the criterion require the light-map correlation to beat the control one?
  - I also updated the open fig3c question on 5 cm bins with the new numbers.

**Not done**
- I did not change any claim, and I could not settle how the paper computed coherence. The question to the authors stays open as a `methods_unavailable` finding.
- The figs10 coupling and the fCamk5 session set (which decides figs11) are shown and asked, not resolved.
