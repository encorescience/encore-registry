Cell numbers are 0-based positions in the current notebook. Counts come from the claims file (25 claims) and the attempt record (25 outcomes, 22 findings).

## 1. Outcomes and assumptions

I agree with all 25 outcomes: 17 reproduced, 3 partially reproduced, 3 not reproduced, 2 blocked. The new blink rule changed the P3 values but no outcome.

**Outcomes not marked `assumed`**

| Claim | Outcome | Basis |
|---|---|---|
| `demographics-groups-matched` | reproduced | Cell 33: smallest p .152 |
| `audit-bdi-group-difference` | reproduced | Cell 36: four means within tolerance, all p ≤ .025 |
| `bdi-audit-correlation` | partially reproduced | Cell 39: rho .388, p .0455, below the .4005 floor |
| `alcohol-image-ratings`, `alcohol-ratings-audit-correlation` | blocked | Cell 91: no ratings among the 652 files |
| `fig2a-exploration-peaks-post-insertion` | reproduced | Cell 42: rises in both groups, both denominators |
| `fig2a-exploit-more-than-explore` | not reproduced | Cell 45: p .110 to .705 |
| `fig2a-explore-more-than-worst` | partially reproduced | Cell 45: p < .001, but .116 to .295 |
| Three `fig2b` claims | reproduced | Cell 48: all 20 inserted-type readings pass |
| `pomdp-fit-choice-correlation` | reproduced | Cell 53: M .760, group p .773 |
| `bonus-iev-coefficient-correlation` | reproduced | Cell 56: −.1925 and −.2982 |
| `fig2c-bonus-group-cue-interaction` | reproduced, fragile | Cell 59: −.126, p .041 |
| `fig2d-iev-no-difference` | reproduced | Cell 62: smallest p .475 among the three tested terms |
| `figs1-response-time-insertion` | reproduced | Cell 87: longest in all four cells |

Removing the assumption mark from `fig2c-bonus-group-cue-interaction` is justified. Cell 13 shows the package default of 1.345 in releases before and after the script's date, and cell 11 shows `rlmer` called without settings.

**Outcomes marked `assumed: true` (9)**

| Claim | Outcome | Basis |
|---|---|---|
| `fig2c-hd-higher-alcohol-bonus` | reproduced, uncorrected p only | Cell 59: p .032, FDR p .064 |
| `fig3-p3a-three-way-choice` | not reproduced | Cell 65: .112, p .179; 0 of 47 and 0 of 360 readings |
| `fig3-hd-p3a-alcohol-exploration` | not reproduced | Cell 65: .078, p .193; −.023, p .690 |
| `p3b-not-related-to-choice` | reproduced | Cell 70: −.080, p .386 |
| `fig4-bonus-p3a-stronger-alcohol` | reproduced | Cell 73: .080, p .013; size .125 |
| `fig4-bonus-p3a-hd-only` | reproduced | Cell 73: FDR p .014 against .437 |
| `fig4-iev-p3a-three-way` | partially reproduced | Cell 76: −.322, outside −.309 |
| `fig5-iev-p3b-three-way` | reproduced | Cell 79: .240, p .021; contrast .187 |
| `fig5-bonus-p3b-no-relation` | reproduced | Cell 82: smallest p .076 |

The assumptions are all stated and reasonable:
- **Automatic EEG rejection.** Reasonable, but the text is incomplete. `bandit.py` (`BY_EYE`) also adds channels that the authors' script names for five participants. The record's deviations describe only automatic rules.
- **Mahalanobis rule on single trials, P3a and P3b.** It follows the Methods, and the no-removal variant is shown.
- **Uncorrected p for the BONUS contrast.** It matches the printed p and the deposited code.

**Claims file against the paper.** All quotes match the text. I could read the supplement this time, and Table S1 and the Figure S1 bar values agree with the claims file. I withdraw nothing on `fig5-iev-p3b-three-way`, but I accept that the claims file follows the paper's words and does not misread it.

## 2. Sentences the outputs do not support

**Bears on a conclusion**

1. Cell 68: "These two outcomes are not strong evidence against the finding: **the estimates have its direction**". This is false for one of them. The hazardous drinkers minus controls contrast for alcohol is −0.023 (cell 65), opposite to the paper's "relative to controls". Only the interaction and the within-group contrast have the paper's direction.
2. Cell 114: "The P3 results need the trial before the insertion, and **those with P3a the inserted cue type**". This is too strong.
   - With the chosen type, −200 ms baseline and trial-level removal, the IEV interaction is −.194, p .020 (cell 76). That is still "partially reproduced".
   - With the chosen type and −500 ms baseline, one reading (`row_dv`) meets the full `fig4-bonus-p3a-stronger-alcohol` criterion: .056, p .046, size .087 (cell 73).
   - In three chosen-type readings at −500 ms, the hazardous-drinker contrast has p .019 to .022, so it survives FDR.
   - The null P3b results do not "need" the earlier trial either.
3. Cell 75 ("The finding is therefore conditional on the inserted type") and the record's `fig4-bonus-p3a-stronger-alcohol` note ("so the finding is conditional on the inserted type"). This holds at the −200 ms baseline only, given the reading above.
4. Cell 114: "The behaviour and the model reproduce closely". The prose never mentions that Figure 2A's exploit-over-explore result failed, or that explore-over-worst and the BDI by AUDIT correlation were only partial.

