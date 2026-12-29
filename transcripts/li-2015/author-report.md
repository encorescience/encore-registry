# Report: `li-2015-03`

The attempt is complete through step 6. The entry, the record and the handover package are written, and `entry.py all` passes with 0 errors. I saw no results from earlier attempts. I only saw the file names of the old claims files under `claims/li-2015/` and did not open them. Nothing was committed.

## 1. Outcomes

38 claims: 22 reproduced, 3 partially reproduced, 3 not reproduced, 10 blocked for missing data and 1 for an unspecified method. An asterisk marks an outcome that rests on a stated assumption.**Correction to the tally above:** it is 21 reproduced, not 22 (21 + 3 + 3 + 11 blocked = 38).

| Claim | Outcome | Result (paper in brackets) |
|---|---|---|
| behaviour-performance | reproduced | 75.8% correct, 14.0% early licks (78.4, ~13) |
| units-classification | partial | labels exact; measured widths give 158 / 1,241 / 9 (124 / 1,245 / 39) |
| fig2-selective-fraction | reproduced | 912 of 1,245, exact |
| fig2d-preparatory-perimovement | reproduced | 219 / 389 / 304, as in the figure, not the text |
| fig2c-selectivity-time-course | reproduced | peak 0.20 s after the cue |
| fig2c-population-dynamics | reproduced | holds in all 24 readings |
| ed2c-error-trials-predict-choice | reproduced | r = -0.10, -0.48, -0.44 (-0.12, -0.47, -0.43) |
| fig2e-equal-contra-ipsi | reproduced | 427 and 485, exact |
| ed1-no-population-contra-bias | reproduced | P = 0.44 overall, but P = 0.024 in the late delay |
| contra-ipsi-selectivity-forms | reproduced | slight majority, 53.5% |
| ed1-fast-spiking-properties | reproduced* | only for selectivity relative to firing rate |
| tagging-counts | partial | 45 PT and 27 IT; failed groups not labelled |
| antidromic-latencies | partial* | 2.67 and 4.56 ms (2.7, 4.6); failed groups not labelled |
| ed5g-it-second-pulse-jitter | reproduced* | 0.28 to 0.23 ms, 17 of 23 neurons |
| fig3e-pt-it-both-activity-types | reproduced | exact counts |
| fig3f-pt-contra-preferring | reproduced | P = 0.031 and 0.74; the PT result is fragile |
| fig3f-pt-contra-selectivity | **not reproduced** | PT and IT parts hold; all selective neurons P = 0.024 (0.13) |
| reaction-time | blocked, methods underspecified | 35 to 141 ms depending on threshold (61.1) |
| imaging-task-related | reproduced | 2,741 of 4,706 (2,740) |
| imaging-trial-type-selective | reproduced | 1,574 (1,575) |
| imaging-overall-contra-majority | reproduced | 970 (971) |
| fig4f-both-types-every-fov | reproduced | 59 of 59 fields |
| fig4f-nearest-neighbour-not-clustered | **not reproduced*** | P = 0.035 and 0.043 (0.34) |
| fig4f-nearest-same-type-distance-chance | **not reproduced*** | P = 0.041 and 0.040 (0.61) |
| fig4g-quarter-selective | reproduced | 178 PT and 173 IT selective (182, 174) |
| fig4h-pt-contra-preferring | reproduced | 67%, P = 4e-06 |
| fig4h-it-no-bias | reproduced | 47%, P = 0.54 |
| fig4h-pt-more-contra-than-it | reproduced | P = 1.5e-04 |
| fig1d (2 claims), fig5b (2), ed6b, ed6d, ed3e, ed3g, ed7, ed3-anatomy | blocked, data missing | in none of the three deposits |

The two spatial results are weak evidence against the paper. The effect is 2 to 3%, it comes mostly from one mouse (an022), and it is not significant for some other cell sets that also match the paper's counts.

## 2. Datasets, assumptions and questions

**Datasets**
- **Same recordings:** DANDI 000010 holds the same recordings as alm-1 (99 sessions) and alm-2 (59 fields).
- **Trials in 000010:** test-light trials are not marked, so 1,443 of them pass as control trials. The tagging light has the wrong timing.
- **Units in 000010:** PT and IT neurons are listed twice, and the 39 intermediate units are left out. About 7% of alm-1's spikes are missing, none in an analysed trial.
- **Imaging in 000010:** image masks are transposed, and there is no imaging depth.
- **alm-1:** the NWB files of six mice have no light trace. Some light codes are undocumented, and some light labels are wrong in three sessions.
- **Clock restarts:** two sessions restart their clock half way.
- **Paper:** the text swaps two groups of Fig. 2d. It also calls a third of the labelled neurons "approximately a quarter".

**Assumptions**
- "Less selective" means relative to firing rate.
- Antidromic latency and jitter use only spikes in the evoked peak.
- The spatial tests use the cells selected by the authors' script.

**Questions for the paper's authors** (recorded as findings)
- What window, denominator and onset rule were used in Fig. 3f, j?
- How was reaction time detected?
- Which cells, shuffle and distance units were used in the spatial tests?
- Which pulses and spikes count for latency and jitter?
- What does "less selective" mean?

I asked no reader questions.

## 3. Protocol points

1. `entry.py lock` writes a `python` field into `entry.yaml` that the entry schema rejects. I removed the field.
2. CRCNS has no versions, but the check wants the version named in the code. I used `unversioned` and printed the MD5 sums.
3. `measured` has no way to say "untested". I left it out for the two tagging claims where some expected values cannot be tested.
4. The protocol does not say how to judge a claim that reproduces on one copy of the data and not on another. For fig3f-pt-contra-selectivity, 2 of 4 DANDI combinations pass the three tests and none of the 64 on alm-1 do. I followed alm-1, because DANDI's control trials include unmarked test light.
5. That claim's criterion has no outcome for "two of three tests hold". I recorded not reproduced and said which parts hold.
6. The line between "adopt an assumption" and "block" is unclear when defensible thresholds give different outcomes. I blocked reaction time.
7. The rule for absence claims (the paper's test alone) and the rule for open readings pull apart when the cell set itself is open. I adopted the cell set closest to the paper's counts, as an assumption.

## 4. Runtime and failures

- The notebook takes about 8 minutes, most of it streaming. Its numbers were identical in the last two full runs.
- One earlier full run failed on a syntax error of mine, now fixed.
- The work finished at 17:37 UTC, well before the 20:24 limit, and no claim was cut for time.
