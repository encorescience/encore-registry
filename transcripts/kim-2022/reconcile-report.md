The reconciliation of `kim-2022-03` with `kim-2022-02` is written. `tools/entry.py check` gives 0 errors, and both notebooks passed a clean run (492 s and 80 s). The blind attempt's outcomes, notes, original findings, claims file and notebook are unchanged. Nothing is committed.

## 1. Was the author blind?

Yes, `blind: true`. The audit found only the instructions, repository links and one directory listing. That listing showed `summaries/kim-2022-01.md` and `summaries/kim-2022-02.md`, which the author reported and says it did not open. I found no command in the transcripts that opens them.

## 2. Earlier findings

All 13 are still present; the dataset versions both attempts used are the same.

| Earlier | Now | Note |
|---|---|---|
| 1 | 8 | Fig. 1E thermometry is still missing. The Fig. 3 to 6 dishes are in 000548, 000549 and 000550, now listed for the paper. |
| 2 | 12 | The paper's cells are still not marked. The new attempt counts 28 and 20 cells in the 9 recordings, so the earlier shortfall (5 and 4 cells) is not supported. |
| 3 | 1 | Same duplicated image. The new attempt shows it belongs to `Fig2-25-04`. |
| 4 | 2 | Same. |
| 5 | 7 | Pixel size and polarity are reported; missing electrode and ROI positions are not restated. |
| 6 | 11 | The rest of the earlier finding was checked and is still there. |
| 7 | 12 | Same. |
| 8 | 12 | Same. |
| 9 | 18 (`on_prompt`) | All 18 strobe recordings hold unlit frames, 40 in all. |
| 10 | 13 | The t-test part is in 16. |
| 11 | 15 | Same. |
| 12 | 10 | Same. |
| 13 | 19 (`on_prompt`) | The selection of dishes is still undocumented. With the right image for dish 03, the 100% dishes no longer exceed the unipolar ones overall (largest mean 760 against 826). |

## 3. New findings

3, 4, 5, 6, 9, 14, 16 and 17. Finding 16 is partly new: its t-test question was in earlier finding 10.

## 4. Outcomes that changed

| Claim | Earlier → now | Cause | Why |
|---|---|---|---|
| `fig2a-uptake-rises-with-field` | reproduced → partially | `data_used` (high) | The earlier attempt left out the valid dish `Fig2-25-04`. With it the 25% group fails under both codes, which supports partially reproduced. |
| `fig2b-exponential-same-slope` | partially → not | `label` (high) | Both find 3 of 5 amplitudes and no slope difference. The criterion names no outcome for this case. |
| `fig2c-inhibition-flat-above-8-7` | reproduced → not | `data_used` (medium) | p for 100% pulses goes from 0.78 to 0.041. It takes both the added dish 03 and the measurement differences to cross 0.05, so it is a close call. |
| `fig2c-weaker-at-6-7` | partially → reproduced | `label` (high) | The new attempt pools every value, as the criterion says; the earlier one tested by dish. Each would get the other's outcome under the other's rule. |
| 12 claims on Figs. 3 to 6 | blocked → tested | `data_used` (high) | The three added datasets hold these dishes. |

- **Supported outcomes:** Of the 12, I set `supports` for only three. They are `fig3-uptake-linear-in-pulse-number` and `fig4ac-ns-bipolar-20-25pct` (not reproduced), and `fig6cf-cancellation-stronger-at-high-field` (reproduced). The others are close calls, rest on one to three dishes, or depend on an open choice.
- **Not in a notebook:** The Fig. 2 diagnoses for `fig2a` and `fig2c-inhibition-flat` use a scratch check that ran both attempts' code on both sets of dishes. It reproduced both attempts' recorded numbers. The record says it is not in the notebooks.

## 5. Protocol points that did not fit

- `docs/pilot-notes.md` has no headings after pilot-14. I took the changes from `docs/protocol.md` and `tools/entry.py`, and found nothing on pilot-16. The changes affect how findings are recorded, not any outcome.
- No status fits a finding that is resolved by the registry's dataset list instead of the files (earlier 1), or one whose count the new attempt contradicts (earlier 2). I used `still_present` and explained it in the notes.
- `tools/blind.sh hide` does not remove `summaries/<paper>-NN.md`, and `audit` does not search for commands that open them by wildcard.
- The `fig2b` criterion has no outcome for "slopes agree, exponential fails". The pooled reading in `fig2c-weaker-at-6-7` counts each dish ten times. Both gaps changed an outcome, so the claims file should settle them.
