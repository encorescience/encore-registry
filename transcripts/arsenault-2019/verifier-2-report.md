**Verifier report, round 2: arsenault-2019-01**

**1. Outcomes and assumptions**

The claims file and the attempt record both have 20 claims and 20 outcomes. The record gives 8 reproduced, 1 partially reproduced and 11 blocked. I agree with all 20 outcomes.

- **fig1-detection-response, partially reproduced:** agree. z is 22.74 under reading (b) and 36.83 under (c), both outside 17.79 ± 1.78 (cell 24).
- **The other five MUA outcomes:** agree. Figures are in cells 27, 30, 33 and 36.
- **fig4f-dprime-interaction, reproduced:** agree (cell 42).
- **suppfig4b-bias-index-all-rounds, reproduced:** agree (cell 52).
- **The 11 blocked outcomes:** agree. The file list in cell 17 and the descriptor text in cell 5 support them.
- **suppfig4a-sensitivity-index-all-rounds (`assumed: true`):** the assumption is stated and reasonable. An sem "across bins" of a paired-minus-control index needs a value per bin, which only the bin-by-bin reading gives. Both readings are shown: 6/6 and 5/6 (cell 45).
- **fig4g-c-criterion-interaction (`assumed: true`):** the assumption is stated and reasonable. The single grouping factor `monkey:round:coh` reproduces F, df and AIC for both the slopes and the intercepts models (cells 48 and 49). Under the claims file's own readings (a) and (b), nested and crossed, the slopes model has p > 0.05 from every fit.
- **supptable1-prediction-error-sign (minor point):** "each change significant" rests on pairing trials across windows by row order. The record lists this as a deviation but does not set `assumed: true`. The evidence for it is good at 50–100%: the paper's p are 1.17, 1.11 and 0.92 times the uncorrected p (cell 36). I would flag it as assumed, but the outcome stands either way.

Claims-file gap, to report and not correct: for fig4f and fig4g, the claims file's random-effects readings leave out the single grouping factor that reproduces the paper's numbers. For fig4f, the AIC of 3249.44 comes from `monkey:round`, while the claims file's `monkey/round` gives 3251.44 (cell 42).

**2. Text against the printed outputs**

These sentences are not supported by the numbers:

- **The random slopes model's df, given as 47.42 (cell 50):** "gives F = 16.688, Satterthwaite df 47.42". The same figure appears in the record's fig4g `measured` and notes. Cell 48 prints df = 47.394 for that fit, and the four BOBYQA starts in cell 49 give 47.402, 55.250, 54.578 and 47.409. No output shows 47.42.
- **The lowest-deviance start (cell 50 and record notes):** "the start with the lowest deviance gives F = 16.69 on 47.42 df". Cell 49 prints 47.41 for the start it picks; start 0.1 has the same deviance and gives 47.402.
- **The record's round-2 response:** "the slopes df is now 47.42 (was 47.39)". Cell 48 still prints 47.394.
- **The df range of the BOBYQA starts (cell 50 and record):** "F = 16.69 to 16.85 on 47.3 to 55.3 df". The printed range in cell 49 is 47.40 to 55.25.
- **The nested and crossed fits (cell 50, record notes, fig4g deviation and response):** "F = 2.68 to 4.41, p = 0.10 to 0.39, on 0.7 to 4.0 df". Over the L-BFGS-B fits (cell 48) and the BOBYQA starts (cell 49), the printed ranges are:
  - F from 2.700 to 4.409
  - p from 0.1107 to 0.5411 (full nested, start 0.3)
  - df from 0.378 to 3.631

  These ranges look carried over from an earlier run. The conclusion does not change, since no fit has p < 0.05, and the wider p range strengthens the point that these fits are unstable.
- **The pairing deviation (record, fig1 and supptable1):** "which another pairing would not give". This is inferred, not shown. At 0% and 25% the paper's p are 15.7 and 7.1 times the notebook's (cell 36), which the text acknowledges elsewhere.

Every other sentence in the conclusion cells (25, 28, 31, 34, 37, 40, 43, 46, 53), the Summary (cell 54), the README and the record's notes matches the outputs I checked. That includes the counts: 11 blocked, nine fMRI or color-task claims, 103 d′ bins at 7.438, and 3496 of 3600 c bins.

The record states my round-1 reasons in my own words. For fig4g it uses the text of my problems 1 and 2 in place of my table-row reason, which listed the six matched figures. It leaves out my line "Claims-file gap to report…", but the gap does reach the reader through the question file. I accept this.

**3. Round-1 points**

- **Problem 1, fig4g structure:** resolved. It is disclosed, flagged `assumed: true`, and asked of a reader.
- **Problem 2, convergence of the nested and crossed fits:** resolved in substance. The multi-start BOBYQA refit in cell 49 shows p > 0.05 from every start. The reported ranges are wrong (section 2). There is still no lme4 fit and no Kenward-Roger df.
- **Problem 3, d′ coherence:** resolved as a disclosure. The cross-check in cell 21 shows that no coherence fits, and the exp2-parathreshold notes now say its in-range values rest on the paper's 12% and 6%.
- **Problem 4, suppfig4a reading:** resolved. The notebook argues from the legend and flags the outcome as assumed.
- **Problem 5, row-order pairing:** resolved. The signed-rank p match is cited.
- **Problem 6, non-normalized MUA:** moot, as agreed.
- **Problem 7, DataDescriptor.pdf:** resolved. Cell 5 prints its text, which gives no coherence, session boundaries or row order.

What remains that bears on a conclusion: the fig4g df and the nested and crossed ranges in section 2. They need correcting in cell 50, the record (`measured`, notes, deviation and response) and the round-2 response. They do not change any outcome.

**4. Critical findings**

No finding in the attempt record is rated `critical`.

The only candidate would be finding 9 (`finding-dprime-c-mismatch`, rated major). Cell 21 shows what it states:

- at 12%, 9 of 12 M1 cells have more d′ bins of 3.719 than c bins of |c| = 1.8595;
- at 6%, 4 of 12 M2 cells have more d′ bins of 7.438 than c bins of 0;
- the empty bins do not line up: M1's d′ has 18 empty bins while its c at 12% is complete (360/360), and M2's c at 6% has 334 of 360 bins.

It is not critical. The d′ file carries no coherence label, so nothing is filed under a wrong label in the data, and an analysis that takes the table as given reproduces the paper's F, df and AIC (cell 42). Major is acceptable, since a user cannot relate d′ to c bin by bin or confirm the coherence.
