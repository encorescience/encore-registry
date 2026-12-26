## Round 1 revision of `bardsley-2018-01`

I've answered every point in the verifier's report, and no outcome changed. The totals stay at 25 reproduced, 1 partially reproduced and 3 blocked. The entry ran clean in 65 s, its checks give 0 errors, and I updated the conclusions to match the new numbers. Nothing is committed.

### Outcomes
The verifier agreed with 28 of 29 outcomes. They disagreed on **`phosphatases-most-affected`**, which they would call partially reproduced. I kept it as reproduced, marked as resting on an assumption, and recorded the disagreement:
- **Why the readings differ:** Gene Ontology (GO) annotation gives 21 of 33 genes. Matching the word "phosphatase" in gene names gives 16, one short of a majority.
- **Why I kept it:** the paper groups its genes by GO. That reading still gives 18 of 33 when its weakest members are left out.
- **The name match is fragile:** the verifier recalled that Tmem55b had been renamed as a phosphatase, and the November 2017 names confirm it. With those names the match gives 17 of 33.
- **What now says so:** the conclusion states that under the dataset's own names the claim would hold only in part.

### Added or corrected
- **GEO link:** samples are now matched by accession against GEO's own records (8 of 8), which removes the circular check.
- **KEGG:** the conclusion now states the three-way tie and that the shortfall comes from the older annotation. I added a variant that puts the mitochondrial complex I genes into the 2017 pathway. It recovers the paper's count of 16 and its two top pathways, but was built after seeing the deposited table, so it decides nothing.
- **776-gene list:** it is now also run for KEGG and clustering, and the results are the same. Its GO variants now use their own tested genes as background.
- **Dropped or untested genes:** the eight genes missing from the clustering are listed with reasons, and Fth1 is reported as untested.
- **Weak evidence:** the mapping-rate and B2m conclusions now say their support for "no difference" is weak.
- **Gene table:** 78 of the 86 unmatched gene symbols appear in the next annotation release, so the authors' table seems newer than the one used here. I added this to the existing finding.

### Not done
- **R comparison:** `rlog` and `vst` were not checked against R's DESeq2, because R is not available here.
- **Raw reads:** they were not quantified again; the recomputation starts from the authors' Salmon output.
- **KEGG under the authors' release:** I found no dated copy of it, so the variant above stands in for it.
- **Question for a reader:** none added, as the verifier found no misreading that changes an outcome.
