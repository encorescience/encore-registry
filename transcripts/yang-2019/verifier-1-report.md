**A. Outcomes per claim** (33 claims in the claims file; the notebook tests 18. No attempt record was available to me, so counts come from the claims file and the notebook's code cells. Cell 0 still holds the author's outcome table, which I did not use.)

| Claim | My outcome | Reason |
|---|---|---|
| fig1ab-ach100-hp-dp | blocked (metadata_insufficient) | Nothing in the notebook ties files to this experiment. Not ruled out: see Section B, item 3. |
| fig1ab-firing-change | blocked (metadata_insufficient) | Depends on the claim above. |
| fig1-persistent-monophasic | blocked (metadata_insufficient) | No bath or puff analysis files were identified. Raw HEKA data was not read. |
| fig1cdg-atropine-block | blocked (metadata_insufficient) | No named voltage-clamp or ATRO analysis folder. Raw HEKA under `OG data` is unmapped. |
| fig1efh-m4-m1-block | blocked (metadata_insufficient) | Same as above, for the puff TRO/PIR experiments. |
| fig1ij-muscarinic-ec50 | reproduced | Reading (a): HP 6.17 ± 1.31 µM, DP 26.70 ± 5.33 µM, HP lower (cell 20). This is identical to the authors' stored fit. DP has 6 cells, not the paper's 8. |
| fig2-class-counts | blocked (data_missing) | Cell 15 finds no reconstruction files, and the file list I fetched agrees. |
| fig2b-cc-ct-morphology | blocked (data_missing) | Same as above. |
| supp2-cc-ct-intrinsic | blocked (metadata_insufficient) | `FoxP2 neurons…` holds per-cell `firing.pxp` and `pasprop.pxp` files that were never opened. Partly testable if class labels can be found (Section B, item 3). |
| supp3-foxp2 | blocked (metadata_insufficient) | The FoxP2 folder has per-cell `.jpg` images (4X, 10X, small, large) that were not examined. No M4 images are named. |
| fig2c-cc-hyperpolarized-30um | blocked (metadata_insufficient) | No class table. The FoxP2 folder's `continu_ACh` Igor files were not examined. |
| fig2c-ct-depolarized-30um | blocked (metadata_insufficient) | Same as above. |
| fig2d-response-vs-axon-span | blocked (data_missing) | No reconstructions. |
| fig3a-atropine-30um-no-effect | reproduced | Every reading gives P ≥ 0.05 (cell 22). With CC n = 4, no reading can reach P < 0.05 (smallest exact p 0.125 two-sided; normal approximation about 0.068), so the CC half cannot fail. |
| fig3b-ct-depolarized-1mm | reproduced | Summary file, 12 cells: +7.74 ± 3.02 mV, all positive, exact p = 0.00024 one-sided and 0.00049 two-sided (cell 24). Values match the traces for 8 of the 12 cells. The steady-state reading shows no change (+0.14 mV); the response peaks in washout. |
| fig3b-cc-no-response-1mm | reproduced | P ≥ 0.19 in every reading (cell 26). With n = 4 an exact test cannot reject, so this outcome is uninformative. |
| fig3c-nicotinic-ec50 | reproduced | Reading (a) 1.18 ± 0.25 mM, (c) 1.22 mM (cell 28). The ratio to the DP EC50 is 44, under two orders of magnitude, but the criterion tests only the EC50. |
| fig3d-dhbe-blocks-nicotinic | reproduced | 7 of 7 cells smaller with DHbE, exact one-sided p = 0.0078, matching the printed P (cell 30). |
| fig4b-cc-mepsc-frequency-down | reproduced | Means 2.82, 2.20 and 2.80 Hz. Both tests give exact one-sided p = 0.0078, with all 7 cells changing in the stated direction (cell 32). |
| fig4c-cc-mepsc-amplitude-unchanged | reproduced | Exact two-sided p = 0.8125 and 0.9375, identical to the paper (cell 33). |
| fig4e-ct-mepsc-frequency-up | reproduced | Means 0.95, 2.12 and 1.01 Hz. Both tests give exact one-sided p = 0.0078 (cell 34). |
| fig4f-ct-mepsc-amplitude-unchanged | not_reproduced (low confidence) | ACh against ACh+DHbE gives exact two-sided p = 0.0156 (cell 35). However, the p-values do not match the paper's (0.078 and 0.016 against the printed 0.4258 and 0.0781), and the file choice is unverified (Section B, item 1). |
| ct-mepsc-atropine-no-effect | blocked (data_missing) | No ATRO mEPSC file in `SPon analysis DHßE TRO` or elsewhere by name. The notebook's reason "other" should be data_missing. |
| supp4-cc-mepsc-dhbe | blocked as treated, but testable | The archive holds `SPon analysis DHßE TRO/Frequency CC (TRO DHßE).pxp`, plus `Amplitude.pxp` and `CC TRO Amplitude Cul.pxp`, none of them read (Section B, item 2). |
| fig5-cc-uepsp-amplitude-down | reproduced | Means within tolerance in readings R and W. One-sided p: CC-CC < 1e-6, CC-CT 0.031, CC-IN 0.020 (cell 39). |
| fig5-cc-ppr-up | reproduced (reading W only) | Workbook values with one-sided p of 0.0013, 0.031 and 0.0078, means within tolerance (cell 40). Only 17 of 20 CC-CC and 7 of 9 CC-IN pairs have a PPR. On PPRs recomputed from the sweeps, all three groups miss their bounds, and CC-IN falls. |
| fig5e-cc-cv-failure-up | partially_reproduced | Reading W: CC-CC CV (p = 0.0006) and CC-CC failure rate (p < 1e-5) rise. CC-IN failure rate (p = 0.055 one-sided) and CC-IN CV (p = 0.125) do not, so neither set holds completely (cell 41). |
| supp-table1-kinetics-unchanged | reproduced | Only CC-CC rise time gives p < 0.05 (0.0076), as Supplementary Table 1 marks it, against the text (cell 42). These are workbook values, not the criterion's definitions. CC-CT and CT-pre have n = 2 to 3 and cannot reject. |
| fig6-ct-uepsp-enhanced | partially_reproduced | Only 4 of 7 connections are in the data. Reading W: every connection moves in the stated direction and the means are within tolerance. Reading R: amplitude rises in only 3 of 4, and pooled tests cannot reach P < 0.05 two-sided at n = 4 (cell 43). |
| fig7ab-tropicamide-blocks-cc | reproduced (reading W, with assumptions) | 5 of 6 pairs. TRO is above ACh in 5 of 5, means are within tolerance, and the CV and failure tests give p = 0.81 and 0.63 (cell 44). Two pairs are ACh+PIR+TRO, and the workbook's TRO CV and failure columns are inferred. Reading R fails on the control CV (1.09 against 0.8 ± 0.2). |
| fig7b-tropicamide-ppr-below-control | reproduced (reading W, one-sided) | 1.34 to 1.08, lower in 5 of 5, one-sided p = 0.031, normal approximation 0.043 (cell 45). Reading R fails (4 of 5 lower, p = 0.094). |
| supp5-cc-ct-pair-pir-tro | reproduced | Pair 28112017 CD: control 0.362, ACh 0.117, PIR 0.192 (below the half-way mark of 0.240), PIR+TRO 0.324 mV (cell 46). |
| fig7c-dhbe-blocks-ct-enhancement | blocked (data_missing) | No DHbE or MLA paired-analysis file. Pair `BC 19122017` has `Ach PIR.pxp` (loaded but not reported) and `Ach PIR Mec.pxp`, so the PIR part has n = 1 at most. |

