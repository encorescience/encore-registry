**Verifier report, round 2: guy-2023-01 (doi:10.3390/s23249774)**

**1. Outcomes and assumptions**

The claims file has 21 claims, and the attempt record gives 21 outcomes, all `reproduced`. I agree with all 21.

- **fig12-loops-wider-in-active** is the only outcome marked `assumed: true`. The assumption is stated in the deviation, in cell 83 and in the Summary, and it is reasonable. The paper does not say which PEEP Figure 12 shows, and the criterion asks for the ordering under one combination of readings, so taking each PEEP level in turn as the one shown is defensible. The record also says what the other readings give:
  - 4 and 8 cmH2O pass under width (a), with both loop closures (cell 82).
  - ZEEP fails.
  - Read as all three levels together, the claim would be partially reproduced.
  - Width (b) fails everywhere.
- **fig3-offset** passes under reading (a) only. Reading (b) fails, as the record says. This is a reading the claims file defines, so it needs no assumption flag.
- **B2 hysteresis.** The 0.05 L/s value is an assumption, but B1 gives an independent reading and 0.02 and 0.1 L/s were run as variants (cell 30). It needs no flag either.

**2. Text checked against the outputs**

Almost every number in the conclusions, the Summary, the README and the record notes matches the outputs. These statements do not:

- **"The match to the paper's 0.69 therefore depends on keeping these trials"** (cell 43, unscaled-sum-r2 notes, round-1 response, Summary). This overstates the case. Without the flagged trials, B1 V1 P2 and B2 V1 P2 give 0.792 per kg and 0.753 in L (cell 30). Both are within tolerance, and the criterion needs only one combination. The claim would still be reproduced without those trials, in 2 of 8 combinations instead of 8 of 8.
- **"Variants that leave out each trial's first breath … change no outcome"** (Summary, cell 102). The README says "leaving out each trial's first breath changes no outcome", and the record says the same in the normal-abdomen-exceeds-chest response. The sensitivity table (cell 30) only reruns the pooled-R² claims: fig1, fig3, fig2, unscaled-sum-r2 and weight-normalisation-improves. It does not rerun fig5, fig4a to fig4c, the offset, the ratio claims or the Subject 3 claims. The same limit applies to the hysteresis variants.
- **"Literal flow zero crossings at 4 and 8 cmH2O number in the hundreds per trial"** (Summary, cell 102). Cell 6 gives medians of 82 and 122.5.
- **"The raw unit files end with about 1.5 s of rows that have negative times"** (Summary). Finding 4 says the same ("The raw files end with rows whose time is negative"). Cell 16 examines one file only, subject 3 at 0 cmH2O normal, where 147 rows have time −1.483 s. The claim about all raw files is not shown.
- **"Subject 2's three normal breathing trials are 125 s (12500 raw samples…)"** (finding 6). Cell 18 prints the raw sample count for the 0 cmH2O trial only. The processed durations of all three trials (112 to 121 s) are shown.
- **"Expiratory flow is near zero in 26 of 269 trials"** (README). The threshold in cell 19 is expired volume under 20% of inspired, and several flagged trials have ratios of 0.11 to 0.19.
- **Where infinite subject medians occur.** Cell 63 says "those of panting at 4 and 8 cmH2O under P1", and the fig15 notes say "panting at 4 and 8 cmH2O". Cell 97 also shows one at ZEEP under B2, P1 and one at 4 cmH2O under B2, P2. The verdicts are unaffected.
- **"In 7 it is under 1%"** (finding 1). Cell 19 shows 6 trials clearly under 1% and 2 at 0.010 after rounding. The output cannot confirm 7.

**Round-1 reasons in the record.** The record states my round-1 reasons faithfully, mostly in my own words. Two small gaps:
- Problem 4 (first breaths possibly partial) appears only in the author's response under normal-abdomen-exceeds-chest, not in any reason.
- Problem 2 omits my note that M1 has end gaps under 1 mm.

**3. Round-1 points**

| Point | Status |
|---|---|
| 1. fig12 PEEP reading | Resolved. Per-PEEP verdicts are printed and the outcome is flagged as resting on an assumption. |
| 2. Loop closure | Resolved. The detrended closure gives the same verdicts. |
| 3. Low-expiration trials | Checked. The effect is larger than I expected, but the outcome stands under the claims file's every-breath pooling, and even without the trials (see section 2). |
| 4. First breaths | Mostly resolved. Cell 8: first InspInd is 1 in all 269 trials; flow exceeds 0.05 L/s within 0.5 s in 268. Only the R² claims were rerun without first breaths. |
| 5. 0/0 and infinite ratios | Resolved. Now documented, with IQRs recomputed keeping infinite medians (cells 93, 97). |
| 6. Subject 8 in vaper group | Resolved. |
| 7. fig4a scale | Resolved. Residual SD over mean scaled sum is 0.574 for women against 0.609 for men (cell 55). |
| 8. B2 hysteresis | Resolved. |

What remains that bears on a conclusion:
- The overstated dependence of unscaled-sum-r2 on the flagged trials, in its notes and conclusion. This is a wording error; the outcome is right.
- The unsupported "changes no outcome" for the first-breath and hysteresis variants, outside the pooled-R² claims.
- A minor caveat on fig12, new this round. `loop_area` takes the absolute value of the net signed area (`cpapbreath.py`), so a loop that crosses itself in a figure-eight would partly cancel. This could make the small deep loop at ZEEP (0.017) look narrower than it is, but it does not touch the 4 and 8 cmH2O verdicts the outcome rests on.

**4. Critical findings**

No finding in the record is rated `critical`.

The most serious is finding 1, rated `major`: in 26 of 269 trials expired volume is under 20% of inspired, and inspiratory volumes are inflated. Cell 19, the cell it names, shows what it states:
- 26 trials, 5 of them with no negative flow at all.
- 12 of the 26 with median V1 over 1.5 times the same subject's other trials; subject 1 at 8 cmH2O normal has 3.26 L against about 0.71 L.

Cell 30 shows the pooled R² rising from 0.796 to 0.843 without the 20 of these trials that belong to the 29 analysed subjects.

`major` is the right rating, not `critical`. The fault shows in the deposited values themselves (the flow never goes negative, the expired/inspired ratio is low), and it shifts the R² values without changing any outcome.

None of the `minor` findings, or the unrated ones, should be `critical`. The numbering mismatch (finding 2) is a difference between the paper's numbering and the dataset's, which is internally consistent. It is not data filed under the wrong subject, and cell 23 shows the mapping.
