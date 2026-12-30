# Verifier report, round 2: Lohani et al. (2022), DANDI:001172 draft

I read all executed outputs, the README, claims file, attempt record and paper text with its supplement, plus the new `meso.py` hemodynamic code. I did not re-run the notebook or any helper.

The claims file has 26 claims. The attempt record gives 10 reproduced, 9 partially reproduced, 3 not reproduced and 4 blocked. The README and summary tables match it, including the seven assumption marks.

## 1. Outcomes and assumptions

**I agree with all 26 outcomes.**

| Claim | Outcome I agree with | Basis (cell) |
|---|---|---|
| allen-parcel-link | partially, assumed | 31 of 32 movies match; L-VISp is largest in 2 of 4 mice and a left visual parcel in 4 of 4 (8, 10) |
| fig2a | reproduced | p = 1.9e-6 and 4.4e-6 (18) |
| fig2b | reproduced | rho -0.716 and +0.575 (21) |
| fig2c ACh | reproduced | 4 of 4 mice, p = 0.018 (24) |
| fig2c calcium | reproduced | 4 of 4 mice, one by 0.0001 (27) |
| s7 face onset | partially | Calcium 0.918 is above tolerance (32) |
| s7 locomotion onset | partially | ACh p = 0.068; calcium 1.961 is above tolerance (35) |
| s7 ACh same across onsets | reproduced, weak test | p = 0.868 (39) |
| s7 calcium largest at locomotion | partially | 4 of 4 mice, p = 0.084 (42) |
| s7 gradient of transients | reproduced | ACh p = 0.003 and 3.5e-5; calcium p = 0.98 and 0.66 (45) |
| fig3c ACh, face | partially, assumed | LSD p = 0.065, paired t p = 0.076 (54) |
| fig3c ACh, locomotion | reproduced, weak test | LSD p = 0.367, and at least 0.140 in all 24 variants (57) |
| fig3c calcium | not reproduced, assumed | The order fails in grabAM07, 0.046 against 0.125 (60) |
| s7 gradient, sustained | partially | ACh p = 8.6e-6; calcium p = 0.063 (63) |
| fig3d | partially, assumed | 4 of 4 mice, p = 0.061 (66) |
| fig4a up with face | not reproduced, assumed, undecided | 0 of 253 pairs (71) |
| fig4a down with locomotion | reproduced | 158 pairs, 62% (74) |
| fig4b up with face | reproduced | 104 pairs, 41% (77) |
| fig4b down, posterior | reproduced | 38% of posterior against 5% of other pairs (80) |
| fig5 up with face | partially, assumed | 2 to 6 of 23 parcels (84) |
| fig5 down, frontal | not reproduced | No parcel passes; MOs corrected p = 0.51 (87) |
| s3 hemodynamic correction | partially, assumed | ACh p = 0.0048, calcium p = 0.037, 4 of 4 mice each (92) |
| fig3b, fig3e, s2, s8 | blocked, data_missing | No such objects, sessions or mice (97) |

**The assumptions are stated and reasonable:**
- **Including grabAM07 11262019.** The puff table now exists, and Supplemental Table 1 lists the session with 27.90 s.
- **Leaving out the last quiet period.** This fits the paper's table in 10 of 10 sessions (105).
- **Relaxing the mask rule.** This was done after the failure was seen. The notebook and the record say so, and give the strict outcome.
- **The s3 choices.** The per-trial minimum follows the Methods. The pixel-wise form follows the Methods' one-pixel case. The code's measure is shown and fails for calcium (p = 0.193). The outcome could not exceed partial anyway, because the control mice are missing.

**Where the claims file misreads or lacks something:**
- **Post hoc test.** The criteria define a pooled LSD. The paper's text does say "LSD", so the wording is faithful, but its own numbers exclude a pooled error (51).
- **Transient gradient.** The file says the paper does not state which onsets. Supplemental Table 2 gives both.
- **Air-puff table.** The statement that grabAM07 11262019 has none is out of date for this draft.
- **s3-hemodynamic-correction.** There is no criterion. The statement also says better removal is "shown in GFP and mCherry control mice". For visual stimuli, Supplemental Table 2 gives pixel-wise against spatial p = 0.107 in GFP, and a non-significant ANOVA in mCherry (p = 0.059). In the control mice, only the GFP air-puff comparison is significant (p = 0.015). The record does not mention this.

