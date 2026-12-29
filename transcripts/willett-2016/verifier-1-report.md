## A. Outcomes

The claims file has 24 claims. My count is 21 reproduced, 2 partially reproduced and 1 blocked. No attempt record was supplied, so I could not compare counts with it.

| Claim | Outcome | Reason |
|---|---|---|
| overall-no-sex-difference | reproduced | Cell 64: 0 of 19 tests give p < 0.05; the smallest is 0.062 (resting potential). See B3 for how fragile this is. |
| fig2b-ap-threshold | reproduced | U = 400, p = 0.307. Both means are within the SEM. |
| fig2c-ahp-peak | reproduced | t = -1.683, p = 0.098. Both means are within the SEM. |
| fig2d-delay-to-first-spike | reproduced | t = -0.444, p = 0.659, with n = 25 and 27 as printed. Both means are within the SEM. |
| fig2e-ap-half-width | reproduced | U = 444.5, p = 0.696. Both means are within the SEM. |
| fig2f-ap-amplitude | reproduced | U = 421, p = 0.469. Both means are within the SEM. |
| fig2g-ahp-time-to-peak | reproduced | U = 458.5, p = 0.848. Both means are within the SEM. |
| table1-rheobase | reproduced | t = -1.409, p = 0.164. Both means are within the SEM. The printed t of 0.03 is inconsistent with its own row, as the claims file says. |
| fig3b-fi-slope | reproduced | U = 369.5, p = 0.146. Both means are within the SEM. The recorded slopes are used, as the criterion says; see B4. |
| table1-resting-potential | reproduced | t = 1.90, p = 0.062. Both means are within the SEM. This is the most fragile property (B3). |
| table1-input-resistance | reproduced | U = 397, p = 0.287. Both means are within the SEM. |
| fig4b-time-constant | reproduced | t = 1.177, p = 0.244. Both means are within the SEM. |
| table1-capacitance | reproduced | t = -1.734, p = 0.088. Both means are within the SEM. The printed t of 1.17 is not a value to match. |
| table1-sag-index | reproduced | U = 448, p = 0.733 (printed 448.5, 0.74). Both means are within the SEM. The filed index does not follow the paper's definition (B5). |
| fig4c-ancova-rectification | partially_reproduced | Cell 56: slopes F(1,372) = 4.20, p = 0.041; elevations F(1,373) = 27.98, p = 2.1e-7. The direction is as stated at 14 of 14 steps. Neither F is within 11.61 ± 1.16, and only 27 of 62 neurons have step tables. |
| fig4d-rectified-range-resistance | reproduced | U = 364, p = 0.125. Both means are within the SEM. |
| fig4e-inward-rectification | reproduced | U = 426, p = 0.514. Both means are within the SEM. |
| fig4f-percent-inward-rectification | reproduced | U = 464, p = 0.910. Both means are within the SEM. |
| fig4c-driven-by-male-minority | reproduced | Cell 58: the Figure 4D to 4F tests give p = 0.125, 0.514 and 0.910. All three readings pick the same 3 of 27 males. Without them, slopes give p = 0.58 and elevations p = 0.206. This rests on the claims file's assumed cut and on 27 neurons (B1). |
| fig5b-mepsc-frequency | reproduced | t = 0.767, p = 0.449. Both means are within the SEM. |
| fig5c-mepsc-amplitude | reproduced | t = -0.208, p = 0.837. Both means are within the SEM. |
| fig5d-mepsc-decay | reproduced | t = 0.072, p = 0.943. Both means are within the SEM. |
| no-bimodal-distribution | blocked (methods_underspecified) | The paper gives no test, decision rule or pooling choice, and the criterion supplies none. Cell 60 shows both readings. The dip test gives p < 0.05 in 2 of 38 by-sex tests (female half-width 0.016, female mEPSC decay 0.0497) and 0 of 19 pooled. |
| table1-no-spontaneous-firing | partially_reproduced | Cell 62: 0 spikes in 81 sweeps at 0 nA (48.6 s), but for only 27 of the 62 neurons the criterion names. The other 35 have only a rheobase, which is indirect evidence (B2). The criterion defines no partial outcome, so this is my judgement. |

**Archive check for the blocked claim.** Dryad's API lists one published version (220993) with three files: `Data.xlsx`, `README.docx` and `README.md`. The SHA-256 of `Data.xlsx` equals the one in the notebook. There are no traces. The block comes from the missing decision rule, not missing data. The 19 distributions can be described, and the notebook does that, but the claim cannot be decided.

## B. Problems

1. **[does not affect a conclusion]** Cells 57 and 58, reference analysis.
   - Cell 57 says the reference shows "that dropping any three males is not enough". Under the adopted reading (slopes), the output contradicts this: 84 of 165 sets of three males give p ≥ 0.05. The full-sample slope p is only 0.041, so losing significance there says little about these three males.
   - The specific evidence is in elevations. Only 9 of 165 sets reach p ≥ 0.05, and each contains at least two of the three high males.
   - The criterion is still met, but the text should be corrected and the conclusion should rest on elevations.

2. **[affects a conclusion]** Cell 62, table1-no-spontaneous-firing.
   - The direct evidence covers 16 of 35 females and 11 of 27 males.
   - Rheobase is a mean over series (cell 3), so a positive mean does not strictly exclude a spike at 0 nA in one series.
   - Calling this fully reproduced for all 62 neurons would overstate it.

