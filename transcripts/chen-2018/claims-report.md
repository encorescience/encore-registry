I wrote `claims/chen-2018.yaml` with 39 claims. `tools/claims_check.py` reports 0 problems.

**Text read:** the version of record from Europe PMC (PMC6029848, open access, JATS XML), in `paper/10.7554-elife.34789.txt`. That covers the main text, figure legends, all figure supplements and the Methods. The only other supplementary item is a video of the fading beacon task, which no claim needs. I opened no PDF pages.

**Code:** the paper links no analysis code. It cites published methods instead: Burgess et al. 2005 for gridness and the joint place-and-direction ("pxd") model, Climer et al. 2015 for theta index and phase precession, and McNaughton et al. 1983 for speed cells. It names the spike-sorting viewer (waveform) and gives its own data deposit as OSF yvmf4.

**Claims:**
- **Quotes:** 38 of 39 claims have one. The exception, the speed-cell counts (55 in CA1, 26 in dmEC), is marked `inferred`, because the counts appear only as n in the Figure 7 legend.
- **Statistics:** 78 statistical values are recorded. Most come with a statistic and a p-value; a few papers' tests are reported as unnamed.
- **Expected values:** 22 claims have them.
- **Criteria:** every claim has one.
- **Coverage:** behaviour (Figures 1 and 2), cell counts, place, grid and head-direction cells in VR against R (Figures 3 to 5), the per-size breakdowns, the cylinder and trial-order experiments, mouse age, cue rotation (Figure 6), speed and theta (Figure 7), and phase precession (Figure 8).

**Details the paper leaves open, with the readings named:**
- **Tests:** mostly unnamed. I read paired t-tests over cells and repeated-measures ANOVAs over mice from the degrees of freedom. Comparisons between groups of mice get an unpaired t-test. Where the paper reports no test at all, my choice is stated as an assumption.
- **Shuffles:**
  - For grid and speed cells the shuffle is not described: read as the place-cell offset of at least 4 s, circular, up to the trial length minus 4 s.
  - For head-direction cells the shuffle is (a) pooled over all cells, as "population shuffling" suggests, or (b) per cell.
- **Gridness:** (a) the single ring around the six central peaks, or (b) the maximum over expanding rings.
- **Undefined measures:**
  - Grid scale: read as the median distance to the six nearest peaks.
  - Directional information: read as Skaggs information over direction bins, with 6-degree bins as a standard choice.
  - Tuning width: read as the width at half the peak rate.
- **Field size:** (a) all bins above 50% of the peak, or (b) only the contiguous field.
- **Expansion factors (1.44 place, 1.42 grid):**
  - (a) ratio of means, (b) mean of ratios, or (c) median of ratios.
  - Field size as (a) a proportion of the environment or (b) absolute area.
  - The grid factor's "6 mice" is unexplained, since grid cells came from 8 mice.
- **Behaviour:**
  - Speed sampling for Figure 1F to 1H: 50 Hz or 2.5 Hz.
  - Trials for the 60 cm against 90 cm speed comparison: training or recording trials.
  - Trials for the quadrant bias: faded trials or all fading beacon trials.
  - Path-excess improvement, for which no test is given: first five against last five trials, or a trend over trials.
- **Theta and speed:**
  - Instantaneous theta frequency is not defined; filter band 6 to 12 Hz or 4 to 12 Hz.
  - Speed bins, and the three speed ranges of Figure 7, figure supplement 1: terciles or equal ranges.
  - Whether a speed or theta cell must pass in R, in VR or in both.
- **Boundary directionality:** a cell's distance from the wall taken at the rate-map peak or at the field centroid.
- **Rotation:**
  - What makes a cell "not following" is not defined.
  - For head-direction cells, rate maps or polar plots.
  - The cells in the head-direction tuning-shift analysis: the 12 in both, or the eleven directional cells of the supplement.
- **Other experiments:**
  - Trial-order design: order as a between-cell factor, or within cell.
  - Which 20 grid cells are analysed in the additional experiment.
  - Phase-precession slope signed or absolute.

**Inconsistencies in the paper, recorded in the criteria:**
- The Results say grid cells were less directional in VR; the Figure 4G legend says more. Only the significance is judged.
- 7/141 non-rotating place cells against n = 123 tested; that count is judged loosely.
- t(86) = -3.06 is printed with p < 0.001; p < 0.01 is accepted.
- Figure 6, figure supplement 1 lists "VR control" twice.
- "154 place cells from 11 animals" against 7 CA1 mice.

**Missing from the paper:** nothing a claim needs, beyond the undefined measures above. Several claims depend on data the dataset description may not cover: training trials, dmEC cells, LFP, the rotation, cylinder and trial-order recordings, and the mice's ages. That is for the author to establish.
