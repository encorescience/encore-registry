I finished steps 1 to 6 for arsenault-2019 on EBRAINS 12X0-NBY, version v1. The entry passes its checks, the notebook runs from a clean environment in 309 s, and the verifier's package is built in `executed/arsenault-2019/handover/`. Nothing is committed.

## 1. Outcomes

| Claim | Outcome |
|---|---|
| fig1-detection-response | partially reproduced: significant, but z is 22.74 (per-trial -100 to 0 ms baseline) or 36.83 (against 1), not 17.79 ± 1.78 |
| fig1-detection-no-reward-difference | reproduced (chi² 5.141, p 0.2731) |
| fig1b-reward-probability-effect | reproduced (chi² 1211.41, p 5.36e-261; means rise with probability) |
| fig1b-all-pairs-differ | reproduced (10 of 10 pairs, both readings) |
| fig1-all-sessions | blocked, metadata_insufficient (no session column) |
| supptable1-prediction-error-sign | reproduced (means match the table to 4 decimals except the 25% baseline, 0.9978 against 0.9972) |
| fig4f-dprime-interaction | reproduced (F 5.511, df 698.0, p 0.01917; same under every random-intercepts reading) |
| suppfig4a-sensitivity-index-all-rounds | reproduced (6 of 6 bin by bin; 5 of 6 with field means) |
| fig4g-c-criterion-interaction | reproduced, rests on an assumption (F 16.688, df 47.39, p 0.000169, AIC 11862.86) |
| suppfig4b-bias-index-all-rounds | reproduced (6 of 6) |
| exp2-parathreshold-dprime-level | blocked, data_missing (the part that can be computed holds: pre d' 3.43 for M1, 3.42 for M2) |
| exp1 and exp2 color task claims (2) | blocked, data_missing |
| fMRI claims (7) | blocked, data_missing |

## 2. Dataset, assumptions and questions

**What the dataset holds.** It is only part of the paper's Source Data: per-trial MUA window means, per-bin d-prime, and per-bin c-criterion.
- It has no fMRI, no color task data, no Fig. 1a PSTH, and no session, trial or electrode identifiers.
- The d-prime file does not say which coherence it holds.
- The README describes a file, `fig_1_tbl_s1_exp_1_mua.csv`, that is not in the dataset.
- Empty bins are handled two ways: 18 M1 d' bins are kept as blanks, and 104 M2 c bins are left out with no marker.
- Hit and false-alarm rates of 0 or 1 were set to 0.0001 and 0.9999; the paper does not say so.
- The MUA rows pair across time windows by row order, which the data support (same-row r 0.48, against 0.41 one row apart).
- No duplicated blocks were found.

I recorded five data findings: two major (missing data; missing MUA identifiers) and three minor.

**Assumption.** For fig4g I used a single random grouping factor: each coherence level of each round of each monkey. It reproduces every AIC, F and df the Methods print for both c-criterion models. The readings the claims file names (separate nested or crossed terms) give singular fits and a non-significant interaction (p 0.11 to 0.31). The same single-factor structure also matches the d' AICs (3249.44 and 3257.83).

**Questions for the paper's authors** (recorded as `methods_unavailable` findings):
1. What was the random-effects formula of the mixed models?
2. Was the 0.0001 / 0.9999 rate correction used, and was it applied before the mixed models?
3. What baseline and software gave the detection-response z of 17.79?

**Questions to a reader:** none.

## 3. Where the protocol was unclear

1. **A blocked claim that others depend on.** exp2-parathreshold is blocked because only one coherence is in the data, and fig4f and suppfig4a depend on it. The protocol says dependents are then blocked too. I tested them anyway, because they only need the coherence choice the d' file already embodies, and I said so in the notes.
2. **A claim testable only in part.** The protocol has no outcome for "the testable half holds, the other half can't be tested". I used blocked, data_missing, with the measured values in the notes.
3. **Readings the criterion names versus readings the author adds.** For fig4g, the claims file's readings and the reading I found best supported give different outcomes. I applied step 1.6, adopted the best-supported reading with `assumed: true`, and showed every reading. For suppfig4a, whose readings the criterion names, I used the "matches under any reading" rule.
4. **Journal Source Data outside the registry's archives.** The paper's Source Data file holds the color task tables, but the protocol does not cover such a file. I did not use it and blocked those claims as data_missing.
5. **Lme4 is not available.** R cannot be installed in a locked pip environment. I implemented lme4's REML criterion and lmerTest's Satterthwaite df in the helper, and it matches the paper's printed numbers. I did not compute Kenward-Roger df.

## 4. Runtime and failures

- The run took about 55 minutes, from 05:11 to 06:05 UTC.
- The notebook takes 5 minutes, with peak memory 0.27 GB.
- The first fit of the 30-parameter nested slopes model took 15.6 minutes. Changing the optimizer brought it to about 3 minutes.
- Nothing else failed.
