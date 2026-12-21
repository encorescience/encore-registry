**Verifier report, round 1: Zemel et al. 2023 (doi:10.7554/elife.81992), Dryad 1zcrjdfvs v245933**

The claims file has 41 claims. I queried the Dryad API: version 245933 holds only `dryad_raw_data_jun_19_2023.xlsx` (509042 bytes) and `README.md` (9779 bytes), which matches the notebook's list in cell 16.

### A. Outcomes

| Claim | My outcome | Reason |
|---|---|---|
| fig1f-soma-area-similar | reproduced | t = 0.907, p = 0.386 (cell 20). The paper reports t = 0.91. |
| fig1g-sholl-aid-more-complex | reproduced | Interaction F(9,100) = 2.923, p = 0.0041. AId is above RA at 9 of 10 radii, and Tukey p < 0.05 at 40 and 60 µm (cell 22). |
| fig1h-spine-density | reproduced | 0.946 ± 0.073 vs 0.403 ± 0.046, both within tolerance. t = 6.291, p = 9e-5 (cell 24). |
| figs1c-shutu-segment-density | reproduced | Welch t = 7.495, p = 1.1e-10. The AId/RA ratio is 1.859, inside 1.5 to 2.5 (cell 26). |
| figs1d-spine-areas | partially_reproduced | p = 7.9e-40 and the AId median is lower (0.753 vs 1.210), but D = 0.249 is outside 0.19 ± 0.019 (cell 28). Read literally, the criterion gives not_reproduced. |
| figs1e-spine-density-profile | partially_reproduced | Both profiles are low near the soma, peak at 50 to 70 µm and then decline. Under the criterion's own rule (10 µm bins, any local maximum above half the main one) both cell types fail; they pass with 20 µm bins or a 10% prominence rule (cell 30). |
| supp1-shutu-surface-areas | blocked (data_missing) | The archive has no SWC files, reconstructions or per-cell area sheet (sheet list in cell 3, file list from the API). |
| cm-surface-area-similar | reproduced (Cm part only) | 11525 ± 2277 vs 7582 ± 1568 µm², both within tolerance. t = 1.326, p = 0.21 (cell 32). The ShuTu-total comparison is blocked, data_missing. |
| table1-passive-minor-differences | partially_reproduced | 5 of 6 tests are on the reported side and 11 of 12 means are within tolerance. AId 40 C Rin as deposited is 256.5 (p = 0.41) because two cells hold 10× their τ/Cm value. Replacing those two values gives t = 3.280 exactly (cell 34). Read literally, the criterion gives not_reproduced. |
| fig2dg-halfwidth | reproduced | All four means are within tolerance. U = 11, p = 2.43e-13; t = 11.331, p = 1.19e-10. Ratios are 2.16 and 2.04 (cell 36). |
| fig2eh-max-repolarization | reproduced | Means are within tolerance. U = 14, p = 3.1e-13; t = 2.504, p = 0.020. The 40 C percentage under reading (a) is 36.9% (cell 38). |
| fig2-max-depolarization | reproduced | 24 C: t = 4.988, p = 4e-6, reading (a) gives 27.5%, within 29 ± 2.9. 40 C: p = 0.647 (cell 40). |
| table1-shared-spike-properties | partially_reproduced | Threshold, amplitude and peak have p ≥ 0.05 at both temperatures. AHP has p = 0.0001 and 0.006, as the criterion anticipated (cell 42). |
| table1-spontaneous-rate | reproduced | 24 C p = 0.704. 40 C U = 14 (with 12 AId cells), p = 5.5e-4. Means are within tolerance (cell 44). |
| fig3bd-evoked-rate | reproduced | Interaction F = 24.76, p = 5.5e-22 and F = 8.69, p = 3.5e-7. AId is below RA at every level above 0 pA, and Tukey is significant at 100 to 500 pA (cell 46). |
| fig3-instantaneous-steady-state | blocked (data_missing) | The sheets hold spike counts per step only, with no spike times or traces (cell 16). |
| fig3-temperature-raises-rate | reproduced | 40 C mean is above 24 C at every level in both regions (cell 49). |
| fig4c-tea-halfwidth | reproduced | t = 4.184, p = 0.0024. All values are within tolerance; reading (a) gives 76.8% and 36.4% (cell 53). |
| fig4d-tea-repolarization | reproduced | t = −3.782, p = 0.0043. Values are within tolerance; 48.5% and 24.4% (cell 55). |
| fig4g-4ap-halfwidth | reproduced | With 8 RA cells, t = 2.759 exactly and p = 0.017. Means are within tolerance and reading (a) gives 93.0%. All 7-cell variants also give p < 0.05 (cell 57). |
| fig4h-4ap-repolarization | reproduced | Ratios recomputed from the supplement sheets (8 RA cells) give t = −2.499 exactly and p = 0.028. Values are within tolerance; 35.1% and 8.1% (cell 59). |
| figs4-1-paired-broadening | reproduced | All 8 paired t statistics match the printed ones. All half-width tests have p < 0.05 with broadening (cell 61). |
| figs4-2-other-blockers-no-effect | reproduced | 12 of 12 tests have p ≥ 0.05 (cell 63). |
| fig5a-tea-evoked-rapn | reproduced (spike counts only) | RA interaction p_GG = 0.0006, AId p_GG = 0.728, RA change −35.0 ± 4.1% (cells 65, 69). The instantaneous and steady-state parts are blocked, data_missing. |
| fig5c-4ap-evoked-rapn | reproduced (spike counts only) | RA p_GG = 8.0e-5, AId p_GG = 0.265, RA change −36.8% (cell 71). The instantaneous and steady-state parts are blocked. |
| figs5-1-tea-washout | reproduced | TEA: p_GG = 0.0003 and 0.031, recovery under reading (a) 82.4% and 98.5%. 4-AP at 12 min: p = 0.43 and 0.24 (cell 73). The 4-AP part is fragile (see B7). |
| figs5-2-other-blockers-evoked | partially_reproduced | Part (1) holds: all six ANOVAs are on the reported side. Part (2) fails under the main reading (a): the iberiotoxin RA change is +705% because one cell went up 4250%. It passes under reading (b) at 16.0% (cell 75). |
| fig6b-high-threshold-ik | reproduced | Interaction F(1,20) = 27.62, p = 3.8e-5. Tukey p < 0.0001 at 0 mV and 0.975 at −30 mV. All four means are within tolerance (cell 77). |
| fig6c-faster-a-type-peak | reproduced | 4.65 vs 6.20 ms. t = −2.951, p = 0.0145 (cell 79). |
| fig6ef-tea-reduces-ik-more-in-rapn | reproduced | A-type: 55.7 vs 22.0%, t = −5.062, p = 0.0005. I200ms: 41.3 vs 22.2% (cell 81). |
| figs6-1-inactivation-similar | reproduced | t = −0.084, p = 0.935 as deposited, and p = 0.994 on the reciprocals (cell 83). |
| fig6hij-tea-sensitive-current | reproduced | t = 7.528 and 4.028 (p < 0.01). Time to peak t = −2.118 with RA earlier. All means are within tolerance (cell 85). |
| fig7-kcnc1-higher-in-ra | blocked (data_missing / metadata_insufficient) | There is one pooled value per gene and no per-bird rows or N (cell 87), so neither the paired test nor "every bird" can be applied. The pooled ratios point the claimed way (OD 5.08, cells 3.0). |
| fig7-kcnc2-4-not-differential | blocked (data_missing) | Same reason as above. |
| fig7-other-tea-sensitive-similar | blocked (data_missing) | Same reason as above. The pooled KCNQ2 cell ratio is 0.48. |
| genomics-kcnc3-in-zebra-finch | reproduced (identity and orthology only) | Local identity is 67.1 to 69.6%, within 68.32 ± 6.83. The reciprocal best hit is KCNC3 (cell 92). Chromosome 37, synteny and the missing N-terminal domain were not judged. |
| genomics-kv31-conserved | reproduced | 96.41% for the 585-aa isoform, within 96.5 ± 3.5 (cell 94). |
| genomics-kcnc1l-paralog | blocked (other) | The notebook gives "not runnable", which is not an allowed reason. Part of it could be tested (see B9). |
| fig8a-aut5-rapn-spike | reproduced (without the depolarization test) | RA half-width t = −2.838, p = 0.030, −6.5%. RA repolarization t = 3.095, p = 0.021, +12.1%. AId p = 0.19 and 0.18 (cell 96). The depolarization rate is not deposited (Fig.8A has 4 columns). |
| fig8-aut5-waveform-shifts | blocked (data_missing) | Fig.8A/8C hold half-width and repolarization only, and Table1 holds no AUT5 data. |
| fig8bd-aut5-evoked | reproduced (spike counts only) | RA interaction F = 32.4, p = 3.1e-11. AId p = 0.175. RA +25.7 ± 6.1% (cell 98). The steady-state and instantaneous parts are blocked. |

