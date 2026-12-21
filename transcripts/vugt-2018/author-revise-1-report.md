I've finished the round-1 revision. Both notebooks re-ran cleanly with `tools/entry.py all` (main 180 s, pre-stimulus 351 s), `check` reports 0 errors, and the round is recorded under `verifications`. Nothing is committed.

**Outcome changes (7 claims)**
- **fig2b-miss-fraction-v1-v4-similar**: reproduced → partially_reproduced, as the verifier gave it. I now use Welch's test for the V1–V4 comparisons. Its 46.5 degrees of freedom match the paper's printed t46, while the pooled test's 50 and 49 match the paper's V4–dlPFC tests. Under Welch the intermediate miss fractions differ (p = 0.045) and the easy ones do not. The notes say the criterion's literal rule gives not_reproduced under Welch and reproduced under the pooled test.
- **fig4e-microstim-miss-fraction**: reproduced → partially_reproduced. I checked the scale the verifier queried: each pair's texture peak averages 0.58 (range 0.16–0.81), not 1. With the 1% rule applied to each pair's own texture peak, the difficult value is 13.2% against 16 ± 1.6, and the difficult-vs-100% test has p = 0.0017. The old absolute rule is kept as a variant; the outcome turns on two pairs at the margin.
- **fig3a-joint-measure-j, fig3c-j-quintiles, fig3a-bias-measure-b, fig3e-sensitivity-measure-s**: blocked → reproduced. The dataset's precomputed markers file holds the authors' J, B and S per trial and their per-session AUROCs.
  - J AUROCs are 0.586, 0.582, 0.584 and B AUROCs 0.603, 0.616, 0.612, all within tolerance.
  - All quintile effects go the stated way.
  - J, B and S are not recomputed from the eight markers; a deviation on each of the four claims says so.
- **prestim-false-alarm-activity**: kept as reproduced, against the verifier's partially_reproduced. The site set it criticised is replaced: I now match every session file to the pooled file to recover the paper's own sites. On them all three areas pass under both scale readings (V4 p = 0.0022 texture-normalised, 0.0025 z-scored). The verifier's disagreement and my reason are recorded.

**Added or corrected**
- **Session selection**: the readme's per-contrast rule gives 15/15/13 sessions. The sessions in the precomputed file are identified (V1 15, V4 6 of 8, dlPFC 14) and run as a second set. All AUROCs stay in tolerance; the V4 choice probability on that set is 0.784, just outside.
- **Site sets**: the site key now keeps monkey B's two V4 arrays apart. Matching also recovers session B20141211_1 for the paper's-sites reading.
- **Extra V1 sites**: the 3 sites above the paper's 35 are monkey D channels that the per-trial files list as excluded in every session.
- **dlPFC contrast**: converted from Michelson to Weber contrast, the dlPFC thresholds fit the paper (6 of 6 means), but the session range still fails, so the outcome stays partially reproduced.
- **Other outputs the verifier asked for**:
  - the stimulus-aligned pooled false alarm vs correct rejection test;
  - the Welch and pooled degrees of freedom against the paper's;
  - hit rates per current for the 9 microstimulation sessions with no interpolated threshold, and fitted means without extrapolated thresholds;
  - hits as the primary measure for fig4c.
- **Findings**: 4 revised (2, 9, 10, 12). Three new ones at the end:
  - 13, minor: the pooled files include sites the per-trial files list as excluded.
  - 14, major: the microstimulation file's texture scale is not 1.
  - 15, major: the precomputed file's per-session AUROCs cover 23 V1 and 25 V4 sessions against the Methods' 15 and 8, it names no session, and it stores the three measures in a different order on stimulus-absent trials.
  - None is rated critical, so there is nothing for the round-2 findings review.

**Not done**
- **J, B and S not recomputed**: J would take about 2,300 core-hours by leave-one-out (about 15 h with 2-fold cross-validation), and the pupil files for monkey J's dlPFC sessions and 4 of 7 V4 sessions of monkey B are missing.
- **Model claim**: still blocked as `not_runnable`, not the verifier's `data_missing`; the model is the paper's supplementary code, which I could not fetch here and cannot run without Matlab.
- **No question file entry**: the verifier reported no place where the claims file misreads the paper.
