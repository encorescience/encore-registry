**Verifier report, round 2: gow-2017-01**

**1. Outcomes**

The claims file has 19 claims and the attempt record has 19 outcomes: 9 reproduced, 6 partially reproduced, 3 not reproduced, 1 blocked. I agree with 18 of them; I disagree with rct-model3-age-gender. My counts are 8 reproduced, 7 partially reproduced, 3 not reproduced and 1 blocked.

| Claim | Record | Agree | Notes |
|---|---|---|---|
| stride-series-length | partial | yes | Cell 18: mean 530.4 is within tolerance; SD 60.0 and minimum 143 are not. |
| table1-experts-vs-naive | reproduced | yes | Cell 21. |
| table1-randomized-groups | reproduced | yes | Cell 24. |
| retention-6-months | reproduced | yes | The criterion counts subjects "with a 6-month 10-minute walk in the dataset". By records, usual care is 27 (cell 27). The 28 depends on S0610 being S0611, which is an assumption, but the record does not set `assumed: true`. It should. |
| xs-experts-higher-all-models | reproduced, assumed | yes | Cell 47: 32 of 32 readings have experts higher, and all 16 signed readings are in range. The signed-integration assumption is stated and reasonable (cell 6: baseline mean 0.847 signed against 0.719 absolute). |
| xs-model1-unadjusted | partial | yes | Cell 32: 8 of 32 readings meet the criterion, none matches the effect size. |
| xs-model2-hallway | partial | yes | Cell 35: 10 of 32 readings, none matches the effect size. |
| xs-model3 / model4 / model5 | not reproduced | yes | Cells 38, 41, 44. |
| xs-gait-speed-no-difference | reproduced, assumed | yes | Cell 50 gives the paper's numbers exactly, so the assumption is reasonable. |
| xs-executive-no-difference | reproduced, assumed | yes | Cell 53. The assumption is stated, and the record says reading (b) would fail. |
| rct-tai-chi-slope-greater-all-models | partial, assumed | yes | Cell 67: 16 of 32 signed readings meet it, and 0 of 64 readings give p < 0.05. |
| rct-model1-unadjusted, rct-model2-hallway | partial | yes | Cells 58 and 61. |
| rct-model3-age-gender | reproduced | **no** | See below. |
| rct-gait-speed / rct-executive | reproduced | yes | Cells 70 and 73. rct-gait-speed carries the same stated assumption as xs-gait-speed. |
| rct-dose-response | blocked | yes | Cell 76. |

Why I disagree on rct-model3-age-gender: the difference and the effect size both match under only 2 of 64 readings (cell 64). Across the readings the difference runs from −0.0038 to 0.0568, so a window of ±0.0011 will catch a reading or two by chance. The matching readings need age in strata (D6 b), which gives 6 df where Table 3's Delta DF of 4 points to reading (a). They also use windowed SD and log-spaced boxes, which are not the primary reading. At those readings p is 0.556 against the paper's 0.348, and z is about 0.59 against t = 0.95. I would rate it partially reproduced. If the author keeps "reproduced", the outcome rests on a chosen reading and needs `assumed: true`, which it does not have.

**2. Statements against the outputs**

Most sentences are supported. The exceptions:

- **Cell 19, and the stride-series-length notes in the record:** "The six walks under 425 intervals are … and S0689 V2 (394 after filtering)." S0689 V2 fails the 5% rule (cell 16) and is not one of the 194 walks counted. Among the counted walks, five are under 425.
- **Record, rct-model1-unadjusted deviation:** "change no outcome here, as every p is at least 0.185". The verification response repeats this ("all at least 0.185"). Cell 64 shows Model 3 p as low as 0.134. The conclusion still holds, because t tests would only raise p.
- **Record deviations (repeated under most alpha claims):** "it separates the -32767 runs within a stance, up to about 0.15 s, from swing, about 0.45 s". No cell prints run-length distributions. Finding 3 and the Summary (cell 81) also say "in most records -32767 codes both swing and flat foot", and no cell shows that either. The threshold sensitivity in cell 15 (0.1, 0.2 and 0.3 s give almost the same counts and alpha) supports the choice, but not these numbers.
- **Record, finding 1:** "and so are the dual-task files S0618_DT_V1.dat and S0618_DT_V2.dat". Cell 9 checks single-task records only.
- **Record, rct-dose-response notes:** "EMG_Subset.csv, has the same columns". No cell prints that file. Cell 77 also says "no other file holds them", which the outputs do not show. I confirmed this on the archive in round 1, so the outcome stands.
- **Cell 81:** "the S0618 V2 walk is left out …, so the cross-sectional models use 86 of 87 baseline walks". The V2 exclusion does not affect baseline; only S0610 does. Model 5 also uses 85 walks (cell 44).
- **Cell 8 and finding 2:** "consistent with their being one person". This is true, but the 1.28 to 1.34 m stride lengths fall inside the 5th to 95th percentile of all walks (1.00 to 1.39), so the check is weak.

Everything else I checked matches the outputs: the README rows, the other Summary rows, the cell 80 variant statements (p moves at most 0.03, slopes at most 0.0005, means at most 0.003), and the per-claim numbers and counts (8, 10, 13, 16, 12, 28, 52, 56 and 64).

My round-1 reasons are given faithfully in `verifications.results`. The wording is close to mine, with cell references dropped and "I" changed to "the verifier". The summary of my problems in `reviewed` is accurate.

**3. Round-1 points**

Resolved:
- 1, heel strikes: cell 15 shows the toe-to-heel counts (87 of 196 walks), the old and new rules side by side, exclusions dropping from 19 to 1, fill now at most 1.005, and the threshold sensitivity.
- 2: signed integration is now adopted throughout.
- 3, 4, 6: excluded or run as variants in cell 79.
- 7: cell 6 shows no walk without strikes.
- 8: cell 0 now lists only which claims are tested.
- The section C requests: cells 15, 16 and 79.

Not changed, with a justification: 5 (z against t). Its stated basis is wrong (0.185 against 0.134), but no outcome changes.

Remaining points that bear on a conclusion:
- rct-model3-age-gender rests on 2 of 64 readings, including D6 (b) against Table 3's df. This is my round-1 problem 2 (picking a reading claim by claim) in a new form.
- retention-6-months depends on S0610 being S0611 and should be marked as assumed.
- The ref 41 construction of the executive function score is still unread. It bears on xs-model5 and the executive function claims, although the group means match Table 1 (cell 6).

**4. Critical findings**

Only finding 1 (S0618 V1 and V2 identical) is rated `critical`. Cell 9 (`finding-duplicate-record`) shows identical SHA-256 hashes for S0618_ST_V1 and S0618_ST_V2, and 516 identical left heel strikes in each. The dual-task part of the statement is not shown by any output. The finding gives no `versions` or `fixed_in`. `critical` is the right rating: one recording is deposited as two visits, no file flags it, and a longitudinal analysis would take it as a real zero-change pair.

Finding 2 (S0610 records with no table row) is rated `major`, which I agree with, because the failed join is visible to any user.