**Wording or detail**

5. README: "It takes about ten minutes". Cell 87 prints 16.4 min before the findings section has run.
6. Record, `fig2b-group-cue-interaction`: `measured` is −0.469 (ties left out), while a deviation says ties count either image as best, and cell 49 calls −0.424 the main reading.
   - "Standardised, the main value is -1.26" belongs to −0.424. The value for −0.469 is −1.28 (cell 48).
   - The other two `fig2b` entries have the same mismatch between `measured` and deviation.
7. Cell 114: "The BONUS interaction loses significance when single participants are left out". It does so in 18 of 53 cases (cell 59). The count should be given.
8. Cell 77/record count check passed, but cell 75 and the record give "11 of the 17 readings" for hazardous drinkers on uncorrected p. The criterion uses FDR. On the printed p-values, 10 of 17 pass, because chosen / −200 / trial (p .044) does not.
9. Cell 68: "The missing effect therefore comes from the EEG cleaning". Cell 67 shows that it comes from the rebuilt amplitudes, not from cleaning in particular. The record's "comes from the EEG" is accurate.
10. Cell 108: "These appear to be the later scores". Nothing printed shows this. The record's wording ("the files do not say which score they hold") is right.
11. Some record statements about deposited code have no printed line behind them:
    - finding 1: the uncleared array and the script's comment on column order
    - finding 5: "no deposited script computes it"
    - finding 19: the chosen type is used only for feedback
    - the `fig2a` deviation citing `novelty_choice_reclassify.m`
12. Finding 7 says "What was rejected from the EEG by eye is not deposited". By `bandit.py`'s own comment, the authors' script names some channels they added by eye.

All other "Result" sentences, README statements and record notes agree with the outputs. The README and Summary tables match the record.

**Round-1 reasons.** They are stated in my words, nearly all verbatim. The two blocked claims, `fig2c-hd-higher-alcohol-bonus` and `fig4-iev-p3a-three-way` are lightly reworded with the meaning kept. Their cell numbers refer to the first notebook and point to the wrong cells in this one. The record should say so.

## 3. Round-1 points

| Point | Status |
|---|---|
| 1. Tuning constant | Resolved (cells 11, 13). The fragility is stated. |
| 2. FDR for the BONUS contrast | Resolved. The dependence is stated everywhere. |
| 3. Outlier rule for IEV by P3a | Resolved. Cell 77 says it decides the outcome. |
| 4. Inserted or chosen cue type | Resolved in substance (cells 11, 24, 75). The wording is now too strong (items 2 and 3 above). |
| 5. Weak P3 measure | Disclosed (cells 23, 67, 68). The limit itself remains. |
| 6. Component removal | Resolved (cell 21). |
| 7. FCz never flagged | Resolved. It would be flagged in 10653 only. |
| 8. Same inputs as the authors | Resolved. Stated in cell 9, the notes and the Summary. |
| 9. Crossed readings | Resolved. 848 further models; no Figure 3 interaction below .05. |
| 10. Separate fits reverse the interaction | Resolved (cell 60). |
| 11. Exploit column | Resolved. Five tie readings, two denominators. |
| 12. Six unmatched fits | Resolved (cells 53, 113). |
| 13. Participant SD in the robust fit | Partly resolved. Equality with REML (cell 15) checks the non-robust limit, not the bias I found in the robust fit. It does not affect a conclusion, as the printed SEs are matched. |
| 14, 15. Contrast labels | Resolved. Listed as a finding. |

The items I could not check in round 1 are now covered: the code lines, the robustlmm default, which P3 reading fits best, blink removal, and the separate waveforms.

**What remains that bears on a conclusion**
- Items 1 to 4 of section 2. These are text corrections; no outcome changes.
- The rebuilt amplitudes correlate only .66 and .60 with the authors'. All P3 outcomes, positive and negative, are therefore limited tests.
- `fig5-iev-p3b-three-way` fails with the authors' component numbers (.155, p .117). Cell 80 discloses this and explains that the list leaves blinks in 14 participants. The Summary and README do not mention it.

## 4. Critical findings

One finding is rated `critical`: **number 1**, leftover rows in the model value files.

- **Does the named cell show it?** Yes. It names `finding-leftover-rows`, which is cell 101. The output shows extra rows in 47 of 53 files, up to 34 rows (10649), and all 47 sets are identical to the same rows of an earlier participant's file.
- **Column swap.** The output shows an error of 0.098 in the given order and 6.5e-08 with options 1 and 2 swapped. This is relative to the FEV columns. The script's comment, which the finding cites, is not printed.
- **Cause.** The uncleared array is not printed. The pattern of the rows fits it.
- **Rating.** I agree with `critical`. One participant's values are filed under another, and a per-participant summary would be wrong without warning. It is near the border with `major`, because comparing row counts with the answered trials in the trial table reveals it.
- **Versions.** The finding gives no `versions` or `fixed_in`, so there is nothing to check.
- **Effect here.** None. The notebook refits the model from the trial table and does not use these files in any outcome.
