I wrote `claims/bravo-2024.yaml`. The quote and schema check passes with 0 problems, and nothing is committed.

**Text read**
- **Main text:** the PubMed Central full text (PMC11287129), including Methods, Tables 1 and 2 and the legends.
- **Supplement:** the 15-page SI Appendix PDF. Poppler was missing, so I extracted its text with a PDF library installed in the temp directory.
- **Code:** the paper links no analysis code. I read only the titles and descriptions of its two Figshare deposits and opened no data.

**Claims:** 25 in total.

| Field | Claims |
|---|---|
| Quote | 22 (all from the main text) |
| `inferred` note (table-only results) | 3 |
| Statistics | 20 |
| Expected values | 6 |
| Criterion | 25 |

They cover the valence ratings, the activation contrasts (three of them claims of absence), the connectivity analysis (PPI) and the causal modelling (DCM).

**Details the paper leaves open, with the readings named in the file**
- **Event timing:** zero duration or until the next chord. The silent film is either 37 events or one block.
- **Nuisance regressors:** none or six motion parameters.
- **Preprocessing and cluster correction:** SPM12 defaults, with the normalization routine noted as uncertain.
- **"Medial prefrontal" label:** medial or middle frontal region.
- **Subjects:** the paper has 38, while the registry's match record says the dataset lists 43. Use the identified 38 or everyone with complete data.
- **Theory-of-mind > control contrast:** three readings of the mask and two of the contrast.
- **Control dissonance vs control consonance:** the test is not described; taken as a two-sample t-test, with two readings of the input images.
- **PPI:** interaction term with or without deconvolution.
- **DCM:** driving input, model structure, region centre and averaging set. These can change which model wins, so these two claims are the most exposed.

**Missing from the paper**
- Event onsets and durations are not printed; the paper says they are in its Figshare archive.
- The number of runs and volumes, the control subgroup sizes and the DCM specification are not given. The printed t and z values imply subgroups of 22 (consonant) and 16 (dissonant).
- The images of Figures 1 to 4 were not supplied, and no claim needed them.

**Inconsistencies recorded in the file**
- The printed "d" values are differences of mean ratings, not standardized effects.
- The linear trend has impossible error degrees of freedom (5.263; 38 subjects give 37).
- Figure 1 panel letters differ between the Results and the legend.
- The supramarginal response is called bilateral, but Table 2 lists it only on the left.
- Table S6 repeats a left-hemisphere peak for a right-hemisphere cluster.
