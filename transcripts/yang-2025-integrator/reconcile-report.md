The reconciliation of `yang-2025-integrator-02` is recorded. The entry check gives 0 errors, and both notebooks pass from a clean environment (3101 s and 206 s). Nothing is committed, and no blind outcome, statement or note was changed.

## 1. Was the author blind?
Yes (`blind: true`). The audit's lines are only links in the README and protocol, the run's own URL, the task prompt's instructions, and one line in `author-revise-1` that names `yang-2025-integrator-01` to say not to look at it. None shows a result.

## 2. Earlier findings
All ten are still present; both attempts used the only published version.

| Earlier | Subject | Status | Now |
|---|---|---|---|
| 1 | Striatal units also in the ALM files | still present | 1 |
| 2 | Stimulation codes without a key | still present | 2 |
| 3 | Codes differ between the two files of a day | still present | 3 |
| 4 | Missing conditions | still present | 6 |
| 5 | Trial table and spike times | still present | 5, rest in 20 |
| 6 | More units than the paper | still present | 7 |
| 7 | Rate of a warped window | still present | 10 |
| 8 | Scale of the slope in Extended Data Fig. 8d | still present | 21 (on prompt) |
| 9 | Decodability rule in Extended Data Fig. 7e-h | still present | 22 (on prompt) |
| 10 | Value of `r_decay` | still present | 13 |

Finding 20 (also on prompt) matters most for data users. In five files checked, 21 to 41% of a trial's spikes are stored again in the next trial, and nothing in the files says so. I rated it `major`; the earlier attempt had rated this group `minor`.

## 3. New findings
4, 8, 9, 11, 12, 14, 15, 16, 17, 18 and 19.

## 4. Outcomes that changed
Seventeen claims differ. "Supports" is filled only where the evidence favours one outcome.

| Claim | Earlier → now | Cause | Supports |
|---|---|---|---|
| fig4c-str-decrease-alm-silencing | not → reproduced | error, earlier | reproduced |
| ed2l-trial-history-encoding | blocked → partial | error, earlier | partial |
| str-cell-types | not → reproduced | data used | reproduced |
| ed4k-alm-str-ramp-timing | not → reproduced | data used | |
| ed2-single-cell-ramping | not → partial | reading | |
| ed3-three-modes-explain | not → reproduced | reading | |
| ed2k-iti-predicts-lick | not → reproduced | reading | |
| fig4jm-str-during-alm-silencing | reproduced → partial | reading | |
| ed11-rewind-direction | blocked → partial | reading | |
| fig6bc-timer-model | partial → reproduced | reading | |
| ed9-feedforward-models | blocked → partial | reading | partial |
| fig5hk-str-rewind | partial → not | label | not reproduced |
| ed1-network-models | partial → reproduced | label | |
| fig2d-trial-history-regression | blocked → partial | label | |
| ed4-trial-history-predicts-slope | blocked → partial | label | |
| ed5d-trial-history-mode-predicts | blocked → partial | label | |
| ed3m-modes-orthogonal | blocked → reproduced | label | |

- **fig4c:** the earlier code used `scipy.stats.ranksums`, which ignores ties, on small spike counts. On the same 407 units, 52.8% are inhibited without the tie correction and 62.7% with it. The earlier fig5e test uses the same function, but its outcome does not differ, so it has no item.
- **ed2l:** the criterion allows a partial result from the switching-delay data alone, so the earlier block was a mistake.
- **str-cell-types:** the new attempt leaves out units with violated inter-spike intervals (2,053 units against 3,273). The refractory period it uses is assumed.
- **ed4k (medium confidence):** the main difference is which units are used. In my check on the same 23 sessions, p is 0.0071 with all units and 0.0944 with units present in 80% of trials.

## 5. What did not fit the protocol
- **Missing earlier entry:** `earlier-entry/` was empty and the checkout shallow, so the given `git log` command returned the new entry. I read the earlier one from a separate clone in the temporary directory, at commit `88b21a4b`.
- **Earlier attempt not verified:** `yang-2025-integrator-01` has no `verifications` block and no verifier transcripts, and its last commit is labelled "author (failure)". The prompt says both were verified.
- **Causes:** none fits a claim blocked only through its dependency (I used `label`), or one attempt porting code the other called not runnable (I used `reading`).
- **Half-testable claims:** the protocol does not say whether a claim with one untestable half is blocked or partial. This caused several of the differences.
- **One `now` per finding:** earlier finding 5 is split between findings 5 and 20, so no item points at 20. It is not new; it carries `found: on_prompt`.
- **README:** it does not mention `earlier_findings.ipynb`, because changing it alters the entry hash and would need another 55-minute run.
