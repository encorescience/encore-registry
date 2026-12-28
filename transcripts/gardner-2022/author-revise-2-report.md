The record is revised. No verified outcome changed, and one change is proposed for round 3. The required `python tools/entry.py all` run did not finish, so the entry's run is incomplete (see the end).

**Outcomes**
- **Proposed change:** fig2d (GLM deviance). The "8 to 30 hours" estimate behind `too_large` was wrong. Because each fit depends only on the per-bin spike and sample counts, the whole analysis takes 3.6 min, so I ran it.
  - With contiguous folds, the torus explains activity better than space in 5 of 5 testable modules in the open field, but only 4 of 5 on the wagon wheel (Q2 fails, P = 0.58).
  - With interleaved folds the counts are 4 and 3.
  - Neither reading reaches the expected wagon-wheel count, so I kept `blocked` and wrote `not_reproduced` under `proposed`, with the analysis in the decoding notebook.
- **recording-link** stays reproduced, now marked `assumed: true`. A new deviation says the 10 s rule is read as identifying the recordings. The four sessions that miss it are listed.
- **Blocking reasons:** fig3b, ed8e and ed4e changed from `too_large` to `other`. All three are still blocked.

**Added**
- **Rat Q shared units:** a new cell checks the paper cells that share one dataset unit. Most pairs have different spikes and no refractory gap, and the shared units have more short intervals (median 0.0042 against 0.0014). Most stay under 1% violations, so the data don't settle it. This is new finding 11, rated major. Finding 2 no longer claims a merge.
- **Cocycle-pair variant:** in the four combinations where both decoded axes run in one direction (Q2 open field, R2 SWS, Q1 REM, Q2 REM), another pair of the three longest bars gives a hexagonal rhombus (52 to 61 degrees). The outcomes still follow the paper's rule of the two longest bars.
- **Part 5, a new notebook:** it re-runs the sleep calls that sat near a threshold, with 75 shuffles for one kind of bar and, for S1, 10 for the other.
  - R1 is no longer toroidal in SWS, and S1 is not toroidal in either state.
  - S1 still has longer bars above the 10-shuffle threshold, so fig3a still fails.
  - fig4c's class barcodes were not re-run with more shuffles, so it is not re-judged.

**Corrected**
- 1,163 → 1,330 matched cells.
- The P values in the decoding notebook (0.52 and 0.17).
- The "B" class label: it is just the cluster that is not T, and its short-lag peak is lower than T's.
- The unsupported sentence saying the speed filter does not explain the missing class.
- The "fails under every seed" wording.
- ed8b's reason for a partial outcome.
- Several README statements.
- Finding 6 now includes rat R day 1's 14 absent units.

Round 2 is recorded under `verifications`, with the verifier's review of finding 2 under its `findings`. The verifier found no misreading of the claims file, so I added no questions.

**Not done**
- **Incomplete run:** `entry.py all` was killed at the 2-hour command limit while the decoding notebook was running. I then ran the decoding and part 5 notebooks on their own with nbconvert, in the same environment. All five executed copies have passed, and `entry.py check` reports 0 errors. But no clean-run stamp exists, `result.json` is stale, and `entry.yaml`'s runtimes and one decoding sentence (3.5 → 3.6 min) were edited afterwards. The entry needs a fresh full run.
- **Notebook time limit:** the two barcode notebooks now take about 45 min each, and the whole run about 2.5 hours.
- **Not run, for time or memory:**
  - fig1b at the paper's settings (about 12 GB).
  - The k = 1,000 variant.
  - ed4e's reduced run, ed4f, ed8d, ed8fg, ed7, fig3b and ed8e.
  - fig2d's four extra seeds.
