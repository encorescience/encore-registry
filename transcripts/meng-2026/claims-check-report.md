**`claims/meng-2026.yaml` is ready for an attempt (`ready: true`), with four open points listed below.**

**Checker:** `claims/meng-2026.yaml: 76 claims, 76 quotes, 88 statistical values, 37 problems`
- There are no schema or quote problems. All 37 are "VALUE NOT FOUND (confirm by reading)".
- I confirmed those values in Tables S1 to S7 and the supplementary figures.
- The checker cannot really test p-values below about 1e-12, because it reduces them to "0." and always finds a match. I read those in the tables too.

I also read the paper's code at the cited commit. The display equations are missing from the text file, so I took them from the open-access XML of the same version on Europe PMC.

**Changes**
- **`fig3c-multigene-models-four-subtypes`, `figs7a-multigene-models-pv-sst`:** the SK term was listed as open. The Methods equation settles it: CPM is summed before the log.
- **`fig3d-all-families-contribute`:** I wrote out the paper's adjusted partial R2 formula, which inverts the usual one. The usual form gives 0.023 for the LVA family, against 0.074 in Table S2. `figs7-cacna1h-only-lva-gene` now points to it.
- **Five model claims (Figure 7, Figure S12):**
  - The file said the current steps to 2 uA/cm2. The notebook adds the step to the holding current, for a total of 1.
  - The file also misdescribed the notebook's dAdap fit, which uses one exponential.
- **`fig1b-hw-dadap-classifier`:** I removed a reading of the cells that Figure S1B rules out (252 PV and 1165 SST cells). I also corrected the reason given for the tolerance.
- **`figs1a-marker-gene-agreement`:** the threshold readings are now named, and the missing reason for the tolerance is given.
- **`figs1b-no-laminar-difference`:** I added the printed accuracies for each layer (88.56% and 96.26%) and a partial outcome.
- **`fig5g-m1-dadap-genes`, `figs9b-m1-hw-genes`:** the quotes now cover Cacna1e.
- **`figs10bc-bk-genes-not-negative`:** it now says how to treat a gene with no expression in any pyramidal type.
- **`figs7-sk-coefficient-negative`:** I fixed a wrong pointer to the p-values.
- **`fig3-hva-genes-higher-in-sst` (new claim):** Cacna1b, Cacna1c and Cacna1e are higher in SST cells. This supports the paper's hypothesis H1 and had no claim.
- **Header:** I added the M1 code's rule that skips sweeps with dAdap of -0.2 or less.

**Open**
- **Layer claim:** the paper names no test for "no significant difference" between layers. Under the chi-squared test the file uses, its own printed accuracies differ at p near 3e-5.
- **Model current:** the Methods do not say whether 2 uA/cm2 is the step or the total. The file follows the notebook, whose printed results match the Figure 7G and 7H legends.
- **Figure 6A:** its p-value is not recorded, because the main figures were not available as images.
- **Paper inconsistencies:** those listed in the header (Figures 2I, S4D, S4E, S9E, S9G and 6B, and Table S1) cannot be settled from the paper.

Nothing was committed or pushed.
