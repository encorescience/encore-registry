The claims file is ready for an attempt (`ready: true`). I changed only `claims/connolly-2024.yaml` and did not commit.

**Checker result:** `claims/connolly-2024.yaml: 20 claims, 16 quotes, 44 statistical values, 34 problems`

All 16 quotes match word for word. The 34 problems are all p-values from supplementary Tables S2 and S4, which are not in the text file. I read them in the supplement (docx), and all 34 match. A script also confirmed that the 63 expected means and their tolerances agree with Tables 1 and 2.

**Changes, by claim**
- **`table1-gin-seizure-metrics`, `table2-epc-seizure-metrics`:** the mean of hemisphere or animal means is now only a variant. Tables S3 and S5 rule it out and fit pooling over blocks. The GIN criterion also cited a phrase that appears only in the EPC section.
- **`gin-sessions-blocks`:** the minimum of 3 blocks no longer decides for 20 Hz Dual Ring, which the paper makes an exception. The criterion now tests that this setting was used in only one hemisphere of each animal.
- **`gin-sessions-blocks`, `epc-sessions-blocks`:** the criteria now give an outcome when the counts match but the block minimum fails.
- **`fig3c-fig4c-electrode-placement`:** the statement now includes the injection cannula and uses the paper's "within the hippocampus area" for GIN.
- **`suppfig1-ring-admes-artifact-fluctuation`:**
  - Added the amplitude reading that the figure's dashed line marks.
  - Labelled the variation measure and cut as this file's conventions.
  - Added a not-reproduced outcome and a 20 Hz variant.
- **Opening comment:**
  - The ANOVA unit is no longer attributed to the Methods, which do not state one.
  - The printed standard deviations are no longer described as spreads over blocks.
  - Claims of a difference now have an explicit not-reproduced outcome.

Each main finding has a claim, and every claim comes from this paper.

**What remains open**
- The paper does not state the cluster or working correlation of its phase test (GEE). With the animal as cluster, the overall test rests on only two clusters.
- The paper does not say how it treats seizures that cross a period boundary, or periods with no seizure.
- Table 1 gives a mean duration of 33.96 s for 7 Hz Ring ADMES during stimulation, below all three hemisphere means in Table S3 (40.38 to 42.85 s). Table 1 is kept, so that cell may fail because of an error in the paper.
- The Limitations remark that seizure patterns did not change between sessions has no numbers or method, so I added no claim for it.
