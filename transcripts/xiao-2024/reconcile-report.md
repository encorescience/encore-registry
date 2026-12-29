The reconciliation block is written in `attempts/xiao-2024-02.yaml`, and the entry check gives 0 errors. All four notebooks passed in a clean 73-minute run. The blind attempt's outcomes, statements, notes, claims file and notebooks are unchanged, and nothing is committed.

## 1. Blindness

The author was blind (`blind: true`). All eight audit lines are harmless: protocol and README links, the author's own instructions quoted back, and the run's own address. A wider search of the author transcripts found nothing from `xiao-2024-01`.

## 2. Earlier findings

Both attempts used the same dataset version, and all seven earlier findings are still present. Five were not reported by the blind attempt. I checked those in `earlier_findings.ipynb` and added them with `found: on_prompt`, all rated minor.

| Earlier | Problem | Status | Now |
|---|---|---|---|
| 1 | No area, array or electrode for any unit | still present | 1 |
| 2 | Session names do not match the code's names | still present | 17, on prompt |
| 3 | Fixation positions up to thousands of dva | still present | 18, on prompt |
| 4 | Positions carry no unit, images are not in the files | still present | 19, on prompt |
| 5 | 9 CIT and 8 AIT monkeys in the code, 8 and 7 in the paper | still present | 11 |
| 6 | Raster rate stored as 0.001 | still present | 20, on prompt |
| 7 | No response in three sessions of monkey Re | still present | 21, on prompt |

- **Finding 2 is narrower than first stated.** Unit names settle 6 of the 20 sessions on days with several, so 14 depend on time order, not 19.
- **Finding 7 held up against a possible clock shift.** Re200911 has a return self-consistency of 0.145 at +5.4 s. It comes from pairs within one presentation, and with pairs from different presentations it is -0.003.

## 3. New findings

Findings 2 to 10 and 12 to 16 of `xiao-2024-02` are new.

## 4. Outcomes that differ

Thirteen claims differ. An earlier progress message of mine said 12, with 9 blocked; the correct counts are 13 and 10.

**Tested by both attempts (3).** The cause is `label` for each, with high confidence. The earlier attempt gave not reproduced and this one gave partially reproduced. I set `supports: partially_reproduced`, because the protocol uses that outcome when an effect holds only in part.

| Claim | What both attempts found |
|---|---|
| `areas-per-monkey` | Identical counts; four of six areas match the paper |
| `fig1g-fr-follows-presentation` | Same rates; the criterion holds only in V2 and PIT |
| `fig4c-no-integration` | The expected order holds in 23 to 30 of 30 windows earlier and 23 to 29 here; confidence intervals are all apart in at most 17 and 12 |

**Blocked earlier for time, tested now (10).** I gave no `cause` for these.

| Claim | Outcome now | `supports` |
|---|---|---|
| `fig2b-face-neurons` | partially reproduced | left out |
| `fig2b-fsi-correlated` | reproduced | left out |
| `fig2b-few-fsi-differ` | partially reproduced | partially reproduced |
| `fig2e-face-responses-follow-fixation` | reproduced | reproduced |
| `fig2e-face-adaptation` | reproduced | left out |
| `ed1-large-saccades` | reproduced | reproduced |
| `fig5ab-latency` | partially reproduced | partially reproduced |
| `fig5c-fixation-faster-than-image` | partially reproduced | partially reproduced |
| `fig5f-no-individual-face-prediction` | reproduced | reproduced |
| `fig5hi-no-individual-feature-prediction` | not reproduced | left out |

`supports` is left out where the outcome depends on a choice the paper or claims file leaves open.

## 5. Where the protocol did not fit

1. **No cause for running out of time.** None of the listed causes describes a claim blocked for time. I left `cause` out, as `millman-2020-02` did.
2. **"Tested by both attempts" is unclear for blocked claims.** Existing records list them, so I did too.
3. **Criteria without a partial case.** The three `label` differences all come from this. A rule for partial results in those criteria would remove them.
4. **The git route to the earlier entry failed.** The checkout has a single commit, so `git show` returns the new entry. I used `earlier-entry/`, whose notebook has no outputs, so the earlier numbers come from its record and reports.
5. **Adding one notebook forces a full re-run.** The new notebook takes 145 seconds, but the unchanged ones took another 71 minutes.
