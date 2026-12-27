**Checker:** `claims/vered-2026.yaml: 46 claims, 42 quotes, 38 statistical values, 0 problems` (same result before and after my edits).

The file is **ready** for an attempt (`ready: true` in the new `checks` entry). I checked it against the paper's text, the supplement tables and both linked code repositories. I saw only the header lines of the authors' feature and cluster tables, and did not open the dataset's data.

## Changes, by claim
- **`genetic-composition-differs`**: this was a real error. Reading (a) required p at or below 0.055, but the counts in Table S6 give chi-squared 9.22 and p = 0.0558. An exact match with the paper would have failed, so the bound is now p below 0.056. I also noted Table S6's mark for PD-1 against PD-2.
- **`pd0-pd1-same-cognition-distinct-eeg`**: reading (b) listed alpha and left out gamma. The paper calls alpha reduced in both clusters and gamma raised in PD-0, so I swapped them. I also added outcomes for when only some features differ, or none do.
- **`umap-best-reduction`**: the code's PCA grid for DBSCAN differs from Table S2, which the file didn't say. Table S2 is followed and the code's grid is a variant. I also spelled out the code's scoring of invalid solutions and noise, and its cosine-distance search.
- **`exponent-pd0-below-hc`**: the criterion now says Table S9 puts PD-2 below controls during walking (0.57 against 0.73), although the text calls it "higher or comparable".
- **Header**: I added the band-edge rule, the unlisted `specparam` version and two more inconsistencies in the paper: the Figure S8 legend reverses the meaning of the ARI, and the PD-2 exponent above.

No claim was added or removed, and no id, statement, quote or expected value changed. The main findings all have a claim, and every claim comes from this paper.

## Still open
- **Table 1 p-values:** the paper doesn't say whether they are raw or corrected. Age looks raw, while the cognitive ones do not match raw values from the printed means.
- **Cluster matching:** the paper gives no rule for matching new clusters to PD-0, PD-1 and PD-2, and the UMAP version is unknown. All cluster claims rest on both.
- **Feature importance and scalp maps:** the number of permutation trials, what the printed spreads cover, and how "global" or "broadly similar" maps were judged are not given. The thresholds there are the first reader's, and the criteria say so.
- **Figures 1 to 4:** these were not available, so claims about them rest on the text and legends.
