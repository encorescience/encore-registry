I wrote `claims/cano-astorga-2023.yaml` with 28 claims. The quote checker and schema check report 0 problems. Nothing was committed.

**Text read**
- I read the full text from PubMed Central (PMC10472499), including Methods and legends.
- I also read Supplementary Tables 1 to 6, all supplementary figure legends, and the pages of Supplementary Figures 2, 3 and 5.
- The paper links no analysis code.

**Counts**

| | Claims |
|---|---|
| Total | 28 |
| With a quote | 27 (one is `inferred`, from Table 1) |
| With statistics | 16 |
| With a criterion | 28 |
| With expected values | 19 |
| `with_inputs` | 13 |

The `with_inputs` claims need BA21. Its AB2 and AB3 stacks come from Cano-Astorga et al. (2021), and the archive title covers only areas 24 and 38. Each of these claims says what to do if the BA21 recordings are unavailable, except the cell-body volume claim. That claim needs point counts from the semithin sections.

**Details the paper leaves open, with the readings named**
- **Density and its ANOVA:** the unit is either case means or stacks.
- **Nearest-neighbour distance:**
  - The unit is stacks, pooled synapses or case means. The printed case means give p of about 0.11, so they are not what gave the reported P < 0.01.
  - Which centroids are compared is also open.
- **Spatial randomness:** the paper does not say which centroids enter, what counts as leaving the envelope, or which edge correction was used.
- **Log-normal fit:** the fitting method, rival distributions and measure of fit are not given, so the outcome will rest on an assumption.
- **Chi-square tests:** it is unclear whether some were run over all four regions or pair by pair. The table layout for volume fraction is also not described.
- **Shape and target tests:** the comparison groups are open, as is whether a P value belongs to the overall test or to each pair.
- **Spines and per-case shares:** the denominator for single-synapse spines is open, and so is which synapses the per-case macular shares cover.

**Where the paper disagrees with itself** (listed in the opening comment)
- Complex-shaped synapses in BA21 are 33.0% in the text but 23.0% from the table's counts. Both are kept as readings.
- It gives 37 stacks in the Methods and 34 in the Results.
- dBA38 density is 0.76 in Table 1 and 0.79 in the Discussion.
- Two per-case densities do not match their own counts.
- The shrinkage factor applied to distances is not the one stated in the Methods for three regions.
- The significance levels for synapse size by target differ between the text and the supplement.

**Missing**
- **Figure 9 counts:** they are printed only inside the main figure image, which was not supplied, and my downloads were refused or timed out. The claim that BA24 has more spines with several asymmetric synapses therefore has no expected value.
- **Fixation-artifact correction:** the value for each stack is not printed, which may affect the densities.

**Seen of the dataset:** besides its title and description, my lookup also printed the first entries of its file list. I opened no data, and the opening comment says this.
