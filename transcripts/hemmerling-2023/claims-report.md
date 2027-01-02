I wrote `claims/hemmerling-2023.yaml` with 28 claims. The quote checker finds 0 problems, and nothing is committed.

**Text read**
- I read the article as served by PubMed Central (PMC10619382), with its full Methods and main figure legends.
- I also read the supplement PDF (Tables S1 and S2, Figures S1 to S11), including its figures as images.
- The paper links no code.
- From the archive I read only the dataset's title and its latest version number. The paper cites 1.0.0; the archive is now at 1.1.1.

**Counts**

| Claims | With quotes | With statistics | With expected values | With criteria |
|---|---|---|---|---|
| 28 | 28 | 2 | 13 | 28 |

**Details the paper leaves open, and the readings named**
- **Canonical HRF:** the SPM or the FSL double gamma.
- **Cluster enhancement (TFCE) in `randomise`:** the 3D or the 2D setting.
- **Dorsal/ventral split:** the central canal or the middle of the cord, each with a 3-voxel gap (my assumption, matching the hemicord gap).
- **Subjects in the n = 14, 18 and 22 samples:** the first n, or random nested subsets.
- **Group consensus mask:** coverage in every scan or in every subject.
- **Gray/white matter masks:** threshold 0.5 or the more probable tissue.
- **tSNR residual:** from the FEAT model or an ordinary regression.
- **Time-to-target:** first reaching 25% MVC, or first reaching the level achieved in that grasp.
- **Regressor sampling for correlations:** at the TR or at the force recording's rate.
- **Unit %MVC scaling:** three readings.
- **C7 peak along the cord:** raw or smoothed slice counts, and two ways of assigning a slice to C7.
- **S2 against S1 test:** correction is not stated, so I took it as the paper's other group tests; the tail threshold has two readings, one of which decides.
- **Hand-drawn masks:** these cannot be repeated exactly. Use the authors' masks if they were deposited; any substitute is an assumption.

The paper gives no numbers for words such as "tends to", "sustained" and "many times over". I set those boundaries myself, and most are marked as the reader's in the criteria. The absolute tolerance of 0.1 on the laterality and ventral-dorsal indices is also mine, because 10% of a value near zero means nothing.

**Inconsistencies in the paper**
- **MVC decrease:** Table S2 gives the same two values as the text, but with the hands swapped. Both readings are allowed.
- **Two runs against more subjects:** the text's example says R > 0 but cites a figure that shows L > 0. Figure S6 shows the R > 0 effect only with smoothing. Both contrasts are allowed.
- **Ventral-dorsal index, %MVC, R > L:** the text gives 0.202, but the bars in Figure S2 give about 0.15. I used the text's value.

**Missing**
- The main figures were not supplied, so values printed only on them, such as the Figure 4 percentages, are not recorded. The claims on those panels use the text and indices instead.
- No claim covers the remark on Figure S3 (no segment preference), because the paper gives no measure or test for it.
