**Verifier report, round 2: Duvelle et al. 2021 (doi:10.1016/j.cub.2021.01.005), EBRAINS 7NJQ-ANH v1**

The claims file has 35 claims. The attempt record gives 35 outcomes: 30 reproduced, 3 partially reproduced, 2 not reproduced, none blocked. The README table matches those counts.

### 1. Outcomes and assumptions

I agree with all 35 stated outcomes. Some come with caveats:

- **fig2n-individual-remapping (reproduced, seed sensitive).** It passes only under the claim's seed: 13 connectivity cells, 201 stable, 55 near the door with 3 remapping. The four further seeds each give 10 connectivity cells, outside 13 ± 1.3 (cell 67). I accept "reproduced" because the authors' own deposited shuffle gives 13, with 205 stable. The outcome is fragile.
- **figs3-no-task-remapping (reproduced, seed sensitive).** The Closed-Door O2 fraction is 0.609, and one of the four further seeds gives 0.574. It is also over the legend's 37% bound (39.1%) (cell 52). The record states all of this.
- **fig1m-correct-first-foraging (partially reproduced).** The criterion defines only "reproduced", and O2 distance 2 fails it. "Partially reproduced" is a reasonable label, but the criterion does not define it.
- **Rows fixed by `runRMANOVA`.** fig1d, fig1fg and fig1j are now reproduced under the paper's own design, and the F values and post hoc p values match Table 1 (cells 21, 30, 36). I agree with all three.
- **Assumptions.** Only fig3dh-no-door-overrepresentation has `assumed: true`. The assumption (dummy doors at the middle of each outer wall) is stated in the deviations and in cell 7, and it is reasonable. The paper's N (951/560) is not reached (1180/684 here), so the region definitions probably differ. The deposited code for this figure was not read, although it is available.

### 2. Sentences the printed numbers do not support

- **Attempt record, fig1m notes:** "Seven of the eight conditions the criterion judges at distance 2 or 3 hold."
  - The criterion judges six conditions at distance 2 or 3: O2 d2, O3 d2, C1 d2, C1 d3, C2 d2 and C2 d3. Five of them hold (cell 46).
- **Summary, cell 125:** "reproduce the F values and post hoc p-values of Table 1 where the inputs are the deposited ones (rows D to G, I)". The README makes the same claim without the row list.
  - Row "D versus E" uses the deposited `CTRL_closed_push_prop` and does not reproduce. Cell 27 gives F = 5.40 / 11.14 / 3.11 against the paper's 7.9 / 32.5 / 7.5, and C1 p = 0.44 against 0.0016.
  - Row I reproduces only under the Closed-Door-only design (cell 33).
- **README:** "the paper's code computes that figure on O1, which gives 0.10".
  - The O1 median is 0.101 (cell 108).
  - In that same O1 code variant, the 2-field KS test is still significant (Holm p = 0.0075), so O1 would not reproduce the claim either. The sentence implies more than that.
- **Summary, cell 125:** "about 1.75 times Table S2's heights".
  - The ratios are 85.0/48.4 = 1.76 (Closed-Door) and 73.7/45.5 = 1.62 (One-Way) (cell 123).
- **Not checkable from the outputs:**
  - The summary's statement that the code "takes the Figure 1D O2 post hoc p from the wrong pair of cells" rests only on reading the code, which I cannot open. Nothing printed shows row 10 against row 18.
  - The same applies to the quotation from `fig_ephys_field_repetition.m`.

All other conclusion sentences, notes and README sentences match the printed outputs.

**Round-1 reasons:** the `verifications` block restates each of my round-1 outcomes and reasons faithfully, attaches problems 1 to 13 to the right claims, and puts them in its own words. One correction to my own round-1 report: its headline counts (23/9/2) were wrong. My table there gave 25 reproduced, 8 partially reproduced and 2 not reproduced.

### 3. Round-1 points

**Resolved:**
- **1, push normalisation.** The rates equal the deposited per-side columns, and the per-door unit is ruled out.
- **2, ANOVA design.** `anovan_rm` reproduces Table 1 rows D, E, F, G, I and J, including O3 p = 0.021 and Q1 p = 0.044.
- **3, fig2n.** The code's rules give 12 and 9 sequences, and the authors' shuffle is used as a variant.
- **4, figs5.** The code's selection gives t(196) = −1.92, p = 0.056.
- **5, tables2.** Several readings were explored.
- **7, decoding prior.** The training-session prior gives identical results.
- **10, bell flags.** There are 1807 flags (one has a trailing space). All 1719 trials start at a flag, and the deposited speeds were tested.
- **11, figs3 bounds.** Both fractions are now reported against the legend's bounds.
- **12, Fuhs.** The deposited matrices follow `compare_maps.m` exactly.
- **13, fig1i degrees of freedom.** The Closed-Door-only design gives 216.
- **fig4b means.** The equal means are a coincidence: the printed matrices differ.

**Remaining points that bear on a conclusion:**
- **a. Type III sums of squares with treatment coding (`fourroom.anovan_rm`, `subject=False`).**
  - The helper calls `anova_lm(typ=3)` on `C(b) * C(w)`, which uses statsmodels' default treatment coding. Type III main effects are only meaningful with sum-to-zero contrasts, which is what anovan uses. I read this from the code; I could not run a check because there is no numpy in this environment.
  - The fig1de main effects (5.40 and 11.14, and 5.44 and 7.04 in the difference variant) are therefore not anovan's values.
  - The C1 post hoc p (0.44) uses only the residual mean square, and the interaction is unaffected, so the outcome stands.
  - The statement that the type and session effects "still differ from the paper's" for the difference variable is not established. That bears on the open question of which variable the paper tested.
- **b. fig2n.** The outcome holds under the claim's seed only (see section 1). The notebook departs from the criterion's literal "more than 10 place cells" and "lower than" the 95th percentile, and follows the code (≥ 10, ≤ p95). The deviation states this. The paper-versus-code mismatch is not recorded as a finding, although the paper text (line 1009) says "more than 10" alongside 9 One-Way sequences, which only "at least 10" gives.
- **c. Point 6, fig3dh.** Unresolved. The deposited code for this figure was not read, and the outcome rests on the assumed dummy-door positions.
- **Unchanged, with no effect on a conclusion:**
  - **Point 8, figs4mn.** The test is weak.
  - **Point 9, derived columns.** These are the authors' processed outputs, not recomputed.
  - **Point 4, column 8.** It is not verified as the k-means result, which the deviations say.

**Claims file:** I found no clear misreading. One possible case is fig1de: Table 1 labels the D-versus-E post hoc "Closed-Door versus One-Way difference", and the closed-minus-open variant reproduces the interaction (F = 7.54 against 7.5) and the post hoc pattern (cell 27). The criterion's locked-side rate follows the Results sentence, so this is an ambiguity, not a misreading. It is now asked in the questions file.

### 4. Critical findings

No finding in the attempt record's `findings` is rated `critical`.

Finding 2 (waveform height, rated `major`) is shown by cells 14 and 123. I would rate it `minor`: Table S2 is descriptive, no main analysis depends on it, and the scale difference shows as soon as the values are compared with the paper.