## 2. Sentences the numbers do not support

**One error of substance, in the Summary (cell 107):**

> "Without it three outcomes would differ under the main readings (`fig3c-calcium-sustained`, `fig3d-ach-frontal-above-visual`, `fig4a-ach-correlations-up-with-face`), and others under some of the other readings (`fig3c-ach-sustained-face`, `fig5-coupling-up-with-face`)."

It is four, not three. In cell 54, the row "claims file, puffs code, last quiet out, by session" is the main reading without that session. It gives LSD p = 0.048 and "reproduced" for `fig3c-ach-sustained-face`. The record's notes and deviations for that claim, and cell 55, should also say this directly. They give only "9 of 12 with 3 mice".

**Minor points:**
- **Cell 91:** "and only at an offset of 499 frames". Cell 90 tests only one frame earlier and one later.
- **Cell 85 and the record's fig5-up note:** "With the last quiet period kept it is 10" and "10 parcels". This holds for the claim's seed and three others. Seed +3000 gives 6 (84).
- **README:** "The outcomes marked as assumptions depend on a choice that the paper leaves open or that changed with the data." This does not cover `allen-parcel-link`, where the claim's own rule was relaxed after it failed. The README should say so.
- **README and cell 0:** "every claim is also shown without it" / "on the claims file's set without it". This is not so for `allen-parcel-link` and `s3-hemodynamic-correction`. Their deciding tests use visual sessions, so nothing changes.
- **Cell 107:** "onset counts … follow the paper's Supplemental Table 1". This is true, as I checked against the supplement, but the notebook never prints the paper's counts.

All other "Result" conclusions, summary entries, README statements and record notes agree with the outputs.

**My round-1 reasons** are stated faithfully, mostly verbatim, with the B and C points attached to the right claims. One entry reads oddly: `s3-hemodynamic-correction` has `agrees: false` with `outcome: blocked`. My objection was to blocking the whole claim, since the ACh3.0 part was testable. The reason text makes that clear.

## 3. Round-1 points

| Point | Status |
|---|---|
| B1 post hoc test | Resolved. Both tests are applied, the pooled p-values are printed, and the calcium conclusion separates the two halves. |
| B2 last quiet period | Resolved. The main analysis changed, and `fig3c-ach-sustained-face` is now partial. |
| B3 one grabAM07 epoch | Resolved in the analysis (leave-one-out, "undecided" wording), except for the Summary count in section 2. |
| B4 mask rule | Resolved in the notebook and record; not mentioned in the README. |
| B5 hemodynamic correction | Resolved. The ACh3.0 part is tested. |
| B6 onsets of the gradient | Resolved. |
| B7 tolerances from 6 mice | Resolved. |
| B8 and C, 1.0 s wheel differences | Resolved. Both epochs begin after the last imaging frame. The cause is still unknown, which the notebook says. |
| C, Figure 2 values by mouse | Resolved (15). |
| C, frame offset of 499 | Resolved to one frame (90). |
| C, which pairs change | Partly resolved. Maps are printed, but not compared with Supplemental Table 3, and this is disclosed. |

**What remains that bears on a conclusion:**
1. Correct the "three outcomes" sentence, and state that `fig3c-ach-sustained-face` would be reproduced without grabAM07 11262019 under the main reading.
2. Four outcomes still turn on that one session: fig3c ACh face, fig3c calcium, fig3d and fig4a-up. This is a limit of the data, not a fault in the analysis.

No outcome needs to change.

## 4. Critical findings

**No finding is rated `critical`**, and I would not raise any to it. The outputs show no duplicated recording, misfiled session, wrong label or clock mismatch (5, 8). None of the findings gives `versions` or `fixed_in`.

The given severities are reasonable: major for findings 1 and 2, minor for 3, 4 and 9.

Two non-critical findings name a cell that does not show all they state:
- **Finding 7 (filter length)** names `claim:s3-hemodynamic-correction`. The match to about 1e-6 is in cell 90, which has no tag; the tagged cell 92 does not show it. No output shows the point about subtracting each pixel's minimum.
- **Finding 6 (post hoc test)** names `claim:fig3c-calcium-sustained`. Cell 60 shows 0.590 and 0.009, but the 0.249 is in untagged cell 51.
