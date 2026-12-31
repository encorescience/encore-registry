The round-1 revision of `bursley-2016-01` is finished, and no outcome changed. The verifier agreed with all 13 outcomes. The full re-run passed in 14 minutes, the entry check reports 0 errors, and the conclusions match the new numbers. Nothing was committed or pushed.

## What changed behind the outcomes
- **Encoding claims, new adopted reading:** the encoding volumes are now centered on one mean over both encoding blocks, the reading the verifier said was missing. It matches how the vocabulary blocks are centered, and I chose it before computing its result.

| Region | Before | Now | Outcome |
|---|---|---|---|
| Left DLPFC | 52.84%, p = 0.054 | 51.44%, p = 0.242 | not reproduced |
| PrC | 48.93%, p = 0.899 | 49.67%, p = 0.623 | reproduced |

- **The DLPFC encoding outcome is unstable:** keeping all 48 encoding volumes gives 52.21%, p = 0.037, which would reproduce the claim. Removing the training data's mean would make it a partial reproduction. The record now says this.

## Corrected
- **Order of choices:** the record said the pattern readings were chosen before any result was seen. The author transcript does not support that, so I withdrew it for both pattern analyses.
- **Figure 4 argument:** I also withdrew the standard-error comparison as a reason for the encoding reading, because it relies on a result.
- **Peak detection:** local maxima now use 18 neighbours, as SPM8 does. No cluster count changed.

## Added
- **Slow drift:** 37 of the 41 d' values that are exactly 0 come from recordings where both folds gave every test volume the same label. The null results are now described as weak evidence.
- **PrC discrimination:** removing a linear drift gives p = 0.018. The paper describes no such step, so the outcome stays not reproduced.
- **Encoding map:** using only the affine part of the normalization finds 1 of 4 clusters, not 2, so this partial reproduction is fragile.
- **Other outputs requested:**
  - per-subject alignment images
  - hard-margin and rank-sum results for the encoding analysis
  - the test on 32 degrees of freedom
  - the contents of the archive's MRIQC files

## Not done
- **SPM8 comparison:** SPM8 needs MATLAB, so the affine-only map stands in for it.
- **Subject-specific hippocampus masks:** the paper names no segmentation tool, and the criterion lets the atlas mask decide.
- **128 s high-pass variant:** I tried it and dropped it, because the classifier often failed to converge.
- **Reader questions:** none added, as the verifier found no misreading in the claims file.
