**Verification report, round 2: Azimi et al. 2020, DRYAD:931zcrjgk v56799**

"c" is the cell index in the current notebook. I recomputed nothing from the data, because the dataset was not downloaded and the notebook was not re-run.

## 1. Outcomes and assumptions

The claims file has 49 claims. The attempt record gives 31 reproduced, 10 partially reproduced, 5 not reproduced and 3 blocked. The README and Summary tables match it row by row, including the "on an assumption" marks.

**I agree with all 49 outcomes.** Four differ from my round-1 outcomes:

| Claim | Now | Why I agree |
|---|---|---|
| fig3b-spontaneous-mua-early | partially reproduced | In all ten responses the bin before the peak holds more than the bin after: 87 to 98% against 54 to 64% (c7). That favours the 4.2/6.5 timeline, where -0.400 misses the bound of -0.41 (c30). |
| fig8s1-duration-shorter | partially reproduced | With the 1 s search used elsewhere, 25% contrast fails under both readings (p = 0.204 and 0.101, c119). |
| awake-earlier-peak | reproduced | 291 and 421 ms, p = 0.008 (c158). This is fragile; see remaining point 1 in section 3. |
| fig9bi-awake-component-equals-response | not reproduced (as in my round 1) | The author changed theirs. All five contrasts have p ≤ 0.017 with Vph minus Sph (c130). |

**Outcomes marked `assumed: true`.** There are 16. Each states its assumption, and each assumption is reasonable. The awake-earlier-peak record leaves one assumption out (section 3, remaining point 1).

**Outcomes that should also carry the mark:**
- **fig9bi and fig9bii.** Both rest on taking the stored Sph of awake mouse M4 as the correct column.
  - If the deposited component is right instead, fig9bi has a smallest p of 0.053 and would be reproduced (c130).
  - fig9bii would then have awake p = 0.16 and would not be reproduced (c136).
  - The notes describe this dependence, but neither outcome is marked.
- **fig5cii-magnitude-reduction-mua.** It is marked for the timeline only. It also rests on the bin weights of w1 (section 3, remaining point 2).

**Claims file.** I found no misreading of the paper. Every quoted passage matches the stored text. fig3b-spontaneous-mua-early still has no rule for a partial outcome, and the record says so.

## 2. Sentences checked against the outputs

The numbers in the "**Result:" conclusions match the printed outputs. The record's notes repeat the conclusions, with a few added sentences that c110 and c164 support. These sentences are not supported, or go too far:

1. **Summary, c166:** "in the contrast tables the light is on from the first sample."
   - c5 shows this for Figure 8 and Figure 9-1 only. In the awake table the ripple cannot be told from noise (c6).
   - The MUA contrast table points the other way: Sph stays near baseline until about bin 110 and is halfway to its trough at bin 123 (c116).
   - The same overstatement is in the README ("the presence of the light from the first sample of the contrast tables"), the first sentence of finding 15, and the repeated deviation "the light is on from the first sample of these tables".
2. **c159:** "The gratings are at samples 34 and 49, where the traces put them (Data check)."
   - For the awake table, c5 puts the grating at 44.7 to 47.4. Sample 49 is borrowed from the anesthetized table, as c6 says.
   - The repeated deviation "The onset is the one that gives the control response the latency it has in Figure 5" is also untrue for the awake table.
   - The response to my awake-earlier-peak point says the estimate "supports samples 34 and 49". That holds only for the two anesthetized tables, and only at the lower crossings.
3. **c159:** "This rests on two choices." There is a third, the borrowed awake onset.
4. **Summary, c166:** "fig8s1-duration-shorter would be reproduced with peaks sought over the whole trace." This holds only when missing peaks count as 0. Left out, 6% has p = 0.207 (c119). The conclusion in c120 states this correctly.
5. **Summary, c166:** "fig9-awake-suppression-weaker needs one-sided tests and the 50% traces as deposited." With the factor taken out of both V and Vph, 50% still passes (p = 0.007, c127). It fails only when the factor comes out of Vph alone.
6. **c115:** "At 20 ms the photostimulation effect on Sph starts where the Methods put it." The Methods imply bin 105. The mean Sph is 1.027 at bin 110 and 0.883 at bin 120 (c116). The conclusion in c117 is properly hedged.
7. **Finding 2:** "a per-mouse scale that no other trace has." The same finding says the file "cannot show whether V_50 is scaled too". c12 has the same contradiction.
8. **c105:** "for both readings of the peak, with peaks sought in 1 s or over the whole trace, and with either grating onset." The variants in c104 are printed for the mean of peaks only.
9. **Response on fig8bi:** "both just outside tolerance." The 12% value misses by 0.018, against a tolerance of 0.005 (c107).

