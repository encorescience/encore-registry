The attempt on collins-2025 is finished: of 34 claims, 26 are reproduced, 3 partially reproduced, 2 not reproduced and 3 blocked. The entry passes its checks, runs from a clean environment, and the handover package is built. I did not verify my own work, and nothing is committed.

Written files:
- `entries/collins-2025/`
- `attempts/collins-2025-01.yaml`

## 1. Outcomes

| Claim | Outcome |
|---|---|
| fig1c-cfos-in-tph2-and-non-tph2-neurons | reproduced |
| table1-ddrn-cfos-increase | reproduced |
| fig1d-ddrn-cfos-tph2-increase | reproduced |
| table1-vdrn-cfos-increase | partially reproduced: discontinuation (DIS) against saline (SAL) has p = 0.204 |
| fig1e-vdrn-cfos-tph2-increase | reproduced |
| fig1f-mrn-no-increase-over-saline | reproduced |
| fig1f-mrn-dis-above-con | reproduced |
| table1-mrn-cfos-reduced-by-continued-paroxetine | reproduced |
| table1-tph2-number-unchanged | reproduced |
| supptable3-ddrn-non-tph2-cfos | reproduced, on an assumption |
| supptable3-vdrn-mrn-non-tph2-cfos-unchanged | reproduced |
| fig1de-day5-persists-dorsal-not-ventral | reproduced |
| fig2a-vglut3-tph2-mostly-ventral-drn | blocked: data missing |
| fig2b-triple-labelled-increase-day2 | reproduced |
| fig2b-vglut3-negative-increase | reproduced, after a data column was put back in order |
| fig2c-vglut3-tph2-decrease | reproduced, on an assumption |
| fig4-vdg-increase-day2 | reproduced |
| fig4-ddg-no-effect | reproduced |
| table2-dca3-no-effect | reproduced |
| table2-vca3-no-effect | reproduced |
| fig4c-plc-reduced-by-continued-paroxetine | partially reproduced: continued paroxetine (CON) against SAL has p = 0.153 |
| fig4c-plc-no-increase-after-discontinuation | not reproduced: CON against DIS has p = 0.039 |
| table2-acc-no-effect | reproduced |
| table2-ofc-no-effect | reproduced |
| table2-bla-no-effect | reproduced |
| table2-dlpag-no-effect | reproduced |
| table2-pvn-no-effect | reproduced |
| table2-vlpag-main-effect-without-pairwise-difference | partially reproduced: CON against DIS has p = 0.0465 |
| suppfig2abc-epm-no-effect-on-5ht-neurons | reproduced |
| suppfig2d-epm-increases-ddg | reproduced |
| suppfig2e-epm-increases-vdg | not reproduced: p = 0.058, printed 0.0405 |
| suppfig2fg-epm-no-effect-on-plc-bla | reproduced |
| supptable1-epm-anxiety-day2 | blocked: data missing |
| supptable1-epm-no-anxiety-day5 | blocked: data missing |

## 2. The dataset, assumptions and questions

**Problems rated critical**
- **Ventral DRN, day 5:** the VGLUT3-negative c-Fos column is sorted by treatment while the animals are not, so 16 of 18 values sit beside the wrong mouse. Put back in order, it gives the paper's F values exactly. As deposited, that claim would be only partially reproduced.
- **ACC, day 2:** this column appears to have the same fault. The evidence is an exact match with Table 2 once it is re-sorted; nothing else in the file can confirm it.
- **Dorsal DRN c-Fos, day 2:** the values appear shuffled between mice within each treatment. Group statistics are unaffected.

**Problems rated major**
- Three mice the paper left out of some analyses are not marked in the file.
- One PVN cell, one ventrolateral PAG cell and the EPM ventral dentate gyrus values do not give the printed statistics.
- Hippocampal values labelled per mm2 appear to be mean counts, and day 5 vCA3 is on a different scale.
- There are no cell counts, no EPM behaviour, and no VGLUT3 data outside the ventral DRN.

Two minor findings cover duplicate column labels and animal names reused across days.

**Assumptions**
- **supptable3-ddrn:** both the mouse marked in the file and DD2_5, which ROUT flags at Q = 1%, were left out.
- **fig2c:** the one mouse left out was DD2_3. This outcome depends entirely on that mouse; with all 37 mice there is no effect (p = 0.59).

**Questions for the paper's authors**
- Which mice were left out of each analysis, and at what ROUT Q?
- Which comparisons give the printed Tukey p-values for ventral DRN c-Fos (0.0382 and 0.0017)?
- Is the printed residual df of 30 for two dorsal DRN rows a slip for 29?

I asked a reader no questions.

## 3. Where the protocol was unclear

1. **Data in the wrong rows.** It says to trust the data over the description, but not whether to test a misfiled column as deposited or repaired. I used the repaired column where other columns prove the order (VGLUT3-negative), and the deposited one for ACC, and showed both.
2. **Exclusions the dataset marks.** It does not say which reading wins when the marked exclusion and ROUT disagree on a claim that is not one of absence. I let the authors' own mark decide.
3. **No listed outlier reading fits.** For fig2c, neither reading in the claims file gives the printed df. I used step 1.6 with the Fig. 2 legend and recorded an assumption.
4. **Severity of the within-treatment shuffle.** The table does not cover data under the wrong subject when group results are unchanged. I rated it critical, following the "wrong subject" example.
5. **Using the printed statistics as evidence.** It does not say whether matching them may guide a choice of exclusions. I did use them, and said so in the record.
6. **Target list.** The prompt's target list is `targets/zenodo.json`; the protocol does not name it. The archive notes do.

## 4. Runtime and failures

The notebook runs in 13 seconds, and the work took about 12 minutes from first command to handover. No analysis failed. My first draft had a few wrong p-values in the text; I corrected them against the executed outputs before the final run.
