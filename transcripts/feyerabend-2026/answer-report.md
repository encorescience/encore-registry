There was one open question, on `fig5b-adaptation`. It is now answered and dated 2026-12-28.

**Should "1 minus the ratio of the last to the first bin" be added as a reading of the adaptation measure?**
- **Claims file changed:** yes, but only the wording of the statement. "Adaptation was higher" is now "The adaptation ratio was higher". The paper compares "adaptation ratios", and its Discussion says V1 FSI show "low adaptation" although their ratio is the higher one. This does not affect how the claim is judged.
- **Expected values:** they stand. The medians and directions match Table 1 and Supplementary Table 1.
- **Extra reading:** not added. Neither Supplementary Table 2 nor the MATFX code subtracts the ratio from 1, and the paper's text gives mixed signs about which form was used. The formula is a method detail the paper leaves open, so it is for the author to settle. The attempt can keep it as a stated assumption beside the listed readings, with a `methods_unavailable` finding asking the paper's authors.

The support for "1 minus the ratio" is the attempt's own match to the printed medians. I did not check that match, since I did not look at the data.

`tools/claims_check.py` passes with 0 problems (39 claims, 36 quotes, 82 statistical values). Nothing was committed or pushed.
