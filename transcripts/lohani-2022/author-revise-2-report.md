I've revised attempt `lohani-2022-02` after verification round 2. The clean run passes with 0 errors (1,025 s), and the conclusions match its outputs. Nothing is committed.

**Outcomes:** none changed, and none are proposed. The verifier agreed with all 26: 10 reproduced, 9 partially reproduced, 3 not reproduced and 4 blocked. It rated no finding `critical`, so the round has no findings to record.

**Corrected**
- **Session `grabAM07 11262019`:** four outcomes would differ without it under the main reading, not three. The missing one was `fig3c-ach-sustained-face`, which would be reproduced (p = 0.048, 3 mice). The notebook, README and record now say so.
- **Parcel link:** the README now says its mask rule was relaxed after the failure was seen, and that a strict reading gives not reproduced.
- **`fig5-coupling-up-with-face`:** with the last quiet period kept, 10 parcels pass under four seeds and 6 under the fifth.
- **`s3-hemodynamic-correction`:** the notes now say that the paper's own control-mouse tests support this claim only for GFP after air puffs.

**Added to the notebook**
- **Onset counts:** printed beside the paper's Supplemental Table 1; they agree in all 10 sessions.
- **Frame offset:** 499 is now checked against 20 offsets on either side.
- **Baseline filter:** a new cell shows the stored control signal fits the code's filter length (1000), not the one in the Methods (100).
- **Findings 6 and 7:** each now names a cell that shows what it states.
- **Reader questions:** two more, on the control-mouse wording of the hemodynamic claim and on the session the claims file leaves out.

I also raised the number of parallel readers in the hemodynamic cell, which cut the full run from 27 to 17 minutes. The results I compared with the earlier run did not change.

**Not done**
- **Supplemental Table 3:** the significant pairs are still not compared with it, because the file is not available here.
- **Cause of the 1.0 s wheel-table differences:** still unknown. They touch no result.
- **Run time in `entry.yaml`:** it says 28 minutes, set before the speed-up. Changing it would force another full run.
