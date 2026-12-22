No outcome changed in this revision. The verifier agreed with all 18: 13 reproduced, 1 not reproduced (dyad-composition-no-effect) and 4 blocked. The entry passes its checks and ran cleanly twice; the second run, after the text edits, gave the same numbers as the first. Nothing is committed.

**What changed**
- **Ratings claims (the three ratings-* claims):** these no longer rest on an assumption, so I removed `assumed: true`. The paper's own saved model, `Data/behavioral/mod_full_IDint.rds`, has a random intercept for each of 59 participants (IDs 4 to 62), including the 8 the paper excluded. So fitting all 59 was the paper's own choice. The notebook now reads that file, and finding 2 says this.
- **dyad-composition-no-effect:** this stays not reproduced, as the claims file's criterion gives it. I added a question for a reader in `questions/bierlich-2024.yaml`: should the claim be judged on TFCE, since the paper's scripts and all its saved outputs for this analysis use TFCE? Under TFCE the claim would be reproduced.

**What I added**
- **Comparison with the paper's corrected-p maps (verifier point 3):** new cells (`check-deposited-p`) in notebooks 1 and 2 compare my corrected p with the paper's saved maps, cluster by cluster, for five tests. Counting cluster mass as the sum of t, every cluster is within 0.032 and on the same side of 0.05. The other definition (sum of t minus 3.1) is off by up to 0.21. The borderline clusters agree too: right MFG is 0.046 here and 0.045 in the paper's map. The saved cluster summaries list the same clusters with the same sizes.
- **Which head-IPS column (point 4):** the notebook now prints the lines of `conv_brms.R` that make `sync_head_m` the companion study's outcome and name `sync_head_h` the hobbies conversation. Every reading now runs under all five seeds and none gives a cluster. The closest is p = 0.053 for the hobbies column.
- **Demographics check:** the notebook prints the columns of `rapport_preprocessed.csv` and `perceived-synchrony_preprocessed.csv`. Neither holds age, IQ or AQ, which confirms the two Table 1 claims are blocked.
- **Four new pinned files:** the saved ratings model, `conv_brms.R` and the two CSVs, all from the same OSF project.

**What I corrected**
- Clusters now count as significant at p < 0.05, as the claims file says, instead of p ≤ 0.05. No value is exactly 0.05, so nothing moved.
- A p-value printed as "0.050" is actually 0.0498.
- The notebook headers now all say "of 4" (point 7). Runtimes, the README and the summary table are updated.
- The verification round is recorded under `verifications` in the attempt record, with the verifier's reasons and my responses.

**What I did not do**
- I did not change any claim, as the instructions require. Point 1 went to the reader as a question.
- Points 5 and 6 needed no fix beyond the threshold change above.
- No finding is rated critical, so there was nothing for the round-2 findings review.
