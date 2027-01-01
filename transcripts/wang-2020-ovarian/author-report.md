The attempt on Wang et al. 2020 is finished and handed over: of 25 claims, 13 are reproduced, 11 are not, and 1 is blocked. The final clean run passed, the entry's checks gave 0 errors, and nothing is committed. **One notebook sentence is slightly out of date** (see "Runtime and failures").

## 1. Outcomes

| Claim | Outcome | Key numbers |
|---|---|---|
| demographics-age-no-difference | reproduced | p .298 |
| fig1-prog-higher-in-lp | reproduced | 68.2 vs 135.1 pg/ml, p .048 |
| fig1-e2-similar | reproduced | p .233 |
| tab3-e2-prog-correlated | reproduced | r .336, p .018 |
| panas-no-difference | blocked | data missing |
| tab2-bisbas-no-group-difference | reproduced | p .648 to .744 |
| tab3-subscale-intercorrelations | reproduced | r .494, .527, .444, .287 |
| tab3-prog-bas-drive-trend | reproduced | r -.267, p .067 |
| tab3-no-other-hormone-correlations | reproduced | smallest p .170 |
| fig2-prog-moderates-e2-bis | reproduced | F 4.494, p .040; lost if any one of six women is left out |
| fig2-conditional-e2-bis-tendencies | reproduced | .348, -.232 |
| no-other-bisbas-moderation | reproduced | p .390 to .806 |
| rsfc-no-group-difference | reproduced* | every corrected p above .9 |
| tab4-prog-rsn-parietal-positive | not reproduced* | T 1.06, 0.94 |
| tab4-e2-vta-ifg-negative | reproduced* | 127 voxels, T -5.91; 20 negative clusters where the paper lists 1 |
| tab4-e2-rsn-negative | not reproduced* | smallest corrected p .328 |
| tab4-opposite-hormone-parietal | not reproduced* | T 0.94, -2.90 |
| tab5-bas-drive-vta-reward | not reproduced | no reading finds it |
| tab5-bas-reward-rsn-negative | not reproduced | no reading finds it |
| tab5-bis-rsn-dlpfc-positive | not reproduced | no reading finds it |
| tab5-bis-rsn-thalamus-putamen | not reproduced | no reading finds it |
| bas-vta-bis-sn-dissociation | not reproduced | neither parent claim holds |
| fig3-prog-vta-ofc-negative | not reproduced* | zero-order r -.069, 95% CI -.359 to .232, which includes the printed -.283 |
| fig4-prog-moderates-e2-sn-dlpfc | not reproduced | F .071, p .791 |
| fig4-conditional-e2-sn-dlpfc | not reproduced* | .0014, -.0139, neither significant |

\* Rests on an assumption about a method the paper leaves open. The imaging claims use 44 women, not 49.

## 2. Dataset, assumptions and questions

**Dataset problems**
- **Critical:** sub-223 and sub-232 hold the same functional and T1 recordings, with very different hormone levels. Nothing shows whose they are.
- **Major:** defacing zeroed part of the front of the brain in sub-117, sub-121 and sub-238.
- **Major:** the PANAS scores are missing.
- **Minor:**
  - 26 of 49 runs started outside the stated 12:00 to 19:00.
  - The voxel size and field of view differ from the paper.
  - `participants.json` describes columns that do not exist, and the task name is wrong.

**Assumptions**
- The voxel threshold is .001, normalisation uses the T1 image, and the hormone regressions control for age and the other hormone.
- A region pair's strength is the mean of the seed's map over the target.
- The five women with damaged or shared images are left out. The shared pair was excluded before I saw any image result, the three cut runs after a first look.
- The threshold matters most for tab4-e2-rsn-negative: at .005 it would be partially reproduced.

**Questions for the authors**
1. Which cluster-forming threshold was used?
2. Which normalisation, template and voxel size?
3. Which covariates went into the hormone regressions and the group comparison?
4. How was the strength of a region pair measured?
5. Which woman does the shared recording belong to? This one is not a separate question in the record; the finding says only that the owner is unknown.

The record also notes that Table 3 pairs a partial r with a zero-order p, and that one S2 Table effect is .365 where the data give .348. I asked no reader anything.

## 3. Protocol points

1. It does not say what to do when a duplicated recording's owner is unknown. I left both women out and showed the alternatives.
2. It has no guidance on images damaged by defacing. I excluded those runs and showed the results with them.
3. Five seeds are not feasible for a 50-minute pipeline. I ran one seed in full and a second on two participants.
4. It has no seed rule for steps shared by several claims. I used the paper key plus "registration".
5. The claims file fixes the threshold, but the printed tables do not settle it. I marked the affected outcomes as assumed.
6. It does not cover a claim whose parent claims fail. I marked it not reproduced, not blocked.
7. The choice of participants is a reading the claims file does not foresee. I reported it alongside the others.
8. Any wording change forces a full rerun, which is hard to fit with checking conclusions against a long run. I worded the image conclusions approximately and put exact values in the record.
9. The one-hour limit is tight for 49 participants under three normalisations. I ran registrations at 2 mm.

## 4. Runtime and failures

- **Runtime:** the final run took 2,982 s (50 minutes) on 4 CPUs.
- **Unseeded registrations, now fixed:** the first clean run showed that antspyx 0.6.3 ignores its `random_seed` argument. I seeded the registrations and the tissue segmentation properly. Repeating those steps on one participant then gave identical results, but the full pipeline ran only once with the fix. Every deciding outcome matched the two earlier, unseeded runs.
- **Out-of-date sentence:** the notebook's conclusion for tab4-e2-rsn-negative says all six readings at .005 would be partially reproduced. In the final run five are partial and one is fully reproduced. The outcome does not change and the record has the correct count, but there was no time for another run. The revision should fix it.

The attempt record is `attempts/wang-2020-ovarian-01.yaml`, and the verifier's files are in `executed/wang-2020-ovarian/handover/`.
