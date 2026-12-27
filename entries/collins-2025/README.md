# Collins et al. (2025) from Zenodo record 15583892

Tests the findings of [Collins et al. (2025)](https://doi.org/10.1016/j.neuropharm.2025.110541) on
[ZENODO:15583892](https://zenodo.org/records/15583892), a workbook with one value per mouse, brain region and
measure: 37 mice given saline (SAL), continued paroxetine (CON) or discontinued paroxetine (DIS), and 14 mice of an
elevated plus maze (EPM) control experiment. Of 34 claims, 26 are reproduced, 3 partially reproduced, 2 not
reproduced and 3 blocked.

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

| Claim | Outcome |
|---|---|
| fig1c-cfos-in-tph2-and-non-tph2-neurons | reproduced |
| table1-ddrn-cfos-increase | reproduced |
| fig1d-ddrn-cfos-tph2-increase | reproduced |
| table1-vdrn-cfos-increase | partially reproduced |
| fig1e-vdrn-cfos-tph2-increase | reproduced |
| fig1f-mrn-no-increase-over-saline | reproduced |
| fig1f-mrn-dis-above-con | reproduced |
| table1-mrn-cfos-reduced-by-continued-paroxetine | reproduced |
| table1-tph2-number-unchanged | reproduced |
| supptable3-ddrn-non-tph2-cfos | reproduced (on an assumption) |
| supptable3-vdrn-mrn-non-tph2-cfos-unchanged | reproduced |
| fig1de-day5-persists-dorsal-not-ventral | reproduced |
| fig2a-vglut3-tph2-mostly-ventral-drn | blocked: data missing |
| fig2b-triple-labelled-increase-day2 | reproduced |
| fig2b-vglut3-negative-increase | reproduced |
| fig2c-vglut3-tph2-decrease | reproduced (on an assumption) |
| fig4-vdg-increase-day2 | reproduced |
| fig4-ddg-no-effect | reproduced |
| table2-dca3-no-effect | reproduced |
| table2-vca3-no-effect | reproduced |
| fig4c-plc-reduced-by-continued-paroxetine | partially reproduced |
| fig4c-plc-no-increase-after-discontinuation | not reproduced |
| table2-acc-no-effect | reproduced |
| table2-ofc-no-effect | reproduced |
| table2-bla-no-effect | reproduced |
| table2-dlpag-no-effect | reproduced |
| table2-pvn-no-effect | reproduced |
| table2-vlpag-main-effect-without-pairwise-difference | partially reproduced |
| suppfig2abc-epm-no-effect-on-5ht-neurons | reproduced |
| suppfig2d-epm-increases-ddg | reproduced |
| suppfig2e-epm-increases-vdg | not reproduced |
| suppfig2fg-epm-no-effect-on-plc-bla | reproduced |
| supptable1-epm-anxiety-day2 | blocked: data missing |
| supptable1-epm-no-anxiety-day5 | blocked: data missing |

**How the analysis differs from the paper's.** The tests are the paper's, on per-mouse values in place of counts. The type of sums of squares, the ROUT settings and the Tukey
families are not in the paper; the readings of the claims file were used. Two outcomes rest on an assumption about which mice were left out (supptable3-ddrn-non-tph2-cfos and fig2c-vglut3-tph2-decrease). Under the outlier readings set before the analysis, fig2c-vglut3-tph2-decrease is not reproduced (p = 0.59), and supptable3-ddrn-non-tph2-cfos is reproduced under one and partially reproduced under the other. One outcome
(fig2b-vglut3-negative-increase) uses a column after putting its day 5 values back beside their own mice.

**What was found about the dataset.**

- Two columns hold their values in the order SAL, CON, DIS while the animals are in another order: c-Fos in VGLUT3-negative TPH2 neurons on day 5, and, judging by Table 2 alone, ACC on day 2. Most of their values stand beside the wrong mouse, many beside the wrong treatment.
- The dorsal DRN c-Fos column of day 2 does not match the other dorsal DRN columns mouse by mouse. The values appear to be shuffled within treatment groups.
- Four of the paper's analyses left out a mouse that the record does not mark (`d2_1`, `d2_3`, and `d2_5` twice).
- One PVN value, one ventrolateral PAG value and one ventral dentate gyrus value of the EPM experiment (`Suppl_9`, 91.3 against about 104 in Supplementary Fig. 2e) are not the ones behind the printed statistics.
- In the normalised block of the day 5 sheet, the dorsal DRN SAL mean leaves out the marked outlier for c-Fos and keeps it for the other three measures.
- Hippocampal values are labelled per mm2 but are mean counts, except vCA3 on day 5, which is on another scale.
- A column in each raphe block has the wrong label, and both day sheets use the same animal names for different mice.
- VGLUT3 data for the dorsal DRN and MRN, the EPM behaviour, and the counts behind the percentages are not in it.

**What was found about the paper.** The Tukey p-values printed for ventral DRN c-Fos could not be obtained. The sentence on the PLC does not fit its own p-value or the data. Two rows print 30 residual degrees of freedom where the F values need 29.
Some SEMs divide by n and others by n - 1. The printed t for the dorsal dentate gyrus has two digits exchanged. ROUT's Q and the excluded mice are not given.

**Checks made.** Group sizes, value ranges, the MD5 of the file, the arithmetic between the columns of each raphe region, the raw against the normalised block of each sheet, ROUT value by value, the printed Tukey p-values against each family, the scale
of the hippocampal values, which exclusions give the printed F values, and for Fig. 2c the test without each of the 37 mice in turn.

The attempt record is [`attempts/collins-2025-01.yaml`](../../attempts/collins-2025-01.yaml).

- `reproduce_collins_2025.ipynb`: the analysis. It takes under a minute.
- `cfos.py`: loading the workbook into tidy tables, the two-way ANOVA, the Tukey families and ROUT.
