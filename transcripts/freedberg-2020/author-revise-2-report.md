The round-2 revision is finished: no outcome changed, and I proposed no changes. The verifier agreed with all 16 outcomes, so there is nothing for a third round to review. The entry ran cleanly (39 minutes) and its checks give 0 errors.

**Why the text and the numbers disagreed**
- **Cause:** the numerical libraries (OpenBLAS and NumPy) pick different routines on different processors, and single precision rounds differently in each. The copy the verifier read almost certainly came from a different type of processor than the run the text was written from.
- **Fix:** I fixed the arithmetic in `tep.py`. Two full runs then gave the same results, and they match the counts already in the text, such as 14 of 64, 20 of 64 and 330 exact zeros. Those counts therefore stay. This should hold on any x86 processor with AVX2, but I only ran it on one machine.
- **Seed flag on `fig6-no-common-early-epoch`:** I kept it. The run now shows the second seed giving "reproduced", and the text says how narrow that is.

**Added**
- **Rounding check:** a new notebook section repeats the first seed on the data multiplied by 3, which changes only the rounding. None of the 11 outcomes compared changes, but up to 5 of the 64 combinations do. The text now says that outcomes resting on 1 to 4 combinations are exposed to this.
- **Saturated electrodes:** the cell now shows all six electrodes in the five recordings.

**Corrected**
- **Summed p-values:** the text and finding 9 no longer say the test drops the strongest effects in general. They say which clusters are lost and under which seeds, and that the summed statistic would change 3 of 16 outcomes.
- **Drop near 136 ms:** the README, notebook and record now give the result of the second reading and both values with channels left out.
- **Assumption flags:** `fig5-repeatability-peaks-early` and `fig5-repeatability-duration` are now marked as resting on an assumption.
- **Record:** round 2 is entered for all 16 claims. No finding is rated critical, so there are no finding reviews to record.

**Not done**
- **Question on the first ICA round (O5):** not asked again, because a reader has already answered it and left the claims file unchanged.
- **Matching of the review by eye:** still not run in the notebook. The text says its outputs cannot confirm it, and no outcome needs it.
- **Rounding check on amplitudes and maps:** not run.
- **Questions for the paper's authors:** these stay open in the findings.

Nothing is committed. `git status` also lists files such as `.bashrc`, `.vscode` and `scripts`; these are sandbox placeholders and should not be committed.