**B. Problems**

1. [affects a conclusion] Cell 6, `S["ct_amp"]`: CT mEPSC amplitudes are read from `CT DHßE.pxp`. The same folder holds `Amplitude CT (DH).pxp` and `Amplitude CT DHE.pxp`, which are not considered or ruled out. The order of waves 0, 1 and 2 (control, ACh, DHbE) is also never checked for the amplitude files. The resulting p-values contradict the paper's Fig. 4F legend (0.4258 and 0.0781), so the not_reproduced outcome for fig4f may come from the wrong file.
2. [affects a conclusion] supp4-cc-mepsc-dhbe is left untested although `Frequency CC (TRO DHßE).pxp` is in a folder the notebook already loads from.
3. [affects a conclusion] Cell 2 and cell 17 describe `FoxP2 neurons in S1 cortex layer 6` as raw HEKA data. It also holds 47 Igor `.pxp` files, the same format the notebook reads: per-cell `continu.pxp` and `continu_ACh` traces, `firing.pxp`, `pasprop.pxp`, plus `.xls` lab notebooks and images. These bear on supp2, supp3, fig2c and fig1ab and were not examined. The blocks for those claims, given as "other", are not justified in the notebook.
4. [affects a conclusion] Cells 44 and 45, reading W: the M4 sheet's CV, failure and PPR "washout" columns are taken to hold the ACh+TRO values without printing the sheet header. fig7ab and fig7b reproduce only under this reading.
5. [affects a conclusion] Cells 40 and 43: fig5-cc-ppr-up, fig6 and fig7b hold only on the workbook values. Recomputed PPRs disagree for low-amplitude connections, some recomputed PPRs are negative (−0.25, −0.014), and the max-in-window amplitude has a positive bias of about 0.02 mV. The notebook does not resolve which set is right.
6. [does not affect a conclusion] `epsp_measures`: CV is SD over mean with no guard for a mean near zero (−856 for BC 30072015 CD in ACh). This makes the reading-R CC-CC mean change in cell 41 negative.
7. [does not affect a conclusion] `wilcoxon_readings`: zeros are dropped, but `n` reports the count before dropping. For example, the fig3a CT summary shows n = 5 but tests 4. The normal approximation is two-sided only, while the claims file allows it as a directional reading.
8. [does not affect a conclusion] Cell 8: matching summary rows to traces lets two traces map to one summary row ("rows used 4 of 5", "3 of 4"), so it is a weak check.
9. [does not affect a conclusion] Absence claims at n of 4 or less (fig3a CC, fig3b-cc, kinetics in CC-CT and CT-pre) cannot reject under any reading. The notebook does not say this.
10. [does not affect a conclusion] Cell 0 still contains the author's outcome table and labels.

**C. What I could not check, and the output that would settle it**

- fig4f: print the contents and wave layout of `Amplitude CT (DH).pxp`, `Amplitude CT DHE.pxp` and `CT DHßE.pxp`, with the Wilcoxon p for each.
- fig7ab and fig7b: print the header rows of the workbook sheet `M4 RECEPTOR`.
- fig6 and fig7c: print sheet `CC-pre vs CT-pre`, which might list all 7 CT connections.
- fig3a/b and fig2c classes: print the class and condition columns of `nicotinic analysis.xls`, and an inventory of the FoxP2 folder's `.pxp` waves and `.xls` notebooks.
- supp4: print `Frequency CC (TRO DHßE).pxp`.
- Raw `OG data` folders, for fig1 and fig7c DHbE: whether a HEKA reader can open them, and what the per-cell `.xls` notebooks say about conditions. I did not download anything, so I cannot say whether these experiments are present.
