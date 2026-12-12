**Round 2 verifier report: ibl-2021-02 (DANDI:000045, version 0.211209.1413)**

The claims file has 39 claims, and the attempt record has 39 outcomes: 21 reproduced, 10 partially reproduced, 7 not reproduced and 1 blocked. Cell numbers below are those of the re-executed notebook.

### 1. Outcomes

I agree with 37 of the 39 outcomes.

**fig2s2-variability-decreases (record: partially_reproduced).** I disagree.
- The criterion names days 14 and 39 as part of each reading, "if the text counts from 1".
- The notebook counts that way for fig2bc: days 1–10 are code days 0–9 (cell 37).
- Cell 43 prints reading 2 at day 14: mean 80.83, s.d. 17.30. At day 39: mean 85.41, s.d. 10.74. All four are within tolerance, the mean rises and the s.d. falls. The reading-2 rolling-median variant also passes (81.03/17.41, then 86.55/9.86).
- I would give reproduced, and fragile: only 12 mice remain at day 39, and the s.d. at day 14 clears its lower bound (17.19) by 0.11.

**fig3s1bc-choice-consistency-full (record: partially_reproduced).** I said not reproduced in round 1. I now accept partially reproduced.
- The claim has two separate tests. One holds: (c) p = 0.1406. One fails: (b) p = 0.0338 (cell 88).
- I agreed to the same kind of rating for fig3s4 and fig3s2b.
- The record's line "the verifier would give not reproduced" should be dropped or updated.

**Changes since round 1 that I accept:**
- fig2g-days-differ: not reproduced, p = 0.0501 (cell 27).
- fig2bc: not reproduced; at most 4 of 8 bounds are within tolerance under any reading (cell 37).
- early-sessions-predict-slow-learners: blocked (methods_underspecified) (cell 46).
- fig3s2a: not reproduced (cell 63).
- fig3s3: reproduced with fewer subsamples. Neither classifier is above chance under any of the five seeds (cell 80).

**fig2-abs-bias-threshold-during-training (reproduced).** I agree. It rests on the unfiltered reading, which the criterion allows. Under the code's filter the mean absolute bias is 8.40, outside tolerance, and the notes say so.

**Assumptions.** Only fig3de is marked `assumed: true`. The assumption (complete-history mice only) is stated and reasonable, and the record says the outcome turns on it: with all 92 mice the threshold s.d. is 4.28, outside tolerance (cell 54). Every Figure 3–5 outcome uses the same selection and lists it as a deviation; none of the others flips on it.

### 2. Sentences the outputs do not support

- **Cell 44:** "no reading puts all four values within tolerance". Cell 43's day 14/39 rows contradict this (see section 1). The same error is in the record's fig2s2 notes: "no reading has all four values within tolerance". It also carries into the Summary and README rows for fig2s2 ("Partially reproduced").
- **Cell 38:** "so it does not narrow (11.0 to 22.3 over all later days)". The record says the range "narrows to 11.0 to 22.3 over all later days". The width goes from 11.4 to 11.3, so the two texts contradict each other. The days 11–40 statement itself is supported.
- **README and record (fig3s3 deviation):** "twelve [minutes] fitting the Random Forest and Logistic Regression" and "about 12 minutes". Cell 80 prints 342 s + 469 s, which is about 13.5 min. The loading cell (3) ran 21 min, against the "about ten minutes" in the README and cell 2. The whole run took about 51 min, against "about 45".
- **Finding 1:** "CSHL_013's five other sessions … are first-stage basic sessions (100% and 50% only)". Cell 8 shows only that they are training-protocol sessions with a different contrast set (0 of 5 match). It does not show that they are 100%/50% only. The Summary's "CSHL_013 was at the first training stage" has the same gap.
- **Finding 9:** its output tag points to `sanity` (cells 4 and 6), which shows only the total (257,021 of 4,260,440). The by-lab figures it states (0.4% in Lab 7 to 14.7% in Lab 2; Lab 4 at 14.9% in S1) are printed in cell 49.
- **Finding 3:** the counts 113/79 are printed in cells 16 and 20, not in its tagged cell 11.

Every other "**Result:**" sentence, the Summary and the record's notes match the printed numbers.

**My round-1 reasons in the record.** They are given faithfully, mostly in my own words, with problem points 1–8 attached to the right claims. Point 9 and the helper checks (point 10) are summarised in `reviewed`. My "could not check" items appear only in the author's responses, not in my reasons. That is acceptable.

### 3. Round-1 points

**Resolved:**
- 1: project filter, cutoff date and excluded session are now applied (cell 14).
- 2: fig3s3 is now tested (cell 80).
- 3: the 50:50 block is included as the code does it, and dropping it is shown as a variant; the outcome does not change (cell 88).
- 5: the fig3s5 variants are run (cell 96).
- 6: scipy medfilt is now the main filter (cells 30 and 37).
- 7: the per-task contrast filter is shown as a variant (cell 141).
- 8: the two dropped mice are named (cell 49).
- 9: the duplicate is kept under CSHL_015 (cells 8 and 14).
- From "could not check": stimOn missingness by lab (cell 49) and date gaps (cell 18) are now printed.

**Remaining points that bear on a conclusion:**
- **fig2s2 day indexing (point 4, follow-on).** The outcome should be reproduced (fragile) under the criterion's own 14/39 reading; see sections 1 and 2.
- **Recomputed P1 is late for some complete-history mice.** In 5 of 82 complete-history mice the recomputed P1 falls after the first biased session (cell 18). NYU-07 starts on 2019-06-11, the dataset's first date, is on the biased task by 2019-06-17, but gets P1 on 2019-09-16. It most likely began training before the deposit, so "complete history" is wrong for it and its days to P1 are inflated. ibl_witten_15 is late by about 3 weeks. These mice stay in fig2g, fig2s1, fig2h and the lab test, with small effects on the means and the Lab 4 maximum. Not reported as a limitation.
- **Date gaps.** 17 of 82 mice have gaps of more than 7 days before P1. These include 8 Lab 6 mice with 12- to 19-day gaps in August–September 2019 (cell 18). If the deposit lacks those sessions, days to P1 are undercounted. That bears on fig2g (s.d., minimum) and on the Lab 6 IQR (5.0 against 22). It remains undecidable from the files.
- **Smaller open items:**
  - The 50:50-day equivalence still rests on the claims-file answer.
  - Twelve early medfilt threshold values are lost (162 against 174 unfiltered, cell 37), which is not explained.
  - The rolling-median variant keeps threshold values from days with fewer than six contrasts (n_early 220).
  - These touch only variants or fig2bc, which fails under every reading.

### 4. Critical findings

Finding **1** (duplicate session) is the only finding rated `critical`. It names cell 8 (`finding-duplicate-session`), which shows:
- the same rig SESSION_DATETIME to the microsecond (2019-07-15T16:59:43.871820) under two subject IDs;
- all trial columns identical except feedback_times (342 against 562 non-missing, equal where both are present);
- a biased session with 562 trials and 72.6% correct on easy trials;
- CSHL_015's neighbouring sessions: 4 biased and 1 training, median 91.4%, same contrast set in 5 of 5;
- CSHL_013's neighbouring sessions: 5 training, median 46.6%, same contrast set in 0 of 5.

The output supports the duplication and the attribution to CSHL_015. It does not show the "100% and 50% only" detail (section 2). `critical` is the right rating: one session is deposited as two and filed under the wrong subject, and nothing in the files marks the copy. The finding gives no `versions` or `fixed_in`.
