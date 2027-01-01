I tested all 25 claims in the Brennan 2016 attempt: 7 reproduced, 8 partially reproduced, 10 not reproduced, none blocked. The entry's checks give 0 errors, the notebook runs clean in about 6 minutes, and the handover for the verifier is built. The analysis uses 23 participants, where the paper has 26.

## 1. Outcomes

"Assumed" means the outcome rests on a choice the paper leaves open.

| Claim | Outcome | Assumed |
|---|---|---|
| quiz-scores-above-chance | reproduced (24 participants) | |
| table1-roi-timecourse-counts | partial (21, 21, 16, 16, 15, 11 against 23, 22, 21, 24, 24, 24) | yes |
| predictor-correlations | partial (4 of 6) | |
| fig4-cfg-surprisal-all-rois | partial (4 of 6 regions) | yes |
| fig4-pos-ngrams-four-rois | partial (2 of 8 tests) | yes |
| fig4-cfg-node-counts-latl-lptl | partial | yes |
| fig4-mg-node-counts-four-rois | partial (LATL only) | yes |
| table1-latl-markov | not reproduced | yes |
| table1-latl-cfg | partial | yes |
| table1-latl-mg | reproduced, fragile | yes |
| table1-ratl-pos-bigram-cfg-surprisal | not reproduced | yes |
| table1-lifg-markov | partial | yes |
| table1-lifg-no-hierarchical | not reproduced | yes |
| table1-lptl-markov | partial | yes |
| table1-lptl-cfg | not reproduced | yes |
| table1-lptl-mg | not reproduced (all readings) | |
| table1-lipl-lprem-cfg-surprisal-only | not reproduced | yes |
| table1-mg-absent-outside-left-temporal | reproduced | yes |
| fig5-word-rate-localizer | not reproduced, depends on two details | yes |
| fig5-pos-bigram-posterior-temporal | reproduced (all readings) | |
| fig5-pos-bigram-fusiform | reproduced | |
| whole-brain-no-cfg-mg-effects | not reproduced | |
| fig5-cfg-surprisal-uncorrected-trends | not reproduced | yes |
| whole-brain-mg-no-clusters-liberal | not reproduced | yes |
| whole-brain-frequency-lifg | reproduced (negative effect) | |

**Region results are fragile.** I ran 2,048 combinations of the readings the paper allows. The Minimalist Grammar effect in LATL, which carries the paper's main conclusion, holds in only 4% of them.

**The Word Rate map could go either way.** It is reproduced if predictors are sampled at mid-volume, or if word frequency and prosodic breaks are also made orthogonal to Word Rate. I had fixed the main reading before seeing any outcome, so I kept it and show both alternatives.

## 2. Dataset, assumptions and questions

**Dataset problems:**
- **sub-53 (critical):** the preprocessed image is corrupt in all five snapshots, and nibabel opens it without an error. Volumes 15 to 371 could be recovered and are used.
- **README (major):** it says the preprocessed images are filtered and lack the first 10 volumes. They are not filtered and have all 372 volumes.
- **Missing images (major):** sub-38, sub-46 and sub-52 have no preprocessed image.
- **Participants (major):** these are not the paper's 26. Two scored below its quiz cut, and two women it analysed are missing.
- **Minor:** no movement parameters are deposited, and the word annotations have no data dictionary and some irregular rows.

**Assumptions:**
- I took the first reading each criterion lists.
- Predictors are sampled at the start of each volume.
- Each nested model is compared with the one a letter before it.
- A cluster needs at least 50 voxels.

**Questions for the paper's authors:**
- Was word frequency also made orthogonal to Word Rate? The reported r = -0.54 appears only if it was (-0.52, against -0.08).
- Where in the volume were predictors sampled?
- How were the regions chosen and the models set up?
- How was the 1 mm movement limit measured? By my estimate 14 of 23 participants exceed it.

**Question for a reader:** it is filed on three claims in `questions/brennan-2016.yaml`. The claims file says "only" the syntactic predictors were orthogonalised, and the paper does not say "only".

## 3. Protocol points

1. **Too many open details to cross by hand.** The protocol does not say how to combine them. I applied each setting to all regions at once and reported the share of readings per outcome.
2. **An open detail the criterion does not list** (sampling phase). I treated it as an assumption and showed the alternative as a variant.
3. **The dataset can settle a reading.** The deposited SPM files show 2 mm voxels. I used that and did not mark those outcomes as assumed.
4. **A criterion's wording conflicts with the paper's own number.** I tested it as written, showed the variant and asked a reader.
5. **Damaged files that can be partly recovered are not covered.** I used the intact part and gave results without that participant. Two reproduced claims weaken without sub-53: fusiform becomes partial and frequency in LIFG is lost.
6. **The atlas and brain mask are outside inputs, but the claims are marked `data: dataset`.** I kept that marking and listed both under `inputs`.
7. **Severity for a file whose checksum fails but which opens silently is unclear.** I rated it critical, for the verifier to review.

## 4. Runtime and failures

- The final run took 367 s, about half of it reading images. No model fit failed to converge.
- One earlier full run failed on a syntax error in a figure cell, which I fixed before running again.
- The paper's supplement was not available. Its Table S1 would settle the region centres.
- The movement estimates, the AR(1) step and the cluster statistics are my own reimplementations of SPM8's methods. The movement code was tested on known shifts and the mixed models against statsmodels, but the cluster statistics were not compared with SPM8.
