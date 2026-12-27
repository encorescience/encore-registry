I've worked through every point in the round-2 report. No outcome changed, and I proposed no changes. The entry passes its checks, and both notebooks ran cleanly within the time limit (46 and 27 minutes). Nothing is committed.

The 33 claims still stand at 6 reproduced, 8 partially reproduced, 7 not reproduced and 12 blocked. The verifier agreed with all of them, and no finding is rated `critical`, so there was none to review.

## Corrected wording
- **`fig6c`:** the difference between clusters A and B is now "partly", not "largely", by construction. The text says which draws and fits change the result.
- **`fig6f`:** the one alternative fit that would reproduce the claim is now stated. A guess about how the paper's figure looks is gone.
- **`strf-prediction-accuracy` and `prediction-correlation`:** both now say which alternative fits put the median correlation outside the tolerance.
- **`fig4-two-clusters`:** the alternative fits that fail are now named.
- **Table 1 claims:** the conclusions now say that the effect of the random draw is unknown.
- **Assumptions:** the inferred formula for the excitation index is now listed under each tested outcome that uses it.
- **Smaller points:** all the other sentences the report questioned are fixed.

## Added
- **Outputs:** the share of training frames shown only once (95% in the median neuron), and separate cells for two data findings.
- **Shared validation image:** leaving it out changes a neuron's correlation by at most 0.004.
- **New minor finding:** three neurons were shown the same training movie twice.

## Changes you might not expect
- **Second notebook:** the first full reruns went over the 60-minute limit on this slower machine. I moved the Table 1 models to `alternative_models.ipynb`; the fits are the same.
- **Some numbers moved:** results depend slightly on the processor, because rounding settles near-ties in the fits. This run differs from the verified one in some numbers, mostly in draw 1, and the text and record now match it. I fixed the math library's CPU setting so later runs should repeat, but I couldn't test that on another processor.

## Not done
- **More draws for the Table 1 models:** they would exceed the time limit.
- **Explained variance shortfall:** its exact size is still unknown, because the paper's formula could not be obtained.
- **Questions for a reader:** none added, as the verifier found no misreading that changes an outcome.
