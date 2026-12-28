## 1. Outcomes and assumptions

The claims file has 26 claims and the attempt record has 26 outcomes, in the same order: 17 reproduced, 6 partially reproduced, 3 not reproduced. **I agree with all 26**, including the change of figs1c to partially reproduced.

I did not download the data or re-run the notebook. Cell numbers count from 0.

Nine outcomes carry `assumed: true`. Each assumption is stated, and each is reasonable:

| Claim | Assumption | Comment |
|---|---|---|
| fig1a | What counts as a response | Strict, and said to be so. |
| fig1bd | Calcium size is its maximum | Sourced to Fig. 4D. The record says the area would give reproduced. |
| fig1ef | What the bins are compared with | Reasonable. |
| figs1c | Rule for out-of-range points; a split counts as partial | Reasonable. The seed-sensitive flag is right, because one seed of five passes both readings. |
| fig4af | Maximum or area | Reasonable, but see 2.5. |
| fig4f | Peak time or onset; a split counts as partial | Reasonable. |
| fig5b-awake-tissue | Baseline pooled over glomeruli | Follows the criterion and Fig3.m. The outcome depends on it, and the record says so. |
| fig5b-tissue-increases | What counts as an increase | Both readings give the same eight glomeruli. |
| fig5b-calcium | R2 with a threshold of 0.873 | Reasonable as a stated choice, but a weak test. The record says so. |

I found no place where the claims file misreads the paper. It treats the mean-trace pooling as a reading for fig2a and figs1c but only as a variant for fig3c and fig5b. That is an inconsistency, and the notes disclose it.

## 2. Sentences against the printed outputs

The outcome tables in the Summary and README match the record. The other numbers I checked agree with the outputs, except for the points below.

**Not supported by the numbers**

1. **Finding 10:** "Adding the first three to Figure 2A, or M1512 to Figures 4B and 4G, does not change those results."
   - This is wrong for 4G. Cell 84 gives 0.3468 and 0.5178 SD with M1512 added, a difference of 0.171.
   - The limits are 0.517 for the dip without oxygen and 0.126 to 0.154 for the difference. Both are missed, so fig4g would become partially reproduced.
   - It holds for 2A (cell 36) and 4B (cell 59).
2. **Finding 2:** "Recomputing with the other window changes a Z-score by up to 0.16 to 0.75 SD, depending on the session."
   - Cell 7 does not compute this. It prints how far the mean and SD of the stored Z-scores in the other window are from 0 and 1.
   - The change in a single Z-score is not printed, and could be larger at the peak.
3. **"No result could pass" at this noise (fig5b-calcium).**
   - README: "no result at this noise could have passed it".
   - Cell 103: "these recordings could not have met the threshold even with identical responses".
   - The record's notes and the Summary (cell 108) say the same.
   - Cell 102 shows that none of 10,000 random shuffles (2,000 for each of five seeds) reached 0.873, with a maximum of 0.83. The shuffles cover reading (b) only. "None of 10,000 shuffles reached it" is what the output supports.
4. **README:** "It takes about three minutes". Cell 107 prints 106 s.

**Correct but incomplete, and bearing on a conclusion**

5. **fig4af** (cell 72 and notes): "velocity is smaller by both measures, though barely by area (98%)".
   - This holds in percent only. In mm/s, the criterion's stated variant, the area is larger without oxygen (115%, cell 71). The outcome does not change.
6. **fig2a** (cell 37 and notes): "One baseline window for all sessions gives 0.233 or 0.268 SD, still significant."
   - The first value is 0.2335, just outside the tolerance of 0.234 to 0.286. The text says this for 0.190 but not here. With that window the claim would be partially reproduced.
7. **fig4g** (cell 85 and notes): the effect of the window's end points is not mentioned.
   - Counting both ends gives 0.267 and 0.437 SD, a difference of 0.170 (cell 84). The first value and the difference leave their tolerances.
   - With 2.1, this outcome belongs in the Summary's narrow-margin list.
