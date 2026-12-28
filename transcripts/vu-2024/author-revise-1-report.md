The round-1 revision of `vu-2024-02` is finished: one outcome changed, and every point in the report is either fixed or answered. All three notebooks ran clean (about 17 minutes) and the entry check gives 0 errors. Outcomes are now 16 reproduced, 9 partially reproduced and 1 not reproduced.

## Changed outcome
**`fig7ef-single-ventral-fiber`** goes from reproduced to partially reproduced, as the verifier judged.
- With 5 million random draws, fiber 13 of OptoD1_10 has p = 0.0105, just over the 0.01 limit. The earlier 0.0096 was chance.
- The paper's own Figure S7B prints p = 0.012 for this mouse.
- The two-sided test, the fibers' position ranks and the missing position table for OptoD1_10 are now shown.

## Kept outcomes where the choice matters
- **`fig6g-dorsal-spread`** stays partially reproduced. Without the three fibers the paper's code drops, the interval excludes 0 (+0.07 to +1.20), which would count as reproduced. The claims file makes that exclusion a variant, so it does not decide the outcome. Round 2 should look at this one.
- **`figs4eh-patterns-not-movement`** stays partially reproduced. The tone would pass if a pre-stimulus baseline were subtracted, but the criterion names raw DF/F.
- **`figs5-isosbestic-no-pattern`** stays not reproduced. With the paper's 470 nm onsets the ratios are 0.507 and 0.717. The text now says the criterion is nearly out of reach.

## Added
- **DL18:** the tone claims rerun with the paper's 14 tones; no outcome changes.
- **tdTomato controls:** a detection limit. 60% of the tests would have found a rise of the size typical in Opto2.
- **Other variants:** two more readings for the Figure 6 counts, and shifted planned positions for Figure S3.
- **Wording:** clearer limits on the Figure 1D, S1 and 3 claims, in the notebooks and README.
- **Record:** four new findings at the end of the list, and round 1 under `verifications`.
- **Reader questions:** the p threshold and fiber count for Figure 7E, and the "13 sessions each" for the tdTomato mice.

## Not done
- **MATLAB comparison:** the filter and splines were not run in MATLAB. Single trials match the published ones at r of 0.9999 or more in six mice, but only 0.985 and 0.973 in DL18, and I did not find out why.
- **OptoD1_10 fiber locations:** they can't be checked, because the table is not in the deposit. I recorded this as a question for the authors.
- **Week 13 (Figure 1D):** I did not ask a reader again, because the earlier answer already covered that passage.

An empty-looking `.claude` item sits in `entries/vu-2024`. It appears to be a sandbox placeholder, so I left it alone; it should not be committed.
