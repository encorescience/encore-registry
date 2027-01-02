**Verifier report, round 3: Cavanagh et al. 2019, ds005114 1.0.0**

The attempt record has one outcome with a `proposed` entry, `table3-eeg-reliability`. I reviewed only that one.

| Claim | Proposed | Agree | My outcome if different | Reason |
|---|---|---|---|---|
| table3-eeg-reliability | not_reproduced (now partially_reproduced) | **Yes** | n/a | At the claim's seed, bilateral ISPC in the mTBI group is more reliable than power. The criterion's partial case needs it to be less reliable. This holds under both O1 readings (blink components) and by both ICC and alpha (cell 89). Both power values are also far from the paper's, so the full case fails too. |

## Check of the analysis

**The criterion is applied as written (cell 89).**
- **Reproduced:** needs both power values within tolerance of .68 and .85. They are 0.184 and 0.132 under (a), and 0.157 and 0.127 under (b). No run of the ten has both in tolerance.
- **Partially reproduced:** needs every ISPC value below 0.5 and below the power value of the same group. The first part holds in all ten runs. The second fails in mTBI at the claim's seed:

| O1 reading | Measure | Bilateral ISPC, mTBI | Power, mTBI |
|---|---|---|---|
| (a) | ICC | 0.179 | 0.132 |
| (a) | alpha | 0.183 | 0.126 |
| (b) | ICC | 0.261 | 0.127 |
| (b) | alpha | 0.271 | 0.121 |

- The claims file's second reading of bilateral ISPC (six columns) fails as well: 0.156 under (a) and 0.264 under (b).
- No choice between the readings is needed, so `assumed` is not needed either.

**The numbers derive from the data.**
- The ICC and alpha come from the B minus A measures of the participants with all three sessions, 18 controls and 19 mTBI (cells 60 and 89). The formulas in `stats_dpx.py` are the standard ones.
- The draws come from the claim's own seed (`eeg_dpx.draw_keys`).
- The numbers in the record's notes and `proposed` reason match the output of cells 89 and 106.

**I see no sign that the choice was made to reach the result.**
- The values moved because the ICA was changed: run to convergence, double-precision input and fixed numerical routines (cell 65). That answers the instability I reported in round 2, and it applies to every EEG claim.
- The seed, the criterion and the preference for reading (b) are unchanged.
- The old partial outcome rested on 0.130 against 0.132 under (b), and already failed by alpha.
- A second ICA solution gives the same outcome under both readings, but only just: 0.130 against 0.130 under (a), and 0.133 against 0.131 under (b) (cell 106).

## How firm the outcome is

The outcome follows from the rule that the claim's seed decides (cell 103). It is fragile, so `seed_sensitive: true` should stay. The evidence against it is:

- **Seeds:** seven of the ten runs are partially reproduced, and 14 of 20 over both ICA solutions (cells 104 and 106). The majority rule I used in round 1 would give partially_reproduced. `docs/protocol.md` is not among my materials, so I rely on the notebook's statement of the rule.
- **Averaged draws:** with the mean of 55 draws, ISPC is below power in both groups under both readings (cell 89), which would meet the partial case. Cell 90 says so, but the `proposed` reason does not.
- **One patient:** with recordings beyond 10 dB left out, mTBI power rises to 0.49, against a largest ISPC of 0.18 (a) and 0.26 (b). Controls still pass, so this would also meet the partial case (cell 89). The excluded recording is patient 3026, session 2, at -27.8 dB. Cell 90 gives the 0.49 but not that the outcome would change.

The last two are variants that the criterion does not provide for, so they do not change my answer. What holds in every run is that the paper's pair of power reliabilities is not found.

## Corrections to make

1. **On adoption:** update the record's `outcome` and notes, the README row, the heading of cell 90, and the Summary row in cell 114. All still say partially reproduced.
2. **Add to the reason or notes:** the partial case would be met with averaged draws, and also without patient 3026's session 2. Neither consequence is in the record now.

## The claims file

I found no misreading of the paper for this claim. One point is ambiguous: "under one reading" is written for the reproduced case but not for the partial case. It does not matter here, because the partial case fails under every reading at the claim's seed.