### B. Problems

1. [does not affect a conclusion] `local_maxima` counts the left edge of a plateau as a local maximum: `[0,1,1,2,0]` returns `[1, 3]`, which I confirmed on synthetic input. This may be why the RA 50 µm "second maximum" in cell 30 appears next to the 60 to 70 µm peak. The AId 90 µm bump is real, so the reading-(1)/(2) result for figs1e does not change.
2. [affects a conclusion] Cell 30, figs1e: the outcome depends on the binning and peak-definition reading (two pass, two fail). The criterion's own 10 µm rule fails. The notebook ran every reading, which is correct, but the claim cannot be judged reproduced on its stated rule.
3. [affects a conclusion] Cell 34, table1-passive: the pass rests on a variant that changes two deposited values. That variant is well supported: the stored Rin is 10× τ/Cm for those two cells, and the corrected data give t = 3.280 exactly. Still, the data as deposited fail the 40 C Rin part.
4. [affects a conclusion] Cell 75, figs5-2: part (2) depends on open detail B. Reading (a) is inflated by one RA cell with a +4250% change (a near-zero count before the drug). This is the main reason the outcome is partial.
5. [does not affect a conclusion] Cell 28, figs1d: the paper's D = 0.19 and p = 7.8e-16 do not agree with each other at n = 1194/1824. The notebook shows p = 7.8e-16 implies D ≈ 0.157. The paper probably used a different subset, so the D tolerance cannot be met by the deposit.
6. [does not affect a conclusion] Cell 26: Student's t reproduces the paper exactly (t = 7.755, p = 3.76e-12), so the Figure 1–supplement 1C legend's "Welch's" is a mislabel that the claims file carried over.
7. [does not affect a conclusion, but fragile] Cell 73, 4-AP washout: the criterion's 12-min reading has only 2 complete cells. With each cell's last washout, the spikes/s test gives p = 0.028, and at 3 or 6 min p < 0.01. Those values mostly reflect the persisting drug effect, not recovery. The paper gives no N for panels E and F.
8. [does not affect a conclusion] Paper-side discrepancies that the notebook printed without comment:
   - Cell 63: XE991 AId paired t is 1.816 and 1.436 against the printed 0.14 and 0.144.
   - Cell 98: F(5,30) = 32.40 gives p = 3.1e-11, but the paper prints 3.1e-12.
   - Cell 71: the 4-AP RA ±10.9% matches the SD (3.9 × √8 ≈ 11.0), not the SEM.
   - Cells 65 and 69: TEA and 4-AP have significant drug main effects in AId (p = 0.0012 and 0.016) although the paper says there is "no significant effect". The criterion judges only the interaction.
