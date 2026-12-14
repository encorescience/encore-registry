I've finished the round-1 revision. Nine claims are still blocked, down from 21. The full `tools/entry.py all` run did not finish: it reached my 2-hour command limit while running the competitors notebook. The runner was about 1.6 times slower than in round 1: the main notebook took 61 minutes, so it fails the default 60-minute limit; the checks notebook took 40. I then ran the competitors notebook on its own with nbconvert, in the same environment (35 minutes). No run stamp exists, so the next official run starts from scratch.

**Outcome changes** (counts now: 4 reproduced, 7 partially reproduced, 4 not reproduced, 9 blocked). The main fix is for the verifier's point 1. A new notebook, `reproduce_theis_2016_competitors.ipynb`, and helper, `competitors.py`, run four of the six competing algorithms under the claims file's reading (a). VP10 is fast-oopsi's problem solved with the OASIS package (`oasis-deconv`), and PP13 is replaced by its published successor, also through OASIS. YF06 and SI08 are rebuilt from the Methods. VP09 and OD13 are not run: they exist only as Matlab code, and the notebook prints that no Matlab or Octave is available.
- **fig2a** (best correlation): partially reproduced. The STM is best on 3 of 4 datasets; on dataset 3, YF06 scores 0.432 against the STM's 0.428.
- **fig2b** (best information gain): reproduced, on all 4 datasets.
- **stm-correlation-improvement**, **figs1-auc-similar** and **fig3-stm-best-fine-bins**: not reproduced. The STM's lead over SI08 and PP13 is larger than the paper reports, because my versions of SI08 and PP13 are much weaker than the paper's.
- **stm-information-improvement**, **figs1-stm-svm-auc**, **fig3-vp10-fine-bins**, **fig5cd** and **supervised-among-best**: partially reproduced.
- **discussion-correlation-ceiling**: reproduced.
- **fig3-correlation-decays-with-bin-width**: kept reproduced, now for all five algorithms run. The verifier's "partial" is recorded as a disagreement.
- **fig8b and fig8c**: still blocked, now as `not_runnable`, because their criterion needs VP09 and OD13.
- **fig6 and fig7de** (generalisation to other datasets): now blocked as `too_large`. The code ran during development, but the five whole-dataset STM trainings did not fit the time limit at this runner's speed.
- **figs6** (Svoboda lab data): blocked as `other`, because the CRCNS cai-1 data were not loaded.

**Other fixes and additions**
- **K, M grid (point 2):** the estimate now uses 100 iterations, and the grid ran on dataset 3 as well as 4. Both readings fail on both datasets. Datasets 1 and 2 would take about 64 and 128 minutes, so the claim stays blocked as `too_large`.
- **fig5a estimate (point 2):** now counts only training sizes up to 10: about 17 h, or 4.3 h with one random start instead of four. Still blocked.
- **Network error bar (point 4):** I added per-trace values and the error bar computed from the STM and network alone. With that error bar, reading (b) fails, so fig4-nn stays reproduced but is marked as resting on the Figure 4 error bar (`assumed: true`).
- **Smaller fixes (points 5, 6, 8):** two-sided and Bonferroni-corrected variants for the K, M tests, a discussion of the lag check, the LNP timer, the inaccurate statement about the cmt library, and a stray `RESULT_KM` placeholder cell.
- **Record:** the verifier's round-1 results are under `verifications`. I added OASIS to `inputs` and a minor finding: in 15 of 27 recordings in datasets 2 and 4, calcium increments peak 40 to 80 ms before the spikes. The README and `entry.yaml` are updated, and `entry.py check` reports 0 errors.
- **Notebook numbers after re-locking:** the new lock file changed some floating-point results slightly. I updated every conclusion to the new outputs; one network p-value moved from 0.034 to 0.051.

**Not done**
- SI08 and STM+ were not re-run under the four extra random seeds, for time; the notes of the claims that use them say so.
- The second reading of the STM-feature SVM claim (figs1-stm-svm-auc) was not run.
- The STM was not re-run with more iterations on a whole dataset, and the `.pck` files were not listed.
- No question was added to `questions/theis-2016.yaml`, because the verifier found no misreading of the paper.
- **Executed copies:** after the run I edited the conclusion text in both the entry notebooks and the executed copies, so they no longer match the run's hash and the next run will be a real one.
