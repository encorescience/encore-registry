I've finished the round-1 revision of `cano-astorga-2023-01`: no outcome changed, but the support for `suppfig2-random-distribution` is weaker than first reported. The verifier agreed with all 29 outcomes: 16 reproduced, 10 partially reproduced, 1 not reproduced and 2 blocked. The entry re-ran cleanly in about 6 minutes with 0 check errors, and nothing is committed.

## Corrected
- **`suppfig2-random-distribution`:** I withdrew the 200 nm rule because the paper's own figure does not support it.
  - The new rule is a departure at two consecutive distances, measured from the arrow in Supplementary Figure 2A.
  - It gives 19 of 27 stacks at the claim's seed (paper 21 ± 2.1) and 19, 20, 18 and 21 at the other seeds.
  - The outcome stays reproduced, but is now marked seed-sensitive as well as assumed. With the same rule, the other choices of points and box give only 11 to 18.
- **BA21 archives:** I opened all four. They hold no SAS area, counting frame, shape or target, so the limits on those claims stand. Their AB3 stacks hold 10 symmetric synapses in total, where the paper counts 30 inside the frame.
- **Supplement:** the statement that it could not be read is gone, and its per-case values now sit beside the measured ones.

## Added
- **BA24 stack AB2 S2:** five outcomes depend on this stack, and the conclusions now say so. Each would meet its criterion with the box frame, but that frame does not match the paper's numbers either, so the deposited frame decides.
- **`fig6-dba38-highest-density`:** the shortfall comes from the missing artifact correction. With the frame volumes the paper prints, p against vBA38 is 0.029, not 0.070.
- **Other outputs the verifier asked for:**
  - envelope plots for the borderline stacks
  - distances using the adaptive frame
  - p-values with and without Yates's correction
  - the EBRAINS search results
  - the effect of the odd data points
- **New finding about the paper:** its count and its density for BA24 AB2 disagree with each other.

## Not done
- **Spatstat comparison:** I ran R only outside the notebook, because it is not in the locked environment. G and K agree closely. F differs, and one of the 12 stacks compared with the new rule got a different verdict.
- **Figure 9 counts:** still not compared, because the image is not available.
- **Questions for a reader:** none added, since the verifier found no misreading that changes a test.