**Incomplete, but not wrong:**
- **c123** gives the Vph traces that never cross at 12 and 6%. It omits the 5 of 18 at 25%, a contrast that decides the outcome (c122).
- **README** says the SHA-256 was checked "against Dryad's". c3 prints only the computed hash.

**My round-1 reasons.** They are stated in my own words. All 49 table reasons are verbatim, and the added excerpts are accurate, some joined across bullets.

## 3. Round-1 points

| Point | Status |
|---|---|
| 1. Mouse M4 | Resolved in the analysis; the assumption marks are missing (section 1) |
| 2. 50% scale factor | Resolved: computed from the table and listed as an assumption |
| 3. Search window in the trains | Resolved: seven windows shown (c55, c58) |
| 4. No peak limit in the contrast series | Resolved: 1 s used throughout, whole trace as a variant |
| 5. Grating onset | Resolved for the anesthetized tables, open for the awake table |
| 6. MUA timeline | Resolved: both conclusions say no single timeline fits both claims |
| 7. Outcomes under one reading | Mostly resolved; the Summary list is incomplete |
| 8. MUA contrast time base | Resolved, apart from the sentence in c115 |
| 9. Window in fig9bii | Resolved: the ripple check supports the whole trace for the anesthetized table, and both windows agree |
| 10. Overlap between tables | Resolved: tests repeated without the shared mice (c164) |
| 11. fig9c component | Resolved (c133) |
| 12. Claims-file tolerances | Resolved by disclosure |

**What remains that bears on a conclusion:**
1. **awake-earlier-peak, awake onset.** Moving the onset earlier lengthens the time to peak by the same amount. By that arithmetic, sample 47 gives about 331 ms, which is within tolerance. Samples 46 and 45 give about 351 and 371 ms, which are outside 279 to 343. The table's own estimate, 44.7 to 47.4, spans both results. The conclusion and record should say so.
2. **fig5cii-magnitude-reduction-mua, w1 weights.** With three whole bins the values are -0.366 and -0.363 (c65). The component then misses its bound of -0.37, and the claim would be partially reproduced. Neither the conclusion nor the notes mention this. The weighting used is the better match to 400 ms, so I keep the outcome.
3. **Assumption marks** for fig9bi and fig9bii.
4. **Summary list of outcomes that hold under one reading.** It omits:
   - fig5bii (not the largest-t correction)
   - fig5s2 (400 ms windows, spontaneous level kept)
   - fig6b-mdl-magnitude-restored (largest-t correction)
   - both fig6d claims (uncorrected t test)
   - fig8-contrast-tuning, fig8d and fig9c (R2 over mean peaks)
   - awake-remaining-magnitude-higher (peak, not w1)
   - fig9bi and fig9bii (M4)

## 4. Critical findings

One finding is rated `critical`.

**Finding 1, one mouse in both anesthetized contrast tables.**
- **Cell named:** `finding-duplicate-mouse`, which is c9. Its output shows what the finding states.
- **The duplicate:** Figure 9-1 M5 and Figure 8 M12 have a mean r of 0.9996 over 18 traces, 15 samples apart. The largest difference is 0.0151 of the control peak.
- **The other four mice:** their best matches are M14, M13, M11 and M9. For M1, M3 and M4 the r values (0.89, 0.91, 0.80) exceed the 0.78 maximum between different Figure 8 mice. M2, at 0.76, does not. The finding words this correctly as a possibility.
- **The paper:** it does describe the 18 as "measured in a separate row of experiments", and the five anesthetized mice as the same animals as the awake ones. The statement about the two-sample tests follows from that.
- **Versions:** the finding gives no `versions` or `fixed_in`. The dataset has one published version.
- **Rating:** `critical` is right. One recording is deposited as two, and nothing in the file marks it. The effect on this attempt is small: one p-value moves from 0.047 to 0.051 (c164).

**Other ratings.** I would keep findings 2 (50% scale) and 3 (M4) at `major`. Both change a main analysis, but comparing the stored columns reveals them (c11, c13). I would not change any other rating.
