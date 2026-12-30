The round-2 revision of `anjum-2024-01` is done. The full clean run passed (three notebooks, 55, 10 and 41 minutes) and `entry.py check` gives 0 errors. Apart from timings, every output that isn't new matches the previous run. Nothing is committed.

## Outcomes
No outcome changed and none is proposed. The verifier agreed with all 38: 17 reproduced, 9 partially reproduced, 3 not reproduced and 9 blocked. It reviewed no `critical` findings because there are none, and it reported no claims-file misreading that changes an outcome, so I added no reader questions.

## Added
- **Yule-Walker LPC on all 60 electrodes** (new notebook `lpc_estimator.ipynb`):
  - The combined correlation is lower: mean rho 0.623 and LOOCV 0.638, against 0.656 for both with Burg's method.
  - `table2-leapd-moca` stays within tolerance under the deciding seed, but falls just short under two of the other four.
- **Rounding test:** the last digit was changed four times under each of the five seeds, and none of the 180 outcomes moved.
- **Duplicate recordings:** no exact copy of any stretch was found at Cz. The old "30 s" limit was too favourable: the correlation check finds a planted 30 s copy in only 84% of pairs, and a 60 s copy in all.
- **LEAPD against beta power:** a fairer comparison with shuffled scores gives p = 0.61.
- **Channel metadata finding:** its cell now reads all 149 recordings, not just sub-001.

## Corrected
- The claim that the correlation size does not depend on the estimator is gone. The record now says that 0.597 on the paper's eight electrodes misses the tolerance.
- The `butter(3)` statement on `fig2d-frequency-ranges` is limited to the age-adjusted reading (H-a).
- The notes on `fig2e-spectral-differences` and `fig2a-delta-power` are more exact, and the nested correlation is now called a hint, not a test.
- Two statements about comparing earlier runs were removed because no output showed them.
- The wording the verifier missed in its round-1 reasons is restored.

## Not done
- **`butter(3)` on all 60 electrodes:** it needs about half an hour more encoding per run, and I judged that too risky for the time limit. The claims file has `butter(6)` decide, so no outcome depends on it. Whether `fig2c-single-electrode-leapd` would change with it is unknown, and the entry says so.
- **Nested correlation against shuffled scores:** not run, and stated as a limit.

`tools/runner/chain.sh` was already modified when I started, and I left it alone. The untracked `scripts` and dotfiles in `git status` are sandbox placeholders and should not be committed.
