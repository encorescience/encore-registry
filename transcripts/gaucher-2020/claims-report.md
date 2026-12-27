I wrote `claims/gaucher-2020.yaml` with 53 claims. All 53 have a verified quote and a criterion, 37 have statistics and 22 have expected values.

The file fits the schema. The checker still exits with 2 "value not found" flags. Both are false alarms I confirmed by reading: the paper prints `5.0×10 −7` and `2.0×10 −5`, and the checker does not match the trailing zero.

**Text read**
- **Main text:** the version of record (PMC7269667), with Methods, Table 1 and all figure supplement legends. There was no PDF, so I saw no figures.
- **Supplement:** the paper's supplementary statistics file was not under `paper/`. I fetched it from eLife; its URL and sha256 are in the opening comment. It supplied the ns, showed which t-tests are paired, and gave means for Figures 2D and 4C.
- **Code:** not read. The Matlab scripts are only inside the Dryad deposit, whose files I was told not to open. They may settle several of the open points below.
- **Dataset exposure:** a metadata search printed some of the deposit's file names and sizes from `targets/dryad.json`. I opened no data file.

**Details left open, with the readings named in the file**
- **Local BF (best frequency) variance:**
  - reference group: same class or all sensitive neurons
  - the neuron itself: included or left out
  - center: median or mean
  - unit: octaves or octaves per mm, divided by field side or diagonal
- **Expected BF range (Figure 5F):**
  - center: field median or class average
  - width: total or to each side
  - field size: side or diagonal
  - ANOVA: type II or III sums of squares (the species effect is p = 0.057, so this could matter)
- **Signal and noise correlations:** which fields, pairs counted once or twice, and which distance.
- **Global gradient:** BF in Hz or octaves, the loss used for the fit, and the axis direction (the printed signs of r conflict).
- **Response strength:** at the best frequency and level, or averaged over levels.
- **Bandwidth:** three ways to measure it on discrete tones.
- **Figure 5E:** which fields enter.
- **Smaller points:** the GCaMP6m/6f ferret assignment, the reference for peak 2, neuron selection on non-deconvolved traces, class labels in the neuropil comparison, the unit of observation in the equal-count control, and the neuropil weight.

**Inconsistencies in the paper, recorded as printed**
- 854 of 1964 is 43.48%, not 43.75%.
- The supplement uses 709 single-peaked mouse neurons in Figure 5E, but the paper's own percentages give only 517.
- Complex ferret neurons number 177 in one place and 173 in another.
- The printed mouse tone spacing (0.6 octave) does not fit 18 tones from 1.9 to 50 kHz.
- The supplement's Tukey differences for signal correlations do not match the printed means.
- The peak-difference correlation is called unordered at p = 0.046, so that claim is judged on the size of r.

**Missing from the paper's text**
- The number of microelectrode units and their class percentages (Figure 2F, Figure 2 supplement 4).
- The r and p values shown only in figures: Figure 3 supplement 1, Figure 4 supplement 4, and Figure 5 supplements 3 and 4.

The claims that needed these are judged on direction and significance.
