I wrote `claims/cano-astorga-2021.yaml` with 32 claims. The checker reports 0 problems: the file fits the schema, and every quote and printed P value was found in the text. Nothing is committed.

## Text read
- **Main text:** the PubMed Central version (PMC8408440), including Methods, figure legends and Tables 1 to 8.
- **Supplement:** all 11 pages of the PDF (Supplementary Tables 1 to 4, Supplementary Figures 1 to 6). The PDF had no text version, so I extracted it with PyMuPDF installed in the temporary folder.
- **Code:** the paper links no analysis code. It names only EspINA, Prism 8 and Spatstat.
- **Not looked at:** the dataset's data or files. While looking up its archive description, I did see part of its file listing (names and sizes).

## Claims

| | Number |
|---|---|
| With a quote | 26 |
| Marked `inferred` (values from supplementary tables) | 6 |
| With statistics | 13 |
| With a criterion | 30 |
| With expected values | 26 |

The two claims without a criterion are settled by their expected values. The EBRAINS description names only 5 of the 8 cases and 9 of the 22 stacks, so six claims give values case by case.

## Details the paper leaves open
- **Case values:** mean over stacks, or all synapses pooled.
- **Fixation artifact:** counting frame volume with or without the correction, because the fraction per stack is not printed.
- **Total stack volume:** corrected for shrinkage or not.
- **Chi-square tests:** with or without Yates' correction. For AS:SS (asymmetric to symmetric synapses) by shape, each category is compared with all other shapes or with macular synapses.
- **Kruskal-Wallis pairwise P values:** Dunn's test, or a test on each pair alone.
- **Mann-Whitney on synapse area, AS against SS:** individual synapses or stack means.
- **Mann-Whitney on AS area, autopsy against biopsy:** case means are used as a recorded assumption, with the other units as variants.
- **Spatial randomness:** strict envelopes or ignoring the short-distance dead space; counting frame or whole stack. The Spatstat default edge correction is used as a standard choice.
- **Nearest neighbor:** neighbors inside the counting frame only, or all reconstructed synapses.
- **Disector pairs:** evenly spaced or consecutive.
- **Dendritic shafts in the size comparison:** one group, or split by presence of spines.

## Missing or inconsistent in the paper
- The size-frequency density of 1.04 comes from an earlier study, and the paper names no deposit for its images.
- The main figures were not supplied as images, so I used their legends.
- The autopsy perforated-synapse test is P = 0.028 in the Results but 0.0028 in the Figure 4 legend. Both are recorded.
- Supplementary Table 1 prints 756 AS for AB1, but its own total and Supplementary Table 3 give 576, which I used.
- The file's opening comment lists the other conflicts: two SS totals in Supplementary Table 3, the Figure 9 legend against the Results, mean density 0.60 or 0.61, two sets of volumes, and the number of disector stacks.
- I left out the comparisons with other studies' published values, and the remark that estimates vary less with more sections, because no data are shown for it.
