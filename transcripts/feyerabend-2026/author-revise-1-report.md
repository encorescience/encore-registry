I've worked through every point in the round-1 report and re-run the entry. The final run passes `tools/entry.py all` with 0 errors in 4.2 minutes, and its outputs match my development run. Outcomes are now 13 reproduced, 5 partially reproduced, 11 not reproduced and 10 blocked (before: 14, 8, 7, 10). Nothing is committed.

**What changed the outcomes.** The Source Data has two label sheets that disagree. The "Table 1" sheet holds the classifier's labels, which I used in round 1. The "Figure 4" sheet holds the labels of the paper's 450-cell cross-area analysis. The two give 16 cells different e-types. The "Figure 4" counts equal Supplementary Table 1 exactly, so I now use those labels for the cross-area claims, as an assumption. The "Table 1" labels and the paper's own 450 cells are run as variants. As a reference, the notebook also runs the same tests on the paper's own per-cell values.

**Outcome changes and why:**
- **etype-labels**: partially reproduced → reproduced (assumed). All six group counts are now within 10% (LPFC FSI is 20 against 22). This explains the verifier's 18-against-22 shortfall.
- **table1-fsi-rin-rheobase**: partially reproduced → reproduced (assumed). The verifier said not reproduced. The Rin test passes at corrected p = 0.047 and fails in the variants (0.061 and 0.10); the notes say so.
- **table1-exc-rin-rheobase**: reproduced → partially reproduced. The verifier had agreed with reproduced, but with the new labels the V1 rheobase median is 30 against 25 ± 2.5.
- **fig4b-exc-length-rin**: reproduced → partially reproduced. Tau is −0.614, significant but weaker than −0.715 ± 0.0715. The verifier had agreed with reproduced.
- **table1-other-area-differences**: not reproduced → partially reproduced. Four of seven comparisons hold, which meets the criterion's partial rule.
- **fig5d-burst-adaptation-correlation**: not reproduced → partially reproduced. With AdaIdx the V1 EXC rho is 0.616, inside tolerance.
- **Adopted the verifier's not reproduced** for fig4e-exc-surface-correlations, fig5f-residual-burst-correlation, both fig6b dendrite claims and fig3e-dendritic-type-by-prediction. fig3e now uses the classifier labels, and the notes say that only Western cells have a dendritic type in the files.

**Added or corrected:**
- **Unlinked rows:** the notebook prints the label-by-area counts of both sheets and the 8 unlinked rows; all 8 are among the paper's 450 cells.
- **Identifier check of the link:** 7 SWC tables name their source file, and the value link picks the same file for all 7.
- **Resting potential and tau:** both are computed under the Supplementary Table 2 definitions as variants. The paper's own per-cell values follow its MATFX code, not Supplementary Table 2. Its tau matches the Supplementary Table 2 definition for 0% of cells (2% within 2%), against 24% (68% within 2%) for the code's definition, so I kept the code's choices as assumptions. I re-ran the NFSI resting-potential and tau tests on the variants, and on the paper's own per-cell values as a reference.
- **Adaptation:** the paper's Figure 5 measure turns out to be 1 minus AdaRatB1BLast (all 51 named cells match). On that scale fig5b holds in full. The claims file's reading (a) is AdaRatB1BLast itself, so I asked a reader in `questions/feyerabend-2026.yaml`. fig5b stays not reproduced as tested on the claims file.
- **Morphology:** surface and capacitance are compared cell by cell with the Source Data. The Benjamini-Hochberg correction for fig4b now runs over the five Figure 4 correlations instead of the four readings. A variant with only the EXC-labelled reconstructions is added for fig6b.
- **Mixed model:** a variant with three amplifier levels (by model, not Patchmaster version) is added.
- **Text fixes:** I fixed the 458/456 text and noted that the layer selection removes only 18 cells.
- **Findings:** I updated findings 5, 6, 7, 9 and 10, and added two at the end. Finding 12 covers the two label sheets and finding 13 the tau and resting-potential definitions.

**Not done, and why:**
- **Soma-depth claims:** I kept these as blocked, `data_missing`, and recorded the verifier's `metadata_insufficient` view as a disagreement. The new cell shows the SWC coordinates are not referenced to the pia: minus the soma's y coordinate is within 10% of the paper's depth for only 2 of 18 cells. What's missing is the pia position, which is a measurement, not a description.
- **Five classifier claims:** I did not attempt them. The record has no "not attempted" outcome, so they stay as blocked, `other`. Their notes now say that nothing in the data blocks them.
- **Re-running the classifier for the link:** not done. The value-based link remains an assumption and is recorded as one.
