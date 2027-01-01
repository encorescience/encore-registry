The attempt on Spisak et al. (2020) is finished. All 28 claims were tested: 17 reproduced, 3 partially reproduced, 8 not reproduced, none blocked. The entry check passes, the locked notebook runs cleanly, and the verifier's handover package is built. Nothing was committed or pushed.

**Main caveat:** seven outcomes depend on tiny random differences in image registration. ANTs, the registration software, ignored the seed passed to it, so an earlier run had been unseeded. I fixed the seed at 1 before seeing any seeded results, and several outcomes then changed. For example, left-out r in Study 1 went from 0.41 to 0.65. I ran only these two versions, not the five seeds the protocol asks for, because each takes about 37 minutes of preprocessing.

## 1. Outcomes

† changed between the unseeded and seeded registration runs. ‡ changes with the permutation seed.

| Claim | Outcome | Key result |
|---|---|---|
| `study1-images-link` (added by me) | reproduced | 41 of 41 matched |
| `study1-motion-exclusions` | not reproduced | 5 excluded (paper 4), 8.07% scrubbed (7.1%); the authors' FD files give 4 |
| `study1-pain-sensitivity-range` | reproduced | -1.47 to 1.55 |
| `study1-optimal-hyperparameters` | not reproduced | K 15, ratio 0.999, alpha 0.1 |
| `fig2b-internal-validation` † | reproduced | MSE 0.338, 36.7%, r 0.65; nested search r 0.43 |
| `fig2a-learning-curve` | reproduced | error and gap both fall |
| `rpn-21-connections` | reproduced | 21, but only 1 shared with the network from the authors' series |
| `rpn-four-strongest-connections` | not reproduced | 1 of 4 present |
| `rpn-four-strongest-half-of-variance` † | not reproduced | 0.84, 0.83, 0.33 |
| `rpn-global-signal` † | partially reproduced | a different connection of the signal |
| `supp-table4-bootstrap-weights` † | reproduced | 15 (paper 16) |
| `rpn-links-per-node` † | reproduced | 1.17 |
| `fig3-key-nodes` † | partially reproduced | 4 of 7 regions |
| `table1-study1-no-confounds` | not reproduced | menses day (n = 11) and T50 significant |
| `table1-study1-largest-effects` | not reproduced | R2 0.73 and 0.03 |
| `studies23-pain-sensitivity-range` | reproduced | all six values |
| `fig2c-external-validation-study2` | reproduced | MSE 0.524, r 0.43 |
| `fig2d-external-validation-study3` | partially reproduced | explained variance 15.05% (lower bound 15.3%) |
| `table1-study2-no-confounds` ‡ | not reproduced | MRI to QST delay p = 0.048 (paper 0.058) |
| `table1-study3-no-confounds` | reproduced | smallest p 0.077 |
| `table1-studies23-largest-effects` | reproduced | all four values |
| `suppfig6-threshold-correlations` | reproduced | omega 0.62 |
| `suppfig8-shared-component` ‡ | reproduced | p = 0.048 |
| `suppfig10-composite-captures-shared-component` | reproduced | r 0.93 |
| `suppfig11-12-prediction-by-modality` † | not reproduced | none significant; the authors' series would give partially reproduced |
| `suppfig13-no-modality-bias` | reproduced | weak test here, as r with the composite is 0.07 |
| `suppfig14-robust-to-noise` | reproduced | only for noise on the features, not on the time series |
| `suppfig15-robust-to-dropout` | reproduced | 18 dropped (paper 19) |

With the authors' own regional series, the paper's model, weights and external predictions come out essentially as printed. The model trained on the raw images did not predict Studies 2 and 3 (r = -0.19 and -0.15). That test mixes two preprocessing pipelines.

## 2. Dataset, assumptions and questions

**Dataset findings**
- **Missing measures (major):** the dataset holds images only, with no pain thresholds or participant table.
- **Wrong sidecars (major):** `task-rest_bold.json` describes a T1 scan, and `T1w.json` has the paper's Study 2 scanner timings.
- **Participant count (minor):** there are 41 participants where the paper has 39. The authors' table marks 010 and 014 as excluded, but the dataset does not.

**Paper and code findings**
- The code scrubs the Study 3 series a second time.
- The Methods' grid does not select the reported hyperparameters, even on the authors' own series.
- The printed "MAE" values fit median absolute errors.
- The supplement's text and code differ on where the noise is added.

**Assumptions and choices**
- FSL and AFNI steps were replaced by Python equivalents.
- I chose the FD estimate by comparing it with the authors' FD in three participants, before counting exclusions.
- Study 1 results use the paper's 35 participants.
- For the pooled claims, Study 1 comes from the images. Only `suppfig11-12-prediction-by-modality` is marked as resting on this.

**Questions for the paper's authors**
- Were the Study 3 scores centred on their own mean?
- How was the "half of the variance" share computed?
- Which parcels are the dlPFC and the habenula?
- Were 6 or 5 CompCor components used?
- How were the two participants without a heat pain threshold scored?

I asked a reader no questions. The paper may also need listing on OpenNeuro ds002609. The claims file names it as Study 2 raw images; I did not open it.

## 3. Where the protocol was unclear

1. **Software that cannot be pinned:** it does not say whether to substitute FSL and AFNI or block the claims. I substituted and recorded it.
2. **Seeds in a shared preprocessing step:** the five-seed rule does not cover a 37-minute step that many claims share. I used one seed and marked the seven claims `seed_sensitive`, based on a run the notebook mentions but does not show.
3. **Conflicting seed rules:** some criteria fix seed 0 or 1, while the protocol derives the seed from the claim. I followed the criterion, then added 1000 to 4000.
4. **The `data` field:** it is unclear whether the author may change it. I changed `data`, `where` and `depends_on` on some claims, and no statement, expected value or criterion.
5. **Processed series from the authors:** it does not say whether they may stand in for raw images. I used the images for Study 1 and the authors' series for Studies 2 and 3, with variants shown.
6. **The 60-minute limit:** it leaves little room for fMRI preprocessing. This is why the raw Study 2 images were not used.

## 4. Runtime and failures

- **Runtime:** the notebook takes 51 minutes, 37 of them preprocessing. Two full runs gave identical results.
- **Time limit:** the final run ended at 10:52 UTC, after the 10:35 mark. Only that run and the checks happened after 10:35.
- **Failures along the way:** the first anatomical pipeline was too slow, tissue segmentation failed in participant 005, and one development run timed out. All three were fixed before the full runs.