9. [affects a conclusion: blocked status] Cell 95, genomics-kcnc1l-paralog: "not runnable" is not an allowed reason. Part of the claim could be tested: the legend names the NCBI loci (LOC103535180, LOC101916395, LOC115612452). These could be fetched and aligned against KCNC1, and the zebra finch protein set checked for a reciprocal-best counterpart. The synteny and gap inspection is out of reach.
10. [does not affect a conclusion] Docstring of `two_way_anova`: it says "design is balanced", which is false for Figure 3 (39/36 and 13/12 cells). Type II and Type III agree on the interaction term that is judged, and the F values match the paper exactly.
11. [does not affect a conclusion] `align_identity`: Biopython's open score of −11 is one point cheaper than BLAST's 11+1 gap existence. I re-ran it at −12 and the identities were unchanged (67.11, 69.60, 96.41).
12. [does not affect a conclusion] Cells 3, 16 and 89: hard-coded expected values all trace to the claims file, and every tested number is computed from the workbook or NCBI. The Fig.4H sheet duplicates Fig.4D (cell 11); replacing it with ratios from the supplement sheets is justified, since it gives the paper's t exactly.

### C. What I could not check

- **Fig.1G extra columns.** The sheet has 26 filled columns but only 20 are labelled and used. Cell 13 shows numbers in columns 64 to 69. Printing the full header and contents of the unlabelled columns would show whether the Sholl data extend past 200 µm or hold something else.
- **Fig.6B column order.** The −30 mV / 0 mV order is inferred from the means. Printing the second header row would confirm it.
- **README sheet descriptions.** I did not download the README. Printing its text for Fig6-SuppFig.1B, Fig.7B/7C and Fig1-SuppFig.1E in the notebook would settle the direction of the inactivation ratio, whether the Figure 7 values are from one bird or pooled, and whether there is a branch identifier.
- **Mann-Whitney p method.** The tests used scipy's asymptotic p (40 C rate p = 5.5e-4 against the paper's 2e-4). An exact-p output would show whether Prism used the exact test. It does not change any outcome.
- **figs1e branch split.** `split_branches` finds 59 and 53 runs against the 96 and 95 branches in the legend. The profile pools points, so the split is unused, but a per-branch-averaged profile would show whether point-pooling changes the shape.
