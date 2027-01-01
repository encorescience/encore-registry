I wrote `claims/direito-2021.yaml` with 20 claims, and the quote checker reports 0 problems. Nothing was committed.

**Text read**
- I read the full text as served by PubMed Central (PMC7893090), including the Methods, legends and Table 1.
- The text cites no supplement, and a search of the publisher's page found none. The paper links no code.
- There was no PDF, so I viewed the nine figure images on the publisher's site.
- I did not open the dataset. I did see the registry's match report, which gives its run names and counts; the file's header says so.

**Counts**

| Claims | Quotes | Inferred | With statistics | With expected values | With criteria |
|---|---|---|---|---|---|
| 20 | 19 | 1 (Figure 9) | 3 | 3 | 20 |

**Details the paper leaves open, with the readings named**
- **Target region:** it was a box placed by hand. It is read as the voxels with t > 5 inside the box, or as the whole box. The authors' own masks come first if they are available.
- **Run analysis:** the readings cover smoothed or unsmoothed data, serial correlation correction or none, and how a motion spike is defined.
- **Feedback threshold:** the PSC (percent signal change) baseline, the imagery volumes used and the preprocessing each have two readings.
- **"4 of 10 modulated":** the paper does not say how the two runs combine. The readings are joint, both, either, run 1 alone or run 2 alone, each one-sided and two-sided.
- **Whole-brain clusters:** the voxel size behind the 10-voxel rule has two readings. Matching a cluster to Table 1 uses two rules I set.
- **Response curves:** the averaging method, the region definition and the measure of "increase" or "stronger" each have two readings.
- **Feedback events:** if the cues were not logged, valence has to be recomputed, with two readings of the online baseline.
- **Figure 9:** the test behind the asterisks is not stated. It is read as a paired t-test or a fixed-effects contrast, with two readings each for the events and the other predictors.

Cut-offs for full or partial reproduction that the paper does not give are marked "set here".

**Apparent errors in the paper, noted in the file**
- F(2, 18) is reported for a comparison of two conditions, but it needs three levels. The criterion uses static, two-direction and four-direction imagery.
- The modulation contrast is misprinted in the Methods and in the Figure 6 legend.
- The "z-score" column of Table 1 looks like F values.

**Missing from the paper**
- The t-values of Sousa et al. (2016), needed for the comparison with the earlier study (`with_inputs`).
- The participants' debriefing reports.
- Any figure or test for the left ventral striatum valence effect.
- Exact p-values for the threshold correlations, which are given only as "n.s.".
