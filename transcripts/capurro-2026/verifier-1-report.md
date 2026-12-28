## A. Outcomes

The claims file has 57 claims: 6 on dataset 3, 10 marked `elsewhere` (5 on ds2, 5 on ds1) and 41 marked `with_inputs`. The notebook tests 11. It treats 46 as blocked. I was given no attempt record, so these counts come from the claims file and the notebook only.

| Claim | My outcome | Reason |
|---|---|---|
| ds3-isolated-higher | partially_reproduced | On night 2 the young mean is 0.592 (in tolerance) and the elderly mean is 0.8494 or 0.8496, just under the 0.85 limit. T1 gives z = 5.62, p = 2e-8 in the right direction (cell 16). Night 1 meets the criterion but conflicts with Table S8 (B1). |
| ds3-shorter-trains | reproduced | On night 2 all four means are in tolerance. Length 2 is higher in elderly and lengths 3 to 8 higher in young, all with p ≤ 0.019, under both O5 readings. Three elderly adults have no train (cell 18). |
| ds3-threshold-robust | reproduced | The young excess is at least 0.161 at every delta from 1 to 10 s. The fall from 0.5 to 2 s is 0.408 in young and 0.151 in elderly (cell 20). |
| ds3-density-group-effect | reproduced | On night 2: density 0.082, group 0.161 (lower limit 0.157), R² 0.821, both p < 1e-5 (cell 22). Night 1 is only partial, because density is 0.064. |
| ds3-density-group-interaction | reproduced, fragile | On night 2 the coefficient is −0.037, p = 0.034, within ±0.011. Without SC408 the largest p is 0.35. On night 1 it is absent (0.001, p = 0.94) (cell 24). |
| ds3-density-matched-epochs | reproduced | Young are higher at all six counts under every O1, O2, O6 and O8 reading (cell 26). |
| ds2-isolated-higher | reproduced | C4 gives 0.557 and 0.770, both in tolerance, with p = 2e-5. The cleaner channel also passes. C3 is partial, with an elderly mean of 0.843 (cell 30). |
| ds2-shorter-trains | reproduced by the letter of the rule, weakly | Only C3 for all passes (length 2 p = 0.024 or 0.034). With C4 or the cleaner channel, length 2 is not significant (p = 0.29 to 0.67) and the grade is "not" (cell 32). See B2. |
| ds2-threshold-robust | reproduced | Both parts hold for C3, C4 and the cleaner channel (cell 34). |
| ds2-density-regression | partially_reproduced | Density and group hold everywhere. The interaction is out of tolerance on C3 (−0.038), not significant on C4 (p = 0.33), and p = 0.053 on the cleaner channel (cell 36). |
| ds2-density-matched-epochs | reproduced | All six counts hold on C4 and the cleaner channel. C3 fails at 3 SOs per epoch when averaged over epochs (−0.012) (cell 38). |
| ds1-* (5 claims) | blocked (data_missing) | The 15 young recordings (S61 to S75) are not public. |
| 40 of the 41 pooled claims | blocked (data_missing) | The same 15 young adults are missing, and each criterion compares the groups or needs both. |
| isolated-consecutive-morphology | blocked (data_missing) for the full claim, but partly testable | The comparison is within each group and the elderly group is complete (B3). |

**Archive checks**
- **PhysioNet:** the `SHA256SUMS.txt` hash matches the one in the code. The Table S15 subjects have 39 first nights and 40 second nights. SC452 has only night 2 and SC413 only night 1.
- **OSF b6afs:** it holds 14 elderly subjects and no young adults.
- **OSF 5jvun:** it holds one demo recording (ExpE01-S11) and code.
- **Forcato 2020:** its data statement says "available from the corresponding author upon request". This contradicts the present paper, which calls these data publicly available.

## B. Problems

1. **[affects a conclusion] The reading rule is applied differently to the two datasets (cells 0, 16, 32).**
   - The claims file says a claim is reproduced when it holds "under one reading". Taken literally, ds3-isolated-higher is reproduced on night 1.
   - The notebook overrides this for dataset 3 ("one night decides all six") but lets each ds2 claim pick its own channel.
   - I accept the night 2 decision. The young train proportions for lengths 2 to 8 equal Table S8 to three decimals on night 2 and not on night 1. This choice also lowers a grade.
   - The deviation must be stated next to the outcome.

