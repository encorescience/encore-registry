# Verifier report, round 3

The claims file has 28 claims. The attempt record has 20 reproduced, 4 partially reproduced, 3 not reproduced and 1 blocked, with five proposed changes. I agree with all five. If they are adopted, the count becomes 20 reproduced, 7 partially reproduced, 0 not reproduced and 1 blocked.

| Claim | Proposed outcome | Agree | My outcome if different | Reason |
|---|---|---|---|---|
| fig3a-nacc-effect-size | partially reproduced | yes, as a stated departure | – | The test holds: t = -2.06, p = 0.039, and p = 0.031 to 0.039 over alignment seeds (cells 90, 91). Group d is 2.53, 1.73, 1.84, so only MB4 is within tolerance. See note 1. |
| fig3a-mpfc-effect-size | reproduced | yes | – | The deciding test shows no effect (p = 0.62, cell 91). With O3 c, O1 a and O5 a, d is 1.341, 0.976, 1.013, all within tolerance. All five seeds agree (cell 90). See note 2. |
| tables2-nacc-activity | partially reproduced | yes, seed sensitive | – | Four of six means are within tolerance on the first readings and five with O5 b (cell 91). Four are needed. See note 3. |
| fig5-acme | partially reproduced | yes | – | The effect is -0.075 with p = 0.017, within tolerance, and the direct effect has p = 0.91. The share, 104.7%, is above the 97.394% limit (cells 90, 91). See note 4. |
| figs5-downsampled-mediation | partially reproduced | yes, but mark it seed sensitive | – | Detrended, the effect is -0.089 with p < 0.001, outside the interval of -0.08 to -0.001 (cell 91). See note 5. |

## The choice all five rest on: the high-pass filter (cells 88 to 92)

**The numbers derive from the data.** Cell 90 applies the same `judge` function with only the filter changed, in the VOI time courses and in the task model. TSNR is computed on unfiltered data, and the multi-band effect on it is unchanged, as it should be (t = -9.6338).

**The filter was examined after the results were known.** It began from a variant with no filter that gave p = 0.019 for the NAcc (cell 24). Cell 92 and the record both say so.

**I still accept the choice, for three reasons:**
- **Independent evidence.** The authors' time courses keep 0.55 to 0.97 of the signal at 0.0103 Hz and almost none at 0.0092 Hz (cell 89). This uses no test of a claim.
- **My own check.** I computed the expected gain of each filter at 0.0103 Hz from the definitions in `midprep.py`. It is 0.00 for the first filter and 0.89 for `fourier_afni`. The first filter therefore cannot be the authors'.
- **Applied throughout.** It is applied to every image criterion, and it moves one outcome down as well as four up.

**Limits that should be stated:**
- **The program is not identified.** A plain filter with a 0.01 Hz cutoff would also keep that bin (gain 1.00 in my check). The evidence shows which frequency was kept, not that 3dFourier was used. The heading "The filter as AFNI applies it" and the phrase "the authors' filter" are too strong. That alternative was not run, which matters most for the NAcc test, where p is close to 0.05.
- **"170 of 180" overstates the gain.** The 180 courses come from 36 runs, so they are not independent, and the NAcc improves little (0.796 to 0.808, 0.527 to 0.530, 0.647 to 0.672). The gain table is the stronger evidence.
- **Part of the support is circular.** Closer correlation with the published contrasts (0.86 against 0.64) favours the paper's results by construction. It should not be given as a reason for the choice.
- **I could not check `fourier_afni` against AFNI's source**, which was not supplied.

## Notes by claim

1. **fig3a-nacc-effect-size**
   - The criterion gives "partially" only when d falls in order, and "not reproduced" only when the test fails. Neither applies, as MB8 (1.84) is above MB4 (1.73).
   - I judged the same case "partially" in round 1. Both multi-band values are below MB1, and the test holds.
   - The result is fragile. With O9 b, p is 0.057 and 0.051 at the first seed. At every other seed at least one reading also exceeds 0.05 (largest p 0.051 to 0.073, cell 90).
   - Pairwise, MB1 with MB8 holds (p = 0.0035) and MB1 with MB4 does not (p = 0.072).
   - O6 b was not run with this filter. It made no difference to this test with the first one (cell 29).

2. **fig3a-mpfc-effect-size**
   - The criterion explicitly allows the O3 contrasts as readings for d, so this follows it as written.
   - O3 c is not picked to fit: it is the contrast that gives the paper's printed values on the authors' table (cell 20). Multi-band factor has no effect on it either (p = 0.98).
   - Only 1 of the 12 combinations shown is within tolerance. With O5 b, MB8 is 1.149 against a limit of 1.06.
   - The conclusion must keep the statement that +$5 minus +$0 shows no outcome response (d = 0.01, -0.69, -0.28).

3. **tables2-nacc-activity**
   - On the first readings the fourth value passes by 0.0004 (+$5 at MB4 is 0.1756, limit 0.176).
   - Seed 2 gives three. Seed 4 reaches four only on a reading other than the first, which the record should say.
   - +$5 at MB8 (0.174, paper 0.12) fails at every seed, so the paper's largest loss is not matched.

4. **fig5-acme**
   - With O2 a and O4 a, all 8 combinations give "partially" at each of the five alignment seeds. All five simulation seeds have p of 0.011 to 0.017.
   - `seed_sensitive` should therefore be removed. `assumed` should stay, because of O7 a.
   - O2 b, O4 b and O7 b were not run with this filter. O4 is settled by the authors' table. O2 b and O7 b failed with the first filter (p = 0.54 and 0.12), and the record should say they were not repeated.

5. **figs5-downsampled-mediation**
   - All four detrended combinations at the deciding seed fall outside the interval, the nearest at -0.0814.
   - At seed 2, two of four are inside. Under the claims file's rule that one combination is enough, seed 2 gives **reproduced**. Cell 90 shows "partially" there because `judge` uses first readings only. `seed_sensitive: true` is needed.
   - Without detrending the claim fails at every seed (p = 0.055 at the first). That effect, -0.053, is again closer to the printed -0.04, so the caveat from round 2 stands.
   - The change is a miss on size, not a weaker mediation. The conclusion should say so.

## Claims file: points to report

- **O10** lists the filter implementation among choices "that should not change an outcome". Five outcomes change with it, so it belongs among the open readings.
- **fig3a-nacc-effect-size** has no branch for a test that holds while d is out of order.
- **fig3a-mpfc-effect-size** sets the test on +$5 minus +$0, while the paper's t, p and d come from hits minus misses (cell 20). This was reported in round 2. The outcome does not depend on it here.
- **figs5-downsampled-mediation** gives "partially" when "only the first of these holds". Here the direct effect is also absent, so more than the first holds. "Partially" is still the nearest branch.

## If the changes are adopted

- The 3dFourier analysis should become the main one for every image claim, so that the record does not mix filters. No other outcome changes at any alignment seed (cell 90).
- `measured`, the notes, the deviations, the summary and the README need the new numbers. The summary's statements that the NAcc contrast does not fall significantly and that the main mediation misses significance would no longer hold.
- `order-effects` would no longer be seed sensitive, and it would hold under both O5 readings. `figs3-scan-effect-persists` would hold on the contrast too (NAcc p = 0.025, V1 p = 0.001), so it would no longer depend on the reading changed after round 1.
