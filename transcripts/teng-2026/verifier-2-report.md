**Verifier report, round 2: teng-2026-01 (Teng, Wenliang & Zhang 2026, OSF nk5z7)**

The claims file has 33 claims and the attempt record has 33 outcomes: 29 reproduced, 2 partially reproduced (fig3c-relative-prior-width-one-third and fig3efg-dee-reproduces-behavior), 1 not reproduced (figs6-crp-variants-not-better) and 0 blocked.

### 1. Outcomes

I agree with 32 of the 33 outcomes. The record has no `assumed: true` entries. Where an outcome depends on a choice, the notes and conclusions state it, and each choice is reasonable:
- **fig1e and fig1g:** both rest on the claims file's 10% threshold, and fig1g's overlap part holds only under detail E reading (b).
- **figs8a:** holds only under the log2 N readings, which the criterion allows ("under one reading").
- **Model claims:** all use the deposited fits, simulations and refits (detail F reading (a)).
- **fig3c-relative:** uses the code's units, now shown in Cell 10.

**I disagree with fig3efg-dee-reproduces-behavior (partially_reproduced); I would rate it not_reproduced.**
- The criterion says only "Reproduced when [three conditions]". Unlike fig3d, fig3c-expansion and fig4c, it gives no rule for a partial outcome.
- The failed condition is the quantitative agreement: 20 of 34 comparisons (58.8%), Cell 80.
- The SD and skewness slopes in Exp 1 and the SD slope in Exp 2 fail under all three agreement rules (Cell 80). Those are the moments the paper's quote names ("but also in the moments").
- The record states this disagreement correctly, with `agrees: false`.

**Claims-file issues, reported and not corrected:**
- The ±0.033 tolerance on "roughly one third" (fig3c-relative) and the 10% overlap threshold (fig1e, fig1g) are the reader's own choices.
- fig3c-expansion says r is "positive by construction" from Table S1's log space. The deposited code instead uses log_α[1] directly as r, bounded to [0, 10] (Cell 10). I could not open Table S1 here, because no PDF tool was available.

### 2. Sentences the printed outputs do not support

- **Cell 16:** "The paper's own code ran 5 shuffles, which cannot give p < 0.001." Cell 15 prints "smallest attainable p … 0.167 by this formula (0 by the code's)", so the code can return p = 0. The accurate wording is "cannot support". Finding 4's "cannot give a p value below 0.2" is contradicted the same way. The Summary's "cannot support the paper's p < 0.001" is correct.
- **Cell 73 (method text):** "so r is not constrained to be positive, unlike Table S1's 'log-space'". This is left over from round 1. It contradicts Cell 10 (bound [0, 10]) and Cell 75.
- **Cell 25:** "matching the paper's printed t, p and intervals". For SD − skew, Cell 24 gives t = 3.17 against the paper's 3.21. The values are within tolerance but do not match.
- **Cell 49:** "the paper's t, p and intervals to two decimals". Cell 48 gives t = 2.27 and 5.21 (paper 2.25 and 5.19) and CI upper bounds 0.057 and 0.122 (paper 0.05 and 0.12).
- **Cell 52:** "the paper's 10.3 matches the SD with ddof 0 (10.43%)". Cell 51 prints 10.43, which is not 10.3.
- **Cell 93:** "the paper's numbers". The trimodal lure has t = 3.16 and p = 0.0024 (Cell 92); the paper gives 3.13 and 0.003.
- **Cells 19, 22 and 37, and the fig1b and fig1c notes:** these cite numbers from the code's own output ("equal the code's printed afex output", "the same t values as its printed output", "Exp1/Analysis.ipynb, 3.038 and SD 0.556"). Cell 10 does not print those outputs, so the claims cannot be checked. For fig1b the notebook prints the paper's F as 15.12 against the reproduced 15.13.
- **Summary ("the onsets around each gap show…"), finding 1 and the fig1g-free trial notes ("around each gap are further apart"):** Cell 6 shows the claim holds for the median gap (ratios 1.19 and 1.23) but not for each gap. The lower quartile is 1.02–1.03 and the minimum 0.78–0.85.
- **Cell 5 and the README ("no time stamps"):** both say the data have no time stamps, but Cell 6 uses fixation onsets from Exp 4 and 5. The point is that there is no cross-clock alignment, and it should say so.
- **README table:** it drops two caveats that the Summary (Cell 112) keeps. The figs8a row lacks "(log2 readings)" and the Exp 2 row lacks "(overlap under reading (b) only)".

All other Result conclusions, Summary sentences and outcome notes agree with the printed outputs. That includes every outcome-deciding number in Cells 12–110, the percentages of absent trials (0.4–1.2%), and the per-group figs6 numbers.

The verifications block states my round-1 reasons faithfully and in my own words, with problem numbers attached. It omits only peripheral items: the Exp 2 refit-range sub-point of problem 3, the helper checks (problem 12), and the unreachable OSF listing.

### 3. Round-1 points

**Resolved:**
- **1 (figs6):** Cell 71 adds the per-group table. The outcome stands on the pooled fits. A new observation: in the 5x group, DEE is not significantly better than the CRP (p = 0.167, Cell 71).
- **3 (σ0 units):** Cell 10 shows the data loader normalises only `super_slow_number` (Exp 3), and that the Exp 1 and 2 σ0 are divided by 0.2 and 0.18.
- **4 (r constraint):** Cell 10 settles it, apart from the stale Cell 73 text above.
- **6 (missing trials):** resolved for Exp 4 and 5 (Cell 6). For Exp 6 and 7 the cause remains unknown, and the record says so.
- **11 (Cohen's d):** Cell 33 now gives 0.744, 0.667 and 0.513.
- **Not-checked items:**
  - The code passages are now printed (Cell 10): the 5 shuffles, the Tukey families, the Exp 3 ANOVA design, the Exp 2 fit order and the S6 threshold at p < 0.01.
  - The twin-pair alignment is shown: the simulated mean is closer to its own trial on 2094 of 2240 trials (Cell 80).
- **5, 8 and 10:** documented as findings or in the notes.

**Remaining, and bearing on a conclusion:**
- **fig3efg:** whether it is partially reproduced or not reproduced (section 1).
- **fig3c-relative:** the outcome depends on the claims-file tolerance, which is now referred to a reader.
- **fig1g:** passes only under overlap reading (b). The code's own measure gives 10.4% (Cell 45).
- **figs8a:** passes only under the log2 readings (Cell 89).
- **All model claims:** they check consistency with the deposited fits, not an independent refit (point 9).

### 4. Critical findings

No finding in the record's `findings` is rated `critical`. Findings 1–3 are rated `minor`, and I agree with that rating; Cells 6, 12 and 15 show what each states. Findings 4–9 have no severity field. Of these, finding 5 (the Exp 3 fits include a practice trial, Cell 8) I would rate minor. Finding 4's statement needs the correction given in section 2.
