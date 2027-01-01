The round-1 revision of `eichert-2020-01` is finished: no outcome changed. The verifier agreed with all 41, so it stays at 28 reproduced, 7 partially reproduced, 4 not reproduced and 2 blocked. The full run passes in 26 minutes, the entry check gives 0 errors, and nothing is committed.

## What changed in the outcomes
`fig4c-boundary-more-ventral-right` stays partially reproduced but is now marked as resting on an assumption. I ran 144 combinations of the boundary settings I had chosen: 99 give partially reproduced and 45 not reproduced. The verifier had expected these settings not to matter.

## What I added
- **Mismatch with the authors' z-scores:** the cause is most likely how each patch is averaged.
  - Weighting each map by a Gaussian (sigma 2.2 mm) around the maximum raises the correlation with the authors' table from 0.993 to 0.998. The interaction in `clean-no-interaction` then has p = 0.067, against 0.023 with the plain mean.
  - I kept "not reproduced", because the Methods describe the plain mean and I fitted the width to the authors' own table.
- **Deposited maps against raw data:** a new table applies each criterion to every source and reading.
  - On the raw BOLD alone, `figs2-cerebellum-larynx` would be partial, and `fig3b-vowel-count-map` partial or not reproduced.
  - `fig2a-vocalization-two-regions` would be partial with the double gamma response.
- **Supplementary motor area:** the stray voxel is a separate cluster in the unmasked map too, so that outcome stays partial.
- **Reliability:** maxima far from the authors' own drive both ventral larynx medians, which fall to 7.7 and 5.5 mm without them. The left dorsal larynx stays at 17.7 mm.
- **Clock:** using only the differences between conditions, the stated time origin beats the BIDS one in all 40 runs. The syllable runs of sub-14 and sub-18 still fit best 10 s later, so their clocks rest on the volume counts and the README.
- **Registration:** a figure now shows all 20 subjects and 40 runs.
- **Findings:** two new questions to the paper's authors, on how the values at the maxima were made and how the boundary was placed.

## What I corrected
- The notes said the double gamma breathing maximum was within tolerance; it is 7 mm off.
- The re-analysis counts for the vowel peaks were wrong.
- The helper reported a false cluster size for a region with no active vertices.

## What I did not do
- **R check:** R is not available here, so I did not compare the models with lmerTest or emmeans. The authors' z-scores through my model come within 3% of the six F values the paper prints for the myelin models.
- **FSL and registration spheres:** these substitutions remain, because FSL cannot be installed and the spheres are not deposited.
- **Questions for a reader:** none, as the verifier found no misreading that changes an outcome.
