`siegle-2021-02` is reconciled with `siegle-2021-01`: the `reconciliation` block is written, and none of the blind attempt's outcomes, statements or notes changed. `entry.py check` gives 0 errors, and the clean run passed for all four notebooks. Nothing is committed.

## 1. Blindness
The author was blind (`blind: true`). The eight audit lines are generic links, the attempt's own run URL and its own instructions. A further search of the author transcripts found no earlier results.

## 2. Earlier findings

| Earlier | Subject | Status | Now |
|---|---|---|---|
| 1 | 000253 names the paper but holds another experiment | still present | 4 |
| 2 | z is a copy of y | still present | 1 |
| 3 | no stimulus metrics in the units tables | still present, added on prompt | 15 |
| 4 | behaviour sessions not deposited | still present, added on prompt | 16 |
| 5 | Methods and code use different windows | still present | 6 |
| 6 | no script writes the latency table | still present | 8 |
| 7 | layer codes not described | still present, added on prompt | 17 |
| 8 | which 25 of the 26 mice | still present | 3 |
| 9 | question on windows and the latency table | still present | 6 |
| 10 | question on CCG units and trials | still present | 9 |
| 11 | question on the preferred condition | fixed | none |

- **Finding 6:** its claim that no procedure matches the latency table no longer holds. This attempt matches 98.3% of units.
- **Finding 11:** the AllenSDK's public code already answers it. Nothing in the paper or the files changed.
- **Finding 2:** I did not recheck the 325 probe files it also counts.

## 3. New findings
2, 5, 7, 10, 11, 12, 13 and 14. No earlier finding points at 10, but earlier finding 10 asks part of the same question, and its note says so.

## 4. Outcomes that differ

| Claim | Earlier → now | Cause | Supports | Confidence |
|---|---|---|---|---|
| `link-unit-tables` | partial → reproduced | reading | reproduced | high |
| `methods-gaze-stability` | reproduced → partial | reading | not given | high |
| `fig2-sharp-peak-pairs` | not → reproduced | error in earlier | reproduced | high |
| `fig2f-directionality-vs-anatomy` | partial → reproduced | claims changed | reproduced | high |
| `ed7fg-absent-in-spontaneous` | not → reproduced | claims changed | not given | high |
| `ed8-total-hierarchy-score` | reproduced → partial | error in earlier | not given | medium |

- **Latency table (`link-unit-tables`):** the earlier attempt used the same flashes for every unit (at most 16.1% agree). This one used each unit's preferred flash colour (98.3%).
- **Gaze:** both attempts have the same numbers. The earlier one judged the filtered positions (maximum 14.29 degrees), this one the raw (15.96, limit 14.96).
- **Jitter correction (`fig2-sharp-peak-pairs`, `ed8`):** the earlier code spreads spikes evenly in each 25 ms window, but the Methods keep the PSTH's shape.
  - **Peaks:** the earlier attempt found 21,962 and this one 17,326. This attempt's code with the even spread gives 21,820.
  - **Total hierarchy score:** the same swap moves it from 0.773 to 0.813, against the earlier 0.8385 and a limit of 0.801. I did not trace the rest.
- **Order of RL and LM (`fig2f`, `ed7fg`):** the current criterion states the paper's order; the old one gave none. I reran the earlier code and compared its peaks in both orders:
  - **`fig2f`:** r goes from 0.827 to 0.806, within the 0.814 limit.
  - **`ed7fg`:** p goes from 0.022 to 0.10. One pair's direction decides it, so I gave no supported outcome.

## 5. What did not fit the protocol
- **No status for a settled question:** finding 11 is marked `fixed` although nothing was fixed.
- **One pointer per finding:** `now` takes one number, but earlier findings 8, 9 and 10 each map to two. The notes name the second.
- **Pilot notes stop at pilot-14:** I took the changes from pilot-18 on from `docs/protocol.md`, and found no description of pilot-15 to 17.
- **Old criteria not in the checkout:** the history is shallow, so I fetched the earlier claims file from the registry's GitHub repository.
- **Diagnostic checks not in the entry:** the CCG comparisons ran in temporary scripts. The notes give their numbers as checks of the reconcile run, but no committed notebook shows them.
- **Two other entry changes:** I added a line on the new notebook to the README, and `lock` added `python: "3.13"` to `entry.yaml`.
