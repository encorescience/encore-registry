No outcome changed in round 2, and I proposed no changes, so a third verification round has nothing to review. The verifier agreed with all 21 outcomes: 9 reproduced, 8 partially reproduced, 3 not reproduced and 1 blocked.

I re-ran the entry with `entry.py all`. Both notebooks passed, in 44 and 29 minutes, and the entry check gives 0 errors. Apart from timings and the outputs added this round, every number is the same as before.

**Corrected**
- **BMI (`table1-bmi`):** the notes now say eleven of twelve means are within 0.5 kg/m2 of the paper's. Men of 70+ years are 0.57 below.
- **Discussion sentence on DET and LAM:** cell 55 no longer says the Discussion contradicts the Results. I reworded finding 15 instead of withdrawing it, because the sentence can be read as lower values or as a smaller spread. It is now rated `other`, not `paper_inconsistency`.
- **Interaction of age and sex:** cell 31 and the notes now name all four selections of subjects under which DET loses significance.
- **Subject 0686:** it is now described as having early beats throughout on a regular background, not an irregular rhythm.
- **Other wording:** I corrected cells 66 and 79, the Summary's comparison with Table 1, and the round 1 response on the wavelet. A small wavelet effect on the group comparisons is no longer ruled out.
- **Caveats:** the README and Summary now show how the four seed-dependent outcomes vary. The Theiler window is listed as a deviation on all 14 claims that use DET or LAM.
- **Round 1 reasons:** I added the verifier's remarks that had been left out.

**Added outputs**
- p-values for the effect of sex with a Theiler window equal to the delay (DET 0.082).
- The difference from the paper for each BMI mean.
- The mean and spread of SDNN, RMSSD, DET and LAM by age group.
- Decoded sex and age labels for the duplicated recordings.
- The project page's own wording behind findings 1 and 3 to 5.
- Run times for both notebooks.

**Recorded**
- Round 2 is under `verifications`, including the verifier's agreement that finding 1 is `critical`.
- The possible misreading of the Discussion is now a question for a reader in `questions/calderon-juarez-2023.yaml`. The claim itself is unchanged.

**Not done**
- **Theiler window:** the round 1 question to a reader has no answer yet. A window equal to the delay would change `fig4-det-few-differences`, `table2-sex-main-effect` and `fig6-lower-bmi-nonlinear`.
- **16-tap wavelet:** I did not run more seeds. Three more would bring the main notebook to about an hour, the limit, and it decides no outcome.
- **Methods the paper leaves open:** only its authors can settle the test direction, input series, Bonferroni family, sums of squares and form of the regression.
