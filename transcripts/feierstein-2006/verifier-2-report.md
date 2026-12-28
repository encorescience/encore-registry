# Verifier report, round 2

I read the printed outputs, the code and the record; I re-ran nothing. The record has 39 outcomes for 39 claims: 24 reproduced, 8 partially reproduced, 3 not reproduced and 4 blocked. The README table and the Summary table are identical and match the record, flags included.

## 1. Outcomes and assumptions

**I agree with all 39 outcomes.** Two of these were disagreements in round 1:

- **modulation-across-epochs (reproduced).** I now accept the label, on the record's statement that the claim's own seed decides. I was not given the protocol to check that rule. The same rule counts against the author in epoch-modulation, so it is applied evenly. The evidence is weak: 2 of 12 combinations match at one seed, and none at the other four (cell 45).
- **fig3b-stimulus-selective (partially reproduced).** I accept this on the protocol definition the record quotes, "present but weaker". There are 60 selective units against about 5 expected, and the best main reading is 12.8% against a bound of 13.05% (cell 52). The claims file defines no partial result here.

**The assumptions marked `assumed: true` (10 outcomes)** are all stated. My view of each:

| Claim | Reasonable? |
|---|---|
| mean-firing-rate, figs1-balanced-rate-changes, fig4d-direction-during-return, choice-probability-few, modulation-across-epochs | Yes. Each is a reading the criterion names. |
| fig3c-stimulus-time-course | Yes, from the Results text. The claims file says the figure favours the other scaling, and the record says so. |
| fig7bc-current-choice-only | The intercept is well supported by the negative R2 without one (cell 112). The SEM over 10 is weaker, but the criterion names it. |
| accuracy-improves | Weak. It uses a mixed reading, and three other treatments of one session fail. This is fully disclosed. |
| fig6b-example-speed-cell, example-cells | Yes. The exact six-count match for 9A and the eight-count near match for S2 support it (cell 132). |

**Assumption flags that are missing.** The README says "assumption" marks a result resting on a choice the paper does not state. By the standard used for mean-firing-rate, these three also qualify:

- **fig8b-outcome-selective:** passes only with denominator (a). All 12 versions of (b) fail at every seed (cell 116).
- **fig5b-location-selective:** passes at the claim seed only with denominator (b), 31.52%. Denominator (a) gives 31.15% and fails (cell 74).
- **multiodor-within-category-left-right:** its partial result rests on 1 of 16 combinations (cell 83).

**Claims file against the paper.** I found no misreading that changes a test. The paper says only "the maximum delay" for error trials; the 0.5 s is the claims file's inference from the stated 0.2 to 0.5 s. That is reasonable for the task as described, but it does not fit the 24 short-delay sessions. As I noted in round 1, the file omits the 250 to 400 trials per session given in the Experimental Procedures.

## 2. Sentences the outputs do not support

I checked the conclusions, Summary, README and record notes. Nearly all numbers match. The exceptions are:

1. **Record, finding 8:** "TrialStart is out of order for 11 trials in nine sessions of N1 and W1, two of them with a choice". Cell 12 prints `choice made: True` for **three**: N1/040701c trial 262, N1/040711 trial 427 and W1/040806b trial 12.
2. **Cell 120 and the omission note:** "The difference is in the sessions with short water delays." This is overstated. Sessions with a MaxWaterDelay of 0.5 give -0.15 (cell 119), which is also outside -0.21 ± 0.03. Short-delay sessions account for part of the gap.
3. **Cell 135, Summary:** "Seven more match under one reading of an open detail and fail under another". The list is incomplete. It omits fig8b-outcome-selective and fig5b-location-selective (section 1).
4. **Cell 134 and the example-cells note:** "Five of seven are found. Sessions with the printed trial counts…".
   - For 4D the criterion also lists 61 and 57 return movements. The session has 110 and 117 (cell 133).
   - By the record's own rule, "every count is within one trial", 4D does not match, so four are found. The mismatch is disclosed, and the outcome stays partial.
   - For 3A, a second session (P9/12_02_04) is also within one trial (cell 132). Only the exact match singles out T5/07_08_03b.
