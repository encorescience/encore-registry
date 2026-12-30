The attempt is finished: 26 claims, of which 11 reproduced, 7 partially reproduced, 3 not reproduced and 5 blocked. The entry passes its checks and ran clean from a fresh environment. The handover package is built, and nothing was committed or pushed. I saw no earlier attempt's results.

## 1. Outcomes

"(A)" marks an outcome that rests on a stated assumption.

| Claim | Outcome | Key numbers |
|---|---|---|
| `allen-parcel-link` | Partial (A) | Masks fit under one orientation only; left VISp has the largest response in 2 of 4 mice |
| `fig2a-r2-differs-across-areas` | Reproduced | p = 1.9e-6 (ACh), 4.4e-6 (calcium) |
| `fig2b-ap-gradient-inverted` | Reproduced | rho -0.716 (ACh), 0.575 (calcium) |
| `fig2c-face-best-predictor-ach` | Reproduced | 4 of 4 mice, p = 0.018 |
| `fig2c-face-best-predictor-calcium` | Reproduced | 4 of 4 mice, but one by only 0.0001 in R² |
| `s7-face-onset-transients` | Partial | ACh 0.726%; calcium 0.918%, above tolerance |
| `s7-locomotion-onset-transients` | Partial | ACh 0.762%, p = 0.068; calcium 1.961%, above tolerance |
| `s7-ach-transients-same-across-states` | Reproduced | p = 0.868 |
| `s7-calcium-transients-largest-at-locomotion` | Partial | 4 of 4 mice, p = 0.084 |
| `s7-ap-gradient-transients` | Reproduced | ACh rho -0.595 and -0.752; calcium not significant |
| `fig3c-ach-sustained-face` | Reproduced (A) | -0.103% to 0.121%, p = 0.042; 11 of 24 variants reproduce, 13 are partial |
| `fig3c-ach-locomotion-no-further-increase` | Reproduced | p = 0.461 |
| `fig3c-calcium-sustained` | Not reproduced (A) | The order fails in one mouse, which has one epoch |
| `s7-ap-gradient-sustained` | Partial | ACh rho -0.792; calcium p = 0.113 |
| `fig3d-ach-frontal-above-visual` | Partial (A) | 4 of 4 mice, p = 0.071 |
| `fig4a-ach-correlations-up-with-face` | Not reproduced (A) | 0 of 253 pairs |
| `fig4a-ach-correlations-down-with-locomotion` | Reproduced | 165 of 253 pairs |
| `fig4b-calcium-correlations-up-with-face` | Reproduced | 85 of 253 pairs |
| `fig4b-calcium-correlations-down-posterior` | Reproduced | 56% of posterior pairs, 7% of others |
| `fig5-coupling-up-with-face` | Partial (A) | 10 of 23 parcels; the criterion needs 12 |
| `fig5-coupling-down-frontal-with-locomotion` | Not reproduced | No parcel |
| `fig3b-ecog-desynchronization`, `fig3e-scopolamine-motor-not-visual`, `s2-ach-sensor-validation`, `s3-hemodynamic-correction`, `s8-cholinergic-axons` | Blocked, `data_missing` | |

No outcome changed over the five seeds.

## 2. Dataset, assumptions and questions

**Dataset problems**
- **Major:** three sessions the paper analysed for these mice are missing (one of grabAM06, two of grabAM08).
- **Major:** two of the six mice are missing, as are the ECoG, drug, control-mouse, sensor-validation and cholinergic-axon data.
- **Minor:** in grabAM08 11232019-spont, 263 calcium pixels in right auditory cortex are NaN, and the files do not mention it. The claims use the left hemisphere.
- **Minor:** sex is "U", and age is the same range for all four mice.

**Checks that passed:** clocks, masks and parcel traces are consistent, and no recording is deposited twice. Epoch durations match the paper's Supplemental Table 1 to about 0.1 s once the quiet period after the last run is left out.

**The assumption that matters most:** I included session grabAM07 11262019, although the claims file leaves it out.
- The claims file's reason is that the session has no air-puff table. The current draft has one, and the paper analysed the session.
- It gives grabAM07 its only matched epoch.
- Without it, `fig4a-ach-correlations-up-with-face` (66 to 69 pairs) and `fig3d-ach-frontal-above-visual` would be reproduced, and `fig3c-calcium-sustained` would be partial.
- `fig5-coupling-up-with-face` would be reproduced only if all air puffs were also removed.
- Every claim is shown with and without the session.

**Questions for the paper's authors** (in the record)
- Was the quiet period after the last run used?
- Were epochs averaged, or were a session's frames pooled?
- Were both hemispheres used for Figure 3d?
- Were air puffs with locomotion nearby left in the quiet periods?

**Differences between the paper and its code:** the code keeps that last quiet period, runs paired t-tests where the paper names LSD, and uses a filter length of 1000 where the Methods say 100.

I asked no questions of a reader.

## 3. Protocol points

1. **Outdated reason in the claims file.** The protocol does not say what to do when a draft removes the reason for a choice in the claims file's header. I followed the paper, marked it as an assumption and showed both.
2. **Mask criterion.** It does not say whether each movie must match alone or a session's two movies together. I took them together (16 of 16 sessions). Read per movie, one of 32 fails and the strict outcome is not reproduced.
3. **"Non-zero" pixels.** Pixels outside the brain are now NaN, so I counted finite, non-zero pixels.
4. **Permutation floor.** With 10,000 permutations, at least 16 of 253 pairs must reach the smallest possible p before any can pass. I kept the criterion. With 100,000, 8 or 9 pairs pass, all motor-somatosensory, and `fig4a-ach-correlations-up-with-face` would meet its criterion.
5. **`s3-hemodynamic-correction` has no criterion.** The raw movies would allow a partial look in the ACh3.0 mice. I blocked it and did not analyse it.
6. **Epoch averaging.** "Averaged over epochs and sessions" can be read in more than one way. I averaged by epoch, then session, then mouse, and showed the alternatives.
7. **Handover.** It removes conclusion cells, but my cells also print the outcome each variant would get, so the verifier will see those. I left them in, and the protocol should say whether that is allowed.

## 4. Runtime and failures

- The notebook took 225 s in the clean run, and work stopped at about 10:58 UTC, well before the limit.
- No model fit or claim test failed. A few of my own scripts crashed or had errors during development, and I fixed them before the final run.
- One thing is unexplained: in two sessions, one wheel-epoch boundary differs by 1.0 s from my port of the paper's method. The analysis uses the files' own table.

The record is `attempts/lohani-2022-02.yaml`, the entry is `entries/lohani-2022/`, and the handover package is in `executed/lohani-2022/handover/`.
