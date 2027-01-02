## A. Outcomes

Counts are from the claims file: 25 claims, 17 behavioural and 8 imaging. The notebooks treat none as blocked. No attempt record was supplied.

"Adopted" means gray-matter probability above 0.1. "Main" means the claims file's main reading, where gray matter is the most probable tissue. For the presence claims, I call a claim reproduced only if the permitted readings agree.

| Claim | My outcome | Reason |
|---|---|---|
| figs1-ratings-consistent | reproduced | Raw ratings give r = .945 (warmth) and .978 (competence). Both are within tolerance, also when z-scored within participant. |
| fig1c-adv-warmth | reproduced | r = -.599, P = .0040; same outcome under all five seeds. |
| fig1c-adv-no-competence | reproduced | r = -.093, P = .34. |
| fig1c-adv-warmth-stronger | reproduced | Difference -.506, P = .0049. |
| fig1c-disadv-competence | reproduced | r = -.428, one-tailed P = .0395 (.037 to .041 over seeds). The two-tailed P is .059. |
| fig1c-disadv-no-warmth | reproduced | r = -.108, P = .31. |
| fig1c-disadv-competence-stronger | not_reproduced (borderline) | The difference is positive (.320), but P = .0508 at the claim's seed and .0511 with 400,000 permutations. Two of five seeds fall below .05. This differs from the printed .049 only by permutation noise (SE .0022), and the criterion has no partial outcome. |
| figs2a-adv-warmth-by-payoff | reproduced | r = -.681, -.474 and -.603, all within tolerance; P ≤ .025 under every seed. The 14-6 payoff also matches the printed value. |
| figs2a-adv-no-competence-by-payoff | reproduced | P = .30, .40 and .34. |
| figs2a-adv-warmth-stronger-by-payoff | reproduced | P = .0017, .0135 and .0034. |
| figs2b-disadv-competence-by-payoff | reproduced | r = -.279, -.440 and -.517; P = .117, .034 and .017, the reported pattern. |
| figs2b-disadv-no-warmth-by-payoff | reproduced | P = .43, .30 and .27. |
| figs2b-disadv-competence-stronger-by-payoff | reproduced | All three differences have the right sign. P = .024 for 5-20 (.024 to .026 over seeds). |
| figs2c-equity-warmth-competence | reproduced | r = .575 and .511. P is below .05 in one and two tails. |
| figs2c-equity-no-difference | reproduced | P = .36. |
| figs2d-equity-by-payoff | reproduced | All four r are within tolerance. The largest two-tailed P over seeds is .043. |
| figs2d-equity-no-difference-by-payoff | reproduced | P = .29 and .45. |
| fig2b-ofc-trait | not_reproduced | Smallest corrected P within 10 mm is .21 to .24 (adopted) and .42 (main). No raw-data reading in cell 10 goes below .073. The authors' deposited first-level maps do give the cluster (P = .018). |
| fig2b-mentalizing-trait | partially_reproduced | Reading (b), a cluster within 10 mm, finds both regions under adopted and main. Reading (a), the peak inside a cluster, finds only the STS under adopted and neither under main. TPJ also fails with nonlinear normalisation (.097), and STS with training-run covariance (.068). |
| fig2b-frontal-trait | partially_reproduced | Reading (a) finds one or two of three regions. Reading (b) finds three under main, but under adopted the PMC is lost at two of five seeds (P = .045 to .053). |
| tables1-peaks | not_reproduced | There is no OFC cluster, so "all six clusters found" fails. No cluster size is within tolerance, and at most three T values are. |
| disc-no-mpfc-trait | reproduced | Main reading: smallest P is .70, with no significant voxel in region (a) or (b). |
| disc-no-hippocampus-trait | reproduced | Main reading: smallest P is .40 (right) and .98 (left). |
| fig3b-ofc-predicts-choice | not_reproduced (weak test) | Mean z = .016, corrected P = .98. P is at least .82 under every reading with an OFC mask. The masks come from the authors' maps, because the raw data gave no OFC cluster. |
| fig3b-other-regions-no-choice | reproduced | All five corrected P are at least .63 in the main reading. This is weak support, since the same pipeline detects no choice effect anywhere. |

## B. Problems

1. **[affects a conclusion] The adopted reading is not the claims file's main reading** (`fmri_rsa.ipynb` cells 10, 11, 13, 16, 18, 20).
   - The criterion names "most probable tissue" as the main reading and the fixed threshold as a variant. The notebook swaps them for the presence claims but keeps the original for the absence claims.
   - The choice was made by agreement with the authors' own output maps. This is disclosed, and not based on which regions pass.
   - It changes the detail for TPJ, STS, SFG and PMC. It does not change the OFC or Table S1 outcomes.

2. **[affects a conclusion] An unstated signal mask may remove OFC voxels** (`rsa.participant`, `signal = mean > 0.3 * median`).
   - Voxels below 30% of the median brain EPI signal are dropped from gray matter and from every searchlight.
   - This is the author's own choice. It is not in the paper, the claims file, the docstring's assumptions or the notebook text, and no alternative was run.
   - It matters most in the OFC, where signal is 0.64 of the brain median and 0.22 in the lowest participant (cell 6).

