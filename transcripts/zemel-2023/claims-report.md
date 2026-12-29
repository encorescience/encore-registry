I've written `claims/zemel-2023.yaml`. It passes the schema and every quote is found word for word. The checker still flags two p-values, which I confirmed by reading: 4.0 × 10⁻⁶ (Table 1 legend) and 6.0 × 10⁻⁴ (Figure 5A legend). Its number matcher doesn't recognise the trailing zero in "4.0" and "6.0".

**Text read:** the version of record of the eLife paper, open access JATS text from Europe PMC (PMC10241522). It covers the main text, Methods, Table 1, every figure legend including the figure supplements, and Supplementary file 1 (the per-neuron ShuTu morphology table, as text appended to the paper). No PDF was supplied, so no number comes from a figure. The paper links no code: the analysis was done in custom IGOR Pro routines and Prism 4.0, neither published. Nothing the results rest on is missing.

**Counts:**
- 40 claims, all with quotes.
- 3 are comparative-genomics claims marked as data held elsewhere (NCBI RefSeq).
- 22 claims carry statistics, 48 p-values in all.
- All 40 have a criterion.
- 6 are claims of absence, judged on the paper's own test.

**Details the paper leaves open, and the readings named:**
- **Spike averaging:** how many spontaneous APs are averaged, and over what window, isn't given. The standard choice is all APs, aligned on the peak; it matters only if the deposit lacks per-cell values.
- **Percent changes:** (a) the mean of each cell's percent change, or (b) the change of the group means. Several printed values fit (a) only, so (a) is the main reading.
- **Which ANOVA term:** the legends don't name it. Degrees of freedom identify it where they can: the region by current interaction for Figures 3, 5 and 8, Geisser-Greenhouse corrected where the degrees of freedom are fractional. Readings are named where they can't:
  - Figure 1G: interaction or radius effect.
  - Figure 6B: interaction or region effect.
- **Current steps:** six levels are implied by the degrees of freedom; the reading is 0 to +500 pA in 100 pA steps.
- **Sholl radii:** 10 radii are implied by the degrees of freedom; the reading is 20 µm steps to 200 µm.
- **Specific membrane capacitance:** 1 µF/cm² is assumed. It reproduces the reported surface areas. The shrinkage adjustment is read as dividing the ShuTu totals by 0.8, which gives exactly the printed 8207.5 and 9031.9 µm².
- **Table 1 tests:** each row uses the test the table reports for it; the normality and variance tests behind that choice aren't named.
- **Group sizes that differ:** 7 or 8 RAPNs for 4-AP, and 11 or 12 AId neurons at 40 °C. Both are run.
- **Washout "% recovery":** the share of the drug effect reversed, or washout over baseline.
- **In situ hybridization:** no test and no number of birds are reported. The readings are a paired t-test across birds, or the RA/AId ratio above 1 in every bird.
- **"Little to no" effect of the other blockers on evoked firing:** the paper's own tests are significant for DTX in RAPNs and XE991 in both cell types. The reading compares effect sizes with those of TEA and 4-AP.
- **The "76% larger" repolarization rate:** no reading of the reported means gives it (they give 64.5% or 182%). It is judged with a fallback to the means and tests.
- **Internal inconsistencies in the paper:**
  - Table 1 reports significant AHP differences (p = 0.0001 and 0.006), but the text calls the AHP "similar", so that part of that claim is expected to fail.
  - Supplementary file 1 gives an AId spine-area mean of 950.5 µm², not the 937 in the Results.
  - Two "trend" t-tests sit near p = 0.05 (Figure 6F, Figure 6H); they are reported but not required to be significant.

**Missing from the paper:** p-values that the legends say "are included in the graphs" (Figures 1F and 1H, 4, 6C, 6E, 6F, 6H to 6J, 8A and 8C, and the supplements) can't be read from the text, so those claims carry only the printed t statistics. The in situ values in Figure 7B and 7C are shown only in the figure, so those claims have no expected numbers.
