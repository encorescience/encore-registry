**Verifier report, round 2: Romano et al. 2022 on EBRAINS 42NK-RYF v1**

The claims file has 22 claims and the attempt record has 22 outcomes. Of those, 16 are blocked (data_missing) and 6 were tested: fig1i not_reproduced, fig3 reproduced, figs3 partially_reproduced, fig4-cells not_reproduced, fig4-higher partially_reproduced, fig4-low not_reproduced. I found no place where the claims file misreads the paper.

### 1. Outcomes

| Claim | Agree? | Comment |
|---|---|---|
| fig1b, fig1d ×2, fig1f, fig2e, fig2g, fig2h | yes | Cell 5 now shows the other whisker fields are not a second side. `NEW_angle_vector` matches `angle_vector` exactly (r = 1.000 in 224 cells). `x1pos_vector` and `angle_fanning` follow the same whiskers at lag 0. |
| fig1i-ss-not-different | yes | Cell 20: raw p = 0.0007, <0.0001, 0.0002 and <0.0001 under ai, aii, bi and bii. So it is not reproduced under every named reading. Reading (i) does not depend on where an epoch ends, and it fails both raw and masked (masked p = 0.004 and 0.043). Reading (ii) does depend on the attempt's own epoch-end rule (`romano.epochs`: an epoch ends at the end of its last protraction before the next gap). (ii) against (iii) shows that rule can flip the result. The rule is in cell 19 and in the methods_unavailable finding, but not among the outcome's deviations; it should be listed there. Dropping `assumed` is right, because the outcome holds without (ii). |
| fig3-subset-larger-faster-protractions | yes, with a caveat | Cell 24: 41/228 (a) and 55/229 (b) subset cells; population mean Z at most 0.37 and 0.74. The outcome rests on treating a trace averaged across whiskers, side unknown, as the criterion's "one side". That is stated as a deviation but not flagged `assumed: true`. It should be flagged, and I think it is reasonable. The subset test is weak (one cell with max Z > 2 over 1000 points). Cell 25's mirror count (10 and 15 cells with min Z < −2) gives it some support. |
| fig3kl-velocity-zscore-counts | yes | The criterion has no partial outcome. |
| figs3-ss-during-cs-protractions | yes (partial) | It rests on reading (a), which is flagged `assumed`, stated, and supported by the Figure S3C legend. The criterion is met as written under (a) (cell 28: 155/228 cells, p < 1e-4). "Partial" is justified by the trace of unknown side standing in for the right side, and by the strict count (98/228). The record's reason, "the pattern is the CS pause", does not justify partial: the paper's claim does not exclude the pause, and the control behind that reason is outside the criterion. That reason is also overstated (see 2). |
| fig4-cells-with-three-issr-groups | yes | Cell 31: 81.7–98.7%, against a band of 58.1–71.1%. |
| fig4-higher-issr-larger-protractions | yes (partial) | Cell 35: the order rises under 8/8 readings, Friedman p < 1e-4. Like fig3, it rests on the averaged trace standing for "one side", and that is not flagged `assumed`. |
| fig4-low-issr-at-chance | yes | Cell 38: the middle and high groups reach at most 1.07 and 0.72, and 0 of 40 readings × seeds show the pattern. |
| fig5 ×3, figs5b, fig6, figs6, fig7, figs7 | yes | No such data in the archive. |

### 2. Statements the outputs do not support

- **Cell 29:** "The pattern comes from the SS pause after the CS: with the 20 ms after each CS masked, the thirds are 74.8, 73.1 and 81.1 Hz…"
  - Cell 28's masked thirds still have the middle third lowest in the population mean. Only the Wilcoxon test fails (p = 0.083).
  - Under the 4th-order filter variant, the masked test meets the criterion (132/226, p = 0.045).
  - The data support "largely": the median difference falls from −6.8 to −2.9 Hz. They do not support "comes from".
  - The same overstatement appears in the attempt record's figs3 notes ("the pattern is the CS pause") and in the methods_unavailable finding.
- **Cell 43 (Summary), figs3 row:** "the pattern goes when the SS pause after the CS is masked". Same objection: in cell 28 the masked population order persists.
- **Cell 29 and the record, on the shuffled-CS null being flat:** this is offered as evidence for the pause. Shuffled CS times have no SS pause and no other CS-linked modulation either. So a flat null shows only that the effect is tied to real CSs, not that it is the pause.
- **README:** "It takes about 25 minutes". Cells 1, 14 and 16 printed about 7 + 4.4 + 3 minutes (≈15 min), so streaming is about half. This is minor and has no bearing on a conclusion.

Every other number I checked in the Result cells 22, 26, 29, 33, 36, 39 and 42, the Summary, the README and the record's notes matches cells 3–41. That includes the subset table (cell 41), the "p 0.03 and below" figure (0.030005), "16 to 55" and "0.22 to 0.76", the 22 of 54 days, and the per-cell counts 55/55/7.

The record's `verifications` entry gives my round-1 reasons accurately, close to my wording. It also accounts for problems 1–11.

### 3. Round-1 points

**Resolved:**
- 1: fields compared in cell 5.
- 2: the fig4 claims are now tested (cells 35, 38).
- 4: both counts are reported.
- 5: years and the pre-2021 subset are shown. The overlap with the paper's 127 cells cannot be known from the data.
- 6: frames sorted; results also shown without the six cells.
- 7: subset shown.
- 8: 3 ms variant added.
- 9: fixed; this is what changed fig1i.
- 10: variant (c) added.
- 3: the controls were added. Only the wording of what they show is wrong (see 2).

**Remaining, bearing on a conclusion:**
- figs3: the conclusion's wording and its basis for "partial" (see 1 and 2).
- fig3, fig4-higher and figs3: the averaged trace stands for "one side" or the right side, and its side (or whether it averages both sides) is still unchecked. This should be flagged `assumed: true` on fig3 and fig4-higher. It is already flagged on figs3, but only for the CS-tie assumption.
- fig1i: the epoch-end rule should be listed as a deviation, since the reading (ii) result depends on it. The outcome itself stands on reading (i).

### 4. Critical findings

No finding in the attempt record is rated `critical`.

Two findings come close to the critical classes, and I would keep both as rated:
- **Finding 3** (five recordings deposited as 2–3 units each, cell 6): it resembles "one recording deposited as two". The shared day, block and channel names with -1/-2/-3 suffixes make it evident from the files, so `minor` is right.
- **Finding 7** (spikes outside the whisker trace, cell 9): it is evident from the values, so `minor` is right.
