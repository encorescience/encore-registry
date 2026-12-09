I wrote `claims/kim-2023.yaml`. The quote checker passes with 0 problems, and nothing is committed.

**Text read:** the version of record from Europe PMC (PMC10341945, open-access JATS). It has the full Introduction, Results, Discussion, Methods and figure legends. The paper has no supplement. No PDF was supplied, the paper links no code, and its data are "available on request".

**Datasets:** each dataset holds one figure, going by its DANDI title.
- 000631 is Figure 2
- 000632 is Figure 3
- 000633 is Figure 4
- 000634 is Figure 5

**Claims:** 15 in total. 14 have quotes, and one is `inferred` (`fig3-770khz-co-above-cross`). 6 have expected values, all 15 have criteria, and none has statistics.
- I kept the ids from the earlier per-dataset files.
- For Figure 4 I used the three-claim split from the 000633 file (`fig4a-single-pulse-follows-field`, `fig4bc-paired-pulse-focal-apex`, `fig4-comet-shape`) in place of the combined `fig4-unipolar-pattern`.
- The five Figure 2 claims and `fig4a-single-pulse-follows-field` are marked `with_inputs`. They need the electric field model from Methods 4.3, which was run in Sim4Life and is neither deposited nor printed in the text.

**Details the paper leaves open, and the readings named:**
- **Background:** the paper measured uptake in the electrode footprints "to account for" spontaneous uptake but doesn't say how. The criteria subtract the footprint mean; no subtraction is a variant only. Dividing YP by MemBrite is also a variant only.
- **Figure 2 normalization:** (i) the ratio per experiment, then the mean of the 3; (ii) the ratio of the means.
- **Figure 2 ROI angles:** the paper doesn't say how they were obtained. (A) angles held in the dataset; (B) a 2D conduction model of the Methods 4.3 geometry with cylindrical electrodes, the reading the Methods best support; (C) the same with line sources.
- **Figure 2 ROI layout:** 32 evenly spaced ROIs along the bisecting line, a standard choice.
- **Figure 2 values:** the "180 degree" value is either the ROI of largest angle or the minimum. The crossover is found by linear interpolation. The plateau has no test in the paper, so two readings are named: a slope interval containing zero, or agreement within 10%. The 60-fold ratio is either end ROI over end ROI, or the plateau level over the 180 degree value.
- **Figure 3 test:** a Student's t-test read as unpaired with equal variances (Welch's test is a variant), at the conventional p < 0.05.
- **Figure 4:** "near" an electrode is read as 100 µm or 500 µm outside the footprint. "Followed the field map" is read as a Spearman correlation or the rank order at the electrodes. The comet region is the area above half or above a quarter of the maximum.
- **Figure 5:** the peak is either the largest excursion or the mean of the per-pulse peaks. The baseline is the mean before the first pulse. Which cell is at which location is inferred from the legend and Figure 1, unless the dataset labels it.

**Missing from the paper that claims needed:**
- **Figure values:** with no PDF, I could not read the Figure 3 p-values, which pairs of groups its tests compared, or its bar heights. So no statistics are recorded, and the Figure 3 threshold is the conventional one, not the paper's. The Figure 2 curves, the Figure 7 field maps and the Figure 5 inset were also unread.
- **Reference 17:** the Methods defer the staining, analysis and strobe protocols to it, and it was not supplied (the text also lacks the reference list). It may settle the background correction and the curve-fitting details.
- **Field model and geometry:** the model values are not given, and neither is the electrode spacing.
