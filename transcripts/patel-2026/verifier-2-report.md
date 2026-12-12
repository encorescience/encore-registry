**Verifier report, round 2: Patel, Kim et al. (2026), DANDI:001454 version 0.260911.2319**

Cell numbers below are indices in the re-executed notebook, counted from 0. In round 1 I used the numbers of the handover notebook.

**1. Outcomes**

The claims file has 61 claims and the attempt record has 61 outcomes:
- 11 reproduced
- 5 partially reproduced
- 10 not reproduced
- 35 blocked: 31 data_missing, 3 other, 1 not_runnable

I agree with every outcome. Where I accept an outcome with a reservation, the reason is given below.

- **fig2c and supt1-male (partially reproduced, assumed); fig2e (partially reproduced, assumed).** I agree. The assumption that the paper's sample is the 21 group-housed cells recorded in 2022 is stated in cell 28 and in the deviations, and it is reasonable: the 21 cells from 7 mice match the paper's count exactly (cell 27). The pooled-error Sidak tests leave the fig2c result unchanged (cell 31).
  - Grading of fig2e: one required condition, "most steps", fails at −20 mV (11 of 26 steps). That could be read as not reproduced on the same rule used for ed2e. Partial is defensible because the core interaction test holds under both spike readings, whereas in ed2e it is the interaction itself that fails.
- **ed2e (not reproduced).** I agree.
- **ed5d (partially reproduced).** I now accept partial. The statement has two parts: "modest" holds and "transient" does not. This replaces my round-1 "not reproduced".
- **fig3f (not reproduced, assumed).** I agree. The assumption is stated, and it is reasonable given cell 59: the only cluster that separates the two populations holds cohort 9 neurons only, and with cohort 10 alone no reading gives a difference (p = 0.15 to 0.61).
  - Note that this reading uses 4 of the 10 nonspecific mice.
  - The criterion's k = 1 defect is still open and has been sent to a reader.
- **ed5ef, fig3k, fig3ijl, ed6ij, ed6k (assumed).** These rest on taking cohort 16 as BLA-mPFC and cohorts 9 and 10 as nonspecific. The assumption is stated and reasonable: the mouse counts are 11 and 10, as in the paper, and cohort 16 has fewer neurons per mouse (cell 10).
- **fig5b (not reproduced, assumed: random matching).** The assumption is stated. It is reasonable, and the outcome does depend on it: matching by the first bouts reproduces the claim (cell 83).
- **Decoding (fig3h-nonspecific-decoding-85, fig3h-blampfc-decodes-better, ed6b; blocked, other).** I agree with the block. Two sentences supporting it are wrong; see section 2.
- **ed9c (blocked, not_runnable).** I now accept this, since the criterion names CellReg, which is MATLAB software. This is a limitation of the attempt's environment, not of the data.
- **Missing assumption on the stimulation claims.** fig6c, fig6de, fig6f, fig6gj, fig6k, fig6lm, fig6n, ed8n and ed8op all rest on trial code 4 meaning that light was delivered. That meaning comes only from the series comment:
  - Cell 18 finds no difference between cue responses on code-4 and code-3 trials (p = 0.41).
  - Cohort 16, which the paper does not stimulate, has code-4 trials, and its trial-code sequence is identical to cohort 13b's (cell 6).
  - These outcomes, the reproduced fig6lm in particular, should carry `assumed: true` with this assumption stated.

**2. Sentences the printed outputs do not support**

- **Cell 66, and the attempt record's notes for fig3h-nonspecific-decoding-85:** "Three nonspecific mice and one BLA-mPFC mouse have no eligible water bout at all."
  - The columns of cell 65 are alcohol/water: the all_bouts value 27/130 for Cohort16-M2-3 matches the 27 alcohol and 130 water bouts in cell 6.
  - The BLA-mPFC mouse in question, Cohort16-M3-1, is listed as 0/2. It has no eligible *alcohol* bout.
- **Cell 66, and the same notes:** "Every mouse has five bouts of each liquid only when the rule is dropped altogether."
  - Cell 65 gives all_bouts_5 = 7 of 9 nonspecific mice. Cohort10-M5-2 (18/4) and Cohort9-M5-3 (22/3) fall short even with no rule.