5. **Cell 94 and the fig6d note:** "Over all selective units the two coefficients correlate at r = 0.41." Cell 93 computes this over 202 of the 212 selective units.
6. **Cell 53 and the fig3b note:** "before a second odor pair could have come in". No output shows this. The description says only "later in each session", so half a session is a guess.
7. **Record, finding 7:** the 50/50 trials "are neither correct nor error". The named cell (15) prints only the mixture labels. Cell 4 shows N1/040701c with 188 choices, 149 correct and **0 errors in the whole session**. The 39 unlabelled choices may therefore include ordinary errors, which neither the notebook nor the record mentions.

**My round-1 reasons.** The record gives all 39 in my own words. The only edits are my qualifiers ("weak", "near miss", "marginal", "one reading") moved from the outcome column, and accurate short quotations from my problems list. The `agrees` values correctly reflect round 1.

## 3. Round-1 points

| Point | Status |
|---|---|
| 1. Error-trial window | **Resolved as a check.** Three alternatives were run (cell 19). The dependence is stated and remains open (below). |
| 2. "After a choice" filter | **Resolved.** It was run on every claim I named, and no outcome changes at the main reading. The effects on epoch-modulation, fig3b and fig5b are disclosed. |
| 3. Choice probability chance level | **Resolved.** Chance is 0.543 and observed is 0.562, p = 0.001 (cell 64). The text says the mean says little by itself. |
| 4. Seed dependence | **Resolved.** Three outcomes are flagged. |
| 5. Accuracy reading | **Resolved.** The conclusion states the mixed reading and the three failing treatments. |
| 6. Multiple-odor sample | **Resolved as far as the files allow.** P9 gives 25/75 and T5 2/44 (cell 58). |
| 7. Regression SEM | **Resolved.** The result is stated as conditional. |
| 8. "Weaker" test bias | **Resolved.** The code is corrected to 4 of 15, and 5 of 15 after subtracting chance (cell 83). |
| 9. Units over the refractory limit | **Resolved.** fig5b drops to 31.4% at the claim seed, and this is stated. |
| 10. P5's second odor pair | **Mostly resolved** (cells 15, 16, 52). Whether those trials remain cannot be known from the files. |
| 11. Return window | **Resolved.** The length and the modest excess are stated. |
| 12. Claims file omission | **Resolved.** It is noted in the record. |
| Could not check: archive contents | **Resolved.** No file is unread, and there is no width, depth or isolation variable (cell 9). |

**What remains that bears on a conclusion**

- **fig9b-location-cells-with-outcome** depends on the error window.
  - It fails at 0.5 s (40.0%) and with the longest delay (43.2%). It passes with the file's value (30.4%) and the 95th percentile (32.8%).
  - In the sessions where 0.5 s is appropriate, the share is still 35.5% (27/76), above the 33% bound. The window may not be the whole explanation, and the conclusion could say so.
- **fig5b-location-selective** passes by less than one unit. It fails at the claim seed under either added selection.
- **Missing assumption flags** on the three outcomes in section 1.
- **multiodor-within-category-stimulus** and **multiodor-within-category-left-right** use 119 units where the paper has 57. The files cannot settle whether the sample explains the differences.
- **N1/040701c** has no error labels. Its 10 units therefore drop out of every correct-against-error test. The effect is probably small, but it should be stated.

## 4. Critical findings

One finding is rated `critical`: **number 1, two pairs of units that share most of their spikes.**

- **Shown by the outputs: yes.** It names `finding-shared-spikes`, which is cell 11.
  - T5/07_16_03b: Sc2_2 has 40138 spikes, 0.941 of them within 0.5 ms of Sc2_1 (0.019 by chance).
  - N1/040706: Sc4_1 has 36383 spikes, 0.872 within 0.5 ms of Sc5_1 (0.006 by chance). The names show different tetrodes.
  - The next largest excess is 0.029, which supports "no other pair exceeds chance by more than 3 points".
  - Median lags of 0 and -0.031 ms fit shared spikes rather than correlated firing.
- **"Nothing in the files says so":** supported by cell 9. The unit files hold only `TS`, and no event variable names a duplicate.
- **Rating: `critical` is right.** These are spike trains that hold another unit's spikes, with no marker, so an analysis that takes the files as given counts them as independent units. The effect here is small: 2 of 522 units, which the author drops.
- **`versions` and `fixed_in`:** neither is given, so there is nothing to check.