8. **fig1ef** (cell 34 and notes): the bootstrap result is given only for 6%, where it is not significant.
   - At 0.1% the same test does find a dip, under all five seeds (-0.386 mmHg, P about 0.018, cell 33). It is not a reading of the claim, but both results should be given.

**Minor**

9. **fig1a** (cell 25 and notes): "With a threshold above 3.35 SD only the most sensitive region would respond." With the plotted baseline, region 2 is at 4.06 (cell 24).
10. **fig2d-flow notes:** "M1511 has no usable fit". Its 8 to 18 s fit has R2 0.32 and an onset of 2.46 s (cell 43). That is no worse than the M1804 fit (0.29) that is used. The wording in cell 44 is accurate.
11. **Finding 7:** "The calcium after the lesion of mouse 1952 is filed under 21 July 2021". Only part of it is; the capi3 recordings are under 11 May (cell 13). The Summary correctly says "part of".

**My round-1 reasons:** they are in my own words. A sentence-by-sentence comparison found only the labels changed ("B1" to "problem 1", for example). The one disagreement, figs1c, is recorded as such.

## 3. Round-1 points

| Point | Status |
|---|---|
| 1. fig1ef, mixed baselines | Resolved. Both readings still fail with either common window. A new window shifts all bins equally, so my concern that it could reverse (a) was unfounded. |
| 2. figs1c, point removal | Resolved. The control returns the stored traces to 7e-14 SD, and the outcome was changed. |
| 3. Tissue dip, pooling | Resolved. The conclusion states the conflict and the three glomeruli with their own dip. |
| 4. Calcium R2, noise | Resolved in substance by the shuffles. The wording is too strong (2.3). |
| 5. Window end points | Resolved for fig2a, fig2b and figs1c. Not stated for fig4g (2.7). |
| 6. fig2b, common baseline | Resolved. The count is 8 or 6 under reading (a), and this is disclosed. |
| 7. False positives | Resolved. A simulation was added, and its rates are close to mine. |
| 8. fig2d, weak pO2 fits | Resolved, apart from the M1511 wording (2.10). |
| 9. fig1a, strict thresholds | Resolved. |

**What remains that bears on a conclusion:**
- the false statement about M1512 and Figure 4G (2.1)
- the undisclosed sensitivity of fig4g (2.7) and of the fig2a size (2.6)
- the velocity area in mm/s (2.5)
- the bootstrap result at 0.1% (2.8)
- the overstated calcium wording (2.3)

All of these are changes of text. None changes an outcome.

**Still open:** whether SciPy's fits equal MATLAB's. The record says so.

## 4. Critical findings

One finding is rated `critical`.

**Finding 1, the duplicated tissue pO2 trace of mouse 1951, 20 May 2021 (d30 and d31).**
- **Cell:** it names the output `finding-duplicate-tissue-trace`, which is cell 9.
- **Shown there:** the pO2 traces are identical at all 281 points, and the calcium traces differ (correlation 0.066). That one pO2 recording is missing is a fair inference.
- **Shown elsewhere:** "The effect on the results tested here is small" is supported by cells 96, 99 and 105, not by cell 9. The dip is -0.147 with the trace counted twice against -0.135, and the paired p is 0.0066 against 0.0072.
- **Versions:** it gives no `versions` or `fixed_in`, so there is nothing to check.
- **Rating:** `critical` is right. One recording is deposited as two, nothing in the files says so, and the paper's own script counts it twice. The small effect here does not change that.

**One rating I would change: finding 3 (M1449_090221), rated `major`.**
- Cell 11 shows one flow trace filed under both capillary ends in two conditions, while the pO2 differs by 25 to 36 mmHg.
- Only one of the three acquisitions in each condition is shared, which does not look like deliberate sharing.
- This is the same kind of fault as finding 1, so I would rate it `critical`. If it stays `major`, the record should give the reason. The paper does not use this session, so no outcome is affected.
