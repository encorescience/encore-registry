The claims file is ready for an attempt, after 11 corrections. Only `claims/gardner-2022.yaml` was changed, and nothing was committed.

**Checker:** `claims/gardner-2022.yaml: 27 claims, 27 quotes, 19 statistical values, 0 problems`. It gave the same result before and after my edits.

**Changes, by claim**
- **ed4a-six-principal-components:** The Methods cite Extended Data Fig. 4a for two different PCA pipelines: the one for the persistence analysis and the one for the UMAP visualization. Both are now named as readings.
- **ed5c-rhombus-consistent:** The criterion read as if all 27 module and condition combinations had a toroidal barcode. Only 24 do: S1 in REM and SWS and R1 in SWS have none. The criterion now names the 24, adds the R1 bursty-cell SWS rhombus as a variant, and marks its 50 to 70 degree and 25% bounds as assumptions.
- **ed4f-single-toroidal-field:** The criterion said the smoothing width marked in the figure is given nowhere. The authors' peak-counting code draws that line at 2.75 bins, so 2.75 is now the main reading. I also added the code's rule for what counts as a peak, dropped an invented "no cell has zero peaks" condition, and marked the 80% reading of "vast majority" as an assumption.
- **fig2d-deviance-torus-over-space:** The statement contradicted itself: "five of six in both, S1 in OF only" makes six in OF. The paper's sentence says five in both environments, but its listed statistics give six in OF and five in WW. The statement now gives both, and the criterion says a count of six in OF still matches.
- **fig3b-sleep-toroidal-tuning:** Which parametrization decodes the sleep activity is not settled by the paper. The criterion now names both readings: each sleep state's own, or another condition's as the Methods do to avoid overfitting.
- **fig4fg-class-spike-width:** The statement includes the latency of the first autocorrelogram peak, but only spike width was tested. Latency is now tested the same way.
- **ed8b-sws-correlation-within-classes:** The figure legend gives 111 and 73 cells, but the pair counts in the next panel's legend imply 189 and 140 cells, pure and conjunctive. Both cell sets are now readings.
- **fig4c-bursty-torus-in-sws:** The criterion stated as fact that the 69 bursty cells are all pure grid cells, which the paper does not say. The pair counts give 69 bursty cells among all 189 R1 cells. This is now an open point with two readings.
- **ed4e-cells-needed:** `expected` was a single mapping where every other claim uses a list; it is now a list.
- **fig2c-information-torus-over-space:** The P < 0.05 cut-off for counting a module is now marked as a standard choice the paper does not state.
- **ed7-simulated-tori:** Added that 100 of the 400 simulated Guanella cells are sampled, from the figure legend.

**Still open (recorded under `checks`)**
- The authors' GitHub code (erikher/GridCellTorus) is not the code the paper links; its code statement points to figshare, which holds only data. I cloned it at commit ce920c1, and the details the file takes from it are correct.
- Extended Data Fig. 4f reports 2,727 cell maps, but the cell counts of the 24 combinations add to 2,729.
- The shuffle behind "higher information content than shuffled data" (fig3b) is described neither in the Methods nor in the code, so the file's two readings stay.

Every main finding has a claim, and every claim comes from this paper.
