I wrote `claims/burleigh-2023.yaml` with 55 claims. It is valid against the schema, and all 53 quotes match the article word for word.

**Text read**
- I read the PubMed Central version of the article (PMC10036874) in full, including Methods and Tables 1 to 3.
- I also read the supplement (`scan-22-022-File013.docx`) in full, including its image tables.
- The paper links no analysis code. I did not open the dataset.

**Counts**

| Item | Claims |
|---|---|
| Quote | 53 |
| Inferred from a table row | 2 |
| Statistics (80 tests) | 47 |
| Criterion | 55 |
| Expected values | 11 |

The checker flags 22 p-values against the article alone, and 16 once the supplement's text is added. Those 16 are only in supplement tables stored as images, and I read them there.

**Details the paper leaves open, with the readings named**
- **Excluded participants:** the four left out of the ratings and skin conductance (SCR) analyses are not identified. The ratings can use the 27 or all 31; SCR uses the 27.
- **SCR:**
  - Onset is the stimulus or the auditory cue.
  - The first and last CS- trials of a run are dropped or kept.
  - The square root is taken per trial or per mean.
  - No filter is named, so the main reading uses none.
- **Imaging model:**
  - Events last 4 s or are brief. The supplement's 6.5 s epoch does not fit the run length, while 4 s does.
  - Motion regressors and temporal derivatives are left out or included.
- **Cross-classification:**
  - Trials are modelled together in one model per run, or one model per trial.
  - "Normalized" has three readings.
  - The signal that ranks amygdala voxels has two readings.
  - The classifier's kernel and cost use the PyMVPA default.
- **Visual cortex region:** the erosion kernel has two readings.
- **Visual against imagery acquisition:** the search volume is not stated. I read it as whole brain and show the region test as a variant.
- **Bayesian test:** it is not named. The printed values closely fit the default paired test with a 0.707 prior scale.

**Missing from the paper**
- **Right anterior insula mask:** it comes from Greening et al. (2022), and the paper does not say where to get it. Nine claims need it and are marked `with_inputs`.
- **Mean classification accuracies:** they appear only in Figure 7, which was not supplied, so those claims rest on the p-values.
- **Second supplementary file:** the article mentions two and one was supplied. It holds every section the text cites.

**Inconsistencies in the paper**
- The text says no other effect on fear was significant, but Table S3 shows a main effect of percept (p = .005).
- Two effect sizes do not follow from their t values.
- The supplement and main text disagree on some CS- comparisons. I followed the main text.
- These and a few smaller slips are recorded in the file and not judged.
