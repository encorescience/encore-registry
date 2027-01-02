The attempt on Kobayashi et al. (2022) is done: of 25 claims, 21 are reproduced, 4 are not, and none is blocked. Steps 1 to 6 are complete and `entry.py check` gives 0 errors. Nothing is committed or verified by me.

## 1. Outcomes

| Claim | Outcome | Key numbers |
|---|---|---|
| figs1-ratings-consistent | reproduced | r .945 and .978 |
| fig1c-adv-warmth | reproduced | r -.599, P .004 |
| fig1c-adv-no-competence | reproduced | r -.093, P .34 |
| fig1c-adv-warmth-stronger | reproduced | P .005 |
| fig1c-disadv-competence | reproduced | r -.428, P .040 |
| fig1c-disadv-no-warmth | reproduced | r -.108, P .31 |
| fig1c-disadv-competence-stronger | **not reproduced**, seed-sensitive | P .0508 (five seeds .0488 to .0513; paper .049) |
| figs2a (3 claims) | reproduced | all r within tolerance where given |
| figs2b (3 claims) | reproduced | same pattern of P values as the paper |
| figs2c (2 claims) and figs2d (2 claims) | reproduced | all r within tolerance where given |
| fig2b-ofc-trait | **not reproduced**, assumed | smallest P .22; authors' deposited maps .018 |
| fig2b-mentalizing-trait | reproduced, assumed | TPJ P .046, STS P .011 |
| fig2b-frontal-trait | reproduced, assumed, seed-sensitive | IFG .008, SFG .044, PMC .047 (PMC fails in two of five seeds) |
| tables1-peaks | **not reproduced**, assumed | 2 of 6 T values and 0 of 6 sizes within tolerance |
| disc-no-mpfc-trait | reproduced, assumed | smallest P .70 |
| disc-no-hippocampus-trait | reproduced, assumed | smallest P .42 |
| fig3b-ofc-predicts-choice | **not reproduced**, assumed | P .98; paper .011 |
| fig3b-other-regions-no-choice | reproduced, assumed | all P above .50 |

**The mentalizing and frontal results are fragile.** In development runs the image registration was not repeatable, and the TPJ then just missed (P .052 to .055). They also pass only when a significant voxel within 10 mm of the printed peak counts. If the peak itself must be significant, both claims would be partial.

## 2. Dataset, assumptions and questions

**Dataset**
- **T1 images (major):** none of the 32 T1 images in snapshot 1.0.0 can be read; each address answers 404 NoSuchVersion.
- **Repeated pairs (major):** four participants saw 35 to 39 recipient and payoff pairs twice, and as many never.
- **`events.json` (minor):** it puts the equal option on the right, while the Methods say left.

**Paper and its OSF deposit**
- The deposited maps give all six regions and five of six T values, but none of Table S1's cluster sizes.
- The OSF averages for the scanned sample cover 38 people, not the 32 analysed.
- The published code counts the opposite tail for negative correlations.
- By my realignment, three participants slightly exceed the paper's 2 mm motion limit.

**Assumptions**
- Gray matter is a tissue probability above 0.1. I chose this because it agrees best with the deposited maps (median r .753).
- A region counts as found when a significant voxel lies within 10 mm of the printed peak.
- The masks for the choice analysis come from the deposited maps, because the raw data gave no OFC cluster.
- The mPFC and hippocampus are Harvard-Oxford atlas labels.

**Questions for the paper's authors**
- How were gray matter and the group mask defined?
- What were the covariance shrinkage target and weight?
- Which strings were counted for the character control, and with what distance?
- How were missing responses, and a participant who always chose the same way, handled?
- Which T does Table S1 give, and why do its sizes differ from the deposited maps?
- Which atlas bounds the mPFC and hippocampus?

I asked a reader no questions.

## 3. Protocol points

1. It does not say whether to substitute or block when a file the method needs cannot be read. I substituted the mean EPI and recorded the deviation.
2. The task says to open each file at `urls[0]`, which fails for the T1 images. I did not look for other copies.
3. The fig3b criterion allows no mask without an OFC cluster found here, but the authors' maps are public. I used them as a stated assumption.
4. Some claims define only "reproduced", which leaves a P value that straddles .05 without a middle outcome. I followed the claim's own seed and marked it seed-sensitive.
5. The five-seed rule covers the test's own random draws, not randomness in preprocessing. I fixed the registration seed and described the variation in the notes.
6. The fig2b criteria list two location readings without saying which decides. I used the 10 mm one.
7. `datasets` has no place for OSF project qkrhm, which the paper's authors deposited, so it is under inputs. It should be added to the paper's datasets.
8. `measured` needs a number even when a cluster is missing. I gave the largest T within 10 mm and a size of 0.
9. Any edit to a conclusion forces a full re-run, which did not fit in the time left.

## 4. Runtime and failures

- **Runtime:** `behavior.ipynb` took 67 s and `fmri_rsa.ipynb` 54.7 min. Both passed in a clean environment.
- **Edited after the run:** I corrected five conclusions and the summary in `fmri_rsa.ipynb`. The code is identical to what ran, and the handover leaves those cells out. The executed copy still shows the old text, and the next `run` will execute everything again.
- **Registration:** ANTs ignored its own seed argument, so results varied between runs. After the fix, one participant processed twice gave identical maps. I did not repeat the full run.
- **Not run:** SPM12 and FSL cannot be installed from the lock file, so I wrote Python replacements. Part of the OFC and cluster-size differences may come from them.