2. **[affects a conclusion] ds2-shorter-trains rests on a poor reading (cells 11, 32).**
   - C3 for all includes channels the notebook itself flags as noisy: sub-3 has 348 NREM epochs over 500 µV, and sub-105, sub-46 and sub-2 have 144 to 180.
   - The longest C3 train is 91 SOs, against 20 on C4 and 14 on the cleaner channel, which suggests artifact.
   - The paper chose the better channel by eye, so it would probably have avoided some of these. The cleaner channel, closest to that method, fails on length 2 and on the young mean (0.707 against 0.685 ± 0.021).
   - No single channel reading reproduces both ds2-isolated-higher and ds2-shorter-trains.

3. **[affects a conclusion] isolated-consecutive-morphology is blocked too broadly (cells 0, 39, 40).**
   - Its criterion allows a partial grade when amplitude, slope and duration hold "in at least one group", and all 51 elderly adults are available.
   - The notebook prints only the amplitude difference (elderly 12.3 ± 2.2, against 14.9 ± 2.5). It gives no signed-rank test and no slope or duration.

4. **[affects a conclusion] One artifact in SC458 decides the grade of ds3-isolated-higher (cells 8, 11, 16, 22).**
   - One 6-minute stage 2 run holds 205 of that night's 412 SOs.
   - Without it, the elderly mean is 0.866. The regression then nearly matches the paper: group t = 7.94 (paper 7.937), interaction t = −2.70 (−2.69), p = 0.011 (0.011).
   - The paper probably excluded this run by eye. The variant is post hoc and O3 makes it non-deciding, so "partial" stands, but the cause should be reported.

5. **[does not affect a conclusion] ds005555 has repeated people (cell 7).** The 16 elderly recordings come from 10 people, and T1 treats recordings as independent. I refitted T1 from the printed proportions with an intercept per person, and the group effect stays (z = 4.1 to 5.9). Length 2 stays non-significant with one recording per person.

6. **[does not affect a conclusion] A label is wrong in cell 38.** The "Main reading" confidence intervals for ds2 are those of C3, although cell 0 says neither channel is preferred.

7. **[does not affect a conclusion] LightsOff for SC4121 contradicts the scoring (cell 6).** Stage 2 runs up to and past the mark. This is a night 1 recording only.

8. **[does not affect a conclusion] The blocked pooled values show unexplained mismatches (cells 40 to 42).**
   - Elderly band power is far from Table S10 (stage 2 SO 67 against 1058 µV²).
   - Elderly awakenings (11.3 against 13.5) and SFI (3.2 against 3.7) are out of tolerance.
   - Randomization within stages gives a group effect at mean density (p = 3.7e-8) where the paper finds none. Randomization over all NREM gives p = 0.54.
   - The elderly group is complete, so these are not caused by the missing young adults.

9. **[does not affect a conclusion] The statement on Forcato 2020 is incomplete (cell 0).** That article also says raw data of studies 1 and 2 are in Supplementary Data 1 and 2. The needed subjects are from experiment 3, so the block stands.

**Code checks that passed**
- `structure` matched a brute-force version on 500 random inputs.
- `detect` found 83 of 83 injected waves and respected the stage mask.
- `dirichlet_group` coefficients matched a joint fit, and `dirichlet_cell` standard errors matched a numerical Hessian.
- The ds3 means and T1 recomputed from the printed per-subject values agree with cell 16.
- I found no hard-coded results, no unit errors and no train/test leakage (no model is trained and tested).
- The stated assumptions are reasonable: the 2-hour nap gap, the cleaner-channel rule and the 0.5 s redraw.

**Claims file:** I found no misreading of the paper in the 11 tested claims.

## C. What I could not check

- **Installed versions.** The notebook says YASA 0.6.5 and MNE 1.7.1 are pinned, but no output shows it. My tests ran on YASA 0.8.1 and MNE 1.13.2. Printing `yasa.__version__` and `mne.__version__` would settle it.
- **Regressions, train tables and ds2 epoch results.** These need per-subject density, consecutive proportion and train proportions per reading. The notebook prints only isolated proportions, and SO counts for ds2.
- **Whether C3 artifacts drive ds2-shorter-trains.** A C3 run without the flagged recordings, or a list of trains over 11 long by recording, would show it.
- **The elderly half of isolated-consecutive-morphology.** Signed-rank tests for amplitude, positive peak, slope, duration and frequency in the 51 elderly adults would allow a partial grade.
- **SC458's odd run.** A plot of the raw trace would show whether it is an artifact.
- **T1 and T2 against R.** The two fits were checked on simulated data, not against glmmTMB or DirichletReg output.
- **docs/protocol.md and docs/archives/.** Neither was among my materials, so I relied on your instructions and the claims file for the rules.
