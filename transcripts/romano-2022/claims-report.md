I wrote `claims/romano-2022.yaml` with 22 claims. The checker passes it with 0 problems: 22 claims, 22 quotes and 5 statistical values found in the text.

**Text read.** The version of record (Current Biology 32, 654–670): main text, figure legends, STAR Methods (e1 to e4), and both supplements, which carry the legends of Figures S1 to S7. Nothing the claims need is missing. No PDF page was opened because no renderer was installed; every number used is in the text or a legend.

**Code read.** The paper links one repository, `elifesciences-publications/BWTT_PP` (the same as `MRIO/BWTT_PP`), commit d83415c. It holds only the whisker-tracking post-processing: each whisker's angle to the nose axis, averaged across whiskers, then a 50 Hz Butterworth low-pass. It fixes how the whisker signal is made and nothing else. None of the analyses behind the findings is in it, and the data are "available upon request".

**Claims.**
- 22 claims, all with quotes. 7 carry expected values, all cell counts except the 3 to 6 ms CS latency range.
- 3 carry statistics, 5 tests in all: the paired t test for coherence (p < 0.001); the one-way ANOVA with Bonferroni post hoc tests across frequency bands (p < 0.001, and p > 0.05 for low against high frequencies); and the Wilcoxon test for simple spikes (p = 0.149).
- All 22 have criteria.
- 8 claims need data the archive description doesn't list: 4 on optogenetics, 2 on cerebellar nuclei neurons and 2 on tracing. The archive describes 233 Purkinje cells with whisker traces "averaged across whiskers". It is for the author to find out which units are the paper's 127, whether the traces are given per side (the symmetry claims need left and right), and whether electrode positions are there (needed for the spatial map claim).

**Details the paper leaves open, with the readings named:**
- **Whisking epoch onset:** a protraction over 3° after at least 200 ms without one, or after at least 500 ms.
- **Epoch "with CSs":** a CS in the first 0 to 500 ms, or anywhere in the epoch.
- **What the Figure 1 Z score is of:** the coherence in epochs with CSs, or the with-minus-without difference.
- **Window for the Figure 2 counts:** 0 to 125 ms after the CS (legend) or centred on it (Results). The xcorr normalization is open too: 'coeff', with 'none' as a variant.
- **"Maximal Z score":** the largest value, or the largest absolute value.
- **Grid to subregions:** which of the 8 x 4 electrodes are medial or lateral Crus1 and Crus2 is not given; the grid is split in halves, with both orientations shown.
- **Linking a protraction to a CS:** the CS falls inside the protraction, or the protraction is the first to start after it.
- **Cells counted in Figure 3K/L:** Z above 2 only, or beyond ±2.
- **Combining the 5 and 20 ms ISSR kernels:** the mean of the two smoothed series, or one after the other.
- **The ISSR "middle" group:** within 0.5 SD (Results) or within 1 SD (Methods).
- **Optogenetic Z scores:** summarized over 0 to 125 ms or 0 to 400 ms, and which of the 8 sites is which subregion.
- **No test reported:** the paper gives none for the phase distribution, the latency distribution, the spatial map, the ISSR grading or the simple spike profile. I fixed one for each in its criterion and said so.

**Inconsistencies, recorded in the file's opening comment:**
- The Results put the Figure 7 tracer injections in 6 mice; the Methods say 5.
- The Figure 2H legend groups all of Crus1 as positive; the Results call lateral Crus1 intermediate.
- The Methods cite the anatomical map as "Figure 2C"; it is 2H.
