I checked `claims/zhu-2023.yaml` against the paper, corrected it, and added the check entry. The file is ready for an attempt. Nothing was committed.

**Checker result:** `claims/zhu-2023.yaml: 42 claims, 42 quotes, 39 statistical values, 2 problems`. Both problems are in ed2ei-functional-alm-input: the checker could not find P = 6.3769 × 10⁻⁶ and 6.6871 × 10⁻⁸. Both are printed in the Extended Data Fig. 2i legend, so I kept them.

**Changes, by claim**
- **fig1e-alm-input-divergent:** the criterion counted COPY and lobules VI, VIII and IX among the lobules with the most ALM input. The Methods class them as output-dominant, which means they are below the input threshold. It now tests the lobules the Methods put above that threshold: SIM, Crus 1, Crus 2, PRM and lobule VII. "Consistent across injections" is now named as having no measure in the paper, with a per-mouse reading.
- **fig1h-output-purkinje:** the criterion left out COPY and judged SIM, Crus 1 and Crus 2 as whole lobules. It now uses the medial and lateral sub-lobules and matches the Methods' region lists.
- **ed1h-contralateral-stronger:** the paper uses two sets of mice here (7 AAV1 mice, 3 AAV1-cre mice). Both are now named as readings.
- **ed2ei-functional-alm-input:** the statement said firing changed "more in input regions", which the paper does not say. It now gives the paper's claim: the response is correlated with mossy fiber density across regions.
- **ed3fj-dentate-distinct:** the test based on which lobule has the highest density is now marked as the reader's own choice.
- **fig3b-input-output-misaligned:** the lobule count is 19, not 20, because the paper treats lobules IV and V as one unit. The pass/fail cut points are marked as a choice made here.
- **ed9b-few-cs-selective:** removed "fewer than in SS activity", which the paper does not state.
- **fig4c-delay-spots, fig5c-cerebellar-selectivity-abolished, fig6b-alm-activity-changes:** thresholds the first reader chose are now marked as such.
- **New claim, fig6c-both-alm-hemispheres:** unilateral cerebellar perturbation has similar effects in both ALM hemispheres (Fig. 6c legend, Discussion paragraph 4). No existing claim covered it.

**Still open**
- The paper prints some numbers differently in different places, and the claims carry both versions:
  - The group sizes are 73/20/41 in Fig. 3c and 71/22/40 in Extended Data Fig. 6a.
  - The dentate test is H(2) = 1.61, P = 0.447 in the Results and H(2) = 2.84, P = 0.2416 in the Extended Data Fig. 7d legend. Its group sizes are 63/30/3 in Extended Data Fig. 7d and 55/38/3 in Extended Data Fig. 7e.
  - The posterior vermis spot is 6 mice in the Results and Methods, and 7 in the legends.
- The paper's code is only "available upon request", and the Source Data files were not read. Values shown only in figures can't be checked here: per-lobule densities, the voxel correlation values, the CS and SS fractions, and the spot numbering and grouping.
