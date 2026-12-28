**Round-3 verification: Henze et al. (2000) on CRCNS hc-1, attempt henze-2000-01**

The attempt record has one `proposed` outcome, on fig4bc-burst-attenuation. I reviewed only that. I did not re-run the notebook. I recomputed the counts from the per-cell values and flags printed in cells 55 and 58.

| Claim | Proposed | Agree? | My outcome | Reason |
|---|---|---|---|---|
| fig4bc-burst-attenuation | not_reproduced | **No** | partially_reproduced, assumed (as now recorded) | The counts are correct. However, the result needs a 100 ms cut that neither the paper nor the claims file gives. It is applied to a step length that does not measure the steps evoking the trains (cell 58). One more cell passing the cut restores the amplitude majority, and D8211 misses it by 2.65 ms. |

**1. Do the numbers derive from the data?**

Yes. All counts below use reading (a), with extracellular amplitude from baseline to negative peak (O7 b). They match cell 58 and are the same under either intracellular amplitude reading.

| Selection | Cells | Full set | Amplitude parts |
|---|---|---|---|
| At least 10 trains, all tetrode cells | 17 | 9 | 12 |
| Accommodating, first interval 5 to 15 ms | 11 | 6 | 7 |
| Same, without D8131 | 10 | 5 | 6 |
| Same, median step ≥ 50 ms | 8 | 4 | 5 |
| Same, median step ≥ 100 ms | 6 | 3 | 3 |
| Same, median step ≥ 200 or 300 ms | 5 | 2 | 2 |

**2. Is the step length a valid basis for selecting cells?**

No, for the short-step cells.

- **It is not the length of the train-evoking steps.** `train_profile` (cell 58) takes the median over every depolarizing segment in the cell's files, including those with no AP. The intervals beside it come only from trains reaching a 5th AP.
- **D8131's 0.1 ms cannot be a real step.** `step_mask` in `hc1.py` keeps only runs of at least 5 ms. `process_file` then splits those runs by the sign of the current, so a 0.1 ms segment is a fragment of a longer run. D8131's 15 trains reach a 5th AP, with median first and fourth intervals of 5.2 and 10.85 ms, so their steps lasted well over 0.1 ms.
- **D5611 and D7111 show the same mismatch.** Their median "steps" (15.4 and 11.8 ms) are shorter than the sum of their median first and fourth intervals (21.1 and 17.4 ms).
- **Low-signal cells may be affected too.** In D5611, D7111, D7211, D7212 and D8211 the median step size is 5 to 8 raw units, and the detection floor is at least 4. Real steps could therefore be broken up. The notebook does not show how often this happens.

This also corrects my round-2 report. I treated D8131's 0.1 ms as a true step length and used it to argue for excluding the cell. That argument does not hold.

**3. Was the choice made to reach the result?**

I see no sign that the author chose it for that purpose. The 100 ms cut came from my round-2 report, and the author added 50, 200 and 300 ms and printed them all. But I proposed it after the per-cell results were visible, so it is not an independent choice, and the outcome depends on it:

- D8211 has a median of 97.35 ms. With a cut at 97 ms the amplitude parts hold in 4 of 7 cells, a majority, so the outcome is partial.
- The 100 ms cut removes five of the 11 cells: D5611, D7211, D7212, D8131 and D8211. Four of them (all but D5611) pass the amplitude parts, and these are the cells whose step lengths are least reliable. Restoring any one of the four gives 4 of 7.
- The 200 and 300 ms cuts are closer to the paper's 350 ms and do not depend on D8211. They leave only 5 cells and use the same flawed measure.

**4. Is the criterion applied as written?**

Not in the proposal.

- The criterion selects "cells with depolarizing current steps that evoke accommodating trains". The 0.6 nA, 350 ms and interval of about 10 ms are in parentheses and describe Fig. 4A, one example cell. No minimum step length is stated.
- The proposal says it applies "every feature of Fig. 4A the criterion names". It does not. The 0.6 nA is not applied, because the current channel has no calibration, and 100 ms is not a reading of 350 ms.
- All 17 tetrode cells have accommodating trains (cell 58), so the main clause alone admits all of them. The amplitude parts then hold in 12 of 17.
- The amplitude parts also hold in a majority with 20 or 50 trains, with the 5 to 15 ms interval, and with step length alone at every cut.
- They fail with the interval condition combined with a cut of 100 ms or more. They also fail in the 7.5 to 12.5 ms selection, which has a single cell.

The full set reaches a majority in some selections (9 of 17, 6 of 11, 5 of 8) and not in others (6 of 13, 5 of 10). Partially reproduced, resting on a stated assumption, remains the best supported outcome. I do not propose raising it to reproduced.

I found no misreading of the paper in this claim. The claims file's 0.6 nA, 350 ms and first interval of about 10 ms match the Fig. 4 legend and the Results.

**5. Corrections needed in the text**

- **Proposal, last sentence.** "The full set in none" should read "the full set in a majority in none". With steps of at least 100 ms alone, it holds in 4 of 8 cells.
- **Record notes, cell 59 and the `methods_unavailable` finding.** They should say that the step length is a median over all depolarizing segments, not the steps that evoked trains, and that D8131's 0.1 ms is a fragment.
- **Cell 59.** The statement that the step-length selection "therefore gives not reproduced" should be qualified by the 100 ms cut and by D8211 at 97.35 ms.
- **If the outcome stays partial.** The proposal wording in the record notes, the README, cell 59 and the summary (cell 71) should be updated to say it was reviewed and not accepted.

A sound test of step length would use only the steps that evoke trains reaching a 5th AP, with fragments joined, and a range around 350 ms fixed before looking at the per-cell results.
