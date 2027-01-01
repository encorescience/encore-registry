I answered every point in the round-2 report, and no outcome changed. The result stays at **19 reproduced, 10 partially reproduced and 26 not reproduced**, with nothing under `proposed`. The verifier agreed with all 55 outcomes.

I re-ran the whole entry; both notebooks passed, and every earlier number came out the same on a different processor. The entry check gives 0 errors, and nothing is committed.

## What I added or corrected
- **Table 1 mismatch:** the README, Summary, sample description and every sample deviation now say that no 17 of the main sample's boys with ADHD fit Table 1.
    - **Cause:** even their 17 lowest K-SADS-PL scores average 15.0, while the paper prints 14.4.
    - **Why I kept the sample:** it follows the paper's stated criteria. The wide sample can't reach 14.4 either (at least 14.5), so the paper may have scored the interview differently.
- **Share of Table 1-like samples showing each effect:** this is now given under all seven behavioural ANOVA claims, whichever way it points. For the A-prime Reward effect it is only 3.5 to 4.0%.
- **Fragile "reproduced" outcomes:** the README and Summary now name `aprime-reward-main-effect` and `fig3c-mfg-group-difference-without-feedback` as weaker than the label suggests.
- **Table 4 mask wording:** the unsupported "signal loss" explanation is gone. A new output shows how much each mask covers around every peak.
- **Dataset statements:**
    - The README no longer says response times agree with the sidecar, which gives no range for them.
    - Trial counts are now checked in the notebook.
    - The `ADHD_diagnosis` definition and the two papers the dataset names are now printed.
- **Smaller text fixes:** I corrected the run times and noted that sub-67's misplacement is milder. Finding 1 now includes the K-SADS-PL mismatch.

Round 2 is recorded under `verifications` for all 55 claims. No finding is rated `critical`, so there were none to review.

## Not done, and why
- **K-SADS-PL download finding:** I kept it at `major`, though the verifier said `minor` was also defensible. That table decides the groups, and the archive doesn't serve it.
- **Question for a reader:** none added, as the verifier found no misreading of the paper.
- **The paper's actual boys and a comparison with SPM8:** neither can be settled here.
- **Run after the last edit:** I corrected the run times in `README.md` and `entry.yaml` after the re-run, so the next `run` will execute everything again.

**Time limit risk:** `registration_seeds.ipynb` took 58 minutes this time, against 39 before. That is close to the 60-minute limit, so a slower machine could go over it.
