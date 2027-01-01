`claims/oosterwijk-2017.yaml` is ready for an attempt, and I set `ready: true`. The corrections are in the file, with an entry under `checks`. Nothing was committed.

**Checker result:** `33 claims, 33 quotes, 22 statistical values, 0 problems`. This needs the supplement's text, which I extracted from the docx and passed as a second file. Run on the article's `.txt` alone, as the command was given, it reports 27 problems, because those quotes and values are only in the supplement.

I also read the supplement's figure images and the linked code at the commits the file names. From Supplementary Table 3 I recomputed the correlation and both t values, and they match the paper.

**Changes by claim**
- **`fig3-self-precision-values`, `fig3-cross-precision-values`, and all `fig5` claims except the no-insula one:** a match under any one combination of open method details counted as reproduced. The protocol does not allow that, so I removed it and stated the protocol's rule in the opening comment.
- **`figs8-condition-average-self` and `-cross`:**
  - The criterion said the code does not keep a subject's samples in one fold. For the observed scores it does, so I corrected this.
  - Tolerances are now the half-widths of the figure's 95% intervals, not 10%.
- **`figs7-other-to-self-precision` and `-recall`:** the legend says 90 training trials, while the Methods and code give 78. This is now named, with a variant.
- **`fig3-self-precision-values` and `fig4-weight-regions`:** I removed wording that the cited source does not state.
- **`figs2-optimal-parameters`:** the paper states the average over both analyses only for the first step. The statement now says so, and using it for later steps is marked as an assumption.
- **`fig5-self-action-vs-situation`, `fig5-self-situation-vs-others`, `fig5-other-situation-vs-others`:** I added regions that the quotes name but the statements left out.
- **Opening comment:** I added details on the exclusions, null trials, cue regressor, the draft article in the repository, and faults in the deposited other-to-self scripts.

**Coverage:** each main finding has a claim. Every claim is a finding of this paper; the expected values for the two `figs8` claims come from its linked notebook.

**Still open**
- **Not given in the paper, supplement or code:** the high-pass filter, confound regressors and derivatives, how runs are combined, and group-level registration.
- **Ambiguous in the paper:** how many tests the Bonferroni correction covers, and the voxel threshold printed as "0.005 (z = 2.7)". Both readings are kept.
- **Supplementary Figure 8:** its legend and the authors' notebook disagree on which cross-analysis scores are significant. The claims follow the legend.
- **Main figure images were not supplied:** I checked Figure 3 through Supplementary Figure 5 and the notebook, and Figures 4 and 5 through the text and tables.
