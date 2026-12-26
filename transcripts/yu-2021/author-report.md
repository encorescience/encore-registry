The attempt on yu-2021 is written, passes the entry checks (0 errors), runs cleanly in 39 s and is handed over for verification. Nothing is committed. Of the 48 claims, 9 are reproduced, 1 partially, 3 not reproduced and 35 blocked.

## 1. Outcomes

| Claim | Outcome | Key numbers (paper's in brackets) |
|---|---|---|
| fig5ab-unit-classes | reproduced | 245 RSU, 347 FSU (same) |
| fig5a-rsu-prf-effect | reproduced | chi² 42.00 (42.02) |
| fig5a-rsu-posthoc | reproduced, assumption | all 6 listed pairs p < 0.005 |
| fig5b-fsu-no-prf-effect | reproduced | p = 0.199 (0.19) |
| fig5c-interaction | reproduced | p = 2.4e-07 (4.09e-07) |
| fig5eg-sshk-unit-classes | reproduced, assumption | 192/194 and 225/300 (same) |
| fig5e-sshk100-rsu-no-effect | reproduced | p = 0.733 (0.74) |
| fig5f-sshk100-fsu-no-effect | reproduced | p = 0.0778 (0.078) |
| fig5gh-sshk43-no-effect | partially reproduced, assumption | FSU p = 0.731; RSU p = 0.0215 |
| supp6ad-firing-only-with-tfus | not reproduced, assumption | RSUs also rise under SSHK 100% |
| fig3a-mua-time-locked | not reproduced, assumption | 0 of 10 tFUS recordings rise at 1500 Hz, 1 of 10 at 3000 Hz |
| arf-range | not reproduced | 1.12 nN to 0.169 µN, 9.7 times below the printed range |
| safety-low-mi-and-heating | reproduced | mechanical index 0.112, heating below 0.003 °C |
| The other 35 claims | blocked, `data_missing` | recordings, images or measurements not in the deposit |

## 2. The dataset, assumptions and questions

**Findings about the data** (versions 1 and 2 hold the same file):
- **Critical, altered copies:** 76 of the 525 SSHK_43 units are SSHK_100 units. Their spikes before onset are identical, and every time after onset is multiplied by exactly 1.125. 54 of them are filed under a different PRF.
- **Major, shared spikes:** seven pairs of tFUS units filed under different PRFs share 20% to 38% of their spikes.
- **Major, not single units:** 1502 of 1503 units have more than 1% of their intervals under 1 ms.
- **Major, response delay:** the RSU response starts 45 ms after onset under tFUS but 5 ms under SSHK_100.
- **Major, `tFUS.csv`:** 50 of its 592 values are off by more than 1% because of the script error below.
- **Major, missing experiments:** the deposit covers only the Figure 5 experiment.
- **Minor:** some recordings are absent and trial counts vary without explanation; the README and the paper give different isoflurane levels.

**Script error:** the paper's MATLAB script never clears its arrays, so some units are averaged with trials from earlier units. For the 43% SSHK RSUs this moves p from 0.0215 to 0.382, so the paper's "no effect" there depends on the error. The evidence for a real effect is weak: without the 76 copies, p = 0.14.

**Assumptions:**
- The printed post hoc p-values are uncorrected.
- Spike durations were not scaled before k-means.
- The formula in the script's comment is the intended one.
- The first 50 ms bin decides the two time-locking claims.

**Questions for the paper's authors:**
- Are the post hoc p-values before or after the Bonferroni correction?
- Were the durations scaled before k-means?
- Were Figures 5g and 5h computed with the leftover trials?
- Which measure, units and PRFs show time-locking?
- Where does the factor of about ten in the radiation force come from?

The question of why the 76 units are rescaled is implied by the critical finding, not listed as a question in the record.

**Questions for a reader:** none.

## 3. Where the protocol was unclear

1. **Code that contradicts its own description.** The protocol doesn't say whether "the paper's code" means what it describes or what it computes. I used the description and showed the script as written as a variant.
2. **Duplicates across conditions.** "Count each recording once" doesn't cover copies filed under another condition. I kept them in the main test, as the paper did, and showed the result without them.
3. **A journal's Source Data file.** It isn't clear whether it counts as "public elsewhere". It could not be fetched, so I blocked with `data_missing` and said so in each claim.
4. **Claims that are only arithmetic on printed parameters.** They have no `data` category, so they count towards the dataset. I tested them and noted this.
5. **Severity of a wrong derived table.** `tFUS.csv` is silently wrong, but its group tests don't change. I rated it major.
6. **When evidence settles an open choice.** It isn't clear whether `assumed` still applies if the data support one reading. I kept it.
7. **Criteria with no "partial" rule.** The two time-locking claims don't define one. I used "not reproduced".

## 4. Runtime and failures

- The work took about 35 minutes of the five hours.
- Two early notebook runs failed on small bugs of mine, since fixed.
- The publisher's site returned 503 and Europe PMC could not be reached. The supplement and Source Data were therefore not read; they could change the radiation force result and possibly some of the blocked claims.
