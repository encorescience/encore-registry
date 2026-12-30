The reproduction attempt on Shalamberidze et al. (2025) is finished through step 6. Of its 30 claims, 28 are reproduced, 2 partially, and none are blocked. The entry passes its checks and a clean run, and the handover package for the verifier is built. Nothing is committed, and I did not verify my own work.

## 1. Outcomes

| Claim | Paper | Here | Outcome |
|---|---|---|---|
| fz-osc-model (R², adjusted) | 0.32, 0.26 | 0.330, 0.265 | reproduced* |
| fz-osc-theta-eo | 0.33 | 0.331 | reproduced* |
| fz-osc-alpha-eo | -0.46 | -0.458 | reproduced* |
| fz-osc-eyes-open-not-closed | only eyes-open significant | same | reproduced* |
| fz-power-model | 0.28, 0.21 | 0.279, 0.208 | reproduced* |
| fz-power-theta-eo | 0.93 | 0.930 | reproduced* |
| fz-power-alpha-eo | -0.94 | -0.945 | reproduced* |
| pz-osc-model-not-significant | p = 0.055 | p = 0.060 | reproduced* |
| pz-osc-alpha-eo | -0.4 | -0.394 | reproduced* |
| pz-power-model | 0.22, 0.14 | 0.216, 0.139 | reproduced* |
| pz-power-alpha-eo | -1.04 | -1.039 | reproduced* |
| pz-alpha-eo-bayes-inconclusive | 2.44, 2.75 | 2.30, 2.76 | reproduced* |
| pz-less-variance-than-fz | 14% below 21% and 26% | 13.9% below 20.8% and 26.5% | reproduced |
| combined-osc-model | 0.37, 0.23 | 0.378, 0.244 | reproduced* |
| combined-osc-theta-fz-only | 0.39 | 0.421 | reproduced* |
| combined-theta-fz-bayes | 3.26 | 3.77 | **partially*** |
| combined-power-model | 0.38, 0.248 | 0.382, 0.248 | reproduced* |
| combined-power-theta-fz | 1.07, -1.41 | 1.069, -1.410 | reproduced* |
| combined-pz-alpha-drops-out | t = -0.8 | t = -0.80 | reproduced |
| fig3-reliability-plateau | plateau by 30 to 50% | holds, all 5 seeds | reproduced* |
| fig4a-alpha-eo-fz-correlations | -0.37, -0.31, -0.36 | -0.374, -0.308, -0.359 | reproduced* |
| table3-alpha-eo-pz-correlations | -0.34, -0.28, -0.25 | -0.339, -0.274 (p = 0.051), -0.236 | **partially*** |
| fig4b-theta-not-correlated | none of 12 | none of 12 | reproduced* |
| fig5-sign-by-frequency | positive below 8 Hz, negative above | same | reproduced |
| fig5a-8hz-follows-alpha | 8 Hz follows alpha | r = -0.038 | reproduced* |
| asymmetry-osc-model-not-significant | p = 0.107 | p = 0.088 | reproduced* |
| asymmetry-power-model-not-significant | p = 0.565 | p = 0.564 | reproduced* |
| table5-lateral-asymmetry-bis | -0.352 | -0.339 | reproduced* |
| table5-lateral-asymmetry-fffs-only | -0.396, -0.238 | -0.370, -0.236 | reproduced* |
| asymmetry-power-no-correlation | none | none of 12 | reproduced |

\* Rests on a stated assumption, because the readings of a detail the paper leaves open give different outcomes.

## 2. Dataset, assumptions and questions

**Problems in the dataset**
- **Cut recordings (major):** five cleaned files (sub-1033, 1034, 1052, 1061, 1075) lack the first 6 to 31 s of the raw file. `events.tsv` therefore does not fit them. The analysis uses the beeps in the file headers, so it is unaffected.
- **Undocumented interpolation (major):** Pz was interpolated in 41 of 51 participants and Fz in 16. In 49 participants more than 20% of sensors were interpolated, although the paper excludes people above that limit.
- **Wrong questionnaire (major, fixed in 1.1.0):** 1.0.0 says the BIS scores come from a different questionnaire (RST-PQ).
- **Minor:**
  - The TIPI score is emotional stability, the reverse of the paper's neuroticism.
  - The licence is CC0 in one file and CC BY 4.0 in another.
  - The README does not mention the excluded participants.

**Assumptions the verifier should look at first**
- **Power:** I used log power averaged over the full 60 s, which is not the claims file's first reading. I chose it because it gives nine printed coefficients that no claim tests to within 0.003. Under the first reading, seven claims weaken: five become partial and two not reproduced (`pz-power-model` and `combined-theta-fz-bayes`).
- **Oscillation asymmetry:** I used the plain difference between right and left, because the printed tables match it. With the log ratio the Methods define, both `table5` claims would not be reproduced (r about 0).
- **Fz theta:** leaving out one participant can raise its p-value to 0.138.

**Questions for the paper's authors** (recorded as findings)
- How were power and oscillation asymmetry computed?
- Which frequencies, shoulders, background fit, reference and sensors were used?
- How was the Figure 3 resampling done?
- Which JASP priors were set?

The record also lists three misprints in the paper. I asked a reader no questions.

## 3. Protocol points

1. It does not say whether printed values that no claim tests may be used to choose between open readings. I did so, and show the result under every reading.
2. "Adopt the best-supported choice" can conflict with the order in the claims file. I followed the evidence and recorded both results.
3. It does not say how to combine readings when several details are open at once. I varied them one at a time, plus a full grid to identify the power reading.
4. The severity table lists "events on different clocks" as critical. I rated the cut recordings major, because the cleaned headers hold the right times.
5. It asks for the checksum of every file read in the notebook header. With several hundred files, I print them in the data check instead.
6. Pinning the newest version conflicts with this run's instruction to use 1.0.0. I pinned 1.0.0 and read 1.1.0 only to see which problems it fixes.
7. It has no rule for a claim resting mostly on interpolated signals. I tested those claims and noted it in their deviations.

## 4. Runtime and failures

The clean run took about 5 minutes and streams 15 GB. Nothing failed in it. During development the raw-against-cleaned check first failed for five participants, which is how the cut recordings were found.
