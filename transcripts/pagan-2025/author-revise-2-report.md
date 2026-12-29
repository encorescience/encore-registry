The round 2 revision of `pagan-2025-02` is finished, and no outcome changed. The verifier agreed with all 23: 17 reproduced, 3 partially reproduced, 2 not reproduced and 1 blocked. Nothing is proposed for a third round. The entry ran clean in 28 minutes, its checks report 0 errors, and the conclusions I changed match the new numbers.

## Corrected
- **`fig5d-behaviour-neural`:** I removed the sentence saying the gap from the paper's -0.73 was not in the behaviour, because the verifier was right that it is.
    - The gap comes from one session, P059 170331a. The paper's published relative weights appear to be limited to 0 to 1, which excludes that session.
    - Without it, the code's penalty gives r = -0.731, and all five seeds meet the criterion. It stays in the main result, because the Methods state no such limit.
- **Plain ridge (`ed3g-halfsplit`, `fig5d-behaviour-neural`):** "would be partially reproduced" now applies only to the claim's own seed. The text names the seeds and fixed weights that give another result, including one "not reproduced" for `fig5d-behaviour-neural`.
- **`fig5c-engineered-rnn`:** the penalty grid is now stated as an assumption. The text says where the anti-correlation fails, and that frequency is significantly positive under one seed.
- **`fig1f-irrelevant-encoded`:** the full result without rat P100 is given. The four tests are not all significant under any seed.
- **Smaller points:** I fixed the block percentage, saved-weight match, training-step time, README run times and P167 agreement. Three sentences missing from the recorded round 1 reasons were added.

## Added
- **Outputs:** the `fig5d-behaviour-neural` fits without the P059 session, the network results with the rats' penalty grid, and a cell comparing the two penalty forms with the paper's saved kernels.
- **Finding 19 (about the paper):** the limit on the published weights is not documented in the Methods or the code.
- **Findings 9 and 10:** both now point to cells that show them.
- **Round 2 record:** it covers all 23 claims. No finding is rated critical, so there were none to review.

## Not done
- **The paper's three optogenetic rats and the per-rat choice-axis angles** are shown only in figure images, so I could not compare them.
- **The test of the angles against 0** was not run, because the criterion excludes it.
- **No new reader question:** the verifier found no misreading of the paper that changes an outcome. The earlier question on `ed2g-learning-2-5-months` is still unanswered.
