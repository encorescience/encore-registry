The round-2 revision of `wyngaarden-2026-01` is done. The verifier agreed with all 26 outcomes, so none changed and nothing is proposed: 14 reproduced, 2 partially reproduced, 10 not reproduced. `python tools/entry.py all` passed all three notebooks in 113 minutes and the record passes its checks. Nothing is committed.

**Corrected**
- **Imaging numbers that differed between text and output:** OpenBLAS picks its routines by processor type, which shifted the third digit between machines. I fixed the routines to one type, and the results now equal the ones the verifier saw. A new cell shows that processing two participants again gives identical estimates.
- **Text and record:** the conclusions, seed notebooks, notes and summary now give the printed numbers. The summary now lists the results it had left out. The README's run times and its count of task logs (57 participants) are corrected.
- **Plots:** I fixed the five the verifier named, including the registration check, which now shows the image outside the brain as well. I looked at each plot I changed or added.

**Added**
- **Connectivity models:** I added reaction times above 0.01 s, the plain-sum reward sensitivity score and slopes without anticipatory pleasure. None gives the printed effects.
- **Squared reward sensitivity effect:** it now has an interval and a power estimate. This test alone cannot exclude the printed effect, and the conclusion says so.
- **Large Loss connectivity:** the notes now say that the published column appears to hold Small Gain.
- **Findings:** the cells for findings 1 to 4 now search or quote the dataset's README. Finding 8 has its own cell and plot.

**Critical finding:** finding 1 (BIS/BAS item labels) stays critical. The verifier agreed, provided the README is silent, and the printed search shows that it is.

**Not done**
- The Python preprocessing remains a substitute for fMRIPrep and FSL, which cannot be installed from a lock file.
- The README gives about 40 and 50 minutes for the notebooks, but this run took 34 and 39 on a faster machine. Changing it would have forced another full run that did not fit the time left. The record notes the difference.
- I added no question for a reader, because the verifier found no misreading in the claims file.