- **The methods_unavailable finding on decoding:** "four have no eligible water bout". The count is three without a water bout and one without an alcohol bout, as above.
- **Cell 66 and the attempt record:** BLA-mPFC decoding accuracy "0.784". Cell 65 prints 0.785.
- **Cell 32, and the fig2c notes:** "isolated neurons fire more at only 14 and 13 of 26 steps"; notes: '"most steps" … do not [hold]'.
  - 14 of 26 is a majority, so "most steps" holds at 0 mV and fails only at −20 mV (cell 31).
  - The outcome is unaffected, because no Sidak test is significant under either reading.
- **finding-stimulus-no-step:** the 11 cells' stimulus series "hold only noise". The example printed in cell 26 (M3.1_male_2024-07-18) shows −123, −103, −82, −61, −41, −21, 0, 21 pA, which are clear steps for the first 8 sweeps. Whatever fails the check lies further on and is not shown.
- **README:** "the files hold two to three times the paper's neurons". Cell 11 gives ratios from 1.6 (isolated alcohol, 439 against 281) to 3.3 (925 against 284).

I checked every other "**Result:**" sentence, the Summary (cell 119), the intro table (cell 0), the README table and the record's notes against the outputs, and they match. The README table's counts sum to the attempt record's: 11, 5, 10 and 35.

The round-1 reasons in the verifications block are faithful, close paraphrases of my report, with the B-numbered problems attached to the right claims.

**3. Round-1 points**

Resolved:
- B2: the 2022 cells are now the main reading.
- B3: cell 25 lists every series in the flat files. The larger files hold a second histology image, not a second recording, so the female block stands.
- B4: PlaneSegmentation holds only `pixel_mask`, with no accepted/rejected flag. This is now stated.
- B5: means over 200 random draws are added.
- B6: pooled-error Sidak tests are added.
- B9: subject descriptions are printed for all 53 sessions and give no rank.
- B10: the variant with no 50-lick rule is added.
- B11: `t0` is 0 s in every session, the 65,535-frame session has a variant without it, and this is recorded as a finding.
- B13: the header now says 7 of 10 patch claims are tested.
- The C-list crosstab for fig3f is done.

Resolved in part:
- B1 (cohort 9 traces): cohort 10 variants are now shown for every nonspecific claim. The ed5ef nonspecific result still rests mainly on cohort 9; with cohort 10 alone only 1 to 3 neurons are excited by each liquid. This is stated.
- B7 (decoding): the bout readings were varied and the decoder was run. Its summary sentences are wrong, as listed in section 2.

Remaining that bears on a conclusion:
- (a) The fig3h block text and the decoding finding misstate which mice lack bouts, and how many mice qualify with no rule.
- (b) Code 4 as stimulation is unverified and not marked as an assumption on the 9 stimulation outcomes (B12).
- (c) The fig3f criterion's k = 1 defect is still with the reader.
- (d) Supplementary Table 1 is unavailable, so no input-resistance number is checked.

**4. Critical findings**

Only finding 1 of 19 (`finding-duplicate-traces`) is rated critical.

- **Does cell 8 show what it states?** Yes.
  - Three pairs of sessions have identical traces: Cohort16-M1-4/M2-1 (29 neurons), Cohort16-M3-3/M3-4 (14) and the isolation sucrose sessions of Cohort13b-M2-2/M3-2 (109).
  - Movie frame counts and lick counts differ within each pair, including the quoted example of 40,856 against 48,135 frames and 658 against 552 alcohol licks.
  - Cell 8 compares only the first 2,000 frames. The whole-trace minimum and 99th percentile are also identical within each pair (cell 6), which supports identity over the whole trace.
  - Cell 6 and cell 9 confirm the stated frame matches: the trace matches the movie for M1-4 (39,787) and for 13b-M2-2 (40,570), and for M3-3/M3-4 the traces (40,370 frames) match neither movie.
  - The finding gives no `versions` or `fixed_in`.
- **Rating.** Critical is right: one recording is deposited under two mice, nothing in the metadata shows it, and an analysis that takes the files as given would count those neurons twice and pair them with the wrong licks.

Outside the critical list, I would also rate `finding-forced-trial-codes` (finding 6, rated major) as critical. In 13 of 30 mice the codes contradict the series comment ("1 is water"), so the forced-trial data are filed under the wrong label (cell 17). Nothing in the files shows this unless you cross-check the licks, and an analysis that trusts the codes would mislabel the forced trials.
