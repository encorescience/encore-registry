**Checker:** `claims/tso-2018.yaml: 12 claims, 9 quotes, 4 statistical values, 0 problems`, before and after my edits.

I also checked the file against S1 Table and, on the publisher's site, the article XML (Table 2, data availability) and the images of Figures 1 to 3. The recorded p-values, the Table 1 and 2 values and the 11 Bayes factors all match. Every main finding has a claim, and no claim comes from another source.

**Changes**
- **Opening comment:**
  - **M0 (new):** says how to combine readings of a method the paper leaves open, following the protocol. The outcome is the one all readings give; otherwise it is the best supported one, marked as an assumption. It also says the partial grades and matching distances are the registry's, not the paper's.
  - **M1:** added the Hanning kernel, corrected the source of the 3 mm voxel size, and named the size of "1 voxel" as open.
  - **M2:** now says that one condition per block is a reading, and what to do if blocks are mixed.
- **The Table 1, Table 2, Figure 2 and Figure 3 claims (8 in all):** criteria now refer to M0. Four had passed a claim if any single reading matched.
- **`table2-social-regions`:** the criterion called ten peaks "nine" and wrongly said each was the first of its row. I reworded it, left the peaks unchanged, and named the parts of the statement it does not judge.
- **`table2-cluster-values`:** added evidence for both readings of the left amygdala row, including the table's note a.
- **`fig2-map-overlap`:** noted that the legend favours cluster-significant voxels.
- **`fig3-social-higher-all-rois`:** added the missing "not reproduced" grade.
- **`discussion-tpj-absent`:** reworded the statement to match the paper: "often implicated in social cognitive processes", with theory of mind as the example.

**Still open**
- **Figure 1:** the paper names no test. The paired test is inferred from the error bars.
- **Table 2:** the paper does not settle whether the peak at -36, -7, -20 is its own cluster.
- **NeuroSynth:** no database version is given, only the count of 1,000 studies.
- **Methods:** the normalization algorithm and the images used for the eigenvector are not stated.
- **TPJ:** the paper does not define it, so that claim cannot be decided from the data.

**Ready:** yes (`ready: true`). The open points are named in the file. Nothing was committed or pushed.