3. **[affects a conclusion] The OFC failures cannot be separated from the missing T1 images** (cells 3, 13, 14, 29).
   - Gray matter and normalisation come from an EPI-to-template registration, and maps reach MNI space by an affine alone.
   - Agreement with the deposited maps is .75 over gray matter but .56 near the OFC peak. The mean z there is .0125, against .0524 in the deposited maps.
   - Fitting each map to its deposited map does not rescue the result (P = .186), so position alone is not the explanation.
   - Both OFC outcomes should be stated as failures of this substitute pipeline, not as evidence against the paper.

4. **[affects a conclusion] fig3b uses masks the criterion does not provide for** (cells 26 to 31).
   - The criterion says the test cannot be run as the paper has it without an OFC cluster found here. The notebook uses clusters from the deposited maps instead.
   - I find this reasonable, and closer to the paper than a sphere, and it is stated.
   - However, the neural RDMs come from a pipeline that shows no trait signal in that OFC region. The region has a median of 16 native voxels and a minimum of 8.
   - Masks are placed by the affine only. Nonlinear placement was not run.

5. **[affects a conclusion] One outcome sits on the 0.05 line** (`behavior.ipynb` cell 23, fig1c-disadv-competence-stronger). The long-run P is .0511. The write-up should say that the number matches the paper while the threshold is missed.

6. **[does not affect a conclusion] The notebook's own timing check does not come out clean** (cells 4 and 6).
   - Cell 4 says a clock mismatch would make the hand-area effect peak away from 0. It peaks at -2 s (t 3.35, against 2.91 at 0), in 23 of 32 participants.
   - Slice order does not explain this. `task-DG_bold.json` lists descending times, so dorsal slices are acquired early, which would push the peak the other way.
   - Early motor preparation is a possible cause. No GLM with shifted onsets was run, and the markdown does not comment.
   - The stored onsets are what the paper's method calls for, and the maps agree well with the authors'.

7. **[does not affect a conclusion] The "derivative" reading is close to a derivative-only analysis** (`rsa.searchlight`, `out[2]`).
   - Derivative coefficients are added without scaling. In my synthetic design the derivative regressor's norm is about 0.28 of the canonical one, so its coefficients are noisier and can dominate.
   - This fits its .083 agreement with the deposited maps. It is a poor test of open detail (4), although the OFC is absent there too.

8. **[does not affect a conclusion] Extra significant regions are not reported** (cells 10 and 16). The figure for z = 18 and z = -14 shows significant posterior midline clusters in the raw-data maps that are absent from the deposited maps. The notebook never lists clusters outside Table S1.

9. **[does not affect a conclusion] Variants were run only one at a time.** Training-run covariance also agrees better with the deposited maps than main does (28 of 32), but it was never combined with the adopted gray matter.

10. **[does not affect a conclusion] The claims file misses a rule in the authors' code.**
    - Method B describes pooling trials. `choicecorr_permutation.m` keeps one choice per participant, recipient and payoff, so repeats overwrite.
    - The notebook follows the code and also shows every trial counted. I read the code and confirm this. No outcome changes.

11. **[does not affect a conclusion] The claims file was written without opening the OSF data folder.** It therefore does not anticipate the 32 deposited maps, which bear on detail (5) of fig3b.

12. **[does not affect a conclusion] Three participants exceed the paper's 2 mm motion limit in this realignment** (cell 6: 2.73, 2.06 and 2.21 mm). They are kept, as in the paper's sample. The notebook prints this but does not discuss it.

**Checks that passed**
- **Synthetic tests:**
  - TFCE matches a brute-force version.
  - The permutation maximum matches the TFCE map.
  - Family-wise error under the null is .067 for the group test and .06 for the choice test (150 simulations each).
  - The crossnobis distance, shrinkage weight and partial Spearman match direct calculation.
  - The GLM recovers planted coefficients (slope 1.003), and the choice test finds a planted effect.
- **Leakage:** I found none. Distances are cross-validated over runs, and the pooled residual covariance is a reading the claims file allows.
- **Archive:**
  - All 32 T1 images return 404 at both pinned and unversioned addresses. For the one participant I listed, the bucket holds no T1 version at all.
  - The git-annex log lists only that same bucket, and the OSF project has no T1 images.
  - The notebook's statement is correct.

## C. What I could not check

- **Protocol and archive pages.** `docs/protocol.md` and `docs/archives/` were not in my directory, so I worked from the instructions in the request.
- **Registration and real-data fits.** I did not run ANTs or any real image. Per-participant overlays of the EPI, the gray mask and the OFC peak would help.
- **Effect of the 0.3 signal mask.** Needed: OFC voxels lost per participant, and the OFC result without the mask.
- **Whether the OFC neural RDMs carry trait signal inside the fig3b mask.** Needed: the trait correlation averaged over the same native voxels, for all six regions.
- **Sensitivity to timing.** Needed: agreement with the deposited maps, and the OFC P, with onsets shifted by -2 s.
- **Regions outside Table S1.** Needed: a full cluster table for the adopted, main and deposited maps.
- **Seed stability of the main reading.** Needed: five seeds for the presence claims. Cells 13, 16 and 18 use one seed each, with P as close as .047.
- **The on-screen text behind the character counts.** Only two of the 20 lines are printed in the paper. The rest are a stated assumption.
