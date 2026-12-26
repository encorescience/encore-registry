The round-1 revision of `baratham-2022-01` is done: one outcome changed, to the one the verifier gave. The entry ran cleanly from its locked environment in 34 minutes, and the check gives 0 errors. The record now has 16 claims reproduced, 9 partially reproduced, 6 not reproduced and 7 blocked. Nothing is committed.

## Outcomes
- **`fig3ab-tmua-weights-smaller`:** changed from reproduced to partially reproduced. My code gave weight 0 to electrodes that were never offered to a model. With those treated as missing, high gamma is larger at two of four positions, for every seed.
- **`fig3c-lower-frequencies-spread`:** still partially reproduced. All five seeds now agree, so it is no longer marked seed sensitive.
- **The two `fig4g` claims:** still not reproduced. The conclusions, notes and README now say this depends on the baseline. The paper's code uses the stored baseline, and with that both would match.

## Corrected or added
- **Figure 3:** all tMuA readings are now crossed with the regressor and response readings. I also added variants for the other tuning reading and for leaving out near-identical channels.
- **Grid orientation:** I now use the paper's "1.8 mm by 0.4 mm" passage to read R32_B7, as an assumption that decides nothing. `fig2c-tonotopy` and `fig3c-dv-exceeds-ap` stay blocked. If that reading is right, R32_B7 does not support larger dorsoventral weights.
- **47 Hz peak:** it comes from 60 Hz line noise in R32_B7 and disappears after the notch.
- **Chance levels:** I added controls for the tuning test, the 5 SD share, bandwidth and the 375 Hz peak. Best tones are also compared between odd and even trials: 11 of the 19 differing pairs hold in both halves.
- **Figure 5:** the comparison no longer relies on the sign of a value that rounds to zero.
- **New findings, both minor:** the line noise in R32_B7, and two undescribed series in the simulation files.

## Not done
- **No question for a reader:** the verifier's two points about the claims file are omissions, not misreadings, so the protocol does not send them to a reader.
- **`fig4f-peak-near-100hz`:** kept as partially reproduced, as the verifier also gave. The notes say its criterion defines no partial outcome, and that read strictly it is not reproduced.
- **Electrode independence:** the tests still treat electrodes as independent, as the paper does. The summary now says this makes the p-values too small.
