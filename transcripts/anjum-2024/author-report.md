The attempt on anjum-2024 is finished and ready for verification. All 38 claims have an outcome: 17 reproduced, 9 partially reproduced, 3 not reproduced and 9 blocked. The clean run from the locked environment passes, `entry.py check` gives 0 errors, and the handover is built.

**Main caution:** a reproduced LEAPD claim here means the paper's procedure gives the paper's number. It does not show that the index measures cognition. The paper chooses electrodes and parameters on the same participants that test them:

| Search and scores | LOOCV or held-out rho with MoCA |
|---|---|
| Paper's procedure, true scores | 0.656 |
| Same search repeated on shuffled scores (10 shuffles) | 0.60 to 0.72 |
| Search kept inside the training folds, true scores | 0.22 |

The paper's out-of-sample test speaks to this, but its 32 participants are not in the dataset.

## 1. Outcomes

A = rests on an assumption; S = changes with the random seed.

| Claim | Outcome | Key numbers |
|---|---|---|
| methods-impairment-counts | reproduced | 53, 11, median 26 |
| table1-moca-lower-in-pd | reproduced | 24.31 vs 26.67, p = 0.0002 |
| fig2a-beta-power | partially (A) | rho 0.324 (0.366 with relative power) |
| fig2a-alpha-power | reproduced | 0.290 |
| fig2a-gamma-power | reproduced | 0.258 |
| fig2a-delta-power | reproduced | 0.244 |
| fig2a-theta-power | not reproduced (A) | -0.154, p = 0.062 (-0.170, p = 0.039 with relative power) |
| fig2b-alpha-theta-ratio | reproduced | 0.362; 51 of 60 electrodes |
| fig2c-single-electrode-leapd | partially | 7 of 8 electrodes above 0.369 |
| fig2d-frequency-ranges | partially (A, S) | 6 of 8 on their side |
| fig2e-spectral-differences | reproduced | peak 9.55 vs 10.75 Hz |
| fig2f-theta-alpha-frequency | partially | slope 1.035 vs 0.9 |
| fig2f-beta-amplitude | reproduced | p = 0.0008 to 0.016 |
| table2-leapd-moca | reproduced | mean 0.656, LOOCV 0.656 |
| results-leapd-stronger-than-beta | reproduced | z = 4.37 |
| table2-moca-pd-and-controls | not reproduced (A, S) | PD 0.598, controls 0.645 |
| supptable2-shuffled-moca | reproduced | median p 0.52 |
| table2-regression-fit | partially (S) | R² 0.345 and 0.406 |
| results-quadratic-better | reproduced (S) | p = 0.00015 |
| results-no-pd-effect | reproduced | p = 0.46 and 0.65 |
| supptable2-shuffled-regression | reproduced | median p 0.44 and 0.41 |
| table2-detection-all | partially | AUC 0.847; specificity 70.4% is too low |
| fig3c-spectral-auc | reproduced | 0.680 and 0.605 |
| table2-detection-pd-and-controls | partially (S) | 5 of 8 values within tolerance |
| supptable2-shuffled-detection | reproduced | 49.5%, AUC 0.506 |
| suppfig3-balanced-groups | partially | AUC 0.829; specificity 69.8% |
| fig3e-number-of-electrodes | not reproduced (S) | rho gains 21% beyond 10 electrodes |
| fig3e-truncation | partially | steady rise; 3 of 6 values met |
| results-truncation-shuffled | reproduced | lowest median p 0.38 |
| table1-nih-lower-in-pd, suppfig1-nih-spectral-power, table2-nih-leapd, table2-nih-pd-and-controls, supptable2-shuffled-nih | blocked, `data_missing` | NIH-Toolbox scores absent |
| results-moca-relation-with-confounds | blocked, `data_missing` | GDS, disease duration and LEDD absent |
| table2-out-of-sample-moca, results-out-of-sample-regression, table2-out-of-sample-detection | blocked, `data_missing` | the 32 participants absent |

## 2. Dataset, assumptions and questions

**Dataset**
- **Match to the paper:** group sizes, sex, age, MoCA, UPDRS and recording lengths match Table 1. With relative power, all five band correlations are within 0.01 of the printed values.
- **Missing (two major findings):** the scores and covariates above, and the 32 out-of-sample participants. The lab site's download link says the file was deleted.
- **Minor findings:**
  - sub-087 is about 150 times larger in amplitude than the typical recording, and nothing marks it.
  - Channel types and units are all `n/a`.
  - AFz is listed as the ground but is also a recorded channel.
  - Ten recordings use a second montage that the dataset does not mention.
- **Other datasets from the group:** OpenNeuro ds008875 and ds007020 list no scores. ds008768 refused access; a search result says it lists MoCA, so it is worth checking later.

**Assumptions:** both follow the readings the claims file marks as best supported.
- Band power is not divided by total power.
- The parameter search uses the age-adjusted correlation.

**Questions for the paper's authors**
- Was band power relative to total power?
- Was the search correlation adjusted for age, and what were the fold split and the parameters of each electrode?
- What does the full procedure, search included, give on shuffled scores?

I asked no reader questions.

## 3. Protocol points

1. **Reading fixed before the data:** the claims file's preferred spectral reading decides, even though the other one matches every printed value. I followed the rule and recorded the mismatch.
2. **Selection on the test participants:** the protocol does not say how to report a claim that reproduces only as a procedure. I kept the outcome, added two reference analyses, and recorded a finding about the paper.
3. **Five seeds with dependent claims:** it is unclear whether upstream seeds vary too. I varied the search split and the claim's own draws together.
4. **`seed_sensitive` with several readings:** I set it from the deciding reading only and gave the other in the notes.
5. **Partly testable blocked claims:** for the confounds claim I blocked it and showed the available covariates for information.
6. **Code from an earlier paper, with no commit or DOI:** I listed it under `inputs` as method details only.
7. **Identifiers of each file read:** there are about 600, so the notebook prints a hash of the identifier list for each file type, not every identifier.
8. **Notebook time:** ten minutes is not possible for an exhaustive search. This one takes 48, under the limit of 60.

## 4. Runtime and failures

- **Runtime:** the clean run took 48 minutes, 37 of them encoding every electrode in 406 bands. A full development run gave the same numbers.
- **Failures:** no notebook cell failed in either full run.
- **Possible differences elsewhere:** results on another processor could differ slightly, because high-order LPC in narrow bands is close to rounding precision.

The record is `attempts/anjum-2024-01.yaml` and the entry is `entries/anjum-2024/`. Nothing was committed.
