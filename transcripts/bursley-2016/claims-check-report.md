**Checker:** `claims/bursley-2016.yaml: 13 claims, 12 quotes, 8 statistical values, 0 problems`

The file is **ready for an attempt** (`ready: true`). Statements, quotes, sources, statistics and expected values agree with the paper. Each main finding has a claim, and none comes from elsewhere. I also viewed the publisher's images of Figures 2 and 4, and they confirm the values the file reads from them.

**Changes, by claim**
- `fig3-encoding-clusters`:
  - The 15 mm matching distance and the number of clusters needed are now marked as the file's own choice. The paper gives no matching rule.
  - The 3 mm voxel size after normalization is now marked as inferred, because the paper does not state it. The Table 1 peaks all lie on one 3 mm grid, which supports it.
- `table1-encoding-peaks`: a match under any single reading used to count as reproduced. These readings are method choices, so the outcome is now the one they all give. If they differ, it follows the reading adopted for `fig3-encoding-clusters`, marked as an assumption.
- `fig4-dlpfc-discriminates-vocabulary-tasks`: the 0.05 level is now marked as inferred, since the paper states no alpha for its pattern analyses.
- I added the `checks` entry. No claim ids, statements or expected values changed.

**What remains open** (all recorded in the file)
- **Temporal proximity:** r(33) implies 35 points, which matches the number of subjects but not the 44 or 48 encoding volumes. The paper does not explain this.
- **Pattern tests:** the Methods say signed-rank and the Results say rank-sum. The file follows the Methods.
- **Classifier details:** the paper does not fully specify the centering, folds, SVM cost and software, or the training set and volumes for the encoding analysis. The file names the readings to run.
- **Hippocampus:** the source of the anatomical regions is not given.
- **Not checked:** the opening comment's account of the archive's readme and of the publisher's XML (no supplement, no code, the data availability statement). Neither is in the text supplied.

Nothing was committed or pushed.
