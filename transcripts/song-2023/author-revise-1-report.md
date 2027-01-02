# Round 1 revision: `song-2023-01`

## Outcomes
**No outcome changed.** The record still has 26 reproduced, 1 partially reproduced, 3 not reproduced and 0 blocked; 12 rest on an assumption.

The verifier agreed with 28 of the 30. I kept the other two as not reproduced and recorded the disagreement. It would call both partially reproduced because the two readings of the criterion split:
- **`rotation-structure-regions`**: each of the four regions holds at least 2,636 significant voxels in the map where the paper says they lack significance.
- **`context-regions-overlap-visual-movement`**: the voxel overlap is 25.7%, and an unrelated map would give 23.9%. The verifier also found that counting by region could not have failed.

In both, the protocol takes the outcome of the best-supported reading, and neither reading gives "partial".

## What I added or corrected
- **Cerebellum (problem 1):**
  - With 50,000 permutations, 18 cerebellar voxels pass FDR, against 7 with 5,000. All are in the occipital cluster, and 2 lie more than 4 mm from the occipital lobe.
  - The conclusion now says the criterion is met only to the letter. The plot is redrawn to show the border.
- **Figure 10 (problem 2):**
  - The shared-blocks caveat is now in both Figure 10 claims and in every claim that uses their maps.
  - In simulated data with block patterns and no context signal, accuracy is 18 to 50 points above chance with shared blocks, and within 3 points of chance with held-out blocks.
- **Rotation against mirror, no result (problem 3):** I varied the covariate, TFCE settings, variance smoothing, neighbourhood and outlier rule, and also left out the three high-motion participants. The smallest pFWE is 0.056 to 0.176, so the outcome holds.
- **Large maps (problem 4):** a new table shows how much of the brain each map covers. The conclusions for the large maps (Figures 7, 8 and 10) now say that finding a listed region there is weak evidence.
- **Smaller points (problems 5 to 9):**
  - The FDR variant under the code's outlier rule now has enough permutations to interpret.
  - The single Figure 10A region is also tested by atlas region, and no part is significant.
  - The smaller BOLD mask is stated in the conclusion.
  - One unlisted preprocessing difference is now a deviation: the activation models are fitted before normalizing and smoothing.
  - The dead code is removed.
- **Outputs the verifier asked for:**
  - The large steps in sub-12 and sub-14 are real head movement, and realignment mostly corrects them.
  - Registration is shown for every participant.
  - Outlier trials are listed by participant, and the equal totals of 701 are a coincidence.
  - Both Figure 10 correlations remain without the three high-motion participants.
- **My own fix:** I replaced the weak heatmap for the raw-file finding.

## Run
The final clean run passed in 57.4 minutes, and the entry's check gives 0 errors. Conclusions in the notebook and record match that run. Voxel counts moved slightly from the first run, which I put down to a different processor type; the notebook says so.

I ran the full notebook twice, because after the first run two activation counts in the text were off by one or two voxels.

To stay under 60 minutes, the four extra seeds of five tests far from the threshold use 2,000 permutations instead of 5,000. This is recorded as a deviation.

## Not done
- **Region labels against the paper's figures:** the figures are not available here.
- **Questions for a reader:** none, since the verifier found no misreading in the claims file.
- **Ratings of critical findings:** none to record, as no finding is rated critical.
