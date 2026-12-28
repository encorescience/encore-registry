I wrote `claims/koloski-2024.yaml` with 32 claims. The quote and schema checker reports 0 problems, and I have not committed anything. **The paper's supplement was not supplied.** I went ahead without it; the first section says why, so you can overrule that.

## Text read
- **Paper:** the version of record (PMC11390840), including the Methods, legends and Tables 1 and 2. There was no PDF, so I saw no figures.
- **Missing supplement:** one DOCX with Fig. S1 (electrode sites), Tables S1 and S2 (full statistics) and Table S3 (stimulation settings per rat). The main text gives the numbers behind every finding claimed, and earlier files such as `bressan-2026` proceeded the same way.
- **Code:** `https://github.com/mfrancoeur648/delay-discounting-with-LFP`, commit `23d24b8d`. It lacks the epoching and artifact step, the SPSS models, the computational model and the stimulation analysis.

## Counts

| Quotes | Inferred | With statistics | With expected values | With criteria |
|---|---|---|---|---|
| 31 | 1 (pair count from Table 2) | 16 | 9 | 32 |

## Details the paper leaves open

| Detail | Readings named |
|---|---|
| Forced-choice trials | all 6 excluded, or the code's rule (starts at the 5th trial) |
| Mean choice percentages | over sessions, or over subjects |
| Gamma bands | Results and Methods give different limits |
| Bonferroni family | within each band or delay, or across them |
| Random effects, power model 1 | with or without a subject intercept |
| Connectivity regression | without the 2 s delay (code), or all six delays |
| Table 2 p-values | corrected, or uncorrected |
| Discounting model | sessions used; AIC summed or averaged over subjects |
| Parameter recovery | fitted values, or values drawn over their range |
| Beta against subjective value | per session, or per subject and delay; random slope or not |
| Fig. 5C significance | the slope, or the marginal mean |
| Subjective value against delay models | REML or maximum likelihood; which R² |
| Stimulation interaction | which sphericity correction |

- **Settled from the code:** the z-score period, the wPLI estimator and the channel numbers.
- **Set by me:** thresholds for partial reproduction and for words like "several". The header says so.

## Points for the checker
- **Beta comparison (Fig. 2B):** the printed t(34) = 2.14 does not fit p = 0.006, but the difference of 5.19 ± 1.78 does.
- **Code label:** `rewLExtraction_DD_v3.m` appears to swap the small and large trial labels. The claims follow the paper's definition.
- **Stimulation data:** the dandiset description doesn't mention the stimulation rats, so the three Figure 6 claims may not be testable there.