3. **[does not affect a conclusion]** Cells 20, 34, 40 and 64, fragility of the absence claims.
   - Dropping one neuron brings p below 0.05 for resting potential (0.009), AHP peak (0.046) and capacitance (0.0497).
   - With one mean per animal, resting potential gives p = 0.017.
   - The criterion uses the neuron as the unit, so outcomes stand. This should be stated beside the overall claim.

4. **[does not affect a conclusion]** Cells 6 and 32, FI slope variant.
   - `own_row` corrects the firing rates but keeps the original start and end rows, although the correction can move the first current that evokes a spike.
   - In sheet 14d29033, series 3, the rate at 0.020 nA becomes 0 and the first spike moves to 0.025 nA. The recomputed 750 Hz/nA equals (15 - 0)/0.02, so it appears to start from a step with no spike.
   - The notebook never checks whether the filed slopes follow the paper's range rule. In that same series the filed 500 Hz/nA matches the 0.02 to 0.03 nA span, while the filed rate first repeats at 0.035 and 0.040 nA.
   - Slopes typed in as numbers are silently kept (`fillna`) and not counted.

5. **[does not affect a conclusion]** Cells 7 and 42, sag index.
   - The filed index divides by the steady-state potential, not by the deflection the paper defines. The paper's definition gives values about 3.4 times larger (median).
   - The notebook shows this and runs the variant on 27 neurons (p = 0.824). It cannot be tested for the other 35.

6. **[does not affect a conclusion]** Cells 5, 50, 52, 54 and 64, mEPSC per-animal variants.
   - Cell 5 shows the post-TTX/PTX columns are on the wrong rows. The "<20%" flag, which every mEPSC row passes, follows the shifted values (50 of 51) and not the named neuron (25 of 41). The mEPSC values are therefore probably shifted too.
   - The per-animal variants still group by the row's own date. Regrouping the frequencies in cell 5's table by matched neuron changes the animal for 34 of 36 values, and gives 7 male and 11 female animals with p = 0.43 (notebook: 7 and 10, p = 0.41).
   - No match crosses sex, so the main mEPSC tests are unaffected. The caveat is missing from those cells.

7. **[does not affect a conclusion]** Cell 56 and `ancova`, repeated measures.
   - All steps of a neuron are treated as independent. The criterion prescribes this, but the notebook does not warn about it.
   - In my synthetic data with no sex difference (11 and 16 neurons, 14 steps, between-neuron SD 80 MΩ), slopes gave p < 0.05 in 27% of runs and elevations in 54%.
   - The notebook's one-slope-per-neuron variant finds no difference (p = 0.137 and 0.444).

8. **[does not affect a conclusion]** Cell 12, mismatch filter. The threshold for U is 0.6, so the sag index mismatch (448 against the printed 448.5) is not listed. The heading implies the list is complete.

9. **[does not affect a conclusion]** Cell 12, Table 2. Most Table 1 statistics match the print, but the mEPSC ones do not (t = 0.77, 0.21 and 0.07 against 0.73, 0.10 and 0.24). The deposited mEPSC values therefore differ slightly from those analysed in the paper. The notebook prints this without saying so.

10. **[does not affect a conclusion]** Cell 11, temperature. 22 of 62 recordings (14 male, 8 female) fall outside 26 to 28 °C, while the paper says 27 ± 1 °C with no sex difference. The notebook does not test the sex difference.

11. **[does not affect a conclusion]** Cell 0, files. The notebook never mentions the two README files, so it is unclear whether column definitions or row notes in them were consulted.

**Checks that passed**
- The values in `PAPER` agree with the claims file for all 19 properties, and every quote in the claims file is in the paper text.
- `ancova` equals a hand-coded nested-model F.
- `compare` differs from the exact Mann-Whitney p by less than 0.003 in 200 synthetic draws at n = 27 and 35.
- The choice of test, two-tailed threshold, neuron as unit and exclusion of sheet 14d03017 (no summary row, no hyperpolarizing data) follow the criteria.
- There is no train/test split, so leakage does not apply. No chance level is stated.
- I found no misreading of the paper in the claims file. Its readings of Figure 4C and of the "minority" are assumptions, and it labels them so.

## C. What I could not check

- **Workbook parsing.** I did not have the workbook, so I could not confirm `COLUMNS`, `load_cells` or `load_tabs` directly. Agreement with the printed means, n and most statistics is strong indirect support. A print of the header row beside `COLUMNS`, with two raw rows, would settle it.
- **The paper's F of 11.6143.** It needs step tables for all 62 neurons, which the archive lacks. No added output would fix this.
- **FI slope range rule.** A table per neuron and series with the filed start and end currents, the first spiking current, the first repeated rate, and whether the slope is a formula or a typed number would let me check it.
- **Spontaneous firing in the 35 neurons without sheets.** No added output would settle this. The per-series rheobases are not in the archive.
- **ANCOVA sensitivity to single neurons.** Leave-one-neuron-out p values for both readings would show how much the slope p of 0.041 depends on one cell.
- **mEPSC ownership.** The per-neuron sheets might hold mEPSC values. Printing any that exist beside the summary rows would confirm or rule out the shift in B6.
- **README contents and the paper's figures.** I did not download the READMEs, and no figures were supplied. Printing the README text in the notebook would cover the first.
