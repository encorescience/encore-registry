The round-1 revision is finished: one of the 25 outcomes changed. The final clean run passed in 51 minutes with 0 check errors, and its numbers match every conclusion. The attempt now has 13 claims reproduced, 1 partially reproduced, 10 not reproduced and 1 blocked. Nothing is committed.

## Outcome changed
**`tab4-e2-rsn-negative` goes from not reproduced to partially reproduced**, as the verifier argued. The three scans with the front of the brain cut away still have signal at every location the paper prints for this claim, so I now keep them (47 women). One of the four printed clusters is found, the left occipital one (36 voxels, p = 0.004).

The result is fragile, and the notebook and record say so. The cluster is lost:
- with the 44-woman sample
- without sub-121, sub-238 or sub-224 alone
- once each woman's average seed connectivity is controlled for

## Corrected
- **Sample:** 47 women are used where the cut scans cover the printed locations, and 44 where a claim needs the front of the brain. I adopted this rule after the verification, and the notebook says so.
- **E2 and the VTA:** this is now described as a widespread decrease. Controlling for average connectivity leaves 1 of 20 clusters, at the paper's inferior frontal location.
- **Fig. 4 interaction:** the conclusion now rests on the samples that include sub-223. They don't rule out the effect the paper implies.
- **Smaller fixes:**
  - Analysis masks now leave out areas without signal.
  - Region matching is stricter.
  - Counts are given per normalisation.
  - One wrong sentence about the opposite-hormone claim is corrected.

## Added
- Seed positions shown on every scan, a sample-by-sample table for the occipital cluster, and results without sub-224.
- Smaller 27-voxel seeds, which change no outcome.
- A permutation test of the cluster correction. The verifier called the correction conservative; on these data it is, if anything, slightly lenient.
- One question for a reader, about a p-value note in the claims file. No outcome depends on it.

## Not done
- **Earlier unseeded runs:** their tables were not kept, so I removed the statement that relied on them.
- **Other random seeds:** the full pipeline ran under one seed only, because each pass takes about 50 minutes. One participant was repeated with a second seed.
- **SPM8/DPABI comparison:** not possible here, because both need MATLAB.
- **Record formatting:** a last command to re-wrap the record's lines and delete my temporary files was denied. The record's diff therefore shows extra line-wrap changes, and the temporary files remain outside the repository.
