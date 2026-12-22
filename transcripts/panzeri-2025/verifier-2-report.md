**Verifier report, round 2: Panzeri et al. 2025 on DANDI:001635 (0.251111.1144)**

The claims file has 45 claims. The attempt record gives 23 reproduced, 2 partially reproduced (fig1i-early-feature-correlations, fig4d), 2 not reproduced (fig3d, fig4c) and 18 blocked as data_missing (3 lesion-volume claims, 15 tracing claims).

**1. Outcomes**

I agree with all 45 stated outcomes.

- **fig3d (changed from blocked to not_reproduced):** I agree. Cell 83 shows the task-limb maximum in ipsilesional SSp-ll (0.185) and the support-limb maximum in contralesional SSp-ll (0.139) under all five seeds. Neither SSp-ll ROI is among those the criterion allows, and the cue part cannot be tested, so not even partial can be reached. The notes say the result is on ROI traces and may come from that.
- **fig4c (`assumed: true`), the only outcome that rests on an assumption:** The assumption is stated in the deviation and is reasonable: one penalty per session on the variance-weighted ROI R², following the code's single penalty for all components. It is not clearly closer to the paper than a penalty per ROI. Cell 100 shows that the per-ROI penalty flips the outcome (BH p 0.0595), and the notes, cell 101 and finding 8 all say so.
- **fig1i-early (partially_reproduced):** Correct under the criterion as written. Cell 39 shows that the filtered reading the legend's n = 99 points to gives r = 0.476, −0.466 and 0.500, all within tolerance. The claims-file misreading I reported in round 1 still stands (its own `n: 99 sessions` against a criterion that drops the filter). The attempt refers it to a reader and does not correct it, which is right.
- **The other 15 blocked claims and the other tested claims:** Supported by the outputs (cells 15, 19–112).

**2. Sentences the outputs do not support**

- **fig2e, cell 62 and the record's notes:** "positive with BH p < 0.05 in 7 of the 8 … the exception is MOs-medial (BH p 0.052)", "Against Sham … 1 of 8 (SSp-ul)", "the same 7 that Table S1 lists", "SSp-nosemouth has BH p 0.052 here", and `measured: 7`.
  - Cell 60 prints "late Rehab - Stroke positive at BH p < 0.05 in 8 of 8", with MOs-medial at BH p 0.0486.
  - It also prints "late Rehab - Sham positive … in 3 of 8": MOs-lateral 0.0336, SSp-nosemouth 0.0486, SSp-ul 0.0267.
  - The author's response says "8 of 8" and "3 of 8" were wrong against the outputs. They are what this re-execution prints. My round-1 numbers (7 of 8, MOs-medial 0.0518) came from the earlier execution.
  - So BH p values near 0.05 changed between executions of an M4 analysis that the author did not report changing. The record does not explain why.
  - The outcome (reproduced, at least 6 of 8 needed) holds either way, but `measured` should be 8 and the text needs correcting.
- **fig4b, cell 98:** "Rehab - Sham … (BH p 0.035)". The record's notes say "BH p 0.033". Cell 97 prints 0.0307.
- **fig4b, cell 98 and the record's notes:** "Both hold under the three variants" and "Rehab - Sham 0.078 to 0.087%, BH p 0.012 to 0.037". Cell 97 shows that without the excluded epochs Rehab − Sham is 0.087% at BH p 0.1149, which is not significant. Reading (a) therefore fails in that variant. Reading (b) still holds there (0.096, BH p 0.0346), so the outcome is unchanged, but the sentence is wrong.
- **README:** "about 35 minutes, 12 of them streaming the files, 5 fitting the ridge models and 12 the reduced models". This run took 361 s to load (cell 1), 154 s for the ridge models (cell 78) and 868 s for the reduced models (cell 83), which is about 6, 2.5 and 14.5 minutes.
- **README and Summary (cell 113):** "14115 rewarded grasps, 5772 before stroke". Cell 28 gives 5868 pre-stroke rewarded grasps. 5772 is the full-window subset (cell 80). Minor wording.
- **Cell 62:** "The post-stroke grasp counts per group match the Figure 2E legend" should say they match except for Rehab, 2801 against 2802 (cell 60). Trivial.

Every other "**Result:**" sentence, the rest of the Summary, the README and the record's notes agree with the printed outputs. I checked every number in cells 19–112 and 3–15.

**Round-1 reasons in the attempt record:** The record states my round-1 reasons faithfully, with my problem numbers attached to the right claims.

**3. Round-1 points**

Resolved:
- Problem 2: the sensitivity variants are run, the 8247 count is printed, and fig4c is marked assumed and given a finding.
- Problem 3: fig3d is now tested.
- Problem 4: adjusted intervals are added and the Kenward–Roger point is stated.
- Problem 5: excluded-epoch counts are printed, there is a variant without them, and finding 7 covers them.
- Problem 7: the full /general inventory is printed (cell 15).
- Problem 8: bend now uses the full-window grasps and is labelled bend_rel.
- All points in my section C, except the keypoint variant.

Remaining, bearing on a conclusion:
- **Problem 1 (fig1i-early):** It stays partial under the claims file's reading. It would be reproduced under the filter the legend's n implies. This is pending the reader's question.
- **Problem 2, residual (fig4c):** The outcome turns on the penalty choice. It is now stated, but it is unresolved until the authors answer finding 8.
- **New:**
  - The fig2e and fig4b text and record contradict the outputs, as quoted in section 2.
  - BH p values near 0.05 changed between round 1 and round 2 without a stated reason. fig4c (BH p 0.032) and fig4f (r within 0.0005 of tolerance) are both close to their thresholds, so the record should explain this.

Remaining, not bearing on a conclusion:
- Problem 6: the keypoint variant of figs3 was not run. A reason is now given.

**4. Critical findings**

None of the 8 findings is rated `critical`. I would not upgrade any of them:
- Finding 3 (M042 start times): cell 13 shows it. The sessions are distinct (cell 6) and the analysis uses the day from session_description, so `minor` is right.
- Finding 2 (NaN ROIs): cell 11 shows it, and `minor` is right.
- Finding 1 (missing anatomy and pixel data): cell 15 shows it, and `major` is right.
