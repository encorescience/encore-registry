I've revised the attempt for every point in the round-1 report and re-run it with `python tools/entry.py all entries/malfatti-2026`. It passes in 13 minutes, and every number in the conclusions comes from the final run. The record validates against the schema and the entry check reports 0 errors. Nothing is committed.

**Outcome changes**
- **fig4fh-gamma-session13: partially reproduced → not reproduced**, marked as resting on an assumption. The verifier's point that 4 of the 6 control mice have tracking and LFP on different clocks turned out to decide the claim:
  - In session 13, those four controls have the lowest gamma power around the tracking's prehension onsets (low gamma 0.29 to 0.80, mean 0.61).
  - The two controls whose clocks match are level with the Cre+ mice (1.15 against 1.17).
  - Keeping only files whose clocks are shown to match (5 Cre+, 2 controls), the genotype effect fails in all 8 readings the claims file names (low gamma difference 0.016).
  - On the files' clock it would be partially reproduced. With a normalisation over each mouse's sessions, which I've asked a reader about (below), it would also be partially reproduced on the matched files.
  - The paper's own accuracy test (Cre+ mice, before prehension) also fails, with p of at least 0.06.
- The other 33 outcomes are unchanged.

**Added or corrected**
- **Statistics:** the paper's ANOVA-type statistic is now computed as the R package nparLD does, in place of the ANOVA on ranks. I checked it against paired and Welch t on ranks, which it equals in those designs. Shapiro's test now runs on both the raw values and the model's residuals, since the paper doesn't say which.
- **Clock:** a third clock reading keeps only the files whose clocks match. The notes say that the realigned variant leaves three of the four offset controls unshifted in session 13.
- **Normalisation:** a normalisation over all of a mouse's sessions, plus absolute power, as the verifier asked. supfig7 has no significant genotype × session interaction under either. I added the question to the new `questions/malfatti-2026.yaml`; the claims file is unchanged.
- **fig4fh mouse count:** a variant with the 10 mice the paper's F(1,8) implies.
- **Video frame size:** a variant classifying prehensions with an 800 × 1080 frame, since tracked positions never pass x = 795, plus success rates per group under both frame sizes. No outcome changes. This is a new minor finding.
- **prehension-overlap:** the counts implied by the paper's percentages, against ours. The notes now say the ordering rests largely on sub-67109.
- **Text and record:** the LFP channel description, the session 5 split and the before/during window overlap are now stated as deviations. The clock finding now quotes the dandiset's description ("timestamps aligned across modalities") and gives its effect on the gamma genotype contrast. I updated the README, the summary and the helper docstrings, recorded round 1 under `verifications`, and added retries to the archive download request after one run failed on a storage timeout.

**Not done, and why**
- fig4d (theta genotype) can't be tested on matched-clock files: only one control has matching clocks in all three sessions. It isn't reproduced on any clock either way.
- The paper's per-mouse session 5 split times and the real video frame size aren't public, so I couldn't add them.
- The paper gives success rates only in Figures 1H and 4B, so there are no numbers to compare ours with.
- I couldn't check the prehension-classification port against the paper's repository in this run.
