The round-2 revision of `pisauro-2017-01` is finished. **No outcome changed and none is proposed for change**, so there is nothing for a third round to review. The final run passes in 40 minutes with 0 check errors. Nothing is committed.

## Outcomes
The verifier agreed with all 34 outcomes: 14 reproduced, 7 partially reproduced, 9 not reproduced and 4 blocked. Every number in the earlier run is unchanged.

## Added
- **Medial frontal cluster (pMFC claim):**
  - It has 210 voxels, Z = 3.18, and 173 of them are in the juxtapositional lobule, where the paper places its cluster.
  - Its nearest voxel is 10.4 mm from the printed peak, and 8.7 mm at best in any variant. The 8 mm rule is still not met, so the claim stays not reproduced.
- **Late responses:** a variant without them now exists for the nine fMRI claims that lacked it, and for the electrode cluster and its two correlation claims.
- **Participant left out:** lost trials, model fit, parameters and BIC are now also shown with all 22 participants and with sub-13 left out instead of sub-14. The outcomes are the same.
- **vmPFC and striatum by value difference:** M2, L2, no late responses and a second registration are now shown.
- **Smaller outputs:** white matter counts for the coupling cluster, a measure of how loosely the likelihood fixes the parameters, and a check of the image headers' qform.

## Corrected
- **How readings decide:** the text no longer says the main reading decides every claim. The model parameters rest on M2, the nine-electrode cluster on L2, and the RT against difficulty claim on W2.
- **Coupling:** the conclusion now says the vmPFC cluster is one of seven negative clusters.
- **Other wording:** the remaining unsupported sentences, the README and five findings are fixed. Both `critical` ratings stand, as the verifier agreed.
- **Run time:** the last run took 62 minutes, over the limit of 60. I sped up the model fit; on the parts of the grid I compared, the likelihoods were identical to the old code's.

## Not done, and why
- **Seven outcomes not marked `assumed`:** the verifier noted the mark was missing. The new variants show these outcomes do not depend on leaving out sub-14, so I reworded the deviation instead.
- **Sphere in place of the pMFC cluster:** this limit remains, because no cluster survives at the printed place.
- **Five seeds for the fMRI claims:** still not run; the record gives the time limit as the reason.
- **Question for a reader:** none added, as the verifier found no misreading in the claims file.
