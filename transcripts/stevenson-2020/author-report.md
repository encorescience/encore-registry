The attempt on Stevenson et al. (2020) is finished: of 38 claims, 29 are reproduced, 3 are not reproduced and 6 are blocked for missing data. The entry passes its checks and runs cleanly, and the handover package is built. Nothing is committed.

## 1. Outcomes

| Claim | Outcome | Key result |
|---|---|---|
| table1-groups-matched-at-baseline | reproduced | smallest p 0.2335; 22 of 22 means fit |
| ws-diet-score-below-norm | reproduced | 0.72 s.d. |
| table2-breakfast-energy-higher | reproduced | Group F = 227.7 |
| table2-breakfast-volume-same | reproduced | all p ≥ 0.227 |
| glucose-rises-across-breakfast | reproduced | +1.84 mmol/l |
| table2-glucose-change-same | reproduced | all p ≥ 0.150 |
| hunger-fullness-thirst-change-across-breakfast | reproduced | all p < 0.001 |
| table2-hunger-fullness-thirst-change-same | **not reproduced** | fullness differs by day, p = 0.020 |
| table2-breakfast-evaluations-same | reproduced | all p ≥ 0.16 |
| mood-arousal-no-group-differences | **not reproduced** | alertness Day by Group, p = 0.047 (marginal) |
| anthropometrics-stable-across-days | blocked | no Day 8 or Day 29 values |
| compliance-with-intervention | blocked | no such columns |
| table2-diary-intake | reproduced | energy p = 0.019 (paper 0.003) |
| table2-diary-macronutrients | reproduced | protein p = 0.0086, fat p = 0.00024 |
| wl-rating-type-main-effect | reproduced | F = 78.01 (paper 78.01) |
| wl-three-way-interaction | reproduced | F = 3.555 (paper 3.56) |
| wl-no-other-effects | reproduced | smallest p 0.155 |
| fig1ef-wanting-liking-interaction | reproduced | F = 5.80 (paper 5.81) |
| wl-other-pairs-no-interaction | reproduced | p = 0.196 and 0.131 |
| fig1f-ws-group-day1-vs-day8 | reproduced | F = 6.59 (paper 6.59) |
| fig1e-controls-unchanged | reproduced | p = 0.377 |
| fig1ef-day8-group-difference | reproduced | F = 8.11 (paper 8.11) |
| day1-no-group-difference | reproduced | p = 0.763 |
| ws-group-day8-equivalent-decline | **not reproduced** | 27.5 against 18.9, p = 0.0042 |
| prebreakfast-lower-ratings-ws | blocked | no pre-breakfast ratings |
| prebreakfast-no-group-interactions | blocked | no pre-breakfast ratings |
| energy-covariate-enlarges-effects | reproduced | larger under every reading |
| table3-hvlt-day8-retention | reproduced | F = 4.72, p = 0.032 |
| digit-span-day8-same | reproduced | p = 0.225 |
| table3-hvlt-day29-retention-same | reproduced | p = 0.363 |
| digit-span-day29-same | reproduced | p = 0.409 |
| table3-hvlt-scores | blocked | no trial scores |
| memory-and-craving-questionnaires-same | blocked | no such columns |
| appetitive-control-score | reproduced | 9.46 and -3.49 |
| hvlt-appetitive-correlation-all | reproduced | rho = 0.249 |
| fig2b-correlation-ws-group | reproduced | rho = 0.458 |
| fig2a-no-correlation-controls | reproduced | rho = 0.0095 |
| correlations-differ-between-groups | reproduced | Z = 2.42 or 2.35 |

The third failure is a sentence in the Discussion that the paper's own Results contradict. None of the three bears on the paper's main findings.

## 2. Dataset, assumptions and questions

**Data problems**
- **Missing measures (major):** the workbook has no raw pre- and post-breakfast ratings, HVLT trials, later body measurements, compliance data or questionnaires.
- **Labels (minor):** no column is described, change scores run in different directions, and Day 8 thirst carries the Day 1 name.
- **Suspect values (minor):**
  - Subject 80 has a digit span of 0 on all three days.
  - Subject 69 has an impossible activity value.
  - Subject 78 may have exchanged ratings on Day 8.
- **Mismatches with the paper (minor):** diary energy means differ from Table 2, and 30 of 105 participants fall outside an inclusion criterion on Day 1 values.

**Paper problems**
- Table 2's breakfast evaluations for the WS-diet group match the data only without subject 7. I found this by a search made after seeing the mismatch.
- The appetitive control score is described in the order that gives the opposite sign to the printed means.
- One confidence bound in Table 1 has two digits exchanged.

**Assumptions:** no outcome rests on one, because all readings that could be run agreed or the criterion settled the choice.

**Questions for the paper's authors:**
- How was HVLT retention computed?
- What was bootstrapped in the ANCOVAs, and how?
- Which day's energy intake was the covariate, and in which analyses?
- Which tests were used for mood and arousal, and for fullness across days?

**Questions to a reader:** none.

## 3. Protocol points

1. **Statistics that contradict the text.** No finding kind fits a paper whose stated result disagrees with its own deposited data. I used `other`, about the paper.
2. **Marginal absence claims.** One of eight uncorrected tests at p = 0.047 forces "not reproduced". I followed the criterion and called it weak evidence in the notes.
3. **Partly testable value tables.** The protocol does not say what to do when 2 of 22 expected values can be computed. I blocked the claim and reported the two values.
4. **Open details that change nothing.** It is unclear whether these need a `methods_unavailable` finding. I recorded one combined finding.
5. **Bootstrap seeds.** The five-seed rule asks for the range of the measured value, but here only the interval varies. I gave the range of the interval bounds.
6. **Severity of a wrong session label.** The table lists data under the wrong session as `critical`, but here the column's position shows the error. I rated it `minor`.
7. **README out of step.** It says the example records and protocol files come from a separate repository, while the prompt treats them as local. They were present, so I used them.

## 4. Runtime and failures

The notebook runs in 25 s, and the whole attempt took from 05:10 to 05:21 UTC. No analysis or entry check failed. While viewing the example files, a few commands failed because the shell was in another folder, and I re-ran them.
