I've finished the round-1 revision. One outcome changed: table3-hemodynamics went from blocked to partially reproduced. All other outcomes are unchanged. The entry was re-run twice with `python tools/entry.py all entries/wajdan-2025` (all three notebooks pass), and both runs gave identical numbers. The entry's checks pass with 0 errors. Nothing is committed.

**Outcome change**
- **table3-hemodynamics:** now partially reproduced, as the verifier argued (point B1). Of the 9 starred entries in Table 3, 5 can be tested from LV pressure. All 5 are significant in the table's direction under baseline reading (b), and all 8 testable means are within tolerance. It is partial under all five seeds. The other 4 (stroke work and EDV) have no inputs in the dataset.

**What I added in reply to each point**
- **Training length (B2):** the notebook now prints each fold's validation curve, and retrains four folds for up to 250 epochs.
  - Their best epochs move to 128–143, with validation loss 1–4% lower.
  - Detection rates rise 1.4–3.3 points; false detections and errors barely move.
  - So the 100-epoch networks are somewhat undertrained, but that does not explain the canine misses.
  - I removed the unsupported "epoch 61" sentence.
- **Vpeak sign flip (B3):** now disclosed, citing the Methods passage on sensor directions. A new reading, 6c, keeps the displacement flipped and leaves Vpeak as recorded.
  - Under 6c, table3-ischemia stays partial (3 of 4 tests).
  - Under 6c, table3-esmolol would be not reproduced. Its recorded outcome depends on the flip, and the notes say so.
- **Swapped pig columns (B4):** each pig row is now compared with Table 2 both as printed and with MVO and MVC swapped. 6 of 10 pig rows fit better swapped; no canine row does.
  - Under swapped columns, poor-detection-few-cases would meet its reproduced rule.
  - I kept the outcome on the columns as printed and recorded this as a sensitivity check. The data can't say whether the paper's table or the labels cause it.
- **MK clock lag (B5):** detection is now shown per series. MK detections sit 12–20 ms after the labels, against 2 ms in the MV series, and MK rates are much lower (MVO 74% against 96%).
  - Shifting the MK labels by 30 ms does not fix the canine misses.
  - I raised finding 4 (the MK lag) from minor to major and added this evidence to it.
- **Eff and sampling rate (B7):** Eff computed at 250 Hz is printed. It is twice the 500 Hz value, and baseline Eff is out of tolerance at either rate.
- **Smaller fixes:**
  - The series-1 recordings used are printed.
  - `rec_number` is fixed; results don't change.
  - The seed-notebook names are corrected.
  - The record now says the network is trained on one label reading only (B6).
- **Record:** round 1 is recorded under `verifications`, with the verifier's reasons, its outcomes and my responses.

**Things to know**
- The verifier's copy came from an earlier run whose numbers differ slightly from the ones recorded (pooled MVO 86.28% against 86.62%). So training is not exactly reproducible from run to run, but every outcome is the same in both. The record says this.
- I added no reader questions: the verifier did not say the claims file misreads the paper.
- I did not retrain the network on the other label readings, or with the MK lag corrected. Each would take about another 100-minute run, so the record reports those effects only by rescoring the existing detections.
- The repo root has untracked dotfiles (`.bashrc`, `.gitconfig`, `.idea` and others) that I did not create. I left them alone; you may not want the workflow to commit them.
