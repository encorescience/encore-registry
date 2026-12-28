The attempt on Capurro et al. (2026) is finished and handed over, and nothing is committed. Of the 57 claims, 9 are reproduced, 2 are partially reproduced and 46 are blocked. The final clean run passed, and `entry.py check` gives 0 errors.

## 1. Outcomes

| Claim | Outcome | Here (paper) |
|---|---|---|
| ds3-isolated-higher | Partially reproduced, assumed night | 0.592 and 0.849 (0.59 and 0.87); the elderly mean misses its limit by 0.0006 |
| ds3-shorter-trains | Reproduced, assumed night | length 2: 0.679 and 0.818 (0.679 and 0.857) |
| ds3-threshold-robust | Reproduced | young higher from 1 to 10 s |
| ds3-density-group-effect | Reproduced, assumed night | 0.082, 0.161 (0.08, 0.18) |
| ds3-density-group-interaction | Reproduced, assumed night | -0.037, p = 0.034 (-0.03, p = 0.011) |
| ds3-density-matched-epochs | Reproduced | young higher at 2 to 7 slow oscillations (SOs) per epoch |
| ds2-isolated-higher | Reproduced, assumed channel (C4) | 0.557 and 0.770 (0.57 and 0.80) |
| ds2-shorter-trains | Reproduced, assumed channel (C3) | length 2: 0.668 and 0.859 (0.685 and 0.854) |
| ds2-threshold-robust | Reproduced | young higher from 1 to 10 s |
| ds2-density-regression | Partially reproduced | 0.093, 0.122, -0.038 (0.094, 0.11, -0.023) |
| ds2-density-matched-epochs | Reproduced, assumed channel (C4) | young higher at 3 to 8 SOs per epoch |
| ds1-* (5 claims) | Blocked, `dataset_missing` | |
| Pooled datasets (41 claims) | Blocked, `dataset_missing` | |

Two of the reproduced claims are fragile:
- **`ds3-density-group-interaction`:** it is absent on the first night (p = 0.94), and leaving out one subject, SC408, gives p = 0.35.
- **`ds2-shorter-trains`:** it holds with C3 only. The length 2 test fails with C4 and with the cleaner channel.

## 2. Findings, assumptions and questions

**Sleep-EDF**
- **SC4121 (minor):** the listed lights-off time falls after 47 minutes of unbroken scored sleep.
- **SC4582 (major):** a 6-minute stage 2 run holds 205 of the night's 412 SOs and may be an unmarked artifact. Without it the elderly isolated mean is 0.866, close to the paper's 0.87. I tried this after seeing the data, so it decides nothing.

**The paper**
- The young adults of dataset 1 are described as public, but I found no public copy. This blocks all 46 blocked claims.
- Dataset 2's 16 elderly recordings come from 10 people, and its 23 young ones from 22. The paper treats them as independent.
- Three findings record places where printed numbers in the paper disagree with each other.

**Assumptions**
- **Second night for dataset 3:** the young adults' train lengths match Table S8 to three decimals only on that night. SC457 also has no slow-wave sleep on the first night, and the paper kept only elderly adults who reached it.
- **One channel for all dataset 2 recordings:** the paper chose C3 or C4 by eye and does not list the choice.

**Questions for the authors**
- Which night was used for each Sleep-EDF subject?
- Which channel was used for each recording in datasets 1 and 2?
- Which epochs were rejected as artifacts, and by what rule?
- Where does the night end?
- Were the randomized SOs placed within each stage or over all NREM sleep? The paper's null group effect appears only with the second.
- What was the beta regression formula, how were proportions of 0 and 1 handled, and what was the longest train length?
- How were awakenings counted, and what is the unit of band power?

**Questions for a reader:** none. I found no misreading in the claims file.

**Pooled analysis:** as a variant that decides nothing, the notebook runs it on the 93 of 108 subjects whose data are public. Most values are close to the paper's; elderly awakenings and the randomized results are not.

## 3. Protocol points

1. **Conflicting rules for readings.** Step 1.6 adopts the best-supported reading, while the claims file accepts a match under any one reading. I used one night for all dataset 3 claims, which makes `ds3-isolated-higher` partial; the claims file's rule would make it reproduced on night 1. For dataset 2 nothing ranks C3 against C4, so I applied the claims file's rule, and different claims rest on different channels. A verifier should look at both choices.
2. **`data_missing` or `dataset_missing`.** The text supports either when one of a paper's several datasets is not public. I used `dataset_missing`.
3. **Datasets list.** `papers/datasets/capurro-2026.yaml` lists only sleep-edfx, so I recorded ds005555 and OSF b6afs as `inputs`. They probably belong in that file.
4. **No R in the locked environment.** I rewrote the beta and Dirichlet regressions in Python and checked them on simulated data, but not against the R packages.
5. **EDF files.** The task mentions wfdb, but these files are EDF, so I wrote a small reader.
6. **OSF has no project version.** I used version 1 of each file and printed its SHA-256.
7. **Severity of a possible artifact.** The scale does not clearly cover one that the data cannot confirm. I used "major", the highest it allows for an unsettled problem.

## 4. Runtime and failures

- The final notebook run took 237 s, mostly downloads. The whole session ran from 18:48 to 19:46 UTC.
- No claim was blocked for time or size.
- A bug in my grading code labelled both threshold claims "partial" when both conditions held. I fixed it before the clean runs; the measured values did not change.
- I ran the notebook in full twice, the second time to remove progress messages from the output. Apart from run times, the printed results were identical.
- A DataCite search for the missing dataset failed (timeout and 503), so the search covered OSF, Zenodo and figshare only.
