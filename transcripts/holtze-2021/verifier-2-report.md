## 1. Outcomes

The claims file has 25 claims, and the attempt record gives 24 reproduced and 1 blocked, in matching order. **I agree with all 25 outcomes.** Cell numbers below are those of the round-2 notebook.

| Claim | Agree | Basis |
|---|---|---|
| content-questionnaire | yes, blocked (data_missing) | No file, field or column holds answers (cell 13). 1.1.0 differs only by the audio and three text files (cell 1). |
| name-noticed-by-all-but-one | yes | 20 of 21 (cell 20) |
| fig3a-name-p3 | yes | Z = 3.68, p = 0.0001 (cell 28) |
| fig3a-no-p3-to-control | yes | Same test decides; control against zero gives p = 0.33 (cell 30) |
| fig3a-p3-latency-topography | yes | 760 ms; E39; 4.33 against 0.61 uV (cell 33) |
| fig3b-detected-names-p3-amplitude | yes, on rho only | rho = 0.404 is within tolerance; p = 0.035 is significant (cell 36) |
| fig4-attended-above-control | yes | Z = 4.00, 21 of 21 (cell 44) |
| fig4-ignored-above-control | yes | Z = 3.96, 20 of 21 (cell 46) |
| fig4-attended-above-ignored | yes | Z = 1.91, p = 0.028 (cell 48) |
| fig4-attended-peak | yes | 158 ms; both readings hold under every split (cell 51) |
| fig4-ignored-peak | yes, on the assumption | 50 ms; (a) fails under one split (cell 53) |
| fig4-control-no-profile | yes | Range 0.00076; maximum below both peaks (cell 57) |
| fig5-ignored-increase | yes | Z = 3.67, 19 of 21 (cell 60) |
| fig5-attended-increase | yes | Z = 2.73, p = 0.006 (cell 62) |
| fig5-increase-not-different | yes | Z = 1.55, p = 0.122 (cell 64) |
| fig5b-most-participants-increase | yes | 14 and 19 of 21 (cell 66) |
| fig6-p3-attended-change | yes | r = 0.465, p = 0.034 (cell 69) |
| fig6-p3-ignored-change | yes | r = 0.538, p = 0.012 (cell 71) |
| fig6-changes-correlation | yes | r = 0.416, p = 0.061 (cell 73) |
| fig7a-fewer-names-detected | yes | 40% and 30%, Z = 2.58 (cell 23) |
| fig7b-p3-amplitude-condition | yes | Z = 3.34 (cell 39) |
| fig7c-p3-latency-condition | yes | Z = -2.68 (cell 41) |
| figs2-attended-change-no-condition-effect | yes | p = 0.357 (cell 76) |
| figs2-ignored-change-no-condition-effect | yes | p = 0.768 (cell 78) |
| figs2-increase-in-both-conditions | yes, on reading (a) | Four medians above zero; (b) fails, p = 0.159 (cell 80) |

**Assumptions (`assumed: true`, two outcomes)**
- **fig4-ignored-peak, EOG electrodes left out:** stated and reasonable. The Methods list these two electrodes separately, below the eyes. The new map (cell 54) shows a maximum over the front and centre, stronger on the right, which supports the outcome.
- **figs2-increase-in-both-conditions, "increase" read as a median above zero:** stated and reasonable. The paper reports no test for the sentence, and the claims file prefers this reading.

**Claims file**
- Every quote is in the paper's text.
- The header describes the deposited envelopes as low-passed at 15 Hz. That is what the Methods say, but it is not true of the files (cell 15). The criteria are unaffected.

## 2. Statements against the outputs

The "Result" conclusions and the numbers in the summary table match the printed outputs. These sentences are not fully supported:

1. **Count of results that change with the 15 Hz envelope.** By the claims file's criteria, six outcomes would change, not five. The sixth is fig6-p3-ignored-change: r = 0.615 is above the 0.594 limit, so it would be partially reproduced (cell 71).
   - README: "but five other results change".
   - Finding 12: "With a true 15 Hz low-pass five results differ". It leaves the sixth out.
   - Summary (cell 82): "Five other results change". It does mention the sixth two sentences later, so only the count misleads.
