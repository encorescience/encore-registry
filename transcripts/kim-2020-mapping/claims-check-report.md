**Checker:** `claims/kim-2020-mapping.yaml: 65 claims, 65 quotes, 7 statistical values, 0 problems` (63 claims before my changes, also 0 problems).

I read every claim against the full text. The expected values, tolerances and statistics match the paper and needed no correction. No claim comes from outside the paper.

**Changes**
- **Header O5:** it now lists the nine structures Fig. 14 covers. Using mean intensity for anything else (Sp5, Pa5, TS, dorsal column nuclei and others), or for GFP, is marked as an assumption.
- **`fig12-trpv1-medial-caudal`:** the criterion cited Fig. 14 for a measure that includes Sp5, which that figure does not show. It now says so.
- **`fig6a-trka-jugular-trkb-nodose`:** the "more than half" limit is not in the paper, so it is marked as an assumption.
- **`fig13a-pirt-nts-subnuclei` and `fig18-tac1-afferents-targets`:** quotes extended to cover the whole statement.
- **`fig13b-5ht3-nts-subnuclei`:** removed a comparison of labelled neuron numbers that the criterion wrongly attributed to the paper.
- **`fig13d-tac1-intrinsic-neurons`:** the quote and criterion now cover the labelled fibres in the statement.
- **`fig20a-lung-afferent-counts`:** the criterion now tests that nodose and jugular neurons are labelled on both sides.
- **Added `fig13a-pirt-intrinsic-neurons`:** labelled intrinsic neurons in Pirt-tdT had no claim.
- **Added `fig17-no-area-of-gfp-negative-fibres`:** the finding that no part of the ipsilateral nTS is rich in tdT+ GFP-negative fibres had no claim.

**Still open**
- No PDF or figure images were supplied, so values shown only in Figs. 2, 3, 6, 14 and 15 could not be checked.
- The Discussion says 5-HT3-tdT labels virtually all nodose neurons, but the Results give no count of all nodose neurons in that strain. I made no claim for it.
- Four side observations have no claim and are listed under `checks`.
- The paper does not fix the counting rule, the nodose and jugular boundary, the ANOVA form, the intensity processing or the labelling thresholds. The file names the readings, but many outcomes will rest on assumptions.

**Ready:** yes, `ready: true`. Nothing was committed or pushed.
