I wrote `claims/collins-2025.yaml` with 34 claims. The checker reports 0 problems.

**Text read**
- I read the Europe PMC full text (PMC7618679), including the Methods, legends and Tables 1 and 2. I also read the supplement: Supplementary Tables 1 to 3 and the legends of Supplementary Figures 1 and 2. I viewed Supplementary Figure 2 as an image.
- The paper links no code. Of the dataset, I read only its title and archive description.

**Counts**

| | Claims |
|---|---|
| Total | 34 |
| With a quote | 34 |
| With statistics | 29 |
| With a criterion | 34 |
| With expected values | 6 |

Expected values use the printed SEM as tolerance. For claims of absence, the criterion lists any printed group means, but the test alone decides the outcome.

**Details the paper leaves open, and the readings named**
- **Outliers (ROUT):** the paper gives neither the Q value nor what the test was run on, and it doesn't identify the mice removed.
  - One reading uses the dataset's own values and marked exclusions, when they give the printed degrees of freedom.
  - The other runs ROUT per group at Q = 1%, which [GraphPad's guide](https://www.graphpad.com/guides/prism/latest/statistics/stat_how_to_removing_outliers.htm) recommends.
- **Tukey comparisons:** treatment means over both days, the three comparisons within one day, or all six cells.
- **Averaging over sections:** the mean of the section proportions, or the proportion of the summed counts.
- **c-Fos in VGLUT3-negative TPH2 neurons:** the denominator is either VGLUT3-negative TPH2 neurons or all TPH2 neurons.
- **Persistence to day five:** no test is printed. The comparison group is either saline or continued paroxetine.
- **"Majority" of VGLUT3/TPH2 neurons in ventral DRN:** the share of all double-labelled neurons, or the proportion of TPH2 neurons compared across regions.
- **Standard choices, stated as such:**
  - Sums of squares are type III, following [GraphPad's documentation](https://www.graphpad.com/guides/prism/latest/statistics/how_prism_computes_two-way_anova.htm), with type II as a variant. I found no page specific to Prism 9.
  - The t-tests are two-sided with equal variances.

**Inconsistencies in the paper, noted in the file**
- **Prelimbic cortex:** the text says discontinuation did not differ from continued paroxetine, yet prints p = 0.0445 for that comparison. I judged the claim on the words.
- **EPM exposure, dorsal dentate gyrus:** t(12) = 2.448 gives p = 0.031 two-sided, not the printed 0.0148.
- **Other p-values:** two smaller mismatches between a printed p and its F are listed in the opening comment.
- **Figure 2B:** the legend's group sizes disagree with the printed degrees of freedom.
- **Figure 4:** the panel letters for dorsal and ventral dentate gyrus are swapped between text and legend.

**Missing from what was supplied**
- There was no PDF and no image of the main figures. The significance marks in Figures 1, 2 and 4, and group means shown only there, could not be read. The day-specific criteria for Figures 2B and 4 therefore rest on the text.
- The EPM behaviour in Supplementary Table 1 was first presented in Collins et al. (2024), and the paper names no deposit for it. The two behaviour claims may not be testable on this dataset.
