The round 1 revision of `curic-2024-01` is done. The final run passed in 2975 s (limit 60 minutes), the entry check gives 0 errors, and nothing is committed or pushed.

Of the paper's 51 claims, 20 are reproduced (was 19), 17 reproduced in part (18), 9 not reproduced (8) and 5 blocked (6). Both link claims still hold.

## Outcomes changed
- **`fig2b-lowdose-pcf-unchanged`** is now not reproduced, as the verifier said. The criterion needs both readings to hold, and they don't under any estimator tried.
- **`fig4-ketamine-maps`** is now reproduced in part. Once missing pixels are no longer counted as zero, ketamine 100 mg/kg no longer has the highest Gini coefficient (0.503 against 0.507).
- **`fig2d-lowdose-ks-distance`** is now reproduced. Taking sizes from 0.0005 to 1 gives the paper's published distances for all 41 recordings outside quiet wakefulness. I inferred that range from the published values, so it is marked as an assumption.
- **`heart-rate-differs-by-dose`** goes from blocked to reproduced. The deposited traces do keep the heartbeat, and the rates follow the published ones (r = 0.93). The method is mine, because the paper's peak detection fails on these traces. The ketamine 100 mg/kg rates are unreliable.

The verifier has not seen the last two changes, so round 2 should look at them first.

## Disagreements kept
- **`fig1c-qw-pcf-zero-crossing`** stays not reproduced. The one passing value used distance bins that are not the paper's. A regularised inverse would pass, and the notes say so.
- **`fig1d-space-shuffle`** stays reproduced. The paper's own curves show the same offset between the tails.

## Added or corrected
- **Source Data:** the article's Source Data file is now an input, used for comparison and for two method details the text leaves out.
- **Requested outputs:** every output listed under C1 to C6 is in the notebook, along with a table of all sixteen error readings for the scaling claims. No single reading fits all four claims.
- **Wording:** the notes now say where the deconvolved input or the event definition could decide an outcome.
- **My own error:** some avalanche sizes were stored in single precision, which inflated KS distances in `isoflurane-larger-radius-no-change`. Its outcome is unchanged.
- **New findings:** there are two.
  - The paper's published KS distances single out ketamine (p = 0.005), not pentobarbital (p = 0.34) as the text says.
  - The paper does not say how it treated missing pixels.
- **Reader question:** point B13 is in `questions/curic-2024.yaml`.

## Not resolved
- No estimator reproduces the paper's partial correlation curve, and the 256 x 256 grid could not be tried because neither deposit has it.
- The paper's KS distances for the quiet wakefulness recordings were not recovered.
- The mismatch with the authors' avalanche list for the sample recording is still unexplained.
- The five blocked claims need signals that are not deposited.