2. **Variant "filter at splices".**
   - Cell 12: "changes no outcome". Finding 11: "Ending the filters at the joins changes no outcome here". Notes of fig3a-name-p3: "changes nothing here or in the other P3 claims".
   - The variant is not printed for the P3 latency and topography (cell 33), the two tracking topographies (cells 51 and 53, lag only) or the control profile (cell 57).
   - Everything that is printed supports the statement. Either print these or limit the sentence to the tests shown.
3. **Boundary events.**
   - Summary (cell 82): the boundary events "lie 102 ms after the joins in the recordings". Cell 12: filters "run over a jump at each block start".
   - Cell 11 shows this at 84 of 105 block starts. Finding 11 states it correctly.
4. **Finding 8:** "The averaged values give the paper's rho (0.361 …, paper 0.37)". The value is close and within tolerance, but not the same (cell 36).
5. **README:** "It takes about six minutes". Cell 4 prints 225 s for loading only; no output gives the total.

One omission: with events moved by +102 ms, fig3b (rho = 0.299, cell 36) and fig6-changes-correlation (r = 0.344, cell 73) leave tolerance, and their notes do not say so. The clock checks exclude this shift, so no outcome is affected.

**My round-1 reasons in the attempt record** are in my own words, joined from my table and problem list, and none is distorted. Three small points:
- The cell numbers in them are those of the round-1 notebook, which the record should say.
- The reason for figs2-attended-change leaves out my shift result (p = 0.046), although the response refers to it. It appears under fig5-increase-not-different.
- My general problems 5, 6, 8, 9 and 10 are not in the per-claim reasons. All are addressed in the notebook or findings.

## 3. Round-1 points

| Point | Status |
|---|---|
| 1. EOG dependence of fig4-ignored-peak | Resolved: stated in the conclusion, notes and summary, with a map |
| 2. fig3b "non-significant" | Resolved: stated in the conclusion, summary, README and notes |
| 3. figs2 readings disagree; variants missing | Resolved: stated first, and the variants added |
| 4. Circular check of the 102 ms delay | Resolved. The response to sound onset comes at 113 to 124 ms in all five blocks (cell 9), and jumps lie exactly 51 samples before the boundary event at 84 of 105 block starts (cell 11). Neither uses the paper's values. |
| 5. Envelopes not low-passed at 15 Hz | Resolved in the notebook: all blocks checked and a variant run. The claims-file header is unchanged. |
| 6. Rejection rule | Resolved: code line quoted, and recorded as finding 7 |
| 7. "Prominent" ignored peak | Resolved: stated |
| 8. Correlation of 0.60 between recordings | Resolved: drift. After a 1 Hz high-pass the largest is -0.25, in another pair (cell 6). |
| 9. Continuity correction inferred | Resolved: stated (cell 22) |
| 10. Gaps under 30 s | Resolved: finding 6 |

**What remains that bears on a conclusion**
- **fig4-ignored-peak** still depends on the EOG choice. Only the authors can say which channels they meant.
- **figs2-increase-in-both-conditions** still depends on the choice of reading.
- **Tracking outcomes** hold for the deposited envelopes. Six would change with the envelope the Methods describe, and only one filter length was tried. This is disclosed; the count needs correcting.

I still have no copy of the authors' code. The quoted lines are consistent with the analysis, but I could not check them against the source.

## 4. Critical findings

**No finding is rated `critical`, and I would rate none so.**

- **Finding 3 (envelopes, `major`):** this is the nearest case. `major` is right. The deposited envelopes are the ones the paper's analysis used, and their power above 50 Hz (10 to 21%) is visible in the values. Cell 15 shows the mismatch. The effects on results are in cells 53, 64 and 69, not in the named cell. The same checksums in 1.1.0 and 1.1.3 (cell 1) support both versions.
- **Finding 11 (boundary events, `minor`):** `minor` is right. The offset is not documented, but no printed result changes materially.
- **Finding 4 (102 ms delay, `minor`):** the rating is right, but the named output is cell 8, which shows only the comparison with the paper's values. The main evidence it states (113 to 124 ms; 15 or 219 ms) is in cell 9, tagged `check-block-onset`. The finding should point there.
