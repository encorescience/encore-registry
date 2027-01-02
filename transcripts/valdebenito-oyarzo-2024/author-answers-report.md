The reader answered one question, and the answer changes one outcome: `fig2d-tau-i-above-one` goes from not reproduced to **reproduced**. The entry's check passes with 0 errors and the handover package is built, but the last `entry.py all` did not finish in one pass (see "Runs").

## The question and its answer
**Question:** for `fig2d-tau-i-above-one`, should the deposited code's form decide, or should the group mean be the mean of the participants' tau_i instead of `mu.tau_i`?

**Answer:** neither; only the criterion was amended. The Methods' form still decides. Because the participants' values are cut at zero there, `mu.tau_i` is only the location of the distribution. The test now uses the mean of the cut distribution, computed at each posterior sample. The other quantities are shown as variants.

## Outcomes

| Claim | Earlier | Now |
|---|---|---|
| `fig2d-tau-i-above-one` | not reproduced (1.209, p = 0.747) | **reproduced** (2.132, HDI 1.298 to 3.088, p = 0.0007) |
| `figs2-tau-i-recovery` | partially reproduced, seed-sensitive | partially reproduced, no longer seed-sensitive |

- **`fig2d-tau-i-above-one`:** the expected value is 1.8 within 0.6. All five seeds agree (2.112 to 2.216). The result is higher than the printed 1.8, with a wider interval. The code's form still gives the paper's own values (1.819, p = 0.0007).
- **`figs2-tau-i-recovery`:** its criterion did not change and does not name the parameter. Using the reader's definition of the group mean there was my choice, recorded as a deviation. `mu.tau_i` is kept as a variant.
- **All other outcomes are unchanged.** The record now has 15 reproduced, 3 partially reproduced, 13 not reproduced and 28 blocked.

I also updated the README, the summaries and finding 7, the question to the paper's authors about the code.

## fMRI text
Image registration differs slightly between runs, so I reworded the fMRI conclusions to hold across runs and updated the record's numbers to the final run. One reading of `no-reward-prediction-error-activity` sits at the threshold: one run gave a single cluster (p = 0.046), others none. This is now stated, and the outcome does not depend on it.

## Runs
- **Full runs:** `entry.py all` passed twice. After the second pass I changed only three sentences in the fMRI notebook.
- **Final run:** the behaviour and model notebooks passed, then the fMRI notebook failed because OSF briefly returned a 500 error page. The source file itself is unchanged.
- **fMRI notebook alone:** once OSF recovered, I ran it by itself in the same environment with the same settings, and it completed.
- **What this means for you:** every executed copy matches the current entry, but there is no clean-run stamp, so the next `entry.py run` will execute everything again (about 67 minutes). A full rerun would have gone past the 07:35 finishing time.

One attempt to read saved tool output outside the repository was denied; I read the same numbers from the executed notebooks. Nothing was committed or pushed, and I did not verify my own work.
